// Online payment with Stripe Checkout (cards, Apple Pay, Google Pay). Needs two Worker secrets:
//   STRIPE_SECRET_KEY      sk_live_... (or sk_test_... while testing)
//   STRIPE_WEBHOOK_SECRET  whsec_...   from the webhook endpoint https://ktravelkit.com/api/stripe/webhook
// A booking that pays online holds its stock while the customer is on the Stripe page (30 minutes, Stripe's minimum).
// Paid -> status "paid" and the owner is emailed. Expired or cancelled -> status "expired" and the stock is released.
export const HOLD_MIN = 30;
const enc = new TextEncoder();

export const payOnline = (env, P) => !!(env.STRIPE_SECRET_KEY || (env.PAYPAL_CLIENT_ID && env.PAYPAL_CLIENT_SECRET)) && P.payNow !== false;

function form(obj, prefix = "", out = new URLSearchParams()) {
  for (const [k, v] of Object.entries(obj)) {
    if (v === undefined || v === null || v === "") continue;
    const key = prefix ? `${prefix}[${k}]` : k;
    if (typeof v === "object") form(v, key, out); else out.append(key, String(v));
  }
  return out;
}
export async function stripe(env, path, params, method = "POST") {
  const r = await fetch("https://api.stripe.com/v1/" + path, {
    method, headers: { authorization: "Bearer " + env.STRIPE_SECRET_KEY, "content-type": "application/x-www-form-urlencoded", "stripe-version": "2024-06-20" },
    body: method === "GET" ? undefined : form(params || {}),
  });
  const j = await r.json();
  if (!r.ok) throw new Error((j.error && j.error.message) || "Stripe error " + r.status);
  return j;
}

export async function createCheckout(env, origin, b, P) {
  const expires = Math.floor(Date.now() / 1000) + HOLD_MIN * 60 + 30;
  return stripe(env, "checkout/sessions", {
    mode: "payment",
    client_reference_id: b.id,
    customer_email: b.email,
    expires_at: expires,
    locale: "auto",
    metadata: { booking: b.id, item: P.slug },
    payment_intent_data: { description: `${b.id} · ${P.name} · ${b.date}`, metadata: { booking: b.id } },
    line_items: { 0: { quantity: 1, price_data: { currency: "krw", unit_amount: b.total,
      product_data: { name: `${P.name} — ${b.option}`.slice(0, 250), description: [b.date, b.time && b.time + " KST", b.addons].filter(Boolean).join(" · ").slice(0, 500) || undefined } } } },
    success_url: `${origin}/book?paid=${encodeURIComponent(b.id)}&s={CHECKOUT_SESSION_ID}`,
    cancel_url: `${origin}/book?cancelled=${encodeURIComponent(b.id)}&s={CHECKOUT_SESSION_ID}&back=${encodeURIComponent("/p-" + P.slug)}`,
  });
}

// Stripe-Signature: t=<unix>,v1=<hex hmac of "t.body">
export async function verifyStripe(env, req, body) {
  const h = req.headers.get("stripe-signature") || "";
  const t = (h.match(/t=(\d+)/) || [])[1], sigs = [...h.matchAll(/v1=([0-9a-f]+)/g)].map((m) => m[1]);
  if (!t || !sigs.length || !env.STRIPE_WEBHOOK_SECRET) return false;
  if (Math.abs(Date.now() / 1000 - +t) > 600) return false;
  const key = await crypto.subtle.importKey("raw", enc.encode(env.STRIPE_WEBHOOK_SECRET), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const mac = [...new Uint8Array(await crypto.subtle.sign("HMAC", key, enc.encode(`${t}.${body}`)))].map((x) => x.toString(16).padStart(2, "0")).join("");
  return sigs.some((s) => s.length === mac.length && [...s].every((c, i) => c === mac[i]));
}

// Give back the stock of a booking that never got paid.
export async function release(env, id) {
  const b = await env.DB.prepare("SELECT item, date, units, status FROM bookings WHERE id = ?").bind(id).first();
  if (!b || b.status !== "awaiting_payment") return false;
  await env.DB.batch([
    env.DB.prepare("UPDATE bookings SET status = 'expired', pay_status = 'expired' WHERE id = ? AND status = 'awaiting_payment'").bind(id),
    env.DB.prepare("UPDATE stock SET booked = MAX(0, booked - ?) WHERE item = ? AND date = ?").bind(b.units || 1, b.item, b.date),
  ]);
  return true;
}
// Safety net if a webhook never arrives: holds past their time (plus a few minutes) are released.
export async function sweep(env) {
  const cut = new Date(Date.now() - 5 * 60e3).toISOString();
  const { results } = await env.DB.prepare("SELECT id FROM bookings WHERE status = 'awaiting_payment' AND hold_until < ? LIMIT 20").bind(cut).all();
  for (const r of results) await release(env, r.id);
}

// ---------- PayPal (Orders v2). Worker secrets: PAYPAL_CLIENT_ID, PAYPAL_CLIENT_SECRET; var PAYPAL_ENV = "sandbox" while testing ----------
// PayPal can't charge in won, so the booking total is converted to US dollars at today's rate (shown to the customer first).
export const provider = (env) => (env.PAYPAL_CLIENT_ID && env.PAYPAL_CLIENT_SECRET ? "paypal" : env.STRIPE_SECRET_KEY ? "stripe" : "");
const LIVE = "https://api-m.paypal.com", SANDBOX = "https://api-m.sandbox.paypal.com";
let ppToken = null;
// Live and sandbox keys look alike: try the server PAYPAL_ENV points to, and if PayPal doesn't know the keys there, the other one.
async function ppAuth(env) {
  if (ppToken && ppToken.exp > Date.now() + 60e3 && ppToken.id === env.PAYPAL_CLIENT_ID) return ppToken;
  const order = env.PAYPAL_ENV === "sandbox" ? [SANDBOX, LIVE] : [LIVE, SANDBOX];
  let last = "";
  for (const base of order) {
    const r = await fetch(base + "/v1/oauth2/token", { method: "POST", body: "grant_type=client_credentials",
      headers: { authorization: "Basic " + btoa(env.PAYPAL_CLIENT_ID + ":" + env.PAYPAL_CLIENT_SECRET), "content-type": "application/x-www-form-urlencoded" } });
    const j = await r.json().catch(() => ({}));
    if (r.ok) { ppToken = { v: j.access_token, base, exp: Date.now() + (j.expires_in || 300) * 1000, id: env.PAYPAL_CLIENT_ID }; return ppToken; }
    last = j.error_description || String(r.status);
    if (r.status !== 401) break;
  }
  throw new Error("PayPal auth failed: " + last);
}
export async function paypalMode(env) { try { return (await ppAuth(env)).base === SANDBOX ? "sandbox" : "live"; } catch (e) { return "error"; } }
export async function paypal(env, path, body, method = "POST") {
  const t = await ppAuth(env);
  const r = await fetch(t.base + path, { method, headers: { authorization: "Bearer " + t.v, "content-type": "application/json", prefer: "return=representation" },
    body: body ? JSON.stringify(body) : undefined });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error((j.details && j.details[0] && j.details[0].description) || j.message || "PayPal error " + r.status);
  return j;
}
// KRW -> USD, refreshed every 6 hours (same source as the prices shown on the site).
export async function usdRate(env) {
  const c = await env.MEDIA.get("fx:krw-usd").catch(() => null);
  if (c) return +c;
  let rate = 0.000749;
  try { const j = await (await fetch("https://open.er-api.com/v6/latest/KRW")).json(); if (j.rates && j.rates.USD > 0) rate = j.rates.USD; } catch (e) { console.error("fx", e); }
  await env.MEDIA.put("fx:krw-usd", String(rate), { expirationTtl: 6 * 3600 }).catch(() => {});
  return rate;
}
export const toUsd = (krw, rate) => (Math.ceil(krw * rate * 100) / 100).toFixed(2);
export async function createPaypalOrder(env, b, P, usd) {
  return paypal(env, "/v2/checkout/orders", {
    intent: "CAPTURE",
    purchase_units: [{ reference_id: b.id, custom_id: b.id, invoice_id: b.id,
      description: `${P.name} — ${b.option} · ${b.date}${b.time ? " " + b.time + " KST" : ""}`.slice(0, 127),
      amount: { currency_code: "USD", value: usd } }],
    payment_source: { paypal: { experience_context: { brand_name: "K-Travel Kit", shipping_preference: "NO_SHIPPING", user_action: "PAY_NOW" } } },
  });
}

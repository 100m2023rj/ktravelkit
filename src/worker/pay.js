// Online payment with Stripe Checkout (cards, Apple Pay, Google Pay). Needs two Worker secrets:
//   STRIPE_SECRET_KEY      sk_live_... (or sk_test_... while testing)
//   STRIPE_WEBHOOK_SECRET  whsec_...   from the webhook endpoint https://ktravelkit.com/api/stripe/webhook
// A booking that pays online holds its stock while the customer is on the Stripe page (30 minutes, Stripe's minimum).
// Paid -> status "paid" and the owner is emailed. Expired or cancelled -> status "expired" and the stock is released.
export const HOLD_MIN = 30;
const enc = new TextEncoder();

export const payOnline = (env, P) => !!env.STRIPE_SECRET_KEY && P.payNow !== false;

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

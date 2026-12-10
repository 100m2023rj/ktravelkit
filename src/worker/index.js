// K-Travel Kit Worker: serves the static site from ./public, the booking API and the owner's /admin editor.
//   GET  /api/stock?item=<slug>   -> { left: { "YYYY-MM-DD": n, ... } } for dates that have bookings or a custom cap
//   POST /api/book                -> records the booking, takes one unit of stock for that date, emails the owner
//   /api/admin/*                  -> editor API (admin.js), /media/<id> -> images uploaded in the editor (KV)
// What the owner saves in /admin (D1 table content: products, deals, photos) is written into the static pages
// on the way out. When nothing is saved yet, the bundled defaults below (made by src/build.py) are used.
import { EmailMessage } from "cloudflare:email";
import PRODUCTS from "./products.json";
import DEALS from "./deals.json";
import { kstToday, addDays, offReason, cutoffText } from "./rules.js";
import { adminApi, getContent } from "./admin.js";
import { HOLD_MIN, payOnline, createCheckout, verifyStripe, release, sweep, stripe, provider, paypal, paypalMode, usdRate, toUsd, createPaypalOrder } from "./pay.js";
import { VOUCHER_DEFAULT, checkVoucher, voucherPdf, voucherEmail } from "./voucher.js";
import { won, productBody, productTitle, productDesc, productJsonLd, productSocialMeta, llmsTxt, publicProduct, card, dealCard, sideDeals, cityDeals, dealBadge } from "./render.js";

const OWNER = "100m2023rj@gmail.com"; // verified Email Routing destination (info@ktravelkit.com forwards here)
const FROM = "booking@ktravelkit.com";
const INDEXNOW_KEY = "cd183977b2674659b8e9ef535561d46f";
const PHOTO_SLOTS = [
  { key: "img/hero.jpg", label: "홈 대표 사진" },
  { key: "img/seoul.jpg", label: "서울 카드 사진" },
  { key: "img/busan.jpg", label: "부산 카드 사진" },
  { key: "img/jeju.jpg", label: "제주 카드 사진" },
];
const DEFAULTS = { products: PRODUCTS, deals: DEALS, photos: {}, voucher: VOUCHER_DEFAULT, photoSlots: PHOTO_SLOTS };

const json = (data, status = 200) =>
  new Response(JSON.stringify(data), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });
const clean = (s, max = 300) => String(s ?? "").replace(/[\r\n]+/g, " ").trim().slice(0, max);

// Saved content, read once per request.
async function site(env) {
  const [products, deals, photos] = await Promise.all(["products", "deals", "photos"].map((k) => getContent(env, k).catch(() => null)));
  return { products: products ?? PRODUCTS, deals: deals ?? DEALS, photos: photos ?? {}, saved: !!(products || deals || photos) };
}
const live = (S) => S.products.filter((p) => !p.hidden);
const findProduct = (S, slug) => live(S).find((p) => p.slug === slug);

async function leftMap(env, P) {
  const { results } = await env.DB.prepare("SELECT date, booked, cap FROM stock WHERE item = ? AND date >= ?").bind(P.slug, kstToday()).all();
  const left = {};
  for (const r of results) { const cap = r.cap ?? P.stockPerDay; if (cap != null) left[r.date] = Math.max(0, cap - r.booked); }
  return left;
}

function b64(s) { const b = new TextEncoder().encode(s); let x = ""; for (const c of b) x += String.fromCharCode(c); return btoa(x); }
async function notify(env, b, P) {
  const lines = [
    `New booking ${b.id}`, "",
    `Product: ${P.name}`, `Option: ${b.option}`, `Add-ons: ${b.addons || "-"}`,
    `Date: ${b.date}   Time: ${b.time || "-"} KST`, `People: ${b.people}`, `Total: ${won(b.total)}`, "",
    `Name: ${b.name}`, `Email: ${b.email}`, `Reply on: ${b.channel}${b.contact ? " (" + b.contact + ")" : ""}`, `Notes: ${b.notes || "-"}`, "",
    `Left on ${b.date}: ${b.left ?? "no limit"}`, "",
    b.paid ? `PAID ONLINE (${typeof b.paid === "string" ? b.paid : "Stripe"}) for ${won(b.total)}. The payment provider emails the receipt to the customer.` : "Next step: send the payment link to the customer on the messenger above.",
  ];
  const subject = `[${b.paid ? "PAID " : ""}Booking ${b.id}] ${b.date} ${b.option}`;
  const body = b64(lines.join("\r\n")).replace(/.{76}/g, "$&\r\n");
  const raw = [
    `From: K-Travel Kit Bookings <${FROM}>`, `To: ${OWNER}`, `Reply-To: ${clean(b.email, 120)}`,
    `Subject: =?UTF-8?B?${b64(subject)}?=`, `Message-ID: <${b.id}.${Date.now()}@ktravelkit.com>`,
    `Date: ${new Date().toUTCString()}`, "MIME-Version: 1.0", "Content-Type: text/plain; charset=UTF-8",
    "Content-Transfer-Encoding: base64", "", body,
  ].join("\r\n");
  await env.MAILER.send(new EmailMessage(FROM, OWNER, raw));
}

// ---------- booking confirmation voucher (PDF by email) ----------
async function voucherParts(env) {
  const T = checkVoucher((await getContent(env, "voucher")) || {});
  let logo = null;
  if (T.logo) { const v = await env.MEDIA.get("m:" + T.logo.slice(7), "arrayBuffer"); if (v) logo = new Uint8Array(v); }
  return { T, logo };
}
async function voucherFor(env, id, T0) {
  const row = await env.DB.prepare("SELECT * FROM bookings WHERE id = ?").bind(id).first();
  if (!row) return null;
  const S = await site(env), P = S.products.find((p) => p.slug === row.item) || { name: row.item };
  const { T, logo } = await voucherParts(env);
  return { row, P, T: T0 || T, bytes: voucherPdf(T0 || T, row, P, logo), id: row.id };
}
const SAMPLE = { id: "KTK-261224-AB12", option_name: "Sample option (2 Adult, 1 Child)", addons: "", date: "2026-12-24", time: "10:00", people: 3, total: 150000,
  name: "Jane Smith", email: "jane@example.com", channel: "WhatsApp", contact: "+1 555 000 0000", notes: "", status: "paid", pay_status: "paid PayPal", pay_amount: "USD 112.50" };
async function voucherPreview(env, T, slug) {
  const S = await site(env), P = S.products.find((p) => p.slug === slug) || S.products.find((p) => p.stockPerDay != null) || S.products[0];
  const o = (P.options || [])[0];
  const { logo } = await voucherParts(env);
  let lg = logo;
  if (T.logo) { const v = await env.MEDIA.get("m:" + T.logo.slice(7), "arrayBuffer"); lg = v ? new Uint8Array(v) : null; }
  return voucherPdf(T, { ...SAMPLE, item: P.slug, option_name: o ? o.name + " (2 Adult, 1 Child)" : SAMPLE.option_name, total: o ? o.price * 3 : SAMPLE.total }, P, lg);
}
const SEND_ERR = {
  E_RECIPIENT_PLAN_RESTRICTED: "손님 메일로 보내려면 Cloudflare Workers 유료 플랜(Workers Paid)이 필요해요",
  E_RECIPIENT_NOT_ALLOWED: "ktravelkit.com이 아직 Cloudflare 메일 발송(Email Sending)에 등록되지 않았어요",
  E_SENDER_DOMAIN_NOT_AVAILABLE: "ktravelkit.com이 아직 Cloudflare 메일 발송(Email Sending)에 등록되지 않았어요",
  E_EMAIL_SENDING_NOT_READY: "메일 발송 설정이 아직 진행 중이에요. 잠시 뒤 다시 보내 주세요",
};
async function sendVoucher(env, id) {
  const at = new Date().toISOString();
  try {
    if (!env.SENDER) throw new Error("메일 발송 연결(SENDER)이 없어요");
    const v = await voucherFor(env, id); if (!v) throw new Error("예약을 찾을 수 없어요");
    const m = voucherEmail(v.T, v.row, v.P);
    await env.SENDER.send({
      from: { email: FROM, name: v.T.company }, to: v.row.email, replyTo: "info@ktravelkit.com", subject: m.subject, text: m.text, html: m.html,
      ...(v.T.bccOwner ? { bcc: OWNER } : {}),
      attachments: [{ content: v.bytes, filename: `${v.T.title.replace(/[^A-Za-z0-9 ]/g, "").replace(/ +/g, "-") || "Voucher"}-${v.id}.pdf`, type: "application/pdf", disposition: "attachment" }],
    });
    await env.DB.prepare("UPDATE bookings SET voucher_at = ?, voucher_err = NULL WHERE id = ?").bind(at, id).run();
    return { ok: true, at };
  } catch (e) {
    const code = String((e && (e.code || e.message)) || e), key = Object.keys(SEND_ERR).find((k) => code.includes(k));
    const error = key ? SEND_ERR[key] : "보내지 못했어요: " + code.slice(0, 160);
    console.error("voucher", id, code);
    await env.DB.prepare("UPDATE bookings SET voucher_err = ? WHERE id = ?").bind(error, id).run().catch(() => {});
    return { ok: false, error };
  }
}
async function autoVoucher(env, id) {
  const { T } = await voucherParts(env).catch(() => ({ T: VOUCHER_DEFAULT }));
  if (T.auto) await sendVoucher(env, id);
}

async function book(req, env, origin) {
  let f; try { f = await req.json(); } catch { return json({ error: "Bad request" }, 400); }
  if (f.website) return json({ error: "Bad request" }, 400); // honeypot
  const S = await site(env);
  const P = findProduct(S, f.item);
  if (!P || P.stockPerDay == null) return json({ error: "Unknown product" }, 400);
  const o = P.options[+f.opt]; if (!o) return json({ error: "Unknown option" }, 400);
  const date = String(f.date || "");
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) return json({ error: "Pick a date" }, 400);
  const why = offReason(P, date);
  if (why === "closed") return json({ error: `Booking for ${date} has closed (${cutoffText(P)}). Please pick a later date.`, code: "closed" }, 409);
  if (why) return json({ error: "That date can't be booked online. Please pick another date." }, 400);
  const time = String(f.time || "");
  if (P.mode === "slots") {
    if (!/^\d{2}:\d{2}$/.test(time)) return json({ error: "Pick a time" }, 400);
    if (P.slots && P.slots.length) { if (!P.slots.includes(time)) return json({ error: "Pick one of the listed times" }, 400); }
    else {
      const t = +time.slice(0, 2) * 60 + +time.slice(3), [oh, om] = P.open.split(":").map(Number), [ch, cm] = P.close.split(":").map(Number);
      if (t < oh * 60 + om || t > ch * 60 + cm - (o.hours || 0) * 60) return json({ error: "That time is outside service hours" }, 400);
    }
  }
  const types = P.types && P.types.length > 1 ? P.types : null;
  let people, counts = null, base;
  if (types) {
    counts = types.map((_, i) => Math.max(0, parseInt(String(f.counts || "").split(".")[i], 10) || 0));
    people = counts.reduce((a, b) => a + b, 0);
    if (people < 1 || people > (P.maxPeople || 20)) return json({ error: `Choose between 1 and ${P.maxPeople || 20} tickets` }, 400);
    base = counts.reduce((sum, n, i) => sum + n * ((o.prices || [])[i] ?? o.price), 0);
  } else {
    people = Math.max(1, Math.min(P.maxPeople || 8, parseInt(f.people, 10) || 1));
    base = P.perGroup ? o.price : o.price * people;
  }
  const adds = String(f.add || "").split(".").filter((x) => x !== "" && P.addons?.[+x]).map((x) => P.addons[+x]);
  const total = base + adds.reduce((s, a) => s + a.price, 0);
  if (total <= 0) return json({ error: "Add at least one paid ticket (infants travel free with a paying guest)." }, 400);
  const who = types ? counts.map((n, i) => (n ? `${n} ${types[i].name}` : "")).filter(Boolean).join(", ") : "";
  const name = clean(f.name, 80), email = clean(f.email, 120);
  if (!name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return json({ error: "Please enter your name and a valid email" }, 400);

  // Take stock atomically: one unit per booking for group prices (a car), else one per person (tickets).
  const cap = P.stockPerDay, units = P.perGroup ? 1 : people;
  await env.DB.prepare("INSERT OR IGNORE INTO stock (item, date, booked) VALUES (?, ?, 0)").bind(P.slug, date).run();
  const r = await env.DB.prepare("UPDATE stock SET booked = booked + ? WHERE item = ? AND date = ? AND booked + ? <= COALESCE(cap, ?)").bind(units, P.slug, date, units, cap).run();
  if (!r.meta.changes) return json({ error: units > 1 ? `Sorry, there aren't ${units} spots left on ${date}. Try fewer people or another date.` : `Sorry, ${date} just sold out. Please pick another date.`, code: "soldout" }, 409);

  const today = kstToday();
  const id = "KTK-" + today.replace(/-/g, "").slice(2) + "-" + crypto.randomUUID().slice(0, 4).toUpperCase();
  const b = {
    id, option: o.name + (who ? ` (${who})` : "") + (P.slotNames && P.slotNames[time] ? ` · Pickup: ${P.slotNames[time]}` : ""), addons: adds.map((a) => `${a.name} (+${won(a.price)})`).join(", "), date, time, people, total,
    name, email, channel: ["WhatsApp", "KakaoTalk", "LINE", "WeChat", "Email"].includes(f.channel) ? f.channel : "Email", contact: clean(f.contact, 80), notes: clean(f.notes, 1000),
  };
  const online = payOnline(env, P);
  await env.DB.prepare("INSERT INTO bookings (id, item, option_name, addons, date, time, people, total, name, email, channel, contact, notes, status, created_at, pay_status, hold_until, units, option_base, counts_json, pickup) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)")
    .bind(id, P.slug, b.option, b.addons, date, time, people, total, name, email, b.channel, b.contact, b.notes, online ? "awaiting_payment" : "pending", new Date().toISOString(),
      online ? "unpaid" : null, online ? new Date(Date.now() + HOLD_MIN * 60e3).toISOString() : null, units,
      o.name, types ? JSON.stringify(Object.fromEntries(types.map((t, i) => [t.name, counts[i]]).filter((x) => x[1]))) : null, (P.slotNames && P.slotNames[time]) || null).run();
  if (online && provider(env) === "paypal") {
    try {
      const usd = toUsd(total, await usdRate(env));
      const order = await createPaypalOrder(env, b, P, usd);
      await env.DB.prepare("UPDATE bookings SET pay_ref = ?, pay_amount = ? WHERE id = ?").bind(order.id, "USD " + usd, id).run();
      return json({ ok: true, id, total, paypal: { orderID: order.id, usd } });
    } catch (e) {
      console.error("paypal", e);
      await release(env, id);
      return json({ error: "We couldn't start the PayPal payment. Please try again in a minute or email info@ktravelkit.com." }, 502);
    }
  }
  if (online) {
    try {
      const cs = await createCheckout(env, origin, b, P);
      await env.DB.prepare("UPDATE bookings SET pay_ref = ? WHERE id = ?").bind(cs.id, id).run();
      return json({ ok: true, id, total, checkout_url: cs.url });
    } catch (e) {
      console.error("stripe", e);
      await release(env, id);
      return json({ error: "We couldn't open the payment page. Please try again in a minute or email info@ktravelkit.com." }, 502);
    }
  }
  const row = await env.DB.prepare("SELECT booked, cap FROM stock WHERE item = ? AND date = ?").bind(P.slug, date).first();
  b.left = Math.max(0, (row.cap ?? cap) - row.booked);
  let mailed = true;
  try { await notify(env, b, P); } catch (e) { mailed = false; console.error("email failed", e); }
  return json({ ok: true, id, total, left: b.left, mailed });
}

// PayPal: the customer approved the order in the PayPal window; capture it and confirm the booking.
async function paypalCapture(req, env) {
  let f = {}; try { f = await req.json(); } catch {}
  const row = await env.DB.prepare("SELECT * FROM bookings WHERE id = ?").bind(String(f.id || "")).first();
  if (!row || !row.pay_ref || row.pay_ref !== f.orderID) return json({ error: "Booking not found" }, 404);
  if (row.status === "paid") return json({ ok: true, id: row.id, total: row.total, usd: (row.pay_amount || "").replace("USD ", "") });
  if (row.status !== "awaiting_payment") {
    // The hold ran out before the customer finished: take the stock again if it's still there, else don't charge.
    const S0 = await site(env), P0 = S0.products.find((p) => p.slug === row.item) || {};
    await env.DB.prepare("INSERT OR IGNORE INTO stock (item, date, booked) VALUES (?, ?, 0)").bind(row.item, row.date).run();
    const r = await env.DB.prepare("UPDATE stock SET booked = booked + ? WHERE item = ? AND date = ? AND booked + ? <= COALESCE(cap, ?)").bind(row.units || 1, row.item, row.date, row.units || 1, P0.stockPerDay ?? 1e9).run();
    if (!r.meta.changes) return json({ error: "Sorry, that date sold out while you were paying. You have not been charged.", code: "soldout" }, 409);
    await env.DB.prepare("UPDATE bookings SET status = 'awaiting_payment' WHERE id = ?").bind(row.id).run();
  }
  let cap;
  try { cap = await paypal(env, `/v2/checkout/orders/${encodeURIComponent(row.pay_ref)}/capture`, {}); }
  catch (e) { await release(env, row.id); throw e; }
  const unit = (cap.purchase_units || [])[0] || {}, c = ((unit.payments || {}).captures || [])[0] || {};
  if (cap.status !== "COMPLETED" || c.status !== "COMPLETED") {
    await release(env, row.id);
    return json({ error: "PayPal didn't complete the payment (" + (c.status || cap.status) + "). You have not been charged." }, 402);
  }
  await env.DB.prepare("UPDATE bookings SET status = 'paid', pay_status = ? WHERE id = ?").bind("paid PayPal " + (c.id || ""), row.id).run();
  const S = await site(env), P = S.products.find((p) => p.slug === row.item) || { name: row.item };
  const st = await env.DB.prepare("SELECT booked, cap FROM stock WHERE item = ? AND date = ?").bind(row.item, row.date).first();
  const b = { id: row.id, option: row.option_name, addons: row.addons, date: row.date, time: row.time, people: row.people, total: row.total, name: row.name,
    email: row.email, channel: row.channel, contact: row.contact, notes: row.notes, paid: "PayPal " + (row.pay_amount || ""),
    left: st && P.stockPerDay != null ? Math.max(0, (st.cap ?? P.stockPerDay) - st.booked) : null };
  try { await notify(env, b, P); } catch (e) { console.error("email failed", e); }
  await autoVoucher(env, row.id);
  return json({ ok: true, id: row.id, total: row.total, usd: (row.pay_amount || "").replace("USD ", "") });
}

// Stripe tells us when a Checkout page was paid or ran out of time.
async function stripeWebhook(req, env) {
  const body = await req.text();
  if (!(await verifyStripe(env, req, body))) return json({ error: "Bad signature" }, 400);
  const ev = JSON.parse(body), cs = ev.data && ev.data.object, id = cs && (cs.client_reference_id || (cs.metadata || {}).booking);
  if (!id) return json({ ok: true });
  if (ev.type === "checkout.session.completed" || ev.type === "checkout.session.async_payment_succeeded") {
    if (cs.payment_status !== "paid") return json({ ok: true });
    const row = await env.DB.prepare("SELECT * FROM bookings WHERE id = ?").bind(id).first();
    if (!row || row.status === "paid") return json({ ok: true });
    const late = row.status !== "awaiting_payment"; // paid after the hold was released: take the stock again
    if (late) await env.DB.prepare("UPDATE stock SET booked = booked + ? WHERE item = ? AND date = ?").bind(row.units || 1, row.item, row.date).run();
    await env.DB.prepare("UPDATE bookings SET status = 'paid', pay_status = ? WHERE id = ?").bind("paid " + (cs.payment_intent || ""), id).run();
    const S = await site(env), P = S.products.find((p) => p.slug === row.item) || { name: row.item };
    const st = await env.DB.prepare("SELECT booked, cap FROM stock WHERE item = ? AND date = ?").bind(row.item, row.date).first();
    const b = { id, option: row.option_name, addons: row.addons, date: row.date, time: row.time, people: row.people, total: row.total, name: row.name,
      email: row.email, channel: row.channel, contact: row.contact, notes: (late ? "[CHECK STOCK: paid after the hold ran out] " : "") + (row.notes || ""), paid: true,
      left: st && P.stockPerDay != null ? Math.max(0, (st.cap ?? P.stockPerDay) - st.booked) : null };
    try { await notify(env, b, P); } catch (e) { console.error("email failed", e); }
    await autoVoucher(env, id);
  }
  if (ev.type === "checkout.session.expired" || ev.type === "checkout.session.async_payment_failed") await release(env, id);
  return json({ ok: true });
}

// ---------- pages ----------

function rewrite(res, S, path) {
  const H = new HTMLRewriter();
  const photos = S.photos || {};
  if (Object.keys(photos).length) H.on("img", { element(e) { const s = (e.getAttribute("src") || "").replace(/^\//, ""); if (photos[s]) e.setAttribute("src", photos[s]); } });
  H.on("[data-slot=side-deals]", { element(e) { e.setInnerContent(sideDeals(S.deals), { html: true }); } });
  H.on("[data-slot=deals-page]", { element(e) { e.setInnerContent(S.deals.map(dealCard).join(""), { html: true }); } });
  H.on("[data-slot=city-deals]", { element(e) {
    const c = e.getAttribute("data-city");
    e.setAttribute("class", S.deals.some((d) => (d.city || "seoul") === c) ? "city-deals" : "city-deals empty");
    e.setInnerContent(cityDeals(S.deals, c), { html: true });
  } });
  H.on("a.hd-card .hd-deal", { element(e) { e.remove(); } });
  H.on("a.hd-card", { element(e) { const b = dealBadge(S.deals, e.getAttribute("data-city")); if (b) e.prepend(b, { html: true }); } });
  H.on("[data-slot=cards]", { element(e) {
    const items = live(S).filter((p) => p.cat === e.getAttribute("data-cat"));
    if (items.length) { e.removeAttribute("hidden"); e.setInnerContent(`<h2>Book with our partners</h2><div class="pc-grid">${items.map(card).join("")}</div>`, { html: true }); }
    else e.setAttribute("hidden", "");
  } });
  H.on("script#ktk-products", { element(e) { e.setInnerContent(JSON.stringify(live(S).map(publicProduct)).replace(/</g, "\\u003c"), { html: true }); } });
  return H.transform(res);
}

async function productPage(req, env, S, slug, url) {
  const P = findProduct(S, slug);
  if (!P) return null;
  // Use any built product page as the shell (header, footer, styles) and swap in this product.
  const shell = await env.ASSETS.fetch(new Request(url.origin + "/p-" + (PRODUCTS[0]?.slug || "seoul-private-car-charter") + ".html"));
  if (!shell.ok) return null;
  const H = new HTMLRewriter()
    .on("title", { element(e) { e.setInnerContent(productTitle(P)); } })
    .on('meta[name="description"],meta[property="og:description"]', { element(e) { e.setAttribute("content", productDesc(P)); } })
    .on('meta[property="og:title"]', { element(e) { e.setAttribute("content", productTitle(P)); } })
    .on('link[rel="canonical"],meta[property="og:url"]', { element(e) { e.setAttribute(e.tagName === "link" ? "href" : "content", "https://ktravelkit.com/p-" + P.slug); } })
    .on("main", { element(e) { e.setInnerContent(productBody(P), { html: true }); } })
    .on("head", { element(e) { e.append(productSocialMeta(P) + productJsonLd(P), { html: true }); } });
  const res = new Response(H.transform(shell).body, { status: 200, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-cache" } });
  return rewrite(res, S, url.pathname);
}

async function media(env, id) {
  const { value, metadata } = await env.MEDIA.getWithMetadata("m:" + id, { type: "stream" });
  if (!value) return new Response("Not found", { status: 404 });
  return new Response(value, { headers: { "content-type": metadata?.type || "application/octet-stream", "cache-control": "public, max-age=31536000, immutable" } });
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url), path = url.pathname;
    if (path.startsWith("/api/admin/")) {
      try { return await adminApi(req, env, url, DEFAULTS, { products: async (e) => (await site(e)).products, preview: voucherPreview, pdfFor: (e, id) => voucherFor(e, id), send: sendVoucher }); } catch (e) { console.error(e); return json({ error: "서버 오류: " + String(e).slice(0, 200) }, 500); }
    }
    if (path.startsWith("/media/")) return media(env, path.slice(7).replace(/[^a-z0-9-]/g, ""));
    if (path === "/api/stock" && req.method === "GET") {
      try { await sweep(env); } catch (e) { console.error(e); }
      const S = await site(env), P = findProduct(S, url.searchParams.get("item"));
      if (!P) return json({ error: "Unknown product" }, 404);
      return json({ left: await leftMap(env, P), stockPerDay: P.stockPerDay, product: publicProduct(P) });
    }
    // Tell IndexNow search engines (Bing, Yandex, Naver, Seznam) about every URL in the sitemap.
    if (path === "/api/indexnow" && req.method === "GET") {
      const sm = await (await env.ASSETS.fetch(new Request(url.origin + "/sitemap.xml"))).text();
      const urlList = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
      const body = JSON.stringify({ host: "ktravelkit.com", key: INDEXNOW_KEY, keyLocation: `https://ktravelkit.com/${INDEXNOW_KEY}.txt`, urlList });
      // IndexNow engines share submissions with each other, so one accepted call reaches Bing too.
      // Bing answers 429 to Cloudflare Workers' shared IPs (other sites use up the per-IP quota), so a Bing 429 from here
      // is not about this site. To reach Bing directly, submit from a normal connection (see README) or Bing Webmaster Tools.
      const out = {};
      for (const ep of ["https://api.indexnow.org/indexnow", "https://searchadvisor.naver.com/indexnow", "https://yandex.com/indexnow", "https://www.bing.com/indexnow"]) {
        try {
          const r = await fetch(ep, { method: "POST", headers: { "content-type": "application/json; charset=utf-8" }, body });
          out[ep] = r.ok ? r.status : `${r.status} ${(await r.text()).replace(/\s+/g, " ").slice(0, 120)}`;
        } catch (e) { out[ep] = String(e).slice(0, 80); }
      }
      const accepted = Object.values(out).some((v) => v === 200 || v === 202);
      return json({ submitted: urlList.length, accepted, results: out,
        note: accepted ? "Accepted by at least one IndexNow engine; engines share submissions." : "No engine accepted; retry later." });
    }
    if (path === "/api/config") {
      const pv = provider(env), out = { payOnline: !!pv, provider: pv };
      if (pv === "paypal") { out.clientId = env.PAYPAL_CLIENT_ID; out.currency = "USD"; out.usdRate = await usdRate(env); out.mode = await paypalMode(env); out.card = env.PAYPAL_CARD === "on"; }
      return json(out);
    }
    if (path === "/api/paypal/capture" && req.method === "POST") {
      try { return await paypalCapture(req, env); } catch (e) { console.error(e); return json({ error: "Payment could not be completed: " + String(e.message || e).slice(0, 160) }, 502); }
    }
    if (path === "/api/stripe/webhook" && req.method === "POST") return stripeWebhook(req, env);
    if (path === "/api/pay-status") {
      const b = await env.DB.prepare("SELECT id, status, total, date, time, option_name, item, pay_ref FROM bookings WHERE id = ?").bind(url.searchParams.get("id") || "").first();
      if (!b || !b.pay_ref || b.pay_ref !== url.searchParams.get("s")) return json({ error: "Not found" }, 404);
      return json({ id: b.id, status: b.status, total: b.total, date: b.date, time: b.time, option: b.option_name });
    }
    if (path === "/api/pay-cancel" && req.method === "POST") {
      let f = {}; try { f = await req.json(); } catch {}
      const b = await env.DB.prepare("SELECT id, status, pay_ref FROM bookings WHERE id = ?").bind(String(f.id || "")).first();
      if (!b || b.pay_ref !== f.s) return json({ error: "Not found" }, 404);
      if (b.status === "awaiting_payment") { if (b.pay_ref.startsWith("cs_")) { try { await stripe(env, `checkout/sessions/${b.pay_ref}/expire`, {}); } catch (e) { console.error(e); } } await release(env, b.id); }
      return json({ ok: true });
    }
    if (path === "/api/book") {
      if (req.method !== "POST") return json({ error: "Method not allowed" }, 405);
      try { await sweep(env); return await book(req, env, url.origin); } catch (e) { console.error(e); return json({ error: "Something went wrong. Please try again or email info@ktravelkit.com." }, 500); }
    }
    if (path.startsWith("/api/")) return json({ error: "Not found" }, 404);
    // Plain-text summary for AI assistants, always from the live product data.
    if (path === "/llms.txt") {
      let S; try { S = await site(env); } catch (e) { console.error(e); S = { products: PRODUCTS }; }
      return new Response(llmsTxt(live(S)), { headers: { "content-type": "text/plain; charset=utf-8", "cache-control": "public, max-age=3600" } });
    }
    if (req.method !== "GET" && req.method !== "HEAD") return env.ASSETS.fetch(req);

    // Pages: only HTML is rewritten, and only when something has been saved in /admin.
    const isPage = !/\.[a-z0-9]+$/i.test(path) || path.endsWith(".html");
    if (!isPage) return env.ASSETS.fetch(req);
    let S;
    try { S = await site(env); } catch (e) { console.error(e); return env.ASSETS.fetch(req); }
    const pm = path.match(/^\/p-([a-z0-9-]+?)(?:\.html)?\/?$/);
    // Product pages always go through productPage (saved data or the built-in defaults), so the structured data is always there.
    if (pm) {
      if (S.products.some((p) => p.slug === pm[1] && p.hidden)) { const nf = await env.ASSETS.fetch(new Request(url.origin + "/404.html")); return new Response(nf.body, { status: 404, headers: nf.headers }); }
      try { const r = await productPage(req, env, S, pm[1], url); if (r) return r; } catch (e) { console.error(e); }
    }
    const res = await env.ASSETS.fetch(req);
    if (!S.saved || !(res.headers.get("content-type") || "").includes("text/html")) return res;
    try { return rewrite(new Response(res.body, res), S, path); } catch (e) { console.error(e); return res; }
  },
};

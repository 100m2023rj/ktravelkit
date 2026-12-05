// K-Travel Kit Worker: serves the static site from ./public and a small booking API.
//   GET  /api/stock?item=<slug>   -> { left: { "YYYY-MM-DD": n, ... } } for dates that have bookings or a custom cap
//   POST /api/book                -> records the booking, takes one unit of stock for that date, emails the owner
// Stock lives in D1 (binding DB). A date's capacity is stock.cap if set, else the product's stockPerDay.
import { EmailMessage } from "cloudflare:email";
import PRODUCTS from "./products.json";

const KST = 9 * 3600e3;
const OWNER = "100m2023rj@gmail.com"; // verified Email Routing destination (info@ktravelkit.com forwards here)
const FROM = "booking@ktravelkit.com";
const INDEXNOW_KEY = "cd183977b2674659b8e9ef535561d46f";

const json = (data, status = 200) =>
  new Response(JSON.stringify(data), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });

function kstToday(now = Date.now()) { return new Date(now + KST).toISOString().slice(0, 10); }
function addDays(iso, n) { const d = new Date(iso + "T00:00:00Z"); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); }
// Booking for `date` closes at P.cutoff (HH:MM, Korea time) on the day before.
function isClosed(P, date, now = Date.now()) {
  const [h, m] = (P.cutoff || "23:59").split(":").map(Number);
  const dl = Date.parse(addDays(date, -1) + "T00:00:00Z") + (h * 60 + m) * 60e3 - KST;
  return now >= dl;
}
const clean = (s, max = 300) => String(s ?? "").replace(/[\r\n]+/g, " ").trim().slice(0, max);
const won = (n) => "₩" + Number(n).toLocaleString("en-US");

async function leftMap(env, P) {
  const { results } = await env.DB.prepare("SELECT date, booked, cap FROM stock WHERE item = ? AND date >= ?").bind(P.slug, kstToday()).all();
  const left = {};
  for (const r of results) left[r.date] = Math.max(0, (r.cap ?? P.stockPerDay) - r.booked);
  return left;
}

function b64(s) { const b = new TextEncoder().encode(s); let x = ""; for (const c of b) x += String.fromCharCode(c); return btoa(x); }
async function notify(env, b, P) {
  const lines = [
    `New booking ${b.id}`, "",
    `Product: ${P.name}`, `Option: ${b.option}`, `Add-ons: ${b.addons || "-"}`,
    `Date: ${b.date}   Pickup time: ${b.time || "-"} KST`, `People: ${b.people}`, `Total: ${won(b.total)}`, "",
    `Name: ${b.name}`, `Email: ${b.email}`, `Reply on: ${b.channel}${b.contact ? " (" + b.contact + ")" : ""}`, `Notes: ${b.notes || "-"}`, "",
    `Cars left on ${b.date}: ${b.left}`, "",
    "Next step: send the payment link to the customer on the messenger above.",
  ];
  const subject = `[Booking ${b.id}] ${b.date} ${b.option}`;
  const body = b64(lines.join("\r\n")).replace(/.{76}/g, "$&\r\n");
  const raw = [
    `From: K-Travel Kit Bookings <${FROM}>`, `To: ${OWNER}`, `Reply-To: ${clean(b.email, 120)}`,
    `Subject: =?UTF-8?B?${b64(subject)}?=`, `Message-ID: <${b.id}.${Date.now()}@ktravelkit.com>`,
    `Date: ${new Date().toUTCString()}`, "MIME-Version: 1.0", "Content-Type: text/plain; charset=UTF-8",
    "Content-Transfer-Encoding: base64", "", body,
  ].join("\r\n");
  await env.MAILER.send(new EmailMessage(FROM, OWNER, raw));
}

async function book(req, env) {
  let f; try { f = await req.json(); } catch { return json({ error: "Bad request" }, 400); }
  if (f.website) return json({ error: "Bad request" }, 400); // honeypot
  const P = PRODUCTS.find((p) => p.slug === f.item);
  if (!P) return json({ error: "Unknown product" }, 400);
  const o = P.options[+f.opt]; if (!o) return json({ error: "Unknown option" }, 400);
  const date = String(f.date || "");
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) return json({ error: "Pick a date" }, 400);
  const today = kstToday();
  if (date < today || date > addDays(today, P.horizonDays || 60)) return json({ error: "That date can't be booked online" }, 400);
  if (isClosed(P, date)) return json({ error: `Booking for ${date} closed at ${P.cutoff} Korea time the day before. Please pick a later date.`, code: "closed" }, 409);
  const time = String(f.time || "");
  if (P.mode === "slots") {
    if (!/^\d{2}:\d{2}$/.test(time)) return json({ error: "Pick a time" }, 400);
    const t = +time.slice(0, 2) * 60 + +time.slice(3), [oh, om] = P.open.split(":").map(Number), [ch, cm] = P.close.split(":").map(Number);
    if (t < oh * 60 + om || t > ch * 60 + cm - (o.hours || 0) * 60) return json({ error: "That time is outside service hours" }, 400);
  }
  const people = Math.max(1, Math.min(P.maxPeople || 8, parseInt(f.people, 10) || 1));
  const adds = String(f.add || "").split(".").filter((x) => x !== "" && P.addons?.[+x]).map((x) => P.addons[+x]);
  const total = (P.perGroup ? o.price : o.price * people) + adds.reduce((s, a) => s + a.price, 0);
  const name = clean(f.name, 80), email = clean(f.email, 120);
  if (!name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return json({ error: "Please enter your name and a valid email" }, 400);

  // Take one unit of stock atomically: the update only happens while booked < capacity.
  const cap = P.stockPerDay;
  await env.DB.prepare("INSERT OR IGNORE INTO stock (item, date, booked) VALUES (?, ?, 0)").bind(P.slug, date).run();
  const r = await env.DB.prepare("UPDATE stock SET booked = booked + 1 WHERE item = ? AND date = ? AND booked < COALESCE(cap, ?)").bind(P.slug, date, cap).run();
  if (!r.meta.changes) return json({ error: `Sorry, ${date} just sold out. Please pick another date.`, code: "soldout" }, 409);

  const id = "KTK-" + today.replace(/-/g, "").slice(2) + "-" + crypto.randomUUID().slice(0, 4).toUpperCase();
  const b = {
    id, option: o.name, addons: adds.map((a) => `${a.name} (+${won(a.price)})`).join(", "), date, time, people, total,
    name, email, channel: clean(f.channel, 20) || "Email", contact: clean(f.contact, 80), notes: clean(f.notes, 1000),
  };
  await env.DB.prepare("INSERT INTO bookings (id, item, option_name, addons, date, time, people, total, name, email, channel, contact, notes, status, created_at) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?, 'pending', ?)")
    .bind(id, P.slug, b.option, b.addons, date, time, people, total, name, email, b.channel, b.contact, b.notes, new Date().toISOString()).run();
  const row = await env.DB.prepare("SELECT booked, cap FROM stock WHERE item = ? AND date = ?").bind(P.slug, date).first();
  b.left = Math.max(0, (row.cap ?? cap) - row.booked);
  let mailed = true;
  try { await notify(env, b, P); } catch (e) { mailed = false; console.error("email failed", e); }
  return json({ ok: true, id, total, left: b.left, mailed });
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === "/api/stock" && req.method === "GET") {
      const P = PRODUCTS.find((p) => p.slug === url.searchParams.get("item"));
      if (!P) return json({ error: "Unknown product" }, 404);
      return json({ left: await leftMap(env, P), stockPerDay: P.stockPerDay });
    }
    // Tell IndexNow search engines (Bing, Yandex, Naver, Seznam) about every URL in the sitemap.
    if (url.pathname === "/api/indexnow" && req.method === "GET") {
      const sm = await (await env.ASSETS.fetch(new Request(url.origin + "/sitemap.xml"))).text();
      const urlList = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
      const body = JSON.stringify({ host: "ktravelkit.com", key: INDEXNOW_KEY, keyLocation: `https://ktravelkit.com/${INDEXNOW_KEY}.txt`, urlList });
      const out = {};
      for (const ep of ["https://searchadvisor.naver.com/indexnow", "https://yandex.com/indexnow", "https://www.bing.com/indexnow"]) {
        try { const r = await fetch(ep, { method: "POST", headers: { "content-type": "application/json; charset=utf-8" }, body }); out[ep] = r.status; }
        catch (e) { out[ep] = String(e).slice(0, 80); }
      }
      return json({ submitted: urlList.length, results: out });
    }
    if (url.pathname === "/api/book") {
      if (req.method !== "POST") return json({ error: "Method not allowed" }, 405);
      try { return await book(req, env); } catch (e) { console.error(e); return json({ error: "Something went wrong. Please try again or email info@ktravelkit.com." }, 500); }
    }
    return env.ASSETS.fetch(req);
  },
};

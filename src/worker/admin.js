// /api/admin/*: the owner's editor. One password (Worker secret ADMIN_PASSWORD), a signed cookie for 7 days.
import { kstToday, addDays } from "./rules.js";
import { checkVoucher } from "./voucher.js";
import { xlsx } from "./xlsx.js";

const COOKIE = "ktk_admin";
const WEEK = 7 * 86400;
const enc = new TextEncoder();
const json = (data, status = 200, headers = {}) =>
  new Response(JSON.stringify(data), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", ...headers } });

async function hmac(secret, msg) {
  const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", key, enc.encode(msg));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
function same(a, b) { if (a.length !== b.length) return false; let x = 0; for (let i = 0; i < a.length; i++) x |= a.charCodeAt(i) ^ b.charCodeAt(i); return x === 0; }
function cookie(req, name) { const m = (req.headers.get("cookie") || "").match(new RegExp("(?:^|; )" + name + "=([^;]+)")); return m ? m[1] : ""; }

export async function isAdmin(req, env) {
  if (!env.ADMIN_PASSWORD) return false;
  const [exp, sig] = cookie(req, COOKIE).split(".");
  if (!exp || !sig || Date.now() / 1000 > +exp) return false;
  return same(sig, await hmac(env.ADMIN_PASSWORD, "admin." + exp));
}

// ---------- content (D1) ----------
export async function getContent(env, key) {
  const row = await env.DB.prepare("SELECT value FROM content WHERE key = ?").bind(key).first();
  return row ? JSON.parse(row.value) : null;
}
async function putContent(env, key, value) {
  const v = JSON.stringify(value), at = new Date().toISOString();
  const old = await env.DB.prepare("SELECT value FROM content WHERE key = ?").bind(key).first();
  const batch = [env.DB.prepare("INSERT INTO content (key, value, updated_at) VALUES (?, ?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value, updated_at = excluded.updated_at").bind(key, v, at)];
  if (old) batch.push(env.DB.prepare("INSERT INTO content_history (key, value, at) VALUES (?, ?, ?)").bind(key, old.value, at));
  await env.DB.batch(batch);
  return at;
}

// ---------- validation ----------
const SLUG = /^[a-z0-9][a-z0-9-]{1,59}$/, DATE = /^\d{4}-\d{2}-\d{2}$/, HM = /^\d{2}:\d{2}$/;
const int = (x, lo = 0, hi = 1e9) => { if (x === null || x === undefined || x === "") return null; const n = Math.round(Number(x)); return Number.isFinite(n) ? Math.max(lo, Math.min(hi, n)) : null; };
const str = (x, max = 2000) => String(x ?? "").trim().slice(0, max);
function checkProducts(list) {
  if (!Array.isArray(list)) throw "상품 목록 형식이 잘못됐어요";
  const seen = new Set();
  return list.map((p, i) => {
    const slug = str(p.slug, 60).toLowerCase();
    if (!SLUG.test(slug)) throw `${i + 1}번째 상품의 주소(slug)는 영어 소문자·숫자·-만 쓸 수 있어요`;
    if (seen.has(slug)) throw `주소 "${slug}"가 두 번 쓰였어요`; seen.add(slug);
    if (!str(p.name)) throw `${slug}: 상품 이름을 입력하세요`;
    const types = (p.types || []).map((t) => ({ name: str(t.name, 40), note: str(t.note, 60) })).filter((t) => t.name).slice(0, 6);
    const options = (p.options || []).map((o) => {
      const base = { name: str(o.name, 120), dur: str(o.dur, 120), hours: int(o.hours, 0, 24) || 0, price: int(o.price), ...(int(o.was) ? { was: int(o.was) } : {}) };
      if (types.length > 1) { base.prices = types.map((_, i) => int((o.prices || [])[i] ?? (i ? null : o.price))); base.price = base.prices[0]; }
      return base;
    }).filter((o) => o.name);
    if (types.length > 1 && options.some((o) => o.prices.some((x) => x == null))) throw `${slug}: 가격 종류마다 금액을 모두 입력하세요`;
    if (!options.length || options.some((o) => o.price == null)) throw `${slug}: 옵션과 가격을 하나 이상 입력하세요`;
    const out = {
      slug, cat: ["do", "glow", "eat"].includes(p.cat) ? p.cat : "do", sub: str(p.sub, 80), name: str(p.name, 160), partner: str(p.partner, 120),
      area: str(p.area, 120), station: str(p.station, 120), badge: str(p.badge, 40), tint: str(p.tint, 20) || "#eef2f5", photo: str(p.photo, 500),
      photo_credit: str(p.photo_credit, 500), english: str(p.english, 60) || "English OK", about: str(p.about, 3000),
      good: (p.good || []).map((g) => str(g, 300)).filter(Boolean), details: (p.details || []).map((u) => str(u, 500)).filter(Boolean), gallery: (p.gallery || []).map((u) => str(u, 500)).filter(Boolean).slice(0, 20),
      types: types.length > 1 ? types : [], options, addons: (p.addons || []).map((a) => ({ name: str(a.name, 120), price: int(a.price) })).filter((a) => a.name && a.price != null),
      mode: p.mode === "date" ? "date" : "slots", open: HM.test(p.open) ? p.open : "09:00", close: HM.test(p.close) ? p.close : "18:00",
      slotMin: int(p.slotMin, 5, 240) || 60, lastStartBeforeClose: int(p.lastStartBeforeClose, 0, 1440) || 0, leadDays: int(p.leadDays, 0, 365) || 0, horizonDays: int(p.horizonDays, 1, 730) || 60,
      maxPeople: int(p.maxPeople, 1, 500) || 6, perGroup: types.length > 1 ? false : !!p.perGroup, unit: str(p.unit, 20), timeLabel: str(p.timeLabel, 80), pay: str(p.pay, 200),
      weekdays: (p.weekdays || []).map((d) => int(d, 0, 6)).filter((d) => d != null),
      startDate: DATE.test(p.startDate) ? p.startDate : "", endDate: DATE.test(p.endDate) ? p.endDate : "",
      closedDates: (p.closedDates || []).filter((d) => DATE.test(d)),
      cutoffDays: p.cutoffDays === "" || p.cutoffDays == null ? null : int(p.cutoffDays, 0, 60), cutoff: HM.test(p.cutoff) ? p.cutoff : "18:00",
      stockPerDay: p.stockPerDay === "" || p.stockPerDay == null ? null : int(p.stockPerDay, 0, 100000),
      hidden: !!p.hidden, payNow: p.payNow !== false,
      voucherMeet: str(p.voucherMeet, 400), voucherNote: str(p.voucherNote, 800),
    };
    if (out.cutoffDays == null) delete out.cutoffDays;
    if (p.slots && p.slots.length) out.slots = p.slots.filter((t) => HM.test(t));
    if (out.slots && p.slotNames && typeof p.slotNames === "object") {
      const names = {}; out.slots.forEach((t) => { const v = str(p.slotNames[t], 80); if (v) names[t] = v; });
      if (Object.keys(names).length) out.slotNames = names;
    }
    return out;
  });
}
function checkDeals(list) {
  if (!Array.isArray(list)) throw "할인 목록 형식이 잘못됐어요";
  return list.map((d, i) => {
    const now = int(d.now);
    if (!str(d.title) || now == null) throw `${i + 1}번째 할인: 제목과 할인가를 입력하세요`;
    return { city: ["seoul", "busan", "jeju"].includes(d.city) ? d.city : "seoul", cat: ["tour", "beauty", "hanbok", "activity"].includes(d.cat) ? d.cat : "tour",
      title: str(d.title, 160), where: str(d.where, 160), when: str(d.when, 160), now, ...(int(d.was) ? { was: int(d.was) } : {}), from: !!d.from,
      ...(int(d.left) ? { left: int(d.left), unit: str(d.unit, 20) || "spots" } : {}), book_by: str(d.book_by, 40) || "rolling", url: str(d.url, 500) || "last-minute-deals.html" };
  });
}
function checkPhotos(map) {
  const out = {};
  for (const [k, v] of Object.entries(map || {})) if (/^img\/[a-z0-9-]+\.(jpg|png|webp)$/.test(k) && /^\/media\/[a-z0-9-]+$/.test(v)) out[k] = v;
  return out;
}
const CHECK = { products: checkProducts, deals: checkDeals, photos: checkPhotos, voucher: checkVoucher };

// ---------- routes ----------
// ---------- bookings: filter + Excel ----------
const LIMIT = 2000, DAY = /^\d{4}-\d{2}-\d{2}$/;
const STATUS_KO = { paid: "결제 완료", confirmed: "확정", pending: "확인 필요", awaiting_payment: "결제 중", expired: "결제 안 됨" };
async function findBookings(env, q) {
  const where = [], args = [];
  const by = q.get("by") === "booked" ? "booked" : "travel";
  const day = by === "booked" ? "date(datetime(created_at, '+9 hours'))" : "date";
  const from = q.get("from") || "", to = q.get("to") || "";
  if (DAY.test(from)) { where.push(`${day} >= ?`); args.push(from); }
  if (DAY.test(to)) { where.push(`${day} <= ?`); args.push(to); }
  const st = q.get("status") || "active";
  if (st === "active") where.push("status IN ('paid', 'confirmed', 'pending')");
  else if (STATUS_KO[st]) { where.push("status = ?"); args.push(st); }
  const s = (q.get("q") || "").trim().slice(0, 80);
  if (s) { where.push("(id LIKE ? OR name LIKE ? OR email LIKE ? OR contact LIKE ?)"); const l = `%${s}%`; args.push(l, l, l, l); }
  const order = by === "booked" ? "created_at DESC" : "date ASC, time ASC, created_at ASC";
  const sql = `SELECT * FROM bookings ${where.length ? "WHERE " + where.join(" AND ") : ""} ORDER BY ${order} LIMIT ${LIMIT}`;
  return (await env.DB.prepare(sql).bind(...args).all()).results || [];
}
// "Option (2 Adult, 1 Child) · Pickup: X" -> option, counts, pickup (older bookings only kept the text).
export function splitOption(r) {
  let counts = null, base = r.option_base || "", pickup = r.pickup || "";
  try { if (r.counts_json) counts = JSON.parse(r.counts_json); } catch {}
  let s = String(r.option_name || "");
  const pm = / · Pickup: (.+)$/.exec(s); if (pm) { if (!pickup) pickup = pm[1]; s = s.slice(0, pm.index); }
  const cm = /\s\((\d+ [^()]+?(?:, \d+ [^()]+?)*)\)$/.exec(s);
  if (cm) { if (!counts) { counts = {}; cm[1].split(", ").forEach((x) => { const m = /^(\d+) (.+)$/.exec(x); if (m) counts[m[2]] = +m[1]; }); } s = s.slice(0, cm.index); }
  return { option: base || s, counts: counts || {}, pickup };
}
const kst = (iso) => { const t = Date.parse(iso || ""); return isNaN(t) ? "" : new Date(t + 9 * 3600e3).toISOString().replace("T", " ").slice(0, 16); };
function exportXlsx(rows, q) {
  const types = []; rows.forEach((r) => Object.keys(r.counts).forEach((k) => { if (!types.includes(k)) types.push(k); }));
  const order = ["Adult", "Child", "Infant"]; types.sort((a, b) => (order.indexOf(a) + 1 || 9) - (order.indexOf(b) + 1 || 9));
  const cols = [
    { title: "예약번호", width: 18 }, { title: "상태", width: 11 }, { title: "예약한 날짜", width: 12 }, { title: "예약한 시각 (KST)", width: 17 },
    { title: "여행 날짜", width: 12 }, { title: "출발·이용 시간", width: 12 }, { title: "상품", width: 30 }, { title: "옵션", width: 40 }, { title: "탑승 장소", width: 30 },
    ...types.map((t) => ({ title: `수량: ${t}`, width: 11 })), { title: "총 인원", width: 9 }, { title: "추가 옵션", width: 24 },
    { title: "금액 (원)", width: 13, money: true }, { title: "결제 금액", width: 13 }, { title: "결제 정보", width: 26 },
    { title: "이름", width: 18 }, { title: "이메일", width: 28 }, { title: "연락 방법", width: 11 }, { title: "연락처", width: 20 }, { title: "요청사항", width: 36 }, { title: "바우처 보낸 시각 (KST)", width: 19 },
  ];
  const data = rows.map((r) => {
    const at = kst(r.created_at);
    return [r.id, STATUS_KO[r.status] || r.status, at.slice(0, 10), at, r.date, r.time || "", r.product, r.option, r.pickup,
      ...types.map((t) => r.counts[t] ?? 0), Number(r.people) || 0, r.addons || "", Number(r.total) || 0, r.pay_amount || "", r.pay_status || "",
      r.name, r.email, r.channel, r.contact, r.notes || "", kst(r.voucher_at)];
  });
  const by = q.get("by") === "booked" ? "예약일" : "여행일";
  const range = [q.get("from"), q.get("to")].filter((d) => DAY.test(d || "")).join("_") || "전체";
  const name = `KTK-예약-${by}-${range}.xlsx`;
  return new Response(xlsx("예약", cols, data), { headers: {
    "content-type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "cache-control": "no-store",
    "content-disposition": `attachment; filename="KTK-bookings.xlsx"; filename*=UTF-8''${encodeURIComponent(name)}` } });
}

export async function adminApi(req, env, url, defaults, V = {}) {
  const path = url.pathname.slice("/api/admin".length);
  if (path === "/login" && req.method === "POST") {
    if (!env.ADMIN_PASSWORD) return json({ error: "아직 비밀번호가 없어요. Cloudflare에서 ADMIN_PASSWORD를 먼저 추가하세요." }, 503);
    const ip = req.headers.get("cf-connecting-ip") || "?", rk = "rl:" + ip;
    const tries = +(await env.MEDIA.get(rk)) || 0;
    if (tries >= 8) return json({ error: "로그인 시도가 너무 많아요. 15분 뒤에 다시 해 주세요." }, 429);
    let f = {}; try { f = await req.json(); } catch {}
    const ok = same(await hmac("pw", String(f.password || "")), await hmac("pw", env.ADMIN_PASSWORD));
    if (!ok) { await env.MEDIA.put(rk, String(tries + 1), { expirationTtl: 900 }); return json({ error: "비밀번호가 맞지 않아요" }, 401); }
    await env.MEDIA.delete(rk);
    const exp = Math.floor(Date.now() / 1000) + WEEK;
    const val = `${exp}.${await hmac(env.ADMIN_PASSWORD, "admin." + exp)}`;
    return json({ ok: true }, 200, { "set-cookie": `${COOKIE}=${val}; Path=/; Max-Age=${WEEK}; HttpOnly; Secure; SameSite=Strict` });
  }
  if (path === "/logout") return json({ ok: true }, 200, { "set-cookie": `${COOKIE}=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Strict` });
  if (!(await isAdmin(req, env))) return json({ error: "로그인이 필요해요", login: true }, 401);
  // Same-site check for anything that changes data.
  if (req.method !== "GET") { const o = req.headers.get("origin"); if (o && o !== url.origin) return json({ error: "Bad origin" }, 403); }

  if (path === "/data" && req.method === "GET") {
    const out = {};
    for (const k of Object.keys(CHECK)) { const v = await getContent(env, k); out[k] = v ?? defaults[k]; out[k + "Saved"] = v != null; }
    out.photoSlots = defaults.photoSlots;
    return json(out);
  }
  const m = path.match(/^\/data\/(products|deals|photos|voucher)$/);
  if (m && req.method === "PUT") {
    let v; try { v = CHECK[m[1]](await req.json()); } catch (e) { return json({ error: typeof e === "string" ? e : "저장할 수 없는 형식이에요" }, 400); }
    return json({ ok: true, saved: await putContent(env, m[1], v), value: v });
  }
  if (path === "/upload" && req.method === "POST") {
    const fd = await req.formData(), file = fd.get("file");
    if (!file || typeof file === "string") return json({ error: "파일이 없어요" }, 400);
    if (!/^image\/(jpeg|png|webp|gif)$/.test(file.type)) return json({ error: "JPG, PNG, WEBP, GIF만 올릴 수 있어요" }, 400);
    if (file.size > 15 * 1024 * 1024) return json({ error: "15MB보다 작은 파일만 올릴 수 있어요" }, 400);
    const id = crypto.randomUUID();
    await env.MEDIA.put("m:" + id, await file.arrayBuffer(), { metadata: { type: file.type, name: str(file.name, 120), at: new Date().toISOString() } });
    return json({ ok: true, url: "/media/" + id });
  }
  if (path === "/stock" && req.method === "GET") {
    const item = url.searchParams.get("item"), from = url.searchParams.get("from") || kstToday(), to = url.searchParams.get("to") || addDays(from, 62);
    const { results } = await env.DB.prepare("SELECT date, booked, cap FROM stock WHERE item = ? AND date >= ? AND date <= ?").bind(item, from, to).all();
    return json({ rows: results });
  }
  if (path === "/stock" && req.method === "PUT") {
    let f = {}; try { f = await req.json(); } catch {}
    if (!SLUG.test(f.item || "") || !DATE.test(f.date || "")) return json({ error: "상품과 날짜를 확인하세요" }, 400);
    const cap = f.cap === null || f.cap === "" ? null : int(f.cap, 0, 100000);
    await env.DB.prepare("INSERT INTO stock (item, date, booked, cap) VALUES (?, ?, 0, ?) ON CONFLICT(item, date) DO UPDATE SET cap = excluded.cap").bind(f.item, f.date, cap).run();
    return json({ ok: true });
  }
  if ((path === "/bookings" || path === "/bookings/export") && req.method === "GET") {
    const rows = await findBookings(env, url.searchParams);
    const names = {}; ((V.products ? await V.products(env) : defaults.products) || []).forEach((p) => { names[p.slug] = p.name; });
    rows.forEach((r) => { Object.assign(r, splitOption(r)); r.product = names[r.item] || r.item; });
    if (path === "/bookings") return json({ rows, more: rows.length >= LIMIT });
    return exportXlsx(rows, url.searchParams);
  }
  // vouchers
  const pdf = (bytes, name) => new Response(bytes, { headers: { "content-type": "application/pdf", "content-disposition": `inline; filename="${name}.pdf"`, "cache-control": "no-store" } });
  if (path === "/voucher/preview" && req.method === "POST") {
    let f = {}; try { f = await req.json(); } catch {}
    return pdf(await V.preview(env, checkVoucher(f.template), String(f.item || "")), "voucher-preview");
  }
  if (path === "/voucher/pdf" && req.method === "GET") {
    const r = await V.pdfFor(env, url.searchParams.get("id") || "");
    return r ? pdf(r.bytes, r.id) : json({ error: "예약을 찾을 수 없어요" }, 404);
  }
  if (path === "/voucher/send" && req.method === "POST") {
    let f = {}; try { f = await req.json(); } catch {}
    const row = await env.DB.prepare("SELECT status FROM bookings WHERE id = ?").bind(String(f.id || "")).first();
    if (!row) return json({ error: "예약을 찾을 수 없어요" }, 404);
    if (row.status === "awaiting_payment" || row.status === "expired") return json({ error: "결제가 끝나지 않은 예약이에요" }, 400);
    if (row.status === "pending") await env.DB.prepare("UPDATE bookings SET status = 'confirmed' WHERE id = ?").bind(String(f.id)).run();
    const r = await V.send(env, String(f.id));
    return r.ok ? json({ ok: true, at: r.at }) : json({ error: r.error }, 502);
  }
  return json({ error: "Not found" }, 404);
}

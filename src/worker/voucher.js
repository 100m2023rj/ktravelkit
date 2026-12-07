// Booking confirmation voucher: the owner designs it in /admin (content key "voucher"), the Worker draws the PDF and emails it.
import { Doc, width, jpegInfo } from "./pdf.js";

export const VOUCHER_DEFAULT = {
  auto: true,
  company: "K-Travel Kit",
  tagline: "Korea travel, booked by locals",
  title: "Booking Confirmation",
  color: "#C8172B",
  logo: "",
  contact: "info@ktravelkit.com · ktravelkit.com",
  howTo: "Show this voucher on your phone or printed to the staff on the day. Please arrive 10 minutes early with the lead traveler's passport or ID.",
  policy: "Free cancellation up to 24 hours before your booking time, unless the product page says otherwise. To cancel or change, email info@ktravelkit.com with your booking number.",
  help: "Need help on the day? Email info@ktravelkit.com or message us on the messenger you chose when booking.",
  footer: "Thank you for booking with K-Travel Kit. Have a wonderful time in Korea!",
  show: { lead: true, email: true, contact: true, guests: true, price: true, payment: true, place: true },
  subject: "Booking confirmed: {product} on {date} ({id})",
  message: "Hi {name},\n\nThank you for booking with K-Travel Kit! Your booking {id} is confirmed.\n\n{product}\n{option}\n{date} {time}\n\nYour voucher is attached as a PDF. Please show it on the day.\n\nSee you in Korea,\nK-Travel Kit",
  bccOwner: false,
};
const SHOW_KEYS = Object.keys(VOUCHER_DEFAULT.show);
const s = (x, max) => String(x ?? "").replace(/\r/g, "").trim().slice(0, max);
const d = (v, k, max) => s(v[k] === undefined ? VOUCHER_DEFAULT[k] : v[k], max); // missing -> default, emptied -> empty
export function checkVoucher(v) {
  v = v || {};
  const D = VOUCHER_DEFAULT, show = {};
  SHOW_KEYS.forEach((k) => { show[k] = v.show ? !!v.show[k] : D.show[k]; });
  const out = {
    auto: v.auto !== false, company: s(v.company, 60) || D.company, tagline: d(v, "tagline", 90), title: s(v.title, 40) || D.title,
    color: /^#[0-9a-f]{6}$/i.test(v.color || "") ? v.color : D.color, logo: /^\/media\/[a-z0-9-]+$/.test(v.logo || "") ? v.logo : "",
    contact: d(v, "contact", 120), howTo: d(v, "howTo", 500), policy: d(v, "policy", 500), help: d(v, "help", 300), footer: d(v, "footer", 160), show,
    subject: s(v.subject, 150).replace(/\n/g, " ") || D.subject, message: s(v.message, 2000) || D.message, bccOwner: !!v.bccOwner,
  };
  return out;
}

const DOW = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
export function niceDate(iso) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || ""); if (!m) return iso || "";
  const d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  return `${DOW[d.getUTCDay()]}, ${+m[3]} ${MON[+m[2] - 1]} ${m[1]}`;
}
const won = (n) => "KRW " + Number(n || 0).toLocaleString("en-US");
export function fill(t, b, P) {
  const map = { name: b.name || "", id: b.id, product: P.name || b.item, option: b.option_name || "", date: niceDate(b.date), time: b.time ? b.time + " (Korea time)" : "", total: won(b.total) };
  return String(t || "").replace(/\{(\w+)\}/g, (m, k) => (k in map ? map[k] : m));
}
function payLine(b, P) {
  if (b.status === "paid") {
    const how = /paypal/i.test(b.pay_status || "") ? "PayPal" : "card";
    return `Paid ${won(b.total)}${b.pay_amount ? " (" + b.pay_amount.replace("USD ", "US$") + ")" : ""} by ${how}`;
  }
  return `${won(b.total)} · ${P.pay || "pay at the shop"}`;
}

// b: a bookings row (snake_case, as stored). P: the product. logo: JPEG bytes or null.
export function voucherPdf(T, b, P, logo, fs = 10) {
  const d = new Doc(), M = 40, R = d.W - M, C = T.color;
  // header band
  d.rect(0, 0, d.W, 104, C);
  let lx = M;
  const li = logo && jpegInfo(logo);
  if (li) {
    // logo in a white box, at most 120 x 52
    const k = Math.min(120 / li.w, 52 / li.h), w = li.w * k, h = li.h * k;
    d.rect(M, 52 - h / 2 - 6, w + 12, h + 12, "#ffffff", 8);
    d.image(logo, M + 6, 52 - h / 2, w, h);
    lx = M + w + 26;
  }
  d.text(lx, 30, T.company, { size: 22, bold: true, color: "#ffffff" });
  if (T.tagline) d.text(lx, 58, T.tagline, { size: 10, color: "#ffffff" });
  d.text(R, 30, T.title.toUpperCase(), { size: 11, bold: true, color: "#ffffff", align: "right" });
  d.text(R, 48, b.id, { size: 18, bold: true, color: "#ffffff", align: "right" });
  if (T.contact) d.text(R, 74, T.contact, { size: 9, color: "#ffffff", align: "right" });

  // status + product
  let y = 128;
  const st = b.status === "paid" ? "CONFIRMED · PAID" : "CONFIRMED";
  const sw = width(st, 9, true) + 20;
  d.rect(M, y, sw, 20, "#e8f6ec", 10); d.text(M + 10, y + 5.5, st, { size: 9, bold: true, color: "#1d7a3a" });
  y += 32;
  y = d.text(M, y, P.name || b.item, { size: 19, bold: true, maxW: R - M, lead: 1.2 });
  y = d.text(M, y + 2, b.option_name + (b.addons ? " + " + b.addons : ""), { size: 11.5, color: "#5b524e", maxW: R - M }) + 14;

  // detail grid
  const cells = [["Date", niceDate(b.date)], ["Time", b.time ? b.time + " (Korea time, KST)" : "Any time that day"]];
  if (T.show.guests) cells.push(["Guests", String(b.people)]);
  cells.push(["Booking no.", b.id]);
  if (T.show.lead) cells.push(["Lead traveler", b.name]);
  if (T.show.email) cells.push(["Email", b.email]);
  if (T.show.contact) cells.push(["Contact", (b.channel || "") + (b.contact ? ": " + b.contact : "")]);
  if (T.show.price || T.show.payment) cells.push([T.show.payment ? "Payment" : "Total", T.show.payment ? payLine(b, P) : won(b.total)]);
  const colW = (R - M - 16) / 2, top = y;
  const rows = Math.ceil(cells.length / 2), rowH = 44;
  d.rect(M, top, R - M, rows * rowH + 16, "#faf6f3", 12);
  cells.forEach(([k, v], i) => {
    const cx = M + 16 + (i % 2) * (colW + 0), cy = top + 12 + Math.floor(i / 2) * rowH;
    d.text(cx, cy, k.toUpperCase(), { size: 7.5, bold: true, color: "#8a7f7a" });
    d.text(cx, cy + 12, v, { size: 11, bold: true, maxW: colW - 20, lead: 1.15 });
  });
  y = top + rows * rowH + 16 + 20;

  const section = (title, body) => {
    if (!body) return;
    d.rect(M, y + 1, 3, 13, C);
    d.text(M + 10, y, title, { size: 11.5, bold: true });
    y = d.text(M + 10, y + 18 * fs / 10, body, { size: fs, color: "#3d3633", maxW: R - M - 10, lead: fs < 10 ? 1.3 : 1.45 }) + 14 * fs / 10;
  };
  if (T.show.place) {
    const where = [P.partner, P.area, P.station ? "Nearest: " + P.station : ""].filter(Boolean).join(" · ");
    section("Where", [P.voucherMeet, where].filter(Boolean).join("\n"));
  }
  section("Before you go", P.voucherNote);
  section("How to use this voucher", T.howTo);
  section("Cancellation", T.policy);
  section("Help", T.help);
  if (b.notes) section("Your notes", b.notes);

  // footer (if the text ran into it, draw again a bit smaller)
  const fy = d.H - 52;
  if (y > fy - 6 && fs > 7.6) return voucherPdf(T, b, P, logo, Math.round((fs - 0.8) * 10) / 10);
  d.line(M, fy, R, fy, "#e6ddd8");
  if (T.footer) d.text(M, fy + 12, T.footer, { size: 9, color: "#6d625d", maxW: R - M - 120 });
  d.text(R, fy + 12, "Issued " + new Date(Date.now() + 9 * 3600e3).toISOString().slice(0, 10), { size: 8, color: "#8a7f7a", align: "right" });
  return d.bytes(`${T.title} ${b.id}`);
}

const esc = (x) => String(x ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
export function voucherEmail(T, b, P) {
  const text = fill(T.message, b, P);
  const html = `<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.55;color:#1f1b1a;max-width:560px">`
    + `<div style="background:${T.color};color:#fff;padding:18px 22px;border-radius:12px 12px 0 0"><b style="font-size:20px">${esc(T.company)}</b><div style="font-size:13px;opacity:.9">${esc(T.title)} · ${esc(b.id)}</div></div>`
    + `<div style="border:1px solid #eee;border-top:0;padding:20px 22px;border-radius:0 0 12px 12px">${esc(text).replace(/\n/g, "<br>")}</div></div>`;
  return { subject: fill(T.subject, b, P), text, html };
}

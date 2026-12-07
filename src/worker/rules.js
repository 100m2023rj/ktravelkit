// Availability rules for a product, in Korea time. booking.js applies the same rules in the browser.
//   weekdays    [0..6] days it runs (0 = Sunday). Missing = every day. (Old field closedDays = days it doesn't.)
//   startDate / endDate   first / last date it can be booked (optional)
//   closedDates ["YYYY-MM-DD"] days off (old field: blackout)
//   cutoffDays + cutoff   booking for a date closes cutoffDays days before it at cutoff (HH:MM).
//                         0 = same day, 1 = the day before. Old products had cutoff only, meaning the day before.
//   leadDays    first bookable day = today + leadDays     horizonDays: last bookable day = today + horizonDays
//   stockPerDay units per date (null = no stock limit). Per-date overrides live in D1 stock.cap.
export const KST = 9 * 3600e3;
export function kstToday(now = Date.now()) { return new Date(now + KST).toISOString().slice(0, 10); }
export function addDays(iso, n) { const d = new Date(iso + "T00:00:00Z"); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); }
export function weekday(iso) { return new Date(iso + "T00:00:00Z").getUTCDay(); }

export function cutoffDays(P) { return P.cutoffDays != null ? +P.cutoffDays : (P.cutoff ? 1 : null); }
export function deadline(P, date) {
  const days = cutoffDays(P);
  if (days == null) return null;
  const [h, m] = (P.cutoff || "23:59").split(":").map(Number);
  return Date.parse(addDays(date, -days) + "T00:00:00Z") + (h * 60 + m) * 60e3 - KST;
}

// Why a date can't be booked ("" when it can, apart from stock).
export function offReason(P, date, now = Date.now()) {
  const today = kstToday(now);
  if (date < addDays(today, P.leadDays || 0) || date > addDays(today, P.horizonDays || 60)) return "range";
  if (P.startDate && date < P.startDate) return "range";
  if (P.endDate && date > P.endDate) return "range";
  if (P.dates && P.dates.length && !P.dates.includes(date)) return "day";
  const wd = weekday(date);
  if (Array.isArray(P.weekdays) && P.weekdays.length && !P.weekdays.includes(wd)) return "day";
  if ((P.closedDays || []).includes(wd)) return "day";
  if ((P.closedDates || []).includes(date) || (P.blackout || []).includes(date)) return "day";
  const dl = deadline(P, date);
  if (dl != null && now >= dl) return "closed";
  return "";
}

export function cutoffText(P) {
  const d = cutoffDays(P);
  if (d == null) return "";
  const t = P.cutoff || "23:59";
  return d === 0 ? `until ${t} Korea time on the day` : d === 1 ? `until ${t} Korea time the day before` : `until ${t} Korea time, ${d} days before`;
}

// HTML pieces the Worker writes into pages, from what the admin page saved. Mirrors the Python templates.
import { cutoffText } from "./rules.js";

export const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
export const won = (n) => "₩" + Number(n || 0).toLocaleString("en-US");
const CAT_NAME = { glow: "Glow", do: "Do", eat: "Eat" };
const CAT_PAGE = { glow: "glow.html", do: "do.html", eat: "kfood.html" };
const DEAL_CAT = { tour: "Tours", beauty: "Hair & beauty", hanbok: "Hanbok rental", activity: "Activities" };
const CITY = { seoul: "Seoul", busan: "Busan", jeju: "Jeju" };

const PUBLIC_KEYS = ["slug", "name", "partner", "area", "options", "mode", "open", "close", "slotMin", "lastStartBeforeClose", "slots",
  "closedDays", "blackout", "closedDates", "weekdays", "startDate", "endDate", "leadDays", "horizonDays", "maxPeople", "addons", "dates",
  "cutoff", "cutoffDays", "stockPerDay", "perGroup", "unit", "timeLabel", "pay", "types", "payNow", "slotNames", "photo"];
export function publicProduct(p) { const o = {}; for (const k of PUBLIC_KEYS) if (p[k] !== undefined && p[k] !== null && p[k] !== "") o[k] = p[k]; return o; }
export const jsonScript = (id, data) => `<script type="application/json" id="${id}">${JSON.stringify(data).replace(/</g, "\\u003c")}</script>`;

const lowest = (p) => (p.options || []).reduce((a, o) => (!a || o.price < a.price ? o : a), null) || { price: 0 };

export function productTitle(p) { return `${p.name} in ${p.area} — book in English from ${won(lowest(p).price)} | K-Travel Kit`; }
export function productDesc(p) { return `${p.name}. ${p.area}. From ${won(lowest(p).price)}, book in English.`; }

export function productBody(p) {
  const lo = lowest(p);
  const was = lo.was ? `<div class="bk-was"><small>${p.unit ? "Usual price" : "Usual walk-in"}</small><s>${won(lo.was)}</s></div>` : "";
  const img = p.photo ? `<img src="${esc(p.photo)}" alt="${esc(p.name)}">` : '<span class="bk-ph-note">Partner photos coming soon</span>';
  const credit = p.photo_credit ? `<p class="bk-credit">${p.photo_credit}</p>` : "";
  const good = (p.good || []).map((g) => `<li>${esc(g)}</li>`).join("");
  const gallery = (p.gallery || []).length
    ? `<h2>Photos</h2><div class="bk-gallery">${p.gallery.map((u) => `<img src="${esc(u)}" alt="${esc(p.name)}" loading="lazy">`).join("")}</div>` : "";
  const details = (p.details || []).length
    ? `<h2>Details</h2><div class="bk-detail">${p.details.map((u) => `<img src="${esc(u)}" alt="" loading="lazy">`).join("")}</div>` : "";
  const cut = cutoffText(p);
  const legend = cut ? `Book up to ${p.horizonDays || 60} days ahead, ${cut}. Grey days are not available.` : "Grey days are closed or fully booked.";
  const cat = CAT_PAGE[p.cat] ? `<a href="${CAT_PAGE[p.cat]}">${CAT_NAME[p.cat]}</a> › ` : "";
  return `
<section id="bk" class="bk">
<div class="bk-hero" style="background:${esc(p.tint || "#eef2f5")}">${img}</div>${credit}
<div class="bk-head">
<p class="crumb">${cat}${esc(p.sub || "")}</p>
<div class="bk-tags">${p.badge ? `<span class="pc-badge">${esc(p.badge)}</span>` : ""}<i>Local price</i><i>${esc(p.english || "English OK")}</i></div>
<h1>${esc(p.name)}</h1>
<p class="bk-where">${esc(p.partner || "")} · ${esc(p.area || "")}${p.station ? " · " + esc(p.station) : ""}</p>
<div class="bk-price"><div><small>K-Travel Kit price</small><b>from ${won(lo.price)}</b>${p.unit ? `<small>per ${esc(p.unit)}</small>` : ""}</div>${was}</div>
<p>${esc(p.about || "")}</p>
</div>
<h2>1. Choose a service</h2>
<div id="bk-opts" class="bk-opts"></div>
<h2>2. Pick a date</h2>
<div class="bk-cal">
<div class="bk-cal-top"><button type="button" id="bk-prev" aria-label="Previous month">‹</button><b id="bk-month"></b><button type="button" id="bk-next" aria-label="Next month">›</button></div>
<div class="bk-dow"><span>S</span><span>M</span><span>T</span><span>W</span><span>T</span><span>F</span><span>S</span></div>
<div id="bk-days" class="bk-days"></div>
<p class="bk-legend">${legend}</p>
</div>
<div id="bk-times-wrap">
<h2>3. ${esc(p.timeLabel || "Pick a preferred time")}</h2>
<p class="bk-sub" id="bk-date-label"></p>
<div id="bk-times" class="bk-times"></div>
<p class="bk-sub">${p.unit ? "Times are Korea time (KST). We confirm the exact time with you the day before." : "This is a request: the shop confirms the exact time before your visit."}</p>
</div>
<div class="bk-people"><div><h2>People</h2><p class="bk-sub">Up to ${parseInt(p.maxPeople || 6, 10)} ${p.unit ? "per " + esc(p.unit) : "per request"}</p></div>
<div class="bk-step"><button type="button" id="bk-minus" aria-label="Fewer people">−</button><b id="bk-n">1</b><button type="button" id="bk-plus" aria-label="More people">+</button></div></div>
<div id="bk-addons"></div>
${good ? `<h2>Good to know</h2><ul>${good}</ul>` : ""}
${gallery}
${details}
<div class="bk-bar"><div><small id="bk-sum"></small><b id="bk-total"></b><small id="bk-hint" class="bk-hint"></small></div><a id="bk-go" class="qp-btn off" href="book.html" aria-disabled="true">Request booking</a></div>
</section>
${jsonScript("ktk-product", publicProduct(p))}
<script src="booking.js" defer></script>
`;
}

export function card(p) {
  const o = lowest(p);
  const img = p.photo ? `<img src="${esc(p.photo)}" alt="" loading="lazy">` : "";
  return `<a class="pc" href="p-${esc(p.slug)}.html"><div class="pc-img" style="background:${esc(p.tint || "#eef2f5")}">${img}${p.badge ? `<span class="pc-badge">${esc(p.badge)}</span>` : ""}</div>`
    + `<div class="pc-b"><small>${esc(p.sub || "")} · ${esc(p.area || "")}</small><b>${esc(p.name)}</b>`
    + `<span class="pc-price">from ${won(o.price)} ${o.was ? `<s>${won(o.was)}</s>` : ""}</span><span class="pc-tags"><i>Local price</i><i>${esc(p.english || "English OK")}</i></span></div></a>`;
}

const off = (d) => (d.was ? Math.round(100 * (1 - d.now / d.was)) : 0);
export function dealCard(d) {
  return `<article class="tour deal" data-cat="${esc(d.cat)}" data-until="${esc(d.book_by || "rolling")}">`
    + `<div class="meta"><span class="tag">${esc(DEAL_CAT[d.cat] || d.cat)}</span>${off(d) ? `<span class="tag off">−${off(d)}%</span>` : ""}`
    + (d.left ? `<span class="tag left">${esc(d.left)} ${esc(d.unit || "spots")} left</span>` : '<span class="tag left">Book any day</span>')
    + `</div><h3>${esc(d.title)}</h3><p>${esc(d.where)} · ${esc(d.when)}</p><p class="price">${d.was ? `<s>${won(d.was)}</s> ` : ""}<b>${d.from ? "from " : ""}${won(d.now)}</b></p><p class="cd"></p>`
    + `<div class="partner"><a href="${esc(d.url)}" rel="noopener">Book this deal</a></div></article>`;
}
export function sideDeals(deals) {
  return deals.slice(0, 3).map((d) => `<a class="sd" href="${esc(d.url)}">${off(d) ? `<span class="sd-off">−${off(d)}%</span>` : ""}<b>${esc(d.title)}</b><small>${esc(d.where)}</small>`
    + `<span class="sd-price">${d.was ? `<s>${won(d.was)}</s> ` : ""}<em>${d.from ? "from " : ""}${won(d.now)}</em></span><span class="sd-go">Book this deal →</span></a>`).join("");
}
export function cityDeals(deals, city) {
  const ds = deals.filter((d) => (d.city || "seoul") === city), name = CITY[city] || city;
  if (!ds.length) return `<div class="hc-band"><div class="hc-bt"><span class="hk">Last-minute deals</span><h2>No ${name} deals right now</h2></div><a class="hc-pill" href="last-minute-deals.html">See all deals →</a></div><p class="cd-sub">New unsold spots appear daily, cheaper because they start soon.</p>`;
  return `<div class="hc-band"><div class="hc-bt"><span class="hk">Big discounts</span><h2>${ds.length} ${name} deal${ds.length > 1 ? "s" : ""} starting soon</h2></div><a class="hc-pill" href="last-minute-deals.html">See all deals →</a></div><div class="cd-body"><div class="cards">${ds.map(dealCard).join("")}</div></div>`;
}
export function dealBadge(deals, city) {
  const n = deals.filter((d) => (d.city || "seoul") === city).length;
  return n ? `<span class="hd-deal">${n} last-minute deal${n > 1 ? "s" : ""}</span>` : "";
}

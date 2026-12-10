// HTML pieces the Worker writes into pages, from what the admin page saved. Mirrors the Python templates.
import { cutoffText } from "./rules.js";
import BIZ from "./business.json";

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

// ---------- search engines & AI answers ----------
// Facts per product that the /admin data does not hold. Every sentence here must be true AND shown on the page
// (the FAQ below is printed in productBody), or Google treats the structured data as spam.
const SITE = "https://ktravelkit.com", ORG_ID = SITE + "/#org";
export const SEO_EXTRA = {
  "seoul-private-car-charter": {
    title: "Seoul Private Car & Driver for up to 8",
  },
  "nami-island-shuttle": {
    title: "Seoul to Nami Island Shuttle Bus (Round Trip)",
    description: "Round-trip shuttle bus from Seoul to Nami Island. Pickup 07:00 Hongdae, 07:30 Myeong-dong, 07:40 Dongdaemun; back from the island at 16:00. From ₩25,000, Nami ticket + ferry option ₩42,600. Book in English.",
    destination: { name: "Nami Island", address: { addressLocality: "Chuncheon-si", addressRegion: "Gangwon-do", addressCountry: "KR" }, geo: { latitude: 37.7906, longitude: 127.5256 } },
    stopAddress: {
      "07:00": "Hongik Univ. Station Exit 4, Mapo-gu, Seoul",
      "07:30": "Myeong-dong Station Exit 2, Jung-gu, Seoul",
      "07:40": "Dongdaemun History & Culture Park Station, Jung-gu, Seoul",
    },
    returnTime: "16:00",
    faq: [
      ["How much is the Nami Island shuttle from Seoul?",
        "₩25,000 per seat for the round-trip shuttle only, or ₩42,600 for the shuttle plus the Nami Island ticket with the round-trip ferry. Children from 36 months pay the adult price; infants under 36 months ride and enter free."],
      ["Where and when does the bus pick up?",
        "07:00 at Hongik Univ. Station (Hongdae) Exit 4, 07:30 at Myeong-dong Station Exit 2, and 07:40 at Dongdaemun History & Culture Park Station. Please arrive 10 minutes early; the bus leaves on time."],
      ["What time does the bus return to Seoul?",
        "The return bus leaves Nami Island for Seoul at 16:00 Korea time. Please be back at the bus 10 minutes early. We message you the day before with the bus details."],
      ["Is the Nami Island entrance ticket included?",
        "Only in the ₩42,600 option, which includes Nami Island entry with the round-trip ferry. The ₩25,000 option is the shuttle only."],
      ["How late can I book, and can I cancel?",
        "Book by 18:00 Korea time the day before, up to 90 days ahead. Cancellation is free up to 24 hours before departure."],
      ["How do I pay?",
        "Online with PayPal when you book. Prices are set in Korean won; PayPal charges in US dollars at the day's rate, shown before you pay."],
    ],
  },
};
const extra = (p) => SEO_EXTRA[p.slug] || {};
const abs = (u) => (!u ? undefined : /^https?:\/\//.test(u) ? u : SITE + "/" + String(u).replace(/^\//, ""));
const CRUMB = { do: ["Do", "/do"], glow: ["Glow", "/glow"], eat: ["Eat", "/kfood"] };

export function productTitle(p) { return `${extra(p).title || p.name} from ${won(lowest(p).price)} | K-Travel Kit`; }
export function productDesc(p) { return extra(p).description || `${p.name}. ${p.area}. From ${won(lowest(p).price)}, book in English.`; }

function typesText(p, o) {
  if (!(p.types || []).length || !(o.prices || []).length) return "";
  return p.types.map((t, i) => (o.prices[i] === undefined ? "" :
    `${t.name}${t.note ? " (" + t.note.replace(/\s*·\s*free$/i, "") + ")" : ""}: ${o.prices[i] ? won(o.prices[i]) : "free"}`)).filter(Boolean).join(" · ");
}

// <script type="application/ld+json"> for a product page: seller, product with prices, pickup stops, breadcrumbs, FAQ.
export function productJsonLd(p) {
  const url = SITE + "/p-" + p.slug, x = extra(p);
  const images = [p.photo, ...(p.gallery || [])].filter(Boolean).slice(0, 6).map(abs);
  const opts = (p.options || []).filter((o) => Number(o.price) > 0), prices = opts.map((o) => Number(o.price));
  const offers = opts.map((o) => {
    const f = { "@type": "Offer", name: o.name, description: [o.dur, typesText(p, o)].filter(Boolean).join(". "),
      price: Number(o.price), priceCurrency: "KRW", availability: "https://schema.org/InStock", url, seller: { "@id": ORG_ID } };
    if (p.maxPeople) f.eligibleQuantity = { "@type": "QuantitativeValue", maxValue: Number(p.maxPeople), unitText: p.unit || "person" };
    if (o.was && o.was > o.price) f.priceSpecification = [
      { "@type": "UnitPriceSpecification", price: Number(o.price), priceCurrency: "KRW" },
      { "@type": "UnitPriceSpecification", priceType: "https://schema.org/StrikethroughPrice", price: Number(o.was), priceCurrency: "KRW" }];
    return f;
  });
  const product = {
    "@type": ["Product", "TouristTrip"], "@id": url + "#product", name: p.name, description: p.about, url,
    image: images.length ? images : undefined, sku: p.slug, brand: { "@id": ORG_ID }, provider: { "@id": ORG_ID },
    touristType: "Independent travellers visiting Korea", availableLanguage: ["en"],
    offers: offers.length === 1 ? offers[0] : offers.length ? { "@type": "AggregateOffer", priceCurrency: "KRW", lowPrice: Math.min(...prices),
      highPrice: Math.max(...prices), offerCount: offers.length, availability: "https://schema.org/InStock", url, offers } : undefined,
  };
  const dest = x.destination && { "@type": "TouristDestination", name: x.destination.name,
    address: { "@type": "PostalAddress", ...x.destination.address }, geo: x.destination.geo && { "@type": "GeoCoordinates", ...x.destination.geo } };
  const stops = Object.entries(p.slotNames || {}), addr = x.stopAddress || {};
  if (stops.length) {
    product.subTrip = stops.map(([t, name]) => ({ "@type": "BusTrip", name: `${p.name}: ${name} pickup`, departureTime: t + ":00+09:00",
      departureBusStop: { "@type": "BusStop", name, address: addr[t] }, arrivalBusStop: dest ? { "@type": "BusStop", name: dest.name + " ferry wharf" } : undefined }));
    product.itinerary = { "@type": "ItemList", numberOfItems: stops.length + (dest ? 1 : 0), itemListElement: [
      ...stops.map(([t, name], i) => ({ "@type": "ListItem", position: i + 1, item: { "@type": "Place", name: `${name} (pickup ${t} KST)`, address: addr[t] } })),
      ...(dest ? [{ "@type": "ListItem", position: stops.length + 1, item: dest }] : [])] };
  }
  if (x.returnTime) product.subTrip = (product.subTrip || []).concat({ "@type": "BusTrip", name: `${p.name}: return to Seoul`,
    departureTime: x.returnTime + ":00+09:00", departureBusStop: { "@type": "BusStop", name: dest ? dest.name + " ferry wharf" : "Return stop" },
    arrivalBusStop: { "@type": "BusStop", name: "Seoul" } });
  const crumb = CRUMB[p.cat];
  const graph = [
    orgLd(),
    product,
    { "@type": "BreadcrumbList", itemListElement: [
      { "@type": "ListItem", position: 1, name: "Home", item: SITE + "/" },
      ...(crumb ? [{ "@type": "ListItem", position: 2, name: crumb[0], item: SITE + crumb[1] }] : []),
      { "@type": "ListItem", position: crumb ? 3 : 2, name: p.name, item: url }] },
  ];
  if ((x.faq || []).length) graph.push({ "@type": "FAQPage", "@id": url + "#faq",
    mainEntity: x.faq.map(([q, a]) => ({ "@type": "Question", name: q, acceptedAnswer: { "@type": "Answer", text: a } })) });
  return `<script type="application/ld+json">${JSON.stringify({ "@context": "https://schema.org", "@graph": graph }).replace(/</g, "\\u003c")}</script>`;
}

// The business (src/worker/business.json, same source as the footer and homepage data in build.py).
function orgLd() {
  const o = { "@type": "TravelAgency", "@id": ORG_ID, name: BIZ.name, legalName: `${BIZ.legalName} (${BIZ.legalNameEn})`, alternateName: BIZ.legalNameEn,
    url: SITE + "/", email: BIZ.email, taxID: BIZ.brn, foundingDate: BIZ.foundingDate,
    identifier: { "@type": "PropertyValue", propertyID: "Korean business registration number", value: BIZ.brn },
    address: { "@type": "PostalAddress", streetAddress: BIZ.streetAddress, addressLocality: BIZ.addressLocality, addressRegion: BIZ.addressRegion, addressCountry: BIZ.addressCountry },
    areaServed: { "@type": "Country", name: "South Korea" }, availableLanguage: ["en"] };
  if (BIZ.phone) o.telephone = BIZ.phone;
  return o;
}

// Picture shown when the page is shared on KakaoTalk, WhatsApp, X…
export function productSocialMeta(p) {
  const img = abs(p.photo);
  return img ? `<meta property="og:image" content="${esc(img)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="${esc(img)}">` : "";
}

// Visible FAQ (same text as the FAQPage structured data).
export function productFaqHtml(p) {
  const faq = extra(p).faq || [];
  return faq.length ? `<h2 id="faq">FAQ</h2><div class="bk-faq">${faq.map(([q, a]) => `<details><summary>${esc(q)}</summary><p>${esc(a)}</p></details>`).join("")}</div>` : "";
}

// Plain-text summary for AI assistants (/llms.txt), built from the live products so prices never go stale.
export function llmsTxt(products) {
  const lines = ["# K-Travel Kit", "",
    "> Korea travel guide and booking site for foreign visitors (ktravelkit.com). English-speaking local team; prices in Korean won (KRW); online payment with PayPal.", "",
    "## Bookable products", ""];
  for (const p of products) {
    const x = extra(p), lo = lowest(p);
    lines.push(`### ${x.title || p.name}`, `- Page: ${SITE}/p-${p.slug}`, `- From ${won(lo.price)}${p.unit ? " per " + p.unit : ""}. ${p.area || ""}`.trim());
    for (const o of p.options || []) lines.push(`- Option: ${o.name}: ${won(o.price)}${o.dur ? " (" + o.dur + ")" : ""}`);
    for (const g of p.good || []) lines.push(`- ${g}`);
    for (const [q, a] of x.faq || []) lines.push(`- Q: ${q} A: ${a}`);
    lines.push("");
  }
  lines.push("## Guides", "", `- Getting from Incheon Airport to Seoul: ${SITE}/incheon-airport-to-seoul`, `- K-ETA and e-Arrival card: ${SITE}/k-eta-2027`,
    `- What to wear by season: ${SITE}/what-to-wear`, `- Last-minute deals: ${SITE}/last-minute-deals`, `- FAQ: ${SITE}/faq`, `- Contact: info@ktravelkit.com`, "");
  return lines.join("\n");
}

// Product links without ".html" (the server redirects .html anyway; canonical URLs have no extension).
export const cleanHref = (u) => String(u || "").replace(/^(\/?p-[a-z0-9-]+)\.html(?=$|[?#])/, "$1");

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
${productFaqHtml(p)}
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
  return `<a class="pc" href="p-${esc(p.slug)}"><div class="pc-img" style="background:${esc(p.tint || "#eef2f5")}">${img}${p.badge ? `<span class="pc-badge">${esc(p.badge)}</span>` : ""}</div>`
    + `<div class="pc-b"><small>${esc(p.sub || "")} · ${esc(p.area || "")}</small><b>${esc(p.name)}</b>`
    + `<span class="pc-price">from ${won(o.price)} ${o.was ? `<s>${won(o.was)}</s>` : ""}</span><span class="pc-tags"><i>Local price</i><i>${esc(p.english || "English OK")}</i></span></div></a>`;
}

const off = (d) => (d.was ? Math.round(100 * (1 - d.now / d.was)) : 0);
export function dealCard(d) {
  return `<article class="tour deal" data-cat="${esc(d.cat)}" data-until="${esc(d.book_by || "rolling")}">`
    + `<div class="meta"><span class="tag">${esc(DEAL_CAT[d.cat] || d.cat)}</span>${off(d) ? `<span class="tag off">−${off(d)}%</span>` : ""}`
    + (d.left ? `<span class="tag left">${esc(d.left)} ${esc(d.unit || "spots")} left</span>` : '<span class="tag left">Book any day</span>')
    + `</div><h3>${esc(d.title)}</h3><p>${esc(d.where)} · ${esc(d.when)}</p><p class="price">${d.was ? `<s>${won(d.was)}</s> ` : ""}<b>${d.from ? "from " : ""}${won(d.now)}</b></p><p class="cd"></p>`
    + `<div class="partner"><a href="${esc(cleanHref(d.url))}" rel="noopener">Book this deal</a></div></article>`;
}
export function sideDeals(deals) {
  return deals.slice(0, 3).map((d) => `<a class="sd" href="${esc(cleanHref(d.url))}">${off(d) ? `<span class="sd-off">−${off(d)}%</span>` : ""}<b>${esc(d.title)}</b><small>${esc(d.where)}</small>`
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

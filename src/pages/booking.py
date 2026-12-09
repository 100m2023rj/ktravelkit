"""Partner listings + booking requests.

HOW TO ADD A PARTNER (no code needed beyond one dict):
  1. Copy the DEMO dict below into PRODUCTS, give it a new "slug" and fill in the partner's real details.
  2. python3 src/build.py  -> creates /p-<slug>.html, lists it on its category page, adds it to the sitemap.
  3. Push. Requests arrive by email at info@ktravelkit.com with a request number (KTK-...).

Fields:
  slug         url part, lowercase-with-dashes (page = /p-<slug>.html)
  cat          "glow" | "do" | "eat"      sub: short label shown on the card ("Head spa", "Hanbok")
  name         what the guest books            partner / area / station: where
  badge        optional ("Weekday deal", "New partner", "Last-minute")
  tint         card colour until real photos arrive    photo: optional image URL (partner-supplied, with permission)
  options      [{"name", "dur", "price", "was"}]  price in won; "was" = usual walk-in price (optional)
  mode         "slots" (date + time) | "date" (date only, e.g. hanbok rental for the day)
  open/close   "10:00"/"19:00", slotMin = minutes between start times, lastStartBeforeClose = minutes
  slots        optional fixed list like ["11:00", "15:00"] (classes with set start times) instead of open/close
  closedDays   weekdays closed, 0=Sun ... 6=Sat      blackout: ["2026-12-25", ...]
  leadDays     0 = same-day requests allowed, 1 = from tomorrow    horizonDays: how far ahead (default 60)
  maxPeople    per request                      english: "Basic English", "English OK" ...
  about        2-3 sentences in our own words   good: list of short "good to know" lines
"""
import json, html

PRODUCTS = [
    {
        "slug": "seoul-private-car-charter", "cat": "do", "sub": "Seoul · Nami Island · Seoraksan · Gangneung",
        "name": "Private Car & Driver",
        "partner": "K-Travel Kit partner driver", "area": "Pickup at your Seoul hotel",
        "badge": "Last-minute", "tint": "#e6eef7",
        "photo": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7b/%EA%B3%A0%EA%B6%81%EC%9D%98_%EA%B2%A8%EC%9A%B8.jpg/960px-%EA%B3%A0%EA%B6%81%EC%9D%98_%EA%B2%A8%EC%9A%B8.jpg",
        "photo_credit": 'Photo: Shin Jaemi, <a href="https://commons.wikimedia.org/wiki/File:%EA%B3%A0%EA%B6%81%EC%9D%98_%EA%B2%A8%EC%9A%B8.jpg" rel="noopener">CC BY 4.0</a>',
        # Prices from the "Options & prices" sheet (Dec 3, 2026). One price per car, 1-8 people.
        "options": [
            {"name": "Incheon Airport ↔ Seoul hotel · one way", "dur": "Up to 8 people · price per car", "hours": 2, "price": 90000},
            {"name": "Seoul City · 4 hours", "dur": "Up to 8 people · price per car", "hours": 4, "price": 140000, "was": 220000},
            {"name": "Seoul City · 8 hours", "dur": "Up to 8 people · price per car", "hours": 8, "price": 170000, "was": 250000},
            {"name": "Seoul suburbs · 8 hours", "dur": "Up to 8 people · price per car", "hours": 8, "price": 299000, "was": 379000},
            {"name": "Nami Island & Alpaca World · 10 hours", "dur": "Up to 8 people · price per car", "hours": 10, "price": 311300, "was": 391300},
            {"name": "Seoraksan & Sokcho · 10 hours", "dur": "Up to 8 people · price per car", "hours": 10, "price": 360800, "was": 440800},
            {"name": "Gangneung · 10 hours", "dur": "Up to 8 people · price per car", "hours": 10, "price": 380800, "was": 460800},
        ],
        "addons": [{"name": "Incheon Airport pickup or drop-off", "price": 90000}],
        "mode": "slots", "open": "06:00", "close": "21:00", "slotMin": 30,
        # Deal dates from the "Deal details" sheet. Booking closes at 18:00 KST the day before.
        # All dates open. Each date starts with stockPerDay cars; at 18:00 KST the day before it drops to 0.
        # When a booking is confirmed, lower that date here, e.g. "leftByDate": {"2026-12-10": 1}.
        # Live stock: bookings are recorded by the Worker (src/worker) in D1 and taken off automatically.
        "cutoff": "18:00", "stockPerDay": 2,
        "leadDays": 0, "horizonDays": 60, "maxPeople": 8, "perGroup": True, "unit": "car",
        "timeLabel": "Pickup time",
        "english": "English or Chinese driver",
        "pay": "Nothing charged now · we send a payment link after confirming",
        "about": "A private van and driver for your group, for a day around Seoul or a trip out to Nami Island, Alpaca World, Seoraksan, Sokcho or Gangneung. Tell us the places you want to see and your driver plans the route. Fuel, tolls, parking and the driver's meals are included.",
        "good": [
            "One price per car for up to 8 people (Staria or Carnival)",
            "Luggage: 6 to 8 suitcases (24 inch), depending on how many people ride",
            "English- or Chinese-speaking driver",
            "Included: fuel, tolls, parking and the driver's meals",
            "Not included: attraction tickets, meals, insurance and personal expenses",
            "Free pickup and drop-off at Seoul city hotels. Incheon Airport transfer: ₩90,000 on its own, or +₩90,000 added to a day charter",
            "Service hours 06:00 to 21:00. Extra time ₩10,000 per hour; outside service hours ₩25,000 per hour",
            "Up to 3 stops in Seoul or 2 in Gangwon-do. Child seat ₩10,000 each",
            "We send a short guide and YouTube videos of the places on your route",
            "Your driver messages you the day before (WhatsApp, LINE, WeChat or KakaoTalk) with the car plate and driver details",
            "Book by 18:00 Korea time the day before. Free cancellation up to 24 hours before",
            "Pay after we confirm: PayPal, Stripe, WeChat Pay or Alipay. Extras are paid to the driver in cash or the same ways",
            "Staying several days? Ask us about a multi-day discount",
        ],
    },
    {
        "slug": "nami-island-shuttle", "cat": "do", "sub": "Seoul ↔ Nami Island · round-trip shuttle",
        "name": "Nami Island Round-trip Shuttle",
        "partner": "K-Travel Kit shuttle", "area": "Pickup at Hongdae, Myeong-dong or Dongdaemun",
        "badge": "Last-minute", "tint": "#e8f3ec",
        # Photos: Nami Island (used with permission from Nami Island). Watermarked third-party photos left out.
        "photo": "img/nami/hero.jpg", "photo_credit": "Photos: Nami Island",
        "gallery": ["img/nami/ferry.jpg", "img/nami/metasequoia.jpg", "img/nami/snowman-lanterns.jpg", "img/nami/maple-snow.jpg", "img/nami/lakeside-walk.jpg", "img/nami/hanok.jpg", "img/nami/ice-waterfall.jpg", "img/nami/campfire.jpg", "img/nami/snow-tubing.jpg"],
        # Shuttle ₩25,000; shuttle + Nami Island ticket (round-trip ferry) ₩42,600. Same price from 36 months old;
        # under 36 months travel free (shuttle and ticket).
        "types": [{"name": "Adult", "note": "13 and older"}, {"name": "Child", "note": "36 months to 12 years"}, {"name": "Infant", "note": "Under 36 months · free"}],
        "options": [
            {"name": "Seoul ↔ Nami Island round-trip shuttle bus", "dur": "Shuttle only · Nami Island ticket not included", "hours": 0, "price": 25000, "prices": [25000, 25000, 0]},
            {"name": "Round-trip shuttle + Nami Island ticket (round-trip ferry)", "dur": "Shuttle and Nami Island entry with the ferry", "hours": 0,
             "price": 42600, "prices": [42600, 42600, 0], "was": 44000},
        ],
        "mode": "slots", "slots": ["07:00", "07:30", "07:40"],
        "slotNames": {"07:00": "Hongik Univ. Stn (Hongdae) Exit 4", "07:30": "Myeong-dong Stn Exit 2", "07:40": "Dongdaemun History & Culture Park Stn"},
        "timeLabel": "Pickup point",
        "cutoff": "18:00", "stockPerDay": 9999, "leadDays": 0, "horizonDays": 90, "maxPeople": 10, "perGroup": False, "unit": "seat",
        "english": "English-speaking staff",
        "pay": "Pay now online · PayPal or card",
        "about": "A round-trip shuttle bus from central Seoul to Nami Island, the tree-lined river island east of the city. Pick the stop that suits you, take the shuttle only or add the Nami Island ticket with the round-trip ferry, and spend the day on the island. Infants under 36 months go free. Book a departure between December 2026 and February 2027 and you also get a special K-Travel Kit gift worth ₩20,000.",
        "good": [
            "Two choices: the round-trip shuttle bus only (₩25,000), or the shuttle plus the Nami Island ticket with the round-trip ferry (₩42,600)",
            "Same price for adults and children from 36 months old. Infants under 36 months ride and enter free",
            "Pick your pickup point: 07:00 Hongik Univ. Stn (Hongdae) Exit 4 · 07:30 Myeong-dong Stn Exit 2 · 07:40 Dongdaemun History & Culture Park Stn",
            "Winter gift: every guest on a departure between December 2026 and February 2027 gets a special K-Travel Kit gift worth ₩20,000",
            "Please be at your stop 10 minutes early. The bus leaves on time",
            "The return bus leaves Nami Island at 16:00 Korea time. Please be back at the bus 10 minutes early. We message you the day before with the bus details",
            "Book by 18:00 Korea time the day before. Free cancellation up to 24 hours before",
            "Pay now online with PayPal",
        ],
        "voucherMeet": "Be at your pickup point 10 minutes before departure: 07:00 Hongik Univ. Stn (Hongdae) Exit 4, 07:30 Myeong-dong Stn Exit 2, or 07:40 Dongdaemun History & Culture Park Stn.",
        "voucherNote": "The return bus leaves Nami Island at 16:00 Korea time. Please be back at the bus 10 minutes early. We message you the day before with the bus details. Your K-Travel Kit winter gift (worth KRW 20,000) is for departures between December 2026 and February 2027.",
    },
]

DEMO = {
    "slug": "demo-head-spa", "cat": "glow", "sub": "Head spa",
    "name": "Haircut + Korean head spa", "partner": "Sample Salon (demo)", "area": "Hongdae", "station": "Hongik Univ. Exit 9, 3 min",
    "badge": "Demo", "tint": "#f6e3e6",
    "options": [
        {"name": "Haircut only", "dur": "45 min", "price": 30000, "was": 40000},
        {"name": "Haircut + head spa", "dur": "90 min · most popular", "price": 65000, "was": 85000},
        {"name": "Head spa only", "dur": "60 min", "price": 45000, "was": 55000},
    ],
    "mode": "slots", "open": "10:00", "close": "19:00", "slotMin": 60, "lastStartBeforeClose": 90,
    "closedDays": [1], "blackout": ["2026-12-25", "2027-01-01"], "leadDays": 0, "horizonDays": 60, "maxPeople": 3,
    "english": "Basic English",
    "about": "This is a demo listing to show how booking requests work. Prices and the shop are not real.",
    "good": ["Free cancellation up to 24 hours before", "Pay at the shop (card or cash)", "We confirm your spot by email or messenger", "We send your request to the shop in Korean"],
}

CAT_NAME = {"glow": "Glow", "do": "Do", "eat": "Eat"}
CAT_PAGE = {"glow": "glow.html", "do": "do.html", "eat": "kfood.html"}

def _e(s): return html.escape(str(s), quote=True)
def _won(n): return "₩{:,}".format(int(n))

def _public(p):
    keys = ["slug", "name", "partner", "area", "options", "mode", "open", "close", "slotMin", "lastStartBeforeClose",
            "slots", "closedDays", "blackout", "leadDays", "horizonDays", "maxPeople",
            "addons", "dates", "cutoff", "stockPerDay", "leftByDate", "perGroup", "unit", "timeLabel", "pay", "types", "slotNames", "photo"]
    return {k: p[k] for k in keys if k in p}

def products_json():
    return '<script type="application/json" id="ktk-products">' + json.dumps([_public(p) for p in PRODUCTS + [DEMO]], ensure_ascii=False).replace("</", "<\\/") + "</script>"

def cards(cat):
    """Partner cards for a category page. Empty string when there are no partners yet."""
    items = [p for p in PRODUCTS if p["cat"] == cat]
    if not items: return f'<section class="body" data-slot="cards" data-cat="{cat}" hidden><h2>Book with our partners</h2><div class="pc-grid"></div></section>'
    out = []
    for p in items:
        o = min(p["options"], key=lambda x: x["price"])
        img = f'<img src="{_e(p["photo"])}" alt="" loading="lazy">' if p.get("photo") else ""
        was = f'<s>{_won(o["was"])}</s>' if o.get("was") else ""
        badge = f'<span class="pc-badge">{_e(p["badge"])}</span>' if p.get("badge") else ""
        out.append(f'<a class="pc" href="p-{_e(p["slug"])}"><div class="pc-img" style="background:{_e(p.get("tint","#eef2f5"))}">{img}{badge}</div>'
                   f'<div class="pc-b"><small>{_e(p.get("sub",""))} · {_e(p["area"])}</small><b>{_e(p["name"])}</b>'
                   f'<span class="pc-price">from {_won(o["price"])} {was}</span><span class="pc-tags"><i>Local price</i><i>{_e(p.get("english","English OK"))}</i></span></div></a>')
    return f'<section class="body" data-slot="cards" data-cat="{cat}"><h2>Book with our partners</h2><div class="pc-grid">' + "".join(out) + "</div></section>"

def ask_box(what, label):
    q = "book.html?what=" + html.escape(what.replace(" ", "+"), quote=True)
    return (f'<div class="qp-box"><h2>🙋 {label}</h2><p>Tell us what you want and when. A local on our team checks availability with the shop '
            f'in Korean and replies, usually within a day. Nothing is charged; you pay at the shop.</p>'
            f'<a class="qp-btn" href="{q}">Send a booking request</a><p class="qp-small">Free to ask, no obligation.</p></div>')

def product_body(p, demo=False):
    opts = p["options"]
    lo = min(opts, key=lambda x: x["price"])
    was = f'<div class="bk-was"><small>{'Usual price' if p.get('unit') else 'Usual walk-in'}</small><s>{_won(lo["was"])}</s></div>' if lo.get("was") else ""
    img = f'<img src="{_e(p["photo"])}" alt="{_e(p["name"])}">' if p.get("photo") else '<span class="bk-ph-note">Partner photos coming soon</span>'
    credit = f'<p class="bk-credit">{p["photo_credit"]}</p>' if p.get("photo_credit") else ""
    good = "".join(f"<li>{_e(g)}</li>" for g in p.get("good", []))
    gallery = ('<h2>Photos</h2><div class="bk-gallery">' + "".join(f'<img src="{_e(u)}" alt="{_e(p["name"])}" loading="lazy">' for u in p["gallery"]) + "</div>") if p.get("gallery") else ""
    demo_note = '<div class="note bk-demo"><b>Demo page.</b> This shows how booking requests work. The shop and prices are not real; real partner listings appear on the Glow, Do and Eat pages.</div>' if demo else ""
    times = "" if p.get("mode") == "date" else ""
    return f"""{demo_note}
<section id="bk" class="bk">
<div class="bk-hero" style="background:{_e(p.get('tint','#eef2f5'))}">{img}</div>{credit}
<div class="bk-head">
<p class="crumb"><a href="{CAT_PAGE[p['cat']]}">{CAT_NAME[p['cat']]}</a> › {_e(p.get('sub',''))}</p>
<div class="bk-tags">{'<span class="pc-badge">'+_e(p['badge'])+'</span>' if p.get('badge') else ''}<i>Local price</i><i>{_e(p.get('english','English OK'))}</i></div>
<h1>{_e(p['name'])}</h1>
<p class="bk-where">{_e(p['partner'])} · {_e(p['area'])}{' · '+_e(p['station']) if p.get('station') else ''}</p>
<div class="bk-price"><div><small>K-Travel Kit price</small><b>from {_won(lo['price'])}</b>{'<small>per '+_e(p['unit'])+'</small>' if p.get('unit') else ''}</div>{was}</div>
<p>{_e(p.get('about',''))}</p>
</div>
<h2>1. Choose a service</h2>
<div id="bk-opts" class="bk-opts"></div>
<h2>2. Pick a date</h2>
<div class="bk-cal">
<div class="bk-cal-top"><button type="button" id="bk-prev" aria-label="Previous month">‹</button><b id="bk-month"></b><button type="button" id="bk-next" aria-label="Next month">›</button></div>
<div class="bk-dow"><span>S</span><span>M</span><span>T</span><span>W</span><span>T</span><span>F</span><span>S</span></div>
<div id="bk-days" class="bk-days"></div>
<p class="bk-legend">{f"Book any day up to {p.get('horizonDays', 60)} days ahead, until {p.get('cutoff')} Korea time the day before your trip. Grey days are not available." if p.get('cutoff') else 'Grey days are closed or fully booked.'}</p>
</div>
<div id="bk-times-wrap">
<h2>3. {_e(p.get('timeLabel','Pick a preferred time'))}</h2>
<p class="bk-sub" id="bk-date-label"></p>
<div id="bk-times" class="bk-times"></div>
<p class="bk-sub">{'Departure times are Korea time (KST). Please be at your stop 10 minutes early.' if p.get('slotNames') else 'Times are Korea time (KST). Your driver confirms the pickup time the day before.' if p.get('unit') else 'This is a request: the shop confirms the exact time before your visit.'}</p>
</div>
<div class="bk-people"><div><h2>People</h2><p class="bk-sub">Up to {int(p.get('maxPeople',6))} {'per car' if p.get('unit') else 'per request'}</p></div>
<div class="bk-step"><button type="button" id="bk-minus" aria-label="Fewer people">−</button><b id="bk-n">1</b><button type="button" id="bk-plus" aria-label="More people">+</button></div></div>
<div id="bk-addons"></div>
<h2>Good to know</h2><ul>{good}</ul>
{gallery}
<div class="bk-bar"><div><small id="bk-sum"></small><b id="bk-total"></b><small id="bk-hint" class="bk-hint"></small></div><a id="bk-go" class="qp-btn off" href="book.html" aria-disabled="true">Request booking</a></div>
</section>
<script type="application/json" id="ktk-product">{json.dumps(_public(p), ensure_ascii=False).replace("</", "<\\/")}</script>
<script src="booking.js" defer></script>
"""

BOOK_BODY = """
<section id="rq" class="rq">
<h1>Send a Booking Request</h1>
<p class="lead">Tell us what you'd like to book. A local on our team checks with the shop in Korean and confirms by email or messenger. Nothing is charged now; you pay at the shop.</p>
<div id="rq-item" class="rq-item" hidden><div class="rq-item-ph"></div><div><b id="rq-item-name"></b><small id="rq-item-where"></small><small id="rq-item-when"></small><span id="rq-item-price"></span></div></div>
<form id="rq-form" class="rq-form">
<div id="rq-what-wrap">
<label>What would you like to book?
<select name="what" required>
<option value="">Choose one</option>
<option>Hair salon / haircut</option><option>Head spa / scalp care</option><option>Nails / lashes</option><option>Massage / spa</option>
<option>Skin clinic / dermatology</option><option>Hanbok rental</option><option>Everland Q-Pass / theme park</option>
<option>Cooking class / activity</option><option>Restaurant reservation</option><option>Something else</option>
</select></label>
</div>
<div class="rq-row"><label>Date<input type="date" name="date"></label><label>Preferred time (KST)<input type="time" name="time" step="900"></label></div>
<label>People<input type="number" name="people" min="1" max="20" value="1" required></label>
<label>Full name<input type="text" name="name" autocomplete="name" required placeholder="As on your passport"></label>
<label>Email<input type="email" name="email" autocomplete="email" required placeholder="you@example.com"></label>
<fieldset><legend>Where should we confirm?</legend>
<div class="rq-chs"><button type="button" class="rq-ch on" data-ch="WhatsApp" aria-pressed="true">WhatsApp</button><button type="button" class="rq-ch" data-ch="KakaoTalk" aria-pressed="false">KakaoTalk</button><button type="button" class="rq-ch" data-ch="LINE" aria-pressed="false">LINE</button><button type="button" class="rq-ch" data-ch="WeChat" aria-pressed="false">WeChat</button><button type="button" class="rq-ch" data-ch="Email" aria-pressed="false">Email</button></div></fieldset>
<label><span id="rq-contact-label">WhatsApp number or ID</span><input type="text" name="contact" required placeholder="+1 555 000 0000"></label>
<label>Anything we should know?<textarea name="notes" rows="3" placeholder="e.g. the style you want, hair length, allergies, budget"></textarea></label>
<p class="bk-sub">Nothing is charged now. Free cancellation up to 24 hours before, unless the shop says otherwise.</p>
<input type="text" name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<p id="rq-err" class="rq-err" role="alert" hidden></p>
<button type="submit" class="qp-btn rq-submit">Send booking request</button>
<p class="bk-sub" id="rq-send-note">Your email app opens with the request filled in; just press send.</p>
</form>
<div id="rq-done" class="rq-done" hidden>
<div class="rq-check">✓</div>
<h2>Almost done: press send in your email app</h2>
<p>Request no. <b id="rq-id"></b>. We'll reply on <b id="rq-ch"></b>.</p>
<ol class="rq-steps">
<li><b>Request received</b><small>As soon as your email arrives</small></li>
<li><b>We check with the shop</b><small>Usually within a few hours (10:00–20:00 KST)</small></li>
<li><b>You get a confirmation</b><small>With the address in Korean for your taxi</small></li>
<li><b>Visit and pay at the shop</b><small>Show your request number at the counter</small></li>
</ol>
<p class="bk-sub">Email app didn't open? <button type="button" id="rq-copy" class="linkbtn">Copy the request</button> and send it to <a href="mailto:info@ktravelkit.com">info@ktravelkit.com</a>.</p>
<textarea id="rq-copy-text" rows="8" hidden readonly></textarea>
</div>
</section>
<script src="booking.js" defer></script>
"""

def book_body():
    return BOOK_BODY + products_json()

WORKER_KEYS = ["slug", "cat", "sub", "name", "partner", "area", "station", "badge", "tint", "photo", "photo_credit", "english",
               "about", "good", "options", "addons", "mode", "open", "close", "slotMin", "lastStartBeforeClose", "slots",
               "closedDays", "blackout", "dates", "leadDays", "horizonDays", "maxPeople", "cutoff", "cutoffDays", "stockPerDay",
               "perGroup", "unit", "timeLabel", "pay", "weekdays", "startDate", "endDate", "details", "gallery", "types", "slotNames", "voucherMeet", "voucherNote"]
def write_worker_products(path):
    """Every product with all its fields: the Worker's defaults until the admin page saves its own copy."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump([{k: p[k] for k in WORKER_KEYS if k in p} for p in PRODUCTS], f, ensure_ascii=False, indent=1)

def pages():
    import os
    write_worker_products(os.path.join(os.path.dirname(__file__), "..", "worker", "products.json"))
    out = []
    for p in PRODUCTS:
        o = min(p["options"], key=lambda x: x["price"])
        out.append({"slug": "p-" + p["slug"], "title": f'{p["name"]} in {p["area"]} — book in English from {_won(o["price"])} | K-Travel Kit',
                    "desc": f'{p["name"]}. {p["area"]}. From {_won(o["price"])}, book in English.', "body": product_body(p)})
    out.append({"slug": "p-" + DEMO["slug"], "title": "Booking demo | K-Travel Kit", "desc": "Demo of a K-Travel Kit booking request.",
                "body": product_body(DEMO, demo=True), "noindex": True})
    out.append({"slug": "book", "title": "Send a booking request — salons, spas, hanbok, Q-Pass & more | K-Travel Kit",
                "desc": "Ask a local to book Korean salons, head spas, hanbok rental, Everland Q-Pass and more.",
                "body": book_body(), "noindex": True})
    return out

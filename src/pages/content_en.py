import re
# K-Travel Kit — English pages. Facts last checked 2026-11-29 against the sources listed on each page.
CHECKED = "Last checked: January 2, 2027"

# Partner buttons. Replace these URLs with your affiliate links after joining each program
# (search this file for PARTNER to find them all). rel="sponsored" tells search engines they are paid links.
PARTNERS = {
    "Klook": "https://klook.tpx.lu/OBeIErMS",      # PARTNER (Travelpayouts)
    "KKday": "https://kkday.tpx.lu/3sywNLar",      # PARTNER (Travelpayouts)
    "GetYourGuide": "https://www.getyourguide.com/",  # PARTNER
    "Airalo": "https://airalo.tpx.lu/wfhET9m0",          # PARTNER (Travelpayouts) Korea eSIM
    "Welcome Pickups": "https://tpx.lu/eMoo6xNa",        # PARTNER (Travelpayouts) ICN transfer
    "Kiwitaxi": "https://kiwitaxi.tpx.lu/D7Y3qhkY",      # PARTNER (Travelpayouts) ICN transfer
    "Radical Storage": "https://radicalstorage.tpx.lu/I34LGDh9",  # PARTNER (Travelpayouts) luggage
}
TOUR_PARTNERS = ("Klook", "KKday", "GetYourGuide")
def plink(*pairs):
    return '<div class="partner">' + "".join(
        f'<a href="{PARTNERS[n]}" rel="sponsored noopener" data-partner="{n}">{label}</a>' for n, label in pairs) + "</div>"
def partner(*names):
    names = names or TOUR_PARTNERS
    return '<div class="partner">' + "".join(
        f'<a href="{PARTNERS[n]}" rel="sponsored noopener" data-partner="{n}">Compare on {n}</a>' for n in names) + "</div>"

DISCLOSE = '<p class="disclose">Some buttons are affiliate links: if you book through them we may earn a commission at no extra cost to you. <a href="disclaimer.html">Disclosure</a></p>'

def head(h1, lead):
    return f'<section class="page-head"><h1>{h1}</h1><p>{lead}</p><span class="checked">{CHECKED}</span></section>\n'

def facts(*items):
    return '<div class="facts">' + "".join(f'<div class="fact"><span>{a}</span><b>{b}</b><small>{c}</small></div>' for a, b, c in items) + "</div>\n"

SCENE = r"""<div class="scene" aria-hidden="true"><svg viewBox="0 0 500 400" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bcd6dd"/><stop offset="1" stop-color="#eef5f6"/></linearGradient></defs>
<rect width="500" height="400" fill="url(#sky)"/>
<circle cx="390" cy="78" r="30" fill="#fff" opacity=".85"/>
<path d="M0 250 L70 170 L130 215 L210 140 L300 220 L360 175 L440 230 L500 200 V400 H0Z" fill="#8fb3bb"/>
<path d="M210 140 L235 165 L222 168 L200 152Z M70 170 L88 190 L74 192Z M360 175 L380 192 L366 195Z" fill="#fff"/>
<path d="M0 290 L90 240 L180 275 L280 235 L390 280 L500 255 V400 H0Z" fill="#5f8f8c"/>
<rect x="0" y="330" width="500" height="70" fill="#f6fafb"/>
<g transform="translate(120 205)">
<rect x="18" y="98" width="224" height="22" fill="#d8d2c4"/>
<rect x="40" y="52" width="180" height="50" fill="#a8413a"/>
<g fill="#2b5d55"><rect x="48" y="52" width="10" height="50"/><rect x="202" y="52" width="10" height="50"/><rect x="125" y="52" width="10" height="50"/></g>
<g fill="#f3e6c8" opacity=".9"><rect x="66" y="64" width="22" height="30"/><rect x="96" y="64" width="22" height="30"/><rect x="142" y="64" width="22" height="30"/><rect x="172" y="64" width="22" height="30"/></g>
<path d="M-10 46 Q20 40 40 30 L220 30 Q240 40 270 46 Q240 52 220 50 L40 50 Q20 52 -10 46Z" fill="#2a2f33"/>
<path d="M10 30 Q60 0 130 -6 Q200 0 250 30Z" fill="#363c41"/>
<path d="M8 31 Q60 2 130 -4 Q200 2 252 31 Q200 18 130 14 Q60 18 8 31Z" fill="#ffffff"/>
<path d="M-12 44 Q20 37 40 28 L220 28 Q240 37 272 44 Q240 40 220 36 L40 36 Q20 40 -12 44Z" fill="#ffffff"/>
</g>
<g fill="#fff"><circle class="flake" cx="40" cy="20" r="3"/><circle class="flake" cx="110" cy="0" r="2" style="animation-delay:-2s"/><circle class="flake" cx="180" cy="40" r="2.5" style="animation-delay:-5s"/><circle class="flake" cx="260" cy="10" r="3" style="animation-delay:-1s"/><circle class="flake" cx="330" cy="30" r="2" style="animation-delay:-6s"/><circle class="flake" cx="420" cy="0" r="3" style="animation-delay:-3s"/><circle class="flake" cx="470" cy="50" r="2" style="animation-delay:-7s"/><circle class="flake" cx="80" cy="60" r="2" style="animation-delay:-4s"/></g>
</svg></div>"""

# ── Home: category grid + trending reels ──────────────────────────
# ── FAQ: 50 questions visitors ask most ───────────────────────────
from faq_data import FAQ50
import booking
import json as _json, re as _re
def _faq_page():
    jump = "".join(f'<a class="chip" href="#faq-{i}">{ic} {cat}</a>' for i, (cat, ic, _) in enumerate(FAQ50))
    secs = ""
    for i, (cat, ic, qs) in enumerate(FAQ50):
        secs += f'<h2 id="faq-{i}">{ic} {cat}</h2>' + "".join(
            f'<details class="qa"><summary>{q}</summary><p>{a}</p></details>' for q, a in qs)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _re.sub(r"<[^>]+>", "", a)}}
        for _, _, qs in FAQ50 for q, a in qs]}
    n = sum(len(qs) for _, _, qs in FAQ50)
    return head("Top Korea Travel Questions", "Quick, checked answers to what people ask most before and during a trip to Korea: entry, money, getting around, theme parks, food, beauty and emergencies.") + f"""
<section class="body">
<label class="faq-search"><span class="sr">Search questions</span><input type="search" id="faqq" placeholder="Search {n} questions: Q-Pass, taxi, tax refund…" autocomplete="off"></label>
<div class="chips faq-jump">{jump}</div>
{secs}
<p class="faq-none" hidden>No question matches. Try another word, or <a href="mailto:info@ktravelkit.com?subject=Question">ask us</a>.</p>
<div class="note">Don't see your question? <a href="mailto:info@ktravelkit.com?subject=Question">Ask us</a> and we'll add it. Answers are checked against official sources and updated regularly.</div>
</section>
<script type="application/ld+json">{_json.dumps(ld, ensure_ascii=False)}</script>
<script>(function(){{var q=document.getElementById('faqq'),items=[].slice.call(document.querySelectorAll('.qa')),hs=[].slice.call(document.querySelectorAll('.body h2[id^=faq-]')),none=document.querySelector('.faq-none');
q.addEventListener('input',function(){{var v=q.value.trim().toLowerCase(),n=0;items.forEach(function(d){{var ok=!v||d.textContent.toLowerCase().indexOf(v)>-1;d.hidden=!ok;d.open=!!v&&ok;if(ok)n++;}});
hs.forEach(function(h){{var el=h.nextElementSibling,any=false;while(el&&el.tagName==='DETAILS'){{if(!el.hidden)any=true;el=el.nextElementSibling;}}h.hidden=!any;}});none.hidden=n>0;}});}})();</script>
"""
FAQ_PAGE = _faq_page()

# ── Places: region filter + listing cards (Eat / Do / Glow) ───────
REGIONS = [
  ("seoul", "Seoul", []),
  ("busan", "Busan", []),
  ("gangwon", "Gangwon", ["Sokcho", "Gangneung"]),
  ("gyeonggi", "Gyeonggi", ["Gapyeong", "Yongin"]),
  ("chungcheong", "Chungcheong", ["Gongju", "Taean"]),
]
# One dict per place. cat: eat | do | glow. Prices in ₩ get an automatic ≈ home-currency label.
# Only add facts checked against an official or first-party source.
LISTINGS = [
  {"cat": "do", "region": "seoul", "city": "Seoul", "icon": "🏯", "name": "Gyeongbokgung Palace",
   "price": "₩3,000", "value": "Free entry if you wear hanbok. Closed Tuesdays.", "tags": ["Palace", "Half day"], "url": "attraction-tickets.html"},
  {"cat": "do", "region": "seoul", "city": "Seoul", "icon": "⛸️", "name": "Seoul Plaza ice rink",
   "price": "₩1,000 / hour", "value": "Skates and helmet included. Dec 18 – Feb 9.", "tags": ["Winter", "Outdoor"], "url": "whats-on.html"},
  {"cat": "do", "region": "seoul", "city": "Seoul", "icon": "🚇", "name": "Climate Card (unlimited transit)",
   "price": "₩5,000 / day", "value": "Unlimited Seoul subway and city buses. 1–7 day passes.", "tags": ["Pass"], "url": "save-money.html"},
  {"cat": "do", "region": "gyeonggi", "city": "Yongin", "icon": "🎢", "name": "Everland",
   "price": "", "value": "Korea's biggest theme park. Book a ticket with a shuttle from Seoul.", "tags": ["Theme park", "Full day"], "url": "attraction-tickets.html"},
  {"cat": "glow", "region": "seoul", "city": "Seoul", "icon": "♨️", "name": "Jjimjilbang (Korean spa)",
   "price": "", "value": "Saunas, hot pools and heated floors, often open 24 hours. The cheapest way to unwind.", "tags": ["Spa", "Budget"], "url": "massage-spa.html"},
]

def places(cat, title="Places"):
    items = [x for x in LISTINGS if x["cat"] == cat]
    chips = '<button class="chip on" data-r="all">All</button>' + "".join(
        f'<button class="chip" data-r="{k}">{n}</button>' for k, n, _ in REGIONS)
    subs = "".join(
        f'<div class="subchips" data-for="{k}" hidden><button class="chip sm on" data-c="all">All {n}</button>' +
        "".join(f'<button class="chip sm" data-c="{c}">{c}</button>' for c in cities) + "</div>"
        for k, n, cities in REGIONS if cities)
    cards = "".join(
        f'<a class="place" href="{x["url"]}" data-region="{x["region"]}" data-city="{x["city"]}">'
        f'<span class="ph">{x["icon"]}</span><span class="pb"><span class="pl">📍 {x["city"]}</span><b>{x["name"]}</b>'
        + (f'<span class="pp">{x["price"]}</span>' if x["price"] else "")
        + f'<span class="pv">{x["value"]}</span><span class="pt">' + "".join(f"<i>{t}</i>" for t in x["tags"]) + "</span></span></a>"
        for x in items)
    return f"""<section class="places" data-cat="{cat}">
<h2 class="section-title">{title}</h2>
<div class="chips region-chips" role="group" aria-label="Filter by region">{chips}</div>
{subs}
<div class="place-grid">{cards}</div>
<p class="place-empty" hidden><b>🔄 Updating with the latest picks.</b> We're adding best-value places here as fast as we can, ones that will leave you 200% satisfied. Know a great spot? <a href="mailto:info@ktravelkit.com?subject=Place%20suggestion">Tell us</a>.</p>
</section>
<script>(function(){{var root=document.currentScript.previousElementSibling;var r='all',c='all';
var cards=[].slice.call(root.querySelectorAll('.place')),empty=root.querySelector('.place-empty');
function apply(){{var n=0;cards.forEach(function(a){{var ok=(r==='all'||a.dataset.region===r)&&(c==='all'||a.dataset.city===c);a.hidden=!ok;if(ok)n++;}});empty.hidden=n>0;}}
root.querySelectorAll('.region-chips .chip').forEach(function(b){{b.addEventListener('click',function(){{root.querySelectorAll('.region-chips .chip').forEach(function(x){{x.classList.remove('on')}});b.classList.add('on');r=b.dataset.r;c='all';
root.querySelectorAll('.subchips').forEach(function(s){{s.hidden=s.dataset.for!==r;s.querySelectorAll('.chip').forEach(function(x,i){{x.classList.toggle('on',i===0)}});}});apply();}});}});
root.querySelectorAll('.subchips .chip').forEach(function(b){{b.addEventListener('click',function(){{b.parentNode.querySelectorAll('.chip').forEach(function(x){{x.classList.remove('on')}});b.classList.add('on');c=b.dataset.c;apply();}});}});
apply();}})();</script>
"""

# ── What's on: seasonal events (update every 3 months) ───────────
# start/end ISO dates (Korea time). type: festival | holiday | sale | seasonal
SEASON_LABEL = "December 2026 – February 2027"
EVENTS = [
  {"start": "2026-12-09", "end": "2026-12-31", "name": "Year-end late-night transport in Seoul", "where": "Myeongdong, Hongdae, Gangnam and other nightlife areas", "type": "seasonal", "price": "Normal fares", "note": "For the December party season the city adds about 1,000 extra taxis at night and keeps some bus routes through busy areas running until about 1 a.m. Staffed temporary taxi ranks run at Seoul, Yongsan, Gangnam and Suseo stations on Dec 11, 17, 18 and 24. Night taxi fares are 20–40% higher. <a href=\"getting-around-korea.html\">Getting around</a>", "link": "getting-around-korea.html"},
  {"start": "2026-12-11", "end": "2027-01-31", "name": "Seoul Winter Festival", "where": "Gwanghwamun, Cheonggyecheon, Seoul Plaza, DDP, Han River", "type": "festival", "price": "Mostly free", "note": "Light shows, Christmas markets and media art across central Seoul. Each program has its own dates. The Gwanghwamun Square light show and Santa-village Christmas market close earlier, on January 10.", "link": "winter.html"},
  {"start": "2026-12-18", "end": "2027-02-09", "name": "Seoul Plaza ice rink", "where": "Seoul Plaza, City Hall", "type": "seasonal", "price": "₩1,000 per session", "note": "Skates and helmet included. Open Sun–Thu 10:00–21:30 and Fri–Sat until 00:30; on December 24 and 31 it stays open until 01:00. Half the tickets are sold online (Naver booking, Korean only), half at the rink, and they go fast at weekends. Bring a ₩500 coin for the lockers and gloves (sold on site for cash).", "link": "activities.html"},
  {"start": "2026-12-11", "end": "2027-01-31", "name": "Seoul Lantern Festival", "where": "Cheonggyecheon Stream (Cheonggye Plaza to Samilgyo Bridge)", "type": "festival", "price": "Free", "note": "Hundreds of lit sculptures along the stream, 6pm to 11pm every night. The 2026 theme is a 'symphony of light'. Pokémon Korea plans a giant tree village near Jangtonggyo Bridge for the series' 30th anniversary. It stays open until 01:00 on Dec 24 and Dec 31. Allow 30 to 40 minutes to walk the whole route. Opening weekend was packed, especially around the Pokémon tree; go on a weekday evening or after 21:00 if you can.", "link": "winter.html"},
  {"start": "2026-12-17", "end": "2026-12-18", "name": "Beethoven 9 'Ode to Joy' by the Seoul Philharmonic", "where": "Seoul Arts Center Concert Hall", "type": "festival", "price": "₩10,000–₩150,000", "note": "A year-end classic in Seoul. 7:30pm both nights, about 100 minutes. Cheapest seats go first.", "link": "whats-on.html"},
  {"start": "2026-12-17", "end": "2026-12-31", "name": "Seoul Light DDP (winter)", "where": "Dongdaemun Design Plaza (DDP)", "type": "festival", "price": "Free", "note": "Media art projected on DDP's 222 m curved facade every evening, with a New Year countdown on Dec 31. A shorter light show continues every evening from Jan 1 to Jan 31 (18:00–22:00). Station: Dongdaemun History & Culture Park.", "link": "winter.html"},
  {"start": "2026-12-04", "end": "2027-03-07", "name": "Michel Delacroix retrospective", "where": "Lotte Museum of Art, Lotte World Tower 7F, Jamsil", "type": "exhibition", "price": "₩20,000 (cheaper early-bird tickets online)", "note": "About 250 paintings of Paris street life by the French painter, including some 70 new works shown for the first time, marking 140 years of Korea–France ties. Open 10:30–19:00 (last entry 18:30), closed one day a month. Easy to pair with Seoul Sky in the same tower.", "link": "attraction-tickets.html"},
  {"start": "2026-12-17", "end": "2027-05-09", "name": "Strangers in Paris: Korean artists in France", "where": "MMCA Deoksugung (inside Deoksugung Palace, City Hall Station)", "type": "exhibition", "price": "Small fee, plus palace entry", "note": "About 170 works by 83 artists, including Kim Whanki, Lee Ungno and Lee Ufan, who moved to Paris in the 1950s–70s. Marks 140 years of Korea–France relations. Open 10:00–18:00, until 21:00 on Wednesdays and Saturdays; closed Mondays and Jan 1.", "link": "seoul-palaces.html"},
  {"start": "2027-01-01", "end": "2027-03-31", "name": "N Seoul Tower closed for renovation", "where": "Namsan, Seoul", "type": "seasonal", "price": "", "note": "The tower and observatory close for about three months. The restaurants and cafes at the base stay open. The love-lock fences are being removed.", "link": "attraction-tickets.html"},
  {"start": "2026-12-23", "end": "2027-02-13", "name": "Korea Grand Sale", "where": "Nationwide", "type": "sale", "price": "Discounts", "note": "Coupons and gifts for foreign visitors at participating shops, attractions and airlines. The welcome centre is on the ground floor of Noon Square in Myeongdong (11:00–20:00 daily), with event info, lucky draws and receipt rewards.", "link": "save-money.html"},
  {"start": "2026-12-11", "end": "2027-02-09", "name": "Seoul City Hall Sky Observatory, open every evening", "where": "Seoul City Hall, 8F–9F (City Hall Stn, Lines 1 & 2)", "type": "seasonal", "price": "Free, no booking", "note": "The free viewing floors at the top of City Hall look over Deoksugung Palace, Seoul Plaza's ice rink and Sejong-daero. For the winter they stay open late every day: Mon–Thu until 21:00, Fri–Sat until 22:00, and Sundays 10:00–21:00. On December 24 and 31 they stay open until midnight.", "link": "seoul.html"},
  {"start": "2026-12-24", "end": "2027-02-14", "name": "Han River snow sledding hills", "where": "Yeouido and Ttukseom Hangang Parks", "type": "seasonal", "price": "₩6,000 (free under 36 months; half price on the day you ride the Hangang Bus)", "note": "Snow slopes built in the riverside outdoor pools, open daily 09:00–17:00. Warm weather pushed the opening back from Dec 18; the city confirmed Dec 24 for both parks, with Ttukseom open until 20:00 on Dec 24–27 and Jan 1–3. Buy tickets at the gate. Ride the Hangang Bus the same day and show the stamp from the pier for 50% off. Can close for bad weather or fine-dust alerts.", "link": "winter.html"},
  {"start": "2026-12-24", "end": "2026-12-27", "name": "Han River Christmas market", "where": "Ttukseom Hangang Park", "type": "festival", "price": "Free entry", "note": "A riverside Christmas market with stalls, food trucks and carol performances, 13:00–21:00, at the Jabeolle building and under Cheongdam Bridge. A Finnish-style night sauna runs at the same park Dec 24–31 (sign-up required).", "link": "winter.html"},
  {"start": "2026-12-19", "end": "2026-12-27", "name": "Hangang River Festival (winter)", "where": "Yeouido and Banpo Hangang Parks", "type": "festival", "price": "Free; yacht and cruise trips paid", "note": "Free heated dome lounges decorated with traditional dancheong patterns at the Yeouido event plaza (13:00–20:00), a kite-flying festival for New Year wishes next to the Yeouido Han River Bus pier on Dec 26–27 (13:00–18:00), and winter yacht and cruise trips at 20–30% off.", "link": "whats-on.html"},
  {"start": "2026-11-28", "end": "2027-01-10", "name": "Haeundae Light Festival", "where": "Haeundae Beach and Gunam-ro, Busan", "type": "festival", "price": "Free", "note": "Busan's winter light festival, 18:00–23:00 nightly. This year's theme takes you on a 'deep dive' into the sea, with a 30 m tunnel of light and a giant ship sculpture; artificial snow on Christmas. Haeundae Station (Line 2).", "link": "busan.html"},
  {"start": "2026-12-31", "end": "2026-12-31", "name": "Gwangalli drone show: 2027 countdown", "where": "Gwangalli Beach, Busan (Gwangan Station, Line 2)", "type": "festival", "price": "Free", "note": "A special New Year's Eve show with about 3,000 drones and lasers over Gwangan Bridge at 23:50. The regular drone show runs every Saturday at 19:00 and 21:00 (about 12 minutes); it can be cancelled for wind or rain. <a href=\"busan-at-night.html\">Busan at night</a>", "link": "busan-at-night.html"},
  {"start": "2026-12-31", "end": "2027-01-01", "name": "East-coast New Year sunrise festivals", "where": "Gangneung (Gyeongpo, Jeongdongjin, Jumunjin), Pohang Homigot, Ulsan Ganjeolgot", "type": "festival", "price": "Free", "note": "Concerts, countdowns and fireworks on New Year's Eve, then the first sunrise of 2027 (about 07:31–07:40). Roads and trains are packed; book KTX to Gangneung or Jeongdongjin early. <a href=\"new-year-sunrise-korea.html\">Where to watch</a>", "link": "new-year-sunrise-korea.html"},
  {"start": "2027-01-01", "end": "2027-01-01", "name": "Achasan New Year sunrise festival", "where": "Achasan Eoullim Square, Gwangjin-gu (Line 5, Achasan or Gwangnaru Station)", "type": "festival", "price": "Free", "note": "One of Seoul's most popular spots to watch the first sunrise of the year, 06:00–10:00, with a light tunnel, a laser show, a wishing tree and free hot snacks while they last. Sunrise in Seoul is at 07:47; the path is dark and icy, so bring a torch and warm layers.", "link": "whats-on.html"},
  {"start": "2027-01-03", "end": "2027-01-03", "name": "Hanbok Runway at Gwanghwamun", "where": "Gwanghwamun Square (lawn)", "type": "festival", "price": "Free to watch", "note": "Part of the Seoul Winter Festival: members of the public walk a runway in hanbok, 14:00. Sign-up to take part closed on Dec 23; anyone can watch.", "link": "whats-on.html"},
  {"start": "2026-12-25", "end": "2026-12-25", "name": "Christmas Day", "where": "Nationwide", "type": "holiday", "price": "", "note": "Public holiday. Shops are open, but restaurants and popular spots get very busy.", "link": "winter.html"},
  {"start": "2026-12-31", "end": "2026-12-31", "name": "Bosingak bell-ringing", "where": "Jonggak, central Seoul", "type": "festival", "price": "Free", "note": "Seoul's New Year countdown, 23:15 to 00:25: the bell is struck 33 times at midnight, with a media-facade show on the pavilion. Roads around Jonggak close from 18:00 on Dec 31 to 07:00 on Jan 1. Line 1 trains skip Jonggak Station from 23:00, so use City Hall, Jongno 3-ga or Gwanghwamun. Subway lines 1–9 run late, with last trains reaching their terminals around 02:00, and nearby city buses also run until about 02:00 (Seoul city announcement).", "link": "winter.html"},
  {"start": "2026-12-26", "end": "2026-12-31", "name": "Myeongdong Square countdown week and New Year countdown", "where": "Myeongdong: Lotte Department Store main store, Noon Square, Myeongdong Theater", "type": "festival", "price": "Free", "note": "A food square of Korean winter snacks next to Euljiro 1-ga Station exit 7, a wishing wall and photo spots from Dec 26. On Dec 31: a K-culture parade down Myeongdong-gil at 21:30, stage shows from 23:00, then a countdown on the giant Lotte Town Light screen and about 3 minutes of fireworks, lasers and lights at midnight.", "link": "whats-on.html"},
  {"start": "2026-12-31", "end": "2026-12-31", "name": "Lotte World Tower New Year countdown and fireworks", "where": "Lotte World Tower and Seokchon Lake, Jamsil", "type": "festival", "price": "Free to watch outside", "note": "Fireworks over Seokchon Lake's east side start a few minutes before midnight, then the tower counts down to 2027 with fireworks and lasers until about 00:10. The tower, mall and parts of the lake path are closed to the public during the show, so watch from the lake's west side or the Olympic-ro area and leave plenty of time to get home: Jamsil Station gets extremely crowded. In Myeongdong, Lotte Department Store also plans a countdown on its new media facade.", "link": "winter.html"},
  {"start": "2027-01-01", "end": "2027-01-01", "name": "New Year's Day", "where": "Nationwide", "type": "holiday", "price": "", "note": "Public holiday. Sunrise spots on the east coast fill up the night before.", "link": "winter.html"},
  {"start": "2027-01-09", "end": "2027-01-31", "name": "Hwacheon Sancheoneo Ice Festival", "where": "Hwacheon, Gangwon-do", "type": "festival", "price": "Paid programs", "note": "Fish through holes in a frozen river, then grill your catch. Day tours run from Seoul.", "link": "tours.html"},
  {"start": "2027-01-01", "end": "2027-01-31", "name": "Pyeongchang Trout Festival", "where": "Jinbu, Pyeongchang, Gangwon-do (Odaecheon stream)", "type": "festival", "price": "Paid; last year ice fishing was ₩25,000", "note": "Ice fishing, heated tent fishing and catching trout by hand, plus sledding. Tent fishing is booked online (bookings opened Dec 15); the rest is sold at the gate, 09:00–17:00. <a href=\"ice-fishing-festivals.html\">How to go</a>", "link": "ice-fishing-festivals.html"},
  {"start": "2027-01-16", "end": "2027-02-14", "name": "Cheorwon Hantan River ice trekking", "where": "Cheorwon, Gangwon-do", "type": "festival", "price": "About ₩10,000 (last year; half returned as a local voucher)", "note": "Walk on the frozen river between basalt cliffs. Dates are as listed by Visit Korea; the organiser may shorten them if the ice is thin. <a href=\"ice-fishing-festivals.html\">Winter festivals guide</a>", "link": "winter.html"},
  {"start": "2027-02-06", "end": "2027-02-09", "name": "Seollal (Lunar New Year)", "where": "Nationwide", "type": "holiday", "price": "", "note": "The biggest holiday of the year (main day Feb 7). Some shops and restaurants close, and trains sell out.", "link": "winter.html"},
]
TYPE_LABEL = {"exhibition": "Exhibition", "festival": "Festival", "holiday": "Holiday", "sale": "Sale", "seasonal": "Seasonal"}
def _fmt(d):
    import datetime as _d
    x = _d.date.fromisoformat(d); return x.strftime("%b ") + str(x.day)
def _range(e):
    return _fmt(e["start"]) if e["start"] == e["end"] else f'{_fmt(e["start"])} – {_fmt(e["end"])}'
def _event_card(e, cls="ev"):
    return (f'<a class="{cls}" href="{e["link"]}" data-start="{e["start"]}" data-end="{e["end"]}">'
            f'<span class="ev-date">{_range(e)}</span><span class="ev-tag t-{e["type"]}">{TYPE_LABEL[e["type"]]}</span>'
            f'<b>{e["name"]}</b><small>📍 {e["where"]}</small>'
            + (f'<small>💰 {e["price"]}</small>' if e["price"] else "") + '<span class="ev-now">Now on</span></a>')
EVENT_JS = """<script>(function(){var t=new Date(Date.now()+9*36e5).toISOString().slice(0,10);
document.querySelectorAll('[data-start]').forEach(function(a){var s=a.dataset.start,e=a.dataset.end;
if(e<t){a.classList.add('past');}else if(s<=t){a.classList.add('live');}});
var strip=document.querySelector('.ev-strip');if(strip){[].slice.call(strip.children).forEach(function(a){if(a.classList.contains('past'))a.remove();});}})();</script>"""
def _ev_strip():
    return '<div class="ev-strip">' + "".join(_event_card(e) for e in EVENTS) + '</div>'
def _ev_months():
    import datetime as _d
    months = []
    for e in EVENTS:
        m = e["start"][:7]
        if m not in months: months.append(m)
    out = ""
    for m in months:
        label = _d.date.fromisoformat(m + "-01").strftime("%B %Y")
        out += f'<h2 id="m-{m}">{label}</h2><div class="ev-list">' + "".join(_event_card(e, "ev row") for e in EVENTS if e["start"][:7] == m) + "</div>"
    return out


# ---------- Winter photos (Wikimedia Commons; licenses checked 2026-11-30, hotlinked with credit) ----------
_WM = "https://upload.wikimedia.org/wikipedia/commons/thumb/"
PHOTOS = {
  "palace": dict(src=_WM+"f/fc/KOCIS_Korea_Snowfall_in_Gyeongbokgung_20_%2811318786585%29.jpg/960px-KOCIS_Korea_Snowfall_in_Gyeongbokgung_20_%2811318786585%29.jpg",
      alt="Gyeongbokgung Palace covered in fresh snow", cap="Gyeongbokgung after snowfall", href="attraction-tickets.html",
      by="Korea.net / KOCIS (Jeon Han)", lic="CC BY-SA 2.0", licurl="https://creativecommons.org/licenses/by-sa/2.0/", page="https://commons.wikimedia.org/wiki/File:KOCIS_Korea_Snowfall_in_Gyeongbokgung_20_(11318786585).jpg"),
  "palace2": dict(src=_WM+"7/7b/%EA%B3%A0%EA%B6%81%EC%9D%98_%EA%B2%A8%EC%9A%B8.jpg/960px-%EA%B3%A0%EA%B6%81%EC%9D%98_%EA%B2%A8%EC%9A%B8.jpg",
      alt="Snowy courtyard inside Gyeongbokgung Palace", cap="A quiet palace morning in winter", href="winter.html",
      by="신재미 (Shin Jaemi)", lic="CC BY 4.0", licurl="https://creativecommons.org/licenses/by/4.0/", page="https://commons.wikimedia.org/wiki/File:%EA%B3%A0%EA%B6%81%EC%9D%98_%EA%B2%A8%EC%9A%B8.jpg"),
  "gwanghwamun": dict(src=_WM+"6/6c/Nightview_of_the_Gwanghwamun_Square_2024.jpg/960px-Nightview_of_the_Gwanghwamun_Square_2024.jpg",
      alt="Gwanghwamun Square lit up at night", cap="Gwanghwamun Square at night", href="whats-on.html",
      by="Seoul Tourism Organization", lic="KOGL Type 1", licurl="https://www.kogl.or.kr/info/licenseTypeEn.do", page="https://commons.wikimedia.org/wiki/File:Nightview_of_the_Gwanghwamun_Square_2024.jpg"),
  "rink": dict(src=_WM+"8/8e/Seoul_Plaza_IceSatingRink_20150106_01_%2816218310495%29.jpg/960px-Seoul_Plaza_IceSatingRink_20150106_01_%2816218310495%29.jpg",
      alt="Skaters on the outdoor ice rink at Seoul Plaza", cap="Seoul Plaza ice rink", href="whats-on.html",
      by="Korea.net / KOCIS (Jeon Han)", lic="CC BY-SA 2.0", licurl="https://creativecommons.org/licenses/by-sa/2.0/", page="https://commons.wikimedia.org/wiki/File:Seoul_Plaza_IceSatingRink_20150106_01_(16218310495).jpg"),
  "lanterns": dict(src=_WM+"4/4c/Lantern_Sculptures_at_the_2019_Seoul_Lantern_Festival.jpg/960px-Lantern_Sculptures_at_the_2019_Seoul_Lantern_Festival.jpg",
      alt="Glowing lantern sculptures along Cheonggyecheon Stream", cap="Lanterns on Cheonggyecheon Stream", href="whats-on.html",
      by="Ethan Doyle White", lic="CC BY-SA 4.0", licurl="https://creativecommons.org/licenses/by-sa/4.0/", page="https://commons.wikimedia.org/wiki/File:Lantern_Sculptures_at_the_2019_Seoul_Lantern_Festival.jpg"),
  "tree": dict(src=_WM+"1/1a/Christmas_trees_of_Myeongdong_Cathedral_20231223.jpg/960px-Christmas_trees_of_Myeongdong_Cathedral_20231223.jpg",
      alt="Christmas trees lit up at Myeongdong Cathedral", cap="Christmas trees at Myeongdong Cathedral", href="whats-on.html",
      by="Nat4Eben", lic="CC BY-SA 4.0", licurl="https://creativecommons.org/licenses/by-sa/4.0/", page="https://commons.wikimedia.org/wiki/File:Christmas_trees_of_Myeongdong_Cathedral_20231223.jpg"),
  "myeongdong": dict(src=_WM+"7/72/Myeongdong_Crowd_at_Christmas%2C_Seoul.jpg/960px-Myeongdong_Crowd_at_Christmas%2C_Seoul.jpg",
      alt="Christmas lights and crowds on a Myeongdong street", cap="Myeongdong's Christmas lights", href="kbeauty.html",
      by="Ken Eckert", lic="CC BY-SA 4.0", licurl="https://creativecommons.org/licenses/by-sa/4.0/", page="https://commons.wikimedia.org/wiki/File:Myeongdong_Crowd_at_Christmas,_Seoul.jpg"),
}
def _ph_img(k, eager=False):
    p = PHOTOS[k]
    return f'<img src="{p["src"]}" alt="{p["alt"]}" loading="{"eager" if eager else "lazy"}" decoding="async" referrerpolicy="no-referrer">'
def _gallery(keys, title=None):
    h = f'<h2 class="section-title">{title}</h2>' if title else ""
    cards = "".join(f'<a class="ph" href="{PHOTOS[k]["href"]}">{_ph_img(k)}<span>{PHOTOS[k]["cap"]}</span></a>' for k in keys)
    return h + f'<div class="ph-strip">{cards}</div>' + _credits(keys)
def _banner(k):
    p = PHOTOS[k]
    return f'<figure class="ph-banner">{_ph_img(k, True)}<figcaption>{p["cap"]}</figcaption></figure>'
def _credits(keys):
    items = []
    for k in keys:
        p = PHOTOS[k]
        lic = f'<a href="{p["licurl"]}" rel="nofollow noopener" target="_blank">{p["lic"]}</a>' if p["licurl"] else p["lic"]
        items.append(f'{p["cap"]}: {p["by"]}, {lic}, <a href="{p["page"]}" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>')
    return '<details class="ph-credit nofx"><summary>📷 Photo credits</summary><p>' + "<br>".join(items) + '<br>Use of these photos does not imply endorsement by any government agency.</p></details>'

WHATS_ON = head("What's On in Korea", "Festivals, holidays and seasonal events at a glance, so you can plan your days without hours of research. Updated every season.") + facts(
    ("Biggest festival", "Seoul Winter Festival", "Dec 11 – Jan 31"),
    ("Big holiday", "Seollal", "Feb 6–9, 2027"),
    ("Shopping", "Korea Grand Sale", "Dec 23 – Feb 13")) + """
<section class="body">
""" + _gallery(["gwanghwamun","lanterns","rink","tree"]) + """
<p class="ev-key"><span class="ev-tag t-festival">Festival</span> <span class="ev-tag t-holiday">Holiday</span> <span class="ev-tag t-sale">Sale</span> <span class="ev-tag t-seasonal">Seasonal</span> · Events happening today are marked <b class="now-mark">Now on</b>.</p>
""" + _ev_months() + """
<div class="note">Dates come from organizers and official announcements and can change, especially for ice festivals that depend on the weather. Check the official site before you travel. See something missing? <a href="mailto:info@ktravelkit.com?subject=Event%20suggestion">Tell us</a>.</div>
<p>Planning around the cold? See <a href="what-to-wear.html">what to wear</a>, <a href="korea-in-january.html">Korea in January</a>, <a href="new-year-sunrise-korea.html">New Year sunrise spots</a> and <a href="winter.html">the full winter guide</a>.</p>
</section>
""" + EVENT_JS
WHATS_ON_FAQ = [
  ("What festivals are in Korea in winter 2026–27?", "The Seoul Winter Festival (Dec 11, 2026 – Jan 31, 2027), the Hwacheon Sancheoneo Ice Festival (Jan 9–31, 2027) and the Cheorwon Hantan River ice trekking (Jan 16 – Feb 14, 2027) are the big ones. Seollal, the Lunar New Year, falls on Feb 6–9, 2027."),
  ("When is Seollal in 2027?", "February 6–9, 2027, with the main day on February 7. Some shops and restaurants close, and trains and buses sell out early."),
]

# Main categories: Eat / Do / Glow  (slug, icon, name, sub, tint, [(slug, chip)])
MAIN3 = [
  ("kfood", "🍜", "Eat", "Local favorites · price per person", "#fff1e6",
     [("kfood", "Dishes to try"), ("kfood", "Booking tips"), ("last-minute-deals", "Deals")]),
  ("do", "🎟️", "Do", "Day tours · activities · tickets & passes", "#e8f6f1",
     [("tours", "Day tours"), ("activities", "Activities"), ("attraction-tickets", "Tickets"), ("whats-on", "Festivals")]),
  ("glow", "✨", "Glow", "Hair · head spa · nails · skin clinics", "#fdeef4",
     [("beauty-salons", "Hair & nails"), ("massage-spa", "Massage & spa"), ("skin-clinics", "Skin clinics"), ("kbeauty", "K-beauty")]),
]
# Before you fly: shown prominently
CATS_FLY = [
  ("e-arrival-card", "🛬", "e-Arrival Card", "#e8f6f1"),
  ("k-eta-2027", "🛂", "K-ETA", "#eef3ff"),
  ("before-you-go", "📶", "eSIM & airport", "#fff6e0"),
  ("emergency", "🆘", "Emergency", "#ffeceb"),
]
CATS_PLAN = [
  ("faq", "❓", "Top 50 questions", "#eef3ff"),
  ("winter", "❄️", "Winter 26/27", "#eaf4ff"),
  ("what-to-wear", "🧥", "What to wear", "#f2edff"),
  ("save-money", "💸", "Travel for less", "#e8f6f1"),
  ("tips", "💡", "Local tips", "#fff1e6"),
]
def _main3():
    out = '<div class="main3">'
    for sl, ic, nm, sub, tint, chips in MAIN3:
        out += (f'<div class="m3" style="--tint:{tint}"><a class="m3-head" href="{sl}.html" data-name="{nm.lower()} {sub.lower()}">'
                f'<span class="m3-ic">{ic}</span><span class="m3-t"><b>{nm}</b><span>{sub}</span></span></a>'
                '<div class="chips">' + "".join(f'<a class="chip" href="{c}.html">{t}</a>' for c, t in chips) + '</div></div>')
    return out + "</div>"
# "Guess you'll like" feed: (slug, icon, title, meta)
FEED = [
  ("e-arrival-card", "🛬", "Korea e-Arrival Card: when and how to submit", "Entry · 5 min"),
  ("massage-spa", "♨️", "Jjimjilbang 101: how Korean spas work", "Massage & spa · 4 min"),
  ("kfood", "🍜", "Ten dishes to try first, and how to book busy places", "Restaurants · 6 min"),
  ("beauty-salons", "💇", "Booking a Seoul hair salon as a visitor", "Hair & nails · 4 min"),
  ("winter", "❄️", "Winter 2026–27: festivals, ski days and Seollal", "Seasonal · 6 min"),
  ("attraction-tickets", "🎟️", "Palaces, towers and theme parks for less", "Tickets · 4 min"),
  ("kbeauty", "🛍️", "Shop now, get it at your hotel tonight", "Shopping · 5 min"),
  ("before-you-go", "🧳", "eSIM, airport transfers and apps to install", "Before you go · 7 min"),
]
def _tiles(cats, cls="cat-grid"):
    return f'<div class="{cls}">' + "".join(
        f'<a class="cat" href="{s}.html" data-name="{n.lower()}"><span class="ic" style="--tint:{t}">{i}</span><span class="nm">{n}</span></a>'
        for s, i, n, t in cats) + "</div>"

# Trending reels: paste public Instagram reel/post URLs here (newest first).
# Each is shown with Instagram's official embed; add a one-line note in your own words.
REELS = [
  # {"url": "https://www.instagram.com/reel/XXXXXXXX/", "note": "Seoul's new late-night Firefly Bus"},
]
def _reels():
    if not REELS:
        return '<p class="empty-reels"><b>🔄 Updating with the latest reels.</b> The places, food and pop-ups everyone in Korea is talking about right now are on their way.</p>'
    items = "".join(
        f'<figure class="reel"><blockquote class="instagram-media" data-instgrm-permalink="{r["url"]}" data-instgrm-version="14"><a href="{r["url"]}" rel="noopener">View on Instagram</a></blockquote>'
        + (f'<figcaption>{r["note"]}</figcaption>' if r.get("note") else "") + "</figure>" for r in REELS)
    return f'<div class="reels">{items}</div><script async src="https://www.instagram.com/embed.js"></script>'

def _feed():
    return '<div class="feed">' + "".join(
        f'<a class="feed-item" href="{sl}.html"><span class="thumb">{ic}</span><span class="ft"><b>{t}</b><small>{m}</small></span></a>'
        for sl, ic, t, m in FEED) + "</div>"

def _dcards(items):
    return '<div class="dest-grid">' + "".join(
        f'<a class="dest-card" href="{h}" style="--c1:{c1};--c2:{c2}"><img src="img/{h[:-5]}.jpg" alt="" loading="lazy" decoding="async"><span class="dc-t"><b>{t}</b><small>{d}</small></span></a>' for h, t, d, c1, c2 in items) + "</div>\n"

DEST_CARDS = [
    ("seoul.html", "Seoul", "Palaces, food alleys, K-beauty and nightlife in the capital", "#1f3b73", "#c8102e"),
    ("busan.html", "Busan", "Beaches, seafood markets and hillside villages on the south coast", "#0b5a7a", "#2bb3c0"),
    ("jeju.html", "Jeju", "Volcanic island: Hallasan, sunrise peak, coastal trails and tangerines", "#1f6b3a", "#f29b30"),
]

# HOME is defined further down (after DEALS), see "Home page".

DO_HUB = head("Tours, Tickets &amp; Activities", "The best-value ways to see Korea: day trips worth the money, hands-on experiences, and tickets and passes that cut the cost.") + places("do", "Best-value things to do") + booking.cards("do") + booking.ask_box("Hanbok rental", "Want us to book a class, hanbok or ticket?") + facts(
    ("Unlimited Seoul transit", "₩5,000", "per day (Climate Card)"),
    ("Palaces", "Free", "if you wear hanbok"),
    ("Booking online", "Often cheaper", "than the ticket window")) + DISCLOSE + """
<section class="body">
<div class="hub">
<a class="hub-card" href="ski-korea.html"><span>⛷️</span><b>Skiing</b><small>2026–27 opening dates, resorts near Seoul and ski buses</small></a>
<a class="hub-card" href="tours.html"><span>🚌</span><b>Day tours</b><small>Nami Island, DMZ, ski days, and when a private tour is worth it</small></a>
<a class="hub-card" href="activities.html"><span>⛷️</span><b>Activities</b><small>Ice fishing, cooking and K-pop classes, temple stays</small></a>
<a class="hub-card" href="kpop-concert-tickets.html"><span>🎤</span><b>K-pop concert tickets</b><small>Which site, presales, passport pickup</small></a>
<a class="hub-card" href="attraction-tickets.html"><span>🎟️</span><b>Tickets</b><small>Palaces, towers and theme parks for less</small></a>
<a class="hub-card" href="korea-passes.html"><span>💳</span><b>Passes</b><small>Discover Seoul, Busan, K-Tour, Korail &amp; Climate Card compared</small></a>
<a class="hub-card" href="getting-around-korea.html"><span>🚇</span><b>Getting around</b><small>Subway, buses, taxis, KTX and apps</small></a>
<a class="hub-card" href="korean-etiquette.html"><span>🙇</span><b>Etiquette</b><small>Table manners, tipping, temples</small></a>
<a class="hub-card" href="where-to-stay-korea.html"><span>🏨</span><b>Where to stay</b><small>Hotels, hanok, guesthouses, areas</small></a>
<a class="hub-card" href="seoul-itinerary.html"><span>🗺️</span><b>Seoul itinerary</b><small>3-day and 5-day plans</small></a>
<a class="hub-card" href="muslim-friendly-korea.html"><span>🕌</span><b>Muslim-friendly travel</b><small>Halal food, mosques, prayer rooms</small></a>
<a class="hub-card hot" href="last-minute-deals.html"><span>⏰</span><b>Last-minute deals</b><small>Unsold spots, discounted</small></a>
</div>
<h2>How to get the best value</h2>
<ul>
<li><b>Free beats cheap.</b> Palaces are free in hanbok, and many museums and the Cheonggyecheon and Han River walks cost nothing.</li>
<li><b>Bundle.</b> Combo tickets (for example, a theme park with an observation deck) usually cost less than two separate tickets.</li>
<li><b>Go on a weekday.</b> Tours and activities are cheaper and quieter Monday to Thursday.</li>
<li><b>Check what's included.</b> A cheap day tour that leaves out entry fees or lunch can end up costing more.</li>
</ul>
""" + partner("Klook", "KKday") + """
</section>
"""
GLOW_HUB = head("Hair, Spa &amp; Skin", "Korean beauty at fair prices: how to book salons, spas and clinics as a visitor, and how to avoid surprise charges.") + places("glow", "Best-value beauty & spa") + booking.cards("glow") + booking.ask_box("Hair salon / haircut", "Want us to book a salon, spa or clinic for you?") + facts(
    ("Deposits", "A few thousand won", "to hold a salon slot"),
    ("Tourist VAT refund on treatments", "Ended", "Dec 31, 2025"),
    ("Tipping", "Not expected", "anywhere in Korea")) + DISCLOSE + """
<section class="body">
<div class="hub">
<a class="hub-card" href="beauty-salons.html"><span>💇</span><b>Hair &amp; nails</b><small>Korean cuts, head spas, facials and nail art</small></a>
<a class="hub-card" href="massage-spa.html"><span>💆</span><b>Massage &amp; spa</b><small>Jjimjilbang, body scrubs and foot massage</small></a>
<a class="hub-card" href="skin-clinics.html"><span>✨</span><b>Skin clinics</b><small>How to choose a clinic and plan treatments</small></a>
<a class="hub-card" href="kbeauty.html"><span>🛍️</span><b>K-beauty shopping</b><small>Olive Young, tax refunds and same-day hotel delivery</small></a>
<a class="hub-card hot" href="last-minute-deals.html"><span>⏰</span><b>Last-minute deals</b><small>Salon slots that haven't been booked, discounted</small></a>
</div>
<h2>How to avoid surprise charges</h2>
<ul>
<li><b>Ask for the total before you start.</b> Long hair, extra product and detailed nail art often cost more than the "from" price.</li>
<li><b>Compare per-minute prices</b> at massage shops, and choose places that list prices clearly.</li>
<li><b>At clinics, get the quote in writing,</b> including numbing cream, aftercare and follow-ups.</li>
</ul>
</section>
"""

BEFORE = head("Before You Fly", "Everything to sort out before your flight: entry, money, staying connected, getting around, and the apps that make life easy.") + facts(
    ("K-ETA for 22 countries & regions", "Not needed", "through Dec 31, 2027"),
    ("e-Arrival Card", "≤ 3 days", "before you land · free"),
    ("Seoul transit pass", "₩5,000", "per day (1-day Climate Card)"),
    ("Seoul taxi base fare", "₩4,800", "approx., standard taxi")) + """
<section class="body">
<div class="note"><b>First things first:</b> almost every visitor must submit the free <a href="e-arrival-card.html">e-Arrival Card</a> online, from 3 days before arrival until passport control. <a href="e-arrival-card.html">See how →</a></div>
<h2>1. Entry: K-ETA and the e-Arrival Card</h2>
<p><b>K-ETA</b> is Korea's online travel authorization for visa-free visitors. On November 23, 2026, Korea's Ministry of Justice extended the temporary exemption by another year, so travelers from the 22 covered countries and regions do <b>not</b> need a K-ETA for arrivals through <b>December 31, 2027</b>. The list includes the United States, Canada, the United Kingdom, Australia, New Zealand, Japan, Singapore, Hong Kong, Macao, Taiwan and much of Western Europe.</p>
<p>Full details and the country list: <a href="k-eta-2027.html">K-ETA in 2027</a>.</p>
<p>Not on the list? You may need a K-ETA (fee ₩10,000, non-refundable) or a visa. The official K-ETA site shows an "exempt" message when you enter an exempt nationality, so it is the quickest way to check.</p>
<p><b>e-Arrival Card.</b> Since January 1, 2026, foreign visitors submit their arrival card online instead of on paper. It is free and can be submitted from three days before you arrive (Korea time) until you reach passport control. Travelers who hold a valid K-ETA can skip it. <a href="e-arrival-card.html">Step-by-step guide →</a></p>
<div class="note warn">Only use the official sites linked at the bottom of this page. Lookalike sites charge "service fees" for forms that are free or cost ₩10,000 on the real site.</div>

<h2>2. Money</h2>
<ul>
<li>Cards (Visa, Mastercard) work almost everywhere in cities, including taxis and convenience stores.</li>
<li>Carry some cash for street food, traditional markets and topping up transit cards. <a href="money-in-korea.html">Cards, ATMs and where to exchange →</a></li>
<li>Shopping? Many stores refund the 10% VAT on the spot for foreign visitors. See <a href="save-money.html">Save money</a> for the rules.</li>
</ul>

<h2>3. Staying connected: eSIM, SIM or pocket Wi-Fi</h2>
<table><thead><tr><th>Option</th><th>Best for</th><th>Watch out for</th></tr></thead><tbody>
<tr><td>eSIM</td><td>Newer phones; set up before you fly</td><td>Many are data-only (no Korean phone number)</td></tr>
<tr><td>Physical SIM</td><td>Longer stays; some include a local number</td><td>Pick-up hours at the airport counter</td></tr>
<tr><td>Pocket Wi-Fi</td><td>Groups sharing one connection</td><td>Battery life; one person carries it</td></tr>
</tbody></table>
<p>A Korean phone number makes some local apps easier, but the tourist-friendly apps below work without one.</p>
<p>The easiest option for most visitors is a Korea eSIM: buy it online, scan the QR code at home, and switch it on when you land. Check first that your phone supports eSIM and isn't carrier-locked.</p>
""" + plink(("Airalo", "Get a Korea eSIM on Airalo")) + partner("Klook", "KKday") + DISCLOSE + """

<h2>4. From Incheon Airport into Seoul</h2>
<div class="scroll"><table><thead><tr><th>Option</th><th>Time to central Seoul</th><th>Good for</th></tr></thead><tbody>
<tr><td>AREX Express train</td><td>43 min from Terminal 1, 51 min from Terminal 2, non-stop to Seoul Station. Reserved seat, ₩13,000 for adults (₩9,500 for children)</td><td>Light luggage, daytime arrivals</td></tr>
<tr><td>AREX all-stop train</td><td>About 1 hour to Seoul Station, with stops at Gimpo Airport and Hongik Univ. About ₩4,750 from T1 or ₩5,350 from T2 with a T-money card</td><td>Budget travelers, hotels in Hongdae</td></tr>
<tr><td>Airport limousine bus</td><td>About 60–90 min, depending on traffic</td><td>Hotels near a bus stop, heavy bags</td></tr>
<tr><td>Taxi from the rank</td><td>About 1 hour</td><td>Late arrivals, small groups</td></tr>
<tr><td>Pre-booked private transfer</td><td>About 1 hour, door to door</td><td>Families, lots of luggage, late-night flights</td></tr>
</tbody></table></div>
<p><a href="incheon-airport-to-seoul.html">Full airport guide: late-night buses after the last train, taxi night rates and which terminal you land at →</a></p>
<p>Only changing planes? See the <a href="incheon-layover.html">Incheon layover guide</a>.</p>
<p>A pre-booked transfer means a fixed price and a driver waiting at arrivals with your name. For example, Welcome Pickups lists Incheon to central Seoul from about €98 (more at night), for up to 3 people in a sedan.</p>
""" + plink(("Welcome Pickups", "Book an airport transfer (Welcome Pickups)"), ("Kiwitaxi", "Compare transfers on Kiwitaxi")) + """

<h2>5. Getting around</h2>
<p>Seoul's subway and buses are cheap, clean and signed in English. You pay with a transit card.</p>
<div class="scroll"><table><thead><tr><th>Card</th><th>How it works</th><th>Good for</th></tr></thead><tbody>
<tr><td>Climate Card (short-term)</td><td>Unlimited Seoul subway and city buses for 1, 2, 3, 5 or 7 days. Starts as soon as you charge it.</td><td>Busy days in Seoul</td></tr>
<tr><td>T-money</td><td>Pay per ride; top up with cash at stations and convenience stores.</td><td>Trips outside Seoul, airport trains, taxis</td></tr>
</tbody></table></div>
<p>Prices and the full comparison are on <a href="save-money.html">Save money</a>.</p>

<h3 id="transfers">Free transfers: the rules that save you money</h3>
<p>With a transit card, switching between the subway and buses in and around Seoul counts as one journey: you pay for the distance, not for each ride. To get the discount:</p>
<ul>
<li><b>Tap out when you get off the bus</b>, at the reader by the back door. If you forget, the next ride charges you a full new fare.</li>
<li><b>Board the next bus or train within 30 minutes</b> of tapping out. From 21:00 to 07:00 you get 60 minutes.</li>
<li>Up to <b>4 transfers (5 rides)</b> count as one journey.</li>
<li>Getting back on the same bus route doesn't count as a transfer. Leaving the subway gates and coming back in starts a new fare too.</li>
<li><b>One card per person.</b> Each traveller needs their own card on the subway.</li>
<li><b>Early-bird discount:</b> start your first ride before 06:30 and the base fare is 20% cheaper.</li>
</ul>

<h3>Between cities: KTX high-speed trains</h3>
<p>The KTX is the fastest way to reach Busan (about 2.5 hours from Seoul), Gyeongju, Daegu, Jeonju or Gangneung. Three changes in autumn 2026 make it easier for visitors:</p>
<ul>
<li><b>One operator, lower fares.</b> On September 1, 2026, the KTX and the SRT merged into a single KTX service. KTX fares dropped by about 10% on average to match the old SRT fares, and trains from Suseo Station in southern Seoul (handy for Gangnam) are now part of the same system.</li>
<li><b>One app.</b> Search and book trains from both Seoul Station and Suseo Station in the <b>Korail+</b> app or on the Korail website, which has English pages and accepts foreign cards.</li>
<li><b>Book up to two months ahead.</b> Since October 1, 2026, tickets go on sale two months before departure instead of one. Book early for Seollal (Feb 6–9, 2027) and other holidays.</li>
</ul>
<p>Plans changed? On the same route, you can usually move your ticket to another train within 7 days either side, free of charge, up to 30 minutes before departure. Cancelling for a refund costs more on weekends and close to departure.</p>
<p><b>Heading to Busan? Look at the K-Tour Pass.</b> Since October 1, 2026, foreign visitors can buy this ₩15,000 pass from Klook or Hop&amp;Hop (Webtour). It is a pilot run by Korea's tourism ministry and the Korea Tourism Organization. Pick one of two options: 40% off your train or bus to Busan, or a discount on a Korail Pass. Both options also give free entry to one of about 35 paid Busan attractions and discounts at about 50 shops and restaurants. Pilot benefits are scheduled to end on December 31, 2026, so check the dates before you buy. <a href="korea-passes.html#ktour">How the K-Tour Pass works →</a></p>
<p><b>Is the Korail Pass (KR Pass) worth it?</b> The pass is for foreign visitors only. Adult prices start at ₩131,000 for any 2 days within 10 days (₩186,000 for 3 days). Now that fares have dropped, a simple Seoul–Busan return usually costs less with regular tickets. The pass pays off when you take two or more long trips on the same day, or visit three or more cities. Compare it with regular fares in the Korail+ app before you buy.</p>

<h2>6. Install these apps before you fly</h2>
<ul>
<li><b>Naver Map</b> or <b>Kakao Map</b> — Google Maps doesn't give full walking and driving directions in Korea.</li>
<li><b>K.Ride</b> (by Kakao Mobility) or <b>Uber</b> — taxis with a foreign phone number and foreign card. Register your card at home; verification texts can be slow on airport Wi-Fi.</li>
<li><b>Papago</b> — translation, including menus through the camera.</li>
<li>A bookmark to the official <b>e-Arrival Card</b> site.</li>
</ul>
</section>
"""
BEFORE_FAQ = [
  ("Do I need a K-ETA for a winter 2026–27 trip?", "Not if you are a national of one of the 22 exempt countries and regions: the exemption now runs through December 31, 2027. Everyone else should check the official K-ETA site."),
  ("Is the e-Arrival Card free?", "Yes. Submit it on the official site up to three days before you arrive. Sites that charge for it are not the government site."),
  ("Can foreigners book KTX tickets two months ahead?", "Yes. Since October 1, 2026, Korail sells tickets up to two months before departure. Use the Korail+ app or the Korail website in English."),
  ("Can I use Google Maps in Korea?", "For searching places, yes, but it does not give full walking or driving directions in Korea. Use Naver Map or Kakao Map for routes."),
]
BEFORE_SRC = [("Seoul Metropolitan Government: integrated transfer discount (Korean)", "https://news.seoul.go.kr/traffic/transfer_discount"), ("Korail (train tickets, English)", "https://www.letskorail.com/"), ("K-Tour Pass pilot (Korea.net)", "https://www.korea.net/NewsFocus/FoodTravel/view?articleId=300427"), ("AREX Airport Railroad", "https://www.airportrailroad.com/"), ("K-ETA official site", "https://www.k-eta.go.kr/"), ("e-Arrival Card official site", "https://www.e-arrivalcard.go.kr/"), ("Visit Korea (Korea Tourism Organization)", "https://english.visitkorea.or.kr/")]

WINTER = head("Korea in Winter", "December to February is cold, bright and cheaper than spring. Here is what's on, what closes, and how to plan around it.") + facts(
    ("Korea Grand Sale", "Dec 23 – Feb 13", "discounts & gifts for foreign visitors"),
    ("Seollal (Lunar New Year)", "Feb 6 – 9", "national holiday; main day Feb 7"),
    ("Hwacheon Ice Festival", "Jan 9 – 31", "ice fishing on a frozen river"),
    ("Seoul nights", "Below 0°C", "often; dress in layers")) + """
""" + _banner("palace2") + _credits(["palace2"]) + """
<section class="body">
<h2>Key dates at a glance</h2>
<div class="scroll"><table><thead><tr><th>Dates</th><th>What</th><th>Why it matters</th></tr></thead><tbody>
<tr><td class="num">Dec 11 – Jan 31</td><td>Seoul Winter Festival</td><td>Seoul's big citywide winter festival: light shows, Christmas markets and media art around Gwanghwamun Square, Cheonggyecheon Stream, Seoul Plaza, DDP, Bosingak and the Han River. Each program has its own dates, so check before you go.</td></tr>
<tr><td class="num">Dec 18 – Feb 9</td><td>Seoul Plaza ice rink</td><td>Outdoor skating in front of City Hall for ₩1,000 a session, skates and helmet included. Open late on Fridays and Saturdays (until 00:30). Half the tickets are sold online, half on site.</td></tr>
<tr><td class="num">Dec 23 – Feb 13</td><td>Korea Grand Sale</td><td>Korea's winter shopping and culture festival for foreign visitors, with discounts, coupons and gifts at participating businesses.</td></tr>
<tr><td class="num">Dec 24 – 27</td><td>Han River Christmas market</td><td>A Christmas market at Ttukseom Hangang Park. A Finnish-style outdoor "night sauna" with river views is planned at the same park from Dec 24 to 31; sign-ups had not opened yet when we checked.</td></tr>
<tr><td class="num">Dec 25</td><td>Christmas (public holiday)</td><td>Busy shopping districts and festive lights; book restaurants ahead.</td></tr>
<tr><td class="num">Dec 31</td><td>Bosingak bell-ringing</td><td>Seoul's New Year countdown: the old bell is rung at midnight. Expect huge crowds; roads close from 18:00, Line 1 skips Jonggak Station from 23:00, and subways and nearby buses run until about 02:00.</td></tr>
<tr><td class="num">Jan 1</td><td>New Year's Day (public holiday)</td><td>Sunrise trips to the east coast are a Korean tradition.</td></tr>
<tr><td class="num">Jan 9 – 31</td><td>Hwacheon Sancheoneo Ice Festival</td><td>Ice fishing and winter games in Gangwon. 2027 prices and programs are still being finalised.</td></tr>
<tr><td class="num">Jan 16 – Feb 14</td><td>Cheorwon Hantan River Ice Trekking</td><td>Walk on the frozen river between basalt cliffs.</td></tr>
<tr><td class="num">Feb 6 – 9</td><td>Seollal (Lunar New Year)</td><td>The biggest family holiday of the year. See below.</td></tr>
</tbody></table></div>

<h2>Seollal: what to expect (Feb 6–9, 2027)</h2>
<p>Seollal falls on <b>Sunday, February 7, 2027</b>, and the holiday runs from Saturday the 6th to Tuesday the 9th (the 9th is a substitute holiday). Millions of people travel to their hometowns, so:</p>
<ul>
<li><b>Book trains and intercity buses early.</b> KTX seats on the days before and after the holiday sell out.</li>
<li><b>Some places close.</b> Many family-run restaurants and traditional market stalls close for one or more days. Big chains, convenience stores and most attractions in central Seoul stay open, but check opening days before you go.</li>
<li><b>Seoul feels quieter.</b> With so many people away, central Seoul can be calmer than usual, which suits sightseeing.</li>
</ul>

<h2>Best winter experiences</h2>
<h3>Ice festivals</h3>
<p>Gangwon's frozen rivers host ice fishing, sledding and snow sculptures in January. Festivals depend on ice thickness, so check the organiser's notices a few days before you go. <a href="ice-fishing-festivals.html">Compare the ice festivals</a> · <a href="korea-in-january.html">Korea in January</a></p>
<h3>Skiing and snowboarding</h3>
<p><a href="ski-korea.html">Full ski guide: 2026–27 opening dates, resorts near Seoul and shuttles →</a></p>
<p>Resorts in Gangwon and Gyeonggi run from roughly December to early March, depending on snow. Day trips with shuttle, lift pass and rental bundled together are popular with first-timers. See <a href="tours.html">Tours</a>.</p>
<h3>Warming up like a local</h3>
<p>A <i>jjimjilbang</i> (Korean spa and sauna) is the classic winter refuge: hot pools, heated floors and snacks, often open late.</p>
<h3>Winter street snacks</h3>
<p>Look for <i>bungeoppang</i> (fish-shaped pastry filled with sweet red bean), <i>hotteok</i> (syrup-filled pancakes) and roasted sweet potatoes and chestnuts. Stalls usually take cash or bank transfer only, so carry a few ₩1,000 notes. Strawberry season also starts in winter, and cafés roll out strawberry desserts. More in <a href="kfood.html">K-Food</a>.</p>
<h3>Late nights in Seoul</h3>
<p>Seoul is pushing its night-time offer. A new late-night "Firefly Bus" (<i>Bandeutburi</i> bus) links nightlife areas rather than residential areas. Route 01 runs between Gangnam and Hongik Univ. stations via Seoul Station, Myeongdong, DDP and Gwanghwamun, roughly 11:20 pm to 2:10 am, for about ₩3,000. It is new, so check the stop and times on a map app before you rely on it.</p>
<p>Next: <a href="what-to-wear.html">what to wear for a Korean winter</a>.</p>
</section>
"""
WINTER_FAQ = [
  ("Is winter a good time to visit Korea?", "Yes, if you dress for the cold. It is quieter than spring and autumn, the Korea Grand Sale runs through most of the season, and you get snow activities you can't do at other times."),
  ("What's on in Seoul in December 2026?", "The Seoul Winter Festival runs from December 11, 2026 to January 31, 2027 around Gwanghwamun, Cheonggyecheon, Seoul Plaza, DDP, Bosingak and the Han River. The Seoul Plaza ice rink opens on December 18, and a Christmas market runs at Ttukseom Hangang Park from December 24 to 27."),
  ("What closes during Seollal?", "Many small family-run restaurants and market stalls close for part of the holiday. Convenience stores, big chains and most major attractions stay open, but always check the specific place."),
]
WINTER_SRC = [("Visit Korea — festivals", "https://english.visitkorea.or.kr/"), ("Seoul Metropolitan Government — news", "https://mediahub.seoul.go.kr/"), ("Seoul Winter Festival — programs", "https://winta.co.kr/"),("Hwacheon Sancheoneo Ice Festival", "https://www.narafestival.com/")]

WEAR = head("What to Wear", "Korea has four strong seasons. Winters are cold and dry, summers are hot and humid. Here's how to pack, and how locals actually dress.") + facts(
    ("Dec – Feb", "Layers", "plus a windproof outer coat"),
    ("Cold snaps", "−10°C", "or lower, with wind chill"),
    ("Indoors & subway", "Warm", "easy-to-remove layers win")) + """
<section class="body">
<h2>Seoul, month by month</h2>
<div class="scroll"><table><thead><tr><th>Month</th><th>What it feels like</th><th>Pack</th></tr></thead><tbody>
<tr><td>Dec</td><td>Cold, dry, occasional snow</td><td>Padded coat, thermal layers, hat, gloves</td></tr>
<tr><td>Jan</td><td>The coldest month; freezing nights</td><td>Long padded coat, thermals, warm boots</td></tr>
<tr><td>Feb</td><td>Still cold, slowly easing</td><td>Same as January; scarf for wind</td></tr>
<tr><td>Mar</td><td>Chilly mornings, mild afternoons</td><td>Light coat, sweater, layers</td></tr>
<tr><td>Apr</td><td>Mild; cherry blossoms</td><td>Light jacket, long sleeves</td></tr>
<tr><td>May</td><td>Warm and pleasant</td><td>T-shirts plus a light layer for evenings</td></tr>
<tr><td>Jun</td><td>Warm, getting humid</td><td>Breathable clothes, light rain jacket</td></tr>
<tr><td>Jul</td><td>Hot, humid, monsoon rain</td><td>Quick-dry clothes, umbrella, sandals</td></tr>
<tr><td>Aug</td><td>Hottest month, humid</td><td>Light, breathable clothes; sun protection</td></tr>
<tr><td>Sep</td><td>Warm days, cooler evenings</td><td>T-shirts plus a light jacket</td></tr>
<tr><td>Oct</td><td>Crisp and clear; autumn leaves</td><td>Jacket, sweater, layers</td></tr>
<tr><td>Nov</td><td>Cool to cold; first frosts</td><td>Warm coat, sweater, scarf</td></tr>
</tbody></table></div>

<h2>How locals dress for winter</h2>
<p>Look around a Seoul subway in January and you'll see one thing everywhere: the <b>long padded coat</b>, often down-filled and reaching below the knee. It blocks wind on exposed walks, and it comes off easily once you're inside.</p>
<p>That's the key to Korean winters: it's freezing outside but warm inside. Shops, cafés, the subway and heated floors in restaurants can feel hot. Wear thin warm layers you can open or take off, rather than one huge sweater.</p>

<h2>Winter packing checklist</h2>
<ul>
<li>Thermal base layer (top and leggings)</li>
<li>Long padded or down coat, ideally windproof</li>
<li>Hat, scarf and touchscreen gloves</li>
<li>Warm socks and waterproof shoes with good grip for icy pavements</li>
<li>Hand warmers ("hot packs") — cheap at any convenience store</li>
<li>Lip balm and moisturiser: winter air is very dry</li>
<li>A plug adapter if you need one: Korea uses 220 V, 60 Hz with round two-pin sockets (types C and F, the same as most of Europe). Phone and laptop chargers usually handle 100–240 V; hair dryers and straighteners from the US or Japan often do not.</li>
</ul>
<div class="note">Going skiing? See our <a href="ski-korea.html">Korea ski guide</a>. You don't need to pack ski gear. Resorts and nearby rental shops rent jackets, pants and equipment, and many day tours include rental.</div>
</section>
"""
WEAR_FAQ = [
  ("Does it snow in Seoul?", "Sometimes, usually light snow a few times each winter. Gangwon Province in the east gets much more, which is why the ski resorts are there."),
  ("Should I bring a big coat or buy one in Korea?", "Either works. Seoul has many affordable clothing stores selling padded coats, so if you arrive cold you can buy one on day one."),
]

SAVE = head("Save Money in Korea", "Small savings add up: unlimited transit passes, free palace entry, VAT refunds and the seasonal sale for foreign visitors.") + facts(
    ("Climate Card, 7 days", "₩20,000", "unlimited Seoul subway & bus"),
    ("Gyeongbokgung entry", "₩3,000", "free if you wear hanbok"),
    ("Tax refund from", "₩15,000", "per purchase at tax-free stores"),
    ("Korea Grand Sale", "Dec 23 – Feb 13", "winter 2026–27")) + """
<section class="body">
<div class="note">Comparing city attraction passes, the K-Tour Pass or the Korail Pass? <a href="korea-passes.html">See all six tourist passes →</a></div>
<h2>Transit: the Climate Card short-term pass</h2>
<div class="scroll"><table><thead><tr><th>Pass</th><th>Price</th><th>Per day</th></tr></thead><tbody>
<tr><td>1 day</td><td class="num">₩5,000</td><td class="num">₩5,000</td></tr>
<tr><td>2 days</td><td class="num">₩8,000</td><td class="num">₩4,000</td></tr>
<tr><td>3 days</td><td class="num">₩10,000</td><td class="num">₩3,333</td></tr>
<tr><td>5 days</td><td class="num">₩15,000</td><td class="num">₩3,000</td></tr>
<tr><td>7 days</td><td class="num">₩20,000</td><td class="num">₩2,857</td></tr>
</tbody></table></div>
<p>It covers Seoul's subway lines and Seoul city buses, and starts as soon as you charge it. If you'll take three or more rides a day, it usually beats paying per ride. For trips outside Seoul, keep a T-money card too.</p>

<h2>Palaces: free entry in hanbok</h2>
<ul>
<li><b>Gyeongbokgung</b> costs ₩3,000 for adults (foreign visitors 19–64). Visitors wearing hanbok, seniors 65+ and young children get in free. <a href="hanbok-rental.html">Hanbok rental guide →</a></li>
<li>An <b>integrated palace ticket</b> (₩6,000) covers Gyeongbokgung, Changdeokgung, Changgyeonggung, Deoksugung and Jongmyo.</li>
<li>Gyeongbokgung is <b>closed on Tuesdays</b>. In winter (Nov–Feb) it's open 9:00–17:00, last entry an hour before closing.</li>
</ul>
<div class="note">In October 2026 the palace authority said it would review the free-hanbok rule and a possible fee increase, with nothing decided yet. Check the official site before you go.</div>

<h2 id="tax">Tax refunds on shopping</h2>
<ul>
<li>Buy at least <b>₩15,000</b> in one transaction at a "Tax Free" or "Tax Refund" store. Some smaller shops set a higher minimum.</li>
<li>Many stores take the tax off at the till ("immediate refund") for purchases up to <b>₩1,000,000</b> per receipt, up to ₩5,000,000 per trip. Bring your passport.</li>
<li>For bigger purchases, claim the refund at the airport before you check in.</li>
<li>Since January 1, 2026, cosmetic and aesthetic procedures no longer qualify.</li>
<li>What to buy and where: <a href='seoul-souvenirs.html'>Seoul souvenirs</a></li>
</ul>

<h2>The Korea Grand Sale (Dec 23, 2026 – Feb 13, 2027)</h2>
<p>A government-run festival for foreign visitors, held every winter since 2011. Participating airlines, hotels, shops, restaurants and attractions offer discounts, coupons and gifts. Look for the welcome centres in shopping districts like Myeong-dong.</p>

<h2>Book tickets and tours for less</h2>
<ul>
<li><b>Compare platforms.</b> The same tour or attraction ticket can be priced differently on different booking sites.</li>
<li><b>Bundle.</b> Combo tickets for attractions, or SIM + transit-card bundles at the airport, often beat buying separately.</li>
<li><b>Book early for Seollal week</b> (Feb 6–9), when trains and popular tours sell out.</li>
</ul>
""" + partner() + DISCLOSE + """
</section>
"""
SAVE_FAQ = [
  ("Is the Climate Card worth it for tourists?", "If you'll ride the Seoul subway or buses three or more times a day, usually yes. For airport trains or trips outside Seoul, use T-money."),
  ("How do I get free palace entry?", "Wear a hanbok that meets the palace's guidelines. Rental shops near Gyeongbokgung offer qualifying outfits. Both traditional and modern hanbok count, but half an outfit (a hanbok top with jeans, say) does not. <a href='hanbok-rental.html'>Hanbok rental guide →</a>"),
]
SAVE_SRC = [("Royal Palaces and Tombs Center", "https://royal.khs.go.kr/"), ("Visit Korea — Korea Grand Sale and tax refunds", "https://english.visitkorea.or.kr/")]

def tour(title, tags, text, names=("Klook", "KKday", "GetYourGuide"), links=None):
    if links:  # deep links straight to the matching product on each platform
        btns = '<div class="partner">' + "".join(
            f'<a href="{u}" rel="sponsored noopener" target="_blank" data-partner="{n}">See this tour on {n} ↗</a>' for n, u in links.items()) + "</div>"
    else:
        btns = partner(*names)
    return (f'<article class="tour"><h3>{title}</h3><div class="meta">' + "".join(f'<span class="tag">{t}</span>' for t in tags) +
            f'</div><p>{text}</p>{btns}</article>')

def _gyg(q):
    from urllib.parse import quote
    return "https://www.getyourguide.com/s/?q=" + quote(q)
TOUR_LINKS = {
  "DMZ": {"Klook": "https://klook.tpx.lu/15HilRVh", "KKday": "https://kkday.tpx.lu/anufVERT", "GetYourGuide": _gyg("DMZ tour from Seoul")},
  "Nami": {"Klook": "https://klook.tpx.lu/wnHhuUuf", "KKday": "https://kkday.tpx.lu/sTnVXnPR", "GetYourGuide": _gyg("Nami Island Garden of Morning Calm")},
  "Hwacheon": {"Klook": "https://klook.tpx.lu/RT5kMmB5", "KKday": "https://kkday.tpx.lu/pRQQdD8e", "GetYourGuide": _gyg("Hwacheon ice festival")},
  "Ski": {"Klook": "https://klook.tpx.lu/rMfQw6cy", "KKday": "https://kkday.tpx.lu/v9FadeXK", "GetYourGuide": _gyg("ski day trip from Seoul")},
  "Food": {"Klook": "https://klook.tpx.lu/UgPBCrWx", "KKday": "https://kkday.tpx.lu/SVkPmuSG", "GetYourGuide": _gyg("Seoul night food tour")},
  "Suwon": {"Klook": "https://klook.tpx.lu/ON4fSeyB", "KKday": "https://kkday.tpx.lu/3v9bYArx", "GetYourGuide": _gyg("Suwon Hwaseong Fortress tour")},
}

TOURS = head("Seoul Winter Day Trips", "Where to go in a day, what to book ahead, and when a private tour is worth paying for.") + DISCLOSE + """
<section class="body">
<p class="lead-link">Spontaneous? See today's <a href="last-minute-deals.html">last-minute deals</a>: discounted tours, salons, hanbok rental and activities.</p>
<h2>Winter day trips</h2>
<div class="tours">
""" + tour("DMZ (Demilitarized Zone)", ["Half or full day", "History", "Passport required"],
    "The border between the two Koreas, with observatories and tunnels. You can only visit on a tour, and you need your passport on the day. Tours can be changed or cancelled at short notice for security reasons.", links=TOUR_LINKS["DMZ"]) + \
tour("Nami Island & the Garden of Morning Calm", ["Full day", "Scenery", "Great in snow"],
    "Tree-lined Nami Island looks its best under snow, and the Garden of Morning Calm holds a winter lighting festival. Many tours combine both, sometimes with Petite France.", links=TOUR_LINKS["Nami"]) + \
tour("Hwacheon Ice Festival (Jan 9–31)", ["Full day", "Families", "Seasonal"],
    "Try ice fishing for mountain trout on a frozen river, then grill your catch on site. A tour handles the long drive to Gangwon. 2027 prices are still being finalised.", links=TOUR_LINKS["Hwacheon"]) + \
tour("Ski or snowboard day trip", ["Full day", "Beginners welcome", "Dec – early Mar"],
    "Shuttle, lift pass, clothing and equipment rental bundled together, with optional lessons. Ideal if you've never skied and don't want to plan anything.", links=TOUR_LINKS["Ski"]) + \
tour("Seoul night food tour", ["3–4 hours", "Foodies", "Evening"],
    "A local guide takes a small group through a market or food alley, orders for you and explains what you're eating. A great first-night activity to learn what to order later on your own.", links=TOUR_LINKS["Food"]) + \
tour("Suwon Hwaseong Fortress", ["Half day", "UNESCO site", "Easy by subway"],
    "An 18th-century fortress wall you can walk around. It's easy to visit on your own by subway, so a tour is mainly worth it for the guide's stories.", links=TOUR_LINKS["Suwon"]) + """
</div>

<h2>Is a private tour worth it?</h2>
<p>Private tours cost more per booking, but they can make sense when:</p>
<ul>
<li>You're a group of 3–4, so the cost per person approaches a group tour.</li>
<li>You're travelling with young children, older parents, or anyone with limited mobility.</li>
<li>You want photography stops, a flexible schedule, or a guide for a specific interest such as food or history.</li>
</ul>
<h3>Ask these questions before booking</h3>
<ul>
<li>Is the guide licensed, and do they speak your language well?</li>
<li>What's included: entrance fees, tolls, parking, meals?</li>
<li>How many hours, and what does overtime cost?</li>
<li>What is the cancellation policy, especially for weather?</li>
</ul>
</section>
"""
TOURS_FAQ = [
  ("Do I need to book the DMZ tour in advance?", "Yes. Visits are only possible on organised tours with limited seats, and you'll need your passport details."),
  ("Can I do these trips without a tour?", "Suwon is easy on your own. Nami Island is possible by train and bus. The DMZ requires a tour, and ice festivals and ski resorts are far simpler with a bundled tour."),
]

TIPS = head("Local Tips for Korea", "Small things that make a big difference: taxis, maps, food, convenience stores and who to call for help.") + facts(
    ("Travel hotline", "1330", "24/7, multilingual"),
    ("Police / Fire & ambulance", "112 / 119", "emergencies"),
    ("Tipping", "Not expected", "anywhere")) + """
<section class="body">
<h2>Taxis</h2>
<ul>
<li><b>K.Ride</b> is Kakao Mobility's taxi app for visitors: sign up with email or a foreign number, pay with a foreign card, and chat with drivers through built-in translation.</li>
<li><b>Uber</b> also works in Korea with your existing account.</li>
<li><b>Kakao T</b> is what locals use. If your foreign card won't register, choose "pay to driver" and pay with a card or T-money in the taxi.</li>
<li>Have your destination written in Korean, or show it on a map app.</li>
</ul>

<h2>Check-out day: what to do with your bags</h2>
<p>Most hotels will hold your bags after check-out. If yours won't, or you're between hotels, try one of these:</p>
<ul>
<li><b>Coin lockers</b> at big subway and train stations. They're cheap, but large suitcases often don't fit and lockers fill up by midday.</li>
<li><b>Luggage-storage shops.</b> Cafés and shops around Seoul hold bags for a daily fee. Radical Storage lists about 70 spots in Seoul, from around ₩5,100 per bag per day, and you can book ahead.</li>
<li><b>Delivery to the airport.</b> Send your bags ahead and go sightseeing until your flight. See <a href="kbeauty.html">Shopping</a> for same-day delivery options.</li>
</ul>
""" + plink(("Radical Storage", "Find luggage storage in Seoul")) + """

<h2>Maps</h2>
<p>Use <b>Naver Map</b> or <b>Kakao Map</b> for directions. Both have English interfaces and show subway exits, bus numbers and walking routes.</p>

<h2>Eating out</h2>
<ul>
<li>Water and side dishes (banchan) are usually free and refillable. Water is often self-service.</li>
<li>Many restaurants have a call button on the table. Press it when you're ready to order.</li>
<li>Some barbecue and stew restaurants require a minimum of two portions, which can be tricky when dining alone.</li>
<li>You usually pay at the counter on the way out.</li>
</ul>

<h2>Convenience stores are your friend</h2>
<p>They're everywhere and often open 24 hours: snacks, hot meals, hand warmers, umbrellas, phone chargers and T-money top-ups.</p>

<h2>Etiquette that matters</h2>
<p>More in our <a href="korean-etiquette.html">Korean etiquette guide</a>.</p>
<ul>
<li>Leave the priority seats on the subway free for seniors, pregnant women and people with disabilities.</li>
<li>Sort your trash: general waste, recyclables and food waste usually go in separate bins.</li>
<li>Take your shoes off where you see a raised floor or a shoe rack, such as some restaurants, guesthouses and temples.</li>
<li>In quiet residential areas such as hanok villages, keep your voice down. People live there.</li>
</ul>

<h2>When you need help</h2>
<p>Call <b>1330</b>, the Korea Travel Hotline run by the Korea Tourism Organization, for tourist information and interpretation in several languages, 24 hours a day. In an emergency, call <b>112</b> (police) or <b>119</b> (fire and ambulance).</p>
</section>
"""
TIPS_SRC = [("Visit Korea — 1330 Travel Hotline", "https://english.visitkorea.or.kr/")]

ABOUT = """<section class="page-head"><h1>About K-Travel Kit</h1><p>K-Travel Kit is a practical travel kit for visitors to Korea: everything you need for the trip, in one place.</p></section>
<section class="body">
<p>We write short, practical guides to the things first-time visitors get stuck on: entry rules, transport, money, weather and booking tours. Every guide page shows when it was last checked and links to official sources.</p>
<h2>How we make money</h2>
<p>K-Travel Kit is free to read. We earn money through ads and affiliate links. If you book a tour or product through some of our links, the booking site may pay us a commission at no extra cost to you. It never changes what we write. See our <a href="disclaimer.html">disclosure</a>.</p>
<h2>Contact</h2>
<p>Questions, requests or corrections: see our <a href="contact.html">contact page</a> or email <a href="mailto:info@ktravelkit.com">info@ktravelkit.com</a>.</p>
</section>
"""

PRIVACY = """<section class="page-head"><h1>Privacy Policy</h1><p>Effective December 1, 2026.</p></section>
<section class="body">
<h2>What we collect</h2>
<p>K-Travel Kit has no accounts and does not ask for your name, email or other personal details. Like most websites, our hosting provider may record basic technical data such as pages visited and browser type, in a form that does not identify you.</p>
<h2>Advertising and cookies</h2>
<p>We may show ads from third parties such as Google AdSense. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this and other websites. You can opt out of personalised advertising in <a href="https://www.google.com/settings/ads">Google Ads Settings</a> and can block cookies in your browser.</p>
<h2>Affiliate links</h2>
<p>When you click an affiliate link, the partner site may set its own cookies to track bookings. Their privacy policies apply on their sites. We use Travelpayouts, an affiliate network, whose script may turn links to travel brands into tracked affiliate links.</p>
<h2>Contact</h2>
<p>Questions about privacy: <b>info@ktravelkit.com</b>.</p>
</section>
"""

DISCLAIMER = """<section class="page-head"><h1>Disclaimer &amp; Disclosure</h1></section>
<section class="body">
<h2>Information may change</h2>
<p>We check our guides against official sources and show the date we last did so, but entry rules, prices, opening hours and events change. K-Travel Kit is an independent site, not a government service. Always confirm important details, especially entry requirements, on the official sites we link to before you travel.</p>
<h2>Affiliate disclosure</h2>
<p>Some links on K-Travel Kit are affiliate links, marked with buttons such as "Compare on Klook". If you make a booking through them, we may earn a commission at no extra cost to you. We don't sell tours ourselves. Bookings, payments and refunds are handled by the booking platform, under its terms.</p>
<h2>No liability</h2>
<p>We aren't responsible for losses arising from the use of information on this site or from services booked through third-party platforms.</p>
</section>
"""

CONTACT = """<section class="page-head"><h1>Contact Us</h1><p>Questions about your trip, a topic you'd like us to cover, or something that's out of date? Send it our way. Reader messages decide what we update next.</p></section>
<section class="body">
<p><a class="btn" href="mailto:info@ktravelkit.com?subject=Question%20for%20K-Travel%20Kit">Email info@ktravelkit.com</a></p>
<p>If the button doesn't open your email app, copy the address: <b>info@ktravelkit.com</b></p>
<h2>What you can send us</h2>
<ul>
<li><b>Corrections.</b> A price, date or rule that has changed. Tell us which page, and a link to where you saw the new information if you have one.</li>
<li><b>Requests.</b> A city, festival, tour or practical topic you'd like a guide for.</li>
<li><b>Questions.</b> Stuck on something while planning? Ask. Common questions become new guides.</li>
</ul>
<h2>Before you write</h2>
<ul>
<li>We're a small independent team, not a travel agency, so we can't book, change or refund tours. For bookings, contact the platform you booked with.</li>
<li>For emergencies in Korea call 112 (police) or 119 (fire and ambulance). For 24-hour tourist help in several languages, call 1330.</li>
</ul>
</section>
"""

NOTFOUND = """<section class="page-head"><h1>Page not found</h1><p>That page doesn't exist. <a href="index.html">Back to the K-Travel Kit home page</a>.</p></section>"""

# ── Last-minute deals ─────────────────────────────────────────────
# Add a deal: copy one dict into DEALS. Times are Korea time (+09:00).
# Expired deals (book_by in the past) hide themselves automatically.
# cat: "tour" | "beauty" | "hanbok" | "activity"
DEALS = [
  {"city": "seoul", "cat": "tour", "title": "Nami Island round-trip shuttle + free ₩20,000 winter gift", "where": "Pickup at Hongdae, Myeong-dong or Dongdaemun",
   "when": "Daily 07:00 · gift for Dec–Feb departures", "now": 25000, "from": True,
   "book_by": "rolling", "url": "p-nami-island-shuttle"},
  {"city": "seoul", "cat": "tour", "title": "Private car + driver: airport transfer or day trip (up to 8 people)", "where": "Incheon Airport, Seoul, Nami Island, Seoraksan or Gangneung",
   "when": "Any day · you pick the date and pickup time", "now": 90000, "from": True,
   "book_by": "rolling", "url": "p-seoul-private-car-charter"},
  # {"cat": "hanbok", "title": "Hanbok rental, 4 hours", "where": "Near Gyeongbokgung",
  #  "when": "Dec 3, 10:00–14:00", "was": 30000, "now": 15000, "left": 4,
  #  "book_by": "2026-12-03T09:00:00+09:00", "url": "https://..."},
]
import json as _json, os as _os2
with open(_os2.path.join(_os2.path.dirname(_os2.path.abspath(__file__)), '..', 'worker', 'deals.json'), 'w', encoding='utf-8') as _f: _json.dump(DEALS, _f, ensure_ascii=False, indent=1)
CAT_NAME = {"tour": "Tours", "beauty": "Hair & beauty", "hanbok": "Hanbok rental", "activity": "Activities"}

def _deal(d):
    off = round(100 * (1 - d["now"] / d["was"])) if d.get("was") else 0
    return (f'<article class="tour deal" data-cat="{d["cat"]}" data-until="{d["book_by"]}">'
            f'<div class="meta"><span class="tag">{CAT_NAME[d["cat"]]}</span>' + (f'<span class="tag off">−{off}%</span>' if off else "") +
            (f'<span class="tag left">{d["left"]} {d.get("unit", "spots")} left</span>' if d.get("left") else '<span class="tag left">Book any day</span>') +
            f'</div><h3>{d["title"]}</h3>'
            f'<p>{d["where"]} · {d["when"]}</p><p class="price">' + (f'<s>₩{d["was"]:,}</s> ' if d.get("was") else "") +
            f'<b>{"from " if d.get("from") else ""}₩{d["now"]:,}</b></p><p class="cd"></p>'
            f'<div class="partner"><a href="{d["url"]}" rel="noopener">Book this deal</a></div></article>')

# Christmas promo banner (made in Canva). Wide image on desktop, 4:5 image on phones.
import os as _os
_PROMO_IMG = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', 'public', 'img', 'promo-wide.jpg')
# Shown only once the Canva images are in public/img/ (promo-wide.jpg and promo-mobile.jpg).
PROMO = '' if not _os.path.exists(_PROMO_IMG) else ('<a class="promo" href="last-minute-deals.html"><picture>'
         '<source media="(max-width:640px)" srcset="img/promo-mobile.jpg" width="800" height="1000">'
         '<img src="img/promo-wide.jpg" width="1584" height="396" loading="lazy" decoding="async" '
         'alt="Christmas Sale: Big Discounts. Last-minute deals in Seoul, Busan and Jeju. See deals"></picture></a>\n')

# Winter gift promo (Canva, square). Pinned at the top of the last-minute deals once public/img/promo-winter-gift.jpg exists.
_GIFT_IMG = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', 'public', 'img', 'promo-winter-gift.jpg')
def _gift_promo(cls):
    if not _os.path.exists(_GIFT_IMG): return ""
    return (f'<a class="gift-promo {cls}" href="p-nami-island-shuttle"><img src="img/promo-winter-gift.jpg" width="1080" height="1080" decoding="async" '
            'alt="Free ₩20,000 winter gift for every guest on departures from December 2026 to February 2027"></a>')


# Deals by city: each deal has "city" (seoul / busan / jeju). Shown as a badge on the home city cards
# and at the top of each city page.
def deal_count(city):
    return sum(1 for d in DEALS if d.get("city", "seoul") == city)
CITY_NAME = {"seoul": "Seoul", "busan": "Busan", "jeju": "Jeju"}
def _city_deals(city):
    ds = [d for d in DEALS if d.get("city", "seoul") == city]
    if not ds:
        return (f'<section class="city-deals empty" data-slot="city-deals" data-city="{city}"><div class="hc-band"><div class="hc-bt"><span class="hk">Last-minute deals</span>'
                f'<h2>No {CITY_NAME[city]} deals right now</h2></div><a class="hc-pill" href="last-minute-deals.html">See all deals →</a></div>'
                '<p class="cd-sub">New unsold spots appear daily, cheaper because they start soon.</p></section>\n')
    return (f'<section class="city-deals" data-slot="city-deals" data-city="{city}"><div class="hc-band"><div class="hc-bt"><span class="hk">Big discounts</span>'
            f'<h2>{len(ds)} {CITY_NAME[city]} deal{"s" if len(ds) > 1 else ""} starting soon</h2></div><a class="hc-pill" href="last-minute-deals.html">See all deals →</a></div>'
            '<div class="cd-body"><div class="cards">' + "".join(_deal(d) for d in ds) + '</div></div></section>\n')

LASTMIN = head("Last-Minute Deals", "Tours, hair salons, hanbok rental and activities with unsold spots, at big discounts because the start time is close. Grab one before the timer runs out.") + facts(
    ("What", "Unsold spots", "tours, beauty, hanbok, activities"),
    ("Discounts", "Big savings", "the closer to start, the cheaper"),
    ("Updated", "Daily", "expired deals disappear")) + """
<section class="body">
<div class="chips" role="group" aria-label="Filter deals">
<button class="chip on" data-f="all">All</button><button class="chip" data-f="tour">Tours</button><button class="chip" data-f="beauty">Hair &amp; beauty</button><button class="chip" data-f="hanbok">Hanbok rental</button><button class="chip" data-f="activity">Activities</button>
</div>
""" + _gift_promo("page") + """
<div class="tours deals" data-slot="deals-page">
""" + "".join(_deal(d) for d in DEALS) + """
</div>
<p class="empty" hidden><b>🔄 Updating with the latest deals.</b> We're adding deals as fast as we can, ones that will leave you 200% satisfied. New deals are often for the same or next day, so check back soon.</p>

<h2>How it works</h2>
<ol class="steps">
<li><b>Pick a deal before its timer runs out.</b> Each deal shows its start time, how many spots are left and the booking deadline (Korea time).</li>
<li><b>Book through the deal's button.</b> Check what's included, the meeting point and the cancellation rules before you pay. Last-minute deals are often non-refundable.</li>
<li><b>Show up on time.</b> Salons and rental shops may give your slot away if you're more than 10–15 minutes late.</li>
</ol>

<h2>Run a tour, salon or rental shop in Korea?</h2>
<p>If you have empty slots coming up, we can list them here for international visitors. Email <a href="mailto:info@ktravelkit.com?subject=Last-minute%20deal%20listing">info@ktravelkit.com</a> with what you offer, the time, the normal and discounted price, and how guests should book.</p>
<p>Planning further ahead? See <a href="tours.html">all day tours from Seoul</a>.</p>
</section>
<script>(function(){
var cards=[].slice.call(document.querySelectorAll('.deal')),empty=document.querySelector('.empty'),f='all';
function fmt(ms){var h=Math.floor(ms/36e5),m=Math.floor(ms%36e5/6e4);return (h>=24?Math.floor(h/24)+'d '+(h%24)+'h ':h+'h ')+m+'m';}
function until(c,now){if(c.dataset.until!=='rolling')return Date.parse(c.dataset.until);var k=new Date(now+9*36e5),t=Date.UTC(k.getUTCFullYear(),k.getUTCMonth(),k.getUTCDate(),18)-9*36e5;return t>now?t:t+864e5;}
function tick(){var now=Date.now(),shown=0;cards.forEach(function(c){var left=until(c,now)-now,ok=left>0&&(f==='all'||c.dataset.cat===f);
 c.hidden=!ok;if(left>0)c.querySelector('.cd').textContent=c.dataset.until==='rolling'?'Book within '+fmt(left)+' for a pickup tomorrow (or any later day)':'Book within '+fmt(left);if(ok)shown++;});empty.hidden=shown>0;}
document.querySelectorAll('.chip').forEach(function(b){b.addEventListener('click',function(){document.querySelectorAll('.chip').forEach(function(x){x.classList.remove('on')});b.classList.add('on');f=b.dataset.f;tick();});});
tick();setInterval(tick,30000);})();</script>
"""
LASTMIN_FAQ = [
  ("What is a last-minute deal?", "A tour, salon appointment, hanbok rental or activity starting soon that still has empty spots. Because the spot would otherwise go unsold, it is offered at a discount until the booking deadline."),
  ("Can I get a refund on a last-minute deal?", "Often not. Many last-minute deals are non-refundable, so check the rules on the booking page and the weather before you pay."),
  ("How often are new deals added?", "Daily. Deals disappear automatically when their booking deadline passes."),
]

# ── New category pages (2026-11-30) ───────────────────────────────
TICKETS = head("Seoul Attraction Tickets", "Palaces, observation decks, theme parks and shows: what's worth a ticket, and how to pay less than the gate price.") + facts(
    ("Gyeongbokgung Palace", "₩3,000", "free if you wear hanbok"),
    ("Booking online", "Often cheaper", "than the ticket window"),
    ("Palaces closed", "Mon or Tue", "check each palace")) + DISCLOSE + """
<section class="body">
<h2>The big ones</h2>
<div class="scroll"><table><thead><tr><th>Attraction</th><th>What it is</th><th>Tip</th></tr></thead><tbody>
<tr><td>Gyeongbokgung Palace</td><td>Seoul's grandest Joseon palace</td><td>Free entry in hanbok. Closed Tuesdays. The ₩6,000 integrated ticket covers four palaces and Jongmyo Shrine. <a href="seoul-palaces.html">All five palaces compared</a></td></tr>
<tr><td>N Seoul Tower</td><td>Observation deck on Namsan mountain</td><td><b>Closed January to March 2027 for renovation</b> (the restaurants at the base stay open). Visiting in December? Go at sunset; the cable car queue is shorter on weekdays.</td></tr>
<tr><td>Seoul Sky (Lotte World Tower)</td><td>Korea's tallest observation deck</td><td>Combo tickets with Lotte World or the aquarium usually save money.</td></tr>
<tr><td>Lotte World</td><td>Indoor and outdoor theme park in Jamsil</td><td>The indoor half makes it a good winter or rainy-day pick.</td></tr>
<tr><td>Everland</td><td>Korea's biggest theme park, south of Seoul</td><td>Book a ticket with a shuttle bus. Getting there by public transport takes a while. <a href="everland-q-pass.html">Q-Pass guide &amp; questions →</a></td></tr>
<tr><td>Shows (NANTA and others)</td><td>Non-verbal performances</td><td>No Korean needed. A good evening option.</td></tr>
</tbody></table></div>

<h2>How to pay less</h2>
<ul>
<li><b>Book online before you go.</b> Resellers like Klook and KKday often sell tickets for less than the ticket window, especially combo tickets.</li>
<li><b>Look for mobile tickets.</b> Some tickets still have to be swapped for a paper one at a counter, so check how entry works.</li>
<li><b>Wear hanbok to the palaces.</b> Entry is free, and rental shops are next to Gyeongbokgung Station. See <a href="save-money.html">Save money</a>.</li>
<li><b>Check closing days.</b> Palaces each close one weekday (Gyeongbokgung on Tuesdays). Many museums close on Mondays.</li>
</ul>
""" + partner("Klook", "KKday") + """
<p>Need a whole day out instead? See <a href="tours.html">day tours from Seoul</a> or today's <a href="last-minute-deals.html">last-minute deals</a>.</p>
</section>
"""
TICKETS_FAQ = [
  ("Is it cheaper to buy Seoul attraction tickets online?", "Often, yes. Online resellers frequently sell theme parks, observation decks and combo tickets for less than the gate price. Check whether the ticket is mobile or needs to be exchanged at a counter."),
  ("Which Seoul palace should I visit first?", "Gyeongbokgung. It's the largest, it's free if you wear hanbok, and it's next to Bukchon and Insadong. It's closed on Tuesdays."),
]

ACTIVITIES = head("Hands-On Korea Experiences", "Ski days, ice fishing, cooking and K-pop classes, temple stays and other hands-on experiences, with what to book ahead.") + facts(
    ("Ski season", "Dec – Mar", "day trips from Seoul"),
    ("Hwacheon ice fishing", "Jan 9 – 31, 2027", "Gangwon-do"),
    ("Classes", "2–3 hours", "cooking, K-pop dance, crafts")) + DISCLOSE + """
<section class="body">
<h2>Winter favorites</h2>
<ul>
<li><b>Skiing and snowboarding.</b> Resorts in Gangwon-do and Gyeonggi-do are an easy day trip. <a href="ski-korea.html">Ski guide →</a> Packages bundle a shuttle, lift pass and rental, and you don't need your own gear. See <a href="winter.html">Winter 2026–27</a>.</li>
<li><b>Ice fishing.</b> At the Hwacheon Sancheoneo Ice Festival (Jan 9–31, 2027) you fish through holes in a frozen river. Day tours from Seoul handle the transport. Compare Hwacheon, Pyeongchang and Cheorwon in our <a href="ice-fishing-festivals.html">winter festivals guide</a>.</li>
<li><b>Ice skating.</b> The outdoor rink at Seoul Plaza opens in winter and is cheap.</li>
</ul>

<h2>Year-round experiences</h2>
<ul>
<li><b>Cooking classes.</b> Learn bibimbap, kimchi or Korean BBQ, often with a market visit.</li>
<li><b>K-pop dance classes.</b> Learn one choreography in about an hour. Some studios film a video for you to take home. Going to a concert? See <a href="kpop-concert-tickets.html">how to get K-pop tickets</a>.</li>
<li><b>Hanbok and photo shoots.</b> Rent hanbok near the palaces, or book a studio shoot.</li>
<li><b>Temple stay.</b> A night at a Buddhist temple with meditation and a temple meal. Book well ahead.</li>
<li><b>Jjimjilbang.</b> A Korean spa and sauna, and the cheapest "activity" in Seoul. See <a href="massage-spa.html">Massage &amp; spa</a>.</li>
</ul>

<h2>Booking tips</h2>
<ul>
<li>Classes and small-group activities fill up on weekends. Book a few days ahead.</li>
<li>Check the meeting point, what to wear and the cancellation rules, especially for outdoor activities that depend on the weather.</li>
</ul>
""" + partner("Klook", "KKday") + """
</section>
"""
ACTIVITIES_FAQ = [
  ("What can I do in Korea in winter?", "Skiing and snowboarding day trips, ice fishing festivals in Gangwon-do in January, outdoor ice rinks and Korean spas (jjimjilbang) are all popular from December to February."),
  ("Do I need to bring ski gear to Korea?", "No. Resorts and nearby shops rent skis, boards, jackets and pants, and many day-trip packages include rental."),
]

BEAUTY_SALONS = head("Seoul Hair &amp; Nail Salons", "Korean haircuts, head spas, facials and nail art: how to book as a visitor, what it costs, and how to avoid surprises.") + facts(
    ("Popular areas", "Hongdae · Myeongdong", "Gangnam · Seongsu"),
    ("Deposits", "Often a few thousand won", "to hold a slot"),
    ("Book ahead", "2–7 days", "for weekends")) + DISCLOSE + """
<section class="body">
<h2>What to book</h2>
<ul>
<li><b>Hair salons.</b> Korean cuts, perms and color. Many salons in Hongdae, Myeongdong, Gangnam and Seongsu are used to foreign guests and list English-speaking stylists.</li>
<li><b>Head spas.</b> A scalp treatment with a long wash and massage, usually 40–90 minutes. A popular way to recover from a long flight.</li>
<li><b>Skin care shops.</b> Non-medical facials, such as cleansing, hydration and soothing masks. For lasers or injections, see <a href="skin-clinics.html">skin clinics</a>.</li>
<li><b>Nail salons.</b> Gel nails and nail art are everywhere and very detailed. Bring a photo of the design you want.</li>
</ul>

<h2>How to book as a visitor</h2>
<ol class="steps">
<li><b>Use an English booking page.</b> Many Korean salons take bookings through Naver, which can need a Korean phone number. Travel apps and salons' own Instagram or WhatsApp accounts are easier for visitors.</li>
<li><b>Expect a small deposit.</b> It holds your slot and is usually taken off the final bill.</li>
<li><b>Send reference photos.</b> Photos explain a style better than words, even with an English-speaking stylist.</li>
<li><b>Confirm the total price.</b> Long hair, extra product, bleach or detailed nail art often cost more than the "from" price.</li>
<li><b>Be on time.</b> Slots are tight. Being more than 10–15 minutes late can mean losing your booking.</li>
</ol>
<p>Want a discount? Check <a href="last-minute-deals.html">last-minute deals</a> for salon slots that haven't been booked.</p>
""" + partner("Klook", "KKday") + """
</section>
"""
BEAUTY_SALONS_FAQ = [
  ("Can foreigners book Korean hair salons?", "Yes. Many salons in Hongdae, Myeongdong, Gangnam and Seongsu have English-speaking staff and take bookings through travel apps or their own social media. Some ask for a small deposit."),
  ("Do I need to tip at Korean salons?", "No. Tipping is not expected in Korea."),
]

MASSAGE_SPA = head("Korean Spa &amp; Massage", "From a cheap night at a jjimjilbang to a Korean body scrub or a foot massage after a day of walking: what each is, and how it works.") + facts(
    ("Jjimjilbang", "Cheapest option", "saunas, hot pools, heated floors"),
    ("Body scrub", "Seshin", "add-on at most spas"),
    ("Tipping", "Not expected", "anywhere in Korea")) + DISCLOSE + """
<section class="body">
<h2>Jjimjilbang (Korean spa)</h2>
<p>A jjimjilbang has bath areas split by gender, plus a shared area with saunas, heated floors and snack bars, where everyone wears the clothes provided. Many are open 24 hours, and some travelers even stay overnight.</p>
<ul>
<li>Wash fully before getting into the pools. Swimsuits aren't worn in the bath areas.</li>
<li>Tie long hair up, and keep towels out of the water.</li>
<li>Visible tattoos are usually fine, but a few places may refuse them.</li>
</ul>

<h2>Korean body scrub (seshin)</h2>
<p>A staff member scrubs you head to toe with a rough mitt. It's intense but leaves your skin very smooth. Ask at the jjimjilbang front desk; it's paid separately.</p>

<h2>Massage</h2>
<ul>
<li><b>Foot and body massage shops</b> are common around Myeongdong, Hongdae and Gangnam. Prices are usually shown by the minute.</li>
<li><b>Hotel and day spas</b> cost more but are quieter and easier to book in English.</li>
<li><b>Choose places that clearly list their services and prices.</b> Skip places with vague signs or that only open late at night.</li>
</ul>
<p>Head spa and scalp care are covered in <a href="beauty-salons.html">hair, skin &amp; nails</a>.</p>
""" + partner("Klook", "KKday") + """
</section>
"""
MASSAGE_SPA_FAQ = [
  ("What is a jjimjilbang?", "A Korean public spa with gender-separated baths and a shared area with saunas and heated floors. It's cheap, often open 24 hours, and a classic winter experience."),
  ("Do I tip for massages in Korea?", "No. Tipping is not expected in Korea, including at spas and massage shops."),
]

SKIN_CLINICS = head("Seoul Skin Clinics", "Lasers, skin boosters and facials at Korean dermatology clinics: how to choose a clinic, what to ask, and what changed for tourists in 2026.") + facts(
    ("Tourist VAT refund", "Ended", "Dec 31, 2025"),
    ("Clinic hubs", "Gangnam · Myeongdong", "Hongdae"),
    ("Consultation", "Always first", "ask about downtime")) + DISCLOSE + """
<section class="body">
<div class="note warn"><b>These are medical procedures.</b> This page is general information, not medical advice. Talk to the doctor about your skin, any medicines you take, and your travel plans before you agree to a treatment.</div>

<h2>How to choose a clinic</h2>
<ul>
<li><b>Pick a clinic registered to treat international patients.</b> They're used to foreign visitors and usually offer interpreters or English-speaking staff.</li>
<li><b>Ask who performs the treatment.</b> Make sure it's a licensed doctor where required.</li>
<li><b>Get the price in writing.</b> Ask whether the quote covers numbing cream, aftercare products and follow-ups.</li>
<li><b>Be wary of very low prices</b> and of pressure to add treatments on the spot.</li>
</ul>

<h2>Plan around your trip</h2>
<ul>
<li>Book strong treatments early in your trip, not the day before you fly.</li>
<li>Expect redness or swelling after lasers and injections. Avoid the sun, saunas and heavy drinking afterwards, as your clinic advises.</li>
<li>Keep your receipts and treatment details in case you need follow-up care at home.</li>
</ul>

<h2>What changed for tourists</h2>
<p>The VAT refund for foreign visitors on cosmetic and skin procedures ended on December 31, 2025. Bills to bring it back have been proposed but not passed, so don't count on a refund.</p>
<p>Prefer a non-medical facial? See <a href="beauty-salons.html">hair, skin &amp; nails</a>.</p>
</section>
"""
SKIN_CLINICS_FAQ = [
  ("Can tourists get a VAT refund on skin treatments in Korea?", "No, not for treatments from 2026. The tourist VAT refund on cosmetic and skin procedures ended on December 31, 2025."),
  ("How do I choose a skin clinic in Seoul?", "Pick one registered to treat international patients, have a consultation first, get the full price in writing, and schedule strong treatments early in your trip."),
]
SKIN_CLINICS_SRC = [("Korea Ministry of Economy and Finance — 2025 tax revision", "https://www.moef.go.kr/")]


# ---------- Everland Q-Pass guide + inquiry (checked 2026-11-30) ----------
QPASS_MAIL = ("mailto:info@ktravelkit.com?subject=Everland%20Q-Pass%20question"
  "&body=Visit%20date%3A%20%0AParty%20size%20(adults%2Fkids)%3A%20%0ARides%20you%20care%20about%20(e.g.%20T%20Express%2C%20Safari%20World)%3A%20%0AYour%20question%3A%20%0A")
def _qpass_cta():
    return f"""<div class="qp-box"><h2>🎟️ Questions about the Q-Pass? Ask us.</h2>
<p>Not sure which pass fits your date, or stuck at checkout without a Korean phone number? Send us your visit date, party size and the rides you care about. A local on our team will reply with what's available and how to get it, usually within a day.</p>
<a class="qp-btn" href="book.html?what=Everland+Q-Pass+%2F+theme+park">✉️ Send a Q-Pass inquiry</a>
<p class="qp-small">Free to ask, no obligation. Or email <a href="mailto:info@ktravelkit.com">info@ktravelkit.com</a>.</p></div>"""

QPASS = head("Everland Q-Pass Guide", "Everland's Q-Pass lets you skip the line on its biggest rides. Here's how it works, why it's tricky to buy from abroad, the free alternative, and where to ask if you get stuck.") + facts(
    ("What it is", "Paid fast-track", "for popular rides"),
    ("Free option", "Smart Queue", "ride reservations in the app"),
    ("Sells out", "Often", "on weekends & holidays")) + _qpass_cta() + """
<section class="body">
<h2>What the Q-Pass is</h2>
<p>The Q-Pass is Everland's paid skip-the-line add-on. It is not a park ticket: you still need admission for the same day. Passes come in bundles such as Q-Pass 3 and Q-Pass 5, which cover a set number of rides, and only some attractions accept them. Headline rides like T Express and Safari World are the usual reason people buy one.</p>
<h2>Why it's hard to buy from abroad</h2>
<ul>
<li><b>It's sold through Everland's own app,</b> and much of the booking flow is in Korean.</li>
<li><b>A Korean phone number is often needed</b> to finish checkout, which most visitors don't have.</li>
<li><b>Daily numbers are limited</b> and popular dates sell out early, so you can't count on buying it at the gate.</li>
<li><b>Prices change by date and pass type,</b> so the same pass can cost more on a peak weekend.</li>
</ul>
<h2>The free alternative: Smart Queue</h2>
<p>Once your park ticket is registered in the Everland app, you can reserve a ride time for free with Smart Queue instead of standing in line. Slots go fast, so book as soon as you're in. Miss your slot and it's usually canceled. On a quiet weekday, Smart Queue is often all you need.</p>
<h2>Is the Q-Pass worth it?</h2>
<div class="scroll"><table><thead><tr><th>Your visit</th><th>Our take</th></tr></thead><tbody>
<tr><td>Weekend, public holiday or school break</td><td>Usually worth it for your top 2–3 rides</td></tr>
<tr><td>Weekday in winter</td><td>Smart Queue is often enough</td></tr>
<tr><td>Short visit (half day or afternoon)</td><td>Worth it if you have one must-ride</td></tr>
<tr><td>Kids too short for big rides</td><td>Skip it and focus on Smart Queue and shows</td></tr>
</tbody></table></div>
<h2>Getting there</h2>
<p>Everland is in Yongin, about an hour south of Seoul. Shuttle buses from central Seoul are the easiest option. By subway, take the Everland Line to Jeondae–Everland Station, then the free shuttle. See <a href="attraction-tickets.html">attraction tickets</a> for ways to pay less for admission.</p>
</section>
""" + _qpass_cta() + """
<section class="body"><div class="note">Q-Pass types, prices and which rides accept it change by season. Check the Everland app before you go. K-Travel Kit is an independent guide and is not affiliated with Everland.</div></section>
"""
QPASS_FAQ = [
  ("What is the Everland Q-Pass?", "A paid add-on that lets you skip the regular line on selected rides. It doesn't include park admission, so you need a ticket for the same day."),
  ("Can foreigners buy the Everland Q-Pass?", "Yes, but it can be tricky. It's sold in Everland's app, the flow is largely in Korean, and checkout often needs a Korean phone number. If you get stuck, send us an inquiry and we'll tell you what's available for your date."),
  ("What is the difference between Q-Pass and Smart Queue?", "Smart Queue is free: you reserve a ride time in the app instead of waiting in line. Q-Pass is paid and lets you ride with little or no wait."),
  ("Can I buy the Q-Pass at the park?", "Don't count on it. Daily numbers are limited and popular dates sell out early, so arrange it before your visit."),
  ("Is the Everland Q-Pass worth it?", "On weekends, holidays and school breaks, usually yes for your top rides. On winter weekdays, the free Smart Queue is often enough."),
]

# ---------- Hanbok rental guide (checked 2026-12-01; royal.khs.go.kr free-admission guidelines) ----------
HANBOK = head("Hanbok Rental in Seoul", "Renting a hanbok is the easiest way to get great palace photos, and it gets you into Seoul's royal palaces for free. Here's how rental works, what to pay, and the rules that catch people out.") + facts(
    ("Palace entry", "Free", "in a full hanbok"),
    ("Typical rental", "2–4 hours", "longer options exist"),
    ("Watch out", "Tuesdays", "Gyeongbokgung is closed")) + """
<section class="body">
<h2>How hanbok rental works</h2>
<ol>
<li><b>Book a time slot</b> online or walk in. Weekends and cherry-blossom or autumn-leaf season fill up, so book ahead then.</li>
<li><b>Pick your outfit</b> at the shop. Most shops sort them into basic, themed or "modern," and premium tiers. Sizes run from kids to 3XL at many shops.</li>
<li><b>Hair styling</b> (braids, pins, a ribbon) is often included or costs a few thousand won extra.</li>
<li><b>Leave your things</b> in a locker at the shop and walk to the palace.</li>
<li><b>Return on time.</b> Late returns usually cost extra, and many shops stop accepting returns around 6–7pm.</li>
</ol>
<h2>What it costs</h2>
<div class="scroll"><table><thead><tr><th>Option</th><th>Typical price</th><th>Good for</th></tr></thead><tbody>
<tr><td>Modern / simple hanbok, 1–2 hours</td><td>about ₩15,000–₩30,000</td><td>Quick palace photos on a budget</td></tr>
<tr><td>Traditional or themed, 2–4 hours</td><td>about ₩30,000–₩50,000</td><td>A relaxed palace visit plus Bukchon</td></tr>
<tr><td>Premium or royal-style outfits</td><td>₩50,000 and up</td><td>Statement photos</td></tr>
<tr><td>Add a photographer at the palace</td><td>from about ₩60,000</td><td>Couples and friend groups</td></tr>
</tbody></table></div>
<p>Prices vary by shop and season. Booking platforms often list the same shops cheaper than the walk-in price, so compare before you go.</p>
<h2>Free palace entry: the rules</h2>
<ul>
<li>Visitors wearing hanbok get in free at Gyeongbokgung, Changdeokgung, Changgyeonggung, Deoksugung and Jongmyo Shrine. This applies to foreign visitors too.</li>
<li><b>Both traditional and modern hanbok count.</b></li>
<li><b>Half an outfit doesn't.</b> A hanbok top with jeans, or a hanbok skirt with a T-shirt, won't get you free entry.</li>
<li>Staff check the clothes at the gate, not a document.</li>
</ul>
<h2>Timing tips</h2>
<ul>
<li><b>Gyeongbokgung is closed on Tuesdays,</b> and many nearby rental shops close then too. Go to Changdeokgung or Deoksugung instead, or pick another day.</li>
<li>In winter the palace closes at 5pm (last entry 4pm). Start by 1pm so you're not rushed.</li>
<li>Winter rentals usually come with a shawl or fur vest, but wear thermals underneath. It's cold in the courtyards.</li>
<li>The royal guard-changing ceremony at Gwanghwamun Gate is a great photo backdrop. It doesn't run on Tuesdays.</li>
</ul>
</section>
<div class="qp-box"><h2>👘 Want help choosing a shop?</h2>
<p>Tell us your date, group size and the look you want (classic, modern, royal). A local on our team will suggest shops near the palace that fit your budget.</p>
<a class="qp-btn" href="book.html?what=Hanbok+rental">✉️ Ask about hanbok rental</a>
<p class="qp-small">Free to ask, no obligation.</p></div>
<section class="body"><div class="note">Palace entry rules come from the Royal Palaces and Tombs Center. Rental prices are typical ranges, not quotes. Check the shop before you book.</div></section>
"""
HANBOK_FAQ = [
  ("Do you get free entry to Gyeongbokgung in hanbok?", "Yes. Visitors wearing hanbok, including foreign visitors, get in free at Seoul's royal palaces and Jongmyo Shrine. Both traditional and modern hanbok count, but half an outfit does not."),
  ("How much does hanbok rental cost in Seoul?", "Roughly ₩15,000–₩30,000 for a simple 1–2 hour rental, ₩30,000–₩50,000 for 2–4 hours, and more for premium outfits or a photographer."),
  ("Is Gyeongbokgung open on Tuesday?", "No. Gyeongbokgung is closed on Tuesdays, and many nearby rental shops close too. Changdeokgung and Deoksugung are good alternatives."),
  ("Can I wear hanbok in winter?", "Yes. Most shops add a shawl or fur vest in winter, but wear warm layers underneath."),
]

# ---------- Home page ----------
# Videos shown on the home page ("Watch before you go"). The section is hidden while this list is empty.
# Add YouTube Shorts (fast to load) and post the same video to Instagram / TikTok.
# {"yt": "VIDEO_ID", "tag": "START HERE", "title": "Who I am and why you can trust these picks", "link": "about.html", "cta": "About me"}
VIDEOS = [
]
def _band(kicker, title, pill=None, href=None, h="h2"):
    return (f'<div class="hc-band"><div class="hc-bt"><span class="hk">{kicker}</span><{h}>{title}</{h}></div>'
            + (f'<a class="hc-pill" href="{href}">{pill}</a>' if pill else "") + '</div>')

def _videos():
    if not VIDEOS:
        return ""
    items = "".join(
        f'<div class="hv"><button class="hv-play" type="button" data-yt="{v["yt"]}" aria-label="Play video: {v["title"]}">'
        f'<img src="https://i.ytimg.com/vi/{v["yt"]}/hqdefault.jpg" alt="" loading="lazy">'
        f'<span class="hv-tag">{v.get("tag", "")}</span><span class="hv-btn" aria-hidden="true"></span><span class="hv-t">{v["title"]}</span></button>'
        + (f'<a class="hv-cta" href="{v["link"]}">{v.get("cta", "See more")} →</a>' if v.get("link") else "") + '</div>' for v in VIDEOS)
    return ('<section class="hcard hc-videos">' + _band("Videos", "Watch before you go") +
            f'<div class="hc-body"><div class="hv-row">{items}</div><p class="hv-also">Also on Instagram · TikTok · YouTube</p></div></section>\n'
            """<script>document.querySelectorAll('.hv-play').forEach(function(b){b.addEventListener('click',function(){var f=document.createElement('iframe');
f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.yt+'?autoplay=1&playsinline=1';f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.title=b.getAttribute('aria-label');f.className='hv-frame';b.replaceWith(f);});});</script>\n""")

DEST_SHORT = {"seoul": "Palaces, food alleys, K-beauty & nightlife", "busan": "Beaches, seafood markets & hillside villages", "jeju": "Volcano island, sunrise peak & coastal trails"}
def _side_deals():
    # Right-hand column on the home page: last-minute deals until real ads go in the "home-side" slot.
    items = ""
    for d in DEALS[:3]:
        off = round(100 * (1 - d["now"] / d["was"])) if d.get("was") else 0
        items += (f'<a class="sd" href="{d["url"]}">' + (f'<span class="sd-off">−{off}%</span>' if off else "")
                  + f'<b>{d["title"]}</b><small>{d["where"]}</small>'
                  + '<span class="sd-price">' + (f'<s>₩{d["was"]:,}</s> ' if d.get("was") else "")
                  + f'<em>{"from " if d.get("from") else ""}₩{d["now"]:,}</em></span><span class="sd-go">Book this deal →</span></a>')
    return ('<div class="side-deals"><div class="hc-band"><div class="hc-bt"><span class="hk">Big discounts</span><h2>Last-minute deals</h2></div></div>'
            + _gift_promo("side") + f'<div class="sd-list" data-slot="side-deals">{items}</div><a class="sd-all" href="last-minute-deals.html">See all deals →</a></div>')

def _home_dests():
    out = '<div class="hd-grid">'
    for h, t, d, c1, c2 in DEST_CARDS:
        city = h[:-5]; n = deal_count(city)
        badge = f'<span class="hd-deal">{n} last-minute deal{"s" if n > 1 else ""}</span>' if n else ""
        out += (f'<a class="hd-card" data-city="{city}" href="{h}" style="--c1:{c1};--c2:{c2}"><img src="img/{city}.jpg" alt="" loading="lazy" decoding="async">'
                f'{badge}<span class="hd-t"><b>{t}</b><small>{DEST_SHORT.get(city, d)}</small><span class="hd-go">Explore {t} →</span></span></a>')
    return out + "</div>"

HOME_FLY = [
  ("e-arrival-card", "e-Arrival Card"),
  ("k-eta-2027", "K-ETA"),
  ("before-you-go", "eSIM &amp; Wi-Fi"),
  ("incheon-airport-to-seoul", "Airport pickup &amp; car"),
  ("korea-passes", "KTX, bus &amp; T-money"),
  ("tours", "Tours to book early"),
]
def _home_events():
    import datetime as _d
    out = '<div class="he-list">'
    for e in sorted(EVENTS, key=lambda e: e["start"]):
        x = _d.date.fromisoformat(e["start"])
        meta = " · ".join(v for v in [e["where"].split(",")[0].split(" (")[0], e["price"]] if v)
        out += (f'<a class="he" href="{e["link"]}" data-start="{e["start"]}" data-end="{e["end"]}">'
                f'<span class="he-d"><small>{x.strftime("%b").upper()}</small><b>{x.day}</b></span>'
                f'<span class="he-t"><b>{e["name"]}</b><small>{meta}</small></span><span class="ev-now">Now on</span></a>')
    return out + "</div>"

HOME = """<div class="home">
<aside class="home-ad" aria-label="Advertisement">
<div class="ad" data-slot="home-side"></div>
""" + _side_deals() + """
</aside>
<section class="hcard hc-dests">
""" + _band("Seoul · Busan · Jeju", "Where are you going?", None, None, "h1") + """
<div class="hc-body"><p class="hl">Best-value Korea, checked by a licensed guide. Prices up front, no tourist traps.</p>
""" + _home_dests() + """</div>
</section>
""" + PROMO + """

<section class="hcard hc-who">
""" + _band("Who picks what's here", "Checked by a licensed Korea tour guide", "About us →", "about.html") + """
<div class="hc-body">
<p>Our founder spent 3+ years as a tour operator for tours sold on Klook, KKday and Trip.com, talking with about 10,000 travelers a year. Every listing here has been checked, and we'll tell you when something isn't worth your money.</p>
<div class="hw-chips"><span>Licensed tour guide</span><span>Ex-tour operator</span><span>Ads always labeled</span></div>
</div>
</section>

""" + _videos() + """
<section class="hcard hc-fly">
""" + _band("Before you fly", "Your pre-flight checklist", "Open checklist →", "before-you-go.html") + """
<div class="hc-body"><div class="hf-grid">""" + "".join(f'<a href="{s_}.html"><span class="hf-ck" aria-hidden="true">✓</span>{n}</a>' for s_, n in HOME_FLY) + """</div></div>
</section>

<section class="hcard hc-season">
""" + _band("This season", "What's on this winter", "See all →", "whats-on.html") + """
<div class="hc-body">""" + _home_events() + """</div>
</section>

<section id="cats" class="hc-search" hidden>
<h2>Search results</h2>
""" + _main3() + _tiles(CATS_FLY, "fly-grid") + """
<p class="no-match" hidden>No category matches. Try "food", "tour", "spa" or "visa".</p>
</section>
</div>
<div class="ad" data-slot="home-top"></div>
<script>(function(){var t=new Date(Date.now()+9*36e5).toISOString().slice(0,10),n=0;
document.querySelectorAll('.he').forEach(function(a){if(a.dataset.end<t){a.remove();return;}if(a.dataset.start<=t)a.classList.add('live');if(++n>3)a.remove();});})();</script>
<script>(function(){var t=[].slice.call(document.querySelectorAll('#cats .m3, #cats .fly-grid .cat')),nm=document.querySelector('.no-match'),box=document.getElementById('cats');
var alias={kfood:'eat food restaurant korean bbq',do:'tour day trip dmz nami activity ski ticket palace pass lotte everland class',glow:'beauty hair salon nail spa massage jjimjilbang clinic skin dermatology olive young shopping','e-arrival-card':'arrival card entry immigration','k-eta-2027':'keta visa entry','before-you-go':'esim sim money airport app transfer',emergency:'sos hospital police lost 119 112'};
function key(el){var a=el.matches('a')?el:el.querySelector('a');return a.getAttribute('href').replace('.html','');}
function f(v){v=(v||'').trim().toLowerCase();var n=0;box.hidden=!v;t.forEach(function(el){var k=key(el);var txt=(el.textContent+' '+(alias[k]||'')).toLowerCase();var ok=!v||txt.indexOf(v)>-1;el.hidden=!ok;if(ok)n++;});nm.hidden=n>0||!v;if(v)box.scrollIntoView();}
var q=new URLSearchParams(location.search).get('q'),inp=document.querySelector('.hsearch input');if(q){inp.value=q;f(q);}
inp.addEventListener('input',function(){f(inp.value)});document.querySelector('.hsearch').addEventListener('submit',function(e){e.preventDefault();f(inp.value)});})();</script>
"""

PAGES = [
  {"slug": "index", "title": "K-Travel Kit — Korea Travel Kit: Entry Rules, What to Wear, Tours & Tips",
   "desc": "A practical Korea travel kit: K-ETA and e-Arrival Card rules, what to wear each month, ways to save money, the best day tours from Seoul, and local tips.", "body": HOME},
  {"slug": "before-you-go", "title": "Korea Travel Checklist 2026–27: K-ETA, e-Arrival Card, Money, eSIM & Apps | K-Travel Kit",
   "desc": "Before you fly to Korea: K-ETA exemption through 2027, the free e-Arrival Card, money, eSIM vs SIM, transit cards and the apps to install.",
   "body": BEFORE, "faq": BEFORE_FAQ, "sources": BEFORE_SRC},
  {"slug": "winter", "title": "Korea in Winter 2026–27: Key Dates, Ice Festivals, Seollal & Skiing | K-Travel Kit",
   "desc": "Visiting Korea from December to February? Korea Grand Sale dates, ice festivals, skiing, and what closes over Seollal (Feb 6–9, 2027).",
   "body": WINTER, "faq": WINTER_FAQ, "sources": WINTER_SRC},
  {"slug": "what-to-wear", "title": "What to Wear in Korea Each Month (and How Locals Dress in Winter) | K-Travel Kit",
   "desc": "Month-by-month guide to what to wear in Seoul and Korea, how locals layer for freezing winters, and a winter packing checklist.",
   "body": WEAR, "faq": WEAR_FAQ},
  {"slug": "save-money", "title": "How to Save Money in Korea: Climate Card, Free Palace Entry, Tax Refunds | K-Travel Kit",
   "desc": "Climate Card prices, free palace entry in hanbok, how VAT refunds work for tourists, and the Korea Grand Sale (Dec 23, 2026 – Feb 13, 2027).",
   "body": SAVE, "faq": SAVE_FAQ, "sources": SAVE_SRC},
  {"slug": "tours", "title": "Best Day Tours from Seoul in Winter: DMZ, Nami Island, Ice Festival, Skiing | K-Travel Kit",
   "desc": "The best winter day tours from Seoul, from the DMZ and Nami Island to ice festivals and ski trips, plus when a private tour is worth it.",
   "body": TOURS, "faq": TOURS_FAQ},
  {"slug": "faq", "title": "Korea Travel FAQ 2026–27: 50 Questions Visitors Ask Most (Everland Q-Pass, K-ETA, Taxis) | K-Travel Kit",
   "desc": "Quick answers to the 50 questions visitors ask most about Korea: K-ETA and e-Arrival Card, money, eSIM, transit, Everland Q-Pass, Lotte World Magic Pass, food, beauty and emergencies.",
   "body": FAQ_PAGE},
  {"slug": "whats-on", "title": "Korea Festivals & Events Dec 2026 – Feb 2027: What's On at a Glance | K-Travel Kit",
   "desc": "Every major festival, holiday and seasonal event in Korea this winter on one page: Seoul Winter Festival, ice festivals, Seollal 2027 and the Korea Grand Sale.",
   "body": WHATS_ON, "faq": WHATS_ON_FAQ},
  {"slug": "do", "title": "Things to Do in Korea for Less: Day Tours, Activities, Tickets & Passes | K-Travel Kit",
   "desc": "Best-value things to do in Korea: day tours from Seoul, activities, attraction tickets, transit passes and last-minute deals.",
   "body": DO_HUB},
  {"slug": "glow", "title": "Korean Beauty for Visitors: Hair Salons, Spas, Nails & Skin Clinics | K-Travel Kit",
   "desc": "Hair salons, head spas, nail art, jjimjilbang and skin clinics in Seoul: how to book as a visitor and avoid surprise charges.",
   "body": GLOW_HUB},
  {"slug": "hanbok-rental", "title": "Hanbok Rental near Gyeongbokgung 2026: Prices, Free Palace Entry Rules & Tips | K-Travel Kit",
   "desc": "How hanbok rental near Gyeongbokgung works: typical prices, the free palace entry rules for foreigners, Tuesday closures and winter tips.",
   "body": HANBOK, "faq": HANBOK_FAQ},
  {"slug": "everland-q-pass", "title": "Everland Q-Pass 2026–27: How to Get One as a Foreigner (Smart Queue vs Q-Pass) | K-Travel Kit",
   "desc": "Everland Q-Pass explained for foreign visitors: how it works, why it's hard to buy without a Korean phone number, the free Smart Queue, and where to ask for help.",
   "body": QPASS, "faq": QPASS_FAQ},
  {"slug": "attraction-tickets", "title": "Seoul Attraction Tickets: Palaces, Towers, Theme Parks & How to Pay Less | K-Travel Kit",
   "desc": "Which Seoul attractions are worth a ticket (Gyeongbokgung, N Seoul Tower, Seoul Sky, Lotte World, Everland) and how to pay less than the gate price.",
   "body": TICKETS, "faq": TICKETS_FAQ},
  {"slug": "activities", "title": "Things to Do in Korea: Skiing, Ice Fishing, Classes & Experiences | K-Travel Kit",
   "desc": "Activities in Korea: winter ski days, the Hwacheon ice fishing festival, cooking and K-pop classes, temple stays and jjimjilbang.",
   "body": ACTIVITIES, "faq": ACTIVITIES_FAQ},
  {"slug": "beauty-salons", "title": "Hair, Skin Care & Nail Salons in Seoul for Visitors: How to Book | K-Travel Kit",
   "desc": "Korean hair salons, head spas, facials and nail art in Seoul: where to go, how to book as a foreigner, deposits and prices.",
   "body": BEAUTY_SALONS, "faq": BEAUTY_SALONS_FAQ},
  {"slug": "massage-spa", "title": "Massage & Spa in Korea: Jjimjilbang, Body Scrubs & Massage Guide | K-Travel Kit",
   "desc": "How Korean spas work: jjimjilbang etiquette, seshin body scrubs, foot and body massage, and how to pick a good place.",
   "body": MASSAGE_SPA, "faq": MASSAGE_SPA_FAQ},
  {"slug": "skin-clinics", "title": "Skin Clinics in Seoul: How to Choose & What Changed for Tourists | K-Travel Kit",
   "desc": "A visitor's guide to Korean dermatology clinics: choosing a clinic, prices, planning treatments around your trip, and the end of the tourist VAT refund.",
   "body": SKIN_CLINICS, "faq": SKIN_CLINICS_FAQ, "sources": SKIN_CLINICS_SRC},
  {"slug": "last-minute-deals", "title": "Last-Minute Deals in Seoul: Discounted Tours, Hair Salons, Hanbok Rental & Activities | K-Travel Kit",
   "desc": "Last-minute deals in Seoul: tours, hair salons, hanbok rental and activities with unsold spots, discounted because they start soon. Updated daily.",
   "body": LASTMIN, "faq": LASTMIN_FAQ},
  {"slug": "tips", "title": "Korea Local Tips: Taxis, Maps, Restaurants, Etiquette & Help Numbers | K-Travel Kit",
   "desc": "How to get a taxi in Korea as a tourist, which map apps to use, restaurant etiquette, convenience stores and emergency numbers.",
   "body": TIPS, "sources": TIPS_SRC},
  {"slug": "about", "title": "About K-Travel Kit", "desc": "K-Travel Kit is a practical travel kit for visitors to Korea.", "body": ABOUT},
  {"slug": "contact", "title": "Contact K-Travel Kit — Questions, Requests & Corrections", "desc": "Send K-Travel Kit your questions about traveling in Korea, topic requests, or corrections to our guides.", "body": CONTACT},
  {"slug": "privacy", "title": "Privacy Policy | K-Travel Kit", "desc": "K-Travel Kit privacy policy.", "body": PRIVACY},
  {"slug": "disclaimer", "title": "Disclaimer & Affiliate Disclosure | K-Travel Kit", "desc": "How K-Travel Kit makes money and the limits of the information on this site.", "body": DISCLAIMER},
  {"slug": "404", "title": "Page not found | K-Travel Kit", "desc": "Page not found.", "body": NOTFOUND},
]
PAGES += booking.pages()

# ---------- New pages: food, shopping, emergency (checked 2026-11-29) ----------
FOOD = head("Eating in Korea", "Food is the number one reason people come to Korea. Here's what to order, how to book the popular places, and the unwritten rules at the table.") + places("eat", "Best-value places to eat") + booking.cards("eat") + booking.ask_box("Restaurant reservation", "Can't get a table? We can try for you.") + facts(
    ("Book popular restaurants", "CatchTable Global", "no Korean phone number needed"),
    ("Tipping", "Not expected", "the price on the menu is what you pay"),
    ("Water & side dishes", "Free", "refills usually included")) + """
<section class="body">
<h2>Ten dishes to try first</h2>
<div class="scroll"><table><thead><tr><th>Dish</th><th>What it is</th></tr></thead><tbody>
<tr><td>Samgyeopsal</td><td>Thick pork belly you grill at the table, wrapped in lettuce with garlic and sauce</td></tr>
<tr><td>Bibimbap</td><td>Rice topped with vegetables, egg and chili paste; mix it all together</td></tr>
<tr><td>Kimchi-jjigae</td><td>Spicy kimchi stew with pork or tuna, served bubbling hot — perfect in winter</td></tr>
<tr><td>Tteokbokki</td><td>Chewy rice cakes in a sweet-spicy sauce; street-food classic</td></tr>
<tr><td>Korean fried chicken</td><td>Extra-crispy, often glazed, usually eaten with beer ("chimaek")</td></tr>
<tr><td>Naengmyeon</td><td>Cold buckwheat noodles in icy broth — locals eat it year-round</td></tr>
<tr><td>Samgyetang</td><td>A whole small chicken stuffed with rice and ginseng in broth</td></tr>
<tr><td>Kimbap</td><td>Rice and fillings rolled in seaweed; cheap, fast and everywhere</td></tr>
<tr><td>Hotteok</td><td>Pan-fried pancake filled with brown sugar and nuts; a winter street snack</td></tr>
<tr><td>Bingsu</td><td>Shaved-ice dessert with toppings; cafés serve it all year</td></tr>
</tbody></table></div>

<h2>How to book the popular places</h2>
<p>Many of Seoul's popular restaurants now work by reservation or waitlist, and some no longer take walk-ins. <b>CatchTable Global</b> is the version of Korea's biggest reservation app made for visitors: you can book or join a waitlist without a Korean phone number.</p>
<ul>
<li>Some restaurants ask for a deposit to prevent no-shows. CatchTable Global accepts cards issued outside Korea.</li>
<li>Waitlists, on-site or remote, don't need a deposit.</li>
<li>Cancel properly if your plans change. No-show rules can mean you lose the deposit.</li>
</ul>

<h2>How restaurants work</h2>
<ul>
<li><b>Ordering:</b> many places use a tablet on the table or a kiosk at the door, often with an English option. Otherwise press the call button on the table.</li>
<li><b>Side dishes (banchan)</b> come free and are refilled, though at busy places you may refill them yourself.</li>
<li><b>Two-portion minimums</b> are common at barbecue and stew restaurants, which matters if you eat alone.</li>
<li><b>Paying:</b> usually at the counter on the way out. Cards are accepted almost everywhere.</li>
<li><b>No tipping.</b> It isn't expected anywhere.</li>
</ul>

<h2>Dietary needs</h2>
<p>Korean food is very meat- and seafood-friendly. Many soups and stews use meat or anchovy stock, and kimchi usually contains fish sauce, so "vegetable" dishes aren't always vegetarian. If you have an allergy or a strict diet, carry a card in Korean that explains it, and use a translation app to check menus. Temple-food restaurants are a good bet for vegetarians and vegans.</p>

<h2>Cheap and easy eats</h2>
<ul>
<li><b>Traditional markets</b> such as Gwangjang Market in Seoul for bindaetteok (mung-bean pancakes), mayak kimbap and noodles.</li>
<li><b>Street-food stalls</b> in Myeong-dong in the evening.</li>
<li><b>Convenience stores</b> for triangle kimbap, lunch boxes, instant ramen you can cook in-store, and hot snacks in winter.</li>
</ul>
<p>Want someone to order for you? A <a href="tours.html">food tour</a> is a fun first-night option.</p>
""" + partner() + DISCLOSE + "</section>\n"
FOOD_FAQ = [
  ("Do I need to reserve restaurants in Korea?", "For most everyday places, no. For popular or trending restaurants in Seoul, yes: use CatchTable Global to book or join the waitlist."),
  ("Is Korean food very spicy?", "Some dishes are, but plenty aren't: bulgogi, samgyetang, kimbap and most barbecue are mild. Ask for 'an maepge' (not spicy) where you can customise."),
  ("Can I eat alone in Korea?", "Yes, and it's common. The main catch is the two-portion minimum at some barbecue and stew restaurants; noodle shops, kimbap places and set-meal restaurants are solo-friendly."),
]
FOOD_SRC = [("Visit Korea — CatchTable Global guide", "https://english.visitkorea.or.kr/")]

SHOP = head("Seoul Shopping Guide", "Seoul is easier to shop when you know what each neighborhood is good for. Here's where to go, what to buy, and how the tourist tax refund works.") + facts(
    ("Tax refund from", "₩15,000", "per purchase; bring your passport"),
    ("K-beauty capital", "Myeong-dong", "best in the late afternoon & evening"),
    ("Trend district", "Seongsu", "pop-up stores & concept shops")) + """
<section class="body">
<h2>Where to shop, by neighborhood</h2>
<div class="scroll"><table><thead><tr><th>Area</th><th>Best for</th></tr></thead><tbody>
<tr><td>Myeong-dong</td><td>K-beauty, tourist-friendly fashion, tax-free shopping and evening street food</td></tr>
<tr><td>Seongsu</td><td>Brand pop-up stores, cafés and independent labels; Seoul's trendiest district</td></tr>
<tr><td>Hongdae</td><td>Young street fashion, vintage, K-pop goods and nightlife</td></tr>
<tr><td>Gangnam &amp; COEX</td><td>Big malls, brand flagships and the Starfield Library</td></tr>
<tr><td>Dongdaemun</td><td>Fashion malls and wholesale markets, some open late into the night</td></tr>
<tr><td>Insadong</td><td>Traditional crafts, tea and souvenirs</td></tr>
<tr><td>Namdaemun Market</td><td>Bargains on everyday goods, kitchenware and snacks</td></tr>
</tbody></table></div>

<h2>K-beauty: Olive Young</h2>
<p>Olive Young is Korea's big health-and-beauty chain, and the stores in Myeong-dong and Seongsu are set up for visitors: signs in English, Chinese and Japanese, staff used to tourists, and on-the-spot tax refunds. Look out for "1+1" (buy one, get one) offers, which run all the time.</p>

<h2>Tax refunds in 30 seconds</h2>
<ul>
<li>Spend at least <b>₩15,000</b> in one transaction at a "Tax Free" or "Tax Refund" store.</li>
<li>Many stores deduct the tax at the till ("immediate refund"), up to ₩1,000,000 per receipt. You need your <b>physical passport</b>.</li>
<li>Otherwise, keep the refund receipt and claim at the airport kiosks before check-in.</li>
</ul>
<p>Full rules: <a href="save-money.html#tax">Save money → tax refunds</a>.</p>

<h2>Practical tips</h2>
<ul>
<li><b>Department stores</b> usually close one day a month, typically a Monday. Check before you go.</li>
<li><b>Downtown duty-free shops</b> let you buy before your flight. You collect the goods at the airport on departure, so bring your passport and flight details.</li>
<li><b>Shopping a lot?</b> Luggage-delivery services can carry your bags to your hotel or the airport, so you can keep shopping hands-free.</li>
<li><b>Korea Grand Sale</b> (Dec 23, 2026 – Feb 13, 2027) adds coupons and gifts for foreign visitors at participating stores.</li>
</ul>

<h2>Shop now, get it at your hotel tonight</h2>
<p>You don't have to carry shopping bags around all day. These options get purchases to your hotel the same day:</p>
<ul>
<li><b>The Hyundai Seoul (Yeouido) bag and shopping delivery.</b> Go to the tourist desk on the 1st floor and register through the delivery app, which works in English, Chinese and Japanese. Within Seoul, items dropped off before 3 pm arrive by 7 pm, and items dropped off between 3 and 6 pm arrive by 10 pm. Shopping bags cost about ₩16,900 each within Seoul. Suitcases start at about ₩24,500 and cost more outside Seoul. It can also deliver to Incheon or Gimpo airport.</li>
<li><b>Olive Young same-day delivery ("Today Dream").</b> Orders in Olive Young's Korean app are delivered within a few hours. You can send them to your hotel if you enter the hotel address and your room number. Signing up and paying in the Korean app can need a Korean phone number, so ask your hotel's front desk if you get stuck.</li>
<li><b>Luggage-delivery apps.</b> Several services pick up bags from stores, stations and hotels and deliver them across Seoul or to the airport. Book the day before during busy seasons.</li>
</ul>
<p class="note">Times and prices are the operators' own figures as of November 2026. Confirm the cut-off time when you drop off.</p>

<h2>Hair salons, head spas and skin clinics</h2>
<p>A Korean haircut, a head spa or a skin treatment is now part of many trips. How it usually works:</p>
<ul>
<li><b>Book ahead.</b> Popular salons in Hongdae, Seongsu, Myeongdong and Gangnam fill up, especially on weekends. Many take bookings through travel apps, and some ask for a small deposit (often a few thousand won) to hold the slot.</li>
<li><b>Ask about English.</b> Salons and clinics used to foreign guests list the languages they speak. If yours doesn't, bring reference photos. They work better than words.</li>
<li><b>Check the final price first.</b> Long hair, extra product and bleach often cost more than the listed "from" price. Ask for the total before they start.</li>
<li><b>Skin clinics are medical clinics.</b> Choose one registered to treat international patients, have a consultation first, and don't book strong treatments right before a flight or a beach day.</li>
<li><b>No more VAT refund on cosmetic treatments.</b> The tourist VAT refund on cosmetic and skin procedures ended on December 31, 2025. Bills to bring it back have been proposed but not passed, so don't count on it.</li>
</ul>
<p>Looking for a discount? Check today's <a href="last-minute-deals.html">last-minute deals</a>.</p>
</section>
"""
SHOP_FAQ = [
  ("Can shopping be delivered to my hotel in Seoul the same day?", "Yes. The Hyundai Seoul's tourist desk sends shopping bags to hotels in Seoul the same evening (drop off before 3 pm for delivery by 7 pm). Olive Young's app also offers same-day delivery to a hotel address."),
  ("Do I get a tax refund on skin treatments in Korea?", "Not anymore. The VAT refund for foreign visitors on cosmetic and skin procedures ended on December 31, 2025."),
  ("Is shopping in Seoul cheaper than at home?", "K-beauty usually is, especially with 1+1 deals and the tax refund. International luxury brands are often similar or more expensive, though duty-free and Grand Sale coupons can help."),
  ("Do I need my passport to shop tax-free?", "Yes, the physical passport for on-the-spot refunds. A photo on your phone is not accepted."),
]
SHOP_SRC = [("Visit Korea — shopping and tax refunds", "https://english.visitkorea.or.kr/"), ("Olive Young — same-day delivery", "https://corp.oliveyoung.com/en/business/global"), ("The Korea Herald — The Hyundai Seoul delivery service", "https://mbiz.heraldcorp.com/article/10903609")]

HELP = head("Emergency Help in Korea", "Save these numbers before you need them. Korea is very safe, but if something goes wrong, help is available in English and other languages.") + """
<div class="facts">
<div class="fact sos"><span>Police</span><b>112</b><small>crime, theft, accidents · interpretation available</small></div>
<div class="fact sos"><span>Fire &amp; ambulance</span><b>119</b><small>injury, sudden illness, fire · interpretation available</small></div>
<div class="fact"><span>Korea Travel Hotline</span><b>1330</b><small>multilingual help, can join a call to 112/119</small></div>
<div class="fact"><span>Seoul city helpline</span><b>02-120</b><small>press 9 for foreign languages</small></div>
</div>
<section class="body">
<div class="note warn"><b>In a medical emergency, call 119.</b> It connects you to paramedics and ambulances. You can call 112 and 119 from any phone, even without a SIM card.</div>

<h2>Which number to call</h2>
<div class="scroll"><table><thead><tr><th>Situation</th><th>Call</th></tr></thead><tbody>
<tr><td>Serious injury, collapse, breathing problems, fire</td><td class="num"><b>119</b></td></tr>
<tr><td>Theft, assault, fraud, traffic accident, you feel unsafe</td><td class="num"><b>112</b></td></tr>
<tr><td>You don't speak Korean and need help explaining</td><td class="num"><b>1330</b> (can set up a three-way call)</td></tr>
<tr><td>Not urgent: transport, city services, lost items in Seoul</td><td class="num"><b>02-120</b></td></tr>
<tr><td>Not sure who to call</td><td class="num"><b>1330</b></td></tr>
</tbody></table></div>
<p>When you call, first say your language ("English, please"), then give your location: the name of a nearby building, subway exit number, or the address shown in your map app.</p>

<h2>Seeing a doctor</h2>
<p>For anything that isn't an emergency, Seoul's big university hospitals run <b>international healthcare centers</b> with English-speaking staff and coordinators. They mainly work on weekdays; at night or on weekends, go to the hospital's emergency room or call 119.</p>
<div class="scroll"><table><thead><tr><th>Hospital</th><th>Area</th><th>International center</th></tr></thead><tbody>
<tr><td>Severance Hospital (Yonsei)</td><td>Sinchon</td><td class="num">+82-2-2228-5800</td></tr>
<tr><td>Samsung Medical Center</td><td>Gangnam</td><td class="num">+82-2-3410-0200</td></tr>
<tr><td>Asan Medical Center</td><td>Songpa</td><td class="num">+82-2-3010-5001</td></tr>
</tbody></table></div>
<p>Bring your passport and travel-insurance details. You'll usually pay first and claim from your insurer later, so keep every receipt and medical report.</p>
<p><b>Minor problems:</b> pharmacies (약국) are easy to find; many close in the evening. Convenience stores sell a small range of basic medicines such as painkillers and cold remedies.</p>

<h2>Lost something?</h2>
<ul>
<li><b>Left it in a taxi?</b> Your card or taxi-app receipt can help identify the car. Call 1330 for help contacting the company.</li>
<li><b>Lost on the subway or anywhere else?</b> Korea's police run a national lost-and-found site, <b>lost112.go.kr</b>. Seoul's 120 line can also help.</li>
<li><b>Lost your passport?</b> Report it to the police (112) for a loss report, then contact your country's embassy for an emergency travel document.</li>
</ul>

<h2>Before you travel</h2>
<ul>
<li>Save 112, 119 and 1330 in your phone now.</li>
<li>Get travel insurance that covers medical treatment.</li>
<li>Keep a photo of your passport and insurance policy somewhere you can reach offline.</li>
</ul>
</section>
"""
HELP_FAQ = [
  ("Do Korean emergency services speak English?", "Both 112 (police) and 119 (fire and ambulance) can connect an interpreter. You can also call 1330, the Korea Travel Hotline, which can join a three-way call with emergency services."),
  ("Is 1339 the ambulance number?", "No. Call 119 for an ambulance."),
  ("Is an ambulance free in Korea?", "Calling 119 for a genuine emergency is free. Hospital treatment is charged, so travel insurance is strongly recommended."),
]
HELP_SRC = [("UK Government — getting help in South Korea", "https://www.gov.uk/foreign-travel-advice/south-korea/getting-help"),
            ("Korea Police lost and found (LOST112)", "https://www.lost112.go.kr/"),
            ("Visit Korea — 1330 Travel Hotline", "https://english.visitkorea.or.kr/")]

_new = [
  {"slug": "kfood", "title": "Korean Food Guide: What to Eat, How to Book Restaurants & Etiquette | K-Travel Kit",
   "desc": "Ten Korean dishes to try first, how to book popular Seoul restaurants with CatchTable Global, how ordering and paying work, and tips for dietary needs.",
   "body": FOOD, "faq": FOOD_FAQ, "sources": FOOD_SRC},
  {"slug": "kbeauty", "title": "Seoul Shopping Guide: Neighborhoods, Olive Young & Tax Refunds | K-Travel Kit",
   "desc": "Where to shop in Seoul by neighborhood, K-beauty at Olive Young, how tourist tax refunds work, and practical shopping tips.",
   "body": SHOP, "faq": SHOP_FAQ, "sources": SHOP_SRC},
  {"slug": "emergency", "title": "Emergency Help in Korea: 112, 119, 1330 & English-Speaking Hospitals | K-Travel Kit",
   "desc": "Which number to call in an emergency in Korea, how to get interpretation, English-speaking hospitals in Seoul, and what to do if you lose your passport.",
   "body": HELP, "faq": HELP_FAQ, "sources": HELP_SRC},
]
_i = [p["slug"] for p in PAGES].index("tips") + 1
PAGES[_i:_i] = _new

# ---------- K-ETA 2027 page (checked 2026-11-29) ----------
KETA = head("K-ETA in 2027", "Korea has extended the K-ETA exemption for 22 countries and regions for another year. Here's who needs what to enter Korea in 2027, and the one form almost everyone still has to fill in.") + facts(
    ("K-ETA for 22 countries & regions", "Not needed", "through Dec 31, 2027 (KST)"),
    ("Announced", "Nov 23, 2026", "by Korea's Ministry of Justice"),
    ("e-Arrival Card", "Still required", "free · within 3 days before arrival"),
    ("Optional K-ETA fee", "₩10,000", "non-refundable")) + """
<section class="body">
<div class="note"><b>Short answer:</b> if you hold a passport from one of the 22 exempt countries or regions, you can visit Korea visa-free in 2027 <b>without a K-ETA</b>. You still need to submit the free <b>e-Arrival Card</b> online before you land, unless you choose to hold a valid K-ETA.</div>

<h2>What changed</h2>
<p>The temporary K-ETA exemption was due to end on December 31, 2026. In a notice on the official K-ETA website on November 23, 2026, Korea's Ministry of Justice extended it for another year, from January 1 to December 31, 2027. If you read elsewhere that K-ETA becomes mandatory again in January 2027, that information was written before this announcement.</p>

<h2>Who is exempt (22 countries and regions)</h2>
<div class="scroll"><table><thead><tr><th>Region</th><th>Countries and regions</th></tr></thead><tbody>
<tr><td>Americas</td><td>United States (including Guam), Canada</td></tr>
<tr><td>Asia-Pacific</td><td>Japan, Taiwan, Hong Kong, Macao, Singapore, Australia, New Zealand</td></tr>
<tr><td>Europe</td><td>United Kingdom, Germany, France, Italy, Spain, Netherlands, Belgium, Austria, Denmark, Finland, Norway, Sweden, Poland</td></tr>
</tbody></table></div>
<p>Not on the list? Enter your nationality on the official K-ETA site. If you're exempt, a pop-up says so. If not, apply for a K-ETA (or a visa, if your nationality needs one) well before your flight.</p>

<h2>Your checklist for a 2027 trip</h2>
<div class="scroll"><table><thead><tr><th>You are…</th><th>K-ETA</th><th>e-Arrival Card</th></tr></thead><tbody>
<tr><td>From an exempt country, no K-ETA</td><td>Not needed</td><td><b>Required</b>, from 3 days before arrival until passport control (<a href="e-arrival-card.html">how</a>)</td></tr>
<tr><td>From an exempt country, already hold a valid K-ETA</td><td>Use it until it expires</td><td>Not needed</td></tr>
<tr><td>From another visa-free country</td><td>Usually required: check the K-ETA site</td><td>Not needed if you hold a K-ETA</td></tr>
<tr><td>From a country that needs a visa</td><td>—</td><td>Follow your visa instructions</td></tr>
</tbody></table></div>

<h2>Should I apply for a K-ETA anyway?</h2>
<p>You can, even if you're exempt. The main benefit is that K-ETA holders don't have to submit an arrival card. It costs ₩10,000, isn't refundable, and is generally valid for three years within your passport's validity. For a single trip, most travelers simply skip it and fill in the free e-Arrival Card.</p>

<h2>Avoid fake sites</h2>
<div class="note warn">Search results are full of lookalike K-ETA and arrival-card sites that charge "processing fees." The only official sites are <b><a href="https://www.k-eta.go.kr/" target="_blank" rel="noopener" class="ext">k-eta.go.kr</a></b> (K-ETA, ₩10,000) and <b><a href="https://www.e-arrivalcard.go.kr/" target="_blank" rel="noopener" class="ext">e-arrivalcard.go.kr</a></b> (free). If a site asks for more, close it.</div>
<p>More pre-trip essentials: <a href="before-you-go.html">Before you go</a> · Planning a winter trip? <a href="winter.html">Winter 2026–27 guide</a></p>
</section>
"""
KETA_FAQ = [
  ("Do I need a K-ETA for Korea in 2027?", "Not if you're a national of one of the 22 exempt countries and regions, such as the US, UK, Canada, Australia, Japan, Germany or France. The exemption now runs through December 31, 2027. Other visa-free nationalities generally do."),
  ("Do I still need the e-Arrival Card if I'm K-ETA exempt?", "Yes. Submit it free on <a href='https://www.e-arrivalcard.go.kr/' target='_blank' rel='noopener' class='ext'>e-arrivalcard.go.kr</a> within three days before arrival, unless you hold a valid K-ETA."),
  ("I read that K-ETA is required from January 2027. Is that wrong?", "That was true before November 23, 2026, when Korea extended the exemption by a year. Articles written before then haven't caught up."),
  ("How much does a K-ETA cost?", "₩10,000 on the official site, non-refundable. Sites charging more are third-party agents."),
]
KETA_SRC = [("K-ETA official site (notices)", "https://www.k-eta.go.kr/"), ("e-Arrival Card official site", "https://www.e-arrivalcard.go.kr/")]
_k = [p["slug"] for p in PAGES].index("before-you-go") + 1
PAGES.insert(_k, {"slug": "k-eta-2027", "title": "K-ETA 2027: Exemption Extended to Dec 31, 2027 — Who Needs It? | K-Travel Kit",
   "desc": "Korea extended the K-ETA exemption for 22 countries to December 31, 2027. Who is exempt, why you still need the free e-Arrival Card, and how to avoid fake sites.",
   "body": KETA, "faq": KETA_FAQ, "sources": KETA_SRC})

# ---------- e-Arrival Card page (checked 2026-11-29 against Ministry of Justice guidance) ----------
EARRIVAL = head("Korea e-Arrival Card", "Almost every visitor to Korea now submits the arrival card online. It's free, takes about five minutes, and you can do it any time from three days before you land until you reach passport control.") + """
<a class="official-btn" href="https://www.e-arrivalcard.go.kr/" target="_blank" rel="noopener"><span>🛬</span><span><small>Official site · free</small><b class="nw">e-arrivalcard.go.kr</b></span><span class="arr">↗</span></a>
<div class="timeline" aria-label="When you can submit">
<div class="tl-step"><b>3 days before</b><span>Submission opens (Korea time)</span></div>
<div class="tl-step"><b>2 days before</b><span>Best time: do it at home</span></div>
<div class="tl-step"><b>1 day before</b><span>Still fine</span></div>
<div class="tl-step last"><b>Arrival day</b><span>Allowed until you reach passport control</span></div>
</div>
""" + facts(
    ("Cost", "Free", "on the official site only"),
    ("Time needed", "≈ 5 minutes", "per person"),
    ("Valid for", "72 hours", "after you submit")) + """
<section class="body">
<div class="note"><b>Example:</b> landing on March 31? You can submit on March 29, March 30, or March 31 (before immigration). If you don't enter Korea within 72 hours of submitting, the card expires and you need to submit again.</div>

<h2>Do I need one?</h2>
<p><b>Yes</b>, if you're a foreign visitor coming for a short stay (tourism, business, visiting friends), including travelers from <a href="k-eta-2027.html">K-ETA-exempt countries</a>.</p>
<p><b>No</b>, if you hold a valid K-ETA, are a registered foreign resident of Korea, hold a group e-visa, or are airline crew. Korean citizens don't need one.</p>

<h2>What to have ready</h2>
<ul>
<li>Your <b>passport</b></li>
<li>Your <b>flight number</b> into Korea</li>
<li>The <b>address</b> of where you're staying in Korea (hotel or accommodation address)</li>
<li>An <b>email address</b> for the confirmation</li>
</ul>

<h2>How to submit, step by step</h2>
<ol class="steps">
<li><b>Open the official site:</b> go to <b><a href="https://www.e-arrivalcard.go.kr/" target="_blank" rel="noopener" class="ext">e-arrivalcard.go.kr</a></b> on your phone or computer (you can also scan the QR code shown at airports). Switch the language to English at the top.</li>
<li><b>Choose your form:</b> pick the individual e-Arrival Card. Traveling as a big group? There is a separate group option.</li>
<li><b>Agree to the terms</b> and enter your email address.</li>
<li><b>Enter your passport details</b> exactly as they appear in your passport.</li>
<li><b>Enter your trip details:</b> flight number, arrival date, purpose of visit, planned departure, your address and contact in Korea, and your occupation.</li>
<li><b>Add family members:</b> children under 14 can't submit for themselves, so a parent or family member submits on their behalf.</li>
<li><b>Submit.</b> You'll get an email with your issue number and expiry time.</li>
<li><b>Save it (optional):</b> download the PDF or take a screenshot. Immigration officers can see your submission when they scan your passport, so you don't need to print or show it.</li>
</ol>

<h2>Made a mistake or changed plans?</h2>
<p>Before you go through immigration, you can look up your card on the official site with your issue number or email address and edit your flight, address, contact or job details.</p>

<h2>Forgot to do it?</h2>
<p>Don't panic. You can still submit after landing, as long as it's before passport control. Connect to the free airport Wi-Fi and fill it in while you walk to immigration.</p>

<div class="note warn"><b>Watch out for fake sites.</b> Search ads often lead to lookalike sites that charge a "service fee." The official e-Arrival Card is free, and the only official address is <b><a href="https://www.e-arrivalcard.go.kr/" target="_blank" rel="noopener" class="ext">e-arrivalcard.go.kr</a></b>.</div>
<p>Next: <a href="before-you-go.html">the rest of your pre-trip checklist</a>.</p>
</section>
"""
EARRIVAL_FAQ = [
  ("When should I submit the Korea e-Arrival Card?", "Any time from 3 days before your arrival date (Korea time) until you reach passport control. Submitting 1–2 days before you fly is easiest."),
  ("Can I submit it after landing in Korea?", "Yes, as long as you haven't gone through immigration yet. Use the airport Wi-Fi."),
  ("Do I need to print or show the confirmation?", "No. Immigration officers can check your submission when they scan your passport. Keep a screenshot as a backup if you like."),
  ("How long is it valid?", "72 hours after you submit. If you arrive later than that, submit a new one."),
  ("Do children need one?", "Yes. Children under 14 must have a parent or family member submit for them."),
  ("I have a K-ETA. Do I still need it?", "No. Travelers with a valid K-ETA don't need to submit an arrival card."),
]
EARRIVAL_SRC = [("e-Arrival Card official site", "https://www.e-arrivalcard.go.kr/"),
                ("Korea Immigration Service (Ministry of Justice)", "https://www.immigration.go.kr/")]
_e = [p["slug"] for p in PAGES].index("before-you-go") + 1
PAGES.insert(_e, {"slug": "e-arrival-card", "title": "Korea e-Arrival Card 2026–27: When to Submit & How (Step by Step) | K-Travel Kit",
   "desc": "When to submit Korea's free e-Arrival Card (from 3 days before arrival until passport control), what you need, step-by-step instructions, and how to edit it.",
   "body": EARRIVAL, "faq": EARRIVAL_FAQ, "sources": EARRIVAL_SRC})

# ---- Korea tourist passes guide (added 2026-12-03) ----
# Where to buy each pass: Travelpayouts deep links (sub ID "passes"), created 2026-12-03.
# Seoul=Klook 3819, Busan=Klook 81576 / KKday 138477, K-Tour=Klook Busan page, Korail=Klook 2847 / KKday 2930, WOWPASS=Klook 86208 / KKday 530847
PASS_BUY = {
    "seoul":   [("Klook", "https://klook.tpx.lu/kcqR16EG")],
    "busan":   [("Klook", "https://klook.tpx.lu/KC8sq7eI"), ("KKday", "https://kkday.tpx.lu/Jk1WpNdF")],
    "ktour":   [("Klook", "https://klook.tpx.lu/IWnHMz9X")],
    "korail":  [("Klook", "https://klook.tpx.lu/oNe5FLzs"), ("KKday", "https://kkday.tpx.lu/9ol3jepT")],
    "wowpass": [("Klook", "https://klook.tpx.lu/u3dDlXT7"), ("KKday", "https://kkday.tpx.lu/MLHOd4D3")],
}
def buy(key, label="Buy"):
    return '<div class="partner">' + "".join(
        f'<a href="{u}" rel="sponsored noopener" target="_blank" data-partner="{n}">{label} on {n} →</a>' for n, u in PASS_BUY[key]) + "</div>\n"

def _pass_nav():
    items = [("seoul", "Discover Seoul Pass"), ("busan", "Visit Busan Pass"), ("ktour", "K-Tour Pass"),
             ("korail", "Korail Pass"), ("climate", "Climate Card"), ("wowpass", "WOWPASS")]
    return '<div class="partner">' + "".join(f'<a href="#{a}">{t}</a>' for a, t in items) + "</div>\n"

PASSES = head("Korea Tourist Passes", "Six passes only foreign visitors can buy, with what each one gets you, what those places normally cost, where to buy it and how to use it, so you can do the maths before you pay.") + """
<section class="body">
""" + _pass_nav() + """
<h2>Which pass fits your trip?</h2>
<div class="scroll"><table><thead><tr><th>Your trip</th><th>Pass</th><th>Price</th><th>Worth it if…</th></tr></thead><tbody>
<tr><td>2–5 busy sightseeing days in Seoul</td><td><a href="#seoul">Discover Seoul Pass</a></td><td class="num">₩49,000–130,000</td><td>you'll do one paid big-ticket sight (theme park, tower) plus 2–3 more a day</td></tr>
<tr><td>1–2 days of sights in Busan</td><td><a href="#busan">Visit Busan Pass</a></td><td class="num">₩45,000–85,000</td><td>you'll visit 3+ paid attractions in the time window</td></tr>
<tr><td>One trip Seoul → Busan</td><td><a href="#ktour">K-Tour Pass</a></td><td class="num">₩15,000</td><td>almost always, until December 31, 2026</td></tr>
<tr><td>Several cities by KTX</td><td><a href="#korail">Korail Pass</a></td><td class="num">from ₩131,000</td><td>you take 2+ long trains on most pass days</td></tr>
<tr><td>Getting around Seoul</td><td><a href="#climate">Climate Card</a></td><td class="num">₩5,000/day</td><td>you ride the subway or bus 3+ times a day</td></tr>
<tr><td>Paying and riding without cash</td><td><a href="#wowpass">WOWPASS</a></td><td class="num">₩5,000 card</td><td>you want one card for shops, exchange and transit</td></tr>
</tbody></table></div>

<h2 id="seoul">1. Discover Seoul Pass</h2>
<p>Seoul's official attraction pass for foreign visitors. A timed pass gets you free, one-time entry to a long list of Seoul sights (Lotte World, N Seoul Tower, palaces, museums, river cruises and more) for 48, 72 or 120 hours, plus discounts at 100+ other places. A <b>Pick 3</b> pass gets you any three sights over five days. All versions come with a free 5-day eSIM.</p>
<div class="scroll"><table><thead><tr><th>Option</th><th>Price</th><th>What you get</th></tr></thead><tbody>
<tr><td>Pick 3 Basic</td><td class="num">₩49,000</td><td>Any 3 sights except theme parks, within 5 days</td></tr>
<tr><td>Pick 3 Theme Park</td><td class="num">₩70,000</td><td>Any 3 sights, theme parks (Lotte World, Everland, Seoul Land) included</td></tr>
<tr><td>48 hours</td><td class="num">₩70,000</td><td>Unlimited free sights for 48 hours (mobile pass)</td></tr>
<tr><td>72 hours</td><td class="num">₩90,000</td><td>Unlimited free sights for 72 hours</td></tr>
<tr><td>120 hours</td><td class="num">₩130,000</td><td>Unlimited free sights for 120 hours</td></tr>
</tbody></table></div>
<h3>Does it pay off? A 48-hour example</h3>
<div class="scroll"><table><thead><tr><th>Day</th><th>Sight</th><th>Gate price</th></tr></thead><tbody>
<tr><td>Day 1</td><td>Gyeongbokgung Palace</td><td class="num">₩3,000</td></tr>
<tr><td>Day 1</td><td>N Seoul Tower observatory</td><td class="num">₩29,000</td></tr>
<tr><td>Day 2</td><td>Lotte World (1-day ticket)</td><td class="num">₩67,000</td></tr>
<tr><td colspan="2"><b>Total at the gate</b></td><td class="num"><b>₩99,000</b></td></tr>
<tr><td colspan="2"><b>48-hour pass</b></td><td class="num"><b>₩70,000</b></td></tr>
</tbody></table></div>
<p>Three sights already save about ₩29,000, and anything more you squeeze in is a bonus. If you won't go to a theme park or an observation deck, the pass rarely pays off: most palaces cost ₩3,000 or less and are free in hanbok.</p>
<div class="callout"><span class="callout-tag">Heads up</span><p>N Seoul Tower closes for renovation from January to March 2027. In those months, swap it for Seoul Sky or another observation deck on the pass list.</p></div>
<h3>Where to buy</h3>
<ul>
<li><b>Online</b> (Klook, KKday, Trip.com and others) as a mobile pass or a card you collect in Korea. Online sellers are often a little cheaper than the counter.</li>
<li><b>Card pickup:</b> Incheon Airport Terminals 1 and 2 (SK roaming desks, some open 24 hours), Myeongdong Tourist Information Center and Seoul Tourism Plaza (both 9:00–18:00). Bring your passport.</li>
</ul>
<h3>How to use it</h3>
<ol>
<li>Install the <b>Discover Seoul Pass app</b> and register your mobile code, or scan the QR code on the back of your card.</li>
<li>The clock starts at your <b>first free sight</b>, and an AREX airport train or a city bike ride counts. Plan your first stop for the morning.</li>
<li>Show the pass at each ticket desk. Each sight can be used <b>once</b>. With the card version, carry the physical card; you can't get in without it.</li>
<li>The card also works as a transit card once you top it up at a convenience store or subway machine.</li>
</ol>
""" + buy("seoul") + """<div class="note warn"><b>Watch out:</b> foreigners only, so bring your passport. Groups of 10 or more may be refused. Opening hours vary, so check the app before you go to each sight.</div>

<h2 id="busan">2. Visit Busan Pass</h2>
<p>Busan's version: free one-time entry to about 40 Busan attractions within 24 or 48 hours, or any 3 or 5 sights within 180 days, plus deals at 160+ shops, cafés and restaurants.</p>
<div class="scroll"><table><thead><tr><th>Option</th><th>Price</th><th>What you get</th></tr></thead><tbody>
<tr><td>BIG3</td><td class="num">₩45,000</td><td>3 sights (1 from the purple group + 2 from the blue group), within 180 days</td></tr>
<tr><td>BIG5</td><td class="num">see seller</td><td>5 sights (2 purple + 3 blue), within 180 days</td></tr>
<tr><td>24 hours</td><td class="num">₩55,000</td><td>All included sights for 24 hours</td></tr>
<tr><td>48 hours</td><td class="num">₩85,000</td><td>All included sights for 48 hours</td></tr>
</tbody></table></div>
<h3>Does it pay off? A 24-hour example</h3>
<div class="scroll"><table><thead><tr><th>Sight</th><th>Gate price</th></tr></thead><tbody>
<tr><td>Lotte World Adventure Busan (1-day)</td><td class="num">₩49,000</td></tr>
<tr><td>Busan X the Sky observatory</td><td class="num">₩27,000</td></tr>
<tr><td>Skyline Luge Busan (2 rides)</td><td class="num">₩30,000</td></tr>
<tr><td><b>Total at the gate</b></td><td class="num"><b>₩106,000</b></td></tr>
<tr><td><b>24-hour pass</b></td><td class="num"><b>₩55,000</b></td></tr>
</tbody></table></div>
<p>Other included favourites: the Haeundae Blueline Park beach train, Songdo Marine Cable Car, Busan City Tour bus and evening yacht cruises. The Sky Capsule and Lotte World's Magic Pass are not included.</p>
<h3>Where to buy and how to use it</h3>
<ol>
<li>Buy on the official Visit Busan Pass site or app, or on Klook or KKday. The <b>mobile pass</b> gives QR entry; the <b>card pass</b> also works as a transit card (it starts empty, so top it up).</li>
<li>The 24/48-hour clock starts when you use it at your first attraction, not when you collect the card.</li>
<li>Show the QR code or card at each attraction. One visit per attraction.</li>
</ol>

""" + buy("busan") + """
<h2 id="ktour">3. K-Tour Pass (new, Busan pilot)</h2>
<p>A ₩15,000 pass from Korea's tourism ministry and the Korea Tourism Organization, launched October 1, 2026 to get visitors out of Seoul. It's a trial, and its coupons and mobile ticket <b>expire on December 31, 2026</b>.</p>
<div class="scroll"><table><thead><tr><th></th><th>Pass 1</th><th>Pass 2</th></tr></thead><tbody>
<tr><td>Price</td><td class="num">₩15,000</td><td class="num">₩15,000</td></tr>
<tr><td>Transport</td><td>40% off one train or bus ticket to Busan (up to ₩24,000 off)</td><td>₩24,000 off a Korail Pass (bought separately)</td></tr>
<tr><td>Free attraction</td><td colspan="2">1 of about 35 Busan sights, such as Busan X the Sky, SEA LIFE Busan Aquarium, ARTE Museum Busan, Busan Tower or Songdo Marine Cable Car</td></tr>
<tr><td>Also included</td><td colspan="2">Half price on a one-way AREX airport train (up to ₩6,000 off), deals at about 50 partner shops, and a WOWPASS card</td></tr>
</tbody></table></div>
<p><b>Example:</b> a Seoul–Busan KTX ticket costs about ₩54,400. With Pass 1 you save ₩21,760 on the train, plus free entry to Busan X the Sky (₩27,000). That's about ₩48,000 of value for ₩15,000.</p>
<h3>Where to buy and how to use it</h3>
<ol>
<li>Buy it on <b>Klook</b> (train or bus coupon) or <b>Hop&amp;Hop</b> by Webtour (train coupon only).</li>
<li>Register the transport coupon and use it when you book your ticket to Busan.</li>
<li>Collect the WOWPASS card at a K-Tour Pass kiosk at Incheon Airport, Gimpo Airport, Seoul Station, Busan Station or Gimhae Airport using your 8-digit voucher number and passport. The card starts empty.</li>
<li>Show the live barcode in the app at the attraction. Screenshots and printouts may be refused.</li>
</ol>
""" + buy("ktour", "Find it") + """<div class="note warn"><b>Refunds:</b> you can get your money back only if nothing has been used. Registering a coupon, looking up the WOWPASS code or using the ticket anywhere makes it non-refundable.</div>

<h2 id="korail">4. Korail Pass (KR Pass)</h2>
<p>Unlimited standard-class rides on KTX and other Korail trains on any 2–5 days within a 10-day window. You can reserve up to 2 seats a day for free. It's for foreign visitors only.</p>
<div class="scroll"><table><thead><tr><th>Pass</th><th>Adult (13+)</th><th>Child (6–12)</th><th>Per day (adult)</th></tr></thead><tbody>
<tr><td>2 days within 10</td><td class="num">₩131,000</td><td class="num">₩66,000</td><td class="num">₩65,500</td></tr>
<tr><td>3 days within 10</td><td class="num">₩186,000</td><td class="num">₩93,000</td><td class="num">₩62,000</td></tr>
<tr><td>4 days within 10</td><td class="num">₩234,000</td><td class="num">₩117,000</td><td class="num">₩58,500</td></tr>
<tr><td>5 days within 10</td><td class="num">₩275,000</td><td class="num">₩138,000</td><td class="num">₩55,000</td></tr>
</tbody></table></div>
<h3>Does it pay off?</h3>
<div class="scroll"><table><thead><tr><th>Plan</th><th>Regular tickets</th><th>Pass</th><th>Winner</th></tr></thead><tbody>
<tr><td>Seoul–Busan return</td><td class="num">₩108,800</td><td class="num">₩131,000</td><td>Tickets</td></tr>
<tr><td>Day trips to Busan and Daegu from Seoul</td><td class="num">₩186,800</td><td class="num">₩131,000</td><td>Pass</td></tr>
<tr><td>Day trips to Busan, Daegu and Gwangju</td><td class="num">about ₩270,800</td><td class="num">₩186,000</td><td>Pass</td></tr>
</tbody></table></div>
<p>Since KTX fares dropped in September 2026, a simple Seoul–Busan return is cheaper with regular tickets. Pair those with a <a href="#ktour">K-Tour Pass</a> instead.</p>
<h3>Where to buy and how to use it</h3>
<ol>
<li>Buy online from Korail or a reseller, or at Seoul Station, Busan Station or Incheon Airport T1.</li>
<li>Reserve seats in the <b>Korail Talk</b> app or on the Korail website ("KORAIL Pass" menu) from 30 days ahead. Weekend trains sell out.</li>
<li>Show the pass and seat ticket if asked on board. Without a reservation you can still ride, but you may have to stand.</li>
</ol>
""" + buy("korail") + """<div class="note"><b>Not covered:</b> city subways. Since the KTX–SRT merger, check that trains from Suseo Station are covered before you book.</div>

<h2 id="climate">5. Climate Card (short-term pass)</h2>
<p>Seoul's unlimited transit pass. Load a 1–7-day pass and ride Seoul subway lines and Seoul city buses as often as you like.</p>
<div class="scroll"><table><thead><tr><th>Pass</th><th>Price</th><th>Per day</th></tr></thead><tbody>
<tr><td>1 day</td><td class="num">₩5,000</td><td class="num">₩5,000</td></tr>
<tr><td>2 days</td><td class="num">₩8,000</td><td class="num">₩4,000</td></tr>
<tr><td>3 days</td><td class="num">₩10,000</td><td class="num">₩3,333</td></tr>
<tr><td>5 days</td><td class="num">₩15,000</td><td class="num">₩3,000</td></tr>
<tr><td>7 days</td><td class="num">₩20,000</td><td class="num">₩2,857</td></tr>
</tbody></table></div>
<p><b>Example:</b> a basic subway ride costs ₩1,550 on a transit card, so 4 rides a day is about ₩6,200. A 3-day pass costs ₩3,333 a day.</p>
<h3>Where to buy and how to use it</h3>
<ol>
<li>Buy the card (₩3,000) at a Seoul Metro information centre on lines 1–8, a convenience store near a station, Seoul Tourism Plaza or the Myeongdong Tourist Information Center.</li>
<li>Load the pass at a subway ticket machine. Since March 17, 2026, the machines take foreign Visa and Mastercard.</li>
<li>The pass <b>starts the moment you load it</b>, so load it on the morning you start riding, not the night before.</li>
</ol>
<div class="note warn"><b>Not included:</b> the Sinbundang Line, airport buses and intercity buses, and Seoul's public bikes (Ttareungi). Outside Seoul, use a T-money card or WOWPASS.</div>

<h2 id="wowpass">6. WOWPASS</h2>
<p>A prepaid card for foreign visitors. Change cash at a WOWPASS machine straight onto the card, pay in shops like a debit card, and ride with its built-in T-money.</p>
<ul>
<li><b>Fees:</b> ₩5,000 to register the first time, ₩1,000 per cash withdrawal, ₩3,000 to reissue. Exchange, top-ups and payments are free.</li>
<li><b>Where:</b> 440+ WOWPASS machines in airports, subway stations, hotels and shopping areas. The card comes free with the K-Tour Pass.</li>
<li><b>Transit:</b> the T-money balance is separate from the payment balance. Top it up at a subway machine or convenience store before you ride.</li>
</ul>
""" + buy("wowpass") + """<p>Good if your home card charges foreign fees or gets declined in small shops. If your card works well in Korea, you don't need it.</p>
""" + partner("Klook", "KKday") + DISCLOSE + """
<h2>Keep reading</h2>
<div class="hub">
<a class="hub-card" href="save-money.html"><span>💳</span><b>Save money</b><small>Free palace entry, tax refunds, Korea Grand Sale</small></a>
<a class="hub-card" href="attraction-tickets.html"><span>🎟️</span><b>Attraction tickets</b><small>Gate prices and how to pay less</small></a>
<a class="hub-card" href="before-you-go.html"><span>✈️</span><b>Before you go</b><small>Airport trains, KTX booking, apps</small></a>
</div>
</section>
"""
# Passes page: pick a place (Seoul / Busan / All Korea), see each pass on one line, open the one you want.
PASS_CITIES = [("seoul", "Seoul"), ("busan", "Busan"), ("korea", "All Korea")]
PASS_META = [  # (id, name, city, kind, kind class, price, worth it if)
    ("seoul", "Discover Seoul Pass", "seoul", "Attractions", "attr", "from ₩49,000", "2–5 busy sightseeing days"),
    ("climate", "Climate Card", "seoul", "Transport", "trans", "₩5,000/day", "3+ subway or bus rides a day"),
    ("busan", "Visit Busan Pass", "busan", "Attractions", "attr", "from ₩45,000", "3+ paid sights in 1–2 days"),
    ("ktour", "K-Tour Pass", "busan", "Transport", "trans", "₩15,000", "Seoul → Busan by train, until Dec 31"),
    ("korail", "Korail Pass", "korea", "Transport", "trans", "from ₩131,000", "2+ long KTX rides on most days"),
    ("wowpass", "WOWPASS", "korea", "Pay + transit", "pay", "₩5,000 card", "one card for shops, cash and transit"),
]
def _pass_tabs(html):
    a = html.index('<h2>Which pass fits your trip?</h2>'); b = html.index('<h2>Keep reading</h2>')
    mid = html[a:b]
    note = re.search(r'<div class="note">.*?</div>', mid, re.S)
    parts = mid.split('<h2 id="')[1:]
    city_of = {m[0]: m[2] for m in PASS_META}
    panels = ""
    for part in parts:
        pid = part[:part.index('"')]
        body = re.sub(r'^([a-z]+">)\d+\.\s*', r'\1', part)
        panels += f'<div class="px-panel" id="p-{pid}" data-c="{city_of.get(pid, "korea")}"><h2 id="{body}</div>\n'
    cities = '<div class="px-cities" role="tablist" aria-label="Where">' + "".join(
        f'<button type="button" class="px-city" data-c="{c}">{n} <span>{sum(1 for m in PASS_META if m[2] == c)}</span></button>' for c, n in PASS_CITIES) + '</div>'
    rows = '<div class="px-list">' + "".join(
        f'<a class="px-row" href="#{i}" data-p="{i}" data-c="{c}"><b>{n}</b><span class="px-kind k-{kc}">{k}</span>'
        f'<span class="px-best">Worth it if: {w}</span><em>{pr}</em><span class="px-chev" aria-hidden="true">›</span></a>'
        for i, n, c, k, kc, pr, w in PASS_META) + '</div>'
    small = ""
    js = """<script>(function(){var rows=[].slice.call(document.querySelectorAll('.px-row')),cs=[].slice.call(document.querySelectorAll('.px-city')),ps=[].slice.call(document.querySelectorAll('.px-panel'));if(!rows.length)return;
function pick(pid){var r=rows.filter(function(x){return x.dataset.p===pid})[0];if(!r)return;var c=r.dataset.c;
cs.forEach(function(b){b.setAttribute('aria-selected',b.dataset.c===c)});rows.forEach(function(x){x.hidden=x.dataset.c!==c;x.setAttribute('aria-current',x===r)});ps.forEach(function(p){p.hidden=p.id!=='p-'+pid});}
cs.forEach(function(b){b.addEventListener('click',function(){var f=rows.filter(function(x){return x.dataset.c===b.dataset.c})[0];pick(f.dataset.p);history.replaceState(null,'','#'+f.dataset.p);});});
document.querySelectorAll('a[href^="#"]').forEach(function(a){var id=a.getAttribute('href').slice(1);if(document.getElementById('p-'+id))a.addEventListener('click',function(e){e.preventDefault();pick(id);history.replaceState(null,'','#'+id);});});
var h=location.hash.slice(1);pick(document.getElementById('p-'+h)?h:rows[0].dataset.p);if(h)setTimeout(function(){document.querySelector('.px').scrollIntoView({block:'start'})},30);})();</script>"""
    html = html[:a] + '<div class="px">' + cities + rows + small + '</div>\n' + panels + js + "\n" + html[b:]
    return html.replace(_pass_nav(), "", 1)
PASSES = _pass_tabs(PASSES)

PASSES_FAQ = [
  ("Can Koreans buy these passes?", "No. The Discover Seoul Pass, Visit Busan Pass, K-Tour Pass, Korail Pass and WOWPASS are for foreign visitors, and sellers may ask for your passport. The Climate Card short-term pass is open to anyone."),
  ("When does a timed pass start counting?", "At your first use, not at purchase. The Discover Seoul Pass and Visit Busan Pass start at the first attraction (for Seoul, an AREX ride also counts). The Climate Card is different: it starts the moment you load it."),
  ("Can I visit the same attraction twice with a pass?", "No. Both city passes allow one visit per attraction."),
  ("Is the K-Tour Pass still on sale in 2027?", "The pilot runs until December 31, 2026. The government plans to expand it to more regions in 2027, and we'll update this page when details are announced."),
  ("Which pass should I get for 5 days in Seoul and 2 in Busan?", "A Climate Card for Seoul transit, a K-Tour Pass for the train to Busan (until Dec 31, 2026), and a Discover Seoul Pass or Visit Busan Pass only if you'll visit the paid big-ticket sights."),
]
PASSES_SRC = [("Visit Korea — passes and transit cards for visitors", "https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=140663"),
              ("Busan Metropolitan City — Visit Busan Pass", "https://www.busan.go.kr/eng/bsnews01/1610727"),
              ("K-Tour Pass pilot (Korea.net)", "https://www.korea.net/NewsFocus/FoodTravel/view?articleId=300427"),
              ("Korail (KORAIL PASS, English)", "https://www.letskorail.com/"),
              ("WOWPASS official site", "https://wowpass.io/")]
_s = [p["slug"] for p in PAGES].index("save-money") + 1
PAGES.insert(_s, {"slug": "korea-passes", "title": "Korea Tourist Passes 2026–27: Discover Seoul Pass, Busan Pass, K-Tour Pass, Korail Pass & More | K-Travel Kit",
   "desc": "Six passes only foreign visitors can buy in Korea: prices, what's included, gate prices compared, where to buy and how to use each one. Checked December 2026.",
   "body": PASSES, "faq": PASSES_FAQ, "sources": PASSES_SRC})


# ── Money guide: cash, cards, ATMs, exchange (added 2026-12-04) ──
MONEY = head("Money in Korea", "Your card works almost everywhere, but a little cash still matters. Here's how much to carry, where to get won for less, and the ATM and card traps to avoid.") + facts(
    ("Cards", "Accepted almost everywhere", "Visa and Mastercard are safest"),
    ("ATM fee", "About ₩3,600–4,000", "per withdrawal, plus your bank's fee"),
    ("Cash for", "Markets & transit top-ups", "₩50,000–100,000 is plenty")) + """
<section class="body">
<h2>Card or cash?</h2>
<p>Shops, cafés, restaurants, taxis and convenience stores take foreign cards, and many small places take only cards. Bring a Visa or Mastercard as your main card and a second card from another bank in case one is blocked. Tell your bank you're travelling.</p>
<p>Cash is still handy for:</p>
<ul>
<li>street food and traditional market stalls,</li>
<li>topping up a T-money transit card (most machines and convenience-store counters want won in cash),</li>
<li>some small family restaurants and guesthouses.</li>
</ul>
<p>For most trips, ₩50,000 to ₩100,000 in cash at a time is enough.</p>

<div class="note warn"><b>Always pay in won.</b> When a card terminal or ATM asks whether to charge you in your home currency, pick <b>KRW / won</b>. Paying in your own currency (called DCC) uses the shop's or ATM's exchange rate, which is usually worse than your bank's.</div>

<h2 id="atm">Getting cash from an ATM</h2>
<ul>
<li><b>Look for "Global ATM" or "Global" on the machine.</b> Not every Korean ATM takes foreign cards. Bank branches, subway stations, airports and convenience stores (CU, GS25, 7-Eleven) usually have one.</li>
<li><b>Choose English</b> on the first screen, then the foreign-card or withdrawal menu.</li>
<li><b>Fees:</b> the ATM operator usually charges a flat fee of about ₩3,600–4,000 per withdrawal, and your own bank may add its own fee. Because the local fee is flat, take out larger amounts less often.</li>
<li><b>Limits:</b> many machines cap a single withdrawal at around ₩1,000,000, and your card may have a lower daily limit.</li>
<li>If one ATM refuses your card, try another bank's machine before you call your bank.</li>
</ul>

<h2 id="exchange">Exchanging cash</h2>
<div class="scroll"><table><thead><tr><th>Where</th><th>Rate</th><th>Good for</th></tr></thead><tbody>
<tr><td>Airport bank counters</td><td>Usually the worst</td><td>A small amount to get you into the city</td></tr>
<tr><td>Licensed money changers in Myeongdong, Hongdae, Itaewon and near Seoul Station</td><td>Usually the best for cash</td><td>Changing larger amounts of USD, JPY, EUR, CNY and other major currencies</td></tr>
<tr><td>Banks in the city</td><td>Middle</td><td>If you're nearby; bring your passport</td></tr>
<tr><td><a href="korea-passes.html#wowpass">WOWPASS</a> machines</td><td>Varies by machine</td><td>Changing cash straight onto a prepaid card you can pay with</td></tr>
</tbody></table></div>
<p>Compare the rate board for the currency you're selling, use shops with a licence displayed, bring your passport, and count your won at the counter. Skip anyone offering to change money on the street.</p>

<h2>Travel money cards</h2>
<p>Multi-currency cards from your home country (for example Wise, Revolut and similar cards) let you pay in won at close to the real exchange rate and often include some free ATM withdrawals each month. Check your card's own limits and fees before you fly. In Korea, <a href="korea-passes.html#wowpass">WOWPASS</a> is a prepaid card made for visitors that combines exchange, payments and a T-money transit card.</p>

<h2>Transit cards and cash</h2>
<p>A T-money card works on subways, buses and many taxis. Plan to top it up with cash at a station machine or convenience store: the official visitor guide says foreign cards can't be used for T-money purchases or top-ups, so keep a few ₩10,000 notes. Apple Wallet's T-money top-ups need a card issued in Korea. See <a href="before-you-go.html">Before you go</a> for transit passes.</p>

<h2>Tax refunds and tipping</h2>
<p>Shops with a Tax Free sign refund VAT to visitors on purchases of ₩15,000 or more, often instantly at the till; bring your passport. Tipping isn't expected anywhere. More ways to spend less: <a href="save-money.html">how to save money in Korea</a>.</p>
</section>
"""
MONEY_FAQ = [
  ("Can I use my foreign credit card in Korea?", "Yes. Visa and Mastercard are accepted in almost all shops, restaurants, cafés and taxis. Carry a second card from another bank as a backup, and always choose to pay in won (KRW)."),
  ("Which ATMs in Korea accept foreign cards?", "Look for machines marked 'Global ATM'. They're in bank branches, subway stations, airports and most convenience stores. Expect a local fee of about ₩3,600–4,000 per withdrawal plus your own bank's fee."),
  ("Where is the best place to exchange money in Seoul?", "Licensed money changers in Myeongdong, Hongdae and near Seoul Station usually beat the airport. Change only a small amount at the airport."),
  ("How much cash should I carry in Korea?", "For most travellers ₩50,000–100,000 at a time is enough: for street food, market stalls and topping up a T-money card. Pay by card for everything else."),
  ("Should I pay in my home currency or in won?", "In won. If a card terminal or ATM offers to charge you in your own currency, decline: its exchange rate is usually worse than your bank's."),
]
MONEY_SRC = [("Visit Korea: T-money card", "https://english.visitkorea.or.kr/svc/contents/infoBscView.do?vcontsId=140663")]
PAGES.insert([p["slug"] for p in PAGES].index("save-money")+1, {"slug": "money-in-korea",
  "title": "Money in Korea 2026–27: Cards, Cash, Global ATMs & Where to Exchange | K-Travel Kit",
  "desc": "How tourists pay in Korea: where cards work, how much cash to carry, Global ATM fees and limits, the best places to exchange money in Seoul, and T-money top-ups.",
  "body": MONEY, "faq": MONEY_FAQ, "sources": MONEY_SRC})


# ── Ski guide (added 2026-12-05) ──
SKI = head("Skiing in Korea", "Which ski resort fits a day trip or an overnight stay, when the slopes open this season, how to get there without a car, and what to bring.") + facts(
    ("Season", "Late Nov – early Mar", "varies by resort and weather"),
    ("Closest to Seoul", "Konjiam, Jisan, Elysian Gangchon", "about 1–1.5 hours"),
    ("Biggest", "Mona Yongpyong, High1", "best as an overnight trip")) + """
<section class="body">
<h2>2026–27 season: opening dates</h2>
<p>An early cold spell let the big Gangwon resorts open in late November. Resorts nearer Seoul open through December. Dates below come from resort announcements reported in Korean media; snowmaking and weather can still change them, so check the resort's own site before you go.</p>
<div class="scroll"><table><thead><tr><th>Resort</th><th>Where</th><th>From Seoul</th><th>2026–27 season</th></tr></thead><tbody>
<tr><td>Mona Yongpyong</td><td>Pyeongchang, Gangwon</td><td>~2.5 h by bus, or KTX to Jinbu</td><td>Open since Nov 22</td></tr>
<tr><td>High1</td><td>Jeongseon, Gangwon</td><td>~3–4 h</td><td>Open since Nov 24, planned until Mar 21, 2027</td></tr>
<tr><td>Alpensia</td><td>Pyeongchang, Gangwon</td><td>~2.5 h by bus, or KTX to Pyeongchang</td><td>Planned from Nov 28</td></tr>
<tr><td>Vivaldi Park</td><td>Hongcheon, Gangwon</td><td>~1.5–2 h</td><td>Late November, planned until Mar 1, 2027</td></tr>
<tr><td>Elysian Gangchon</td><td>Chuncheon, Gangwon</td><td>~1–1.5 h (ITX train to Baegyang-ri)</td><td>Planned from Dec 4</td></tr>
<tr><td>Oak Valley</td><td>Wonju, Gangwon</td><td>~1.5 h</td><td>Planned from Dec 11, until about Feb 20</td></tr>
<tr><td>Konjiam</td><td>Gwangju, Gyeonggi</td><td>~1 h</td><td>Mid-December (target: second week)</td></tr>
<tr><td>Jisan Forest</td><td>Icheon, Gyeonggi</td><td>~1 h</td><td>Not announced yet; usually early December</td></tr>
</tbody></table></div>

<h2>Day trip or overnight?</h2>
<ul>
<li><b>First time on skis, one free day:</b> pick a resort near Seoul (Konjiam, Jisan, Elysian Gangchon or Vivaldi Park). Less time on the bus means more time on the snow.</li>
<li><b>You ski already and want long runs:</b> Mona Yongpyong or High1 have the most slopes. Go for at least one night.</li>
<li><b>Mixed group with kids or non-skiers:</b> Vivaldi Park and Alpensia have sledding areas and indoor facilities nearby.</li>
</ul>

<h2>Getting there without a car</h2>
<ul>
<li><b>Ski shuttle buses</b> run daily in season from central Seoul (for example Hongdae, Myeongdong and Dongdaemun) to Yongpyong, Alpensia, High1 and other resorts. Some lines also run from Incheon Airport. Book a seat ahead online.</li>
<li><b>Ski packages</b> bundle the shuttle with a lift pass, clothing and equipment rental, and optional lessons. They're the simplest option for a first ski day.</li>
<li><b>Train:</b> the KTX reaches Jinbu (for Yongpyong) and Pyeongchang (for Alpensia) in about two hours from Seoul. Check how you'll get from the station to the slopes: some resort shuttles are for hotel guests only.</li>
<li><b>Private car:</b> handy for a group of 4–8 with luggage and gear. See our <a href="p-seoul-private-car-charter">private car with driver</a>.</li>
</ul>
""" + tour("Ski or snowboard day trip from Seoul", ["Full day", "Beginners welcome", "Dec – early Mar"],
    "Shuttle, lift pass, clothing and equipment rental in one booking, with optional lessons in English. Compare what each package includes before you book.", links=TOUR_LINKS["Ski"]) + """
<h2>What to bring and what to rent</h2>
<ul>
<li><b>Rent:</b> skis or a board, boots, poles, helmets, and ski jackets and pants are easy to rent at the resort or nearby shops.</li>
<li><b>Bring:</b> gloves, goggles, a hat or neck warmer and warm socks. For hygiene reasons many rental shops don't rent these; you can also buy them on site.</li>
<li><b>Insurance:</b> check that your travel insurance covers skiing and snowboarding.</li>
<li><b>Lift passes</b> are sold by the hour (for example 4 or 8 hours) as well as by the day. Online and package prices are usually below the window price.</li>
</ul>
<p>Other winter ideas: <a href="winter.html">Korea in winter</a>, <a href="tours.html">day tours from Seoul</a> and <a href="activities.html">things to do</a>.</p>
</section>
""" + DISCLOSE
SKI_FAQ = [
  ("When is ski season in Korea?", "Roughly late November to early March. In 2026–27, Mona Yongpyong and High1 opened in late November; resorts near Seoul open through December. Exact dates depend on the resort and the weather."),
  ("What is the closest ski resort to Seoul?", "Konjiam and Jisan Forest in Gyeonggi Province are about an hour from Seoul. Elysian Gangchon and Vivaldi Park are about 1 to 2 hours away."),
  ("Can I go skiing from Seoul as a day trip?", "Yes. Daily ski shuttle buses and ski packages leave central Seoul in the morning and come back in the evening, often with rental and lift pass included."),
  ("Do I need to bring ski gear to Korea?", "No. You can rent equipment and ski clothing at the resorts. Bring your own gloves and goggles, because many shops don't rent them."),
  ("Can beginners take ski lessons in English?", "Yes, at the main resorts and through many ski packages, but book ahead because English-speaking instructors are limited."),
]
SKI_SRC = [("Gukje News: 2026–27 ski resort opening dates (Korean)", "https://www.gukjenews.com/news/articleView.html?idxno=3758269"),
           ("Wikitree: 2026–27 ski season schedule (Korean)", "https://www.wikitree.co.kr/articles/1176293")]
PAGES.insert([p["slug"] for p in PAGES].index("activities")+1, {"slug": "ski-korea",
  "title": "Skiing in Korea 2026–27: Ski Resorts Near Seoul, Season Dates & Shuttles | K-Travel Kit",
  "desc": "Korea ski season 2026–27: opening dates for Yongpyong, High1, Vivaldi Park, Konjiam and more, day trip vs overnight, ski buses from Seoul, rental and what to bring.",
  "body": SKI, "faq": SKI_FAQ, "sources": SKI_SRC})


# ── Incheon Airport to Seoul guide (added 2026-12-06) ──
AIRPORT = head("Incheon Airport to Seoul", "How to get from Incheon Airport (ICN) into Seoul at any hour: which terminal you'll land at, AREX train vs airport bus vs taxi, and what still runs after midnight.") + facts(
    ("Fastest", "AREX Express", "43–51 min, ₩13,000"),
    ("Cheapest", "AREX all-stop", "about ₩4,750–5,350"),
    ("After midnight", "Night buses N6000–N6703", "₩17,000–18,000")) + """
<section class="body">
<h2>Which terminal?</h2>
<p>Incheon has two passenger terminals about 20 minutes apart by the free shuttle. <b>Terminal 2</b> serves Korean Air, Asiana Airlines (since January 2026), Jin Air and the other SkyTeam airlines. Most other airlines use <b>Terminal 1</b>. Your ticket or the airline's app shows your terminal; check it again before you fly home.</p>

<h2>Your options at a glance</h2>
<div class="scroll"><table><thead><tr><th>Option</th><th>Time to central Seoul</th><th>Adult fare</th><th>Best for</th></tr></thead><tbody>
<tr><td>AREX Express train</td><td>43 min (T1) / 51 min (T2), non-stop to Seoul Station</td><td>₩13,000</td><td>Daytime arrivals, hotels near Seoul Station</td></tr>
<tr><td>AREX all-stop train</td><td>About 1 hour, via Gimpo Airport and Hongik Univ.</td><td>About ₩4,750 (T1) / ₩5,350 (T2) with T-money</td><td>Budget, Hongdae hotels</td></tr>
<tr><td>Airport limousine bus</td><td>60–90 min depending on traffic</td><td>₩17,000–18,000</td><td>Big suitcases, hotels near a bus stop</td></tr>
<tr><td>Late-night bus</td><td>70–90 min</td><td>₩17,000–18,000</td><td>Arrivals after the last train</td></tr>
<tr><td>Taxi</td><td>About 1 hour</td><td>Meter plus tolls; more at night</td><td>Late arrivals, 2–4 people</td></tr>
<tr><td>Private transfer</td><td>About 1 hour, door to door</td><td>Fixed price</td><td>Families, groups, lots of luggage</td></tr>
</tbody></table></div>

<h2 id="late-night">Landing late: what still runs after midnight</h2>
<p>AREX trains stop around midnight, so check the last train before you land. After that, four late-night airport buses run to Seoul:</p>
<div class="scroll"><table><thead><tr><th>Bus</th><th>Main stops in Seoul</th><th>Adult fare</th></tr></thead><tbody>
<tr><td>N6000</td><td>Gangnam Express Bus Terminal (via Songjeong and Yeomchang)</td><td>₩17,000</td></tr>
<tr><td>N6002</td><td>Hongdae, Gwanghwamun, Heunginjimun (Dongdaemun), Cheongnyangni</td><td>₩17,000</td></tr>
<tr><td>N6701</td><td>Mapo, Seoul Station, Euljiro, Dongdaemun Design Plaza (DDP)</td><td>₩18,000</td></tr>
<tr><td>N6703</td><td>COEX, Lotte World (Jamsil), Gangbyeon, Gwangnaru</td><td>₩18,000</td></tr>
</tbody></table></div>
<ul>
<li>Buy tickets at the bus ticket booths or machines in arrivals. For N6701 and N6703 you can also reserve a seat in the <b>Tmoney GO</b> app, which is worth doing because seats can sell out.</li>
<li>Night buses run only a few times a night, so check the departure times for your terminal on the airport's website before you fly.</li>
</ul>

<h2 id="taxi">Taxis and night rates</h2>
<ul>
<li>Use the official taxi rank outside arrivals. Regular taxis are the cheapest; deluxe (black) and large taxis cost more.</li>
<li>Seoul taxis add a night surcharge: <b>20% from 22:00 to 23:00 and 02:00 to 04:00, and 40% from 23:00 to 02:00</b>.</li>
<li>Expressway tolls are added to the meter and paid by the passenger.</li>
<li>Apps such as K.Ride or Uber let you pay with a foreign card. See <a href="tips.html">local tips</a>.</li>
</ul>

<h2>Private transfer</h2>
<p>A pre-booked transfer means a fixed price and a driver waiting at arrivals with your name, which helps most after a late landing or with kids and luggage.</p>
""" + plink(("Welcome Pickups", "Book an airport transfer (Welcome Pickups)"), ("Kiwitaxi", "Compare transfers on Kiwitaxi")) + """
<p>Travelling as a group of up to 8? Our <a href="p-seoul-private-car-charter">private car with driver</a> can add an Incheon Airport pickup or drop-off to a day of sightseeing.</p>

<h2>Before you leave the airport</h2>
<ul>
<li><b>Get connected:</b> pick up your SIM or switch on your eSIM. See <a href="before-you-go.html">Before you go</a>.</li>
<li><b>Get a transit card:</b> buy a T-money card at a convenience store or the station and top it up with cash. Compare passes in <a href="korea-passes.html">Korea tourist passes</a>.</li>
<li><b>Cash:</b> exchange only a little at the airport. See <a href="money-in-korea.html">Money in Korea</a>.</li>
</ul>
</section>
""" + DISCLOSE
AIRPORT_FAQ = [
  ("What is the fastest way from Incheon Airport to Seoul?", "The AREX Express train: 43 minutes from Terminal 1 or 51 minutes from Terminal 2, non-stop to Seoul Station, for ₩13,000."),
  ("How do I get from Incheon Airport to Seoul after midnight?", "Take a late-night airport bus (N6000, N6002, N6701 or N6703, ₩17,000–18,000) or a taxi. AREX trains stop around midnight."),
  ("How much is a taxi from Incheon Airport to Seoul at night?", "You pay the meter plus expressway tolls. Seoul taxis add 20% from 22:00 to 23:00 and 02:00 to 04:00, and 40% from 23:00 to 02:00."),
  ("Which terminal does Asiana use at Incheon?", "Terminal 2, together with Korean Air and Jin Air, since January 2026. Check your ticket, because terminals can change."),
  ("Can I reserve a seat on the Incheon night bus?", "Yes for N6701 and N6703, in the Tmoney GO app. Other routes sell tickets at the booths and machines in arrivals."),
]
AIRPORT_SRC = [("Incheon Airport: late-night buses to Seoul", "https://www.airport.kr/ap_en/1507/subview.do"),
               ("Seoul Metropolitan Government: taxi fares", "https://news.seoul.go.kr/traffic/archives/1659")]
PAGES.insert([p["slug"] for p in PAGES].index("before-you-go")+1, {"slug": "incheon-airport-to-seoul",
  "title": "Incheon Airport to Seoul 2026–27: AREX, Bus, Taxi & Late-Night Options | K-Travel Kit",
  "desc": "Getting from Incheon Airport to Seoul: AREX express vs all-stop, airport limousine buses, late-night buses N6000–N6703 (₩17,000–18,000), taxi night surcharges and T1 vs T2.",
  "body": AIRPORT, "faq": AIRPORT_FAQ, "sources": AIRPORT_SRC})


# ══ Destinations / Interests / Plan a trip (site structure modelled on country guides, added 2026-12-07) ══
def _toc(items):
    return '<nav class="toc"><b>On this page</b>' + "".join(f'<a href="#{a}">{t}</a>' for a, t in items) + "</nav>\n"

def _sights(rows):
    return '<div class="sights">' + "".join(
        f'<div class="sight" id="{sid}"><h3>{name}</h3><p class="sight-meta">{meta}</p><p>{desc}</p></div>' for sid, name, meta, desc in rows) + "</div>\n"


DESTINATIONS = head("Seoul, Busan or Jeju?", "Where to go in Korea and how the three most-visited places differ. Each destination guide covers the top sights, where to stay, how to get there and how to get around.") + facts(
    ("Seoul → Busan", "About 2.5 h", "by KTX train"),
    ("Seoul → Jeju", "About 1 h", "by plane"),
    ("First trip", "5–7 days", "Seoul + Busan or Jeju")) + """
<section class="body">
""" + _dcards(DEST_CARDS) + """
<h2>Which one first?</h2>
<div class="scroll"><table><thead><tr><th></th><th>Seoul</th><th>Busan</th><th>Jeju</th></tr></thead><tbody>
<tr><td>Best for</td><td>First trips, food, shopping, K-culture, history</td><td>Beaches, seafood, city views, a slower pace</td><td>Nature, hiking, coastal drives, couples and families</td></tr>
<tr><td>Days</td><td>3–5</td><td>2–3</td><td>3–4</td></tr>
<tr><td>Getting around</td><td>Subway and buses; no car needed</td><td>Subway and buses; taxis for the east coast</td><td>Rental car is easiest; buses are slow but cheap</td></tr>
<tr><td>Winter</td><td>Cold and dry, festivals and lights</td><td>Milder, sunny, quiet beaches</td><td>Mildest; snow on Hallasan</td></tr>
</tbody></table></div>

<h2>Sample routes</h2>
<ul>
<li><b>5 days:</b> 3 nights in Seoul, then the KTX to Busan for 2 nights. Fly home from Busan (Gimhae) or take the train back.</li>
<li><b>7 days:</b> 4 nights in Seoul, then fly to Jeju for 3 nights. Domestic flights leave Seoul's Gimpo Airport all day.</li>
<li><b>10 days:</b> Seoul (4) → KTX to Busan (3) → fly Busan to Jeju (3).</li>
</ul>
<p>Before you book anything, check the <a href="plan-a-trip.html">trip planning guide</a>: entry rules, money, passes and transport.</p>
</section>
"""

# ── Seoul ──
SEOUL_SIGHTS = [
    ("gyeongbokgung", "Gyeongbokgung Palace", "Jongno · Gyeongbokgung Station (Line 3) · closed Tuesdays",
     "The largest of Seoul's five Joseon-dynasty palaces, with the throne hall, a lotus-pond pavilion and the changing of the guard at the main gate. Entry is free if you wear hanbok, so many visitors rent one nearby. The National Folk Museum is inside the grounds. <a href='seoul-palaces.html'>Compare all five palaces and the integrated ticket</a>"),
    ("changdeokgung", "Changdeokgung Palace and Secret Garden", "Jongno · Anguk Station (Line 3) · closed Mondays",
     "A UNESCO World Heritage palace that follows the hills instead of a grid. The Secret Garden behind it can only be visited on a timed guided tour, so book or arrive early."),
    ("bukchon", "Bukchon Hanok Village", "Jongno · Anguk Station · visiting hours in the core lanes 10:00–17:00",
     "Lanes of traditional tiled-roof houses between Gyeongbokgung and Changdeokgung. People live here: the busiest lanes are a 'red zone' where tourists may only visit from 10:00 to 17:00, and fines apply outside those hours. Keep quiet and don't open gates."),
    ("insadong", "Insadong and Ikseon-dong", "Jongno · Anguk or Jongno 3-ga Station",
     "Tea houses, craft and antique shops in Insadong, and cafes in the small hanok lanes of Ikseon-dong next door. Good for souvenirs that aren't made for tourists only."),
    ("myeongdong", "Myeongdong", "Jung-gu · Myeongdong Station (Line 4)",
     "Cosmetics shops, street-food stalls from late afternoon, money changers and Myeongdong Cathedral. Busy and central, so many first-time visitors stay here."),
    ("namsan", "Namsan and N Seoul Tower", "Jung-gu · cable car or Namsan buses",
     "Walking trails and city views on the hill in the middle of Seoul. The tower's observatory closes for renovation from January to March 2027; the trails and the restaurants at the base stay open."),
    ("gwangjang", "Gwangjang Market", "Jongno · Jongno 5-ga Station (Line 1)",
     "One of Seoul's oldest covered markets, known for mung-bean pancakes (bindaetteok), mayak gimbap and raw beef. Go hungry and bring some cash."),
    ("ddp", "Dongdaemun Design Plaza (DDP)", "Jung-gu · Dongdaemun History &amp; Culture Park Station",
     "The curved silver building by Zaha Hadid hosts exhibitions, night markets and seasonal light shows on its facade. Late-night fashion malls surround it."),
    ("hongdae", "Hongdae and Yeonnam-dong", "Mapo · Hongik Univ. Station (Line 2, AREX)",
     "The university area for street performers, live music, clubs and cheap eats. Yeonnam-dong's Gyeongui Line Forest Park is quieter, with cafes along an old railway line."),
    ("seongsu", "Seongsu-dong", "Seongdong · Seongsu Station (Line 2)",
     "Old factories turned into cafes, design stores and brand pop-ups. Shops change quickly, so check what's on before you go."),
    ("gangnam", "Gangnam, COEX and Lotte World Tower", "Gangnam / Songpa · Samseong and Jamsil stations",
     "The southern business districts: COEX Mall and the Starfield Library, the Lotte World Tower observatory (Seoul Sky) and the Lotte World theme park in Jamsil."),
    ("hanriver", "Han River parks", "Yeouido, Banpo and Ttukseom",
     "Picnics, bike rental and night views along the river. Banpo Bridge's rainbow fountain runs in the warmer months; in winter, go for the city lights and The Hyundai Seoul mall in Yeouido."),
]
SEOUL = head("Seoul Travel Guide", "Korea's capital in one guide: the sights worth your time, which neighbourhood to stay in, how to get in from the airport and around the city, and the best day trips.") + facts(
    ("Stay", "3–5 days", "for a first visit"),
    ("From Incheon Airport", "43–60 min", "by AREX train"),
    ("Getting around", "Subway + buses", "T-money or Climate Card")) + _toc([
    ("sights", "Top sights"), ("areas", "Where to stay"), ("getting-there", "Getting there"), ("getting-around", "Getting around"),
    ("day-trips", "Day trips"), ("more", "Eat, shop and save")]) + """
<section class="body">
<p>Seoul mixes 600-year-old palaces with some of the busiest shopping streets in Asia. Most sights sit north of the Han River in the old centre (Jongno and Jung-gu); the newer business and shopping districts are south of it. The subway reaches almost everything, signed in English.</p>
<h2 id="sights">Top sights</h2>
""" + _sights(SEOUL_SIGHTS) + """
<p>Tickets for palaces, towers and theme parks: <a href="attraction-tickets.html">attraction tickets</a> and <a href="korea-passes.html#seoul">Discover Seoul Pass</a>.</p>

<h2 id="areas">Where to stay</h2>
<div class="scroll"><table><thead><tr><th>Area</th><th>Good for</th><th>Keep in mind</th></tr></thead><tbody>
<tr><td>Myeongdong / City Hall</td><td>First visits: central, airport buses, shopping</td><td>Crowded; quiet at night</td></tr>
<tr><td>Jongno / Insadong</td><td>Palaces and old Seoul within walking distance</td><td>Fewer late-night options</td></tr>
<tr><td>Hongdae</td><td>Nightlife, budget stays, direct AREX train to the airport</td><td>Noisy at weekends</td></tr>
<tr><td>Seoul Station</td><td>Early trains and AREX Express, KTX day trips</td><td>Less atmosphere</td></tr>
<tr><td>Gangnam / Jamsil</td><td>Business trips, COEX, Lotte World</td><td>Far from the palaces</td></tr>
</tbody></table></div>
<p>More on neighbourhoods: <a href="seoul-neighborhoods.html">Seoul areas compared</a>.</p>

<h2 id="getting-there">Getting there</h2>
<ul>
<li><b>From Incheon Airport:</b> AREX train, airport buses or a taxi. See <a href="incheon-airport-to-seoul.html">Incheon Airport to Seoul</a>.</li>
<li><b>From Busan:</b> KTX from Busan Station to Seoul Station in about 2.5 hours.</li>
<li><b>From Jeju:</b> about an hour's flight to Gimpo Airport, which is on subway lines 5 and 9 and the AREX.</li>
</ul>

<h2 id="getting-around">Getting around</h2>
<p>Use a T-money card or the Climate Card for the subway and buses; transfers within 30 minutes are free or cheap. Taxis are plentiful and work with K.Ride or Uber. Details: <a href="before-you-go.html#transfers">transport and transfer rules</a> and <a href="korea-passes.html">passes</a>.</p>

<h2 id="day-trips">Day trips from Seoul</h2>
<ul>
<li><b>DMZ:</b> only on an organised tour; bring your passport.</li>
<li><b>Nami Island and Petite France:</b> about 1.5 hours east, by ITX train or shuttle bus.</li>
<li><b>Suwon Hwaseong Fortress:</b> a UNESCO-listed fortress wall you can walk around, about an hour south by subway.</li>
<li><b>Ski resorts:</b> December to early March. See the <a href="ski-korea.html">ski guide</a>.</li>
<li><b>Everland theme park:</b> see <a href="everland-q-pass.html">Everland Q-Pass</a>.</li>
</ul>
<p>Compare tours: <a href="tours.html">day tours from Seoul</a>. Travelling as a group? Our <a href="p-seoul-private-car-charter">private car with driver</a> covers Seoul, Nami Island and Seoraksan.</p>

<h2 id="more">Eat, shop and save</h2>
<div class="hub">
<a class="hub-card" href="kfood.html"><span>🍜</span><b>Food</b><small>What to eat and how to order</small></a>
<a class="hub-card" href="kbeauty.html"><span>🛍️</span><b>Shopping</b><small>Olive Young, tax refunds, markets</small></a>
<a class="hub-card" href="glow.html"><span>✨</span><b>Beauty</b><small>Hair salons, spas, skin clinics</small></a>
<a class="hub-card" href="hanbok-rental.html"><span>👘</span><b>Hanbok</b><small>Rent one near Gyeongbokgung</small></a>
<a class="hub-card" href="whats-on.html"><span>📅</span><b>What's on</b><small>Festivals and events this season</small></a>
<a class="hub-card hot" href="last-minute-deals.html"><span>⏰</span><b>Deals</b><small>Last-minute discounts</small></a>
</div>
</section>
"""
SEOUL_FAQ = [
  ("How many days do I need in Seoul?", "Three to five days covers the palaces, a market, a couple of neighbourhoods and one day trip. Add a day for shopping or a ski trip in winter."),
  ("Which area of Seoul is best to stay in?", "Myeongdong or the City Hall area for a first visit, Jongno/Insadong for palaces, and Hongdae for nightlife and the direct airport train."),
  ("Can I visit Bukchon Hanok Village in the evening?", "Not the core lanes. Tourists may visit the red zone only from 10:00 to 17:00, and fines apply outside those hours. People live in these houses."),
  ("Is Gyeongbokgung free with hanbok?", "Yes. Visitors wearing hanbok get free entry to Seoul's main palaces. Gyeongbokgung is closed on Tuesdays."),
]
SEOUL_SRC = [("Visit Seoul (official tourism site)", "https://english.visitseoul.net/"),
             ("Seoul Metropolitan Government: Bukchon visiting hours", "https://tchinese.seoul.go.kr/?p=171726"),
             ("Royal Palaces and Tombs (Korea Heritage Service)", "https://royal.khs.go.kr/")]

SEOUL_AREAS = head("Seoul: Where to Stay", "Seoul is big, and where you sleep decides how much time you spend on the subway. Here's what each area is like, who it suits and how far it is from the sights and the airport.") + """
<section class="body">
<h2>Myeongdong and City Hall</h2>
<p>The most central base. Airport buses stop here, the palaces are 10–15 minutes away and the streets fill with food stalls and cosmetics shops every evening. It's crowded by day and quiet late at night. Good for first trips and short stays.</p>
<h2>Jongno, Insadong and Ikseon-dong</h2>
<p>Old Seoul: walk to Gyeongbokgung, Changdeokgung and Bukchon, with tea houses and hanok guesthouses in the side lanes. Fewer bars and late-night places. Good for history lovers and anyone who likes to walk.</p>
<h2>Hongdae, Yeonnam and Mapo</h2>
<p>Young, loud and good value: street music, clubs, cheap food and lots of guesthouses. Hongik Univ. Station is on the AREX line, so the airport is one train away. Good for nightlife and budget travellers; light sleepers should pick a side street.</p>
<h2>Seoul Station and Yongsan</h2>
<p>Practical rather than pretty. Handy if you take the AREX Express, early KTX trains to Busan or several day trips. Yongsan also has a big electronics market.</p>
<h2>Itaewon and Hannam</h2>
<p>International restaurants, bars and the Leeum museum, on Line 6. Lively at night and close to Namsan.</p>
<h2>Seongsu</h2>
<p>Cafes, design shops and pop-ups in old factory buildings, on Line 2. More hotels open every year; good for a second visit.</p>
<h2>Gangnam, COEX and Jamsil</h2>
<p>Wide streets, business hotels, COEX Mall, Lotte World and Seoul Sky. About 30–40 minutes from the palaces by subway. Good for business trips and families heading to Lotte World.</p>
<p>Back to the <a href="seoul.html">Seoul guide</a>.</p>
</section>
"""

# ── Busan ──
BUSAN_SIGHTS = [
    ("haeundae", "Haeundae Beach", "Haeundae · Haeundae Station (Line 2)",
     "Korea's best-known city beach, lined with hotels and seafood restaurants. In winter it hosts light displays and the polar-bear swim in January. Haeundae Blueline Park's beach train and sky capsules run along the old coastal railway towards Songjeong."),
    ("gwangalli", "Gwangalli Beach and Gwangan Bridge", "Suyeong · Gwangan or Geumnyeonsan Station (Line 2)",
     "A smaller beach facing the Gwangan suspension bridge, which is lit up every night. Bars and cafes line the waterfront, and a free drone show runs over the beach every Saturday night. <a href='busan-at-night.html'>Busan at night</a>"),
    ("gamcheon", "Gamcheon Culture Village", "Saha · bus from Toseong Station (Line 1)",
     "Brightly painted houses stacked up a hillside, with murals, small galleries and viewpoints. It's a residential area, so keep noise down. Take a minibus up and walk down."),
    ("jagalchi", "Jagalchi Fish Market and Nampo-dong", "Jung-gu · Jagalchi Station (Line 1)",
     "Korea's biggest seafood market: pick fish downstairs and have it prepared upstairs. Nampo-dong next door has BIFF Square street food, Gukje Market and Yongdusan Park with Busan Tower."),
    ("haedong", "Haedong Yonggungsa Temple", "Gijang · bus from Haeundae",
     "A Buddhist temple built on rocks right by the sea, unusual in Korea where most temples are in the mountains. Go early in the morning to avoid tour groups."),
    ("taejongdae", "Taejongdae", "Yeongdo · bus from Nampo",
     "Cliffs, a lighthouse and pine forest at the tip of Yeongdo island, with a small road train around the park. Combine with Huinnyeoul Culture Village's cliffside lanes on the same island."),
    ("songdo", "Songdo Beach and cable car", "Seo-gu · bus from Nampo",
     "Busan's first public beach, with a glass-floored cable car over the bay and a skywalk."),
    ("cheongsapo", "Cheongsapo and Dalmaji-gil", "Haeundae",
     "A fishing village with clam-grill restaurants and a skywalk, joined to Haeundae by the Blueline Park track and the Dalmaji hill road with cafes and sea views."),
]
BUSAN = head("Busan Travel Guide", "Korea's second city and biggest port: beaches, seafood markets, hillside villages and seaside temples, plus how to get there from Seoul and how to get around.") + facts(
    ("From Seoul", "About 2.5 h", "by KTX train"),
    ("Stay", "2–3 days", "beaches + old town"),
    ("Winter", "Mild and sunny", "often above 5°C by day")) + _toc([
    ("sights", "Top sights"), ("areas", "Where to stay"), ("getting-there", "Getting there"), ("getting-around", "Getting around"), ("more", "Passes and tips")]) + """
<section class="body">
<p>Busan stretches along the south-east coast between mountains and sea. Think of it as two halves: the beach districts in the east (Haeundae and Gwangalli) and the old port in the west (Nampo-dong, Jagalchi and Gamcheon). Subway Line 2 links the beaches; Line 1 runs to the old town and Busan Station.</p>
<h2 id="sights">Top sights</h2>
""" + _sights(BUSAN_SIGHTS) + """
<h2 id="areas">Where to stay</h2>
<ul>
<li><b>Haeundae:</b> beach hotels, restaurants and Blueline Park. Best for most visitors.</li>
<li><b>Gwangalli:</b> bridge views at night and a younger cafe-and-bar scene.</li>
<li><b>Nampo-dong / Jungang:</b> markets, street food and easy trips to Gamcheon and Taejongdae.</li>
<li><b>Busan Station:</b> handy for one night before an early KTX.</li>
</ul>
<h2 id="getting-there">Getting there</h2>
<ul>
<li><b>KTX from Seoul:</b> Seoul Station (or Suseo, by SRT) to Busan Station in about 2.5 hours. See <a href="before-you-go.html">trains and the Korail Pass</a>.</li>
<li><b>By air:</b> Gimhae International Airport has flights from Seoul Gimpo, Jeju and many Asian cities. The light rail and buses connect it to the subway.</li>
<li><b>By ferry:</b> ferries run between Busan and Fukuoka and other Japanese ports.</li>
</ul>
<h2 id="getting-around">Getting around</h2>
<p>Busan's subway and buses take T-money cards. Distances are bigger than they look on a map: Haeundae to Nampo-dong is about 50 minutes by subway. Taxis are useful for Haedong Yonggungsa and Taejongdae.</p>
<h2 id="more">Passes and tips</h2>
<ul>
<li>The <a href="korea-passes.html#busan">Visit Busan Pass</a> covers many paid sights, including Busan X the Sky and the Songdo cable car.</li>
<li>Seafood at Jagalchi: ask for the price per kilogram before you choose, and the separate fee for preparing it upstairs.</li>
<li>Seasonal events are on <a href="whats-on.html">What's on</a>.</li>
</ul>
</section>
"""
BUSAN_FAQ = [
  ("How do I get from Seoul to Busan?", "The KTX train from Seoul Station to Busan Station takes about 2.5 hours. Flights from Gimpo to Gimhae take about an hour, plus airport time."),
  ("Where should I stay in Busan?", "Haeundae for the beach and most hotels, Gwangalli for bridge views and bars, Nampo-dong for markets and the old town."),
  ("How many days do I need in Busan?", "Two to three days: one for the beaches and Blueline Park, one for Nampo-dong, Jagalchi and Gamcheon, and an optional one for Haedong Yonggungsa and Taejongdae. See our <a href='busan-itinerary.html'>Busan itinerary</a>."),
]
BUSAN_SRC = [("Visit Busan (official tourism site)", "https://www.visitbusan.net/index.do?menuCd=DOM_000000000000000&lang_cd=en"),
             ("Korail (KTX tickets)", "https://www.letskorail.com/")]

# ── Jeju ──
JEJU_SIGHTS = [
    ("hallasan", "Hallasan", "Central Jeju · trails from Seongpanak, Gwaneumsa, Eorimok and Yeongsil",
     "South Korea's highest mountain (1,947 m), a dormant volcano with a crater lake. The two summit trails, Seongpanak and Gwaneumsa, need a free online reservation and close early in the day; Eorimok and Yeongsil are shorter, need no booking and stop below the summit. In winter, bring crampons. <a href='hallasan-winter-hike.html'>Hallasan in winter</a>"),
    ("seongsan", "Seongsan Ilchulbong (Sunrise Peak)", "East coast · Seongsan",
     "A crater rising straight out of the sea, part of Jeju's UNESCO World Natural Heritage site. A 20–30 minute stair climb leads to the crater rim; go at sunrise if you can. Haenyeo (women divers) often perform nearby."),
    ("udo", "Udo Island", "East coast · ferry from Seongsan Port, about 15 min",
     "A small island with white-sand and coral beaches, peanut ice cream and coastal cycling. Ferries can stop in strong wind, so check before you go."),
    ("olle", "Jeju Olle Trails", "Around the island",
     "A network of walking trails that circle the coast in stages. Route 7 near Seogwipo is a favourite for its cliffs and sea views."),
    ("hyeopjae", "Hyeopjae and Geumneung beaches", "West coast · Hallim",
     "Clear, shallow turquoise water with views of Biyangdo island. Hallim Park next door has gardens and lava caves."),
    ("jungmun", "Jungmun and Seogwipo", "South coast",
     "The resort area with big hotels, Jusangjeolli basalt columns and Cheonjeyeon waterfalls. In Seogwipo town, Jeongbang Falls drops straight into the sea and Cheonjiyeon is lit at night."),
    ("osulloc", "O'sulloc Tea Museum and green tea fields", "South-west · Andeok",
     "Tea fields with a museum, cafe and shop. Combine with Jeju's art museums and Camellia Hill nearby."),
    ("dongmun", "Dongmun Market and Jeju City", "Jeju City",
     "The island's main market for tangerines, black pork, seafood and a night market. Jeju City has most budget hotels and is close to the airport."),
]
JEJU = head("Jeju Travel Guide", "Korea's volcanic island: Hallasan, Sunrise Peak, beaches and coastal trails, plus entry rules for direct flights, how to get there and whether you need a car.") + facts(
    ("From Seoul", "About 1 h", "flight from Gimpo"),
    ("Stay", "3–4 days", "Jeju City + Seogwipo"),
    ("Getting around", "Rental car", "or express buses")) + _toc([
    ("sights", "Top sights"), ("areas", "Where to stay"), ("getting-there", "Getting there and entry"), ("getting-around", "Getting around"), ("more", "Tips")]) + """
<section class="body">
<p>Jeju is a volcanic island off Korea's south coast, roughly 70 km wide, with Hallasan in the middle. The north side has Jeju City and the airport; the south side has Seogwipo and the Jungmun resort area. Lava fields, crater hills (oreum), beaches and tangerine farms are spread all over, so plan your days by area.</p>
<h2 id="sights">Top sights</h2>
""" + _sights(JEJU_SIGHTS) + """
<h2 id="areas">Where to stay</h2>
<ul>
<li><b>Jeju City:</b> close to the airport, Dongmun Market and budget hotels. Good for the first and last night.</li>
<li><b>Seogwipo / Jungmun:</b> resort hotels, waterfalls and the south coast. Good for 2–3 nights in the middle.</li>
<li><b>East (Seongsan, Gujwa):</b> sunrise peak, Udo and quiet guesthouses.</li>
<li><b>West (Aewol, Hallim):</b> beaches, sunset cafes and Hyeopjae.</li>
</ul>
<h2 id="getting-there">Getting there and entry rules</h2>
<ul>
<li><b>Flights:</b> Seoul Gimpo to Jeju is one of the world's busiest routes, about an hour, with many daily flights. There are also flights from Busan and from cities in Asia.</li>
<li><b>Visa-free entry:</b> travellers from countries that normally need a visa for Korea can stay on Jeju for up to 30 days without one, if they fly in directly from abroad without stopping elsewhere in Korea. They must stay on Jeju.</li>
<li><b>K-ETA:</b> nationals of K-ETA countries follow the usual K-ETA rules for Jeju too. Check <a href="k-eta-2027.html">K-ETA 2027</a>.</li>
<li><b>By ferry:</b> ferries run from Mokpo, Wando and other southern ports, taking several hours.</li>
</ul>
<h2 id="getting-around">Getting around</h2>
<ul>
<li><b>Rental car:</b> the easiest way to see the island. You need your licence and a valid International Driving Permit; book ahead in peak seasons. Rental counters are in a shuttle-linked area near the airport. <a href='jeju-rental-car.html'>Renting a car in Jeju</a></li>
<li><b>Buses:</b> express buses link the airport and Jeju City with Seogwipo and Jungmun in about an hour; local buses reach most sights but can be slow. T-money cards work.</li>
<li><b>Taxi or private driver:</b> good for a day if you don't drive. Ask the price for a full-day taxi tour before you start.</li>
</ul>
<h2 id="more">Tips</h2>
<ul>
<li>Weather changes fast and wind can stop ferries to Udo; keep one flexible day.</li>
<li>Try black pork (heuk-dwaeji), abalone porridge and Jeju tangerines (in season from late autumn to winter).</li>
<li>Camellias bloom from December, canola flowers from March.</li>
</ul>
</section>
"""
JEJU_FAQ = [
  ("Do I need a reservation to hike Hallasan?", "Yes for the summit trails, Seongpanak and Gwaneumsa: book a free slot on the Hallasan reservation website. Eorimok and Yeongsil trails need no booking but don't reach the summit."),
  ("Can I visit Jeju without a visa?", "Travellers from visa-required countries can stay on Jeju for up to 30 days without a visa if they fly in directly from abroad and stay on Jeju. Others follow the normal entry rules, including K-ETA where required."),
  ("Do I need a car in Jeju?", "It's the easiest option, with an International Driving Permit. Without one, use express buses between Jeju City and Seogwipo, and taxis or tours for the rest."),
  ("How many days do I need in Jeju?", "Three to four days: one for the east (Sunrise Peak, Udo), one for the south (waterfalls, Jungmun), one for the west (beaches) and Hallasan if you hike."),
]
JEJU_SRC = [("Visit Jeju (official tourism site)", "https://www.visitjeju.net/en"),
            ("Ministry of Foreign Affairs: visa-free entry to Jeju", "https://www.mofa.go.kr/my-en/brd/m_1914/view.do?seq=761555"),
            ("Hallasan National Park trail reservation", "https://visithalla.jeju.go.kr/")]

# ── Interests and Plan a trip hubs ──
INTERESTS = head("Korea by Interest", "Pick what you love: food, beauty, shopping, history, skiing, theme parks or day trips. Each guide covers Seoul, Busan and Jeju where it applies.") + """
<section class="body">
<div class="hub">
<a class="hub-card" href="kfood.html"><span>🍜</span><b>Food</b><small>What to eat, how to book and order</small></a>
<a class="hub-card" href="glow.html"><span>✨</span><b>Beauty</b><small>Hair salons, spas, skin clinics</small></a>
<a class="hub-card" href="kbeauty.html"><span>🛍️</span><b>Shopping</b><small>Olive Young, markets, tax refunds</small></a>
<a class="hub-card" href="seoul-palaces.html"><span>🏯</span><b>Palaces</b><small>Seoul's five palaces compared: tickets, hours, Secret Garden</small></a>
<a class="hub-card" href="attraction-tickets.html"><span>🎟️</span><b>Tickets and sights</b><small>Towers, theme parks and shows for less</small></a>
<a class="hub-card" href="hanbok-rental.html"><span>👘</span><b>Hanbok</b><small>Rent one and enter palaces free</small></a>
<a class="hub-card" href="ski-korea.html"><span>⛷️</span><b>Skiing</b><small>Resorts near Seoul, season dates</small></a>
<a class="hub-card" href="tours.html"><span>🚌</span><b>Day tours</b><small>DMZ, Nami Island, ski days</small></a>
<a class="hub-card" href="activities.html"><span>🎨</span><b>Activities</b><small>Classes, temple stays, ice fishing</small></a>
<a class="hub-card" href="everland-q-pass.html"><span>🎢</span><b>Theme parks</b><small>Everland and Lotte World</small></a>
<a class="hub-card" href="massage-spa.html"><span>♨️</span><b>Spas and jjimjilbang</b><small>Korean bathhouses explained</small></a>
<a class="hub-card" href="winter.html"><span>❄️</span><b>Winter in Korea</b><small>Festivals, lights and snow</small></a>
<a class="hub-card hot" href="last-minute-deals.html"><span>⏰</span><b>Last-minute deals</b><small>Discounted spots starting soon</small></a>
</div>
<p>Looking for a place rather than a theme? See <a href="destinations.html">destinations</a>: <a href="seoul.html">Seoul</a>, <a href="busan.html">Busan</a> and <a href="jeju.html">Jeju</a>.</p>
</section>
"""
PLAN = head("Plan Your Korea Trip", "Everything to sort out before and during your trip: entry rules, arrival, money, transport, passes, what to pack and who to call for help.") + """
<section class="body">
<h2>Before you go</h2>
<div class="hub">
<a class="hub-card" href="k-eta-2027.html"><span>🛂</span><b>K-ETA</b><small>Who needs it and the 2027 exemption</small></a>
<a class="hub-card" href="e-arrival-card.html"><span>📝</span><b>e-Arrival card</b><small>Fill it in before you land</small></a>
<a class="hub-card" href="before-you-go.html"><span>🧳</span><b>Checklist</b><small>eSIM, apps, trains and transit</small></a>
<a class="hub-card" href="what-to-wear.html"><span>🧥</span><b>What to wear</b><small>Month by month</small></a>
</div>
<h2>Arriving and getting around</h2>
<div class="hub">
<a class="hub-card" href="incheon-airport-to-seoul.html"><span>✈️</span><b>Airport to Seoul</b><small>AREX, buses, late-night options</small></a>
<a class="hub-card" href="incheon-layover.html"><span>⏱️</span><b>Layover in Incheon</b><small>Free Transit Tour, Seoul in 8 hours</small></a>
<a class="hub-card" href="before-you-go.html#transfers"><span>🚇</span><b>Transit and transfers</b><small>T-money, Climate Card, free transfers</small></a>
<a class="hub-card" href="korea-passes.html"><span>💳</span><b>Passes</b><small>Discover Seoul, Busan, Korail</small></a>
<a class="hub-card" href="getting-around-korea.html"><span>🚇</span><b>Getting around</b><small>Subway, buses, taxis, KTX and apps</small></a>
<a class="hub-card" href="korean-etiquette.html"><span>🙇</span><b>Etiquette</b><small>Table manners, tipping, temples</small></a>
<a class="hub-card" href="where-to-stay-korea.html"><span>🏨</span><b>Where to stay</b><small>Hotels, hanok, guesthouses, areas</small></a>
<a class="hub-card" href="seoul-itinerary.html"><span>🗺️</span><b>Seoul itinerary</b><small>3-day and 5-day plans</small></a>
<a class="hub-card" href="muslim-friendly-korea.html"><span>🕌</span><b>Muslim-friendly travel</b><small>Halal food, mosques, prayer rooms</small></a>
<a class="hub-card" href="p-seoul-private-car-charter"><span>🚐</span><b>Private car</b><small>Driver for up to 8 people</small></a>
</div>
<h2>Money and practical help</h2>
<div class="hub">
<a class="hub-card" href="money-in-korea.html"><span>💵</span><b>Money</b><small>Cards, ATMs, exchange</small></a>
<a class="hub-card" href="save-money.html"><span>💰</span><b>Save money</b><small>How to spend less</small></a>
<a class="hub-card" href="tips.html"><span>💡</span><b>Local tips</b><small>Taxis, maps, etiquette</small></a>
<a class="hub-card" href="faq.html"><span>❓</span><b>FAQ</b><small>Quick answers</small></a>
<a class="hub-card" href="emergency.html"><span>🆘</span><b>Emergency</b><small>112, 119, 1330 and hospitals</small></a>
</div>
</section>
"""

# Eat / Do / Glow: every city page branches into the same three categories, right under its title.
CITY_HUB = {
  "seoul": [("Eat", "Markets, street food, Korean BBQ", "kfood.html", [("kfood.html", "Dishes to try"), ("#gwangjang", "Gwangjang Market"), ("kfood.html", "Booking tips"), ("last-minute-deals.html", "Food deals")]),
            ("Do", "Sights, day trips, tickets, passes", "do.html", [("#sights", "Top sights"), ("tours.html", "Day trips"), ("activities.html", "Activities"), ("attraction-tickets.html", "Tickets"), ("korea-passes.html#seoul", "Seoul pass"), ("whats-on.html", "Festivals")]),
            ("Glow", "Hair, head spa, nails, skin, K-beauty", "glow.html", [("beauty-salons.html", "Hair & nails"), ("massage-spa.html", "Massage & spa"), ("skin-clinics.html", "Skin clinics"), ("kbeauty.html", "K-beauty shopping")])],
  "busan": [("Eat", "Raw fish, pork soup, seaside cafés", "kfood.html", [("#jagalchi", "Jagalchi Fish Market"), ("kfood.html", "Dishes to try"), ("last-minute-deals.html", "Food deals")]),
            ("Do", "Beaches, villages, temples, cable cars", "do.html", [("#sights", "Top sights"), ("#haeundae", "Haeundae"), ("#gamcheon", "Gamcheon Village"), ("#haedong", "Haedong Yonggungsa"), ("korea-passes.html#busan", "Busan pass"), ("activities.html", "Activities")]),
            ("Glow", "Spas, jjimjilbang, K-beauty", "glow.html", [("massage-spa.html", "Spa & jjimjilbang"), ("beauty-salons.html", "Hair & nails"), ("kbeauty.html", "K-beauty shopping")])],
  "jeju":  [("Eat", "Black pork, seafood, tangerines, tea", "kfood.html", [("#dongmun", "Dongmun Market"), ("#osulloc", "O'sulloc tea"), ("kfood.html", "Dishes to try")]),
            ("Do", "Hallasan, Sunrise Peak, Udo, Olle trails", "do.html", [("#sights", "Top sights"), ("#hallasan", "Hallasan"), ("#seongsan", "Sunrise Peak"), ("#udo", "Udo Island"), ("#olle", "Olle trails"), ("activities.html", "Activities")]),
            ("Glow", "Spas, hot springs, K-beauty", "glow.html", [("massage-spa.html", "Massage & spa"), ("kbeauty.html", "K-beauty shopping")])],
}
def _city_hub(city):
    out = '<section class="city-hub" aria-label="Eat, Do, Glow">'
    for name, sub, href, chips in CITY_HUB[city]:
        out += (f'<div class="ch ch-{name.lower()}"><a class="ch-head" href="{href}"><b>{name}</b><small>{sub}</small><span aria-hidden="true">→</span></a>'
                '<div class="ch-chips">' + "".join(f'<a href="{h}">{t}</a>' for h, t in chips) + '</div></div>')
    return out + '</section>\n'

for _v, _c in (("SEOUL", "seoul"), ("BUSAN", "busan"), ("JEJU", "jeju")):
    globals()[_v] = re.sub(r'<div class="facts">.*?</div></div>\n', lambda m: _city_hub(_c), globals()[_v], count=1, flags=re.S)
    globals()[_v] = globals()[_v].replace('<section class="body">', PROMO + _city_deals(_c) + '<section class="body">', 1)

_after = [p["slug"] for p in PAGES].index("index") + 1
for _p in reversed([
  {"slug": "destinations", "title": "Korea Destinations: Seoul, Busan & Jeju Compared, Routes for 5–10 Days | K-Travel Kit",
   "desc": "Where to go in Korea: Seoul, Busan and Jeju compared, how long to stay, how to travel between them, and sample 5, 7 and 10-day routes.", "body": DESTINATIONS},
  {"slug": "seoul", "title": "Seoul Travel Guide 2026–27: Top Sights, Where to Stay, Getting Around & Day Trips | K-Travel Kit",
   "desc": "Seoul guide: Gyeongbokgung, Bukchon (visiting hours), Myeongdong, Hongdae, Seongsu and more, best areas to stay, airport transfer, transit and day trips.",
   "body": SEOUL, "faq": SEOUL_FAQ, "sources": SEOUL_SRC},
  {"slug": "seoul-neighborhoods", "title": "Where to Stay in Seoul: Myeongdong vs Hongdae vs Gangnam & More | K-Travel Kit",
   "desc": "Seoul neighbourhoods compared for where to stay: Myeongdong, Jongno, Hongdae, Seoul Station, Itaewon, Seongsu and Gangnam, and who each suits.", "body": SEOUL_AREAS},
  {"slug": "busan", "title": "Busan Travel Guide 2026–27: Beaches, Gamcheon, Jagalchi & KTX from Seoul | K-Travel Kit",
   "desc": "Busan guide: Haeundae, Gwangalli, Gamcheon Culture Village, Jagalchi Market, Haedong Yonggungsa, where to stay, KTX from Seoul and getting around.",
   "body": BUSAN, "faq": BUSAN_FAQ, "sources": BUSAN_SRC},
  {"slug": "jeju", "title": "Jeju Island Travel Guide 2026–27: Hallasan, Sunrise Peak, Udo & Visa-Free Entry | K-Travel Kit",
   "desc": "Jeju guide: Hallasan reservations, Seongsan Ilchulbong, Udo, Olle trails, beaches, where to stay, visa-free entry for direct flights, rental car or bus.",
   "body": JEJU, "faq": JEJU_FAQ, "sources": JEJU_SRC},
  {"slug": "interests", "title": "Things to Do in Korea by Interest: Food, Beauty, Shopping, Skiing & More | K-Travel Kit",
   "desc": "Korea travel guides by interest: food, K-beauty, shopping, palaces, hanbok, skiing, day tours, theme parks, spas and winter festivals.", "body": INTERESTS},
  {"slug": "plan-a-trip", "title": "Plan a Trip to Korea: Entry Rules, Airport, Money, Transport & Passes | K-Travel Kit",
   "desc": "Korea trip planning in one place: K-ETA, e-arrival card, Incheon Airport transfers, transit cards, passes, money, what to wear and emergency help.", "body": PLAN},
]):
    PAGES.insert(_after, _p)

# ── Seoul's five palaces (added 2026-12-08) ──
PALACES = head("Seoul's five palaces compared: tickets, hours and which to visit", "Gyeongbokgung, Changdeokgung, Changgyeonggung, Deoksugung and Gyeonghuigung, plus Jongmyo Shrine: what each is like, what it costs, when it is closed, and how to see them in a day.") + facts(
    ("Gyeongbokgung adult ticket", "₩3,000", "free in hanbok"),
    ("Integrated ticket", "₩6,000", "4 palaces + Jongmyo, 6 months"),
    ("Secret Garden", "+₩5,000", "guided tour only, book ahead"),
    ("Closed", "Mon or Tue", "depends on the palace")) + _toc([("compare","Compare"),("tickets","Tickets"),("hours","Winter hours"),("route","One-day route"),("changes","2027 fee changes")]) + """
<section class="body">
<h2 id="compare">Which palace is which</h2>
<div class="scroll"><table><thead><tr><th>Palace</th><th>Adult ticket</th><th>Closed</th><th>Best for</th></tr></thead><tbody>
<tr><td><b>Gyeongbokgung</b><br><small>Gyeongbokgung Stn, Line 3</small></td><td>₩3,000</td><td>Tuesdays</td><td>The biggest and grandest. Throne hall, Gyeonghoeru pavilion on its pond, and the guard ceremony at Gwanghwamun gate. Busiest from late morning.</td></tr>
<tr><td><b>Changdeokgung</b><br><small>Anguk Stn, Line 3</small></td><td>₩3,000<br>Secret Garden +₩5,000</td><td>Mondays</td><td>UNESCO World Heritage. Buildings follow the hills, and the Secret Garden (Huwon) behind them is the most beautiful part, seen only on a timed guided tour.</td></tr>
<tr><td><b>Changgyeonggung</b><br><small>Hyehwa Stn, Line 4</small></td><td>₩1,000</td><td>Mondays</td><td>Quiet, with a white glass greenhouse from 1909 and a pond. Open until 21:00, so it is a good evening walk. Connected to Changdeokgung and to Jongmyo.</td></tr>
<tr><td><b>Deoksugung</b><br><small>City Hall Stn, Lines 1 &amp; 2</small></td><td>₩1,000</td><td>Mondays</td><td>Small and central, with stone Western-style halls next to Korean ones. Open until 21:00; the stone-wall road outside is a classic walk.</td></tr>
<tr><td><b>Gyeonghuigung</b><br><small>Gwanghwamun or Seodaemun Stn, Line 5</small></td><td>Free</td><td>Mondays</td><td>Partly rebuilt and rarely crowded. Worth it only if you have time or want peace and quiet.</td></tr>
<tr><td><b>Jongmyo Shrine</b><br><small>Jongno 3-ga Stn</small></td><td>₩1,000</td><td>Tuesdays</td><td>The royal ancestral shrine, a UNESCO site with one of the longest wooden halls in Asia. On most weekdays you join a timed guided tour (English tours run several times a day); free walking is usually allowed at weekends and on holidays.</td></tr>
</tbody></table></div>

<h2 id="tickets">Tickets: what's worth buying</h2>
<ul>
<li><b>Integrated palace ticket, ₩6,000:</b> one visit each to Gyeongbokgung, Changdeokgung, Changgyeonggung, Deoksugung and Jongmyo, valid for 6 months from purchase. Separately those cost ₩9,000, so it pays off if you visit at least the two big palaces plus one more. It does <b>not</b> include the Secret Garden. Buy it at any of the ticket offices.</li>
<li><b>Secret Garden (Huwon):</b> ₩5,000 on top of the Changdeokgung ticket, guided tours only, with a daily cap. Book online on the Royal Palaces site; some tickets are sold on the day at the palace, but they go fast in spring and autumn.</li>
<li><b>Free entry</b> if you wear hanbok (a full outfit, top and bottom), and for foreign visitors aged 18 and under or 65 and over. Palaces are also often free for a few days around Seollal and Chuseok; this is announced each year. <a href="hanbok-rental.html">Hanbok rental guide</a></li>
<li>Some city passes include palace entry. Before buying one, compare it with the ₩6,000 ticket in our <a href="korea-passes.html">passes guide</a>.</li>
</ul>

<h2 id="hours">Winter opening hours (December to February)</h2>
<div class="scroll"><table><thead><tr><th>Palace</th><th>Open</th><th>Last entry</th></tr></thead><tbody>
<tr><td>Gyeongbokgung</td><td>09:00–17:00</td><td>16:00</td></tr>
<tr><td>Changdeokgung</td><td>09:00–17:30 (Dec–Jan), 18:00 from Feb</td><td>1 hour before closing</td></tr>
<tr><td>Changgyeonggung</td><td>09:00–21:00</td><td>20:00</td></tr>
<tr><td>Deoksugung</td><td>09:00–21:00</td><td>20:00</td></tr>
</tbody></table></div>
<p>Hours are longer in summer. Night openings at Gyeongbokgung and moonlight tours at Changdeokgung run in spring and autumn only and sell out in minutes.</p>

<h2 id="route">One-day palace route</h2>
<ol>
<li><b>09:00 Gyeongbokgung.</b> Arrive at opening, before the tour groups. Rent hanbok near Gyeongbokgung Station if you want free entry all day. The guard ceremony happens at Gwanghwamun gate in the morning and early afternoon (not on Tuesdays).</li>
<li><b>11:30 Bukchon Hanok Village</b> on foot (15 minutes). The core lanes are open to visitors 10:00–17:00 only.</li>
<li><b>13:00 Lunch</b> in Anguk or Ikseon-dong.</li>
<li><b>14:00 Changdeokgung and the Secret Garden</b> (book the garden tour for the afternoon).</li>
<li><b>16:30 Changgyeonggung</b> through the connecting gate, then the greenhouse and pond at dusk. Finish at Gwangjang Market for dinner.</li>
</ol>
<p>On a Monday, swap the order: Gyeongbokgung is open and the other palaces are closed. On a Tuesday, skip Gyeongbokgung and Jongmyo.</p>

<h2 id="changes">Will prices go up in 2027?</h2>
<p>Korea's heritage agency (KHS) planned to raise palace and royal-tomb fees from January 1, 2027, the first rise in about 20 years. In October 2026 it told the National Assembly that the timing of the new fees was undecided, and that it was also reviewing the free entry for visitors in hanbok. In late December 2026 it said the fee rise is postponed while it reviews the impact, so the prices on this page still apply. <b>New from January 1, 2027:</b> palace and royal-tomb tickets can be bought on a dedicated online booking site and used as mobile tickets at the gate, as well as at the ticket office. We will update this page as soon as anything changes.</p>
<p>See also: <a href="seoul.html">Seoul travel guide</a> · <a href="attraction-tickets.html">Attraction tickets</a> · <a href="save-money.html">Travel for less</a></p>
</section>
"""
PALACES_FAQ = [
  ("Which Seoul palace should I visit if I only have time for one?", "Gyeongbokgung for size and the guard ceremony, or Changdeokgung if you can book the Secret Garden tour. Both are ₩3,000, or free in hanbok."),
  ("Is the integrated palace ticket worth it?", "It costs ₩6,000 and covers four palaces plus Jongmyo Shrine, one visit each within 6 months. The same five tickets cost ₩9,000 separately. It does not include the Secret Garden."),
  ("Do I need to book the Changdeokgung Secret Garden?", "Yes, if you can. It is a guided tour with a daily cap (₩5,000 extra). Book on the Royal Palaces website; a share of tickets is sold at the palace on the day."),
  ("Which palaces are open on Mondays and Tuesdays?", "On Mondays only Gyeongbokgung and Jongmyo are open. On Tuesdays Gyeongbokgung and Jongmyo are closed, and the others are open."),
  ("Are palace prices going up in 2027?", "A fee rise was planned for January 2027, but in October 2026 the heritage agency said the timing was undecided. The free entry for visitors in hanbok is also under review. Current prices still apply."),
]
PALACES_SRC = [("Royal Palaces and Tombs Center, KHS (official)", "https://royal.khs.go.kr/"),
  ("Seoul Metropolitan Government: integrated palace ticket (Korean)", "https://mediahub.seoul.go.kr/archives/2011526"),
  ("SBS Biz: palace fee rise timing undecided, Oct 8, 2026 (Korean)", "https://biz.sbs.co.kr/amp/article/20000339020")]
PAGES.insert([p["slug"] for p in PAGES].index("seoul")+1, {"slug": "seoul-palaces",
  "title": "Seoul's 5 Palaces Compared 2026–27: Tickets, Hours, Secret Garden & One-Day Route | K-Travel Kit",
  "desc": "Gyeongbokgung, Changdeokgung, Changgyeonggung, Deoksugung, Gyeonghuigung and Jongmyo compared: prices, closing days, winter hours, the ₩6,000 integrated ticket and 2027 fee plans.",
  "body": PALACES, "faq": PALACES_FAQ, "sources": PALACES_SRC})

# ── Incheon layover guide (added 2026-12-09) ──
LAYOVER = head("Layover in Incheon: what you can do with 4, 8 or 20 hours", "Whether you can leave the airport, the free Incheon Airport Transit Tour, how long a trip into Seoul really takes, and what to do if you stay airside.") + facts(
    ("Free Transit Tour", "Layover 24 h or less", "guided bus tours, about 1–5 hours"),
    ("Register", "30 min before", "Transit Tour desk, T1 or T2"),
    ("To Seoul Station", "43–51 min", "AREX express"),
    ("Stay airside", "No K-ETA needed", "if you don't pass immigration")) + _toc([("can-i-leave","Can I leave?"),("how-long","How long is enough?"),("transit-tour","Free Transit Tour"),("seoul","Going into Seoul"),("airside","Staying in the airport")]) + """
<section class="body">
<h2 id="can-i-leave">Can I leave the airport?</h2>
<ul>
<li><b>Staying airside</b> (you don't go through immigration): you need only your passport and onward boarding pass. No visa, no K-ETA and no e-Arrival Card.</li>
<li><b>Leaving the airport</b> means entering Korea. If your passport is visa-free for Korea, normal entry rules apply: an <a href="k-eta-2027.html">approved K-ETA</a> unless your country is exempt, or the <a href="e-arrival-card.html">e-Arrival Card</a> if it is.</li>
<li><b>If you normally need a Korean visa</b>, you may still be able to enter for up to 30 days when you hold a visa or residence permit from the US, Canada, Australia, New Zealand or a European country and are travelling to or from that country via Korea. There are conditions (for example, not flying back to where you came from), so check with the Korean embassy before you rely on it.</li>
<li>Separate tickets: if your bags are not checked through, you must enter Korea to collect and re-check them, so the entry rules above apply to you.</li>
</ul>

<h2 id="how-long">How long is enough?</h2>
<div class="scroll"><table><thead><tr><th>Layover</th><th>Best plan</th></tr></thead><tbody>
<tr><td>Under 4 hours</td><td>Stay airside. Immigration, security and the walk to your gate can easily take 90 minutes or more.</td></tr>
<tr><td>4–8 hours</td><td>A free Transit Tour. The guide and bus bring you back on time, which is safer than going alone.</td></tr>
<tr><td>8–12 hours</td><td>Seoul on your own by AREX express: one area, such as Gyeongbokgung Palace and Bukchon, or Myeongdong and Namdaemun Market.</td></tr>
<tr><td>12–24 hours</td><td>A full day in Seoul, or a night in a hotel near the airport. Be back at the airport 3 hours before departure.</td></tr>
</tbody></table></div>
<p>Rule of thumb: count 1 hour to get out (immigration, finding the train), 1 hour each way to central Seoul, and be back at the airport 2½–3 hours before your next flight. Whatever is left is your time in the city.</p>

<h2 id="transit-tour">Incheon Airport's free Transit Tour</h2>
<ul>
<li><b>Who can join:</b> transit passengers whose layover is 24 hours or less. You still need to be allowed to enter Korea (see above), or qualify through the third-country visa rule.</li>
<li><b>What it is:</b> guided tours by bus to sights in Seoul and Incheon, from about an hour to about five hours. The list changes by season and some tours run only on certain days. A few include small admission fees.</li>
<li><b>How to book:</b> reserve on the Incheon Airport website, then register at the Transit Tour desk in Terminal 1 or 2 at least 30 minutes before the start, with your passport and boarding passes. Seats not claimed 30 minutes before go to the waiting list, so a reservation is not a guarantee.</li>
<li>Layovers of 24–72 hours: Korea has run "K-Stopover" packages for this group. Offers change, so check what is on when you book your flight.</li>
</ul>

<h2 id="seoul">Going into Seoul on your own</h2>
<ul>
<li>The AREX express runs non-stop to Seoul Station in 43 minutes from Terminal 1 and 51 minutes from Terminal 2. The all-stop train takes about an hour and costs less. Full prices and options: <a href="incheon-airport-to-seoul.html">Incheon Airport to Seoul</a>.</li>
<li>Leave big bags at the airport's luggage storage before you go.</li>
<li>Pay with a T-money card or WOWPASS; both are sold at airport convenience stores. <a href="money-in-korea.html">Money in Korea</a></li>
<li>Good short trips from Seoul Station: Namdaemun Market (10 minutes on foot), Myeongdong, or Gyeongbokgung Palace (closed on Tuesdays). <a href="seoul-palaces.html">Palace guide</a></li>
</ul>

<h2 id="airside">Staying in the airport</h2>
<p>Incheon is built for long waits: free showers and rest areas in the transit zone, a transit hotel, lounges, Korean culture exhibits and plenty of food. If you're sleeping, set an alarm for boarding: gates in Terminal 1's concourse are a shuttle-train ride away.</p>
<p>See also: <a href="incheon-airport-to-seoul.html">Incheon Airport to Seoul</a> · <a href="before-you-go.html">Before you go</a> · <a href="k-eta-2027.html">K-ETA</a></p>
</section>
"""
LAYOVER_FAQ = [
  ("Do I need a K-ETA for a layover in Incheon?", "Not if you stay in the transit area. You need one only if you leave the airport and your country is not exempt from K-ETA."),
  ("How long does my layover need to be to visit Seoul?", "At least 8 hours to go on your own; 4 hours or more for the free Transit Tour, which brings you back on time."),
  ("Is the Incheon Airport Transit Tour free?", "Yes. The guide and bus are free for transit passengers with a layover of 24 hours or less; a few tours include small admission fees."),
  ("Where do I sign up for the Transit Tour?", "Book on the Incheon Airport website, then register at the Transit Tour desk in Terminal 1 or 2 at least 30 minutes before the tour starts, with your passport and boarding passes."),
]
LAYOVER_SRC = [("Incheon Airport: Transit Tour guide (official)", "https://www.airport.kr/ap_en/1469/subview.do"),
  ("Korea Tourism Organization: transit tours at Incheon", "https://english.visitkorea.or.kr/svc/contents/infoBscView.do?vcontsId=140667"),
  ("Ministry of Foreign Affairs: visa-free entry for third-country transit passengers", "https://www.mofa.go.kr/ca-en/brd/m_5238/view.do?page=1&seq=727682")]
PAGES.insert([p["slug"] for p in PAGES].index("incheon-airport-to-seoul")+1, {"slug": "incheon-layover",
  "title": "Incheon Layover Guide 2026: Free Transit Tour, Can You Leave the Airport, Seoul in 8 Hours | K-Travel Kit",
  "desc": "What to do on a layover at Incheon Airport: whether you need a K-ETA, the free Transit Tour for layovers up to 24 hours, how long a trip to Seoul takes, and airside options.",
  "body": LAYOVER, "faq": LAYOVER_FAQ, "sources": LAYOVER_SRC})

# ── K-pop concert tickets (added 2026-12-15) ──
KPOP_TIX = head("How to get K-pop concert tickets in Korea as a foreigner", "Which site sells which show, how fan-club presales work, what you need on the day, and why buying from resellers is now riskier than ever.") + facts(
    ("Main sites", "NOL World, YES24, Melon, Ticketlink", "all have foreign-visitor versions"),
    ("Typical price", "₩120,000–160,000", "for most arena shows"),
    ("On the day", "Passport", "name must match the booking"),
    ("Resale", "Illegal above face value", "tickets can be cancelled")) + _toc([("which","Which site"),("steps","Step by step"),("day","On the day"),("resale","Resale and scams"),("other","No ticket?")]) + """
<section class="body">
<h2 id="which">Which site sells your show?</h2>
<p>Every concert announcement names its official ticket seller, and only that seller has tickets. Check the artist's or agency's notice first, then go to that site. These are the ones with foreign-visitor versions:</p>
<div class="scroll"><table><thead><tr><th>Site</th><th>Typical shows</th><th>Notes</th></tr></thead><tbody>
<tr><td><b>NOL World</b> (formerly Interpark Global)</td><td>Big concerts, musicals, festivals</td><td>The most common English route. Sign up with email; a Korean phone number is not needed.</td></tr>
<tr><td><b>YES24 Ticket</b> (global page)</td><td>Concerts and fan meetings; many fan-club presales</td><td>The English page sometimes lists shows later than the Korean one.</td></tr>
<tr><td><b>Melon Ticket Global</b></td><td>Small and mid-sized concerts, festivals</td><td>Run by Kakao Entertainment. Foreign sales depend on the show.</td></tr>
<tr><td><b>Ticketlink</b> (global)</td><td>Some fan meetings and showcases; mostly sports</td><td>Search may need the show's Korean name.</td></tr>
<tr><td><b>Weverse / exclusive sellers</b></td><td>Fan-club presales for some agencies; one-off exclusives</td><td>Some tours sell only through one platform, for example a streaming app. The announcement will say so.</td></tr>
</tbody></table></div>

<h2 id="steps">Step by step</h2>
<ol>
<li><b>Find the sale times.</b> Note the date and time in Korea time (KST), which sale it is (fan-club presale or general) and the seller.</li>
<li><b>Make your account days before.</b> Use the name exactly as it is on your passport, and check that your card works on the site.</li>
<li><b>Fan-club presale:</b> for big groups, most seats go in a presale for paid fan-club members, so join the official fan club well before the sale if you are serious.</li>
<li><b>Sale time:</b> log in 10 minutes early and open the show page (bookmark it). You will usually join a waiting queue; don't refresh. Popular shows can sell out in under a minute.</li>
<li><b>Pay and save the confirmation.</b> Foreign Visa or Mastercard usually works on the global sites; payment options vary by show.</li>
</ol>

<h2 id="day">On the day</h2>
<ul>
<li>Most foreign-visitor tickets are collected at the venue box office with your <b>passport</b> and booking number. Some shows check ID again at the gate.</li>
<li>Arrive early: merchandise queues at big venues can take hours, and some venues have no bag storage.</li>
<li>Seoul's main arenas are KSPO Dome and Olympic Hall at Olympic Park (Line 5 or 9, Olympic Park Station), and Gocheok Sky Dome (Line 1, Guil Station).</li>
</ul>

<h2 id="resale">Resale and scams</h2>
<p>Korea has tightened its law on ticket touting. Since March 2024, reselling tickets bought with macro bots has been a crime, and amendments in force from August 28, 2026 widened the ban beyond bots, with penalties of up to 50 times the profit and rewards for people who report sellers. Agencies also cancel tickets they find being resold. In practice: tickets bought from strangers on social media are often cancelled or fake, and you may be refused at the door because the name does not match your ID. Only buy through the official seller or its official resale or transfer system, if the show has one.</p>

<h2 id="other">No ticket? Other ways to see K-pop</h2>
<ul>
<li>Weekly music shows (recorded TV broadcasts) sometimes let foreign fans in through fan-club or tour-agency programmes.</li>
<li>Free and cheap showcases and street events, such as the Sinchon K-pop show for rising groups.</li>
<li>K-pop dance classes, where you learn one routine in an afternoon. <a href="activities.html">Activities</a></li>
<li>Agency buildings, cafés and pop-up stores in Seongsu and Hongdae. <a href="seoul-neighborhoods.html">Seoul neighbourhoods</a></li>
</ul>
<p>See also: <a href="whats-on.html">What's on</a> · <a href="interests.html">Interests</a> · <a href="money-in-korea.html">Money in Korea</a></p>
</section>
"""
KPOP_TIX_FAQ = [
  ("Can foreigners buy K-pop concert tickets in Korea?", "Yes. NOL World, YES24 Ticket, Melon Ticket Global and Ticketlink all sell to foreign visitors in English, with sign-up by email and payment by foreign card. Check which of them sells your show."),
  ("How much are K-pop concert tickets in Korea?", "Most arena concerts cost around ₩120,000–160,000, and the price is often the same for most seat areas."),
  ("Do I need a Korean phone number?", "Not for NOL World's global site, which uses email sign-up. Some other sites or shows may ask for one; the global versions are built to avoid it."),
  ("Is it safe to buy resale tickets?", "No. Reselling above face value is illegal in Korea, the penalties were widened in August 2026, and agencies cancel tickets they find being resold. You may also be refused entry if the name doesn't match your passport."),
]
KPOP_TIX_SRC = [("Korea JoongAng Daily: How to buy K-pop concert tickets for Korea", "https://www.koreajoongangdaily.com/entertainment/how-to-buy-k-pop-concert-tickets-for-korea/12436741"),
  ("Ministry of Culture, Sports and Tourism: amended Performance Act on ticket touting (Korean)", "https://www.mcst.go.kr/site/s_notice/press/pressView.jsp?pSeq=20924"),
  ("Law Times: 2026 amendments to the Performance Act (Korean)", "https://www.lawtimes.co.kr/news/articleView.html?idxno=226977")]
PAGES.insert([p["slug"] for p in PAGES].index("activities")+1, {"slug": "kpop-concert-tickets",
  "title": "How to Get K-pop Concert Tickets in Korea (2026–27): Sites, Presales, Pickup | K-Travel Kit",
  "desc": "Buy K-pop concert tickets in Korea as a foreigner: NOL World, YES24, Melon and Ticketlink compared, fan-club presales, passport pickup, and Korea's 2026 anti-scalping law.",
  "body": KPOP_TIX, "faq": KPOP_TIX_FAQ, "sources": KPOP_TIX_SRC})

# ── Ice fishing festivals (added 2026-12-16) ──
ICEFEST = head("Korea's winter ice festivals 2027: Hwacheon, Pyeongchang and Cheorwon", "Fish for trout through the ice, grill your catch, then walk a frozen river gorge. How the three big Gangwon festivals compare and how to get there from Seoul.") + facts(
    ("Pyeongchang Trout", "Jan 1 – 31, 2027", "opens first"),
    ("Hwacheon Sancheoneo", "Jan 9 – 31, 2027", "biggest; zone for foreigners"),
    ("Cheorwon ice trekking", "mid-Jan – mid-Feb", "a walk, not fishing"),
    ("Hours", "About 09:00–17:00", "tickets stop an hour earlier")) + _toc([("compare","Which one"),("hwacheon","Hwacheon"),("pyeongchang","Pyeongchang"),("cheorwon","Cheorwon"),("go","Getting there"),("tips","What to bring")]) + """
<section class="body">
<h2 id="compare">Which festival?</h2>
<div class="scroll"><table><thead><tr><th></th><th>Hwacheon Sancheoneo</th><th>Pyeongchang Trout</th><th>Cheorwon Hantan River</th></tr></thead><tbody>
<tr><td>2027 dates</td><td>Jan 9 – 31</td><td>Jan 1 – 31</td><td>Mid-January to mid-February (check)</td></tr>
<tr><td>What you do</td><td>Ice fishing, catching fish by hand, sledding, a huge indoor ice-sculpture hall</td><td>Ice fishing, heated tent fishing, catching fish by hand, sledding</td><td>Walk on the frozen river between basalt cliffs and waterfalls</td></tr>
<tr><td>For foreign visitors</td><td>A separate fishing area and rest area for foreigners; a Muslim prayer room on site in 2026</td><td>Tent fishing can be booked online in advance</td><td>Easy to do on your own; no gear needed</td></tr>
<tr><td>Price guide</td><td>2027 fees not yet final; the county plans to raise the adult fishing fee from ₩15,000 to around ₩25,000</td><td>Last year ice fishing was ₩25,000 (children ₩20,000); children under school age free</td><td>About ₩10,000 last year, half returned as a local voucher</td></tr>
<tr><td>From Seoul</td><td>About 2 hours</td><td>About 2.5 hours (Jinbu, near KTX Jinbu Station)</td><td>About 1.5–2 hours</td></tr>
</tbody></table></div>
<p>Pick <b>Hwacheon</b> for the full festival experience, <b>Pyeongchang</b> if you are there over New Year or want a heated tent, and <b>Cheorwon</b> if you'd rather walk than fish.</p>

<h2 id="hwacheon">Hwacheon Sancheoneo Ice Festival</h2>
<p>Korea's largest winter festival, held on the frozen Hwacheon stream in Gangwon-do. You drop a line through a hole in the ice for mountain trout (<i>sancheoneo</i>), then take your catch to the grilling stalls nearby. Children and adults can also wade in to catch fish by hand, and there is a long sledding run across the stream. Fishing runs from about 09:00 to 18:00, with night fishing until 21:00 on some days. Part of the fishing fee comes back as local vouchers you can spend in town. Foreign visitors get their own fishing area, which is usually less crowded than the main field.</p>

<h2 id="pyeongchang">Pyeongchang Trout Festival</h2>
<p>Held on the Odaecheon stream in Jinbu, in the same county as the 2018 Winter Olympics. It has open-ice fishing, heated tent fishing, catching trout by hand, and snow and ice play areas. Tent fishing sells out, so book it online; bookings for 2027 opened on December 15. Everything else is sold at the ticket office on the day (09:00–17:00, last tickets 16:00). Jinbu is a KTX stop on the Seoul–Gangneung line, so you can combine it with a ski day or Gangneung. See <a href="ski-korea.html">ski resorts</a>.</p>

<h2 id="cheorwon">Cheorwon Hantan River Ice Trekking</h2>
<p>Not a fishing festival: you walk a marked route on the frozen Hantan River, past basalt columns and the Jiktang waterfall, in a UNESCO Global Geopark near the border. The route is split into two sections of about 4 km and 3.5 km. Visit Korea lists 2027 dates of January 16 – February 14, but in 2026 the festival ran for only nine days, so check the organiser (Cheorwon Culture Foundation) before you go.</p>

<h2 id="go">Getting there from Seoul</h2>
<ul>
<li><b>Day tours</b> are the easiest option: hotel or subway pickup, transport, and often the fishing ticket and gear included. <a href="tours.html">Compare tours</a></li>
<li><b>Hwacheon by bus:</b> intercity buses run from Dong Seoul Bus Terminal to Hwacheon; the festival site is a short walk from the terminal.</li>
<li><b>Pyeongchang by KTX:</b> Seoul or Cheongnyangni to Jinbu (Odaesan) Station, then a short taxi ride.</li>
<li><b>Cheorwon by bus:</b> buses run from Dong Seoul to Cheorwon (Dongsong); festival shuttles connect to the trail.</li>
</ul>

<h2 id="tips">What to bring</h2>
<ul>
<li>Waterproof boots or shoe covers, thick socks and gloves. You sit or stand on ice for hours, so the cold comes up from below. Hand warmers help. See <a href="what-to-wear.html">what to wear in winter</a>.</li>
<li>Cash or a T-money card for food stalls, and your passport for any foreigner discount.</li>
<li>Fishing gear is sold or rented on site; you don't need your own.</li>
<li>Festivals can close sections or change dates if the ice is too thin. Check the official notice 1–3 days before you go.</li>
</ul>
<p>See also: <a href="whats-on.html">What's on</a> · <a href="winter.html">Korea in winter</a> · <a href="activities.html">Activities</a></p>
</section>
"""
ICEFEST_FAQ = [
  ("When is the Hwacheon ice festival in 2027?", "January 9 to 31, 2027, in Hwacheon, Gangwon-do. 2027 prices and programmes are still being finalised."),
  ("When is the Pyeongchang Trout Festival 2027?", "January 1 to 31, 2027, on the Odaecheon stream in Jinbu, Pyeongchang."),
  ("Can foreigners do ice fishing in Korea?", "Yes. The Hwacheon festival has a separate fishing area for foreign visitors, gear is sold or rented on site, and many day tours from Seoul include transport and tickets."),
  ("Is ice fishing in Korea safe?", "The festivals check the ice thickness every day and close areas if it is too thin. Stay inside the marked zones and follow staff instructions."),
]
ICEFEST_SRC = [("Visit Korea: Hwacheon Sancheoneo Ice Festival", "https://english.visitkorea.or.kr/enu/ATR/SI_EN_3_2_1.jsp?cid=507599"),
  ("Segye Ilbo: Pyeongchang Trout Festival 2027 dates (Korean)", "https://www.segye.com/newsView/20261128503335"),
  ("MTN: Hwacheon festival fee change and foreign-visitor facilities (Korean)", "https://news.mtn.co.kr/article/2026120115002941138"),
  ("Visit Korea: Cheorwon Hantan River Ice Trekking (Korean)", "https://korean.visitkorea.or.kr/kfes/detail/fstvlDetail.do?cmsCntntsId=1882134")]
PAGES.insert([p["slug"] for p in PAGES].index("activities")+1, {"slug": "ice-fishing-festivals",
  "title": "Korea Ice Fishing Festivals 2027: Hwacheon, Pyeongchang Trout & Cheorwon | K-Travel Kit",
  "desc": "Hwacheon Sancheoneo (Jan 9–31, 2027), Pyeongchang Trout (Jan 1–31) and Cheorwon ice trekking compared: what you do, prices, foreigner zones and how to get there from Seoul.",
  "body": ICEFEST, "faq": ICEFEST_FAQ, "sources": ICEFEST_SRC})

# ── Getting around Korea (added 2026-12-17) ──
TRANSPORT = head("Getting around Korea: subway, buses, taxis and trains", "How to pay, what a ride costs, which apps to use and how to travel between cities, all on one page.") + facts(
    ("Subway ride", "₩1,550", "basic fare on a transit card"),
    ("Seoul city bus", "₩1,500", "free transfers to the subway"),
    ("Taxi base fare", "₩4,800", "daytime, standard taxi in Seoul"),
    ("Unlimited pass", "₩5,000 a day", "Climate Card, Seoul only")) + _toc([("pay","How to pay"),("city","Subway and buses"),("taxi","Taxis"),("intercity","Between cities"),("apps","Apps"),("rules","Rules to know")]) + """
<section class="body">
<h2 id="pay">How to pay</h2>
<div class="scroll"><table><thead><tr><th>Option</th><th>What it is</th><th>Best for</th></tr></thead><tbody>
<tr><td><b>T-money card</b> (or WOWPASS, which has T-money built in)</td><td>A stored-value card sold at convenience stores and station machines. Tap in and out; transfers between bus and subway are discounted automatically.</td><td>Everyone. It works on subways and buses across Korea, and in most taxis.</td></tr>
<tr><td><b>Climate Card short-term pass</b></td><td>Unlimited Seoul subway and Seoul city buses for 1, 2, 3, 5 or 7 days (₩5,000 to ₩20,000). Since October 2026 you can also ride it into Incheon Airport.</td><td>Busy sightseeing days in Seoul (about 4 or more rides a day).</td></tr>
<tr><td><b>Single-journey ticket</b></td><td>A paper-free card from station machines, with a ₩500 deposit you get back at the end.</td><td>One or two rides only.</td></tr>
</tbody></table></div>
<p>Since March 2026, the newer ticket machines at Seoul subway Lines 1–8 accept foreign Visa and Mastercard for Climate Cards and single tickets. Topping up T-money is still mostly cash. Paying for city buses and the subway directly with a foreign contactless card is planned but not here yet. Compare all passes on our <a href="korea-passes.html">passes page</a>.</p>

<h2 id="city">Subway and buses</h2>
<ul>
<li><b>Subway:</b> lines are numbered and colour-coded, with station announcements and signs in English. Trains run from about 05:30 to around midnight.</li>
<li><b>Fares</b> go by distance: ₩1,550 for the first 10 km on a card, then a little more for longer trips.</li>
<li><b>Buses:</b> blue buses run long trunk routes, green ones are local, red ones go to the suburbs. Board at the front, and tap your card again when you get off; without that second tap you lose the transfer discount.</li>
<li><b>Night buses</b> (route numbers starting with N) run after the subway stops.</li>
<li><b>Busan, Daegu, Gwangju and Daejeon</b> have their own subways; the same T-money card works there.</li>
</ul>

<h2 id="taxi">Taxis</h2>
<ul>
<li>Seoul's standard (orange, silver or white) taxis start at <b>₩4,800</b> for the first 1.6 km in the daytime.</li>
<li><b>Night surcharge:</b> +20% from 22:00 to 23:00 and from 02:00 to 04:00, +40% from 23:00 to 02:00.</li>
<li>Black "deluxe" taxis cost more. App taxis (Kakao T Black, Uber Black) use their own pricing, which can rise at busy times.</li>
<li>Pay by card or T-money in the car. Most drivers don't speak much English, so show the destination in Korean on your map app.</li>
<li>In December, finding a taxi late on Thursday and Friday nights is hard. The city adds extra taxis and temporary taxi ranks; see <a href="whats-on.html">What's on</a>.</li>
</ul>

<h2 id="intercity">Between cities</h2>
<div class="scroll"><table><thead><tr><th>Route</th><th>Fastest</th><th>Cheapest</th></tr></thead><tbody>
<tr><td>Seoul ↔ Busan</td><td>KTX, about 2.5 hours</td><td>Express bus, about 4–4.5 hours</td></tr>
<tr><td>Seoul ↔ Gangneung (east coast, ski resorts)</td><td>KTX, about 2 hours</td><td>Express bus</td></tr>
<tr><td>Seoul ↔ Jeju</td><td>Domestic flight, about 1 hour</td><td>Early-morning or weekday flights</td></tr>
<tr><td>Seoul ↔ Gyeongju</td><td>KTX to Singyeongju, about 2 hours</td><td>Express bus</td></tr>
</tbody></table></div>
<p>Book KTX in the Korail+ app or on the Korail English website (from two months ahead). Express buses leave from Seoul Express Bus Terminal and Dong Seoul; book in the app or buy at the terminal. See <a href="before-you-go.html">before you go</a> for train booking, and <a href="busan.html">Busan</a>, <a href="jeju.html">Jeju</a> for getting there.</p>

<h2 id="apps">Apps to install</h2>
<ul>
<li><b>Naver Map</b> or <b>Kakao Map</b> for directions. Both have English and show subway exits, bus numbers and walking routes. Google Maps doesn't give full walking or driving directions in Korea.</li>
<li><b>Kakao T</b> for taxis. Uber also works in Seoul through its local partner.</li>
<li><b>Korail+</b> for KTX and other trains.</li>
<li><b>Subway Korea</b> or a similar subway map app for offline route planning.</li>
</ul>

<h2 id="rules">Rules to know</h2>
<ul>
<li><b>Tap out on the subway.</b> Since March 2026, if you leave the subway without tapping your card, you pay an extra base fare on your next ride.</li>
<li>Pink seats on the subway are for pregnant passengers, and seats at the ends of each carriage are for older and disabled passengers. Leave them free.</li>
<li>Don't eat or talk loudly on phone calls on the subway.</li>
<li>Large suitcases are fine on the subway outside rush hour (about 08:00–09:00 and 18:00–19:00).</li>
<li>From Incheon Airport, see our <a href="incheon-airport-to-seoul.html">airport to Seoul guide</a>.</li>
</ul>
</section>
"""
TRANSPORT_FAQ = [
  ("How much is the subway in Seoul?", "₩1,550 for the first 10 km when you pay with a transit card such as T-money, with small extra charges for longer trips. Transfers to Seoul buses are discounted."),
  ("Is the Climate Card worth it for tourists?", "If you take about four or more subway or bus rides a day in Seoul, yes. It costs ₩5,000 for one day up to ₩20,000 for seven days. It doesn't cover the Shinbundang Line, GTX, airport buses or trips outside Seoul."),
  ("Can I pay for the Seoul subway with a foreign credit card?", "Since March 2026 you can buy Climate Cards and single tickets with foreign Visa or Mastercard at the newer machines on Lines 1–8. Tapping a foreign card directly at the gate is not available yet."),
  ("How much is a taxi in Seoul?", "A standard taxi starts at ₩4,800 for the first 1.6 km in the daytime. At night the fare is 20% higher (22:00–23:00 and 02:00–04:00) or 40% higher (23:00–02:00)."),
]
TRANSPORT_SRC = [("Seoul Metropolitan Government: Climate Card short-term pass (Korean)", "https://news.seoul.go.kr/traffic/archives/510651"),
  ("Seoul Metropolitan Government: foreign cards at ticket machines (Korean)", "https://news.seoul.go.kr/traffic/?p=516544"),
  ("Seoul Metropolitan Government: taxi fares (Korean)", "https://news.seoul.go.kr/traffic/archives/1659"),
  ("Seoul Metropolitan Government: subway and bus fares (Korean)", "https://news.seoul.go.kr/traffic/traffic_price"),
  ("Seoul Metro: tap-out penalty from March 7, 2026 (Korean)", "https://mediahub.seoul.go.kr/archives/2017343")]
PAGES.insert([p["slug"] for p in PAGES].index("plan-a-trip")+1, {"slug": "getting-around-korea",
  "title": "Getting Around Korea 2026–27: Subway, Bus, Taxi Fares, KTX & Apps | K-Travel Kit",
  "desc": "How to get around Korea: T-money vs the Climate Card, subway and bus fares, Seoul taxi prices and night surcharges, KTX and express buses, and the apps to install.",
  "body": TRANSPORT, "faq": TRANSPORT_FAQ, "sources": TRANSPORT_SRC})

# ── Korean etiquette (added 2026-12-18) ──
ETIQ = head("Korean etiquette for visitors: what matters and what doesn't", "Nobody expects you to know every custom. These are the few habits that make the biggest difference: at the table, on the subway, at temples and when you pay.") + facts(
    ("Tipping", "Not expected", "the price shown is what you pay"),
    ("Shoes", "Off on raised floors", "homes, temples, some restaurants"),
    ("Hands", "Use two", "when giving or taking something"),
    ("Subway", "Keep it quiet", "and leave priority seats free")) + _toc([("table","At the table"),("drinks","Drinking"),("public","In public"),("temples","Temples and palaces"),("pay","Paying and tipping"),("words","Useful words")]) + """
<section class="body">
<h2 id="table">At the table</h2>
<ul>
<li><b>Wait for the oldest person</b> to start eating when you're with Korean hosts.</li>
<li><b>Don't stand your chopsticks upright in rice.</b> It looks like the incense at a memorial rite. Rest them on the table or the holder.</li>
<li>Side dishes (<i>banchan</i>) are shared and refills are usually free. Ask before taking the last of something.</li>
<li>Don't lift your rice bowl to your mouth the way you might in Japan; use a spoon for rice and soup.</li>
<li>At barbecue restaurants the staff often cut and cook the meat for you. Let them.</li>
<li>Many restaurants with low tables ask you to take your shoes off. Look for a shoe rack or a step up.</li>
</ul>

<h2 id="drinks">Drinking</h2>
<ul>
<li>Don't pour your own glass. Pour for others, and someone will fill yours.</li>
<li>When an older person pours for you, hold your glass with two hands. When you pour for them, hold the bottle with your right hand and touch your right forearm or chest with your left.</li>
<li>Younger people often turn their head slightly away from an older person when they drink. You aren't expected to, but it is noticed kindly.</li>
<li>Saying no is fine. Leave your glass full and nobody will keep topping it up.</li>
</ul>

<h2 id="public">In public</h2>
<ul>
<li><b>Two hands</b> (or your right hand with the left touching your wrist) when you hand over cash, a card or a gift, and when you receive something.</li>
<li>A small nod or bow when you say hello or thank you goes a long way.</li>
<li>On the subway and buses, keep your voice down, don't take phone calls loudly, and leave the priority seats (and pink seats for pregnant women) empty even when the train is full.</li>
<li>Stand on the right on escalators in most places, but many stations now ask everyone to stand still on both sides.</li>
<li>Bukchon Hanok Village and other lived-in neighbourhoods have visiting hours in some lanes. Keep quiet and don't photograph people's doors and windows.</li>
<li>Smoking on the street is restricted in many areas; use the marked smoking booths.</li>
<li>Bins are rare. Carry your rubbish and sort it where you find bins: general waste, recycling and food waste go separately.</li>
<li>Writing someone's name in red ink is traditionally associated with the dead. Use black or blue.</li>
</ul>

<h2 id="temples">Temples and palaces</h2>
<ul>
<li>Take your shoes off before entering a temple hall, and step over the raised threshold rather than on it.</li>
<li>Don't walk through the main central door of a hall; use the side doors.</li>
<li>Ask before photographing monks or people praying, and don't photograph inside halls where signs say no.</li>
<li>Dress modestly: shoulders and knees covered is safest at temples. Palaces have no dress code, and for now you get in free if you wear hanbok. See <a href="seoul-palaces.html">Seoul palaces</a>.</li>
</ul>

<h2 id="pay">Paying and tipping</h2>
<ul>
<li><b>No tipping</b>, anywhere: restaurants, taxis, hotels, hair salons or spas. If you leave cash on the table, staff may run after you to return it.</li>
<li>In most restaurants you pay at the counter on the way out, not at the table.</li>
<li>If Korean friends or hosts treat you, don't fight over the bill. Thank them and offer to pay next time, or buy the coffee afterwards.</li>
<li>Splitting the bill is normal among friends; many places will split it by card if you ask.</li>
</ul>

<h2 id="words">Useful words</h2>
<div class="scroll"><table><thead><tr><th>English</th><th>Korean</th><th>Say it</th></tr></thead><tbody>
<tr><td>Hello</td><td>안녕하세요</td><td>an-nyeong-ha-se-yo</td></tr>
<tr><td>Thank you</td><td>감사합니다</td><td>gam-sa-ham-ni-da</td></tr>
<tr><td>Excuse me / sorry</td><td>죄송합니다</td><td>joe-song-ham-ni-da</td></tr>
<tr><td>Excuse me (to call staff)</td><td>저기요</td><td>jeo-gi-yo</td></tr>
<tr><td>It's delicious</td><td>맛있어요</td><td>ma-si-sseo-yo</td></tr>
<tr><td>The bill, please</td><td>계산해 주세요</td><td>gye-san-hae ju-se-yo</td></tr>
</tbody></table></div>
<p>See also: <a href="tips.html">local tips</a> · <a href="kfood.html">Korean food guide</a> · <a href="getting-around-korea.html">getting around</a></p>
</section>
"""
ETIQ_FAQ = [
  ("Do you tip in Korea?", "No. Tipping is not part of Korean culture, in restaurants, taxis, hotels or salons. The price on the menu or meter is what you pay."),
  ("Do I need to take my shoes off in Korea?", "In homes, temple halls, many guesthouses and restaurants with floor seating, yes. Look for a shoe rack or a raised floor at the entrance."),
  ("What is rude in Korea?", "Standing chopsticks upright in rice, pouring your own drink when others are around, taking phone calls loudly on the subway and sitting in priority seats are the things visitors most often get wrong."),
  ("Should I bow in Korea?", "A small nod or slight bow when greeting or thanking someone is polite and appreciated. A handshake is also fine, often with your left hand touching your right forearm."),
]
ETIQ_SRC = [("Embassy of Korea: Korean etiquette and manners", "https://overseas.mofa.go.kr/no-en/brd/m_21237/view.do?seq=111"),
  ("Visit Korea (Korea Tourism Organization)", "https://english.visitkorea.or.kr/")]
PAGES.insert([p["slug"] for p in PAGES].index("getting-around-korea")+1, {"slug": "korean-etiquette",
  "title": "Korean Etiquette for Tourists: Table Manners, Tipping, Shoes & Temples | K-Travel Kit",
  "desc": "Korean etiquette for visitors: chopsticks, drinking with Koreans, two hands, subway manners, temple rules, why there is no tipping, and six useful Korean words.",
  "body": ETIQ, "faq": ETIQ_FAQ, "sources": ETIQ_SRC})

# ── Where to stay in Korea (added 2026-12-19) ──
STAY = head("Where to stay in Korea: hotels, hanok, guesthouses and rentals", "Which kind of stay suits your trip, what the rules on Airbnb-style rentals mean for you, and the best areas to base yourself in Seoul, Busan and Jeju.") + facts(
    ("Most choice", "Hotels", "from budget business hotels to five-star"),
    ("Most Korean", "Hanok stay", "sleep on the floor in a traditional house"),
    ("Cheapest", "Guesthouse or hostel", "dorms and small private rooms"),
    ("Rentals", "Registered only", "Airbnb lists registered homes only")) + _toc([("types","Types of stay"),("rentals","Airbnb and rentals"),("areas","Where to base yourself"),("tips","Booking tips")]) + """
<section class="body">
<h2 id="types">Types of stay</h2>
<div class="scroll"><table><thead><tr><th>Type</th><th>What it's like</th><th>Good for</th></tr></thead><tbody>
<tr><td><b>Hotel</b></td><td>International chains, Korean brands and many small "business hotels". Rooms in Seoul can be small but are usually spotless.</td><td>First trips, families, late arrivals</td></tr>
<tr><td><b>Hanok stay</b></td><td>A traditional wooden house around a courtyard. You sleep on a thick mattress (<i>yo</i>) on a heated floor; some have private bathrooms, some shared. Breakfast is often included.</td><td>One or two nights of something different; couples</td></tr>
<tr><td><b>Guesthouse or hostel</b></td><td>Dorm beds and small private rooms, a shared kitchen, staff who speak English. Mostly in Hongdae, Myeongdong and Jongno in Seoul.</td><td>Solo travellers, tight budgets</td></tr>
<tr><td><b>Temple stay</b></td><td>One or two nights at a Buddhist temple with meditation, early morning chanting and temple meals.</td><td>A quiet break; see <a href="activities.html">activities</a></td></tr>
<tr><td><b>Jjimjilbang</b></td><td>A 24-hour bathhouse with a heated sleeping hall. You sleep on mats with everyone else.</td><td>An emergency night or an early flight, not a whole trip; see <a href="massage-spa.html">spas</a></td></tr>
<tr><td><b>Pension or resort</b></td><td>Self-catering cottages in the countryside, at the beach or near ski resorts.</td><td>Groups and families outside the cities</td></tr>
</tbody></table></div>

<h2 id="rentals">Airbnb and other rentals</h2>
<ul>
<li>Since October 2025, Airbnb only lists homes in Korea that have a registered lodging licence. Unregistered places, including most studio flats in office buildings (<i>officetels</i>), were removed.</li>
<li>Many city homestays are registered as "urban homestays for foreign tourists". This licence is for foreign guests, so as a visitor you are exactly who they're for.</li>
<li>Check the listing shows a registration number, and book through the platform. If a host asks you to pay outside the app, don't.</li>
<li>Expect to take your shoes off indoors, sort your rubbish into separate bags, and keep noise down after 22:00 in apartment buildings.</li>
</ul>

<h2 id="areas">Where to base yourself</h2>
<div class="scroll"><table><thead><tr><th>City</th><th>Area</th><th>Why</th></tr></thead><tbody>
<tr><td rowspan="4"><b>Seoul</b></td><td>Myeongdong / City Hall</td><td>Central, airport buses, shopping and street food. The easiest first-time base.</td></tr>
<tr><td>Jongno / Insadong / Bukchon</td><td>Walk to the palaces; most hanok stays are here.</td></tr>
<tr><td>Hongdae</td><td>Nightlife, young crowd, direct AREX train to Incheon Airport. Good-value guesthouses.</td></tr>
<tr><td>Gangnam / Jamsil</td><td>Business hotels, clinics, Lotte World. Further from the palaces.</td></tr>
<tr><td rowspan="3"><b>Busan</b></td><td>Haeundae</td><td>Beachfront hotels and the coastal walks east of the city.</td></tr>
<tr><td>Seomyeon</td><td>Central transport hub, cheaper hotels, lots of food.</td></tr>
<tr><td>Nampo / Busan Station</td><td>Markets, Gamcheon Village, and the KTX on your doorstep.</td></tr>
<tr><td rowspan="2"><b>Jeju</b></td><td>Jeju City</td><td>Close to the airport, buses across the island, plenty of restaurants.</td></tr>
<tr><td>Seogwipo / Jungmun</td><td>The warmer south coast, waterfalls and resorts. Best with a rental car.</td></tr>
</tbody></table></div>
<p>More detail: <a href="seoul-neighborhoods.html">where to stay in Seoul, area by area</a> · <a href="busan.html">Busan</a> · <a href="jeju.html">Jeju</a></p>

<h2 id="tips">Booking tips</h2>
<ul>
<li>Book early for Christmas, New Year, Lunar New Year (Seollal, February 6–9, 2027) and Chuseok, when Koreans travel too.</li>
<li>Check-in is usually 15:00 and check-out 11:00. Most hotels hold luggage; see <a href="tips.html">luggage storage</a>.</li>
<li>Pick a place within about 5 minutes of a subway station; Seoul's hills make longer walks with luggage hard work.</li>
<li>Hanok and older guesthouses can have steep steps and shared bathrooms. Read the room details before you book.</li>
<li>You need the address of your first night's stay for the <a href="e-arrival-card.html">e-Arrival Card</a> and <a href="k-eta-2027.html">K-ETA</a>.</li>
</ul>
</section>
"""
STAY_FAQ = [
  ("Is Airbnb legal in Korea?", "Yes, for registered homes. Since October 2025 Airbnb only lists places in Korea with a lodging licence, and unregistered listings, including most officetel studios, were removed."),
  ("Where should I stay in Seoul for the first time?", "Myeongdong or the City Hall area: central, connected to the airport by bus, and close to shopping and the palaces. Hongdae suits nightlife and budget travellers."),
  ("What is a hanok stay?", "A night in a traditional Korean wooden house. You usually sleep on a thick mattress on a heated floor. Most are in Bukchon and Jongno in Seoul, Jeonju Hanok Village and Gyeongju."),
  ("Can I sleep in a jjimjilbang?", "Many 24-hour jjimjilbang let you sleep in a shared heated hall for the price of entry. It works for one night or an early flight, but it's noisy and offers no privacy."),
]
STAY_SRC = [("Airbnb Korea: registration required for all listings from Oct 16, 2025 (Korean)", "https://news.airbnb.com/ko/enforcement"),
  ("Visit Korea (Korea Tourism Organization)", "https://english.visitkorea.or.kr/")]
PAGES.insert([p["slug"] for p in PAGES].index("korean-etiquette")+1, {"slug": "where-to-stay-korea",
  "title": "Where to Stay in Korea: Hotels, Hanok Stays, Guesthouses & Airbnb Rules (2026–27) | K-Travel Kit",
  "desc": "Hotels, hanok stays, guesthouses, temple stays and jjimjilbang compared; what Korea's Airbnb registration rule means for visitors; and the best areas to stay in Seoul, Busan and Jeju.",
  "body": STAY, "faq": STAY_FAQ, "sources": STAY_SRC})

# ── Korea in January (added 2026-12-20) ──
JAN = head("Korea in January 2027: weather, what to wear and what's on", "The coldest month, and one of the best for snow, ice festivals and skiing. Here's what to expect and how to plan around Seollal, which falls in early February in 2027.") + facts(
    ("Seoul", "About −10 to 1°C", "dry, sunny, very cold nights"),
    ("Jeju / Busan", "Milder", "rarely below freezing by day"),
    ("Big events", "Ice festivals", "Hwacheon, Pyeongchang"),
    ("Watch out", "Seollal Feb 6–9", "book trains early")) + _toc([("weather","Weather"),("wear","What to wear"),("events","What's on"),("doing","Best things to do"),("plan","Planning tips")]) + """
<section class="body">
<h2 id="weather">Weather in January</h2>
<ul>
<li><b>Seoul and the north:</b> the coldest stretch of the year. Days hover around freezing and nights often drop to −10°C or below during cold snaps, with a biting wind along the Han River. Skies are usually clear and dry.</li>
<li><b>Gangwon-do</b> (ski resorts, ice festivals): colder still, with the most reliable snow in the country.</li>
<li><b>Busan:</b> cold but sunny; daytime temperatures usually stay above freezing.</li>
<li><b>Jeju:</b> the mildest, but windy and often grey. Hallasan's upper trails are snowy and need crampons. <a href="hallasan-winter-hike.html">Hallasan in winter</a></li>
<li>Snow in Seoul comes in short spells and rarely lasts long in the streets. Expect fine-dust (air pollution) days now and then; check the air quality before long outdoor plans.</li>
</ul>

<h2 id="wear">What to wear</h2>
<ul>
<li>A long padded coat (what most Koreans wear), thermal base layers, a hat, gloves and a scarf.</li>
<li>Waterproof shoes with good grip; pavements and temple steps can be icy.</li>
<li>Layers you can take off: shops, cafés and the subway are well heated.</li>
<li>Hand warmers from any convenience store. More in our <a href="what-to-wear.html">what to wear guide</a>.</li>
</ul>

<h2 id="events">What's on in January 2027</h2>
<div class="scroll"><table><thead><tr><th>Dates</th><th>Event</th><th>Where</th></tr></thead><tbody>
<tr><td class="num">Jan 1</td><td>New Year sunrise festivals and a public holiday (<a href="new-year-sunrise-korea.html">best spots</a>)</td><td>Achasan (Seoul), Jeongdongjin (Gangneung), Haeundae (Busan), Seongsan Ilchulbong (Jeju)</td></tr>
<tr><td class="num">Jan 1 – 31</td><td>Pyeongchang Trout Festival</td><td>Jinbu, Pyeongchang</td></tr>
<tr><td class="num">Jan 3</td><td>Hanbok Runway</td><td>Gwanghwamun Square</td></tr>
<tr><td class="num">Jan 9 – 31</td><td>Hwacheon Sancheoneo Ice Festival</td><td>Hwacheon, Gangwon-do</td></tr>
<tr><td class="num">until Jan 10</td><td>Gwanghwamun Christmas market and Seoul Light Gwanghwamun</td><td>Gwanghwamun Square</td></tr>
<tr><td class="num">until Jan 31</td><td>Seoul Lantern Festival and Seoul Light DDP</td><td>Cheonggyecheon, DDP</td></tr>
<tr><td class="num">until Feb 9</td><td>Seoul Plaza ice rink (₩1,000)</td><td>City Hall</td></tr>
<tr><td class="num">until Feb 13</td><td>Korea Grand Sale</td><td>Nationwide</td></tr>
</tbody></table></div>
<p>Full listings with prices and tips: <a href="whats-on.html">What's on</a> · <a href="ice-fishing-festivals.html">ice festivals compared</a></p>

<h2 id="doing">Best things to do in January</h2>
<ul>
<li><b>Ice fishing</b> at Hwacheon or Pyeongchang, as a day trip from Seoul. <a href="ice-fishing-festivals.html">How to go</a></li>
<li><b>Skiing and snowboarding</b> in Pyeongchang or on day trips from Seoul. <a href="ski-korea.html">Ski resorts</a></li>
<li><b>Palaces in the snow</b>: Gyeongbokgung and Changdeokgung look their best after a snowfall, and crowds are thin. <a href="seoul-palaces.html">Palace guide</a></li>
<li><b>Jjimjilbang and spas</b> to warm up after a cold day. <a href="massage-spa.html">How spas work</a></li>
<li><b>Winter food</b>: street-stall hotteok and fish cake soup, stews, and strawberry season in cafés and bakeries. <a href="kfood.html">Korean food</a></li>
</ul>

<h2 id="plan">Planning tips</h2>
<ul>
<li><b>Seollal (Lunar New Year) falls on February 6–9, 2027.</b> If your trip runs into early February, book KTX and express bus seats as soon as they go on sale; trains out of Seoul sell out. Many small restaurants and some markets close on Seollal Day itself, while palaces, museums and big shops mostly stay open.</li>
<li><b>Korean school holidays</b> run through January, so ski resorts and theme parks are busiest at weekends. Go midweek if you can.</li>
<li><b>Short days:</b> sunrise in Seoul is around 07:45 and sunset around 17:30 in early January, so start sightseeing early.</li>
<li><b>Hotels</b> are usually cheaper in mid-to-late January than at Christmas or New Year. <a href="where-to-stay-korea.html">Where to stay</a></li>
<li>Ice festivals depend on the ice. Check the organiser's notice 1–3 days before you go.</li>
</ul>
<p>See also: <a href="winter-train-trips.html">winter trips by train</a> · <a href="winter.html">Korea in winter</a> · <a href="getting-around-korea.html">getting around</a></p>
</section>
"""
JAN_FAQ = [
  ("Is January a good time to visit Korea?", "Yes, if you like winter. It is the coldest month, but it's the best time for ice festivals, skiing and snowy palaces, and hotels are often cheaper after New Year."),
  ("How cold is Seoul in January?", "Days are usually around freezing and nights often fall to −10°C or below during cold spells. Busan and Jeju are milder."),
  ("When is Seollal in 2027?", "Seollal (Lunar New Year) falls on February 6–9, 2027. Book trains and buses early if you'll be travelling then."),
  ("Does it snow in Seoul in January?", "Sometimes, in short spells. For reliable snow, head to Gangwon-do: the ski resorts around Pyeongchang and the mountains of Seoraksan."),
]
JAN_SRC = [("Seoul Metropolitan Government: 2026 Seoul Winter Festival programme (Korean)", "https://news.seoul.go.kr/culture/?p=535603"),
  ("Visit Korea: 11 Winter Festivals to Enjoy in Korea 2026–2027", "https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=1595020"),
  ("Korea Meteorological Administration: climate normals 1991–2020 (Korean)", "https://data.kma.go.kr/normals/info1.do")]
PAGES.insert([p["slug"] for p in PAGES].index("winter")+1, {"slug": "korea-in-january",
  "title": "Korea in January 2027: Weather, What to Wear & What's On | K-Travel Kit",
  "desc": "Korea in January 2027: Seoul, Busan and Jeju weather, what to wear, ice festivals (Hwacheon Jan 9–31, Pyeongchang Jan 1–31), skiing, and planning around Seollal on Feb 6–9.",
  "body": JAN, "faq": JAN_FAQ, "sources": JAN_SRC})

# ── Seoul itineraries (added 2026-12-21) ──
ITIN = head("Seoul itinerary: 3 days and 5 days", "Two ready-made plans that group sights by neighbourhood, so you spend your time seeing Seoul rather than riding the subway. Both work in winter, with indoor backups for the coldest days.") + facts(
    ("3 days", "Palaces, markets, Han River", "the essentials"),
    ("5 days", "+ a day trip and a free day", "DMZ, Nami Island or skiing"),
    ("Base", "Myeongdong or Jongno", "central for both plans"),
    ("Pass", "Climate Card", "₩10,000 for 3 days")) + _toc([("three","3 days"),("five","5 days"),("winter","Winter swaps"),("tips","Tips")]) + """
<section class="body">
<h2 id="three">Seoul in 3 days</h2>
<h3>Day 1: Palaces and old Seoul</h3>
<ul>
<li><b>Morning:</b> Gyeongbokgung Palace. Rent a hanbok nearby and, for now, you get in free. Catch the changing of the guard at the main gate. <a href="seoul-palaces.html">Palace guide</a></li>
<li><b>Lunch:</b> Tongin Market or the small restaurants of Seochon, west of the palace.</li>
<li><b>Afternoon:</b> walk through Bukchon Hanok Village (quietly; residents live there) to Insadong for tea shops and crafts.</li>
<li><b>Evening:</b> Gwangjang Market for bindaetteok and mayak gimbap, then the lights along Cheonggyecheon Stream.</li>
</ul>
<h3>Day 2: Markets, the tower and the river</h3>
<ul>
<li><b>Morning:</b> Changdeokgung Palace and its Secret Garden (guided tour only; book ahead).</li>
<li><b>Afternoon:</b> Myeongdong for skincare shopping and street food, then up Namsan by cable car or on foot. The N Seoul Tower observatory is closed for renovation from January to March 2027; the park and city views around it stay open, or swap in Seoul Sky in Jamsil.</li>
<li><b>Evening:</b> a Korean barbecue dinner, then the Han River: Yeouido or Banpo Bridge, where the fountain show runs in the warmer months.</li>
</ul>
<h3>Day 3: Seoul today</h3>
<ul>
<li><b>Morning:</b> Seongsu-dong for cafés, pop-up stores and Seoul Forest.</li>
<li><b>Afternoon:</b> Hongdae and Yeonnam-dong: street performers, vintage shops, the Gyeongui Line Forest Park.</li>
<li><b>Evening:</b> Hongdae's bars and clubs, or a jjimjilbang to finish the trip warm. <a href="massage-spa.html">Spas</a></li>
</ul>

<h2 id="five">Seoul in 5 days</h2>
<p>Do the 3-day plan above, then add:</p>
<h3>Day 4: A day trip</h3>
<ul>
<li><b>DMZ:</b> only on an organised tour; bring your passport. <a href="tours.html">Tours</a></li>
<li><b>Nami Island and Gapyeong:</b> about 1.5 hours away; easy to combine with the Garden of Morning Calm's winter lights.</li>
<li><b>Winter:</b> a ski resort or an ice festival instead. <a href="ski-korea.html">Skiing</a> · <a href="ice-fishing-festivals.html">Ice festivals</a></li>
</ul>
<h3>Day 5: Gangnam and Jamsil, or your own pick</h3>
<ul>
<li><b>Morning:</b> Bongeunsa Temple and the Starfield Library at COEX.</li>
<li><b>Afternoon:</b> Lotte World Tower's Seoul Sky observatory, or Lotte World if you're with kids.</li>
<li><b>Or:</b> a hair or skin appointment, a cooking class, or a second palace (Deoksugung is small and lovely). <a href="activities.html">Activities</a></li>
</ul>

<h2 id="winter">Winter swaps</h2>
<div class="scroll"><table><thead><tr><th>Too cold for…</th><th>Do this instead</th></tr></thead><tbody>
<tr><td>Bukchon and Seochon walks</td><td>The National Museum of Korea (free) or the National Folk Museum inside Gyeongbokgung</td></tr>
<tr><td>Namsan on foot</td><td>The cable car, or Lotte World Tower's observatory (N Seoul Tower's observatory is closed January–March 2027)</td></tr>
<tr><td>Han River at night</td><td>The Seoul Lantern Festival on Cheonggyecheon (until Jan 31) or a Han River cruise</td></tr>
<tr><td>Street-food crawls</td><td>Covered markets: Gwangjang, Mangwon, Namdaemun</td></tr>
</tbody></table></div>
<p>More indoor ideas: <a href="seoul-indoor-winter.html">Seoul on a cold day</a>. Seasonal events: <a href="whats-on.html">What's on</a> · <a href="korea-in-january.html">Korea in January</a></p>

<h2 id="tips">Tips</h2>
<ul>
<li><b>Closing days:</b> Gyeongbokgung closes on Tuesdays; Changdeokgung, Changgyeonggung and Deoksugung close on Mondays. Swap days around if needed.</li>
<li>Get a <b>Climate Card</b> or T-money card on day 1. <a href="getting-around-korea.html">Getting around</a></li>
<li>Stay central so every day starts close by. <a href="where-to-stay-korea.html">Where to stay</a></li>
<li>Book the Secret Garden tour, popular restaurants and any day tour a few days ahead.</li>
<li>Going on to Busan? Take the KTX (about 2.5 hours) on day 4 or 5. <a href="busan.html">Busan guide</a></li>
</ul>
</section>
"""
ITIN_FAQ = [
  ("Is 3 days enough for Seoul?", "Enough for the highlights: two or three palaces, the main markets, N Seoul Tower, the Han River and a couple of neighbourhoods. Five days lets you add a day trip and slow down."),
  ("What should I not miss in Seoul?", "Gyeongbokgung Palace, Bukchon Hanok Village, Gwangjang Market, N Seoul Tower and an evening by the Han River are the classics most first-time visitors are glad they saw."),
  ("Which palace is closed on which day?", "Gyeongbokgung closes on Tuesdays. Changdeokgung, Changgyeonggung and Deoksugung close on Mondays."),
  ("Can I visit the DMZ on my own?", "No. The Joint Security Area and most DMZ sites can only be visited on an organised tour, and you need your passport."),
]
ITIN_SRC = [("Visit Korea: suggested itineraries", "https://english.visitkorea.or.kr/"),
  ("Cultural Heritage Administration: Royal Palaces and Tombs (opening days)", "https://royal.khs.go.kr/")]
PAGES.insert([p["slug"] for p in PAGES].index("seoul")+1, {"slug": "seoul-itinerary",
  "title": "Seoul Itinerary: 3 Days and 5 Days (with Winter Swaps) | K-Travel Kit",
  "desc": "A 3-day and a 5-day Seoul itinerary grouped by neighbourhood: palaces, Bukchon, markets, N Seoul Tower, Seongsu, Hongdae, a DMZ or ski day trip, and indoor swaps for cold days.",
  "body": ITIN, "faq": ITIN_FAQ, "sources": ITIN_SRC})

# ── Muslim-friendly Korea (added 2026-12-22) ──
MUSLIM = head("Muslim-friendly travel in Korea: halal food, mosques and prayer rooms", "Korea is not a Muslim country, but halal food and places to pray are easier to find than many visitors expect, if you know what the restaurant labels mean and where to look.") + facts(
    ("Main mosque", "Seoul Central Mosque", "Itaewon, since 1976"),
    ("Halal certifier", "Korea Muslim Federation", "the KMF logo is the one to trust"),
    ("Restaurant labels", "4 levels", "from certified to pork-free"),
    ("Prayer rooms", "Airport, malls, sights", "look for the sign")) + _toc([("labels","Restaurant labels"),("where","Where to eat"),("pray","Mosques and prayer rooms"),("tips","Food tips"),("ramadan","Ramadan 2027")]) + """
<section class="body">
<h2 id="labels">What the restaurant labels mean</h2>
<p>The Korea Tourism Organization (KTO) sorts Muslim-friendly restaurants into four levels. They are not the same, so check which one a place has before you sit down.</p>
<div class="scroll"><table><thead><tr><th>Level</th><th>What it means</th></tr></thead><tbody>
<tr><td><b>Halal certified</b></td><td>Certified by an accredited body, usually the Korea Muslim Federation (KMF). The safest choice.</td></tr>
<tr><td><b>Self-certified</b></td><td>All food is halal, vouched for by the Muslim owner rather than an agency. Many long-running places in Itaewon are in this group.</td></tr>
<tr><td><b>Muslim-friendly</b></td><td>Some halal dishes on the menu, but not all, and alcohol may be served.</td></tr>
<tr><td><b>Pork-free</b></td><td>No pork, but the other meat is not necessarily halal.</td></tr>
</tbody></table></div>
<p>Lists of these restaurants are not always kept up to date, so if certification matters to you, look for the KMF certificate on the wall or ask.</p>

<h2 id="where">Where to eat</h2>
<ul>
<li><b>Itaewon</b> (Seoul): the street leading up to the Seoul Central Mosque has the biggest cluster of halal restaurants, butchers and grocery shops in the country, including halal Korean food such as bulgogi and fried chicken.</li>
<li><b>Myeongdong, Dongdaemun and Gangnam</b>: a growing number of halal and Muslim-friendly restaurants aimed at visitors.</li>
<li><b>Busan and Jeju</b>: fewer options, mostly near the Busan mosque (Geumjeong-gu) and in tourist areas. Plan meals ahead.</li>
<li><b>Temple food and vegan restaurants</b>: no meat or alcohol at all, and a good way to eat Korean food safely anywhere.</li>
<li>Seafood restaurants are another fallback, but check what the broth is made from.</li>
</ul>

<h2 id="pray">Mosques and prayer rooms</h2>
<ul>
<li><b>Seoul Central Mosque</b>, Itaewon (39 Usadan-ro 10-gil, Yongsan-gu): Korea's main mosque, opened in 1976. Friday prayers draw a large crowd. Itaewon Station (Line 6), Exit 3, then about 10 minutes uphill. Visitors are welcome outside prayer times; dress modestly.</li>
<li>Other cities, including <b>Busan, Incheon, Daegu and Gwangju</b>, have smaller mosques.</li>
<li><b>Incheon Airport</b> has prayer rooms in both terminals, open 24 hours. Follow the "Prayer Room" signs or ask an information desk.</li>
<li><b>Prayer rooms at tourist sites:</b> KTO encourages local governments and attractions to provide space for prayer, and has given prayer mats and qibla compasses to hotels with prayer rooms. You'll find them at places such as COEX, Nami Island and some ski resorts and festivals; the Hwacheon ice festival had one in 2026. <a href="ice-fishing-festivals.html">Ice festivals</a></li>
<li>Hotels near Itaewon often have prayer mats and a qibla direction on request. <a href="where-to-stay-korea.html">Where to stay</a></li>
</ul>

<h2 id="tips">Food tips</h2>
<ul>
<li>Many Korean soups and stews are made with pork or beef bone broth, even when the main ingredient is vegetables or tofu. Ask: <b>"Dwaeji-gogi deureo-gayo?"</b> (Does it have pork?)</li>
<li>Kimchi itself has no meat, but kimchi stew (<i>kimchi-jjigae</i>) usually contains pork.</li>
<li>Convenience-store snacks: check labels for pork (돼지고기), lard (돈지) and gelatin (젤라틴).</li>
<li>Cooking wine and alcohol are common in marinades and sauces.</li>
<li>Many halal restaurants in Itaewon close for Friday prayers or keep short hours; check before you go.</li>
</ul>

<h2 id="ramadan">Ramadan 2027</h2>
<p>Ramadan is expected to begin around February 8, 2027 and end around March 9, depending on the moon sighting. It overlaps with Seollal (Lunar New Year, February 6–9), when some restaurants close. Restaurants in Itaewon usually open for iftar; ask the Seoul Central Mosque about community iftar meals.</p>
<p>See also: <a href="kfood.html">Korean food guide</a> · <a href="korean-etiquette.html">etiquette</a> · <a href="seoul-itinerary.html">Seoul itinerary</a></p>
</section>
"""
MUSLIM_FAQ = [
  ("Is Korea Muslim-friendly?", "Increasingly so. Seoul has a central mosque in Itaewon, halal restaurants in several tourist areas, and prayer rooms at Incheon Airport and some malls and attractions. Outside Seoul, options are fewer, so plan meals ahead."),
  ("How do I find halal food in Seoul?", "Itaewon, around the Seoul Central Mosque, has the most halal restaurants. Look for the Korea Muslim Federation (KMF) certificate for full certification; 'Muslim-friendly' and 'pork-free' places are not fully halal."),
  ("Are there prayer rooms at Incheon Airport?", "Yes. Both terminals have prayer rooms open 24 hours; follow the 'Prayer Room' signs or ask an information desk."),
  ("Is Korean food halal?", "Not by default. Many dishes use pork or pork broth, and alcohol is common in sauces. Temple food, vegan restaurants and certified halal Korean restaurants are safe options."),
]
MUSLIM_SRC = [("Visit Korea: Muslim-friendly travel (restaurant categories and prayer rooms)", "https://english.visitkorea.or.kr/svc/thingsToDo/subMuslimFriendly.do"),
  ("Incheon tourism: mosques and Muslim-friendly services", "https://eng-itour.incheon.go.kr/cmn/board/BBSMSTR_000000000080/3034bbsDetail.do"),
  ("Korea Muslim Federation", "http://www.koreaislam.org/")]
PAGES.insert([p["slug"] for p in PAGES].index("korean-etiquette")+1, {"slug": "muslim-friendly-korea",
  "title": "Muslim-Friendly Korea: Halal Food, Seoul Central Mosque & Prayer Rooms (2026–27) | K-Travel Kit",
  "desc": "Halal travel in Korea: KTO's four restaurant labels explained, where to eat halal in Seoul, Busan and Jeju, Seoul Central Mosque, airport prayer rooms, food tips and Ramadan 2027.",
  "body": MUSLIM, "faq": MUSLIM_FAQ, "sources": MUSLIM_SRC})

# ── New Year sunrise (added 2026-12-23) ──
SUNRISE = head("Where to watch the first sunrise of 2027 in Korea", "Watching the first sunrise of the year (haedoji) is a Korean New Year tradition. Here are the best spots in Seoul and on the coast, the sunrise times for January 1, 2027, and how to get there.") + facts(
    ("Seoul", "07:47", "sunrise on Jan 1, 2027"),
    ("Busan / Ulsan", "07:31–07:32", "earliest on the mainland"),
    ("Gangneung / Jeju", "07:38–07:40", "east coast and island"),
    ("Arrive", "30–40 min early", "best spots fill up")) + _toc([("times","Sunrise times"),("seoul","In Seoul"),("coast","On the coast"),("go","Getting there"),("tips","Tips")]) + """
<section class="body">
<h2 id="times">Sunrise times on January 1, 2027</h2>
<div class="scroll"><table><thead><tr><th>Place</th><th>Sunrise</th></tr></thead><tbody>
<tr><td>Dokdo (first in Korea)</td><td class="num">07:26</td></tr>
<tr><td>Ganjeolgot, Ulsan</td><td class="num">07:31</td></tr>
<tr><td>Busan (Haeundae)</td><td class="num">07:32</td></tr>
<tr><td>Jeju</td><td class="num">07:38</td></tr>
<tr><td>Jeongdongjin, Gangneung</td><td class="num">07:39</td></tr>
<tr><td>Gangneung</td><td class="num">07:40</td></tr>
<tr><td>Seoul</td><td class="num">07:47</td></tr>
</tbody></table></div>
<p>Times are for sea level, from the Korea Astronomy and Space Science Institute. From a hilltop you see the sun about 2 minutes earlier for every 100 m of height.</p>

<h2 id="seoul">In Seoul</h2>
<ul>
<li><b>Achasan</b> (Gwangjin-gu): the most popular spot, with a free festival 06:00–10:00 on January 1: a light tunnel, laser show, wishing tree and free hot snacks. Achasan or Gwangnaru Station (Line 5), then a 20–30 minute climb.</li>
<li><b>Namsan</b>: views over the city from the park around N Seoul Tower (the tower itself closes for renovation from January 2027); walk up from Myeongdong.</li>
<li><b>Inwangsan</b>: a short, steep climb with a view over Gyeongbokgung and the old city wall.</li>
<li><b>Eungbongsan</b>: a small hill over the Han River and Seoul Forest; an easy 15-minute walk from Eungbong Station.</li>
<li>The Seoul city government lists 16 hills and parks for New Year sunrise viewing; most have no event, just a crowd.</li><li><b>Staying up for the countdown first?</b> The Bosingak bell-ringing runs 23:15–00:25. On Dec 31 subways run until about 02:00 (last trains reach their terminals around then), but Line 1 skips Jonggak Station from 23:00, so use City Hall, Jongno 3-ga or Gwanghwamun. Subways don't run all night, so plan a taxi or a nap before a dawn hike.</li>
</ul>

<h2 id="coast">On the coast</h2>
<div class="scroll"><table><thead><tr><th>Place</th><th>What's special</th><th>New Year events</th></tr></thead><tbody>
<tr><td><b>Jeongdongjin and Gyeongpo, Gangneung</b></td><td>Jeongdongjin station sits right on the beach; the classic Korean sunrise trip</td><td>Concerts, countdown and fireworks on Dec 31; new this year, a fireworks show at Jumunjin</td></tr>
<tr><td><b>Homigot, Pohang</b></td><td>The famous "Hand of Harmony" sculpture rising from the sea</td><td>The 29th Homigot New Year festival, Dec 31–Jan 1</td></tr>
<tr><td><b>Ganjeolgot, Ulsan</b></td><td>One of the first places on the mainland to see the sun</td><td>Year-end concert, then a drone show and fireworks from 05:00 on Jan 1</td></tr>
<tr><td><b>Haeundae and Gwangalli, Busan</b></td><td>Easy to reach by subway; combine with the Haeundae Light Festival</td><td>Light festival until Jan 10</td></tr>
<tr><td><b>Seongsan Ilchulbong, Jeju</b></td><td>"Sunrise Peak", a volcanic crater above the sea</td><td>Usually a sunrise festival around New Year; the summit climb on Jan 1 is limited to people who registered in advance</td></tr>
</tbody></table></div>

<h2 id="go">Getting there</h2>
<ul>
<li><b>Gangneung / Jeongdongjin:</b> KTX from Seoul Station or Cheongnyangni, about 2 hours. Extra New Year trains sell out fast; book now in the Korail app.</li>
<li><b>Busan:</b> KTX to Busan, then subway Line 2 to Haeundae.</li>
<li><b>Pohang / Ulsan:</b> KTX to Pohang or Ulsan, then local buses or a taxi. Roads to Homigot and Ganjeolgot are jammed before dawn; leave very early.</li>
<li><b>Day tours</b> from Seoul run overnight sunrise trips to the east coast. <a href="tours.html">Tours</a></li>
<li>In Seoul, trains start around 05:30; check whether your line runs extra early on January 1. <a href="getting-around-korea.html">Getting around</a></li>
</ul>

<h2 id="tips">Tips</h2>
<ul>
<li>It's very cold before dawn, especially on the windy coast: thermals, a padded coat, gloves, a hat and hand warmers.</li>
<li>Bring a torch for dark paths and icy hill trails.</li>
<li>Book accommodation for December 31 now; the coast is fully booked. <a href="where-to-stay-korea.html">Where to stay</a></li>
<li>Have tteokguk (rice-cake soup) afterwards: eating it on New Year's Day is said to make you a year older.</li>
<li>If the sky is cloudy, many people still go; the festivals go ahead either way.</li>
</ul>
<p>See also: <a href="whats-on.html">What's on</a> · <a href="korea-in-january.html">Korea in January</a></p>
</section>
"""
SUNRISE_FAQ = [
  ("What time is sunrise in Seoul on January 1, 2027?", "About 07:47 at sea level. From a hilltop such as Achasan or Namsan you see it a couple of minutes earlier."),
  ("Where is the first sunrise in Korea?", "Dokdo, at about 07:26. On the mainland, Ganjeolgot in Ulsan and Haeundae in Busan see it first, around 07:31–07:32."),
  ("What is the best New Year sunrise spot near Seoul?", "Achasan, which has a free festival from 06:00 to 10:00 on January 1. For a sea sunrise, take the KTX to Jeongdongjin in Gangneung."),
  ("Do I need to book anything?", "Book trains and accommodation early. The Seongsan Ilchulbong summit climb on January 1 is usually limited to people who registered in advance."),
]
SUNRISE_SRC = [("Korea Astronomy and Space Science Institute: sunrise and sunset times (Korean)", "https://astro.kasi.re.kr/life/pageView/9"),
  ("Visit Korea: 2027 Achasan New Year festival", "https://english.visitkorea.or.kr/enu/ATR/SI_EN_3_2_1.jsp?cid=674004"),
  ("Visit Korea: 2027 Ganjeolgot sunrise festival", "https://english.visitkorea.or.kr/enu/ATR/SI_EN_3_2_1.jsp?cid=141375"),
  ("Busan Metropolitan City: 13th Haeundae Light Festival", "https://www.busan.go.kr/zht/bsnews01/1765143"),
  ("Seoul Metropolitan Government: New Year sunrise spots in Seoul (Korean)", "https://www.seoul.go.kr/story/sunrise/mobile.html")]
PAGES.insert([p["slug"] for p in PAGES].index("korea-in-january")+1, {"slug": "new-year-sunrise-korea",
  "title": "New Year Sunrise in Korea 2027: Best Spots & Sunrise Times (Seoul, Gangneung, Busan, Jeju) | K-Travel Kit",
  "desc": "Where to watch the first sunrise of 2027 in Korea: sunrise times for Jan 1 (Seoul 07:47, Busan 07:32), Achasan, Jeongdongjin, Homigot, Ganjeolgot, Haeundae and Seongsan Ilchulbong, with events and transport.",
  "body": SUNRISE, "faq": SUNRISE_FAQ, "sources": SUNRISE_SRC})

# ── Busan at night (added 2026-12-24) ──
BUSANNIGHT = head("Busan at night: drone shows, light festivals, night views and night markets", "Busan is at its best after dark: a lit-up suspension bridge, drone shows over the beach every Saturday, a winter light festival and Korea's first permanent night market.") + facts(
    ("Drone show", "Every Saturday", "19:00 and 21:00 in winter"),
    ("Light festival", "Until Jan 10, 2027", "Haeundae, 18:00–23:00"),
    ("Night market", "Bupyeong Kkangtong", "Korea's first permanent one"),
    ("Cost", "Mostly free", "")) + _toc([("drone","Gwangalli drone show"),("lights","Haeundae Light Festival"),("views","Night views"),("markets","Night markets"),("plan","A night plan")]) + """
<section class="body">
<h2 id="drone">Gwangalli drone show</h2>
<p>Every Saturday, about 1,000 drones draw pictures in the sky above Gwangalli Beach, with the lit-up Gwangan Bridge behind them. Each show lasts about 12 minutes and you can watch from anywhere on the beach; it's free.</p>
<ul>
<li><b>Times:</b> 19:00 and 21:00 from October to February; 20:00 and 22:00 from March to September.</li>
<li><b>Special shows</b> with up to 3,000 drones mark New Year's Eve, Seollal and Chuseok. On <b>December 31, 2026</b> the 2027 countdown show starts at 23:50.</li>
<li>Shows can be cancelled or delayed for rain or wind, sometimes on the day. Check the official site before you go.</li>
<li>Gwangan Station or Geumnyeonsan Station (Line 2), then a 5–10 minute walk.</li>
</ul>

<h2 id="lights">Haeundae Light Festival</h2>
<p>Busan's winter light festival fills Haeundae Beach and Gunam-ro, the street leading from Haeundae Station to the sand. This year's theme is a "deep dive" into the sea, with a 30-metre tunnel of light and a giant ship sculpture.</p>
<ul>
<li><b>Dates:</b> November 28, 2026 to January 10, 2027.</li>
<li><b>Lights on:</b> 18:00–23:00, free.</li>
<li>Haeundae Station (Line 2), exit 3 or 5, then walk down Gunam-ro.</li>
</ul>

<h2 id="views">Night views</h2>
<ul>
<li><b>Gwangan Bridge</b> is lit every night. The best views are from Gwangalli Beach and from Millak Waterside Park at its eastern end.</li>
<li><b>Hwangnyeongsan</b>: a hilltop viewpoint over the whole city and harbour. Go by taxi; it's cold and windy in winter.</li>
<li><b>Busan X the Sky</b>, the observatory at the top of the LCT tower in Haeundae, open into the evening.</li>
<li><b>The Marine City skyline</b> in Haeundae, seen from Dongbaekseom island's coastal path or from the Gwangan Bridge side.</li>
<li><b>Busan Tower</b> in Yongdusan Park above Nampo-dong, for a view of the old port.</li>
<li>Evening harbour and river cruises run from Haeundae and the Suyeong River; the city also promotes night walks and dinner cruises under its "Starry Night Busan" programme.</li>
</ul>

<h2 id="markets">Night markets and late food</h2>
<ul>
<li><b>Bupyeong Kkangtong Market</b> (Nampo-dong): Korea's first permanent night market, opened in 2013. In the evenings, stalls in the covered market sell skewers, fried snacks, eomuk (fish cake) and dishes from around the world. Jagalchi Station (Line 1).</li>
<li><b>BIFF Square</b> next door: famous for <i>ssiat hotteok</i> (seed-filled pancakes) and street snacks into the evening.</li>
<li><b>Gukje Market</b>: busy by day; some food alleys stay open into the evening.</li>
<li><b>Seomyeon</b>: the late-night district for barbecue, dwaeji gukbap (pork soup) and bars.</li>
<li><b>Gwangalli</b> waterfront: raw-fish restaurants and bars facing the bridge.</li>
</ul>

<h2 id="plan">A Saturday night plan</h2>
<ol>
<li><b>17:30</b> Sunset and early dinner in Haeundae.</li>
<li><b>18:00</b> Walk the Haeundae Light Festival along Gunam-ro and the beach (until January 10).</li>
<li><b>19:30</b> Subway or taxi to Gwangalli (about 15 minutes).</li>
<li><b>21:00</b> Drone show over Gwangan Bridge, then a drink on the waterfront.</li>
</ol>
<p>On other nights, swap the drone show for Bupyeong Kkangtong Market and Busan Tower in the old town.</p>
<p>See also: <a href="busan.html">Busan guide</a> · <a href="where-to-stay-korea.html">where to stay in Busan</a> · <a href="whats-on.html">What's on</a> · <a href="new-year-sunrise-korea.html">New Year sunrise</a></p>
</section>
"""
BUSANNIGHT_FAQ = [
  ("When is the Gwangalli drone show?", "Every Saturday at Gwangalli Beach: 19:00 and 21:00 from October to February, and 20:00 and 22:00 from March to September. Each show lasts about 12 minutes and is free."),
  ("Is there a drone show on New Year's Eve in Busan?", "Yes. On December 31, 2026 a special show with about 3,000 drones and lasers starts at 23:50 at Gwangalli Beach."),
  ("When is the Haeundae Light Festival?", "November 28, 2026 to January 10, 2027, with the lights on from 18:00 to 23:00. Entry is free."),
  ("What is the best night market in Busan?", "Bupyeong Kkangtong Market in Nampo-dong, Korea's first permanent night market, is the best known. BIFF Square next door is good for street snacks."),
]
BUSANNIGHT_SRC = [("Busan Metropolitan City: Gwangalli M Drone Light Show, December schedule", "https://www.busan.go.kr/eng/bsnews01/1766064"),
  ("Busan Metropolitan City: 13th Haeundae Light Festival", "https://www.busan.go.kr/zht/bsnews01/1765143"),
  ("Gwangalli M Drone Light Show (official)", "https://www.gwangallimdrone.co.kr/en/home"),
  ("Visit Busan", "https://www.visitbusan.net/")]
PAGES.insert([p["slug"] for p in PAGES].index("busan")+1, {"slug": "busan-at-night",
  "title": "Busan at Night: Gwangalli Drone Show, Haeundae Light Festival, Night Views & Markets | K-Travel Kit",
  "desc": "Busan after dark: the Gwangalli drone show every Saturday (19:00 and 21:00 in winter, 23:50 countdown on Dec 31), Haeundae Light Festival until Jan 10, Gwangan Bridge views and Bupyeong Kkangtong night market.",
  "body": BUSANNIGHT, "faq": BUSANNIGHT_FAQ, "sources": BUSANNIGHT_SRC})

# ── Hallasan in winter (added 2026-12-25) ──
HALLA = head("Hiking Hallasan in winter: reservations, cut-off times and trails", "South Korea's highest peak (1,947 m) is at its most beautiful under snow. To reach the summit you need a free reservation, an early start and crampons. Here's how it works this winter.") + facts(
    ("Summit trails", "Seongpanak, Gwaneumsa", "reservation required"),
    ("Cost", "Free", "parking is extra"),
    ("Winter cut-off", "11:30", "summit trails, Oct 1 – Mar 31"),
    ("Must bring", "Crampons", "")) + _toc([("trails","Which trail"),("book","How to book"),("times","Winter cut-off times"),("go","Getting there"),("pack","What to bring"),("closures","Weather closures")]) + """
<section class="body">
<h2 id="trails">Which trail?</h2>
<div class="scroll"><table><thead><tr><th>Trail</th><th>Reaches</th><th>One way</th><th>Booking</th></tr></thead><tbody>
<tr><td><b>Seongpanak</b></td><td>Summit (Baengnokdam crater)</td><td>9.6 km, about 4.5 hours</td><td>Required beyond Jindallaebat shelter</td></tr>
<tr><td><b>Gwaneumsa</b></td><td>Summit; steeper, better views</td><td>8.7 km, about 5 hours</td><td>Required beyond Samgakbong shelter</td></tr>
<tr><td><b>Yeongsil</b></td><td>Witse-oreum (1,700 m), not the summit</td><td>3.7 km, about 1.5 hours</td><td>None</td></tr>
<tr><td><b>Eorimok</b></td><td>Witse-oreum</td><td>4.7 km, about 2 hours</td><td>None</td></tr>
</tbody></table></div>
<p>Most people go <b>up Seongpanak and down Gwaneumsa</b> (or the reverse) for the full traverse, about 8–9 hours. For snowy views without the summit, Yeongsil is the easiest choice and the best short winter hike on the island.</p>

<h2 id="book">How to book the summit</h2>
<ul>
<li>Book on the official <b>Hallasan trail reservation website</b> (visithalla.jeju.go.kr, in English). It's free.</li>
<li><b>Daily limits:</b> 1,000 people on Seongpanak and 500 on Gwaneumsa, split into two entry windows (05:00–08:00 and 08:01–11:30). Most places are in the early window.</li>
<li>Booking for the next month opens at <b>09:00 KST on the first working day of each month</b>. Weekends and snowy January dates go fast; there may be a queue on opening morning.</li>
<li>One person can book for up to 4 people. You get a QR code, which is checked with ID at the shelter before the summit section.</li>
<li>Cancel if you can't go. A no-show bars you from booking for 3 months; a second one, for a year.</li>
<li>Without a booking you can still walk Seongpanak as far as Jindallaebat shelter, or Gwaneumsa as far as Samgakbong.</li>
<li>Need help? The Jeju Tourist Information Center helps with bookings by phone, daily 09:00–18:00.</li>
</ul>

<h2 id="times">Winter cut-off times (October 1, 2026 – March 31, 2027)</h2>
<div class="scroll"><table><thead><tr><th>Trail</th><th>Entry opens</th><th>Last entry</th></tr></thead><tbody>
<tr><td>Seongpanak, Gwaneumsa</td><td class="num">05:00</td><td class="num">11:30</td></tr>
<tr><td>Yeongsil, Eorimok</td><td class="num">05:00</td><td class="num">12:00</td></tr>
<tr><td>Donnaeko</td><td class="num">05:00</td><td class="num">10:00</td></tr>
</tbody></table></div>
<p>There are further checkpoints along the way: on the summit trails you must leave the shelters on the way down by about 15:30, and at Witse-oreum the path towards the south wall closes at 13:00. Rangers turn people back after these times, so start early; an 06:00–07:00 start is typical for the summit.</p>

<h2 id="go">Getting there</h2>
<ul>
<li><b>Seongpanak:</b> bus 281 from Jeju Bus Terminal or Seogwipo, about 40–50 minutes.</li>
<li><b>Yeongsil:</b> bus 240 to Yeongsil ranger station, then a 2.5 km walk up the road to the trailhead.</li>
<li><b>Hallasan snow bus</b> (routes 1100 and 1100-1, from Jeju Bus Terminal and Seogwipo): runs weekends and holidays from December 19 to January 7, then daily from January 8 to March 1, and stops at Yeongsil.</li>
<li><b>By car:</b> parking at the trailheads now costs about ₩1,000 for the first hour, up to ₩13,000 a day. Car parks fill before dawn on snowy weekends, and roadside parking on the road up to Yeongsil is banned. Snow chains or winter tyres may be required on mountain roads. <a href="jeju.html">Jeju guide</a></li>
</ul>

<h2 id="pack">What to bring</h2>
<ul>
<li><b>Crampons</b> (strap-on microspikes) and gaiters. Rangers may refuse entry without them when the trail is icy. Shops near the trailheads sell them.</li>
<li>Waterproof boots, warm layers, a windproof jacket, hat and gloves; it can be −10°C with strong wind near the top.</li>
<li>Water, snacks and lunch. The shelters on the trails have toilets but no food stalls.</li>
<li>A head torch for an early start, and a charged phone with your QR code saved offline.</li>
</ul>

<h2 id="closures">Weather closures</h2>
<p>Heavy snow, strong wind or heavy rain warnings close the upper trails, partly or fully, sometimes on the morning itself. Check the Hallasan National Park website or call the trail office before you set out. If the summit is closed, Yeongsil or Eorimok to Witse-oreum often stays open, or try a low oreum such as Eoseungsaengak.</p>
<p>See also: <a href="jeju.html">Jeju guide</a> · <a href="korea-in-january.html">Korea in January</a> · <a href="what-to-wear.html">what to wear in winter</a></p>
</section>
"""
HALLA_FAQ = [
  ("Do I need a reservation to hike Hallasan?", "Yes, to reach the summit on the Seongpanak or Gwaneumsa trail. Booking is free on the Hallasan trail reservation website and opens at 09:00 on the first working day of the month before. The Yeongsil and Eorimok trails need no booking but stop at Witse-oreum."),
  ("What time do Hallasan trails close in winter?", "From October 1, 2026 to March 31, 2027, entry to the Seongpanak and Gwaneumsa summit trails closes at 11:30, Yeongsil and Eorimok at 12:00, and Donnaeko at 10:00. All trails open at 05:00."),
  ("Do I need crampons for Hallasan in winter?", "Yes. The trails are icy and snowy from about December to March, and rangers may stop you without them. Strap-on crampons are sold near the trailheads."),
  ("What is the easiest Hallasan trail in winter?", "Yeongsil: about 1.5 hours one way to Witse-oreum at 1,700 m, with snowy views and no reservation needed."),
]
HALLA_SRC = [("Hallasan National Park trail reservation", "https://visithalla.jeju.go.kr/main/main.do?language=en_US"),
  ("Visit Jeju: Hallasan National Park", "https://www.visitjeju.net/u/kU"),
  ("Financial News: Hallasan winter entry times from October 2026 (Korean)", "https://www.fnnews.com/news/202609281104039884")]
PAGES.insert([p["slug"] for p in PAGES].index("jeju")+1, {"slug": "hallasan-winter-hike",
  "title": "Hiking Hallasan in Winter 2026–27: Reservations, Cut-off Times, Trails & Crampons | K-Travel Kit",
  "desc": "How to hike Hallasan in winter: free summit reservations (Seongpanak 1,000, Gwaneumsa 500 a day), cut-off times from Oct 1 to Mar 31 (11:30 summit trails), Yeongsil, buses, crampons and closures.",
  "body": HALLA, "faq": HALLA_FAQ, "sources": HALLA_SRC})

# ── Seoul indoors (added 2026-12-26) ──
INDOOR = head("Seoul on a cold day: the best indoor places", "When it's −10°C and windy, Seoul still has plenty to do without going outside for long: huge free museums, covered markets, a library inside a mall, aquariums, observatories and the jjimjilbang.") + facts(
    ("Best free", "National Museum of Korea", "open late Wed and Sat"),
    ("Most photographed", "Starfield Library", "free, 10:30–22:00"),
    ("Warmest", "Jjimjilbang", "open 24 hours"),
    ("Tip", "Use underground walkways", "COEX, Myeongdong, Jamsil")) + _toc([("museums","Museums"),("malls","Malls and libraries"),("markets","Covered markets"),("views","Indoor views"),("warm","Warm up"),("tips","Tips")]) + """
<section class="body">
<h2 id="museums">Museums (mostly free)</h2>
<ul>
<li><b>National Museum of Korea</b> (Ichon Station, Line 4): one of Asia's largest museums, free for the permanent galleries, with a good food court. Open until 21:00 on Wednesdays and Saturdays. Closed January 1 and on Seollal and Chuseok days (Seollal Day is February 7 in 2027). Arrive at opening; it now draws over 6 million visitors a year.</li>
<li><b>National Folk Museum</b> and <b>National Palace Museum</b>, both at Gyeongbokgung: free, and a warm break from the palace grounds.</li>
<li><b>MMCA Seoul</b> next to Gyeongbokgung and <b>MMCA Deoksugung</b>: modern art; Deoksugung is showing "Strangers in Paris" until May 9, 2027. <a href="whats-on.html">What's on</a></li>
<li><b>War Memorial of Korea</b> (Samgakji): free, large and very good on the Korean War.</li>
</ul>

<h2 id="malls">Malls and libraries</h2>
<ul>
<li><b>Starfield Library</b> in COEX Mall (Bongeunsa or Samseong Station): 13-metre bookshelves, free, open every day 10:30–22:00. Decorated for Christmas until the end of January.</li>
<li><b>COEX Aquarium</b> in the same mall: 10:00–20:00, last entry 19:00.</li>
<li><b>The Hyundai Seoul</b> (Yeouido): a department store with an indoor garden and pop-up stores.</li>
<li><b>Lotte World</b> (Jamsil): a big indoor theme park plus an indoor ice rink, connected underground to Lotte World Mall and the aquarium.</li>
<li>Most of these connect directly to the subway, so you barely step outside.</li>
</ul>

<h2 id="markets">Covered markets</h2>
<ul>
<li><b>Gwangjang Market</b>: covered food alleys of bindaetteok, mayak gimbap and noodles.</li>
<li><b>Mangwon Market</b> and <b>Tongin Market</b>: smaller, local and covered.</li>
<li><b>Namdaemun Market</b>: partly covered; good for winter clothes and street food.</li>
<li><b>Underground shopping streets</b> under Gangnam Station, Myeongdong and Jongno: cheap fashion and cosmetics, out of the wind.</li>
</ul>

<h2 id="views">Views from indoors</h2>
<ul>
<li><b>Seoul Sky</b>, Lotte World Tower: the highest observation deck in Korea.</li>
<li><b>Seoul City Hall Sky Observatory</b>: free, open longer this winter (until February 9, 2027).</li>
<li><b>63 Square</b> in Yeouido, with an aquarium and art gallery.</li>
<li>Note: <b>N Seoul Tower</b>'s observatory is closed for renovation from January to March 2027.</li>
</ul>

<h2 id="warm">Warm up</h2>
<ul>
<li><b>Jjimjilbang</b>: Korean bathhouses with hot pools, saunas and heated floors. Many are open 24 hours. <a href="massage-spa.html">How they work</a></li>
<li><b>Cafés</b>: Seoul has thousands; Seongsu, Yeonnam-dong and Ikseon-dong are the best areas to café-hop.</li>
<li><b>Hot food</b>: hotteok and fish-cake soup from street stalls, then a stew (jjigae) or gukbap for dinner. <a href="kfood.html">Korean food</a></li>
</ul>

<h2 id="tips">Tips</h2>
<ul>
<li>Dress in layers: subways, shops and museums are well heated, so a big coat over a thin top works better than many thick layers.</li>
<li>Many museums are busiest at weekends and during school holidays (January). Go on a weekday or a late-opening evening.</li>
<li>Combine nearby places in one day: National Museum + Yongsan; Gyeongbokgung + Folk Museum + MMCA; COEX + Bongeunsa; Lotte World Tower + Lotte World.</li>
</ul>
<p>See also: <a href="seoul-itinerary.html">Seoul itinerary</a> · <a href="korea-in-january.html">Korea in January</a> · <a href="what-to-wear.html">what to wear</a></p>
</section>
"""
INDOOR_FAQ = [
  ("What can I do in Seoul when it's very cold?", "Go indoors: the National Museum of Korea (free), Starfield Library at COEX (free), Lotte World and its aquarium, covered markets such as Gwangjang, observation decks, and a jjimjilbang to warm up."),
  ("Is the National Museum of Korea free?", "Yes, the permanent galleries are free. Only some special exhibitions charge a fee. It's open until 21:00 on Wednesdays and Saturdays."),
  ("What are Starfield Library's opening hours?", "10:30 to 22:00 every day, and entry is free. It's inside COEX Mall, connected to Bongeunsa (Line 9) and Samseong (Line 2) stations."),
  ("Is N Seoul Tower open in winter 2027?", "The observatory closes for renovation from January to March 2027. Namsan Park around it stays open; for an indoor view, try Seoul Sky at Lotte World Tower."),
]
INDOOR_SRC = [("National Museum of Korea: opening hours and closures", "https://www.museum.go.kr/MUSEUM/contents/M0101000000.do?menuId=tour-guidance"),
  ("Seoul Metropolitan Government (Seoul Media Hub): National Museum of Korea visitor info (Korean)", "https://mediahub.seoul.go.kr/archives/2016541"),
  ("Visit Korea: Starfield Library and COEX Aquarium", "https://english.visitkorea.or.kr/")]
PAGES.insert([p["slug"] for p in PAGES].index("seoul-itinerary")+1, {"slug": "seoul-indoor-winter",
  "title": "Seoul on a Cold Day: Best Indoor Things to Do in Winter (Free Museums, Starfield Library, Markets) | K-Travel Kit",
  "desc": "Indoor things to do in Seoul in winter: the free National Museum of Korea (open late Wed and Sat), Starfield Library (10:30–22:00), aquariums, covered markets, observation decks and jjimjilbang.",
  "body": INDOOR, "faq": INDOOR_FAQ, "sources": INDOOR_SRC})

# ── Jeju rental car (added 2026-12-27) ──
JEJUCAR = head("Renting a car in Jeju: documents, pick-up and winter roads", "Jeju is the one place in Korea where most visitors drive. Here is what you need to bring, how pick-up at the airport works, and what to know about Hallasan's mountain roads in winter.") + facts(
    ("Must bring", "IDP + home licence + passport", "IDP from a Geneva or Vienna Convention country"),
    ("Usual minimum", "Age 21, 1 year licensed", "rules vary by company"),
    ("Pick-up", "Off-airport depots", "free shuttle from Gate 5"),
    ("Winter", "1100 & 5·16 roads may close", "check before you set off")) + _toc([("docs","What you need"),("pickup","Pick-up at Jeju Airport"),("insurance","Insurance"),("winter","Winter roads"),("driving","Driving tips"),("nocar","Without a car")]) + """
<section class="body">
<h2 id="docs">What you need</h2>
<ul>
<li><b>An International Driving Permit (IDP)</b> issued by a country that belongs to the 1949 Geneva or 1968 Vienna Convention. Get it at home before you travel; it can't be issued in Korea. It must be valid for your whole rental.</li>
<li><b>Your own driving licence</b> from the same country, and <b>your passport</b>. A translated licence does not replace the IDP.</li>
<li><b>A credit card</b> in the driver's name.</li>
<li>Most companies ask for a minimum age of 21 and at least one year of driving experience. Each extra driver needs the same documents and must be at the counter.</li>
<li>App-based car sharing generally needs a Korean licence, so as a visitor you'll use a regular rental company.</li>
</ul>

<h2 id="pickup">Pick-up at Jeju Airport</h2>
<ul>
<li>You don't collect the car at the terminal. Rental companies are based outside the airport and run free shuttle buses.</li>
<li>After baggage claim on the domestic arrivals floor (1F), go out of <b>Gate 5</b>, cross the road and walk to the covered rental-car shuttle area. Each company has its own numbered stop; your booking email tells you which one.</li>
<li>If you booked through a comparison site, find out which company is actually providing the car, because that's the shuttle you need.</li>
<li>Allow 30–60 minutes from landing to driving away, longer at peak times. Small companies often stop shuttles around 20:00, so check before booking a late flight.</li>
<li>Returning: fill the tank in town first if your contract is full-to-full, and leave extra time for the shuttle back.</li>
</ul>

<h2 id="insurance">Insurance</h2>
<ul>
<li>Basic insurance comes with the car, but the excess (what you pay after damage) can be high. Take the company's full or "super" damage cover, which many companies require for foreign drivers anyway.</li>
<li>Read what isn't covered: tyres, wheels, and damage from driving on closed roads are common exclusions.</li>
<li>Photograph the car all round before you leave the depot.</li>
</ul>

<h2 id="winter">Winter roads (December–February)</h2>
<ul>
<li>The coast is mild, but the roads that climb Hallasan get snow and ice. The <b>1100 Road</b> (west, over the 1,100 m pass) and the <b>5·16 Road</b> (east, past Seongpanak) are often closed or limited to cars with chains after snowfall, sometimes only for a few hours.</li>
<li>Other mid-mountain roads (Sallok roads, Bijarim-ro, Seoseong-ro) can also be restricted. The lower Pyeonghwa-ro and Beonyeong-ro are the usual detours to cross the island.</li>
<li><b>Check before you go</b>: the Jeju Provincial Police Agency publishes live road restrictions, and Korean news sites repeat them on snowy mornings. Don't follow a navigation app onto a closed road.</li>
<li>Ask your rental company whether the car has winter tyres or chains before driving uphill. If snow is forecast, plan a coastal day instead.</li>
<li>Planning to see the snow at Eorimok or 1100 Highland? Going by bus avoids the problem. <a href="hallasan-winter-hike.html">Hallasan in winter</a></li>
</ul>

<h2 id="driving">Driving tips</h2>
<ul>
<li>Korea drives on the right. Speed cameras are common, and traffic fines can be charged to you after the rental.</li>
<li>Set navigation by phone number or by the place's Korean name; English addresses often fail. Naver Map and KakaoMap work best.</li>
<li>Most petrol stations are self-service with card payment; staffed ones are easy to find on the coast roads.</li>
<li>Popular spots (Seongsan Ilchulbong, Hyeopjae Beach, cafés on the coast) fill their car parks by late morning. Go early.</li>
<li>Don't drink at all if you're driving: Korea's legal limit is very low and penalties are strict.</li>
</ul>

<h2 id="nocar">Without a car</h2>
<p>Not driving? Express buses from the airport reach Seogwipo, Seongsan and Jungmun, and a private driver or a day tour covers the main sights. <a href="jeju.html">Jeju guide</a> · <a href="getting-around-korea.html">getting around Korea</a></p>
</section>
"""
JEJUCAR_FAQ = [
  ("Can foreigners rent a car in Jeju?", "Yes. Bring an International Driving Permit from a Geneva or Vienna Convention country, your home licence and your passport. Most companies need you to be at least 21 with a year's driving experience."),
  ("Where do I pick up a rental car at Jeju Airport?", "Rental companies are outside the airport. Go out of Gate 5 on the arrivals floor, cross the road to the rental-car shuttle area and take your company's free shuttle to its depot."),
  ("Is it safe to drive in Jeju in winter?", "The coast roads are usually fine. The 1100 Road and 5·16 Road over Hallasan often close or require chains after snow, so check the Jeju police road restrictions before setting off."),
  ("Do I need extra insurance?", "It's strongly recommended. Take the company's full damage cover; many companies require it for foreign drivers."),
]
JEJUCAR_SRC = [("Korean Culture and Information Service: renting a car in Korea as a foreigner", "https://www.kocis.go.kr/eng/webzine/201905/sub10.html"),
  ("Korea.net: can foreigners drive in Korea?", "https://www.korea.net/NewsFocus/Society/view?articleId=170618"),
  ("Visit Jeju (Jeju Tourism Organization): Jeju transport", "https://www.visitjeju.net/"),
  ("Jeju Provincial Police Agency: road restrictions (Korean)", "https://www.jjpolice.go.kr/")]
PAGES.insert([p["slug"] for p in PAGES].index("jeju")+1, {"slug": "jeju-rental-car",
  "title": "Renting a Car in Jeju as a Foreigner (2026–27): IDP, Airport Pick-up, Insurance & Winter Road Closures | K-Travel Kit",
  "desc": "How to rent a car in Jeju as a visitor: International Driving Permit rules, the Gate 5 shuttle to off-airport depots, insurance, and winter closures on the 1100 and 5·16 roads.",
  "body": JEJUCAR, "faq": JEJUCAR_FAQ, "sources": JEJUCAR_SRC})

# ── Busan itinerary (added 2026-12-28) ──
BUSANIT = head("Busan in 2 or 3 days: a simple itinerary", "Busan is long and spread out, so the trick is to do one half of the city each day: the beaches in the east, the old port in the west. Here is a plan that keeps travel time short.") + facts(
    ("Day 1", "Haeundae & Blueline Park", "beach, sea views, Gwangalli at night"),
    ("Day 2", "Nampo, Jagalchi & Gamcheon", "markets, street food, the colourful village"),
    ("Day 3 (optional)", "Yeongdo & Haedong Yonggungsa", "cliffs and a seaside temple"),
    ("Getting there", "KTX from Seoul", "about 2.5–3 hours")) + _toc([("base","Where to base yourself"),("day1","Day 1: the beaches"),("day2","Day 2: the old port"),("day3","Day 3: cliffs and a temple"),("winter","In winter"),("tips","Tips")]) + """
<section class="body">
<h2 id="base">Where to base yourself</h2>
<p>For two days, stay near <b>Haeundae</b> (beach, restaurants, easy for Day 1) or <b>Seomyeon</b> (central, where subway Lines 1 and 2 meet). If you arrive by KTX and leave the same way, <b>Busan Station / Nampo</b> saves time on Day 2. Haeundae to Nampo-dong is about 50 minutes by subway. <a href="where-to-stay-korea.html">Where to stay</a></p>

<h2 id="day1">Day 1: the beaches (east)</h2>
<ul>
<li><b>Morning:</b> Haeundae Beach. Walk to Dongbaekseom island's coastal path and the APEC House.</li>
<li><b>Late morning:</b> ride the <b>Haeundae Blueline Park</b> beach train along the old coastal railway towards Cheongsapo and Songjeong. The small sky capsules are popular, so book ahead.</li>
<li><b>Afternoon:</b> lunch at Cheongsapo (grilled clams), cafés on the Dalmaji hill road, or Busan X the Sky for the view from the top of LCT.</li>
<li><b>Evening:</b> Gwangalli Beach for the lit-up Gwangan Bridge, then seafood or a café by the water. <a href="busan-at-night.html">Busan at night</a></li>
</ul>

<h2 id="day2">Day 2: the old port (west)</h2>
<ul>
<li><b>Morning:</b> Gamcheon Culture Village, the hillside of painted houses (bus from Toseong Station, Line 1). Go early, before the tour groups.</li>
<li><b>Lunch:</b> Jagalchi Fish Market. Ask the price per kilogram first, and the separate fee for cooking it upstairs.</li>
<li><b>Afternoon:</b> Nampo-dong, BIFF Square street food, Gukje Market, and Busan Tower in Yongdusan Park.</li>
<li><b>Evening:</b> Bupyeong Kkangtong night market, or Songdo Beach and its marine cable car at sunset.</li>
</ul>

<h2 id="day3">Day 3 (optional): cliffs and a temple</h2>
<ul>
<li><b>Yeongdo:</b> Taejongdae's cliffs and lighthouse, then the narrow cliffside lanes of Huinnyeoul Culture Village.</li>
<li><b>Or the east coast:</b> Haedong Yonggungsa, a temple on the rocks by the sea (bus or taxi from Haeundae), and the cafés and seafood of Gijang.</li>
<li>Both are far apart, so pick one and head to Busan Station for your train.</li>
</ul>

<h2 id="winter">In winter</h2>
<ul>
<li>Busan is milder than Seoul and rarely snowy, but the sea wind is cold. Bring a windproof layer.</li>
<li>Haeundae's light festival runs until January 10, 2027, and sunrise spots fill up on January 1. <a href="new-year-sunrise-korea.html">New Year sunrise</a> · <a href="whats-on.html">What's on</a></li>
</ul>

<h2 id="tips">Tips</h2>
<ul>
<li>The <a href="korea-passes.html#busan">Visit Busan Pass</a> covers many paid sights on this plan, including Busan X the Sky and the Songdo cable car (not the sky capsules).</li>
<li>Use taxis for Haedong Yonggungsa and Taejongdae; buses are slow there.</li>
<li>Don't try to fit Gamcheon, Haeundae and Haedong Yonggungsa into one day: they're at opposite ends of the city.</li>
</ul>
<p>See also: <a href="busan.html">Busan guide</a> · <a href="seoul-itinerary.html">Seoul itinerary</a> · <a href="getting-around-korea.html">getting around Korea</a></p>
</section>
"""
BUSANIT_FAQ = [
  ("How many days do I need in Busan?", "Two days covers the beaches and the old port; a third adds Taejongdae or Haedong Yonggungsa."),
  ("Where should I stay in Busan for 2 days?", "Haeundae for the beach and restaurants, Seomyeon for a central base, or near Busan Station if you're coming and going by KTX."),
  ("Can I do Gamcheon and Haeundae on the same day?", "You can, but they're at opposite ends of the city (about 50 minutes by subway plus a bus). It's easier to give each its own day."),
]
BUSANIT_SRC = [("Visit Busan (Busan Tourism Organization)", "https://www.visitbusan.net/index.do?lang_cd=en"),
  ("Haeundae Blueline Park", "https://www.bluelinepark.com/eng/"),
  ("Visit Korea: Busan", "https://english.visitkorea.or.kr/")]
PAGES.insert([p["slug"] for p in PAGES].index("busan-at-night")+1, {"slug": "busan-itinerary",
  "title": "Busan Itinerary: 2 or 3 Days (Haeundae, Gamcheon, Jagalchi, Taejongdae) | K-Travel Kit",
  "desc": "A simple 2–3 day Busan itinerary: Haeundae and Blueline Park on day 1, Gamcheon, Jagalchi and Nampo-dong on day 2, Taejongdae or Haedong Yonggungsa on day 3, with winter tips.",
  "body": BUSANIT, "faq": BUSANIT_FAQ, "sources": BUSANIT_SRC})

# ── Winter train trips (added 2026-12-29) ──
TRAINWIN = head("Winter trips by train from Seoul: Chuncheon, Suwon and the Santa Village", "Korail picked three winter destinations that are easy for visitors to reach by train. Here's how to do each one, and which works as a day trip.") + facts(
    ("Easiest", "Suwon", "Hwaseong Fortress, lit up at night"),
    ("River views", "Chuncheon", "ITX-Cheongchun, about 1 hour"),
    ("Most wintry", "Buncheon Santa Village", "festival until Feb 14, 2027"),
    ("Booking", "Korail+ app or website", "10 languages")) + _toc([("chuncheon","Chuncheon"),("suwon","Suwon"),("buncheon","Buncheon Santa Village"),("booking","Booking trains"),("tips","Tips")]) + """
<section class="body">
<h2 id="chuncheon">Chuncheon: a river city an hour away</h2>
<ul>
<li><b>Getting there:</b> the double-decker ITX-Cheongchun runs from Yongsan or Cheongnyangni to Chuncheon in just over an hour, along the Bukhan River. Sit upstairs on the right-hand side going out for river views.</li>
<li><b>See:</b> the Soyanggang Skywalk, a glass-floored walkway over the river; rail bikes on the old Gyeongchun Line track; dakgalbi (spicy stir-fried chicken), the city's signature dish.</li>
<li><b>Combine with:</b> Nami Island and Gapyeong are on the same line. Our <a href="p-nami-island-shuttle.html">Nami Island shuttle</a> goes there from central Seoul.</li>
</ul>

<h2 id="suwon">Suwon: a UNESCO fortress you can walk around</h2>
<ul>
<li><b>Getting there:</b> trains to Suwon Station from Seoul Station take 30–60 minutes depending on the train; subway Line 1 also goes there for a normal subway fare.</li>
<li><b>See:</b> the 18th-century Hwaseong Fortress walls, Hwaseong Haenggung palace, and the cafés of Haenggung-dong. Korail recommends an evening walk, when the walls are lit.</li>
<li>The easiest of the three: no booking needed if you take the subway.</li>
</ul>

<h2 id="buncheon">Buncheon Santa Village (Bonghwa)</h2>
<ul>
<li>A tiny mountain station in North Gyeongsang that turns into a Christmas village every winter. The <b>Midwinter Buncheon Santa Village</b> festival runs until February 14, 2027.</li>
<li>Expect a snowy valley, sledding and Santa-themed photo spots around the red-roofed station.</li>
<li><b>Getting there:</b> it's far, several hours each way with at least one change, so it works best as an overnight trip or with a scenic tourist train. Check Korail's site for the winter tourist-train timetable.</li>
</ul>

<h2 id="booking">Booking trains</h2>
<ul>
<li>Korail sells tickets in 10 foreign languages on its website and the <b>Korail+</b> app. Korail's MaaS service (rental cars, tourist taxis, luggage delivery) works in English, Chinese and Japanese.</li>
<li>Weekend trains to Chuncheon fill up; book a few days ahead. A Korail Pass can make sense if you add long trips. <a href="korea-passes.html">Korea passes</a></li>
</ul>

<h2 id="tips">Tips</h2>
<ul>
<li>Chuncheon and the Santa Village are colder than Seoul. Dress for −10°C. <a href="what-to-wear.html">What to wear</a></li>
<li>Avoid the Seollal holiday (February 6–9, 2027): trains sell out weeks ahead.</li>
</ul>
<p>See also: <a href="korea-in-january.html">Korea in January</a> · <a href="getting-around-korea.html">getting around Korea</a></p>
</section>
"""
TRAINWIN_FAQ = [
  ("What's the best winter day trip from Seoul by train?", "Chuncheon (about an hour on the ITX-Cheongchun) or Suwon (30–60 minutes, or subway Line 1). Buncheon Santa Village is better as an overnight trip."),
  ("When is the Buncheon Santa Village festival?", "The 2026–27 festival runs until February 14, 2027."),
  ("Can foreigners book Korean trains online?", "Yes. Korail's website and the Korail+ app sell tickets in 10 foreign languages."),
]
TRAINWIN_SRC = [("Korail (official site, English)", "https://www.letskorail.com/"),
  ("Korea Times: 3 Korean winter escapes you can reach by train (Dec 26, 2026)", "https://www.koreatimes.co.kr/lifestyle/travel-food/20261226/3-korean-winter-escapes-you-can-reach-by-train"),
  ("Newsis: Korail's winter train trips for foreign visitors (Korean)", "https://www.newsis.com/view/NISX20261224_0003922683")]
PAGES.insert([p["slug"] for p in PAGES].index("korea-in-january")+1, {"slug": "winter-train-trips",
  "title": "Winter Train Trips from Seoul (2026–27): Chuncheon, Suwon & Buncheon Santa Village | K-Travel Kit",
  "desc": "Three winter trips by train recommended by Korail: Chuncheon on the ITX-Cheongchun (about 1 hour), Suwon's lit-up Hwaseong Fortress, and Buncheon Santa Village (festival until Feb 14, 2027).",
  "body": TRAINWIN, "faq": TRAINWIN_FAQ, "sources": TRAINWIN_SRC})

# ── Seoul souvenirs (added 2027-01-02) ──
SOUV = head("What to buy in Seoul: souvenirs and where to find them", "The best Korean souvenirs are light, useful and hard to find at home. Here is what's worth packing, where to buy it, and how to get the tax back.") + facts(
    ("Crafts & tea", "Insadong, Ssamziegil", "also museum shops"),
    ("Cheap & cheerful", "Namdaemun Market, Daiso", "socks, snacks, kitchenware"),
    ("Beauty", "Olive Young", "most branches offer tax refund"),
    ("Tax refund", "From ₩15,000", "instant at the till under ₩1M")) + _toc([("what","What to buy"),("where","Where to buy it"),("tax","Tax refund"),("pack","Packing and customs")]) + """
<section class="body">
<h2 id="what">What to buy</h2>
<ul>
<li><b>Skincare and sheet masks:</b> the classic. Cheaper than abroad and easy to carry. <a href="kbeauty.html">K-beauty shopping</a></li>
<li><b>Traditional crafts:</b> najeon (mother-of-pearl) boxes, hanji paper, bojagi wrapping cloths, small celadon pieces.</li>
<li><b>Tea and food:</b> yuja (citron) tea, omija or barley tea, roasted seaweed, honey butter almonds, instant noodles. Sealed and shop-bought is safest for customs.</li>
<li><b>Stationery and character goods:</b> Korea's design stationery shops are a favourite with visitors; Hongdae, Seongsu and Insadong have the most.</li>
<li><b>Everyday things:</b> funny socks, stainless-steel chopsticks and spoons, small kitchen tools.</li>
</ul>

<h2 id="where">Where to buy it</h2>
<ul>
<li><b>Insadong and Ssamziegil</b> (Anguk Station): crafts, tea, calligraphy goods and traditional-style gifts. Prices vary, so compare a few shops.</li>
<li><b>Museum shops:</b> the National Museum of Korea (free entry) has a large shop of well-made cultural goods you won't find in markets. <a href="seoul-indoor-winter.html">Seoul indoors</a></li>
<li><b>Namdaemun Market</b> (Hoehyeon Station): the place for cheap socks, kitchenware and bulk snacks; some stalls give discounts for several items.</li>
<li><b>Myeongdong and Hongdae:</b> beauty shops, character stores and late opening hours.</li>
<li><b>Seongsu:</b> independent design shops and pop-up stores.</li>
<li><b>Supermarkets and convenience stores:</b> the cheapest place for snacks, ramyeon and tea.</li>
</ul>

<h2 id="tax">Tax refund</h2>
<ul>
<li>Visitors staying under six months can claim back VAT at shops with a "Tax Free" or "Tax Refund" sign. The purchase must be at least <b>₩15,000</b>.</li>
<li><b>Instant refund at the till:</b> show your passport and the tax is taken off straight away, for purchases of ₩15,000 up to under ₩1 million per transaction, and up to ₩5 million in total per trip.</li>
<li>Bigger purchases go through the general refund: get a refund slip in the shop and claim it at a downtown kiosk or at the airport before you leave.</li>
<li>After agency fees you get back less than the full 10%.</li>
</ul>

<h2 id="pack">Packing and customs</h2>
<ul>
<li>Liquids over 100 ml (skincare, sauces, soju) go in checked luggage.</li>
<li>Check your home country's rules on meat, fresh food and plant products before buying food gifts. Kimchi and sauces should be vacuum-packed.</li>
<li>Keep receipts for anything expensive in case customs asks.</li>
</ul>
<p>See also: <a href="save-money.html">saving money in Korea</a> · <a href="seoul.html">Seoul guide</a></p>
</section>
"""
SOUV_FAQ = [
  ("What are good souvenirs to buy in Seoul?", "Skincare and sheet masks, traditional crafts from Insadong, yuja or barley tea, roasted seaweed, design stationery and funny socks."),
  ("Where is the best place to buy souvenirs in Seoul?", "Insadong and Ssamziegil for crafts, museum shops for quality cultural goods, Namdaemun Market for cheap gifts, and Myeongdong or Hongdae for beauty and character goods."),
  ("How does the tax refund work for tourists in Korea?", "Spend at least ₩15,000 at a Tax Free store and show your passport. Purchases under ₩1 million per transaction (up to ₩5 million per trip) are refunded instantly at the till."),
]
SOUV_SRC = [("Visit Korea: comprehensive tax refund guide", "https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=248768"),
  ("Visit Seoul (Seoul Tourism Organization)", "https://english.visitseoul.net/")]
PAGES.insert([p["slug"] for p in PAGES].index("kbeauty")+1, {"slug": "seoul-souvenirs",
  "title": "What to Buy in Seoul: Souvenirs, Where to Shop & Tax Refund (2027) | K-Travel Kit",
  "desc": "The best souvenirs from Seoul and where to buy them: Insadong crafts, museum shops, Namdaemun Market, beauty and snacks, plus how the instant tax refund works (₩15,000 to under ₩1M).",
  "body": SOUV, "faq": SOUV_FAQ, "sources": SOUV_SRC})

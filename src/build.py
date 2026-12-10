import re
#!/usr/bin/env python3
"""K-Travel Kit static site generator.
English lives at the site root; Chinese and Japanese will go in /zh-hant/, /zh-hans/, /ja/ later.
Each language is one content module with the same page slugs. Adding a language = add a module + an entry in L."""
import json, os, sys, datetime, importlib
from urllib.parse import quote

DOMAIN = "https://ktravelkit.com"   # change after buying the domain, then rebuild
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages")
sys.path.insert(0, SRC)

# The business behind the site (from the business registration certificate). Edit src/worker/business.json only:
# the footer, the homepage structured data and the Worker's product structured data all read it.
BIZ = json.load(open(os.path.join(os.path.dirname(__file__), "worker", "business.json"), encoding="utf-8"))
def org_ld():
    o = {"@type": "TravelAgency", "@id": "https://ktravelkit.com/#org", "name": BIZ["name"],
         "legalName": f'{BIZ["legalName"]} ({BIZ["legalNameEn"]})', "alternateName": BIZ["legalNameEn"],
         "url": "https://ktravelkit.com/", "email": BIZ["email"], "taxID": BIZ["brn"], "foundingDate": BIZ["foundingDate"],
         "identifier": {"@type": "PropertyValue", "propertyID": "Korean business registration number", "value": BIZ["brn"]},
         "address": {"@type": "PostalAddress", "streetAddress": BIZ["streetAddress"], "addressLocality": BIZ["addressLocality"],
                     "addressRegion": BIZ["addressRegion"], "addressCountry": BIZ["addressCountry"]},
         "areaServed": {"@type": "Country", "name": "South Korea"}, "availableLanguage": ["en"]}
    if BIZ.get("phone"): o["telephone"] = BIZ["phone"]
    return o
ORG_LD = org_ld()
def biz_footer():
    parts = [f'{BIZ["legalNameEn"]} ({BIZ["legalName"]})', f'Representative: {BIZ["representative"]}',
             f'Business registration no. {BIZ["brn"]}']
    if BIZ.get("mailOrderNo"): parts.append(f'Mail-order business no. {BIZ["mailOrderNo"]}')
    parts.append(f'Address: {BIZ["addressKo"]}')
    if BIZ.get("phone"): parts.append(f'Tel. {BIZ["phone"]}')
    parts.append(f'<a href="mailto:{BIZ["email"]}">{BIZ["email"]}</a>')
    return " · ".join(parts)

L = {
  "en": dict(dir="", asset="", module="content_en", locale="en_US", html_lang="en",
             nav=[("destinations", "Destinations"), ("interests", "Interests"), ("plan-a-trip", "Plan a trip"), ("whats-on", "What's on"), ("last-minute-deals", "Deals"), ("emergency", "SOS")],
             foot=[("destinations", "Destinations"), ("seoul", "Seoul"), ("busan", "Busan"), ("jeju", "Jeju"), ("faq", "FAQ"), ("about", "About"), ("contact", "Contact"), ("privacy", "Privacy"), ("disclaimer", "Disclosure")],
             fine="K-Travel Kit is an independent guide and is not affiliated with the Korean government. Rules and prices change, so always confirm on the official sites linked on each page. Some links are affiliate links; see our disclosure."),
}
LIVE = ["en"]   # languages to publish; add "ja", "zh-hant", "zh-hans" when ready

def url(lang, slug):
    return DOMAIN + "/" + L[lang]["dir"] + ("" if slug == "index" else slug)

def head(p, lang):
    c = L[lang]; a = c["asset"]
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(l, p["slug"])}">\n' for l in LIVE) if len(LIVE) > 1 else ""
    ld = ""
    if p.get("faq"):
        ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
             "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in p["faq"]]},
             ensure_ascii=False) + "</script>\n"
    if p["slug"] == "index":
        ld += '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": [ORG_LD,
              {"@type": "WebSite", "@id": "https://ktravelkit.com/#website", "name": BIZ["name"], "url": "https://ktravelkit.com/", "publisher": {"@id": ORG_LD["@id"]}}]},
              ensure_ascii=False) + "</script>\n"
    nav = "".join(f'<a href="{s}.html"' + (' aria-current="page"' if s == p["slug"] else "") + (' class="sos"' if s == "emergency" else "") + f">{n}</a>" for s, n in c["nav"])
    return f"""<!DOCTYPE html>
<html lang="{c['html_lang']}">
<head>
<script nowprocket data-noptimize="1" data-cfasync="false" data-wpfc-render="false" seraph-accel-crit="1" data-no-defer="1" data-cmp-ab="2">
  (function () {{
      var script = document.createElement("script");
      script.async = 1;
      script.setAttribute("data-cmp-ab","2");
      script.src = 'https://tp-em.com/NjA4OTUw.js?t=608950';
      document.head.appendChild(script);
  }})();
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<link rel="canonical" href="{url(lang, p['slug'])}">{'<meta name="robots" content="noindex">' if p.get("noindex") else ""}
{alts}<meta property="og:type" content="website">
<meta property="og:site_name" content="K-Travel Kit">
<meta property="og:locale" content="{c['locale']}">
<meta property="og:title" content="{p['title']}">
<meta property="og:description" content="{p['desc']}">
<meta property="og:url" content="{url(lang, p['slug'])}">
<meta name="theme-color" content="#ffffff">
<meta name="color-scheme" content="light">
<link rel="icon" href="{a}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&display=swap">
<link rel="stylesheet" href="{a}style.css">
<!-- AdSense: paste Google's <script async src="https://pagead2.googlesyndication.com/..."> here after approval -->
<!-- Search Console / Naver verification meta tags go here -->
{ld}</head>
<body class="holiday pg-{p["slug"]}">
<a class="holiday-strip" href="whats-on.html"><span>Merry Christmas &amp; Happy New Year!</span><span class="hs-more">Winter 26/27: markets, light festivals &amp; deals →</span></a>
<header class="top"><div class="wrap">
<a class="logo" href="index.html" aria-label="K-Travel Kit home">K-Travel <b>Kit</b></a>
<a class="city" href="index.html#cats">Korea ▾</a>
<label class="cur"><span class="sr">Currency</span><select class="cur-pick" aria-label="Show prices in"><option>USD</option></select></label>
<form class="hsearch" action="index.html" role="search"><input type="search" name="q" placeholder="Search food, tickets, spa, K-ETA…" aria-label="Search" autocomplete="off"></form>
<nav class="topnav">{nav}</nav>
</div></header>
<nav class="tabbar" aria-label="Main">
<a href="index.html"{' aria-current="page"' if p["slug"]=="index" else ""}><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/></svg>Home</a>
<a href="destinations.html"{' aria-current="page"' if p["slug"] in ("destinations","seoul","busan","jeju","seoul-neighborhoods") else ""}><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Places</a>
<a href="interests.html"{' aria-current="page"' if p["slug"]=="interests" else ""}><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8a2 2 0 0 0 2-2h14a2 2 0 0 0 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 0-2 2H5a2 2 0 0 0-2-2v-2a2 2 0 0 0 0-4z"/><path d="M14 6v12" stroke-dasharray="2 2"/></svg>Interests</a>
<a href="plan-a-trip.html"{' aria-current="page"' if p["slug"]=="plan-a-trip" else ""}><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 12h18"/></svg>Plan</a>
<a href="emergency.html" class="sos"{' aria-current="page"' if p["slug"]=="emergency" else ""}><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5M12 16.5v.01"/></svg>SOS</a>
</nav>
<main class="wrap">
"""

def foot(lang):
    c = L[lang]
    nav = "".join(f'<a href="{s}.html">{n}</a>' for s, n in c["foot"])
    return f"""</main>
<footer class="foot"><div class="wrap">
<a class="logo" href="index.html">K-Travel <b>Kit</b></a>
<nav>{nav}</nav>
<p class="fine">Prices in ₩ show an approximate conversion (<span class="fx-rate nofx"></span>), updated daily. Your card or exchange rate will differ.</p>
<p class="fine">{c['fine']}</p>
<p class="fine biz">{biz_footer()}</p>
</div></footer>
<script src="{c['asset']}fx.js" defer></script>
"""

_EMO = re.compile("[\U0001F000-\U0001FAFF\u2600-\u2712\u2714-\u27BF\u2B00-\u2BFF\u23E9-\u23FA\uFE0F\u200D]+ ?")
def noemoji(h):
    return _EMO.sub("", h)

def build():
    sitemap = []
    today = datetime.date.today().isoformat()
    for lang in LIVE:
        mod = importlib.import_module(L[lang]["module"])
        outdir = os.path.join(OUT, L[lang]["dir"]); os.makedirs(outdir, exist_ok=True)
        for p in mod.PAGES:
            body = p["body"]
            if p.get("faq"):
                body += '<section class="body"><h2>FAQ</h2>' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in p["faq"]) + "</section>\n"
            if p.get("faq") or p.get("sources"):
                subj = quote("Update request: " + p["slug"])
                body += ('<section class="body"><div class="note feedback"><b>Something out of date, or a question we didn\'t answer?</b> '
                         f'<a href="mailto:info@ktravelkit.com?subject={subj}">Tell us</a> and we\'ll update this page. '
                         '<a href="contact.html">More ways to reach us</a></div></section>\n')
            if p.get("sources"):
                body += '<section class="sources body"><b>Official sources</b><ul>' + "".join(f'<li><a href="{u}" rel="noopener">{t}</a></li>' for t, u in p["sources"]) + "</ul></section>\n"
            html = noemoji(head(p, lang) + body + foot(lang) + "</body>\n</html>\n")
            with open(os.path.join(outdir, p["slug"] + ".html"), "w", encoding="utf-8") as f:
                f.write(html)
            if p["slug"] != "404" and not p.get("noindex"):
                sitemap.append(f"<url><loc>{url(lang, p['slug'])}</loc><lastmod>{today}</lastmod></url>")
        print(lang, len(mod.PAGES), "pages")
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(sitemap) + "\n</urlset>\n")
    # IndexNow key (Bing, Yandex, Naver, Seznam): https://www.indexnow.org/
    with open(os.path.join(OUT, "cd183977b2674659b8e9ef535561d46f.txt"), "w", encoding="utf-8") as f: f.write("cd183977b2674659b8e9ef535561d46f")
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /admin\n\nSitemap: {DOMAIN}/sitemap.xml\n")

if __name__ == "__main__":
    build()

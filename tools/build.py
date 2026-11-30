#!/usr/bin/env python3
"""Builds every page of longrunsystems.com into static HTML.

Run from the repo root:  python3 tools/build.py
The output (index.html and one folder per page) is plain static files; there is
no build step on the server. Copy in this file is the live site's wording.
"""
import json, html, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://longrunsystems.com"
PHONE = "(941) 782-7673"
PHONE_TEL = "+19417827673"
DEMO = "(941) 977-8411"
DEMO_TEL = "+19419778411"
EMAIL = "yusuf@longrunsystems.com"
FORM = "https://formspree.io/f/meaelvea"
VERSION = "2"

NAV = [
    ("receptionist", "Receptionist"),
    ("websites", "Websites"),
    ("google-profile", "Google and SEO"),
    ("marketing", "Marketing"),
    ("automation", "Automation"),
    ("lead-scraper", "Lead Scraper"),
    ("portfolio", "Portfolio"),
    ("faq", "FAQ"),
]

e = html.escape

# ---------------------------------------------------------------- icons
ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
ARROW_DOWN = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M8 2v11M3.5 9 8 13.5 12.5 9" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
ARROW_OUT = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M4 12 12 4M5.5 4H12v6.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
PHONE_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6.6 3.5 9 3l1.6 4.2-2 1.4a12 12 0 0 0 6.8 6.8l1.4-2L21 15l-.5 2.4c-.2 1-1.1 1.7-2.1 1.6C10.6 18.4 5.6 13.4 5 5.6c-.1-1 .6-1.9 1.6-2.1Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>'
SEARCH_ICON = '<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><circle cx="8.5" cy="8.5" r="5.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="m13 13 4.5 4.5" stroke="currentColor" stroke-width="2"/></svg>'
MENU_ICON = '<svg viewBox="0 0 18 18" aria-hidden="true" focusable="false"><path d="M2 5h14M2 9h14M2 13h14" stroke="currentColor" stroke-width="2"/></svg>'

# Legend symbols, drawn in one stroke: the chart's legend for what I build.
def sym(kind):
    s = 'fill="none" stroke="#14181f" stroke-width="1.75" stroke-linejoin="round" stroke-linecap="round"'
    m = 'fill="#a3125f"'
    body = {
        "receptionist": f'<path d="M11 8.5 13.6 8l1.7 4.4-2.1 1.5a12.6 12.6 0 0 0 7 7l1.5-2.1 4.4 1.7-.5 2.6c-.2 1-1.1 1.8-2.2 1.7-8.3-.6-13.6-5.9-14.2-14.2-.1-1.1.7-2 1.7-2.2Z" {s}/><circle cx="27" cy="9" r="3" {m}/>',
        "websites": f'<rect x="5" y="8" width="26" height="20" {s}/><path d="M5 13h26" {s}/><circle cx="8.5" cy="10.5" r="1" fill="#14181f"/><path d="M10 18h10M10 22h14" {s}/><rect x="24" y="17" width="4" height="4" {m}/>',
        "automation": f'<path d="M9 14a9 9 0 0 1 16-3M27 22a9 9 0 0 1-16 3" {s}/><path d="M25 5v6h-6M11 31v-6h6" {s}/><circle cx="18" cy="18" r="2.5" {m}/>',
        "google-profile": f'<path d="M18 31s-9-8.6-9-15a9 9 0 0 1 18 0c0 6.4-9 15-9 15Z" {s}/><circle cx="18" cy="16" r="3.5" {m}/>',
        "marketing": f'<rect x="10" y="4" width="16" height="28" rx="3" {s}/><path d="M16 13v10l8-5Z" {m}/>',
        "lead-scraper": f'<path d="M6 9h24M6 15h24M6 21h24M6 27h24" {s}/><path d="M6 9v18M14 9v18" {s}/><rect x="8" y="16.5" width="4" height="3" {m}/>',
        "ask": f'<path d="M7 9h22v14H17l-6 5v-5H7Z" {s}/><circle cx="13" cy="16" r="1.4" {m}/><circle cx="18" cy="16" r="1.4" {m}/><circle cx="23" cy="16" r="1.4" {m}/>',
    }[kind]
    return f'<svg class="sym" viewBox="0 0 36 36" aria-hidden="true" focusable="false">{body}</svg>'

# ---------------------------------------------------------------- chart
def load_geo(name):
    with open(os.path.join(ROOT, "tools", "geo", name)) as f:
        return json.load(f)

def chart_svg(geo, labels, light=None, pins=(), title_id="chart", desc=""):
    vw, vh = geo["vw"], geo["vh"]
    parts = [f'<svg viewBox="0 0 {vw:.0f} {vh:.0f}" role="img" aria-labelledby="{title_id}-t" preserveAspectRatio="xMidYMid slice">',
             f'<title id="{title_id}-t">{e(desc)}</title>',
             '<rect width="100%" height="100%" fill="#ffffff"/>',
             f'<path d="{geo["shoal"]}" fill="#d4e9f3"/>']
    for i, c in enumerate(geo["contours"]):
        parts.append(f'<path d="{c}" fill="none" stroke="#4f86aa" stroke-width="{1.4 if i == 0 else 1.1}" stroke-dasharray="{"10 6" if i == 0 else "3 6"}" opacity="{0.9 - i * 0.2:.2f}"/>')
    parts.append(f'<path d="{geo["land"]}" fill="#f3e4a8" stroke="#14181f" stroke-width="1.6" stroke-linejoin="round" fill-rule="evenodd"/>')
    # graticule ticks along the left and top edges, labeled every 5 minutes
    for lat, y in geo["lat"]:
        mins = round(lat * 60)
        major = mins % 5 == 0
        parts.append(f'<path d="M0 {y}h{18 if major else 9}" stroke="#14181f" stroke-width="1.4"/>')
        if major:
            d, m = divmod(mins, 60)
            parts.append(f'<text x="24" y="{y + 6}" class="map-water" font-size="19">{d}°{m:02d}′N</text>')
    for lon, x in geo["lon"]:
        mins = round(-lon * 60)
        major = mins % 5 == 0
        parts.append(f'<path d="M{x} 0v{18 if major else 9}" stroke="#14181f" stroke-width="1.4"/>')
        if major and x < vw - 140:
            d, m = divmod(mins, 60)
            parts.append(f'<text x="{x + 6}" y="38" class="map-water" font-size="19">{d}°{m:02d}′W</text>')
    for lab in labels:
        cls, txt, x, y, size = lab[:5]
        rot = f' transform="rotate({lab[5]} {x} {y})"' if len(lab) > 5 else ""
        parts.append(f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}"{rot}>{e(txt)}</text>')
    for i, (x, y) in enumerate(pins):
        parts.append(f'<g transform="translate({x} {y})"><path d="M0 0c-9-11-14-17-14-24a14 14 0 0 1 28 0c0 7-5 13-14 24Z" fill="{'#a3125f' if i == 0 else '#14181f'}" stroke="#fff" stroke-width="2"/><circle cx="0" cy="-24" r="5" fill="#fff"/></g>')
    if light:
        x, y, name, note = light
        parts.append(
            f'<g transform="translate({x} {y})">'
            '<path class="light-flash" d="M0 0C4-12 14-30 30-44c4 8 2 20-8 30C14-6 6-2 0 0Z" fill="#a3125f" opacity=".85"/>'
            '<path d="M0 0C4-12 14-30 30-44c4 8 2 20-8 30C14-6 6-2 0 0Z" fill="none" stroke="#a3125f" stroke-width="2"/>'
            '<circle r="7" fill="#14181f"/><circle r="3" fill="#fff"/>'
            f'<text x="-18" y="-30" text-anchor="end" class="map-light-label" font-size="25">{e(name)}</text>'
            f'<text x="-18" y="2" text-anchor="end" class="map-light-note" font-size="26">{e(note)}</text>'
            '</g>')
    parts.append('</svg>')
    return "".join(parts)

def hero_chart():
    g = load_geo("hero.json")
    P = g["P"]
    labels = [
        ("map-water", "Gulf of Mexico", P["gulf"][0] - 70, P["gulf"][1], 38),
        ("map-water", "Sarasota Bay", P["bay"][0] - 40, P["bay"][1] - 10, 30, -38),
        ("map-label on-water", "Longboat Key", P["longboat"][0] - 105, P["longboat"][1] + 8, 17, 49),
        ("map-label on-water", "Lido Key", P["lido"][0] - 128, P["lido"][1] + 30, 16),
        ("map-label", "Sarasota", P["sarasota"][0] + 46, P["sarasota"][1] + 54, 22),
        ("map-label", "Osprey", P["osprey"][0] + 10, P["osprey"][1] + 10, 15),
    ]
    light = (P["sarasota"][0], P["sarasota"][1], "LONG RUN SYSTEMS", "Fl 4s, runs on its own")
    return chart_svg(g, labels, light=light, title_id="hero-chart",
                     desc="Chart of Sarasota Bay, Longboat Key, Lido Key and Siesta Key, with Long Run Systems marked as a light at Sarasota.")

def gp_chart():
    g = load_geo("gp.json")
    P = g["P"]
    labels = [
        ("map-water", "Gulf of Mexico", 40, 860, 34),
        ("map-label on-water", "Siesta Key", P["siesta"][0] - 150, P["siesta"][1] + 10, 17, 56),
        ("map-label", "Gulf Gate", P["gulfgate"][0] + 30, P["gulfgate"][1] - 30, 17),
        ("map-label", "Sarasota", P["sarasota"][0] + 30, P["sarasota"][1] + 90, 20),
    ]
    pins = [(P["gulfgate"][0] - 20, P["gulfgate"][1] + 10), (P["sarasota"][0] + 60, P["sarasota"][1] + 120), (P["gulfgate"][0] + 140, P["gulfgate"][1] + 120)]
    return chart_svg(g, labels, pins=pins, title_id="gp-chart",
                     desc="Sample map of south Sarasota with three business pins, the way the map pack shows nearby results.")

# ---------------------------------------------------------------- shared parts
def head(p, title, desc, path, extra_schema=None):
    url = SITE + "/" + path
    schema = extra_schema or []
    blocks = "".join(f'<script type="application/ld+json">{json.dumps(s, separators=(",", ":"))}</script>\n' for s in schema)
    return f'''<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{url}">
<link rel="icon" href="{p}favicon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="{p}assets/brand/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
<link rel="manifest" href="{p}site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Long Run Systems">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/assets/og.png">
<link rel="preload" href="{p}assets/fonts/schibsted-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}styles.css?v={VERSION}">
<script>document.documentElement.classList.remove("no-js");</script>
{blocks}</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
'''

def header(p, active):
    items = "".join(
        f'<li><a href="{p}{slug}/"{" aria-current=\"page\"" if slug == active else ""}>{e(name)}</a></li>'
        for slug, name in NAV)
    return f'''<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{p or './'}"><img src="{p}assets/brand/icon-192.png" alt="" width="32" height="32">Long Run Systems</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">{MENU_ICON}<span>Menu</span></button>
    <nav class="site-nav" id="site-nav" aria-label="Primary">
      <ul class="nav-list" role="list">{items}<li class="nav-cta"><a href="{p}contact/"{" aria-current=\"page\"" if active == "contact" else ""}>Get in touch</a></li></ul>
    </nav>
  </div>
</header>
'''

def footer(p):
    links = "".join(f'<li><a href="{p}{slug}/">{e(name)}</a></li>' for slug, name in NAV)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <p class="footer-name">Long Run Systems</p>
        <p>AI receptionists, websites, Google Profile and local SEO, video marketing, automation, and lead finding for local businesses.</p>
      </div>
      <nav aria-label="Footer"><ul class="footer-links" role="list">{links}<li><a href="{p}contact/">Contact</a></li></ul></nav>
      <div class="footer-contact">
        <p><a href="tel:{PHONE_TEL}">{PHONE}</a></p>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p>Based in Sarasota, FL. Serving local businesses anywhere.</p>
      </div>
    </div>
    <div class="footer-base">
      <span>&copy; <span id="year">2026</span> Long Run Systems</span>
      <span class="coords">27°20′N 82°32′W</span>
    </div>
  </div>
</footer>
<script src="{p}site.js?v={VERSION}" defer></script>
</body>
</html>
'''

def contact_section(source, subject, h1=False, ground="ground-shoal"):
    tag = "h1" if h1 else "h2"
    return f'''<section class="section {ground}" id="contact" aria-labelledby="contact-title">
  <div class="wrap contact">
    <div>
      <{tag} id="contact-title">Tell me what you need.</{tag}>
      <p class="lede" style="margin-top:16px">A few lines is enough. I reply within one business day.</p>
      <div class="contact-lines">
        <p>Or call</p>
        <p><a class="big-phone" href="tel:{PHONE_TEL}">{PHONE}</a></p>
        <p>Or email <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p class="muted">Based in Sarasota, FL. Serving local businesses anywhere.</p>
      </div>
    </div>
    <form class="form" action="{FORM}" method="POST">
      <input type="hidden" name="page_source" value="{e(source)}">
      <input type="hidden" name="_subject" value="{e(subject)}">
      <div class="hp" aria-hidden="true"><label for="hp-field">Leave this empty</label><input id="hp-field" type="text" name="_gotcha" tabindex="-1" autocomplete="off"></div>
      <div class="field"><label for="name">Name</label><input id="name" name="name" type="text" autocomplete="name" required></div>
      <div class="field"><label for="business">Business name</label><input id="business" name="business" type="text" autocomplete="organization" required></div>
      <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" inputmode="email" required></div>
      <div class="field"><label for="phone">Phone <span class="optional">(optional)</span></label><input id="phone" name="phone" type="tel" autocomplete="tel" inputmode="tel"></div>
      <div class="field field--full"><label for="message">Message</label><textarea id="message" name="message" rows="5" placeholder="What does your business do, and what would you like handled?" required></textarea></div>
      <div class="form-footer field--full">
        <button class="btn" type="submit">Send message</button>
        <p class="form-note" role="status" aria-live="polite">No mailing list. Just a reply.</p>
      </div>
    </form>
  </div>
</section>
'''

def faq_block(title_id, items, heading="Questions"):
    rows = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items)
    return f'''<section class="section" aria-labelledby="{title_id}">
  <div class="wrap split">
    <div><h2 id="{title_id}">{e(heading)}</h2><p class="muted" style="margin-top:16px">Not answered here? Call <a class="text-link" href="tel:{PHONE_TEL}">{PHONE}</a>.</p></div>
    <div class="faq">{rows}</div>
  </div>
</section>
'''

def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

BUSINESS_ID = SITE + "/#business"
def service_schema(name, path, desc, offers):
    s = {"@context": "https://schema.org", "@type": "Service", "name": name, "url": f"{SITE}/{path}",
         "description": desc, "areaServed": {"@type": "Country", "name": "United States"},
         "provider": {"@type": "ProfessionalService", "@id": BUSINESS_ID, "name": "Long Run Systems", "url": SITE + "/", "telephone": "+1-941-782-7673"}}
    if offers:
        s["offers"] = [dict({"@type": "Offer", "priceCurrency": "USD"}, **o) for o in offers]
    return s

def crumbs(name, path):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": f"{SITE}/{path}"}]}

def photo(p, base, widths, w, h, alt, caption, sizes, eager=False):
    srcset = ", ".join(f"{p}assets/photos/{base}-{x}.webp {x}w" for x in widths)
    return f'''<figure class="inset">
  <span class="stock-chip">Stock photo</span>
  <img src="{p}assets/photos/{base}-{widths[-1]}.webp" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"{"" if eager else ' loading="lazy" decoding="async"'}>
  <figcaption><span class="note">{e(caption)}</span></figcaption>
</figure>'''

def page_hero(h1, lede, cta_text, cta_href, visual, alt_html=""):
    return f'''<section class="hero page-hero" aria-labelledby="page-title">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1 id="page-title">{h1}</h1>
      <p class="lede">{lede}</p>
      <div class="hero-actions"><a class="btn" href="{cta_href}">{e(cta_text)} {ARROW_DOWN if cta_href.startswith('#') else ARROW}</a>{alt_html}</div>
    </div>
    <div class="hero-visual">{visual}</div>
  </div>
</section>
'''


import re as _re

def _hours_strip():
    def row(label, on, note):
        cells = "".join(f'<span class="{"on" if on(h) else ""}"></span>' for h in range(24))
        return f'<div class="hrow"><span class="hlab">{label}</span><span class="hcells">{cells}</span><span class="hnote">{note}</span></div>'
    return ('<figure class="hours" aria-label="Who answers the phone across a day: you during business hours, Starter in the hours you pick, Pro around the clock">'
            '<div class="hscale" aria-hidden="true"><span></span><span>12a</span><span>6a</span><span>12p</span><span>6p</span><span></span></div>'
            + row("You", lambda h: 8 <= h < 17, "8 to 5, when you're free")
            + row("Starter", lambda h: not (8 <= h < 17), "the hours you pick")
            + row("Pro", lambda h: True, "every hour")
            + '<figcaption class="note">An example day. Starter covers whichever hours you choose.</figcaption></figure>')

def _process(m):
    fig, h2, rest = m.group(1), m.group(2), m.group(3)
    extra = _hours_strip() if "24/7" in fig else ""
    return f'<div class="wrap split"><div>{h2}</div><div>{rest}{extra}</div>'

def _plans(m):
    rows = []
    for pm in _re.finditer(r'<div class="plan"[^>]*><h3>(.*?)</h3><p class="amount">(.*?)</p><p class="for">(.*?)</p>\s*(.*?)</div>(?=\s*(?:<div class="plan"|$))', m.group(1), _re.S):
        name, amount, for_, tail = pm.groups()
        amount = _re.sub(r'<small>(.*?)</small>', r' <small>\1</small>', amount)
        rows.append(f'<tr><th scope="row">{name}</th><td class="price">{amount}</td><td class="terms"><p>{for_}</p>{tail}</td></tr>')
    return ('<div class="table-scroll"><table class="tide tide--plans"><thead><tr><th scope="col">Plan</th><th scope="col">Price</th><th scope="col">What you get</th></tr></thead><tbody>'
            + "".join(rows) + '</tbody></table></div>')

def postprocess(html_):
    html_ = _re.sub(r'<div class="wrap process">\s*<p class="figure">(.*?)</p>\s*<div>\s*(<h2.*?</h2>)(.*?)</div>', _process, html_, flags=_re.S)
    html_ = _re.sub(r'<div class="plans"[^>]*>(.*?)</div>\s*(?=<p class="fine">|</div>\s*</div>\s*</section>|</div>\s*</section>)', _plans, html_, flags=_re.S)
    html_ = html_.replace('style="margin-bottom:18px"', '')
    return html_

def write(path, content):
    content = postprocess(content)
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)

def tide_rows(rows):
    """rows: list of ('group', name, href) or (item, price, terms)."""
    out = []
    for r in rows:
        if r[0] == "group":
            out.append(f'<tr class="group"><th scope="rowgroup" colspan="3"><a href="{r[2]}">{e(r[1])}</a></th></tr>')
        else:
            out.append(f'<tr><th scope="row">{e(r[0])}</th><td class="price">{r[1]}</td><td class="terms">{e(r[2])}</td></tr>')
    return "".join(out)

# ---------------------------------------------------------------- call transcript (receptionist)
CALL = [
    ("caller", "Hi, are you open? My AC just stopped working.", None),
    ("lrs", "We are. A diagnostic visit is $89, and it goes toward the repair.", ("It picks up.", "Sunday night, first ring. No voicemail.")),
    ("caller", "Okay. Can someone come tomorrow morning?", None),
    ("lrs", "I have 8 AM or 10:30. Which works better?", ("It knows your business.", "Your prices, hours, and service area.")),
    ("caller", "8 is great.", None),
    ("event", "Booked, Monday 8:00 AM", ("It books the job.", "Straight into your calendar, never double booked.")),
    ("lrs", "You're all set. I just texted you a confirmation.", ("It follows up.", "The caller gets a text. You get the details by email.")),
    ("caller", "Actually, there's water on the floor now.", None),
    ("lrs", "Let me get the owner on the line right now.", ("It sends the right calls to you.", "Urgent ones ring your phone directly.")),
]

def call_list(short=False):
    items = CALL[:6] if short else CALL
    out = []
    for who, text, note in items:
        cls = {"caller": "bubble bubble--caller", "lrs": "bubble bubble--lrs", "event": "bubble bubble--event"}[who]
        label = {"caller": "Caller", "lrs": "Receptionist", "event": "Calendar"}[who]
        callout = f'<p class="callout"><b>{e(note[0])}</b> {e(note[1])}</p>' if note else ""
        out.append(f'<li><p class="{cls}"><span class="sr-only">{label}: </span>{e(text)}</p>{callout}</li>')
    return '<ol class="call" aria-label="Sample call, start to finish">' + "".join(out) + "</ol>"

INBOX = [
    ("Re: Quote for your driveway", "Fri", "Hi! Thanks for reaching out. For a driveway that size the price would be..."),
    ("Re: Quote for your driveway", "Thu", "Hi! Thanks for reaching out. For a driveway that size the price would be..."),
    ("Following up on your quote", "Thu", "Just checking in to see if you had any questions about the quote I sent..."),
    ("Re: Quote for your driveway", "Wed", "Hi! Thanks for reaching out. For a driveway that size the price would be..."),
    ("Re: Quote for your driveway", "Tue", "Hi! Thanks for reaching out. For a driveway that size the price would be..."),
    ("Following up on your quote", "Mon", "Just checking in to see if you had any questions about the quote I sent..."),
    ("Re: Quote for your driveway", "Mon", "Hi! Thanks for reaching out. For a driveway that size the price would be..."),
]

def inbox(n=7):
    rows = "".join(f'<li><span class="subj">{e(s)}</span><span class="day">{d}</span><span class="prev">{e(pv)}</span></li>' for s, d, pv in INBOX[:n])
    return f'<div class="inbox" role="img" aria-label="An inbox where the same quote email was typed out again and again this week"><div class="inbox-head"><span>Sent this week</span><span>{n}</span></div><ul role="list" style="list-style:none;margin:0;padding:0">{rows}</ul></div>'

LEADS = [
    ("Bayside Roofing", "(555) 010-0118", "4.1", "No website"),
    ("Keys Plumbing", "(555) 010-0193", "4.8", ""),
    ("Palm Lawn & Garden", "(555) 010-0127", "3.9", "Few reviews"),
    ("Coastal Pool Care", "(555) 010-0151", "4.6", "No website"),
    ("Venice Tile & Stone", "(555) 010-0164", "4.7", ""),
]

def lead_table():
    rows = "".join(f'<tr><td>{e(n)}</td><td>{ph}</td><td>{r}</td><td>{f"<span class=flag>{f}</span>" if f else "<span class=muted>—</span>"}</td></tr>' for n, ph, r, f in LEADS)
    return f'''<p class="sample-tag">Sample data, made-up businesses</p>
<div class="search-box">{SEARCH_ICON}<span>roofers in Venice, FL</span></div>
<div class="table-scroll"><table class="leads"><caption class="sr-only">Sample Lead Scraper results</caption>
<thead><tr><th scope="col">Business</th><th scope="col">Phone</th><th scope="col">Rating</th><th scope="col">Flag</th></tr></thead>
<tbody>{rows}</tbody></table></div>'''

def listing(sample_label=True):
    return f'''<div class="listing">
  {'<p class="sample-tag">Sample profile</p>' if sample_label else ''}
  <p class="listing-name">Coastline Pressure Washing</p>
  <p class="meta">Pressure washing service · <span class="open">Open</span> · Closes 6 PM</p>
  <div class="listing-actions" aria-hidden="true"><span>Call</span><span>Directions</span><span>Website</span><span>Book</span></div>
  <ul class="checks" role="list"><li>Claimed, verified, in the owner's name</li><li>Hours, service area, and services filled in</li><li>Photos of real work</li><li>A review link and QR code</li></ul>
</div>'''

def clip(p):
    return f'''<div class="clip"><div style="position:relative">{photo(p, "pressure-wash", [360, 640], 640, 1138, "A worker in a high-visibility jacket pressure washing wet paving stones", "Stand-in for your footage", "(min-width: 700px) 300px, 80vw")}</div></div>'''

PLATFORMS = ["YouTube Shorts", "TikTok", "Instagram", "Facebook", "X"]
def platform_list():
    return '<ul class="platforms" role="list">' + "".join(f'<li><span>{x}</span><span class="posted">Posted</span></li>' for x in PLATFORMS) + "</ul>"

# ================================================================ HOME
def home():
    p = ""
    legend = [
        ("receptionist", "Calls go to voicemail while you work", "The receptionist", "receptionist/"),
        ("websites", "No website, or one you'd rather nobody saw", "A website", "websites/"),
        ("automation", "The same task, typed out every week", "Automation", "automation/"),
        ("google-profile", "People can't find you on Google Maps", "Google Profile and SEO", "google-profile/"),
        ("marketing", "Nobody knows you exist online", "Marketing", "marketing/"),
        ("lead-scraper", "You need more people to sell to", "Lead Scraper", "lead-scraper/"),
        ("ask", "Something else, or all of the above", "Just ask", "#contact"),
    ]
    legend_html = "".join(
        f'<li><a href="{href}">{sym(k)}<span class="problem">{e(prob)}</span><span class="service">{e(svc)} {ARROW_DOWN if href.startswith("#") else ARROW}</span></a></li>'
        for k, prob, svc, href in legend)

    prices = tide_rows([
        ("group", "AI Receptionist", "receptionist/"),
        ("Starter", "$197/mo", "Answers during the hours you pick, like after hours or weekends."),
        ("Pro", "$297/mo", "Answers every call, day or night."),
        ("Texter", "$47/mo", "No receptionist. Texts back every missed call. On its own, or added to Starter or Pro."),
        ("group", "Websites", "websites/"),
        ("Basic", "From $497", "One page, built from scratch. SEO included. 3 changes after launch."),
        ("Pro", "From $997", "Multiple pages: services, gallery, about. SEO included. 10 changes after launch."),
        ("group", "Google Profile and SEO", "google-profile/"),
        ("New profile", "$197 one time", "Created or claimed, verified, and in your name."),
        ("Profile fix", "From $57", "Starts with a free audit. Fixed price before any work."),
        ("Monthly upkeep", "$87/mo", "Review replies, new photos, updates, ongoing local SEO."),
        ("group", "Marketing", "marketing/"),
        ("Short-form video", "From $297/mo", "Edited and posted for you. Every plan starts with a short audit."),
        ("group", "Business Automation", "automation/"),
        ("Custom automation", "Quoted per task", "You know the full cost before anything starts."),
        ("group", "Lead Scraper", "lead-scraper/"),
        ("10 / 25 / 60 credits", "$25 / $55 / $120", "1 credit is 1 search, up to 20 leads. Prepaid, no subscription."),
    ])

    schema = [{
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Long Run Systems", "inLanguage": "en-US", "publisher": {"@id": BUSINESS_ID}},
            {"@type": ["ProfessionalService", "LocalBusiness"], "@id": BUSINESS_ID, "name": "Long Run Systems", "url": SITE + "/",
             "logo": SITE + "/assets/brand/icon-512.png", "image": SITE + "/assets/og.png",
             "description": "AI receptionists, websites, Google Profile and local SEO, video marketing, automation, and lead finding for local businesses.",
             "telephone": "+1-941-782-7673", "email": EMAIL,
             "address": {"@type": "PostalAddress", "addressLocality": "Sarasota", "addressRegion": "FL", "addressCountry": "US"},
             "geo": {"@type": "GeoCoordinates", "latitude": 27.3364, "longitude": -82.5307},
             "areaServed": [{"@type": "City", "name": "Sarasota"}, {"@type": "Country", "name": "United States"}],
             "priceRange": "$25-$997",
             "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Services", "itemListElement": [
                 {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": f"{SITE}/{u}"}} for n, u in [
                     ("AI Phone Receptionist", "receptionist/"), ("Custom Website Design", "websites/"),
                     ("Google Business Profile and Local SEO", "google-profile/"), ("Short-Form Video Marketing", "marketing/"),
                     ("Business Automation", "automation/"), ("Lead Scraper", "lead-scraper/")]]}},
        ]}]

    body = f'''<main id="main">
<section class="hero" aria-labelledby="hero-title">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1 id="hero-title">Never miss another customer.</h1>
      <p class="lede">AI receptionists, websites, and lead tools for local businesses.</p>
      <div class="hero-actions">
        <a class="btn" href="#contact">Tell me what you need {ARROW_DOWN}</a>
        <p class="hero-alt" style="margin:0">or hear the receptionist: <a class="text-link tnum" href="tel:{DEMO_TEL}">{DEMO}</a></p>
      </div>
    </div>
    <div class="hero-visual">
      <div class="chart">{hero_chart()}
        <p class="chart-title"><strong>Sarasota Bay</strong><span>Based in Sarasota, FL. Serving local businesses anywhere.</span></p>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="start-title">
  <div class="wrap split">
    <div class="sticky">
      <h2 id="start-title">Not sure where to start?</h2>
      <p class="lede" style="margin-top:16px">Find the problem. The fix is on the right.</p>
    </div>
    <ul class="legend" role="list">{legend_html}</ul>
  </div>
</section>

<section class="section ground-shoal" id="receptionist" aria-labelledby="receptionist-title">
  <div class="wrap split">
    <div class="service-copy">
      <h2 id="receptionist-title">AI Receptionist</h2>
      <p class="lede">It picks up when you can't. It answers questions, books the job, and texts you what happened.</p>
      <div class="service-actions"><a class="arrow-link" href="receptionist/">See the receptionist {ARROW}</a></div>
      <div class="demo">
        <p>Call the demo line and hear the receptionist for yourself.</p>
        <a class="demo-number" href="tel:{DEMO_TEL}" aria-label="Call the demo line at 941 977 8411"><span class="live" aria-hidden="true"></span>{DEMO}</a>
      </div>
      <p class="price-line">Starter <b>$197/mo</b> · Pro <b>$297/mo</b> · Month to month</p>
    </div>
    <div>
      <p class="sample-tag">Sample call</p>
      {call_list(short=True)}
    </div>
  </div>
</section>

<section class="section" id="websites" aria-labelledby="websites-title">
  <div class="wrap">
    <div class="head">
      <h2 id="websites-title">Websites</h2>
      <p class="lede">Built from scratch, around your business. Two I've built are below. Click either one to visit it.</p>
    </div>
    <div class="work">
      {work_item(p, "endurance", "Endurance Real Estate Advisors", "Website, client", "A site for a commercial real estate brokerage in New York City, covering tenant and landlord representation, the team, and market insights.", "https://endurance-rea.yusufjax1.workers.dev/")}
      {work_item(p, "tutoring", "Level Up Tutoring", "Website, concept", "A site for an online K-5 tutoring business I was planning, with subjects and a clear way to book.", "https://tutoring.yusufjax1.workers.dev/")}
    </div>
    <div class="service-actions" style="margin-top:40px">
      <a class="arrow-link" href="websites/">See websites {ARROW}</a>
      <p class="muted small" style="margin:0">Basic from $497 · Pro from $997 · Both start with a $100 deposit</p>
    </div>
  </div>
</section>

<section class="section ground-land" id="google-profile" aria-labelledby="gp-title">
  <div class="wrap split split--even">
    <div class="service-copy">
      <h2 id="gp-title">Show up when they search.</h2>
      <p class="lede">A complete Google Business Profile and local SEO put you in front of people searching for what you do nearby. Most customers check Google or Maps before they call anyone, and a missing or neglected profile sends them to a competitor.</p>
      <div class="service-actions"><a class="arrow-link" href="google-profile/">See Google Profile and SEO {ARROW}</a></div>
      <p class="price-line">New profile <b>$197</b> one time · Fix <b>from $57</b> · Upkeep <b>$87/mo</b></p>
    </div>
    <div class="mapstage">
      <div class="chart">{gp_chart()}</div>
      {listing()}
    </div>
  </div>
</section>

<section class="section" id="marketing" aria-labelledby="marketing-title">
  <div class="wrap clip-row">
    {clip(p)}
    <div class="service-copy">
      <h2 id="marketing-title">Marketing</h2>
      <p class="lede">Short videos of your work, edited and posted for you on YouTube Shorts, TikTok, Instagram, Facebook, and X. People hire the business they already recognize, and showing up in their feed every week is how you become it.</p>
      {platform_list()}
      <div class="service-actions" style="margin-top:26px"><a class="arrow-link" href="marketing/">See marketing {ARROW}</a><p class="muted small" style="margin:0">From $297/month</p></div>
    </div>
  </div>
</section>

<section class="section ground-shoal" aria-label="Automation and Lead Scraper">
  <div class="wrap pair">
    <div id="automation">
      <div class="service-copy">
        <h2>Business Automation</h2>
        <p class="lede">The busywork, off your plate.</p>
      </div>
      {inbox(6)}
      <div class="service-actions" style="margin-top:24px"><a class="arrow-link" href="automation/">See automation {ARROW}</a><p class="muted small" style="margin:0">Quoted per task</p></div>
    </div>
    <div id="lead-scraper">
      <div class="service-copy">
        <h2>Lead Scraper</h2>
        <p class="lede">Your next customers, already listed. Say who and where, and get back a list with the best ones flagged.</p>
      </div>
      {lead_table()}
      <div class="service-actions" style="margin-top:24px"><a class="arrow-link" href="lead-scraper/">See Lead Scraper {ARROW}</a><p class="muted small" style="margin:0">10 credits for $25</p></div>
    </div>
  </div>
</section>

<section class="section" id="prices" aria-labelledby="prices-title">
  <div class="wrap split">
    <div class="sticky">
      <h2 id="prices-title">What it costs</h2>
      <p class="lede" style="margin-top:16px">Every price on one page. Fixes after launch are always free.</p>
    </div>
    <div class="table-scroll"><table class="tide"><caption class="sr-only">Prices for every service</caption>
      <thead><tr><th scope="col">Service</th><th scope="col">Price</th><th scope="col">What you get</th></tr></thead>
      <tbody>{prices}</tbody></table></div>
  </div>
</section>

<section class="section ground-land" id="about" aria-labelledby="about-title">
  <div class="wrap about">
    <div>
      <h2 id="about-title" style="margin-bottom:22px">The person you talk to is the person doing the work.</h2>
      <p>I build phone answering, websites, and automations for small businesses, and I work directly with every client. The person you talk to is the person doing the work, from the first call to a fix you need a year later.</p>
      <p>I keep the scope small and the systems simple, because simple things keep running. I'm a high school student based in Sarasota, which keeps me quick and my prices fair, and I work with businesses anywhere.</p>
      <p style="margin:0"><a class="arrow-link" href="portfolio/">See the portfolio {ARROW}</a></p>
    </div>
    {photo(p, "sarasota-bay", [800, 1400], 1400, 933, "Sarasota Bay with the Ringling Bridge and boats at the docks", "Sarasota Bay, looking toward the Ringling Bridge", "(min-width: 960px) 50vw, 100vw")}
  </div>
</section>

{contact_section("home", "New inquiry from the home page")}
</main>
'''
    write("index.html", head(p, "Long Run Systems | Websites, SEO, Marketing & AI Answering",
                             "AI receptionists, websites, Google Profile and local SEO, video marketing, automation, and lead finding for local businesses. Set up once, running from then on.",
                             "", schema) + header(p, "") + body + footer(p))

def work_item(p, base, name, kind, desc, url):
    return f'''<article class="work-item">
  <a class="shot" href="{url}" target="_blank" rel="noopener" aria-label="Visit the {e(name)} site (opens in a new tab)">
    <figure class="inset"><img src="{p}assets/work/{base}-1200.webp" srcset="{p}assets/work/{base}-640.webp 640w, {p}assets/work/{base}-1200.webp 1200w" sizes="(min-width: 900px) 55vw, 100vw" width="1200" height="750" alt="The {e(name)} home page" loading="lazy" decoding="async"></figure>
  </a>
  <h3>{e(name)}</h3>
  <p class="kind">{e(kind)}</p>
  <p>{e(desc)}</p>
  <a class="arrow-link" href="{url}" target="_blank" rel="noopener">Visit site <span class="sr-only">(opens in a new tab)</span>{ARROW_OUT}</a>
</article>'''

# ================================================================ RECEPTIONIST
def receptionist():
    p = "../"
    faqs = [
        ("Does it sound robotic?", "Call the demo line and decide for yourself. It speaks naturally and handles interruptions. It knows your hours and prices. Most callers just get their answer and hang up."),
        ("What happens on calls it can't handle?", "It takes a message and texts it to you right away, with the caller's name, number, and what they need. You can also have certain calls transferred straight to your phone."),
        ("Do I keep my phone number?", "Your choice. Keep the number you have and forward calls to it, so nothing changes for your customers. Or get a new number just for the receptionist."),
        ("Can it cover only certain hours?", "Yes. The Starter plan answers during the hours you pick, like after hours or weekends, and calls come to you the rest of the time."),
        ("What is the Texter?", "A lighter option without the receptionist. When a call goes unanswered, it texts the caller back right away so they don't move on to the next business. Use it on its own, or add it to Starter or Pro."),
        ("Can I change what it says?", "Any time. New hours or a new service, tell me and it gets updated. There is no limit on that."),
        ("How long does setup take?", "Usually less than a week from our first call to answering real calls."),
        ("Is there a contract?", "No. It is month to month and you can cancel any time."),
    ]
    phone_obj = f'''<div class="phone" role="img" aria-label="A phone lock screen showing three missed calls and a voicemail with no message, Sunday evening">
  <div class="phone-screen">
    <p class="when">Sunday, March 9</p><p class="clock">9:52</p>
    <ul class="missed" role="list">
      <li><b>Missed call</b><span>9:41 PM</span><span>(555) 010-0119</span></li>
      <li><b>Voicemail</b><span>9:41 PM</span><span>0:03, no message</span></li>
      <li><b>Missed call</b><span>6:17 PM</span><span>(555) 010-0173</span></li>
      <li><b>Missed call</b><span>2:05 PM</span><span>(555) 010-0128</span></li>
    </ul>
  </div>
</div>'''
    alt = f'<p class="hero-alt" style="margin:0">or call it now: <a class="text-link tnum" href="tel:{DEMO_TEL}">{DEMO}</a></p>'
    body = f'''<main id="main">
{page_hero("Every call. Every time.", "A missed call is a job that goes to whoever picks up next. This answers every one, at 2am, on Sundays, and while you're already on the phone.", f"Try a call: {DEMO}", f"tel:{DEMO_TEL}", phone_obj, "")}

<section class="section" aria-labelledby="missed-title">
  <div class="wrap split">
    <div>
      <h2 id="missed-title" style="margin-bottom:28px">A missed call is a missed job.</h2>
      {photo(p, "detail-polish", [480, 900], 900, 1125, "Two hands holding a polisher against the hood of a white car", "Hands full, phone ringing", "(min-width: 960px) 32vw, 100vw")}
    </div>
    <ul class="points" role="list">
      <li><b>Callers don't wait.</b>Plenty of people who reach voicemail hang up and call the next business on the list. They rarely call back.</li>
      <li><b>You can't always pick up.</b>On a job or after hours, the phone rings at the worst times. It isn't your fault.</li>
      <li><b>A front desk is expensive.</b>Hiring someone to answer costs thousands a month, and they still go home at five.</li>
    </ul>
  </div>
</section>

<section class="section ground-shoal" aria-labelledby="desk-title">
  <div class="wrap split">
    <div class="sticky">
      <h2 id="desk-title">Like a front desk that never leaves.</h2>
      <p class="lede" style="margin-top:16px">One call, start to finish, and what it was doing at each point.</p>
      <div class="demo"><p>Hear it for yourself.</p><a class="demo-number" href="tel:{DEMO_TEL}" aria-label="Call the demo line at 941 977 8411"><span class="live" aria-hidden="true"></span>{DEMO}</a></div>
    </div>
    <div>
      <p class="sample-tag">Sample call</p>
      {call_list()}
      <p class="fine">And when it can't help, it texts you the caller's name, number, and what they need, right away.</p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="week-title">
  <div class="wrap process">
    <p class="figure">24/7<small>once it's live</small></p>
    <div>
      <h2 id="week-title" style="margin-bottom:18px">Live within a week.</h2>
      <p>Monday we talk for fifteen minutes about your hours, services, and prices. By Thursday you call it yourself and hear what your customers will hear. The week after, it answers them.</p>
      <p class="small">Keep your number and forward calls to it, or get a new number just for it.</p>
    </div>
  </div>
</section>

<section class="section ground-land" id="pricing" aria-labelledby="pricing-title">
  <div class="wrap">
    <div class="head"><h2 id="pricing-title">Pick how much it covers.</h2></div>
    <div class="plans" style="--cols:3">
      <div class="plan"><h3>Starter</h3><p class="amount">$197<small>/month</small></p><p class="for">Answers during the hours you pick, like after hours or weekends.</p>
        <ul class="ticks" role="list"><li>Covers the hours you choose</li><li>Books straight into your calendar</li><li>Text confirmations and email summaries</li><li>Updates whenever you need them</li></ul></div>
      <div class="plan"><h3>Pro</h3><p class="amount">$297<small>/month</small></p><p class="for">Answers every call, day or night.</p>
        <ul class="ticks" role="list"><li>Answers every call, any hour</li><li>Books straight into your calendar</li><li>Text confirmations and email summaries</li><li>Updates whenever you need them</li></ul></div>
      <div class="plan"><h3>Texter</h3><p class="amount">$47<small>/month</small></p><p class="for">No receptionist. When you miss a call, it texts the caller back so they don't move on.</p>
        <ul class="ticks" role="list"><li>Texts back every missed call</li><li>Works with your current number</li><li>Use it on its own, or add it to Starter or Pro</li></ul></div>
    </div>
    <p class="fine">Month to month, cancel any time. Live within a week, fixes always free.</p>
  </div>
</section>

{faq_block("faq-title", faqs)}
{contact_section("receptionist", "New inquiry from the receptionist page")}
</main>
'''
    desc = "An AI receptionist that answers every call, books jobs into your calendar, and follows up. For local businesses."
    schema = [service_schema("AI Phone Receptionist", "receptionist/", desc, [
        {"name": "Starter", "price": "197.00", "description": "Answers during the hours you pick. Billed monthly."},
        {"name": "Pro", "price": "297.00", "description": "Answers every call, day or night. Billed monthly."},
        {"name": "Texter", "price": "47.00", "description": "Texts back every missed call. Billed monthly."}]),
        faq_schema(faqs), crumbs("AI Receptionist", "receptionist/")]
    write("receptionist/index.html", head(p, "AI Phone Receptionist & 24/7 Answering | Long Run Systems", desc, "receptionist/", schema) + header(p, "receptionist") + body + footer(p))

# ================================================================ WEBSITES
def websites():
    p = "../"
    faqs = [
        ("How fast does a site get built?", "A Basic site takes about a week. A Pro site takes two to three weeks."),
        ("Basic or Pro?", "If you need one place for customers to find you and reach you, Basic. If you want separate pages for your services or a gallery of your work, Pro. Not sure? Ask and I'll tell you honestly."),
        ("What if I don't like it?", "You don't pay the full price to find out. Both plans start with a $100 deposit. I build the site and show it to you. If you want it, you pay the rest, like $397 more on a $497 Basic site or $897 more on a $997 Pro one. If you don't, you owe nothing else. I keep the $100 for the work and we part ways."),
        ("What counts as a change after launch?", "New content or design edits, like a new photo or a different layout. Basic includes 3, Pro includes 10."),
        ("What if something breaks?", "Tell me and I fix it, at no charge. Fixes never count as one of your changes."),
        ("What does the deposit cover?", "The $100 deposit gets your build started. The rest is only due once you've seen the finished site and decided you want it."),
    ]
    visual = f'''<div class="phones" style="padding-bottom:var(--section)">
  <a href="https://endurance-rea.yusufjax1.workers.dev/" target="_blank" rel="noopener" class="phone phone--shot"><img src="{p}assets/work/endurance-phone.webp" width="390" height="700" alt="The Endurance Real Estate Advisors site on a phone, a client site I built" fetchpriority="high"></a>
  <a href="https://tutoring.yusufjax1.workers.dev/" target="_blank" rel="noopener" class="phone phone--shot"><img src="{p}assets/work/tutoring-phone.webp" width="390" height="700" alt="The Level Up Tutoring site on a phone, a concept site I built"></a>
</div>'''
    serp = f'''<div class="serp" role="img" aria-label="Sample search results for plumber near me: a clear, current site above an outdated one">
  <p class="sample-tag">Sample search</p>
  <div class="serp-q">{SEARCH_ICON}plumber near me</div>
  <div class="serp-item"><p class="url">gulfsideplumbing.com</p><p class="t">Gulfside Plumbing | Same-Day Repairs</p><p class="d">Leaks, water heaters, drains. Call or book online in a minute.</p></div>
  <div class="serp-item serp-item--old"><p class="url">yourbusiness-fl.net</p><p class="t">Welcome to Our Website!!</p><p class="d">Serving the area since 1998. Page under construction. Call for prices. © 2014</p></div>
</div>'''
    body = f'''<main id="main">
{page_hero("Look like you mean it.", "Customers look you up before they call, and an outdated site makes you look smaller than you are. Built from scratch around your business, live in about a week.", "See sites I've built", "#work", visual)}

<section class="section ground-shoal" aria-labelledby="lookup-title">
  <div class="wrap split split--even">
    <div>
      <h2 id="lookup-title" style="margin-bottom:28px">People look you up before they call.</h2>
      <ul class="points" role="list">
        <li><b>First impressions happen online.</b>Customers search for you before they pick up the phone. What they find decides whether they call.</li>
        <li><b>No site looks like no business.</b>Without a website, or with an outdated one, you look smaller than you really are.</li>
        <li><b>A social page isn't enough.</b>Facebook is a start. A real site puts your services and a way to reach you in one place.</li>
      </ul>
    </div>
    <div>{serp}</div>
  </div>
</section>

<section class="section" id="work" aria-labelledby="work-title">
  <div class="wrap">
    <div class="head"><h2 id="work-title">Sites I've built</h2><p class="lede">Click either one to visit it.</p></div>
    <div class="work">
      {work_item(p, "endurance", "Endurance Real Estate Advisors", "Website, client", "A site for a commercial real estate brokerage in New York City, covering tenant and landlord representation, the team, and market insights.", "https://endurance-rea.yusufjax1.workers.dev/")}
      {work_item(p, "tutoring", "Level Up Tutoring", "Website, concept", "A site for an online K-5 tutoring business I was planning, with subjects and a clear way to book.", "https://tutoring.yusufjax1.workers.dev/")}
    </div>
  </div>
</section>

<section class="section ground-land" aria-labelledby="week-title">
  <div class="wrap process">
    <p class="figure">7 days<small>start to finish, for a Basic site</small></p>
    <div>
      <h2 id="week-title" style="margin-bottom:18px">About a week, start to finish.</h2>
      <p>You tell me about the business on one short call. A few days later you see the first version and tell me what to change. About a week in, it's live.</p>
      <p class="small">If anything ever breaks, tell me and it gets fixed quickly, at no charge.</p>
    </div>
  </div>
</section>

<section class="section" id="pricing" aria-labelledby="pricing-title">
  <div class="wrap">
    <div class="head"><h2 id="pricing-title">Two ways to start.</h2></div>
    <div class="plans" style="--cols:2">
      <div class="plan"><h3>Basic</h3><p class="amount">From $497</p><p class="for">A single page with everything a customer needs to find you and get in touch.</p>
        <ul class="ticks" role="list"><li>One page, built from scratch</li><li>Works on every phone and screen</li><li>Contact form or click to call</li><li>SEO included</li><li>3 changes after launch</li></ul></div>
      <div class="plan"><h3>Pro</h3><p class="amount">From $997</p><p class="for">A full multi-page site with room to show your services, your work, and your story.</p>
        <ul class="ticks" role="list"><li>Multiple pages, built from scratch</li><li>Service, gallery, and about pages</li><li>Contact forms and booking links</li><li>SEO included</li><li>10 changes after launch</li></ul></div>
    </div>
    <p class="fine">Both plans start with a $100 deposit. You pay the rest only if you want the finished site. Changes cover new content and design edits. If something breaks, fixing it is always free and never counts as a change.</p>
  </div>
</section>

<section class="section ground-shoal" aria-labelledby="get-title">
  <div class="wrap split">
    <div><h2 id="get-title">What you actually get.</h2><p class="lede" style="margin-top:16px">On both plans, without paying extra.</p></div>
    <ul class="feature-list" role="list">
      <li><h3>Built from scratch.</h3><p>No templates. Designed around your business and the people who call you.</p></li>
      <li><h3>Works on every screen.</h3><p>Built for phones first, then tablets and desktops.</p></li>
      <li><h3>Loads fast.</h3><p>Light pages that open quickly, even on a weak signal.</p></li>
      <li><h3>Easy to reach.</h3><p>Click to call and a contact form, so visitors can get in touch in one tap.</p></li>
      <li style="grid-column:1/-1"><h3>SEO included.</h3><p>Page titles, meta descriptions, and headings written for search, fast load times, a mobile layout, and structured business info, so search engines understand what you do and where.</p></li>
    </ul>
  </div>
</section>

{faq_block("faq-title", faqs)}
{contact_section("websites", "New inquiry from the websites page")}
</main>
'''
    desc = "Professional websites built from scratch for local businesses. Basic from $497, Pro from $997, SEO included."
    schema = [service_schema("Custom Website Design", "websites/", desc, [
        {"name": "Basic", "price": "497.00", "description": "One page, built from scratch. SEO included."},
        {"name": "Pro", "price": "997.00", "description": "Multi-page site. SEO included."}]),
        faq_schema(faqs), crumbs("Websites", "websites/")]
    write("websites/index.html", head(p, "Custom Websites for Small Business, From $497 | Long Run Systems", desc, "websites/", schema) + header(p, "websites") + body + footer(p))

# ================================================================ GOOGLE PROFILE
def google_profile():
    p = "../"
    faqs = [
        ("Is a Google Business Profile free?", "Yes. Google doesn't charge for the profile itself. You're paying for the setup work and, if you want it, for keeping it active each month."),
        ("Why do I have to verify it myself?", "Google confirms that the owner is the one asking, usually by a short video of your business or a postcard with a code. I can't do that step for you, but I'll tell you exactly what to do."),
        ("Do I need a website?", "No. A profile works on its own, and a lot of customers call straight from it. If you have a site, it gets linked."),
        ("Can you get me to the top of the map?", "Nobody can honestly promise a spot. A complete, active profile with real reviews is what Google rewards, and that's what this sets up. Where you land also depends on distance and competition."),
        ("What does the SEO part involve?", "Making sure Google understands what you do and where. Your profile, website, and other listings show the same name, address, phone, and services, your categories and descriptions match how people search, and the profile stays active. That's what helps you show up when someone nearby searches for what you do."),
        ("Will you write reviews for me?", "No. Fake reviews break Google's rules and can get a profile suspended. You get a link and a QR code that make it easy for real customers to leave one."),
        ("What does the free audit cover?", "We look at your current profile together, what's missing, what's wrong, and what's working. Then you get a fixed price for the fix, and you can say no."),
        ("Who owns the profile?", "You do. It's set up under your Google account, and I'm added as a manager. If you ever stop the monthly upkeep, everything stays yours."),
    ]
    visual = f'<div class="mapstage" style="margin-bottom:var(--section)"><div class="chart">{gp_chart()}</div>{listing()}</div>'
    bad = '''<div class="listing" style="box-shadow:none" role="img" aria-label="A sample half-finished profile: no hours, few details, and a prompt to claim it">
  <p class="sample-tag">Sample, half finished</p>
  <p class="listing-name">Your Business</p>
  <p class="meta">Contractor · Hours not listed</p>
  <div class="listing-actions" aria-hidden="true"><span>Call</span><span>Directions</span></div>
  <p style="margin:0;font-weight:700;color:#1a4fb0">Own this business? Claim it</p>
</div>'''
    body = f'''<main id="main">
{page_hero("Show up on the map.", "When someone searches for what you do nearby, Google shows a map and three businesses. A complete profile, backed by local SEO, is how you become one of them.", "Get a free audit", "#contact", visual)}

<section class="section ground-shoal" aria-labelledby="half-title">
  <div class="wrap split split--even">
    <div>
      <h2 id="half-title" style="margin-bottom:28px">Most profiles are half finished.</h2>
      <ul class="points" role="list">
        <li><b>It's often the first thing people see.</b>Before your website, before they call, there's the box with your hours, photos, and reviews.</li>
        <li><b>Empty profiles get skipped.</b>No photos, no hours, and three reviews from 2019 next to a competitor with everything filled in.</li>
        <li><b>Google may already have one for you.</b>Unclaimed listings get built from whatever Google finds, wrong hours and old numbers included.</li>
      </ul>
    </div>
    <div>{bad}</div>
  </div>
</section>

<section class="section" aria-labelledby="filled-title">
  <div class="wrap split">
    <div class="sticky"><h2 id="filled-title">Everything filled in.</h2><p class="lede" style="margin-top:16px">What the setup covers. The SEO is part of the same job: getting you found when people search for what you do in your area. Fixing an existing profile covers the same list, starting from what's already there.</p></div>
    <ul class="feature-list" role="list">
      <li><h3>Claimed and verified.</h3><p>The profile is set up under your account, so you own it, and stays yours if we ever stop working together.</p></li>
      <li><h3>The right categories.</h3><p>The main category decides which searches you show up for, so it's chosen carefully, with the right extras.</p></li>
      <li><h3>Hours, area, and services.</h3><p>Your hours, the area you serve, and a service list written the way customers actually search.</p></li>
      <li><h3>Photos and description.</h3><p>Real photos of your work and a description that says what you do and where, in plain words.</p></li>
      <li><h3>Local SEO.</h3><p>Your name, address, phone, and services match across the profile, your website, and other listings, so Google trusts what it sees and shows you for searches in your area.</p></li>
      <li><h3>A way to get reviews.</h3><p>A short review link and a QR code you can text or print, so happy customers can leave one in a few taps.</p></li>
    </ul>
  </div>
</section>

<section class="section ground-land" aria-labelledby="real-title">
  <div class="wrap process">
    <p class="figure">Maps<small>Search and Maps, in your area</small></p>
    <div>
      <h2 id="real-title" style="margin-bottom:18px">Now you're a real business.</h2>
      <p>We start with a free look at what Google already shows for your business. Within a few days the profile is built out. You do one quick verification with Google, and it goes live.</p>
      <p class="small">Google verifies the owner directly, usually by a short video or a postcard. That's the one step only you can do, and I'll walk you through it.</p>
    </div>
  </div>
</section>

<section class="section" id="pricing" aria-labelledby="pricing-title">
  <div class="wrap">
    <div class="head"><h2 id="pricing-title">Start fresh, or fix what's there.</h2></div>
    <div class="plans" style="--cols:3">
      <div class="plan"><h3>New profile</h3><p class="amount">$197<small>one time</small></p><p class="for">For a business with no profile, or one that was never claimed.</p>
        <ul class="ticks" role="list"><li>Profile created or claimed, verified, and in your name</li><li>Description written, categories and services chosen</li><li>Photos gathered, selected, and uploaded for you</li><li>Hours, service area, and contact details set up correctly</li><li>Basic local SEO, so the profile matches your website and other listings</li><li>Review link and QR code</li></ul></div>
      <div class="plan"><h3>Profile fix</h3><p class="amount">From $57</p><p class="for">For a profile you already have that's out of date or half done.</p>
        <ul class="ticks" role="list"><li>Starts with a free audit together</li><li>You get a fixed price before any work</li><li>Everything a new profile includes</li></ul></div>
      <div class="plan"><h3>Monthly upkeep</h3><p class="amount">$87<small>/month</small></p><p class="for">Add it to either one. Keeps the profile active and current.</p>
        <ul class="ticks" role="list"><li>A reply to every review</li><li>New photos added regularly to keep the profile active</li><li>Updates posted to the profile</li><li>Hours, services, and details kept current</li><li>Ongoing local SEO to hold and improve your spot in Google Search and Maps</li><li>Month to month, cancel any time</li></ul></div>
    </div>
    <p class="fine">Available on its own. You don't need a website or any other service from me.</p>
  </div>
</section>

{faq_block("faq-title", faqs)}
{contact_section("google-profile", "New inquiry from the Google Profile page")}
</main>
'''
    desc = "Google Business Profile setup, monthly upkeep, and local SEO, so people searching for what you do in your area find you on Search and Maps."
    schema = [service_schema("Google Business Profile and Local SEO", "google-profile/", desc, [
        {"name": "New profile", "price": "197.00"}, {"name": "Profile fix", "price": "57.00", "description": "Starting price"},
        {"name": "Monthly upkeep", "price": "87.00", "description": "Billed monthly"}]),
        faq_schema(faqs), crumbs("Google Profile and SEO", "google-profile/")]
    write("google-profile/index.html", head(p, "Google Profile and SEO for Local Businesses | Long Run Systems", desc, "google-profile/", schema) + header(p, "google-profile") + body + footer(p))

# ================================================================ MARKETING
def marketing():
    p = "../"
    faqs = [
        ("What do I need to send?", "Phone footage of your work. Raw clips are fine."),
        ("How much footage?", "It depends on the plan. The audit sets it."),
        ("Do I need my own accounts?", "Yes, I post to your accounts. I can set up any that are missing."),
        ("Is there a contract?", "No. Month to month."),
        ("What if I run out of footage?", "We work it out. Photos and older clips can fill gaps."),
    ]
    visual = f'<div class="clip-row" style="padding-bottom:var(--section)">{clip(p)}{platform_list()}</div>'
    acct = '''<div class="acct" role="img" aria-label="A sample neglected social account: 3 posts, 41 followers, last post 8 months ago">
  <p class="sample-tag">Sample account</p>
  <p class="handle">yourbusiness</p><p class="stats">3 posts · 41 followers</p>
  <div class="acct-grid"><span></span><span></span><span></span><span></span><span></span><span></span></div>
  <p class="stale">Last post 8 months ago</p>
</div>'''
    body = f'''<main id="main">
{page_hero("Be the one they've seen before.", "People hire the business they already recognize. Send me footage of your work, and I turn it into short videos posted everywhere your customers scroll.", "Start with an audit", "#contact", visual)}

<section class="section ground-shoal" aria-labelledby="nobody-title">
  <div class="wrap split split--even">
    <div>
      <h2 id="nobody-title" style="margin-bottom:28px">Good work nobody sees.</h2>
      <ul class="points" role="list">
        <li><b>People hire who they recognize.</b>When someone needs your kind of work, the name they've already seen a few times is the one they call.</li>
        <li><b>Your best marketing is already happening.</b>Every job you finish is a short video waiting to be made. It just never gets filmed, edited, or posted.</li>
        <li><b>Posting takes time you don't have.</b>Editing clips and keeping five accounts active is a job of its own, so the accounts go quiet.</li>
      </ul>
    </div>
    <div>{acct}</div>
  </div>
</section>

<section class="section" aria-labelledby="film-title">
  <div class="wrap split">
    <div class="sticky"><h2 id="film-title">You film. I do the rest.</h2><p class="lede" style="margin-top:16px">Short-form video, managed for you. You send raw footage, photos, or clips of your work, and I take it from there.</p></div>
    <ul class="feature-list" role="list">
      <li><h3>Edited for you.</h3><p>Raw clips cut down, trimmed, captioned, and sized for vertical video.</p></li>
      <li><h3>Posted everywhere.</h3><p>YouTube Shorts, TikTok, Instagram, Facebook, and X, all from the same footage.</p></li>
      <li><h3>On a schedule.</h3><p>Videos go out on set days, so your accounts stay active without you thinking about it.</p></li>
      <li><h3>Your accounts.</h3><p>Everything posts to accounts you own. Any that are missing get set up.</p></li>
      <li><h3>Nothing to learn.</h3><p>You record on your phone and send it over. No editing apps, no posting.</p></li>
    </ul>
  </div>
</section>

<section class="section ground-land" aria-labelledby="footage-title">
  <div class="wrap process">
    <p class="figure">Shorts<small>vertical, captioned, posted on set days</small></p>
    <div>
      <h2 id="footage-title" style="margin-bottom:18px">Footage in, videos out.</h2>
      <p>We start with an audit, a short call about your business, your accounts, and what you want from marketing. Then you send footage, clips of your work shot on your phone. I edit and post, on a set schedule, across all five platforms.</p>
      <p class="small">No editing or posting on your end. Raw clips are fine.</p>
    </div>
  </div>
</section>

<section class="section" id="pricing" aria-labelledby="pricing-title">
  <div class="wrap">
    <div class="head"><h2 id="pricing-title">Sized to your business.</h2></div>
    <div class="plans" style="--cols:2">
      <div class="plan"><h3>Marketing</h3><p class="amount">From $297<small>/month</small></p><p class="for">Plans vary with how many videos, how often, and which platforms. Every plan starts with a short audit to set the scope and the exact price.</p>
        <ul class="ticks" role="list"><li>Short audit to set the scope</li><li>Editing and posting included</li><li>Posted to your own accounts</li><li>You supply the raw footage</li><li>Month to month</li></ul></div>
      <div class="plan"><h3>Example: the top of the range</h3><p class="amount">Priced at the audit</p><p class="for">The most a plan covers, for a business that wants to show up every day.</p>
        <ul class="ticks" role="list"><li>Up to one video per day</li><li>All five platforms</li><li>Editing and posting included</li><li>You supply the raw footage</li></ul></div>
    </div>
    <p class="fine">You send the footage. I handle everything after that.</p>
  </div>
</section>

{faq_block("faq-title", faqs)}
{contact_section("marketing", "New inquiry from the marketing page")}
</main>
'''
    desc = "Short-form video marketing for local businesses. Send footage of your work, and it gets edited and posted to YouTube Shorts, TikTok, Instagram, Facebook, and X. From $297/month."
    schema = [service_schema("Short-Form Video Marketing", "marketing/", desc, [{"name": "Marketing", "price": "297.00", "description": "Starting monthly price"}]),
              faq_schema(faqs), crumbs("Marketing", "marketing/")]
    write("marketing/index.html", head(p, "Short-Form Video Marketing for Local Businesses | Long Run Systems", desc, "marketing/", schema) + header(p, "marketing") + body + footer(p))

# ================================================================ AUTOMATION
def automation():
    p = "../"
    faqs = [
        ("What kinds of tasks can be automated?", "Quotes, follow-ups, scheduling, and data entry are the most common. Beyond those, anything you do the same way over and over is worth asking about. If you can explain the steps, there is a good chance it can run on its own."),
        ("What tools does it work with?", "Usually the ones you already use, like email, text messages, spreadsheets, calendars, and online forms. Tell me what you use and I'll tell you if it works."),
        ("How long does it take?", "Simple tasks can be running within days. Bigger ones take longer, and you get a timeline with the quote."),
        ("What if it stops working?", "Tell me and I fix it, at no charge."),
        ("Do I have to change how I work?", "No. The point is to fit around how you already work, not the other way around."),
    ]
    visual = f'<div style="padding-bottom:var(--section)">{inbox(7)}</div>'
    body = f'''<main id="main">
{page_hero("Again. And again. And again.", "The same task forty times a week is most of a workday spent retyping what you already know. If it repeats the same way every time, it can run without you.", "Describe the task", "#contact", visual)}

<section class="section ground-shoal" aria-labelledby="worth-title">
  <div class="wrap split">
    <div><h2 id="worth-title">Your time is worth more than this.</h2></div>
    <ul class="points" role="list">
      <li><b>Small tasks add up.</b>Ten minutes, forty times a week, is most of a workday gone to typing the same thing again.</li>
      <li><b>Things slip through.</b>When you're busy, follow-ups get forgotten and quotes go out late. An automation doesn't forget.</li>
      <li><b>It costs less than hiring.</b>It does one job the same way every time, without adding someone to payroll.</li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="itself-title">
  <div class="wrap split">
    <div class="sticky"><h2 id="itself-title">Work that does itself.</h2><p class="lede" style="margin-top:16px">These are the common ones. If you have something else in mind, ask. Most repeat work can be automated.</p></div>
    <ul class="feature-list" role="list">
      <li><h3>Quotes.</h3><p>A customer fills out a form and gets a priced quote back, without you typing it up.</p></li>
      <li><h3>Follow-ups.</h3><p>Reminders after a quote and check-ins with customers who went quiet.</p></li>
      <li><h3>Scheduling.</h3><p>Bookings and reschedules, without the back and forth.</p></li>
      <li><h3>Data entry.</h3><p>Information moves between your forms and spreadsheets on its own.</p></li>
    </ul>
  </div>
</section>

<section class="section ground-land" aria-labelledby="once-title">
  <div class="wrap process">
    <p class="figure">40×<small>the same task, every week</small></p>
    <div>
      <h2 id="once-title" style="margin-bottom:18px">Tell me once. It runs from then on.</h2>
      <p>Tell me the task and how often you do it. I tell you straight whether it can be automated and what it costs. Then it runs, and if it ever breaks, I fix it.</p>
      <p class="small">If something can't be automated, I'll say so before you spend anything.</p>
    </div>
  </div>
</section>

<section class="section" id="pricing" aria-labelledby="pricing-title">
  <div class="wrap split">
    <div><h2 id="pricing-title">Priced per task.</h2></div>
    <div class="quote">
      <h3>Custom automation</h3><p class="quote-price">Quoted after a short call</p><p>Every task is different, so the price is too. You know the full cost before anything starts.</p>
      <a class="btn" href="#contact">Describe the task {ARROW_DOWN}</a>
    </div>
  </div>
</section>

{faq_block("faq-title", faqs)}
{contact_section("automation", "New inquiry from the automation page", ground="ground-shoal")}
</main>
'''
    desc = "Custom automations for quotes, follow-ups, scheduling, and data entry. For local businesses."
    schema = [service_schema("Business Automation", "automation/", desc, None), faq_schema(faqs), crumbs("Business Automation", "automation/")]
    write("automation/index.html", head(p, "Business Automation for Quotes & Follow-Ups | Long Run Systems", desc, "automation/", schema) + header(p, "automation") + body + footer(p))

# ================================================================ LEAD SCRAPER
def lead_scraper():
    p = "../"
    faqs = [
        ("Where does the lead data come from?", "From official sources like the Google Places API. Despite the name, it doesn't do unauthorized scraping."),
        ("What details does each lead include?", "Name, phone number, address, rating, review count, and website, when the business has them listed."),
        ("What makes a lead high-potential?", "Signs a business could use what you sell, like having no website or a low review count. Those get flagged so you can start with them."),
        ("Does it contact leads for me?", "No. It finds and organizes leads. Calling, texting, or emailing them is up to you."),
        ("How do I use it?", "Through a simple dashboard, or by messaging a Telegram bot. Use whichever is easier for you."),
        ("Can I use the list in my own tools?", "Yes. Export any list to CSV and open it in Excel or whatever you already use."),
        ("How is Lead Scraper billed?", "With credits you buy up front. One credit is one search, and a search returns up to 20 leads. Credits don't expire at the end of the month, and there is no subscription."),
    ]
    visual = f'<div style="padding-bottom:var(--section)">{lead_table()}</div>'
    sheet = '''<div class="sheet" role="img" aria-label="A messy spreadsheet of leads with duplicates, missing numbers and scribbled notes">
<p class="sheet-name" style="margin:0">leads_FINAL_v3 (2).xlsx</p>
<table><thead><tr><th></th><th>Business</th><th>Phone</th><th>Notes</th></tr></thead><tbody>
<tr><td>1</td><td>Bayside Roofing</td><td>(555) 010-0118</td><td class="scrawl">called, no answer</td></tr>
<tr><td>2</td><td>Coastal Pool Care</td><td></td><td class="scrawl">find number??</td></tr>
<tr><td>3</td><td>Bayside Roofing</td><td>(555) 010-0118</td><td class="scrawl">dupe?</td></tr>
<tr><td>4</td><td>Palm Lawn &amp; Garden</td><td>(555) 010-0127</td><td class="scrawl">call back Tues</td></tr>
<tr><td>5</td><td>Keys Plumbing</td><td>(555) 010-0193</td><td></td></tr>
<tr><td>6</td><td></td><td></td><td></td></tr>
</tbody></table></div>'''
    credits = [("10 credits", "$25", "$2.50 per search.", "Up to 200 leads"), ("25 credits", "$55", "$2.20 per search.", "Up to 500 leads"), ("60 credits", "$120", "$2.00 per search.", "Up to 1,200 leads")]
    plans = "".join(f'<div class="plan"><h3>{n}</h3><p class="amount">{pr}</p><p class="for">{per}</p><ul class="ticks" role="list"><li>{up}</li><li>Flagged leads, tracking, and CSV export</li><li>Dashboard and Telegram bot access</li></ul></div>' for n, pr, per, up in credits)
    body = f'''<main id="main">
{page_hero("Know who to call next.", "Finding who to call takes longer than calling them. Lead Scraper builds the list, so you start the day with businesses to work through instead of a search to run.", "Start finding leads", "#contact", visual)}

<section class="section ground-shoal" aria-labelledby="eats-title">
  <div class="wrap split split--even">
    <div>
      <h2 id="eats-title" style="margin-bottom:28px">Finding leads eats your day.</h2>
      <ul class="points" role="list">
        <li><b>Searching by hand is slow.</b>Looking up businesses one at a time and copying numbers into a spreadsheet takes hours.</li>
        <li><b>Not every lead is worth a call.</b>Without a way to sort them, a business that already has everything gets the same time as one that needs you.</li>
        <li><b>Leads get lost.</b>Notes in your phone and half-finished sheets make it easy to forget who you called.</li>
      </ul>
    </div>
    <div><p class="sample-tag">Sample, made-up businesses</p>{sheet}</div>
  </div>
</section>

<section class="section" aria-labelledby="legwork-title">
  <div class="wrap split">
    <div class="sticky"><h2 id="legwork-title">A lead list without the legwork.</h2><p class="lede" style="margin-top:16px">Describe who you want, like roofers in Venice, FL. That is the whole search.</p></div>
    <ul class="feature-list" role="list">
      <li><h3>It finds them.</h3><p>Matching local businesses come back with name, phone, address, rating, review count, and website.</p></li>
      <li><h3>It flags the best ones.</h3><p>Businesses with no website or few reviews are marked as high-potential, so you know where to start.</p></li>
      <li><h3>You track every lead.</h3><p>Mark where each one stands as you work through the list, so nothing falls through the cracks.</p></li>
      <li><h3>It exports to CSV.</h3><p>Download any list and open it in Excel or the tools you already use.</p></li>
      <li style="grid-column:1/-1"><h3>Dashboard or Telegram.</h3><p>Use the simple dashboard, or message the Telegram bot and get leads back in the chat.</p></li>
    </ul>
  </div>
</section>

<section class="section ground-land" aria-labelledby="once-title">
  <div class="wrap process">
    <p class="figure">20<small>leads per search, at most</small></p>
    <div>
      <h2 id="once-title" style="margin-bottom:18px">Describe it once. Get a list back.</h2>
      <p>Type roofers in Venice, FL. Up to twenty businesses come back with the best ones flagged. Work through them, and export whenever you need the list somewhere else.</p>
    </div>
  </div>
</section>

<section class="section" id="pricing" aria-labelledby="pricing-title">
  <div class="wrap">
    <div class="head"><h2 id="pricing-title">Leads on demand.</h2><p class="lede">1 credit is 1 search, and a search returns up to 20 leads. A search uses one credit whether it returns three leads or twenty.</p></div>
    <div class="plans" style="--cols:3">{plans}</div>
    <p class="fine">Prepaid credits, no subscription. Lead Scraper finds and organizes leads. Reaching out to them is up to you.</p>
  </div>
</section>

{faq_block("faq-title", faqs)}
{contact_section("lead-scraper", "New inquiry from the Lead Scraper page")}
</main>
'''
    desc = "Lead Scraper finds local businesses that match who you want to reach, flags high-potential leads, and exports to CSV."
    schema = [{"@context": "https://schema.org", "@type": "Product", "@id": SITE + "/lead-scraper/#product", "name": "Lead Scraper", "url": SITE + "/lead-scraper/",
               "description": "Finds local businesses that match who you want to reach, flags high-potential leads, and exports to CSV. Prepaid search credits, no subscription.",
               "brand": {"@type": "Brand", "name": "Long Run Systems"},
               "offers": [{"@type": "Offer", "name": n, "price": pr.strip("$") + ".00", "priceCurrency": "USD", "url": SITE + "/lead-scraper/", "seller": {"@id": BUSINESS_ID}} for n, pr, _, _ in credits]},
              faq_schema(faqs), crumbs("Lead Scraper", "lead-scraper/")]
    write("lead-scraper/index.html", head(p, "Lead Scraper: Local Business Lead Finder | Long Run Systems", desc, "lead-scraper/", schema) + header(p, "lead-scraper") + body + footer(p))

# ================================================================ PORTFOLIO
def portfolio():
    p = "../"
    demo = f'''<div class="phones" style="padding-bottom:var(--section)">
  <a href="https://endurance-rea.yusufjax1.workers.dev/" target="_blank" rel="noopener" class="phone phone--shot"><img src="{p}assets/work/endurance-phone.webp" width="390" height="700" alt="The Endurance Real Estate Advisors site on a phone, a client site I built" fetchpriority="high"></a>
  <a href="https://tutoring.yusufjax1.workers.dev/" target="_blank" rel="noopener" class="phone phone--shot"><img src="{p}assets/work/tutoring-phone.webp" width="390" height="700" alt="The Level Up Tutoring site on a phone, a concept site I built"></a>
</div>'''
    body = f'''<main id="main">
{page_hero("Portfolio.", "Everything here is running, not a mockup. Call the demo line and hear the receptionist for yourself, or look through sites I've built.", "Start a conversation", "#contact", demo)}

<section class="section ground-shoal" aria-labelledby="demo-title">
  <div class="wrap split">
    <div>
      <p class="kind" style="font-weight:700;color:var(--ink-2);margin-bottom:8px">AI receptionist, live</p>
      <h2 id="demo-title">Blue Jay Mobile Detail</h2>
    </div>
    <div>
      <p class="lede">Elliot answers the phone for a mobile detailing business. Ask about packages or book a detail, and he handles the call start to finish.</p>
      <div class="demo"><a class="demo-number" href="tel:{DEMO_TEL}" aria-label="Call the demo line at 941 977 8411"><span class="live" aria-hidden="true"></span>{DEMO}</a></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="sites-title">
  <div class="wrap">
    <div class="head"><h2 id="sites-title">Websites</h2></div>
    <div class="work">
      {work_item(p, "endurance", "Endurance Real Estate Advisors", "Website, client", "A site for a commercial real estate brokerage in New York City, covering tenant and landlord representation, the team, and market insights.", "https://endurance-rea.yusufjax1.workers.dev/")}
      {work_item(p, "tutoring", "Level Up Tutoring", "Website, concept", "A site for an online K-5 tutoring business I was planning, with subjects and a clear way to book.", "https://tutoring.yusufjax1.workers.dev/")}
    </div>
  </div>
</section>

<section class="section ground-land" aria-labelledby="about-title">
  <div class="wrap about">
    <div>
      <h2 id="about-title" style="margin-bottom:22px">About</h2>
      <p>Long Run Systems builds AI receptionists, websites, and automation for small businesses. I work directly with every client, so the person you talk to is the person doing the work.</p>
      <p>I'm a high school student based in Sarasota, and I work with businesses anywhere. The demo line above is the fastest way to see what I build: call it and talk to it like a customer would.</p>
    </div>
    {photo(p, "sarasota-bay", [800, 1400], 1400, 933, "Sarasota Bay with the Ringling Bridge and boats at the docks", "Sarasota Bay, looking toward the Ringling Bridge", "(min-width: 960px) 50vw, 100vw")}
  </div>
</section>

{contact_section("portfolio", "New inquiry from the portfolio page", ground="")}
</main>
'''
    desc = "A live AI receptionist demo line and websites built by Long Run Systems for local businesses."
    write("portfolio/index.html", head(p, "Portfolio: AI Receptionist Demo & Websites | Long Run Systems", desc, "portfolio/", [crumbs("Portfolio", "portfolio/")]) + header(p, "portfolio") + body + footer(p))

# ================================================================ FAQ
def faq_page():
    p = "../"
    faqs = [
        ("How fast do things get built?", "A Basic website takes about a week, and a Pro one takes two to three. The receptionist is usually answering calls within a week. Automations depend on the task, and I'll give you a timeline before we start."),
        ("What if I don't like the website?", "You don't pay the full price to find out. You put down a small deposit and see the site finished. If you want it, you pay the rest. If you don't, you owe nothing more and we part ways."),
        ("Does the receptionist sound robotic?", "Call the demo line and decide for yourself. It speaks naturally and handles interruptions. It knows your hours and prices. Most callers just get their answer and hang up."),
        ("What happens on calls it can't handle?", "It takes a message and sends it to you by text right away, with the caller's name, number, and what they need. You can also have certain calls transferred straight to your phone."),
        ("Is there a contract?", "No long-term contract. The receptionist is month to month and you can cancel any time. Websites and automations are a one-time project with a short written agreement covering scope and price."),
        ("What does the deposit cover?", "The deposit gets your project started and covers the work if you decide not to go ahead. The rest is only due once you've seen the finished work and want it."),
        ("What happens after launch?", "It keeps running. If anything breaks, I fix it at no charge. Receptionist updates, like new hours or prices, are a text away any time. Websites include a set number of content or design changes after launch: 3 on Basic, 10 on Pro."),
        ("Do I need to be technical?", "No. You tell me how your business works and I handle the rest. You won't need to log in to anything unless you want to."),
    ]
    more = "".join(f'<li><a href="{p}{slug}/#faq-title">{sym(slug)}<span class="problem">{e(name)} questions</span><span class="service">Read {ARROW}</span></a></li>' for slug, name in NAV[:6])
    rows = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs)
    body = f'''<main id="main">
<section class="hero page-hero" aria-labelledby="page-title" style="padding-bottom:clamp(40px,6vw,80px)">
  <div class="wrap">
    <h1 id="page-title">Questions.</h1>
    <p class="lede" style="margin:18px 0 26px">Straight answers about how the work gets done and paid for. Each service page has questions of its own, too.</p>
    <a class="btn" href="#contact">Ask something else {ARROW_DOWN}</a>
  </div>
</section>
<section class="section" aria-labelledby="general-title">
  <div class="wrap split">
    <div class="sticky"><h2 id="general-title">General questions</h2></div>
    <div class="faq">{rows}</div>
  </div>
</section>
<section class="section ground-shoal" aria-labelledby="more-title">
  <div class="wrap split">
    <div><h2 id="more-title">By service</h2></div>
    <ul class="legend" role="list">{more}</ul>
  </div>
</section>
{contact_section("faq", "New question from the FAQ page", ground="ground-land")}
</main>
'''
    desc = "Answers about timelines, deposits, contracts, and support from Long Run Systems for local businesses."
    write("faq/index.html", head(p, "FAQ: AI Receptionists, Websites & Automation | Long Run Systems", desc, "faq/", [faq_schema(faqs), crumbs("FAQ", "faq/")]) + header(p, "faq") + body + footer(p))

# ================================================================ CONTACT
def contact_page():
    p = "../"
    body = f'''<main id="main">
{contact_section("contact", "New inquiry from the contact page", h1=True, ground="")}
<section class="section ground-shoal" aria-labelledby="demo-title">
  <div class="wrap split">
    <div><h2 id="demo-title">Want to hear it first?</h2></div>
    <div>
      <p class="lede">Call the demo line and hear the receptionist for yourself.</p>
      <div class="demo"><a class="demo-number" href="tel:{DEMO_TEL}" aria-label="Call the demo line at 941 977 8411"><span class="live" aria-hidden="true"></span>{DEMO}</a></div>
    </div>
  </div>
</section>
</main>
'''
    desc = "Get in touch about an AI receptionist, a website, an automation, or Lead Scraper for your business."
    write("contact/index.html", head(p, "Contact: Get an AI Receptionist or Website | Long Run Systems", desc, "contact/", [crumbs("Contact", "contact/")]) + header(p, "contact") + body + footer(p))

def examples_redirect():
    write("examples/index.html", '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Moved to Portfolio | Long Run Systems</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="https://longrunsystems.com/portfolio/">
<meta http-equiv="refresh" content="0; url=../portfolio/">
<link rel="icon" href="../favicon-32.png" type="image/png" sizes="32x32">
<link rel="stylesheet" href="../styles.css">
</head>
<body>
<p style="margin:40vh auto 0;padding:0 20px;max-width:30em;text-align:center">This page has moved to <a href="../portfolio/">Portfolio</a>.</p>
</body>
</html>
''')

def not_found():
    p = "/"
    body = f'''<main id="main">
<section class="hero page-hero" aria-labelledby="page-title" style="padding-bottom:clamp(48px,8vw,120px)">
  <div class="wrap">
    <h1 id="page-title">Off the chart.</h1>
    <p class="lede" style="margin:18px 0 26px">That page doesn't exist. The home page has everything, or call me at <a class="text-link" href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
    <a class="btn" href="/">Go to the home page {ARROW}</a>
  </div>
</section>
</main>
'''
    write("404.html", head(p, "Page not found | Long Run Systems", "That page doesn't exist.", "404.html").replace('<link rel="canonical" href="https://longrunsystems.com/404.html">\n', '<meta name="robots" content="noindex">\n') + header(p, "") + body + footer(p))

if __name__ == "__main__":
    home(); receptionist(); websites(); google_profile(); marketing(); automation(); lead_scraper(); portfolio(); faq_page(); contact_page(); examples_redirect(); not_found()
    print("built")

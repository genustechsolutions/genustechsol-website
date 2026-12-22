#!/usr/bin/env python3
"""
Genus Tech Solutions – static site builder.

Reads content from site.json, services.json and oems.json (all in the top level of the repository)
and writes the full website into _site/. GitHub Actions runs this on every
change, so editing the JSON files (directly on GitHub or via Pages CMS)
updates the live site automatically. No external packages needed.
"""
import json, os, shutil, html
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "_site")
load = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
SITE, SERVICES, OEMS = load("site.json"), load("services.json"), load("oems.json")
ICONS = load("icons.json")
ICONS.update({
  "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
  "up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
  "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
  "check": '<path d="M20 6L9 17l-5-5"/>',
  "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/>',
})
C = SITE["company"]
e = lambda s: html.escape(str(s or ""), quote=True)
BASE = "https://www.genustechsol.com"

def ic(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS.get(name, ICONS["spark"])}</svg>'

WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.5 6.5 0 0 0 1.4 3.4 14.6 14.6 0 0 0 5.6 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.1-.3-.2-.6-.4z"/></svg>'
LI_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.7-2 4 0 4.7 2.6 4.7 6V21h-4v-5.6c0-1.3 0-3-1.9-3s-2.1 1.4-2.1 2.9V21H9z"/></svg>'

OEM_CATS = []
for o in OEMS:
    if o["category"] not in OEM_CATS: OEM_CATS.append(o["category"])

# ---------------------------------------------------------------- layout
def nav(active):
    def a(href, label, key): return f'<a href="{href}"{" class=\"active\"" if active == key else ""}>{label}</a>'
    mega = "".join(f'<a href="{s["slug"]}.html" class="mi"><span class="mi-ic">{ic(s["icon"])}</span><span><b>{e(s["title"])}</b><small>{e(s.get("menu_tagline",""))}</small></span></a>' for s in SERVICES)
    mega += f'<a href="services.html" class="mi-all">View all services <span>{ic("arrow")}</span></a>'
    return f'''<nav class="main" aria-label="Main"><ul>
<li>{a("index.html", "Home", "home")}</li>
<li>{a("about.html", "About Us", "about")}</li>
<li class="has-sub">{a("services.html", "Services", "services")}<div class="sub">{mega}</div></li>
<li>{a("partners.html", "OEM Partners", "partners")}</li>
<li>{a("contact.html", "Contact Us", "contact")}</li>
<li><a href="contact.html#enquiry" class="btn btn-primary">Get a Quote</a></li>
</ul></nav>'''

def page(fname, title, desc, active, body):
    url = f'{BASE}/{"" if fname == "index.html" else fname}'
    ld = json.dumps({"@context": "https://schema.org", "@type": "LocalBusiness", "name": C["name"], "url": BASE,
                     "logo": f"{BASE}/assets/logo.png", "email": C["email"], "telephone": C["phone"],
                     "address": {"@type": "PostalAddress", "streetAddress": C["address"], "addressLocality": "New Delhi", "addressCountry": "IN"}})
    social = f'<a href="https://wa.me/{e(C["whatsapp"])}" aria-label="WhatsApp" target="_blank" rel="noopener">{WA_SVG}</a>'
    if C.get("linkedin"): social += f'<a href="{e(C["linkedin"])}" aria-label="LinkedIn" target="_blank" rel="noopener">{LI_SVG}</a>'
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/assets/logo.png">
<meta name="theme-color" content="#e8752f">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/styles.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<div class="topbar"><div class="wrap">
  <div><span class="tag hide-sm">IT Hardware · Software · Services</span><span>{ic("pin")}{e(C["address"])}</span></div>
  <div><span class="hide-sm">{ic("clock")}{e(C["hours"])}</span><span><a href="tel:{e(C["phone"])}">{ic("phone")}{e(C["phone_display"])}</a></span><span class="hide-sm"><a href="mailto:{e(C["email"])}">{ic("mail")}{e(C["email"])}</a></span></div>
</div></div>
<header class="site"><div class="wrap">
  <a href="index.html" class="logo"><img src="/assets/logo.png" alt="{e(C["name"])} – {e(C["tagline"])}" width="135" height="58"></a>
  <button class="menu-toggle" aria-label="Open menu" aria-expanded="false">{ic("menu")}</button>
  {nav(active)}
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
  <div class="foot-top"><div><h3>Have an IT requirement?</h3><p>Talk to our team for hardware, software and IT services.</p></div>
    <div class="cta-btns"><a href="contact.html#enquiry" class="btn btn-primary">Request a Quote {ic("arrow")}</a><a href="tel:{e(C["phone"])}" class="btn btn-ghost">{ic("phone")} {e(C["phone_display"])}</a></div></div>
  <div class="foot">
    <div><a href="index.html" class="flogo"><img src="/assets/logo.png" alt="{e(C["name"])}"></a><p>{e(C["footer_text"])}</p><div class="social">{social}</div></div>
    <div><h4>Services</h4><ul>{"".join(f'<li><a href="{s["slug"]}.html">{e(s["title"])}</a></li>' for s in SERVICES)}</ul></div>
    <div><h4>Company</h4><ul><li><a href="about.html">About Us</a></li><li><a href="services.html">All Services</a></li><li><a href="partners.html">OEM Partners</a></li><li><a href="contact.html">Contact Us</a></li><li><a href="contact.html#enquiry">Request a Quote</a></li></ul></div>
    <div><h4>Contact</h4><ul class="fcontact">
      <li>{ic("pin")}{e(C["address"])}</li>
      <li>{ic("phone")}<a href="tel:{e(C["phone"])}">{e(C["phone_display"])}</a></li>
      <li>{ic("mail")}<a href="mailto:{e(C["email"])}">{e(C["email"])}</a></li>
      <li>{ic("clock")}{e(C["hours"])}</li></ul></div>
  </div>
  <div class="copy"><span>© <span id="yr">2026</span> {e(C["name"])}. All rights reserved.</span><span>IT Hardware · Software · Cloud · Networking · Cyber Security · IT Support · Consultancy</span></div>
</div></footer>
<a class="wa" href="https://wa.me/{e(C["whatsapp"])}?text={quote("Hi " + C["name"] + ", I have an IT requirement.")}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{WA_SVG}</a>
<button class="totop" aria-label="Back to top">{ic("up")}</button>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f: f.write(doc)

# ---------------------------------------------------------------- blocks
def banner(title, crumb, sub="", icon=None):
    return f'''<div class="banner"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / {crumb}</div>
<h1>{title}</h1>{f"<p>{e(sub)}</p>" if sub else ""}{f'<div class="b-ic">{ic(icon)}</div>' if icon else ""}</div></div>'''

def head(eb, h, p="", center=True):
    return f'<div class="head{" center" if center else ""} reveal"><span class="eyebrow">{e(eb)}</span><h2>{h}</h2>{f"<p>{e(p)}</p>" if p else ""}</div>'

def cta(flush=False):
    t = SITE["cta"]
    return f'''<div class="cta{" flush" if flush else ""}"><div class="wrap"><div class="cta-box reveal"><div><h2>{e(t["heading"])}</h2><p>{e(t["text"])}</p></div>
<div class="cta-btns"><a href="contact.html#enquiry" class="btn btn-white">Request a Quote {ic("arrow")}</a><a href="tel:{e(C["phone"])}" class="btn btn-outline-w">{ic("phone")} Call Us</a></div></div></div></div>'''

def service_cards(cta_card=True):
    cards = "".join(f'''<a class="card reveal d{i % 4}" href="{s["slug"]}.html"><span class="num-tag">{i + 1:02d}</span><div class="icon">{ic(s["icon"])}</div>
<h3>{e(s["title"])}</h3><p>{e(s["summary"])}</p><span class="more">Explore {ic("arrow")}</span></a>''' for i, s in enumerate(SERVICES))
    if cta_card:
        cards += f'<a class="card card-cta reveal" href="contact.html#enquiry"><div class="icon">{ic("headset")}</div><h3>Not sure what you need?</h3><p>Tell us the problem. We\'ll recommend the right solution and send a clear quote.</p><span class="more">Talk to an expert {ic("arrow")}</span></a>'
    return f'<div class="grid g4">{cards}</div>'

def oem_tile(o):
    inner = f'<img src="{e(o["logo"])}" alt="{e(o["name"])}" loading="lazy">' if o.get("logo") else f'<span>{e(o["name"])}</span>'
    return f'<div class="oem" data-cat="{e(o["category"])}">{inner}<small>{e(o["category"])}</small></div>'

def marquee():
    row = "".join((f'<span class="mq-item"><img src="{e(o["logo"])}" alt="{e(o["name"])}"></span>' if o.get("logo") else f'<span class="mq-item">{e(o["name"])}</span>') for o in OEMS)
    return f'<div class="marquee"><div class="mq-track">{row}{row}</div></div>'

def steps(): return '<div class="steps">' + "".join(f'<div class="step reveal d{i}"><div class="n">{i + 1:02d}</div><b>{e(s["title"])}</b><p>{e(s["text"])}</p></div>' for i, s in enumerate(SITE["process"])) + '</div>'
def inds(): return '<div class="inds">' + "".join(f'<div class="ind reveal"><div class="icon">{ic(x["icon"])}</div>{e(x["name"])}</div>' for x in SITE["industries"]) + '</div>'
def why(): return '<div class="why">' + "".join(f'<div class="item reveal d{i % 3}"><div class="num">{i + 1:02d}</div><div><b>{e(w["title"])}</b><p>{e(w["text"])}</p></div></div>' for i, w in enumerate(SITE["why"])) + '</div>'
def faq_list(): return '<div class="faq">' + "".join(f'<details class="reveal"><summary>{e(q["question"])}</summary><p>{e(q["answer"])}</p></details>' for q in SITE["faq"]) + '</div>'
def faq_section(alt=False):
    return f'''<section{' class="alt"' if alt else ''}><div class="wrap faq-wrap">
<div class="reveal"><span class="eyebrow">FAQ</span><div class="head" style="margin-bottom:24px"><h2>Frequently asked questions</h2><p>Can't find what you're looking for? Reach out and we'll answer within one business day.</p></div>
<a href="contact.html#enquiry" class="btn btn-dark">Ask a Question {ic("arrow")}</a></div>{faq_list()}</div></section>'''

def svc(slug): return next(s for s in SERVICES if s["slug"] == slug)
def oems_in(cats): return [o for o in OEMS if o["category"] in cats]

# ---------------------------------------------------------------- pages
def build_home():
    slides = SITE["hero"]["slides"]
    sl = "".join(f'''<div class="slide{" on" if i == 0 else ""}"><span class="eyebrow">{e(s["eyebrow"])}</span><h1>{e(s["title"])}</h1><p class="lead">{e(s["text"])}</p>
<div class="actions"><a href="contact.html#enquiry" class="btn btn-primary">Get a Quote {ic("arrow")}</a><a href="{e(s["button_link"])}" class="btn btn-ghost">{e(s["button_text"])}</a></div></div>''' for i, s in enumerate(slides))
    dots = "".join(f'<button class="dot{" on" if i == 0 else ""}" aria-label="Slide {i + 1}"></button>' for i in range(len(slides)))
    hl = "".join(f'<span>{ic("check")}{e(h)}</span>' for h in SITE["highlights"])
    tiles = "".join(f'<div class="v-tile"><span class="t-ic">{ic(s["icon"])}</span><span><b>{e(s["title"].replace(" & Licensing","").replace(" Solutions",""))}</b><small>{e(", ".join(x.strip() for x in s.get("menu_tagline","").split(",")[:2]))}</small></span></div>' for s in SERVICES[:4])
    visual = f'''<div class="visual" aria-hidden="true">
  <div class="glass v-main"><div class="v-head"><div><b>IT Infrastructure</b><br><small>Managed by {e(C["name"])}</small></div></div>
    <div class="v-tiles">{tiles}</div>
    <div class="v-foot"><span class="pill">All systems secure</span><div class="v-bar"><div><span>Uptime</span><span>99.9%</span></div><i style="--w:96%"></i></div></div></div>
  <div class="glass v-float f1"><span class="t-ic">{ic("shield")}</span><span><b>Threats blocked</b><br><small>Firewall · EDR · SIEM</small></span></div>
  <div class="glass v-float f2"><span class="t-ic">{ic("cloud")}</span><span><b>Cloud ready</b><br><small>AWS · Azure · GCP</small></span></div>
</div>'''
    stats = "".join(f'<div class="stat reveal d{i}"><b class="grad-text" {"data-count" if s["value"][:1].isdigit() else ""}>{e(s["value"])}</b><span>{e(s["label"])}</span></div>' for i, s in enumerate(SITE["stats"]))
    hi = SITE["home_intro"]
    feat = "".join(f'<a class="f-item" href="{s["slug"]}.html"><span class="t-ic">{ic(s["icon"])}</span><span><b>{e(s["title"])}</b><small>{e(s.get("menu_tagline",""))}</small></span></a>' for s in SERVICES[:6])
    hw, sw = svc("hardware"), svc("software")
    hw_chips = "".join(f"<span>{e(o['name'])}</span>" for o in oems_in(hw["oem_categories"])[:12])
    sw_chips = "".join(f"<span>{e(o['name'])}</span>" for o in oems_in(sw["oem_categories"])[:10])
    cyber = svc("cyber-security")
    body = f'''
<section class="hero" style="padding:0"><div class="wrap hero-grid">
  <div><div class="slider">{sl}</div><div class="dots">{dots}</div><div class="hl">{hl}</div></div>
  {visual}
</div></section>

<div class="trust"><div class="wrap"><p>Technologies we supply &amp; support</p></div>{marquee()}</div>

<section style="padding-top:0"><div class="wrap"><div class="stats" style="margin-top:50px">{stats}</div></div></section>

<section style="padding-top:20px"><div class="wrap split">
  <div class="reveal"><span class="eyebrow">About {e(C["name"])}</span><div class="head" style="margin-bottom:22px"><h2>{e(hi["heading"])}</h2></div>
    {"".join(f"<p>{e(p)}</p>" for p in hi["paragraphs"])}
    <ul class="checks" style="margin-top:22px">{"".join(f"<li>{e(p)}</li>" for p in hi["points"])}</ul>
    <div class="actions" style="margin-top:28px"><a href="about.html" class="btn btn-dark">More About Us {ic("arrow")}</a><a href="services.html" class="btn btn-line">Our Services</a></div></div>
  <div class="feature reveal d2"><h3>One partner. Complete IT.</h3><div class="f-grid">{feat}</div></div>
</div></section>

<section class="alt"><div class="wrap">
  {head("IT Hardware & Software", "Genuine IT hardware &amp; software, supplied and supported", "We're an authorised-channel supplier for leading OEMs, so you get genuine products, proper warranty and a team that sets them up for you.")}
  <div class="spot">
    <div class="spot-card darkc reveal"><div class="icon">{ic(hw["icon"])}</div><h3>{e(hw["title"])}</h3><p>{e(hw["summary"])}</p><div class="chips">{hw_chips}</div><a href="hardware.html" class="btn btn-primary">Explore IT Hardware {ic("arrow")}</a></div>
    <div class="spot-card reveal d2"><div class="icon">{ic(sw["icon"])}</div><h3>{e(sw["title"])}</h3><p>{e(sw["summary"])}</p><div class="chips">{sw_chips}</div><a href="software.html" class="btn btn-dark">Explore Software {ic("arrow")}</a></div>
  </div>
</div></section>

<section><div class="wrap">
  {head("Our Services", "Complete IT solutions for the modern enterprise", "Everything your organisation needs to work securely and efficiently: sourced, deployed and supported by one team.")}
  {service_cards()}
</div></section>

<section class="dark"><div class="wrap">
  {head("Cyber Security", "Security services that go beyond antivirus", "Know your risk, fix what matters and monitor continuously.")}
  <div class="why">{"".join(f'<div class="item reveal d{i % 3}"><div class="num">{ic(o["icon"])}</div><div><b>{e(o["title"])}</b><p>{e(o["text"])}</p></div></div>' for i, o in enumerate(cyber["offerings"]))}</div>
  <div style="text-align:center;margin-top:40px" class="reveal"><a href="cyber-security.html" class="btn btn-primary">Explore Cyber Security {ic("arrow")}</a></div>
</div></section>

<section><div class="wrap">{head("How We Work", "A simple, accountable process")}{steps()}</div></section>

<section class="alt"><div class="wrap">{head("Industry Reach", "Industries we serve")}{inds()}</div></section>

<section class="dark"><div class="wrap">{head("Why Choose Us", "What sets us apart")}{why()}</div></section>

{faq_section()}
{cta()}'''
    page("index.html", SITE["seo"]["title"], SITE["seo"]["description"], "home", body)

def build_about():
    a = SITE["about"]
    body = banner("About Us", "About Us", "A New Delhi based IT hardware, software and services company built on passion, commitment and professionalism.", "people") + f'''
<section><div class="wrap split">
  <div class="reveal"><span class="eyebrow">Who we are</span><div class="head" style="margin-bottom:22px"><h2>{e(a["heading"])}</h2></div>{"".join(f"<p>{e(p)}</p>" for p in a["paragraphs"])}</div>
  <div class="feature reveal d2"><h3>Our approach</h3><ul class="checks light">{"".join(f"<li>{e(x)}</li>" for x in a["approach"])}</ul></div>
</div></section>
<section class="alt"><div class="wrap"><div class="grid g3">
  <div class="card reveal"><div class="icon">{ic("rocket")}</div><h3>Our Mission</h3><p>{e(a["mission"])}</p></div>
  <div class="card reveal d1"><div class="icon">{ic("eye")}</div><h3>Our Vision</h3><p>{e(a["vision"])}</p></div>
  <div class="card reveal d2"><div class="icon">{ic("shield")}</div><h3>Our Values</h3><p>{e(a["values"])}</p></div>
</div></div></section>
<section><div class="wrap">{head("What We Do", "Seven practices, one accountable partner")}{service_cards()}</div></section>
<section class="alt"><div class="wrap">{head("How We Work", "A simple, accountable process")}{steps()}</div></section>
<section class="dark"><div class="wrap">{head("Why Choose Us", "What sets us apart")}{why()}</div></section>
{cta(flush=True)}'''
    page("about.html", f'About Us | {C["name"]}', f'About {C["name"]}, a New Delhi based IT hardware, software and services company focused on genuine products and dependable support.', "about", body)

def build_services():
    rows = "".join(f'''<section class="{"alt" if n % 2 == 0 else ""}"><div class="wrap"><div class="svc-row reveal">
<div><span class="eyebrow">{n + 1:02d} · {e(s["title"])}</span><h2>{e(s["title"])}</h2><p>{e(s["intro"])}</p><a href="{s["slug"]}.html" class="btn btn-primary">Explore {e(s["title"])} {ic("arrow")}</a></div>
<div class="list-box"><ul class="checks two">{"".join(f"<li>{e(o['title'])}</li>" for o in s["offerings"])}</ul></div></div></div></section>''' for n, s in enumerate(SERVICES))
    body = banner("Our Services", "Services", "IT hardware, software, cloud, networking, cyber security, IT support and consultancy under one roof.", "spark") + f'''
<section><div class="wrap">{head("What We Offer", "Complete IT solutions and services")}{service_cards()}</div></section>{rows}{cta(flush=True)}'''
    page("services.html", f'IT Services | {C["name"]}', "IT hardware, software licensing, cloud, networking, cyber security, IT AMC and IT consultancy services in New Delhi.", "services", body)

def build_practice(s):
    offers = "".join(f'''<div class="card reveal d{i % 2}"><div class="icon">{ic(o["icon"])}</div><h3>{e(o["title"])}</h3><p>{e(o["text"])}</p>
<ul class="checks sm" style="margin-top:16px">{"".join(f"<li>{e(p)}</li>" for p in o.get("points", []))}</ul></div>''' for i, o in enumerate(s["offerings"]))
    side = "".join(f'<a href="{x["slug"]}.html" class="side-link{" on" if x["slug"] == s["slug"] else ""}">{ic(x["icon"])}{e(x["title"])}</a>' for x in SERVICES)
    oems = oems_in(s.get("oem_categories", []))
    oem_block = f'''<section class="alt"><div class="wrap">{head("Technology Partners", "Brands we work with for " + e(s["title"]))}<div class="oems">{"".join(oem_tile(o) for o in oems)}</div></div></section>''' if oems else ""
    body = banner(e(s["title"]), f'<a href="services.html">Services</a> / {e(s["title"])}', s["summary"], s["icon"]) + f'''
<section><div class="wrap practice">
  <div><div class="head reveal" style="margin-bottom:30px"><span class="eyebrow">Overview</span><h2>{e(s["title"])} by {e(C["name"])}</h2><p>{e(s["intro"])}</p></div>
    <div class="grid g2">{offers}</div></div>
  <aside class="side"><div class="side-box"><h4>All Services</h4>{side}</div>
    <div class="side-box darkb"><h4>Need {e(s["title"])}?</h4><p>Get a tailored proposal within one business day.</p>
      <a href="contact.html?service={quote(s["title"])}#enquiry" class="btn btn-primary">Request a Quote {ic("arrow")}</a>
      <a href="tel:{e(C["phone"])}" class="side-phone">{ic("phone")} {e(C["phone_display"])}</a></div></aside>
</div></section>
{oem_block}
<section><div class="wrap">{head("How We Work", "From requirement to support")}{steps()}</div></section>
{cta()}'''
    page(f'{s["slug"]}.html', f'{s["title"]} | {C["name"]}, New Delhi', s["summary"], "services", body)

def build_partners():
    tabs = f'<button class="tab on" data-f="all">All <span class="c">{len(OEMS)}</span></button>' + "".join(
        f'<button class="tab" data-f="{e(c)}">{e(c)} <span class="c">{sum(1 for o in OEMS if o["category"] == c)}</span></button>' for c in OEM_CATS)
    body = banner("OEM Partners &amp; Technologies", "OEM Partners", "Genuine hardware, software and cloud platforms from the world's leading technology brands.", "license") + f'''
<section><div class="wrap">{head("Our OEM Technology", "Technologies we supply, deploy and support", "Filter by category to see the brands we work with.")}
<div class="tabs">{tabs}</div><div class="oems" id="oemGrid">{"".join(oem_tile(o) for o in OEMS)}</div>
<p class="fine">Brand names and trademarks belong to their respective owners and are shown to indicate the technologies we work with.</p></div></section>
<section class="alt"><div class="wrap">{head("Industry Reach", "Industries we serve")}{inds()}</div></section>
{cta(flush=True)}'''
    names = ", ".join(o["name"] for o in OEMS[:14])
    page("partners.html", f'OEM Partners & Technologies | {C["name"]}', f"{names} and more: technologies supplied and supported by {C['name']}.", "partners", body)

def build_contact():
    opts = "".join(f"<option>{e(s['title'])}</option>" for s in SERVICES)
    form = f'''<form class="contact reveal d2" id="enquiry" action="https://formsubmit.co/{e(C["email"])}" method="POST">
  <h3>Request a quote</h3><p class="form-sub">Fill in the details and our team will get back within one business day.</p>
  <input type="hidden" name="_subject" value="New enquiry from genustechsol.com"><input type="hidden" name="_next" value="{BASE}/thanks.html">
  <input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="true">
  <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off">
  <div class="row"><div><label for="name">Full name *</label><input id="name" name="Name" required></div><div><label for="company">Company *</label><input id="company" name="Company" required></div></div>
  <div class="row"><div><label for="email">Business email *</label><input id="email" type="email" name="email" required></div><div><label for="phone">Phone *</label><input id="phone" type="tel" name="Phone" required pattern="[0-9+\\-\\s]{{8,15}}"></div></div>
  <div class="row"><div><label for="service">Service required</label><select id="service" name="Service">{opts}<option>Other</option></select></div><div><label for="city">City</label><input id="city" name="City" placeholder="e.g. New Delhi"></div></div>
  <label for="msg">Requirement details *</label><textarea id="msg" name="Message" required placeholder="Products, quantity, specifications, number of users, timeline…"></textarea>
  <button type="submit" class="btn btn-primary">Submit Enquiry {ic("arrow")}</button><p class="note">Your details are used only to respond to your enquiry.</p>
</form>'''
    body = banner("Contact Us", "Contact Us", "Have a requirement or need support? We're a call, email or message away.", "mail") + f'''
<section><div class="wrap">
  <div class="contact-cards">
    <a href="tel:{e(C["phone"])}" class="ccard reveal"><div class="icon">{ic("phone")}</div><b>Call us</b><span>{e(C["phone_display"])}</span></a>
    <a href="mailto:{e(C["email"])}" class="ccard reveal d1"><div class="icon">{ic("mail")}</div><b>Email us</b><span>{e(C["email"])}</span></a>
    <a href="https://wa.me/{e(C["whatsapp"])}" target="_blank" rel="noopener" class="ccard reveal d2"><div class="icon">{ic("phone")}</div><b>WhatsApp</b><span>Chat with our team</span></a>
    <div class="ccard reveal d3"><div class="icon">{ic("clock")}</div><b>Working hours</b><span>{e(C["hours"])}</span></div>
  </div>
  <div class="contact-grid">
    <div class="info reveal"><h3>Visit our office</h3><p>Meet our team to discuss your IT requirements in person.</p>
      <div class="info-item"><span class="t-ic">{ic("pin")}</span><div><b>Address</b><span>{e(C["address"])}</span></div></div>
      <div class="info-item"><span class="t-ic">{ic("phone")}</span><div><b>Sales &amp; Support</b><a href="tel:{e(C["phone"])}">{e(C["phone_display"])}</a></div></div>
      <div class="info-item"><span class="t-ic">{ic("mail")}</span><div><b>Email</b><a href="mailto:{e(C["email"])}">{e(C["email"])}</a></div></div>
      <div class="map"><iframe src="https://maps.google.com/maps?q={quote(C["map_query"])}&z=15&output=embed" loading="lazy" title="Office location"></iframe></div></div>
    {form}
  </div></div></section>
{faq_section(alt=True)}'''
    page("contact.html", f'Contact Us | {C["name"]}', f'Contact {C["name"]}, {C["address"]}. Call {C["phone_display"]} or email {C["email"]} for IT hardware, software and services.', "contact", body)

def build_misc():
    page("thanks.html", f'Thank You | {C["name"]}', "Thank you for your enquiry.", "",
         banner("Thank you!", "Enquiry received") + f'<section><div class="wrap center-box"><div class="icon">{ic("check")}</div><h2>We\'ve received your enquiry</h2><p>Our team will get back to you within one business day. For anything urgent, call <a href="tel:{e(C["phone"])}" class="accent">{e(C["phone_display"])}</a>.</p><a href="index.html" class="btn btn-primary">Back to Home {ic("arrow")}</a></div></section>')
    page("404.html", f'Page Not Found | {C["name"]}', "Page not found.", "",
         banner("Page not found", "404") + f'<section><div class="wrap center-box"><h2>This page has moved</h2><p>Our website has been redesigned. Use the menu above or go back to the home page.</p><a href="/" class="btn btn-primary">Go to Home {ic("arrow")}</a></div></section>'
         '<script>(function(){var p=location.pathname.toLowerCase(),m={"default.aspx":"/","index.aspx":"/","home.aspx":"/","aboutus.aspx":"/about.html","about-us":"/about.html","about":"/about.html","contactus.aspx":"/contact.html","contact-us":"/contact.html","contact.aspx":"/contact.html","services.aspx":"/services.html","service.aspx":"/services.html","solutions.html":"/services.html","products.aspx":"/partners.html"};for(var k in m){if(p.indexOf(k)>-1){location.replace(m[k]);return;}}})();</script>')
    urls = ["", "about.html", "services.html"] + [f'{s["slug"]}.html' for s in SERVICES] + ["partners.html", "contact.html"]
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    os.makedirs(os.path.join(OUT, "assets"))
    for f in ["styles.css", "site.js", "favicon.svg", "logo.png"]:
        shutil.copy(os.path.join(ROOT, f), os.path.join(OUT, "assets", f))
    if os.path.isdir(os.path.join(ROOT, "uploads")):
        shutil.copytree(os.path.join(ROOT, "uploads"), os.path.join(OUT, "assets", "uploads"))
    if os.path.exists(os.path.join(ROOT, "CNAME")): shutil.copy(os.path.join(ROOT, "CNAME"), OUT)
    build_home(); build_about(); build_services(); build_partners(); build_contact(); build_misc()
    for s in SERVICES: build_practice(s)
    print(f"Built {len([f for f in os.listdir(OUT) if f.endswith('.html')])} pages into _site/")

if __name__ == "__main__":
    main()

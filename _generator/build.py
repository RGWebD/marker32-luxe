#!/usr/bin/env python3
"""Marker 32 luxe demo generator. python3 build.py [outdir] (default ../site)"""
import os, sys, json, shutil, html
from data import *
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'..','site'))
os.makedirs(OUT,exist_ok=True)
if os.path.exists(f'{OUT}/assets'): shutil.rmtree(f'{OUT}/assets')
shutil.copytree(f'{HERE}/assets',f'{OUT}/assets')
for f in ['styles.css','script.js']: shutil.copy(f'{HERE}/src/{f}',f'{OUT}/assets/{f}')
for f in os.listdir(f'{HERE}/static'): shutil.copy(f'{HERE}/static/{f}',f'{OUT}/{f}')
V="1"
def img(name,alt,sizes='(max-width:980px) 92vw, 46vw',w=(1600,800),lazy=True,cls=''):
    a,b=w; ld=' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img class="{cls}" src="assets/img/{name}-{b}.webp" srcset="assets/img/{name}-{b}.webp {b}w, assets/img/{name}-{a}.webp {a}w" sizes="{sizes}" alt="{alt}"{ld}>'
MARK='<span class="wm"><span class="wm-n">Marker 32</span><span class="wm-s">Since 1992</span></span>'
RESY_BTN=lambda label,cls='btn fill': f'<a class="{cls}" href="{RESY_URL}" rel="noopener" target="_blank" data-resy>{label}</a>'
def header(page):
    L=[('#story','Our Story'),('#experiences','Experiences'),('menu.html','Menu'),('#private','Private Dining'),('#visit','Visit')]
    if page!='index': L=[(h if h.endswith('.html') else 'index.html'+h,t) for h,t in L]
    nav=''.join(f'<a href="{h}"{" aria-current=page" if page=="menu" and t=="Menu" else ""}>{t}</a>' for h,t in L)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr{' over' if page=='index' else ' solid'}" data-hdr>
 <a class="hdr-brand" href="{'#top' if page=='index' else 'index.html'}" aria-label="Marker 32, home">{MARK}</a>
 <nav class="hdr-nav" aria-label="Main">{nav}</nav>
 <div class="hdr-act"><a class="hdr-tel" href="{TEL}">{PHONE}</a>{RESY_BTN('Reserve','btn sm')}</div>
</header>'''
hrs_li=''.join(f'<li><span>{d}</span><span>{h}</span></li>' for _,d,h in HOURS)
def footer():
    return f'''<footer class="ftr">
 <div class="ftr-in">
  <div class="ftr-brand"><img class="ftr-logo" src="assets/img/logo-white.png" width="320" height="105" alt="Marker 32 logo" loading="lazy"><p>Waterfront seafood on the Intracoastal Waterway, Jacksonville. Family owned since 1992.</p>{RESY_BTN('Reserve on Resy','btn line')}</div>
  <div><h2 class="ftr-h">Find us</h2><p><a href="{GMAPS}" rel="noopener" target="_blank">{STREET}<br>{CITY}, {REGION} {ZIP}</a></p><p>Beach Blvd at San Pablo Rd S</p><p><a href="{TEL}">{PHONE}</a></p></div>
  <div><h2 class="ftr-h">Hours</h2><ul class="ftr-hours">{hrs_li}</ul></div>
  <div><h2 class="ftr-h">Follow</h2><p><a href="{IG}" rel="noopener" target="_blank">Instagram</a><br><a href="{FB}" rel="noopener" target="_blank">Facebook</a><br><a href="{RESY_URL}" rel="noopener" target="_blank">Resy</a></p></div>
 </div>
 <p class="ftr-base">© Marker 32 · {ADDR} · <a href="menu.html">Menu</a> · A Southern Table Hospitality restaurant</p>
</footer>
<div class="mbar" data-mbar>{RESY_BTN('Reserve')}<a class="btn line" href="{TEL}">Call</a></div>
<aside class="demo" aria-label="Design preview notice"><span>Design preview by <b>RGWebD</b></span><button type="button" aria-label="Dismiss design preview notice">×</button></aside>'''
def ld_rest():
    return {"@context":"https://schema.org","@type":"Restaurant","@id":BASE+"#restaurant","name":NAME,"url":BASE,"slogan":"Slip away for an unforgettable meal",
     "description":"Family-owned waterfront seafood restaurant on the Intracoastal Waterway in Jacksonville, open since 1992, with a second-floor dining room overlooking the marina.",
     "image":[BASE+"assets/img/hero-2400.webp",BASE+"assets/og-image.jpg"],"logo":BASE+"assets/favicon-512.png","telephone":"+1-904-223-1534",
     "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"servesCuisine":["Seafood","New American","Southern"],"foundingDate":"1992-07",
     "founder":[{"@type":"Person","name":"Ben Groshell"},{"@type":"Person","name":"Liza Groshell"}],
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"17:00","closes":"22:00"},
       {"@type":"OpeningHoursSpecification","dayOfWeek":"Sunday","opens":"10:30","closes":"14:30"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Sunday","opens":"17:00","closes":"21:00"}],
     "acceptsReservations":RESY_URL,"hasMenu":BASE+"menu.html",
     "aggregateRating":{"@type":"AggregateRating","ratingValue":G_RATING,"reviewCount":G_COUNT,"bestRating":5},
     "sameAs":[SITE_OLD,FB,IG,RESY_URL,GMAPS]}
def head(title,desc,path,extra=None):
    ld=[ld_rest()]+(extra or [])
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="restaurant"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{BASE}{path}"><meta property="og:image" content="{BASE}assets/og-image.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{BASE}assets/og-image.jpg">
<meta name="theme-color" content="#0C1A21"><link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="assets/fonts/bodoni-moda-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/instrument-sans-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/styles.css?v={V}"><script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{json.dumps(ld if len(ld)>1 else ld[0],ensure_ascii=False)}</script></head>'''
hours_rows=''.join(f'<tr data-d="{n}"><th scope="row">{d}</th><td>{h}</td></tr>' for n,d,h in HOURS)
tl=''.join(f'<li><span class="tl-y">{y}</span><span class="tl-t">{t}</span></li>' for y,t in TIMELINE)
exps=''.join(f'<li class="ex"><h3 class="ex-h">{a}</h3><p class="ex-w">{b}</p><p>{c}</p></li>' for a,b,c in EXPERIENCES)
revs=''.join(f'<figure class="rv"><blockquote>“{q}”</blockquote><figcaption>{n} · {s}</figcaption></figure>' for n,s,q in REV)
RIPPLE='''<svg class="sr" aria-hidden="true" focusable="false" width="0" height="0"><filter id="ripple" x="-5%" y="-20%" width="110%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.003 0.055" numOctaves="2" seed="7" result="n"><animate attributeName="baseFrequency" dur="14s" values="0.003 0.055;0.005 0.075;0.003 0.055" repeatCount="indefinite"/></feTurbulence><feDisplacementMap in="SourceGraphic" in2="n" scale="10" xChannelSelector="R" yChannelSelector="G" data-disp/></filter></svg>'''
index=head("Marker 32 · Waterfront Seafood on the Intracoastal, Jacksonville FL",
 "Marker 32 is Jacksonville's family-owned waterfront seafood restaurant on the Intracoastal Waterway, open since 1992. Dinner nightly, Sunday brunch, private dining. Reserve on Resy or call (904) 223-1534.","")+f'''
<body class="p-home" id="top">
{RIPPLE}
{header('index')}
<main id="main">
<section class="hero" aria-label="Marker 32">
 <div class="hero-ph">{img('hero','A table set with wine, cocktails and seafood beside the window over the marina at Marker 32',sizes='100vw',w=(2400,1400),lazy=False)}</div>
 <div class="hero-in">
  <p class="hero-k">Since 1992 · On the Intracoastal</p>
  <p class="hero-mark" aria-hidden="true">Marker 32</p>
  <h1 class="hero-h1">Waterfront seafood in Jacksonville, above the marina on the Intracoastal Waterway</h1>
  <div class="hero-cta">{RESY_BTN('Reserve a table')}<a class="btn line" href="menu.html">View the menu</a></div>
 </div>
 <div class="tide" aria-hidden="true" data-tide><span class="tide-w">Intracoastal</span><span class="tide-r">Intracoastal</span></div>
</section>

<section class="intro sec" aria-labelledby="intro-h">
 <p class="info-line"><span class="status" data-status><i aria-hidden="true"></i><span>Dinner nightly from 5 PM</span></span><span class="sep" aria-hidden="true"></span><span>{STREET}, {CITY}</span><span class="sep" aria-hidden="true"></span><a href="{TEL}">{PHONE}</a></p>
 <h2 id="intro-h" class="intro-h">Slip away for <em>an unforgettable meal.</em></h2>
 <p class="lede">A second-floor dining room overlooking the marina, a vivid sunset over the Intracoastal, and a dinner made from fresh, locally gathered seafood and produce. Five-star food and service, with the easy feel of your neighborhood bar.</p>
 <ul class="creds" aria-label="Ratings and recognition">
  <li><b>1992</b><span>Family owned<br>since July</span></li>
  <li><b>{RESY_RATING}</b><span>Resy<br>{RESY_COUNT:,} ratings</span></li>
  <li><b>{G_RATING}</b><span>Google<br>{G_COUNT:,} reviews</span></li>
  <li><a href="{ARBUS}" rel="noopener" target="_blank"><b class="w">Arbus</b><span>“The Milestone<br>at Marker 32,” 2023</span></a></li>
 </ul>
</section>

<section class="story sec" id="story" aria-labelledby="st-h">
 <figure class="st-ph">{img('porthole','Two glasses raised in a toast, reflected in the round porthole mirror in the dining room',sizes='(max-width:980px) 80vw, 38vw',w=(1200,700))}</figure>
 <div class="st-tx">
  <p class="eyebrow">Our family</p>
  <h2 id="st-h" class="h2">Ben &amp; Liza <em>Groshell</em></h2>
  <p>Ben is a Jacksonville native who grew up fishing and crabbing on the very water the restaurant now overlooks. He graduated from the Culinary Institute of America in Hyde Park in 1989, came home, and in July 1992 he and Liza opened Marker 32.</p>
  <p>More than thirty years on it is still family owned and run: Ben in the back of the house with the chefs, Liza leading the front of the house and every renovation.</p>
  <blockquote class="pull">“I enjoy the back of the house with all the chefs. The camaraderie with those guys, having walked in their shoes, I can see what they need.”<cite>Ben Groshell, Arbus Magazine</cite></blockquote>
  <ol class="tl" aria-label="The story of the building">{tl}</ol>
 </div>
</section>

<section class="exp sec" id="experiences" aria-labelledby="ex-h">
 <div class="ex-head"><p class="eyebrow">The experiences</p><h2 id="ex-h" class="h2">Four ways <em>to spend an evening</em></h2></div>
 <div class="ex-grid">
  <figure class="ex-ph">{img('oysters','Half a dozen oysters on the half shell with lemon, on a white platter')}</figure>
  <ul class="ex-list">{exps}</ul>
 </div>
 <p class="ex-more"><a class="lnk" href="menu.html">See the full menu</a></p>
</section>

<section class="private sec" id="private" aria-labelledby="pv-h">
 <div class="pv-tx">
  <p class="eyebrow">Private dining</p>
  <h2 id="pv-h" class="h2">Gather <em>by the water</em></h2>
  <p>For parties of twelve or more, or to book a room for a special occasion, the events team plans everything with you.</p>
  <dl class="pv-dl"><div><dt>Contact</dt><dd>{EV_NAME}, {EV_TITLE}</dd></div><div><dt>Phone</dt><dd><a href="{EV_TEL}">{EV_PHONE}</a></dd></div><div><dt>Email</dt><dd><a href="mailto:{EV_EMAIL}">{EV_EMAIL}</a></dd></div></dl>
  <div class="pv-cta"><a class="btn fill" href="{EV_TEL}">Call {EV_PHONE}</a><a class="btn line" href="mailto:{EV_EMAIL}?subject=Private%20dining%20at%20Marker%2032">Email the events team</a></div>
  <figure class="pv-q"><blockquote>“The back room was nice and private with great views.”</blockquote><figcaption>Jordan Reynolds · Google</figcaption></figure>
 </div>
 <figure class="pv-ph">{img('room','A private dining room set for dinner in front of a floor-to-ceiling wine wall',sizes='(max-width:980px) 92vw, 40vw',w=(1200,700))}</figure>
</section>

<section class="reviews sec" aria-labelledby="rv-h">
 <h2 id="rv-h" class="eyebrow">From our guests</h2>
 <p class="rv-line"><span>{RESY_RATING} on Resy from {RESY_COUNT:,} diners</span><span class="sep" aria-hidden="true"></span><span>{G_RATING} on Google from {G_COUNT:,} reviews</span></p>
 <div class="rv-grid">{revs}</div>
</section>

<section class="reserve sec" id="reserve" aria-labelledby="rs-h">
 <p class="eyebrow">Reservations</p>
 <h2 id="rs-h" class="rs-h">Known to <em>fill up fast</em></h2>
 <p class="rs-sub">Book your table on Resy for up to eight guests. For nine or more, call the restaurant.</p>
 <div class="rs-cta">{RESY_BTN('Find a table')}<a class="btn line" href="{TEL}">Call {PHONE}</a></div>
 <p class="rs-alt"><a href="{RESY_URL}" rel="noopener" target="_blank">Reserve on Resy.com</a></p>
 <ul class="rs-notes"><li>Running late? Call us. Tables are held for fifteen minutes before they go to the waitlist.</li><li>Sunday brunch 10:30 AM – 2:30 PM</li></ul>
</section>

<section class="visit sec" id="visit" aria-labelledby="vs-h">
 <div class="vs-tx">
  <p class="eyebrow">Visit</p>
  <h2 id="vs-h" class="h2">Beach Boulevard <em>at the water</em></h2>
  <div class="vs-cols">
   <div><h3 class="h3">Address</h3><p><a href="{GMAPS}" rel="noopener" target="_blank">{STREET}<br>{CITY}, {REGION} {ZIP}</a></p><p>On the Intracoastal Waterway, at Beach Blvd and San Pablo Rd S.</p><p><a class="lnk" href="{DIR}" rel="noopener" target="_blank">Directions</a></p></div>
   <div><h3 class="h3">Hours</h3><table class="hours"><caption class="sr">Opening hours</caption>{hours_rows}</table></div>
  </div>
 </div>
 <figure class="vs-ph">{img('house','The Marker 32 building on Beach Boulevard, with its stairs to the second-floor dining room',sizes='(max-width:980px) 92vw, 44vw')}</figure>
</section>
</main>
{footer()}
<script src="assets/script.js?v={V}" defer></script>
<script src="https://widgets.resy.com/embed.js" defer></script>
</body></html>'''
open(f'{OUT}/index.html','w').write(index)

# ---------- menu ----------
chips='<button type="button" class="chip on" data-f="all" aria-pressed="true">All</button>'+''.join(f'<button type="button" class="chip" data-f="{k}" aria-pressed="false">{t}</button>' for k,t,_ in MENU)
def item(n,p,d): return f'<li><div class="mi-top"><h3>{n}</h3>{f"<span class=mi-p>{p}</span>" if p else ""}</div>{f"<p>{d}</p>" if d else ""}</li>'
secs=''.join(f'<section class="mn-sec" data-k="{k}" aria-labelledby="mn-{k}"><h2 id="mn-{k}" class="mn-h">{t}</h2><ul class="mn-list">{"".join(item(*i) for i in items)}</ul></section>' for k,t,items in MENU)
mld={"@context":"https://schema.org","@type":"Menu","name":"Marker 32 menu","url":BASE+"menu.html","hasMenuSection":[{"@type":"MenuSection","name":html.unescape(t),"hasMenuItem":[{"@type":"MenuItem","name":html.unescape(n),"description":html.unescape(d)} for n,p,d in items]} for k,t,items in MENU]}
crumbs={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":"Menu","item":BASE+"menu.html"}]}
menu=head("Menu · Marker 32, Waterfront Seafood in Jacksonville",
 "The Marker 32 dinner and Sunday brunch menus: oysters and caviar, coastal classics, New Bedford scallops, Togarashi tuna, prime steaks and desserts, on the Intracoastal in Jacksonville.","menu.html",[mld,crumbs])+f'''
<body class="p-menu">
{header('menu')}
<main id="main">
<section class="mn-hero sec" aria-labelledby="mn-title">
 <p class="eyebrow">The menu</p><h1 id="mn-title" class="mn-title">From the water, <em>to the table</em></h1>
 <p class="lede">Fresh, locally gathered seafood and produce, with prime steaks and Southern sides. Dinner every evening and brunch on Sunday.</p>
 <dl class="mn-fmt"><div><dt>Dinner</dt><dd>Mon – Sat 5 – 10 PM · Sun 5 – 9 PM</dd></div><div><dt>Sunday Brunch</dt><dd>10:30 AM – 2:30 PM</dd></div><div><dt>To drink</dt><dd>Wine by the glass and bottle, house cocktails</dd></div></dl>
</section>
<figure class="mn-band">{img('tuna','Togarashi-crusted seared tuna, sliced over greens with a bright sauce',sizes='(max-width:980px) 100vw, 1200px')}</figure>
<section class="mn-body sec" aria-label="Dishes">
 <div class="chips" role="group" aria-label="Filter the menu">{chips}</div>
 <div class="mn-grid">{secs}</div>
 <p class="mn-note">Prices as published on marker32.com in November 2026 and subject to change. (GF) gluten free. *Consuming raw or undercooked meats, poultry, seafood, shellfish or eggs may increase your risk of foodborne illness, especially if you have medical conditions. A kids menu is also offered.</p>
</section>
<section class="mn-cta sec"><h2 class="rs-h">Known to <em>fill up fast</em></h2><div class="rs-cta">{RESY_BTN('Reserve on Resy')}<a class="btn line" href="{TEL}">Call {PHONE}</a></div></section>
</main>
{footer()}
<script src="assets/script.js?v={V}" defer></script>
<script src="https://widgets.resy.com/embed.js" defer></script>
</body></html>'''
open(f'{OUT}/menu.html','w').write(menu)
p404=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found · Marker 32</title><meta name="robots" content="noindex"><link rel="icon" href="/{REPO}/favicon.ico"><link rel="stylesheet" href="/{REPO}/assets/styles.css?v={V}"></head>
<body class="p-404"><main class="nf"><a class="hdr-brand" href="/{REPO}/">{MARK}</a><h1 class="mn-title">Off the <em>chart</em></h1><p class="lede">That page drifted away. The dining room is right where it has been since 1992.</p><div class="rs-cta"><a class="btn fill" href="/{REPO}/">Back to Marker 32</a><a class="btn line" href="/{REPO}/menu.html">Menu</a></div></main></body></html>'''
open(f'{OUT}/404.html','w').write(p404)
open(f'{OUT}/robots.txt','w').write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
open(f'{OUT}/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{BASE}</loc></url><url><loc>{BASE}menu.html</loc></url></urlset>\n')
mt='\n'.join(f"- {html.unescape(t)}: "+'; '.join(html.unescape(n)+(f" ${p}" if p and p[0].isdigit() else '') for n,p,d in items) for k,t,items in MENU)
open(f'{OUT}/llms.txt','w').write(f"""# Marker 32

> Family-owned waterfront seafood restaurant on the Intracoastal Waterway in Jacksonville, Florida, opened July 1992 by Ben and Liza Groshell. Second-floor dining room overlooking the marina.

- Address: {ADDR} (Beach Blvd at San Pablo Rd S)
- Phone: {PHONE}
- Hours: Monday–Saturday 5–10 PM; Sunday brunch 10:30 AM–2:30 PM and dinner 5–9 PM.
- Reservations: Resy ({RESY_URL}), parties up to 8 online; 9+ call the restaurant. 15-minute grace period.
- Private dining: parties of 12+ or private rooms: {EV_NAME}, {EV_TITLE}, {EV_PHONE}, {EV_EMAIL}.
- Ratings: Resy {RESY_RATING} ({RESY_COUNT:,}); Google {G_RATING} ({G_COUNT:,}).
- Chef/proprietor: Ben Groshell (Culinary Institute of America, 1989). Part of Southern Table Hospitality.

## Pages
- Home: {BASE}
- Menu: {BASE}menu.html

## Menu (prices as published on marker32.com, Nov 2026)
{mt}
""")
print('built',OUT)

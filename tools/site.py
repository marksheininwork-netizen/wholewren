"""Builds the whole Wholewren site. Run: cd tools && python3 site.py .."""
import os, sys, re, html, shutil
from data_services import SERVICES
from growth_services import GROWTH, expand_services
expand_services(SERVICES)
import json
ADVANCED_AI = json.load(open(os.path.join(os.path.dirname(__file__), 'advanced_ai_services.json'), encoding='utf-8'))
for p in ADVANCED_AI:
    SERVICES.append(dict(slug=p['slug'], name=p['name'], group='Advanced AI solutions', short=p['short'], lede=p['lede'], intro=p['intro'], includes=p['includes'], good_for=p['good'], faqs=p['faqs'], related=p['related'], package=p))
from data_more import INDUSTRIES, CAREERS
from data_guides import GUIDES
from data_glossary import GLOSSARY

OUT = sys.argv[1]
UPDATED = '8 December 2026'
TELH = 'tel:+19179305128'
TEL = '<span class="num">+1 (917) 930-5128</span>'
EMAIL = 'support@wholewren.com'
BIRD = '<svg viewBox="0 0 24 24" aria-hidden="true"><ellipse cx="11" cy="14" rx="8" ry="6" fill="#D9875F"/><circle cx="17" cy="9" r="4.5" fill="#D9875F"/><path d="M4 13 L1 5 L6 11Z" fill="#A05635"/><path d="M21 9 L24 10 L21 11Z" fill="#D9875F"/><circle cx="18" cy="8.4" r="1" fill="#191717"/></svg>'
FAV = "data:image/svg+xml," + BIRD.replace('"', "'").replace('#', '%23').replace(" aria-hidden='true'", '').replace('<svg', "<svg xmlns='http://www.w3.org/2000/svg'")
ICONS = ['<circle cx="22" cy="22" r="18" fill="#A05635"/><circle cx="16" cy="16" r="5" fill="#D9875F"/>',
         '<path d="M4 34 C14 10 30 10 40 34Z" fill="#A05635"/><path d="M22 6 L22 34" stroke="#6B3520" stroke-width="3"/>',
         '<path d="M6 30 C16 14 30 12 40 8 C34 22 22 32 6 30Z" fill="#A05635"/><circle cx="34" cy="12" r="3" fill="#D9875F"/>',
         '<rect x="6" y="8" width="32" height="28" rx="6" fill="#191717"/><circle cx="22" cy="22" r="7" fill="#D9875F"/>']
def icon(i): return f'<svg class="ic" viewBox="0 0 44 44" aria-hidden="true">{ICONS[i % 4]}</svg>'
def slugify(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
E = html.escape
SV = {s['slug']: s for s in SERVICES}
IN = {i[0]: i for i in INDUSTRIES}

NAV = [('/services.html', 'Services'), ('/industries.html', 'Industries'), ('/guides.html', 'Guides'), ('/blog.html', 'Journal'), ('/about.html', 'About'), ('/portfolio.html', 'Portfolio'), ('/careers.html', 'Careers'), ('/contact.html', 'Contact')]
pages = {}

def footer():
    svc = ''.join(f'<li><a href="/services/{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES[:9])
    return f'''<footer>
  <div class="wrap fgrid">
    <div class="fbrand"><img class="flogo" src="/assets/brand/logos/wholewren-wordmark-reversed.svg" alt="Wholewren" width="174" height="32"><p>Digital marketing, websites and AI tools for businesses, done for you.</p><p><a href="{TELH}">{TEL}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
    <div><h3>Services</h3><ul>{svc}<li><a href="/services.html">All services</a></li></ul></div>
    <div><h3>Company</h3><ul><li><a href="/about.html">About</a></li><li><a href="/portfolio.html">Portfolio</a></li><li><a href="/how-it-works.html">How it works</a></li><li><a href="/pricing.html">Pricing</a></li><li><a href="/industries.html">Industries</a></li><li><a href="/careers.html">Careers</a></li><li><a href="/contact.html">Contact</a></li></ul></div>
    <div><h3>Resources</h3><ul><li><a href="/guides.html">Guides</a></li><li><a href="/blog.html">Journal</a></li><li><a href="/reviews.html">Reviews</a></li><li><a href="/testimonials.html">Testimonials</a></li><li><a href="/newsletter.html">Newsletter</a></li><li><a href="/support.html">Support & feedback</a></li><li><a href="/glossary.html">Glossary</a></li><li><a href="/faq.html">FAQ</a></li><li><a href="/sitemap.html">Site map</a></li></ul></div>
    <div><h3>Legal</h3><ul><li><a href="/privacy.html">Privacy policy</a></li><li><a href="/terms.html">Terms of service</a></li><li><a href="/cookies.html">Cookie policy</a></li><li><a href="/ai-policy.html">How we use AI</a></li><li><a href="/acceptable-use.html">Acceptable use</a></li><li><a href="/accessibility.html">Accessibility</a></li><li><button type="button" class="linkbtn" data-cookie-open>Cookie settings</button></li></ul></div>
  </div>
  <div class="wrap fbase"><span>© <span id="yr">2026</span> Wholewren</span></div>
</footer>'''

COOKIE = '''<div class="cookie" id="cookie" role="dialog" aria-labelledby="ck-h" hidden>
  <h2 id="ck-h">Cookies on this site</h2>
  <p>We only use storage that the site needs to work, such as remembering this choice and a session ID for the website chat. We do not use advertising or tracking cookies. <a href="/cookies.html">Cookie policy</a></p>
  <div class="row"><button type="button" class="btn solid" data-cookie="accept">Accept</button><button type="button" class="btn ghost" data-cookie="essential">Essential only</button></div>
</div>'''

def page(path, title, desc, body, cta=True, noindex=False, crumbs=None):
    cur = '/' + path
    links = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if cur == h or cur.startswith(h[:-5] + "/") else ""}>{t}</a>' for h, t in NAV)
    bc = ''
    if crumbs:
        items = '<a href="/">Home</a>' + ''.join(f' <span aria-hidden="true">/</span> <a href="{h}">{t}</a>' for h, t in crumbs)
        bc = f'<nav class="crumbs" aria-label="Breadcrumb"><div class="wrap">{items}</div></nav>'
    closing = f'''<section class="band closing"><div class="wrap"><div><h2>Tell us what you need</h2><p>A short call is the quickest way to get a plan and a quote.</p></div><div class="row"><a class="tel" href="{TELH}">Call {TEL}</a><a class="btn ghost" href="/contact.html">Send a message</a></div></div></section>''' if cta else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="https://wholewren.com{'/' if path == 'index.html' else '/' + path}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#A05635">
<meta property="og:image" content="https://wholewren.com/assets/brand/logos/wholewren-og-image.png">
<meta name="twitter:card" content="summary_large_image">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<nav class="top" aria-label="Main">
  <div class="wrap">
    <a class="mark logo" href="/" aria-label="Wholewren home"><img src="/assets/brand/logos/wholewren-wordmark-reversed.svg" alt="Wholewren" width="163" height="30"></a>
    <div class="links">{links}</div>
    <a class="tel" href="{TELH}">{TEL}</a>
    <details class="menu"><summary>Menu</summary><div class="menu-panel">{links}<a href="/pricing.html">Pricing</a><a href="/faq.html">FAQ</a></div></details>
  </div>
</nav>
{bc}
<main id="main">
{body}
</main>
{closing}
{footer()}
{COOKIE}
<script src="/assets/site.js?v=chat-20261230.2"></script>
</body>
</html>
'''

def hero(h1, lede, kicker=None, extra=''):
    k = f'<p class="kicker">{kicker}</p>' if kicker else ''
    return f'<header class="band page-hero"><div class="wrap">{k}<h1>{h1}</h1><p class="lede">{lede}</p>{extra}</div></header>'

def cards(items):
    return '<div class="grid3">' + ''.join(f'<a class="card link" href="{h}">{icon(n)}<h3>{t}</h3><p>{d}</p><span class="go">Learn more</span></a>' for n, (h, t, d) in enumerate(items)) + '</div>'

def faq_block(qs):
    return '<div class="faq">' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in qs) + '</div>'

STEPS = [('Call or message us', f'Tell us about your business and what you want help with. Call <a class="num" href="{TELH}">+1 (917) 930-5128</a> or send a message.'), ('Get a plan and quote', 'We suggest what to do first, what it involves and what it costs, in writing.'), ('We make it, you approve', 'We do the work with AI tools and review everything before you see it. Nothing goes live without your approval.'), ('Keep improving', 'Monthly work comes with a short summary of what happened and what to try next.')]
def steps_band(title='How it works'):
    lis = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in STEPS)
    return f'<section class="band steps"><div class="wrap"><h2>{title}</h2><ol>{lis}</ol></div></section>'

# ---------- Home ----------
scene = open('scene.svg').read()
groups = []
for s in SERVICES:
    if s['group'] not in groups: groups.append(s['group'])
home_cards = cards([(f'/services/{s["slug"]}.html', s['name'], s['short']) for s in SERVICES[:9]])
chips = ''.join(f'<a class="chip" href="/industries/{i[0]}.html">{i[1]}</a>' for i in INDUSTRIES)
gl = ''.join(f'<a class="card link" href="/guides/{g[0]}.html"><h3>{g[1]}</h3><p>{g[2]}</p><span class="go">Read the guide</span></a>' for g in GUIDES[:3])
pages['index.html'] = page('index.html', 'Wholewren | Websites, marketing & automation for local businesses', 'Wholewren helps local service businesses get found, get booked and follow through with website redesign, local SEO, booking and lead automation.', f'''
<header class="band hero">
  <div class="wrap">
    <div><p class="kicker">Websites, marketing and automation for local businesses</p><h1>Get found. Get booked. <em>Follow through.</em></h1></div>
    <div>
      <p class="lede">We redesign websites, improve local visibility and set up booking and follow-up for service businesses. Start with one fix and build from there.</p>
      <div class="cta"><a class="tel" href="{TELH}">Call {TEL}</a><a class="btn" href="/services.html">See services</a></div>
    </div>
  </div>
  {scene}
</header>
<section class="band"><div class="wrap"><div class="head"><p class="kicker2">Three ways to start</p><h2>Fix the biggest gap first</h2><a class="more" href="/services.html">Explore all services →</a></div><div class="grid3"><a class="card link" href="/services/websites.html"><p class="kicker2">01 · Website refresh</p><h3>Make booking easier on mobile</h3><p>Refresh an outdated site and make the next step clear: book, call or request a quote.</p><span class="go">Website redesign & care</span></a><a class="card link" href="/services.html#find-choose"><p class="kicker2">02 · Local visibility</p><h3>Help nearby customers find you</h3><p>Improve local listings, service pages and the way you request and respond to reviews.</p><span class="go">Local SEO & reviews</span></a><a class="card link" href="/services/lead-follow-up.html"><p class="kicker2">03 · Lead recovery</p><h3>Follow up on more quotes</h3><p>Route new inquiries and keep track of which estimates are still waiting for a reply.</p><span class="go">Lead & quote follow-up</span></a></div></div></section>
{steps_band()}
<section class="band"><div class="wrap"><div class="split"><div><h2>Why use AI for this?</h2></div><div class="prose"><p>AI tools make drafts, edits, images, voiceovers and translations much faster. We use that speed to make more, try more ideas and respond faster, and we spend the time saved checking quality.</p><p>Every piece of work is reviewed before you see it, and nothing goes out without your approval. Read <a href="/ai-policy.html">how we use AI</a>.</p></div></div></div></section>
<section class="band" style="background:var(--panel)"><div class="wrap"><div class="head"><h2>Who we work with</h2><a class="more" href="/industries.html">All industries</a></div><div class="chips">{chips}</div></div></section>
<section class="band"><div class="wrap"><div class="head"><h2>Free guides</h2><a class="more" href="/guides.html">All {len(GUIDES)} guides</a></div><div class="grid3">{gl}</div></div></section>
<section class="band" style="background:var(--panel)"><div class="wrap"><div class="split"><div><h2>Common questions</h2><a class="more" href="/faq.html">All questions</a></div>{faq_block([("What does Wholewren do?","We make marketing content and set up digital tools for businesses: social media videos, images and posts, newsletters, websites, AI assistants, AI receptionists, business email and more."),("Do I have to approve everything?","Yes. Nothing is published or switched on without your approval."),("How much does it cost?","It depends on what you need. After a short call we send a written quote. See how pricing works."),("Do I keep ownership?","Yes. Your accounts, domain, website and content stay yours.")])}</div></div></section>''')

# ---------- Services ----------
growth_groups = list(dict.fromkeys(row[3] for row in GROWTH))
growth_slugs = {row[0] for row in GROWTH}
grouped = ''
for g in growth_groups:
    group_cards = [(f'/services/{slug}.html', title, short) for slug,title,short,group in GROWTH if g == group]
    grouped += f'<section class="ww-service-group" id="{slugify(g)}"><div class="head"><h2>{E(g)}</h2></div>{cards(group_cards)}</section>'
advanced_slugs = {p['slug'] for p in ADVANCED_AI}
advanced_cards = cards([(f'/services/{p["slug"]}.html', p["name"], p["short"]) for p in ADVANCED_AI])
grouped += f'<section class="ww-service-group" id="advanced-ai-solutions"><div class="head"><h2>Advanced AI solutions</h2><a class="more" href="/pricing.html#advanced-ai-pricing">Premium package pricing →</a></div>{advanced_cards}</section>'
more = cards([(f'/services/{s["slug"]}.html',s["name"],s["short"]) for s in SERVICES if s["slug"] not in growth_slugs and s["slug"] not in advanced_slugs])
pages['services.html'] = page('services.html', 'Services | Wholewren', 'Website redesign, local SEO, lead follow-up, booking, AI receptionists, CRM, email marketing, short-form video and social media management.', hero('Get found. Get booked. Follow through.', 'Website, marketing and operations help for local service businesses. Start with one bottleneck, then add support where it makes sense.', 'Wholewren services', '<div class="cta"><a class="btn" href="/quote.html">Request a written quote</a><a class="more" href="#find-choose">Explore services ↓</a></div>') + f'<div class="band"><div class="wrap">{grouped}<section class="ww-service-group" id="more-services"><div class="head"><h2>More ways we can help</h2></div>{more}</section></div></div>', crumbs=[('/services.html', 'Services')])
for n, s in enumerate(SERVICES):
    inc = ''.join(f'<div class="inc">{icon(k)}<h3>{t}</h3><p>{d}</p></div>' for k, (t, d) in enumerate(s['includes']))
    gf = ''.join(f'<a class="chip" href="/industries/{i}.html">{IN[i][1]}</a>' for i in s['good_for'])
    rel = cards([(f'/services/{r}.html', SV[r]['name'], SV[r]['short']) for r in s['related']])
    gls = [g for g in GLOSSARY if g[2] == s['slug']][:6]
    glh = ''.join(f'<a class="chip" href="/glossary/{slugify(g[0])}.html">{E(g[0])}</a>' for g in gls)
    gd = [g for g in GUIDES if g[4] == s['slug']]
    gdh = ''.join(f'<li><a href="/guides/{g[0]}.html">{g[1]}</a></li>' for g in gd)
    learn = f'<section class="band"><div class="wrap split"><div><h2>Learn more</h2></div><div>{"<ul class=list>"+gdh+"</ul>" if gdh else ""}{"<div class=chips>"+glh+"</div>" if glh else ""}</div></div></section>' if (gdh or glh) else ''
    price = ''
    if 'package' in s:
        p = s['package']
        price = f'<section class="band" id="package-pricing"><div class="wrap split"><div><h2>Starting proposal · USD</h2></div><div class="prose"><p><strong>{E(p["setup"])} {"audit" if p["key"] == "audit" else "implementation"} · {E(p["monthly"])}</strong></p><p>{E(p["priceNote"])} Pricing is negotiable based on scope, volume and support. A written quote is required before launch.</p><p><a class="btn" href="/quote.html?service={E(p["key"])}">Discuss scope and pricing</a></p></div></div></section>'
    body = hero(s['name'], s['lede'], s['group'], f'<div class="cta"><a class="tel" href="{TELH}">Call {TEL}</a><a class="btn" href="/quote.html">Request a written quote</a></div>') + f'''
<section class="band"><div class="wrap split"><div><h2>Overview</h2></div><div class="prose"><p>{s["intro"]}</p></div></div></section>
<section class="band" style="background:var(--panel)"><div class="wrap"><h2>What's included</h2><div class="incs">{inc}</div></div></section>
{price}
{steps_band()}
<section class="band"><div class="wrap split"><div><h2>Good for</h2></div><div class="chips">{gf}</div></div></section>
<section class="band" style="background:var(--panel)"><div class="wrap split"><div><h2>Common questions</h2></div>{faq_block(s["faqs"])}</div></section>
{learn}
<section class="band"><div class="wrap"><h2>Related services</h2>{rel}</div></section>'''
    pages[f'services/{s["slug"]}.html'] = page(f'services/{s["slug"]}.html', f'{s["name"]} | Wholewren', s['short'], body, crumbs=[('/services.html', 'Services'), (f'/services/{s["slug"]}.html', s['name'])])

# ---------- Industries ----------
pages['industries.html'] = page('industries.html', 'Industries | Wholewren', 'How Wholewren helps restaurants, salons, clinics, contractors, law firms, online stores and more.', hero('Industries', 'The same tools, set up differently for each kind of business.') + '<section class="band"><div class="wrap">' + cards([(f'/industries/{i[0]}.html', i[1], i[3]) for i in INDUSTRIES]) + '</div></section>', crumbs=[('/industries.html', 'Industries')])
for slug, name, pains, helps, svcs in INDUSTRIES:
    pl = ''.join(f'<li>{p}</li>' for p in pains)
    body = hero(f'Wholewren for {name.lower()}', helps, 'Industries') + f'''
<section class="band"><div class="wrap split"><div><h2>What usually gets in the way</h2></div><ul class="list big">{pl}</ul></div></section>
<section class="band" style="background:var(--panel)"><div class="wrap"><h2>Where we help</h2>{cards([(f"/services/{x}.html", SV[x]["name"], SV[x]["short"]) for x in svcs])}</div></section>
{steps_band()}'''
    pages[f'industries/{slug}.html'] = page(f'industries/{slug}.html', f'{name} | Wholewren', f'Marketing, websites and AI tools for {name.lower()}. ' + helps, body, crumbs=[('/industries.html', 'Industries'), (f'/industries/{slug}.html', name)])

# ---------- Guides ----------
pages['guides.html'] = page('guides.html', 'Guides | Wholewren', 'Free, practical guides on social media, email, websites, local search and AI tools for small businesses.', hero('Guides', f'{len(GUIDES)} short, practical guides you can use today, whether or not you work with us.') + '<section class="band"><div class="wrap"><div class="grid3">' + ''.join(f'<a class="card link" href="/guides/{g[0]}.html"><p class="kicker2">{SV[g[4]]["group"]}</p><h3>{g[1]}</h3><p>{g[2]}</p><span class="go">Read the guide</span></a>' for g in GUIDES) + '</div></div></section>', crumbs=[('/guides.html', 'Guides')])
for n, (slug, title, summ, steps, svc) in enumerate(GUIDES):
    st = ''.join(f'<li><h2>{h}</h2><p>{t}</p></li>' for h, t in steps)
    nxt = GUIDES[(n + 1) % len(GUIDES)]
    body = hero(title, summ, 'Guide') + f'''
<section class="band"><div class="wrap split"><div><p class="note">Updated {UPDATED}</p></div><div><ol class="howto">{st}</ol>
<div class="aside"><h3>Want this done for you?</h3><p>This is part of our <a href="/services/{svc}.html">{SV[svc]["name"].lower()}</a> service.</p></div>
<p class="pager"><a href="/guides.html">All guides</a><a href="/guides/{nxt[0]}.html">Next: {nxt[1]}</a></p></div></div></section>'''
    pages[f'guides/{slug}.html'] = page(f'guides/{slug}.html', f'{title} | Wholewren', summ, body, crumbs=[('/guides.html', 'Guides'), (f'/guides/{slug}.html', title)])

# ---------- Glossary ----------
letters = {}
for t, d, s in GLOSSARY: letters.setdefault(t[0].upper(), []).append((t, d, s))
az = ''.join(f'<a href="#l-{L}">{L}</a>' for L in sorted(letters))
lists = ''.join(f'<h2 id="l-{L}" class="grp">{L}</h2><dl class="gl">' + ''.join(f'<div><dt><a href="/glossary/{slugify(t)}.html">{E(t)}</a></dt><dd>{E(d)}</dd></div>' for t, d, s in letters[L]) + '</dl>' for L in sorted(letters))
pages['glossary.html'] = page('glossary.html', 'Glossary | Wholewren', 'Plain-English definitions of marketing, website, email and AI terms.', hero('Glossary', f'{len(GLOSSARY)} marketing, website, email and AI terms in plain English.') + f'<section class="band"><div class="wrap"><nav class="az" aria-label="Letters">{az}</nav>{lists}</div></section>', crumbs=[('/glossary.html', 'Glossary')])
for n, (t, d, s) in enumerate(GLOSSARY):
    near = [GLOSSARY[(n + k) % len(GLOSSARY)] for k in (-2, -1, 1, 2)]
    same = [g for g in GLOSSARY if g[2] == s and g[0] != t][:4]
    rel = ''.join(f'<a class="chip" href="/glossary/{slugify(g[0])}.html">{E(g[0])}</a>' for g in (same + [x for x in near if x not in same])[:6])
    body = hero(E(t), E(d), 'Glossary') + f'''
<section class="band"><div class="wrap split"><div><h2>Where it comes up</h2></div><div><p class="prose">You'll come across this in our <a href="/services/{s}.html">{SV[s]["name"].lower()}</a> work.</p><h3 style="margin-top:28px">Related terms</h3><div class="chips">{rel}</div><p class="pager"><a href="/glossary.html">All terms</a></p></div></div></section>'''
    pages[f'glossary/{slugify(t)}.html'] = page(f'glossary/{slugify(t)}.html', f'{t}: meaning | Wholewren glossary', d, body, crumbs=[('/glossary.html', 'Glossary'), (f'/glossary/{slugify(t)}.html', E(t))])

# ---------- Careers ----------
pages['careers.html'] = page('careers.html', 'Careers | Wholewren', 'Work at Wholewren: content, video, web, social media, client success and automation roles.', hero('Careers', 'We are building a small team of people who make good work with AI tools and care about the details.') + f'''
<section class="band"><div class="wrap split"><div><h2>How we work</h2></div><div class="prose"><p>We use AI to move faster and spend the time saved on quality. We like clear writing, honest communication and finishing what we start.</p><p>We are open to applications for the roles below. Location, hours and pay are discussed in the first conversation.</p></div></div></section>
<section class="band" style="background:var(--panel)"><div class="wrap"><h2>Roles</h2>{cards([(f"/careers/{c[0]}.html", c[1], c[2]) for c in CAREERS])}</div></section>
<section class="band"><div class="wrap split"><div><h2>Don't see your role?</h2></div><div class="prose"><p>Email <a href="mailto:{EMAIL}?subject=Careers">{EMAIL}</a> with a few lines about you and examples of your work.</p></div></div></section>''', cta=False, crumbs=[('/careers.html', 'Careers')])
for slug, title, summ, do, helps in CAREERS:
    body = hero(title, summ, 'Careers', f'<div class="cta"><a class="tel" href="mailto:{EMAIL}?subject=Application: {title}">Apply by email</a></div>') + f'''
<section class="band"><div class="wrap split"><div><h2>What you'd do</h2></div><ul class="list big">{"".join(f"<li>{x}</li>" for x in do)}</ul></div></section>
<section class="band" style="background:var(--panel)"><div class="wrap split"><div><h2>What helps</h2></div><ul class="list big">{"".join(f"<li>{x}</li>" for x in helps)}</ul></div></section>
<section class="band"><div class="wrap split"><div><h2>How to apply</h2></div><div class="prose"><p>Email <a href="mailto:{EMAIL}?subject=Application: {title}">{EMAIL}</a> with the subject "Application: {title}". Include a few lines about you and links to your work. Location, hours and pay are discussed in the first conversation.</p><p class="pager"><a href="/careers.html">All roles</a></p></div></div></section>'''
    pages[f'careers/{slug}.html'] = page(f'careers/{slug}.html', f'{title} | Careers at Wholewren', summ, body, cta=False, crumbs=[('/careers.html', 'Careers'), (f'/careers/{slug}.html', title)])

exec(open('pages_static.py').read())

# Additional operational pages and blog posts live in this source module so a
# normal site build keeps them in sync with the static production output.
from supplemental import supplemental_pages
pages.update(supplemental_pages(page, hero, SERVICES, pages))

# Public portfolio page and main-page discovery links.
from portfolio import build as build_portfolio, HOME_TEASER
pages['portfolio.html'] = build_portfolio(page)
pages['index.html'] = pages['index.html'].replace('<section class="band steps">', HOME_TEASER + '<section class="band steps">', 1)
pages['about.html'] = pages['about.html'].replace('</main>', HOME_TEASER + '</main>', 1)
pages['partnerships.html'] = pages['partnerships.html'].replace('<p>Share the audience, goal, and shape of the collaboration. We’ll review it and follow up by email.</p>', '<p>Share the audience, goal, and shape of the collaboration. We’ll review it and follow up by email. <a href="/portfolio.html">Explore our portfolio of website and software projects.</a></p>', 1)

# ---------- Sitemap page + xml ----------
def sec(title, items): return f'<div><h2>{title}</h2><ul class="list">' + ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in items) + '</ul></div>'
core = [('/', 'Home'), ('/about.html', 'About'), ('/portfolio.html', 'Portfolio'), ('/how-it-works.html', 'How it works'), ('/pricing.html', 'Pricing'), ('/contact.html', 'Contact'), ('/quote.html', 'Project planner'), ('/partnerships.html', 'Partnerships'), ('/faq.html', 'FAQ'), ('/careers.html', 'Careers'), ('/blog.html', 'Journal'), ('/reviews.html', 'Reviews'), ('/testimonials.html', 'Testimonials'), ('/newsletter.html', 'Newsletter'), ('/support.html', 'Support and feedback'), ('/brand.html', 'Brand')]
legal = [('/privacy.html', 'Privacy policy'), ('/terms.html', 'Terms of service'), ('/cookies.html', 'Cookie policy'), ('/ai-policy.html', 'How we use AI'), ('/acceptable-use.html', 'Acceptable use'), ('/accessibility.html', 'Accessibility')]
sm = '<div class="smap">' + sec('Company', core) + sec('Legal', legal) + sec('Services', [(f'/services/{s["slug"]}.html', s['name']) for s in SERVICES]) + sec('Industries', [(f'/industries/{i[0]}.html', i[1]) for i in INDUSTRIES]) + sec('Careers', [(f'/careers/{c[0]}.html', c[1]) for c in CAREERS]) + sec('Guides', [(f'/guides/{g[0]}.html', g[1]) for g in GUIDES]) + sec('Journal', [(f'/journal/{x["slug"]}.html', E(x['title'])) for x in __import__('json').load(open(os.path.join(os.path.dirname(__file__), 'blog_posts.json'), encoding='utf-8')) if x.get('status') == 'published']) + sec('Glossary', [(f'/glossary/{slugify(g[0])}.html', E(g[0])) for g in GLOSSARY]) + '</div>'
pages['sitemap.html'] = page('sitemap.html', 'Site map | Wholewren', 'Every page on the Wholewren website.', hero('Site map', 'Every page on this site, in one place.') + f'<section class="band"><div class="wrap">{sm}</div></section>', cta=False)

# ---------- Write ----------
for d in ['services', 'industries', 'guides', 'glossary', 'careers', 'p']:
    shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)
for k, v in pages.items():
    os.makedirs(os.path.dirname(os.path.join(OUT, k)) or OUT, exist_ok=True)
    open(os.path.join(OUT, k), 'w').write(re.sub(r'\n{3,}', '\n\n', v))
css = open('base.css').read() + open('extra_css.txt').read() + open('site.css').read() + open('growth.css').read()
# Keep the extra Wholewren brand layer that production uses between the
# site-wide rules and operational form styles.
brand_css = open('brand_css.txt').read()
css = css.replace('/* Shared operational form styles */', '/* ' + brand_css[:-3] + '/* Shared operational form styles */', 1)
open(os.path.join(OUT, 'assets/style.css'), 'w').write(css)
idx = [k for k in pages if k not in ('404.html', 'brand.html', 'admin.html')]
with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for k in idx: f.write(f'  <url><loc>https://wholewren.com/{"" if k == "index.html" else k}</loc></url>\n')
    f.write('</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /brand.html\nSitemap: https://wholewren.com/sitemap.xml\n')
print(len(pages), 'pages')

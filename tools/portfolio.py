"""Public portfolio: only public, checked examples; no internal inventory or client claims."""
from html import escape

TITLE = "Portfolio | Wholewren"
DESCRIPTION = "Explore selected website implementations and business-tool examples from Wholewren's project portfolio."

WEBSITES = [
    ("TransContinental", "Industrial trading", "A corporate website implementation organised around wood and metals trading, with product information and enquiry paths.", "https://marksheininwork-netizen.github.io/transcontinental-int.com/", "TC", "forest", "Hosted implementation preview"),
    ("European Birch", "Marketplace", "A marketplace website implementation with product discovery, company information and a contact flow.", "https://marksheininwork-netizen.github.io/europeanbirch.com/", "EB", "sand", "Hosted implementation preview"),
    ("JT Perfumes", "Brand website", "An editorial fragrance storefront with a distinct visual identity and product presentation.", "https://jtperfumes.com/", "JT", "ink", "Public project website"),
    ("AllRoad", "Transport", "A company website implementation with clear service navigation and dedicated information pages.", "https://marksheininwork-netizen.github.io/allroad-transport/", "AR", "slate", "Hosted implementation preview"),
    ("Gesher", "Corporate website", "A structured business information site with a cohesive visual system and company navigation.", "https://marksheininwork-netizen.github.io/gesher.llc/", "GE", "forest", "Hosted implementation preview"),
    ("Solar Gulf Shipping", "Shipping", "A service-oriented website implementation with brand presentation and business enquiry navigation.", "https://marksheininwork-netizen.github.io/solargulfshipping.com/", "SG", "slate", "Hosted implementation preview"),
    ("Nereus", "Corporate website", "A clean corporate website implementation with service information and an enquiry path.", "https://marksheininwork-netizen.github.io/nereusllc.com/", "NE", "ink", "Hosted implementation preview"),
    ("Fargo Meridian", "Trading", "A trading website implementation with readable product information and structured business pages.", "https://marksheininwork-netizen.github.io/fargomeridian.com/", "FM", "sand", "Hosted implementation preview"),
]

TOOLS = [
    ("InvoiceChaser", "Business software", "A product example focused on invoice follow-up and easier payment tracking.", "https://marksheininwork-netizen.github.io/invoicechaser/", "IC", "forest", "Public product example"),
    ("QuotePilot", "Business software", "A product example for preparing quotes and tracking the next step with prospective customers.", "https://marksheininwork-netizen.github.io/quotepilot/", "QP", "sand", "Public product example"),
    ("LeadRescue", "Business software", "A product example for organising lead information and keeping follow-up tasks visible.", "https://marksheininwork-netizen.github.io/leadrescue/", "LR", "slate", "Public product example"),
]

CSS = """
<style>
.portfolio-hero{background:#303b31;color:#fff;padding-block:clamp(54px,8vw,112px)}
.portfolio-hero .wrap{display:grid;gap:28px;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);align-items:end}
.portfolio-hero h1{font-weight:700;font-size:clamp(43px,7.2vw,88px);line-height:1.02;max-width:11ch;letter-spacing:-.05em}
.portfolio-hero .lede{color:#e9dfd3;font-size:clamp(16px,2vw,19px);max-width:36em}
.portfolio-hero .kicker{color:#efbd9b}
.portfolio-hero .btn{margin-top:24px}
.portfolio-kicker{color:var(--soft);font-size:13px;font-weight:600;text-transform:uppercase;letter-spacing:.12em;margin-bottom:10px}
.portfolio-intro{max-width:58ch;color:var(--soft);margin-top:12px}
.portfolio-showcase{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:36px}
.portfolio-project{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:19px;overflow:hidden;background:var(--bg)}
.portfolio-art{position:relative;min-height:146px;display:flex;align-items:center;justify-content:center;overflow:hidden;isolation:isolate}
.portfolio-art::before,.portfolio-art::after{content:"";position:absolute;border:1px solid #ffffff38;border-radius:50%;width:260px;height:260px;z-index:-1;transform:rotate(-20deg)}
.portfolio-art::before{top:-170px;right:-85px}.portfolio-art::after{bottom:-178px;left:-80px}
.portfolio-art.forest{background:linear-gradient(140deg,#28372d,#597059);color:#f9f4eb}
.portfolio-art.sand{background:linear-gradient(145deg,#84472e,#bd7953);color:#fff7ed}
.portfolio-art.ink{background:linear-gradient(145deg,#181d21,#575653);color:#f7f4ee}
.portfolio-art.slate{background:linear-gradient(140deg,#2d4459,#516b7c);color:#f7f6ee}
.portfolio-monogram{font:600 clamp(42px,6vw,68px)/1 Poppins,Inter,sans-serif;letter-spacing:-.06em}
.portfolio-project-body{padding:22px;display:flex;flex-direction:column;align-items:flex-start;flex:1}
.portfolio-project-body h3{font-size:clamp(22px,2vw,26px);line-height:1.2;margin:10px 0}
.portfolio-project-body p{color:var(--soft);margin-bottom:15px}
.portfolio-status{font-size:12px;color:var(--phink);background:var(--ph);border-radius:999px;padding:5px 9px;font-weight:600;line-height:1.3}
.portfolio-open{display:inline-flex;align-items:center;gap:8px;min-height:44px;margin-top:auto;font-weight:600;text-underline-offset:4px}
.portfolio-open:hover{color:var(--brown)}
.portfolio-note{font-size:14px;max-width:75ch;color:var(--soft);margin-top:26px}
.portfolio-cta{background:var(--panel)}
.portfolio-cta .wrap{display:grid;gap:22px;grid-template-columns:1fr 1fr;align-items:center}
.portfolio-cta p{color:var(--soft);max-width:42ch;margin:0 0 20px}
.portfolio-cta .tel{min-height:48px}
@media(max-width:900px){.portfolio-showcase{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:620px){.portfolio-showcase,.portfolio-hero .wrap,.portfolio-cta .wrap{grid-template-columns:minmax(0,1fr)}.portfolio-hero h1{max-width:13ch}.portfolio-art{min-height:126px}.portfolio-project-body{padding:20px}}
@media(prefers-reduced-motion:reduce){.portfolio-open{transition:none}}
</style>
"""

def project_card(row):
    name, category, description, url, mark, tone, status = map(escape, row)
    return f"""<article class="portfolio-project">
<div class="portfolio-art {tone}" aria-hidden="true"><span class="portfolio-monogram">{mark}</span></div>
<div class="portfolio-project-body"><span class="portfolio-status">{status}</span><h3>{name}</h3>
<p class="portfolio-kicker">{category}</p><p>{description}</p>
<a class="portfolio-open" href="{url}" target="_blank" rel="noopener noreferrer" aria-label="Open {name} project in a new tab">View project <span aria-hidden="true">↗</span></a></div></article>"""

def body():
    return """<header class="band portfolio-hero"><div class="wrap">
<div><p class="kicker">Wholewren / Portfolio</p><h1>Digital work, with purpose.</h1></div>
<div><p class="lede">Explore selected website implementations and software projects. From clear business websites to tools that organise everyday workflows, these examples show a range of practical digital work.</p>
<a class="btn" href="#website-examples">Explore the work <span aria-hidden="true">↓</span></a></div></div></header>
<section class="band" id="website-examples"><div class="wrap"><p class="portfolio-kicker">01 / Website design &amp; development</p>
<h2>Website examples</h2><p class="portfolio-intro">Business and brand websites across commerce, industry and services. Explore the actual published examples.</p>
<div class="portfolio-showcase">""" + "".join(map(project_card, WEBSITES)) + """</div>
<p class="portfolio-note">Hosted implementations are portfolio previews, not official production company sites or endorsements. They demonstrate design, navigation, content presentation and development; they do not claim client relationships or measured business results.</p>
</div></section>
<section class="band" id="software-examples" style="background:var(--panel)"><div class="wrap"><p class="portfolio-kicker">02 / Product development</p><h2>Business-tool examples</h2>
<p class="portfolio-intro">Focused software examples for the things businesses need to keep track of.</p><div class="portfolio-showcase">""" + "".join(map(project_card, TOOLS)) + """</div>
<p class="portfolio-note">These public product examples show ideas and interfaces; a published example does not imply that a service is commercially available or fully released.</p></div></section>
<section class="band portfolio-cta"><div class="wrap"><div><p class="portfolio-kicker">03 / Work together</p><h2>Bring your next project to life.</h2></div>
<div><p>Need a website, a focused business tool or a development partner? Tell us what you need and we can agree on a written project scope.</p>
<a class="tel" href="/partnerships.html">Agency partnerships <span aria-hidden="true">→</span></a> <a class="more" href="/contact.html">Contact us →</a></div></div></section>"""

HOME_TEASER = """
<section class="band"><div class="wrap"><div class="split"><div><p class="kicker2">Selected work</p><h2>See what we can build.</h2></div><div class="prose"><p>Explore examples of website design, business software and digital products in our project portfolio.</p><p><a class="more" href="/portfolio.html">Explore our portfolio →</a></p></div></div></div></section>
"""

def build(page):
    return page('portfolio.html', TITLE, DESCRIPTION, body(), cta=False, crumbs=[('/portfolio.html','Portfolio')]).replace('</head>', CSS + '</head>', 1)

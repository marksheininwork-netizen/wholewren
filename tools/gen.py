import sys,os
out=sys.argv[1]
css=open('base.css').read()
css=css.replace('#wren{animation:none!important}','#wren{animation:none!important}')
css+='''
.page-hero{background:var(--moss);color:#fff}
.page-hero h1{font-size:clamp(40px,6vw,64px);font-weight:700}
.page-hero .lede{margin-top:14px}
.links a[aria-current=page]{opacity:1;text-decoration:underline;text-underline-offset:6px}
.mail{color:#fff}
.prose{max-width:68ch;color:var(--soft);font-size:17px}
.prose p+p{margin-top:14px}
.svc-list{display:grid;gap:20px;margin-top:8px}
.svc-row{display:grid;grid-template-columns:64px minmax(0,1fr);gap:20px;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:24px}
.svc-row svg{width:56px;height:56px}
.svc-row p{color:var(--soft);margin-top:6px}
.closing{background:var(--panel)}
.closing .wrap{display:flex;flex-wrap:wrap;gap:16px 32px;align-items:center;justify-content:space-between}
.closing .tel{font-size:18px;min-height:52px}
.more{display:inline-block;margin-top:22px;font-weight:600}
'''+open('extra_css.txt').read()
os.makedirs(out+'/assets',exist_ok=True)
open(out+'/assets/style.css','w').write(css.split('*/',1)[0]+'*/'+css.split('*/',1)[1])
scene=open('scene.svg').read()
TEL='<span class="num">+1 (917) 930-5128</span>'
BIRD='<svg viewBox="0 0 24 24" aria-hidden="true"><ellipse cx="11" cy="14" rx="8" ry="6" fill="#c98a55"/><circle cx="17" cy="9" r="4.5" fill="#c98a55"/><path d="M4 13 L1 5 L6 11Z" fill="#9a6236"/><path d="M21 9 L24 10 L21 11Z" fill="#ffd166"/><circle cx="18" cy="8.4" r="1" fill="#17241c"/></svg>'
NAV=[('index.html','Home'),('about.html','About'),('services.html','Services'),('p/index.html','Pages'),('contact.html','Contact')]
ICONS=['<circle cx="22" cy="22" r="18" fill="#d33a4f"/><circle cx="16" cy="16" r="5" fill="#f07b8a"/>',
'<path d="M4 34 C14 10 30 10 40 34Z" fill="#3f6b4c"/><path d="M22 6 L22 34" stroke="#9a6236" stroke-width="3"/>',
'<path d="M6 30 C16 14 30 12 40 8 C34 22 22 32 6 30Z" fill="#9a6236"/><circle cx="34" cy="12" r="3" fill="#ffd166"/>']
def page(fn,title,desc,body,pre='',head='',cta=True):
    links=''.join(f'<a class="nl" href="{pre}{h}"{" aria-current=\"page\"" if h==fn else ""}>{t}</a>' for h,t in NAV)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@500;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
{head}<link rel="stylesheet" href="{pre}assets/style.css">
<link rel="icon" href="data:image/svg+xml,{BIRD.replace('"',"'").replace('#','%23').replace(' aria-hidden=\'true\'','').replace('<svg','<svg xmlns=\'http://www.w3.org/2000/svg\'')}">
</head>
<body>
<nav aria-label="Main">
  <div class="wrap">
    <a class="mark" href="{pre}index.html" aria-label="Wholewren home">{BIRD}Wholewren</a>
    <div class="links">
      {links}
      <a class="tel" href="tel:+19179305128">{TEL}</a>
    </div>
  </div>
</nav>
{body}
{CLOSE if cta else ""}
<footer>
  <div class="wrap">
    <span class="mark">Wholewren</span>
    <a class="num" href="tel:+19179305128">+1 (917) 930-5128</a>
    <a href="mailto:support@wholewren.com">support@wholewren.com</a>
    <span class="flinks"><a href="{pre}faq.html">FAQ</a><a href="{pre}privacy.html">Privacy</a><a href="{pre}terms.html">Terms</a></span>
    <span style="margin-left:auto">© <span id="yr">2026</span> Wholewren</span>
  </div>
</footer>
<script src="{pre}assets/site.js"></script>
</body>
</html>
'''
CLOSE='<section class="band closing"><div class="wrap"><h2>Talk to Wholewren</h2><a class="tel" href="tel:+19179305128">Call '+TEL+'</a></div></section>'
def ph(t='Placeholder'): return f'<span class="ph">{t}</span>'
def hero(h,l,tag='Placeholder text'):
    return f'<header class="band page-hero"><div class="wrap">{ph(tag)}<h1>{h}</h1><p class="lede">{l}</p></div></header>'
SVC=[('Service one','Name and a two-line description of your main service.'),('Service two','Name and a two-line description of a second service.'),('Service three','Name and a two-line description of a third service.')]
cards=''.join(f'<div class="card"><svg viewBox="0 0 44 44" aria-hidden="true">{ICONS[i]}</svg><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(SVC))
pages={}
pages['index.html']=page('index.html','Wholewren','Wholewren. Call +1 (917) 930-5128.',f'''
<header class="band hero" id="top">
  <div class="wrap">
    <div>{ph('Placeholder headline')}<h1>Wholewren</h1></div>
    <div>
      <p class="lede">A short line here will say what Wholewren does and who it is for.</p>
      <div class="cta">
        <a class="tel" href="tel:+19179305128">Call {TEL}</a>
        <a class="btn" href="contact.html">Send a message</a>
      </div>
    </div>
  </div>
  {scene}
</header>
<section class="band about">
  <div class="wrap">
    <div>{ph('Placeholder section')}<h2>About Wholewren</h2></div>
    <div class="txt"><p>A short introduction to the business goes here: what Wholewren does, who it helps and what makes it different.</p><a class="more" href="about.html">More about us</a></div>
  </div>
</section>
<section class="band" style="background:var(--panel)">
  <div class="wrap">{ph('Placeholder section')}<h2>What we offer</h2><div class="grid3">{cards}</div><a class="more" href="services.html">See all services</a></div>
</section>
<section class="band steps">
  <div class="wrap">
    {ph('Placeholder steps, edit to match how you work')}
    <h2>How it works</h2>
    <ol>
      <li><b>Get in touch</b><span>Call <a class="num" href="tel:+19179305128">+1 (917) 930-5128</a> or send a message.</span></li>
      <li><b>Talk it through</b><span>A short conversation about what you need and when.</span></li>
      <li><b>Get started</b><span>The next step depends on the service. This line will say what happens.</span></li>
    </ol>
  </div>
</section>''')
pages['about.html']=page('about.html','About Wholewren','About Wholewren.',hero('About Wholewren','Who we are and why we started.')+f'''
<section class="band"><div class="wrap prose">
<p>This is where the story of Wholewren goes: what the business does, who it helps, and what makes it different.</p>
<p>Two or three short paragraphs work best. Include where you work, how long you have been doing it, and the kind of customer you serve.</p>
<p>A photo of the team or the work can sit beside this text later.</p>
</div></section>''')
rows=''.join(f'<div class="svc-row"><svg viewBox="0 0 44 44" aria-hidden="true">{ICONS[i]}</svg><div><h3>{t}</h3><p>{d} Add who it is for, what is included and, if you like, a starting price.</p></div></div>' for i,(t,d) in enumerate(SVC))
pages['services.html']=page('services.html','Wholewren services','Services from Wholewren.',hero('Services','Everything Wholewren offers, in one place.')+f'<section class="band"><div class="wrap">{ph("Placeholder services")}<div class="svc-list">{rows}</div></div></section>')
pages['contact.html']=page('contact.html','Contact Wholewren','Contact Wholewren at +1 (917) 930-5128.',hero('Contact Wholewren','The quickest way to reach us is by phone.','Hours and area still to add')+f'''
<section class="band contact">
  <div class="wrap">
    <div>
      <div class="callbox" style="margin-top:0">
        <span style="color:#dbe7dd">Call or text</span>
        <a class="big num" href="tel:+19179305128">+1 (917) 930-5128</a>
        <div class="row"><a class="tel" href="tel:+19179305128">Call now</a><button class="btn" id="copy" type="button">Copy number</button></div>
      </div>
      <p class="note" style="margin-top:16px;font-size:16px">Email: <a href="mailto:support@wholewren.com">support@wholewren.com</a></p>
      <p class="note" style="margin-top:8px">{ph('Placeholder')} Opening hours and service area go here.</p>
    </div>
    <form id="f" novalidate>
      <label for="n">Name<input id="n" name="n" autocomplete="name" required></label>
      <label for="c">Phone or email<input id="c" name="c" autocomplete="email" required></label>
      <label for="m">How can we help?<textarea id="m" name="m" required></textarea></label>
      <button class="btn send" type="submit">Send message</button>
      <p id="ok" role="status"></p>
      <p class="note">This form doesn't send yet. Until it's connected, please call or email.</p>
    </form>
  </div>
</section>''')
exec(open('extra.py').read())
for k,v in pages.items(): open(f'{out}/{k}','w').write(v)

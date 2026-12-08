FAQ=[('What does Wholewren do?','A one or two sentence answer goes here.'),('Where do you work?','Your service area goes here.'),('How do I book or get a quote?','Call +1 (917) 930-5128 or email support@wholewren.com. Add any booking steps here.'),('What are your hours?','Opening hours go here.'),('How much does it cost?','A note on pricing, or how quotes work, goes here.')]
pages['faq.html']=page('faq.html','Wholewren FAQ','Common questions about Wholewren.',hero('Questions and answers','Quick answers to what people ask most.','Placeholder questions')+'<section class="band faq"><div class="wrap">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)+'</div></section>')
LEGAL='<p><b>This is a placeholder, not a legal document.</b> Replace it with text written or reviewed for Wholewren before relying on it.</p>'
pages['privacy.html']=page('privacy.html','Wholewren privacy policy','Wholewren privacy policy.',hero('Privacy policy','How Wholewren handles your information.','Placeholder, not legal advice')+f'<section class="band"><div class="wrap prose">{LEGAL}<p>Sections usually covered: what information is collected, how it is used, who it is shared with, how long it is kept, your choices, and how to contact us at support@wholewren.com.</p></div></section>',cta=False)
pages['terms.html']=page('terms.html','Wholewren terms','Wholewren terms of service.',hero('Terms of service','The terms for using Wholewren and this website.','Placeholder, not legal advice')+f'<section class="band"><div class="wrap prose">{LEGAL}<p>Sections usually covered: services, bookings and payment, cancellations, liability, and contact details.</p></div></section>',cta=False)
pages['404.html']=page('404.html','Page not found','Page not found.',hero('Page not found','That page does not exist. Try the home page, or call us.','Error page')+'<section class="band"><div class="wrap"><a class="tel" href="/">Back to home</a></div></section>',pre='/',head='<meta name="robots" content="noindex">')
COL=[('Moss','#1f3a2b','Main colour: header, hero, footer'),('Moss light','#3f6b4c','Buttons and leaves'),('Wren brown','#9a6236','Support colour'),('Bark','#6d4224','How it works band'),('Berry','#d33a4f','Call buttons, the one accent'),('Sunlight','#ffd166','Focus ring, beak'),('Ink','#17241c','Body text'),('Paper','#ffffff','Page background')]
sw=''.join(f'<div class="sw"><i style="background:{h}"></i><div><b>{n}</b><code>{h}</code><br><span class="note">{u}</span></div></div>' for n,h,u in COL)
typo=('<div><small>Display, Familjen Grotesk 700, 64px</small><span style="font:700 clamp(40px,6vw,64px)/1.05 Familjen Grotesk,sans-serif;letter-spacing:-.02em">Wholewren</span></div>'
 '<div><small>Heading, Familjen Grotesk 700, 42px</small><span style="font:700 clamp(28px,4vw,42px)/1.1 Familjen Grotesk,sans-serif;letter-spacing:-.02em">What we offer</span></div>'
 '<div><small>Subheading, Familjen Grotesk 700, 21px</small><span style="font:700 21px/1.2 Familjen Grotesk,sans-serif">Service one</span></div>'
 '<div><small>Body, Inter 400, 16 to 17px</small><span>A short paragraph set in Inter reads clearly at every size, on phones and laptops.</span></div>')
logos=('<figure style="background:#1f3a2b"><img src="assets/logo/wholewren-wordmark-light.svg" alt="Wholewren wordmark, light"><figcaption style="color:#dbe7dd">Wordmark on moss</figcaption></figure>'
 '<figure style="background:#fff"><img src="assets/logo/wholewren-wordmark.svg" alt="Wholewren wordmark"><figcaption style="color:#4b5a50">Wordmark on white</figcaption></figure>'
 '<figure style="background:#fff"><img src="assets/logo/wholewren-mark.svg" alt="Wholewren wren mark" style="height:96px"><figcaption style="color:#4b5a50">Wren mark, for icons</figcaption></figure>')
pages['brand.html']=page('brand.html','Wholewren brand','Wholewren colours, type and logo files.',hero('Brand','Colours, type and logo files for Wholewren.','Interim logo until the final files arrive')+f'<section class="band"><div class="wrap"><h2>Logo</h2><p class="note" style="margin-top:8px">Interim text wordmark. The final logo files will replace these.</p><div class="logos">{logos}</div></div></section><section class="band" style="background:var(--panel)"><div class="wrap"><h2>Colours</h2><div class="swatches">{sw}</div></div></section><section class="band"><div class="wrap"><h2>Type</h2><div class="typo">{typo}</div></div></section>',head='<meta name="robots" content="noindex">',cta=False)
N=200
import random
LW="lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua enim ad minim veniam quis nostrud exercitation ullamco laboris nisi aliquip ex ea commodo consequat duis aute irure in reprehenderit voluptate velit esse cillum fugiat nulla pariatur excepteur sint occaecat cupidatat non proident sunt culpa qui officia deserunt mollit anim id est laborum".split()
def sent(R,a=8,b=16):
    w=[R.choice(LW) for _ in range(R.randint(a,b))];return ' '.join(w).capitalize()+'.'
def para(R): return ' '.join(sent(R) for _ in range(R.randint(3,5)))
def head(R): return ' '.join(R.choice(LW) for _ in range(R.randint(2,4))).capitalize()
TITLES={}
for i in range(1,N+1):
    R=random.Random(i)
    t=head(R);TITLES[i]=t
    secs=''.join(f'<h2 style="font-size:28px;margin-top:36px">{head(R)}</h2><p>{para(R)}</p><p>{para(R)}</p>' for _ in range(3))
    prev=f'<a href="page-{i-1:03d}.html">Previous page</a>' if i>1 else ''
    nxt=f'<a href="page-{i+1:03d}.html">Next page</a>' if i<N else ''
    body=f'<header class="band page-hero"><div class="wrap"><span class="ph">Filler text</span><h1>{t}</h1><p class="lede">{sent(R)}</p></div></header><section class="band"><div class="wrap prose"><p>{para(R)}</p>{secs}<p class="pager"><a href="index.html">All pages</a>{prev}{nxt}</p></div></section>'
    pages[f'p/page-{i:03d}.html']=page(f'p/page-{i:03d}.html',f'{t} | Wholewren',sent(R,6,10),body,pre='../')
pages['p/index.html']=page('p/index.html','All pages | Wholewren','Every page on the Wholewren website.',f'<header class="band page-hero"><div class="wrap"><span class="ph">Filler titles</span><h1>All pages</h1><p class="lede">{N} pages, in order.</p></div></header><section class="band"><div class="wrap"><ol class="plist">'+''.join(f'<li><a href="page-{i:03d}.html">{TITLES[i]}</a></li>' for i in range(1,N+1))+'</ol></div></section>',pre='../')
os.makedirs(out+'/p',exist_ok=True)

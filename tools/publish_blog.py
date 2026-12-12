"""Render tools/blog_posts.json into the static journal while keeping site branding."""
import json, os, re, html
ROOT=os.path.dirname(os.path.dirname(__file__))
with open(os.path.join(ROOT,'tools','blog_posts.json'),encoding='utf-8') as f: posts=json.load(f)
source=open(os.path.join(ROOT,'blog.html'),encoding='utf-8').read()
def esc(x): return html.escape(str(x),quote=True)
def shell(title,description,slug,body):
    out=re.sub(r'<title>.*?</title>',f'<title>{esc(title)}</title>',source,count=1,flags=re.S)
    out=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{esc(description)}">',out,count=1)
    out=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="https://wholewren.com/{slug}">',out,count=1)
    return re.sub(r'(<main id="main">).*?(</main>)',r'\1'+body+r'\2',out,count=1,flags=re.S)
live=[p for p in posts if p.get('status')=='published']
items=[]
for p in live:
    slug=esc(p['slug']); title=esc(p['title']); category=esc(p['category']); excerpt=esc(p['excerpt'])
    items.append(f'<article class="blog-article"><p class="kicker2">{category} · {int(p["read_minutes"])} min read</p><h2><a href="/journal/{slug}.html">{title}</a></h2><p>{excerpt}</p><a class="more" href="/journal/{slug}.html">Read article →</a></article>')
    article=f'<header class="band page-hero"><div class="wrap"><p class="kicker">{category} · {int(p["read_minutes"])} min read</p><h1>{title}</h1><p class="lede">{excerpt}</p><p class="note">Published {esc(p["published"])}</p></div></header><section class="band"><div class="wrap narrow prose">{p["html"]}<p class="pager"><a href="/blog.html">Back to the Journal</a></p></div></section>'
    out=shell(f'{title} | Wholewren Journal',excerpt,f'journal/{slug}.html',article)
    dest=os.path.join(ROOT,'journal',slug+'.html'); os.makedirs(os.path.dirname(dest),exist_ok=True);open(dest,'w',encoding='utf-8').write(out)
body='<header class="band page-hero"><div class="wrap"><p class="kicker">Wholewren Journal</p><h1>Practical ideas for websites, marketing and useful digital tools</h1><p class="lede">Clear guidance for building a thoughtful online presence.</p></div></header><section class="band"><div class="wrap blog-list">'+''.join(items)+'</div></section>'
open(os.path.join(ROOT,'blog.html'),'w',encoding='utf-8').write(shell('Journal | Wholewren','Practical ideas for websites, marketing and responsible automation.','blog.html',body))

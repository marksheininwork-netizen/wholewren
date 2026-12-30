# Executed inside site.py: uses page, hero, cards, faq_block, steps_band, pages, SERVICES, etc.
def legal(path, title, desc, sections, intro):
    toc = ''.join(f'<a href="#{slugify(h)}">{h}</a>' for h, _ in sections)
    body = ''.join(f'<h2 id="{slugify(h)}">{h}</h2>' + ''.join(f'<p>{p}</p>' for p in ps) for h, ps in sections)
    pages[path] = page(path, f'{title} | Wholewren', desc, hero(title, intro, f'Last updated {UPDATED}') + f'<section class="band"><div class="wrap split legal"><nav class="toc" aria-label="On this page">{toc}</nav><div class="prose">{body}</div></div></section>', cta=False, crumbs=[(f'/{path}', title)])

# About
pages['about.html'] = page('about.html', 'About | Wholewren', 'Wholewren makes marketing content and sets up digital and AI tools for businesses.', hero('About Wholewren', 'We help businesses look good online and answer every customer, using AI to do more of the work.') + f'''
<section class="band"><div class="wrap split"><div><h2>What we do</h2></div><div class="prose"><p>Wholewren makes social media videos, images and posts, writes and sends newsletters, builds websites, and sets up AI assistants, AI receptionists and business email. We also handle the smaller jobs that keep a business running online, from local listings to review replies and automations.</p><p>Most of our clients are busy owners and small teams who know they should be doing more online but do not have the hours. We take it off their plate.</p></div></div></section>
<section class="band" style="background:var(--panel)"><div class="wrap"><h2>How we work</h2><div class="incs">
<div class="inc">{icon(0)}<h3>AI for speed, people for judgement</h3><p>AI tools draft, edit and generate. We decide what is good enough and what is true.</p></div>
<div class="inc">{icon(1)}<h3>You approve everything</h3><p>Nothing is posted, sent or switched on without your say-so.</p></div>
<div class="inc">{icon(2)}<h3>You own your stuff</h3><p>Accounts, domains, files and content stay in your name.</p></div>
<div class="inc">{icon(3)}<h3>Plain language</h3><p>No jargon in our reports or our invoices. If something is unclear, ask.</p></div>
<div class="inc">{icon(0)}<h3>Honest marketing</h3><p>No fake reviews, no invented results and no misleading AI images. See our <a href="/acceptable-use.html">acceptable use policy</a>.</p></div>
<div class="inc">{icon(1)}<h3>Upfront about AI</h3><p>Customers are told when they talk to an AI. Read <a href="/ai-policy.html">how we use AI</a>.</p></div>
</div></div></section>
{steps_band()}''', crumbs=[('/about.html', 'About')])

# How it works
pages['how-it-works.html'] = page('how-it-works.html', 'How it works | Wholewren', 'How working with Wholewren works, from first call to monthly updates.', hero('How it works', 'From first call to work you are happy with, in four steps.') + steps_band('The four steps') + f'''
<section class="band"><div class="wrap split"><div><h2>What we need from you</h2></div><ul class="list big"><li>Twenty to thirty minutes for a first call</li><li>Access to the accounts we will work on, added as a team member so you keep ownership</li><li>Your logo, photos and anything you already have</li><li>Quick approvals, usually once a week or once a month</li></ul></div></section>
<section class="band" style="background:var(--panel)"><div class="wrap split"><div><h2>Questions</h2></div>{faq_block([("How quickly can you start?","Usually within days of agreeing the plan. Larger projects such as websites get a timeline in the quote."),("Is there a long contract?","Monthly work runs month to month unless we agree otherwise in writing."),("Can I pause or cancel?","Yes, with the notice period in your agreement.")])}</div></section>''', crumbs=[('/how-it-works.html', 'How it works')])

# Pricing
pages['pricing.html'] = page('pricing.html', 'Pricing | Wholewren', 'How Wholewren pricing works: one-off projects, monthly plans and add-ons, quoted after a short call.', hero('Pricing', 'Every business needs something different, so we quote after a short call. Here is how pricing works.') + f'''
<section class="band"><div class="wrap"><div class="grid3">
<div class="card">{icon(0)}<h3>One-off projects</h3><p>A fixed price for a defined result, such as a website, brand kit, email setup or AI receptionist setup.</p></div>
<div class="card">{icon(1)}<h3>Monthly plans</h3><p>Ongoing work at a set monthly price, such as social media, newsletters, review replies or a website care plan.</p></div>
<div class="card">{icon(2)}<h3>Usage-based tools</h3><p>Some tools, like AI receptionists and email accounts, have running costs that depend on how much they are used. We explain these upfront.</p></div>
</div></div></section>
<section class="band" style="background:var(--panel)"><div class="wrap split"><div><h2>What every quote includes</h2></div><ul class="list big"><li>Exactly what we will deliver</li><li>Timeline and number of revision rounds</li><li>Any third-party costs, billed to you directly where possible</li><li>Notice period for monthly work</li></ul></div></section>''', crumbs=[('/pricing.html', 'Pricing')])

# Contact
opts = ''.join(f'<option>{s["name"]}</option>' for s in SERVICES)
pages['contact.html'] = page('contact.html', 'Contact | Wholewren', 'Contact Wholewren: call +1 (917) 930-5128 or email support@wholewren.com.', hero('Contact Wholewren', 'The quickest way to reach us is by phone.') + f'''
<section class="band contact"><div class="wrap">
  <div>
    <div class="callbox" style="margin-top:0"><span style="color:#E9DFD3">Call or text</span><a class="big num" href="{TELH}">+1 (917) 930-5128</a><div class="row"><a class="tel" href="{TELH}">Call now</a><button class="btn" id="copy" type="button">Copy number</button></div></div>
    <p class="note" style="margin-top:16px;font-size:16px">Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
  <form id="contact-form" action="https://formsubmit.co/marksheininwork@gmail.com" method="POST" data-ops-form>
    <input type="hidden" name="_subject" value="Wholewren contact enquiry"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="true"><input type="hidden" name="_next" value="https://wholewren.com/thanks.html"><input type="hidden" name="form_type" value="Contact enquiry"><label class="honey-wrap" aria-hidden="true">Leave this field empty<input name="_honey" tabindex="-1" autocomplete="off"></label>
    <label for="n">Name<input id="n" name="name" autocomplete="name" required maxlength="160"></label>
    <label for="c">Email<input id="c" name="email" type="email" autocomplete="email" required maxlength="254"></label>
    <label for="s">What do you need help with?<select id="s" name="service"><option>Not sure yet</option>{opts}</select></label>
    <label for="m">Tell us a bit more<textarea id="m" name="message" minlength="15" maxlength="4000" required></textarea></label>
    <label class="check"><input type="checkbox" name="contact_permission" value="yes" required> Wholewren may contact me about this enquiry.</label>
    <button class="btn send" type="submit">Send message</button><p class="form-status" role="status" aria-live="polite"></p>
    <p class="note">Your message is sent to Wholewren for review. Read our <a href="/privacy.html">privacy policy</a>.</p>
  </form>
</div></section>''', cta=False, crumbs=[('/contact.html', 'Contact')])

# FAQ
FAQS = [
 ('Getting started', [('What does Wholewren do?','We make marketing content and set up digital tools for businesses: social media videos, images and posts, newsletters, websites, AI assistants, AI receptionists, business email, local listings, review replies, automations, copywriting and translation.'),('How do I get started?',f'Call +1 (917) 930-5128 or send a message. We have a short call, then send a written plan and quote.'),('Do you work with businesses like mine?','We work with many kinds of businesses. See the industries page, or just ask.')]),
 ('Working together', [('Do I approve everything?','Yes. Nothing is published, sent or switched on without your approval.'),('Do I keep ownership of my accounts and content?','Yes. We work on accounts in your name, added as a team member, and you own the content we make for you once paid.'),('How do we communicate?','By email, phone or video call, whichever suits you.'),('How quickly will you reply?','We aim to reply to messages within one business day.')]),
 ('AI', [('Will my content look like AI?','We edit every piece for your voice and check images closely. The goal is content that looks and sounds like your business.'),('Do you tell customers they are talking to AI?','Yes. AI assistants and receptionists identify themselves as automated.'),('Is my information used to train AI models?','We choose tools and settings that do not use your business data to train public models wherever those options exist. See how we use AI.')]),
 ('Pricing and billing', [('How much does it cost?','It depends on what you need. We quote after a short call. See how pricing works.'),('Are there contracts?','One-off projects have a fixed scope. Monthly work runs month to month unless agreed otherwise.'),('Who pays for tools like email accounts?','Third-party tools are billed to you directly where possible, so they stay in your name.')]),
]
fq = ''.join(f'<h2 class="grp">{g}</h2>{faq_block(qs)}' for g, qs in FAQS)
pages['faq.html'] = page('faq.html', 'FAQ | Wholewren', 'Answers to common questions about Wholewren, AI, ownership, approvals and pricing.', hero('Frequently asked questions', 'Quick answers to what people ask most.') + f'<section class="band"><div class="wrap narrow">{fq}</div></section>', crumbs=[('/faq.html', 'FAQ')])

# Legal
legal('privacy.html', 'Privacy policy', 'How Wholewren collects, uses and protects personal information.', [
 ('Who we are', [f'Wholewren ("we", "us") provides digital marketing, website and AI services. You can contact us about privacy at <a href="mailto:{EMAIL}">{EMAIL}</a> or +1 (917) 930-5128.']),
 ('Information we collect', ['Information you give us: your name, contact details and message when you use our forms. Form submissions are processed by FormSubmit and delivered to our business inbox for manual review.', 'Information from your use of this website: our host and font provider receive technical information such as your IP address, browser type and the pages requested, as part of serving the site.', 'Client information: when we work for you, we handle the business information, files and account access you share with us.']),
 ('How we use it', ['To reply to you, provide and improve our services, send invoices, keep records we are required to keep, and keep our website secure. We do not sell personal information.']),
 ('Service providers', ['We use website hosting (GitHub Pages), Google Fonts, Gmail and FormSubmit for form delivery, and AI tools used to deliver client work. Form providers receive the fields you submit. We review newsletter subscription and unsubscribe requests manually; we do not currently run automated newsletter campaigns.']),
 ('AI tools', ['When we use AI tools on client work, we choose tools and settings that do not use your information to train public models wherever that option exists. See <a href="/ai-policy.html">how we use AI</a>.']),
 ('Website chat', ["The website chat assistant sends your chat messages to Wholewren's own n8n automation server. An AI model hosted by Wholewren answers them, with no third-party AI provider. Messages may be stored briefly as conversation memory so the assistant can answer follow-up questions. Our n8n server may also save chat messages and replies in its workflow execution records. Please do not share sensitive personal information in the chat.", "The chat stores a chat session ID in your browser's local storage under the name <code>n8n-chat/sessionId</code>. This ID is sent with your chat messages to link them to the same conversation."]),
 ('Cookies', ['This website does not use advertising or tracking cookies. See our <a href="/cookies.html">cookie policy</a>.']),
 ('How long we keep it', ['We keep enquiries for as long as needed to respond and follow up, and client records for as long as needed for the work and for legal, tax and accounting purposes.']),
 ('Your choices and rights', [f'You can ask to see, correct or delete personal information we hold about you, or object to how we use it. Depending on where you live, you may have further rights under laws such as the GDPR or US state privacy laws. Email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will respond within the time the law requires.']),
 ('Children', ['Our services are for businesses and are not directed at children under 13.']),
 ('Changes', ['We will update this page when our practices change and show the date of the latest update at the top.']),
], 'How we collect, use and protect personal information.')
legal('terms.html', 'Terms of service', 'The terms for using the Wholewren website and services.', [
 ('About these terms', ['These terms apply to your use of wholewren.com. Work we do for clients is also covered by the written quote or agreement for that work, which takes priority if the two differ.']),
 ('Using this website', ['You may use this website for lawful purposes. Do not try to disrupt it, access it in unauthorised ways or copy it in bulk.']),
 ('Our content', ['Text, designs and graphics on this website belong to Wholewren unless stated otherwise. Our free guides may be shared with a link back to the original page.']),
 ('Client work', ['Each project is described in a written quote or agreement covering scope, price, timeline, revisions and notice. Once paid, you own the final deliverables we create for you, except for third-party materials such as stock media, fonts and software, which remain under their own licences.', 'You are responsible for making sure information and materials you give us are accurate and that you have the right to use them.', 'Content is published only after your approval. You are responsible for approved content once published.']),
 ('Third-party services', ['Our work often uses platforms such as social networks, email providers, website hosts and AI tools. Their terms apply to your accounts with them, and we are not responsible for their outages, policy changes or decisions.']),
 ('No guarantees of results', ['We do our best work, but we cannot guarantee specific results such as rankings, followers, enquiries or sales.']),
 ('Liability', ['To the extent the law allows, our total liability for any claim relating to our services is limited to the amount you paid us for the services in question in the three months before the claim.']),
 ('Changes', ['We may update these terms. The date at the top shows the latest version.']),
 ('Contact', [f'Questions about these terms: <a href="mailto:{EMAIL}">{EMAIL}</a>.']),
], 'The terms for using this website and working with us.')
legal('cookies.html', 'Cookie policy', 'What cookies and similar storage wholewren.com uses.', [
 ('Summary', ['We do not use advertising, analytics or tracking cookies on this website.']),
 ('What we store', ['When you choose an option in the cookie banner, we save that choice in your browser\'s local storage under the name <code>ww-cookie</code>, so we do not ask again. It stays until you clear your browser storage. It is not sent to us or anyone else.', 'The website chat assistant sends your chat messages to Wholewren\'s own n8n automation server. An AI model hosted by Wholewren answers them, with no third-party AI provider. Messages may be stored briefly as conversation memory so the assistant can answer follow-up questions. Our n8n server may also save chat messages and replies in its workflow execution records. Please do not share sensitive personal information in the chat. The chat stores a chat session ID in your browser\'s local storage under the name <code>n8n-chat/sessionId</code>. This ID is sent with your chat messages to link them to the same conversation. For more details, see our <a href="/privacy.html#website-chat">privacy policy</a>.']),
 ('Third parties', ['Fonts on this site are loaded from Google Fonts, which receives your IP address and browser details to deliver the font files. Our host, GitHub Pages, may keep technical logs to run and secure the service.']),
 ('Changing your choice', ['Use the "Cookie settings" link in the footer of any page to see the banner again, or clear this site\'s data in your browser settings.']),
 ('If this changes', ['If we ever add analytics or other non-essential cookies, we will update this policy and ask for your consent first where the law requires it.']),
], 'What this website stores in your browser, and why.')
legal('ai-policy.html', 'How we use AI', 'How Wholewren uses AI tools in client work, and the rules we follow.', [
 ('Why we use AI', ['AI tools help us draft text, edit video, generate and clean up images, create voiceovers, translate, and build assistants and automations. They let us work faster and try more ideas.']),
 ('People stay responsible', ['A person reviews AI output before it reaches you, and you approve work before it is published or switched on. We check facts, names, prices and images for mistakes.']),
 ('Being upfront', ['AI assistants and AI receptionists we set up tell people they are automated, and make it easy to reach a human.', 'We do not use AI to create images or videos that could mislead people about real people, products, places or events.']),
 ('Your information', ['We share only the information each task needs with AI tools. We choose business plans and settings that do not use your data to train public models wherever that option exists, and we can tell you which tools are used on your work.']),
 ('Limits', ['AI can make mistakes. Assistants we build are limited to your approved information and told to say when they do not know. They do not give medical, legal or financial advice.']),
 ('Questions', [f'Ask us anything about how AI is used on your work at <a href="mailto:{EMAIL}">{EMAIL}</a>.']),
], 'The tools we use, and the rules we follow when we use them.')
legal('acceptable-use.html', 'Acceptable use policy', 'Work Wholewren will not do, to keep marketing honest and lawful.', [
 ('Why we have this policy', ['AI makes it easy to produce content quickly. We want everything we make to be honest and lawful.']),
 ('We will not create', ['Fake reviews, testimonials or endorsements.', 'Content that impersonates real people or businesses, or deepfakes of real people without their consent.', 'Misleading claims about products, prices, results, health or finances.', 'Spam, including bulk messages to people who have not opted in.', 'Content that harasses, discriminates or breaks platform rules or the law.']),
 ('If a request crosses the line', ['We will explain why and suggest an honest alternative. We may end work that requires breaking this policy.']),
], 'The kinds of work we will not do.')
legal('accessibility.html', 'Accessibility statement', 'Wholewren\'s commitment to an accessible website.', [
 ('Our goal', ['We want this website to be usable by everyone, and we aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA.']),
 ('What we do', ['Readable text sizes and strong colour contrast, a layout that works on phones and when zoomed, a skip link and visible keyboard focus, descriptive links and labelled form fields, and respect for reduced-motion settings.']),
 ('Known limits', ['Some decorative illustrations are hidden from screen readers. If you find something that does not work for you, please tell us.']),
 ('Feedback', [f'Call +1 (917) 930-5128 or email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will help and fix the problem.']),
], 'How we make this website usable for everyone.')

# Brand
COL = [('Ink','#191717','Header, footer, main text'),('Wren rust','#A05635','Logo, buttons, the main accent'),('Ember','#D9875F','Accent on dark backgrounds'),('Bark','#6B3520','Deep accent, hover states'),('Clay','#EBD9C8','Soft fills'),('Cream','#FAF5EC','Panels and light backgrounds'),('Stone','#6E6763','Secondary text'),('White','#FFFFFF','Page background')]
sw = ''.join(f'<div class="sw"><i style="background:{h}"></i><div><b>{n}</b><code>{h}</code><br><span class="note">{u}</span></div></div>' for n, h, u in COL)
typo = ('<div><small>Display, Poppins 700</small><span style="font:700 clamp(40px,6vw,64px)/1.05 Poppins,sans-serif;letter-spacing:-.01em">Wholewren</span></div>'
 '<div><small>Heading, Poppins 700</small><span style="font:700 clamp(28px,4vw,42px)/1.1 Poppins,sans-serif;letter-spacing:-.01em">What we do</span></div>'
 '<div><small>Subheading, Poppins 600</small><span style="font:600 21px/1.2 Poppins,sans-serif">AI receptionist</span></div>'
 '<div><small>Body, Inter 400</small><span>A short paragraph set in Inter reads clearly at every size, on phones and laptops.</span></div>')
L='/assets/brand/logos/'
LOGOS=[('wholewren-wordmark.svg','#fff','Primary wordmark','#6E6763'),('wholewren-wordmark-reversed.svg','#191717','Reversed wordmark','#E9DFD3'),('wholewren-icon.svg','#fff','Winged w icon','#6E6763'),('wholewren-circle-rust.svg','#FAF5EC','Circle badge, rust','#6E6763'),('wholewren-circle-ink.svg','#FAF5EC','Circle badge, ink','#6E6763'),('wholewren-circle-cream.svg','#EBD9C8','Circle badge, cream','#6E6763'),('wholewren-circle-ink-cream.svg','#FAF5EC','Circle badge, ink and cream','#6E6763'),('wholewren-app-icon-rounded.svg','#fff','App icon','#6E6763'),('wholewren-app-icon-ink.svg','#fff','App icon, ink','#6E6763')]
logos=''.join(f'<figure style="background:{bg}"><img src="{L}{f}" alt="{n}" class="{"wide" if "wordmark" in f else "sq"}"><figcaption style="color:{c}">{n}<br><a href="{L}{f}" style="color:inherit">Download SVG</a></figcaption></figure>' for f,bg,n,c in LOGOS)
pages['brand.html'] = page('brand.html', 'Brand | Wholewren', 'Wholewren logos, colours and type.', hero('Brand', 'The Wholewren logo, colours and type, for anyone making something with our name on it.') + f'<section class="band"><div class="wrap"><h2>Logo</h2><div class="logos">{logos}</div><p class="note" style="margin-top:16px">Link preview image: <a href="{L}wholewren-og-image.png">wholewren-og-image.png</a></p></div></section><section class="band" style="background:var(--panel)"><div class="wrap"><h2>Colours</h2><div class="swatches">{sw}</div></div></section><section class="band"><div class="wrap"><h2>Type</h2><div class="typo">{typo}</div></div></section>', noindex=True, cta=False)

# 404
pages['404.html'] = page('404.html', 'Page not found | Wholewren', 'Page not found.', hero('Page not found', 'That page does not exist or has moved.') + f'<section class="band"><div class="wrap"><div class="row"><a class="tel" href="/">Go to the home page</a><a class="btn ghost" href="/sitemap.html">See every page</a></div></div></section>', noindex=True)

/* First-visit website terms acknowledgment. No network requests or tracking. */
(() => {
  'use strict';
  const VERSION = '2026-12-22.1';
  const KEY = 'wholewren:website-terms';
  const legalPaths = new Set(['/terms.html', '/privacy.html', '/cookies.html', '/acceptable-use.html', '/accessibility.html', '/ai-policy.html']);
  if (legalPaths.has(window.location.pathname)) return;
  let accepted = false;
  for (const storage of ['localStorage', 'sessionStorage']) {
    try { accepted ||= window[storage].getItem(KEY) === VERSION; } catch (_) {}
  }
  if (accepted) return;
  if (!document.body || document.getElementById('ww-terms-entry')) return;
  const dialog = document.createElement('dialog');
  dialog.id = 'ww-terms-entry';
  dialog.setAttribute('aria-labelledby', 'ww-entry-title');
  dialog.setAttribute('aria-describedby', 'ww-entry-description');
  dialog.innerHTML = `<div class="ww-entry-kicker">WHOLEWREN</div>
    <h2 id="ww-entry-title">Welcome to Wholewren</h2>
    <p id="ww-entry-description">Please review and accept our website <a href="/terms.html">Terms of service</a> before continuing. Our <a href="/privacy.html">Privacy policy</a> explains how we handle personal information.</p>
    <p class="ww-entry-small">This remembers your choice in this browser only. It does not authorize marketing, tracking or any separate use of your data.</p>
    <div class="ww-entry-actions"><button type="button" class="ww-entry-primary">Accept terms &amp; continue</button><button type="button" class="ww-entry-secondary">Decline</button></div>
    <p class="ww-entry-status" role="status" hidden></p>`;
  const style = document.createElement('style');
  style.textContent = `#ww-terms-entry{box-sizing:border-box;color:#27231f;background:#fffdf9;border:1px solid #e5ded5;border-radius:24px;padding:clamp(22px,6vw,38px);width:min(92vw,510px);max-height:85dvh;overflow:auto;box-shadow:0 24px 80px #26211e3d;font:400 16px/1.6 Inter,system-ui,sans-serif}
  #ww-terms-entry::backdrop{background:#211d19b3;backdrop-filter:blur(8px)}
  #ww-terms-entry h2{font:600 clamp(25px,5vw,32px)/1.17 Poppins,Inter,system-ui,sans-serif;margin:8px 0 16px;letter-spacing:-.04em;color:inherit}
  #ww-terms-entry p{margin:0 0 14px;color:inherit}#ww-terms-entry a{color:#82472e;text-decoration:underline;text-underline-offset:3px}#ww-terms-entry .ww-entry-kicker{letter-spacing:.16em;font-size:12px;font-weight:700;color:#82472e}
  #ww-terms-entry .ww-entry-small{font-size:13px;color:#615b54}#ww-terms-entry .ww-entry-actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
  #ww-terms-entry button{font:600 15px/1.4 Inter,system-ui,sans-serif;border-radius:999px;padding:13px 19px;min-height:48px;cursor:pointer;border:1px solid #9b5539}
  #ww-terms-entry .ww-entry-primary{background:#82472e;color:white;flex:1}#ww-terms-entry .ww-entry-secondary{background:transparent;color:#82472e}
  #ww-terms-entry :focus-visible{outline:3px solid #9b5539;outline-offset:3px}
  #ww-terms-entry .ww-entry-status{margin-top:14px;font-size:14px}
  @media(max-width:400px){#ww-terms-entry .ww-entry-actions{flex-direction:column}#ww-terms-entry button{width:100%}}`;
  document.head.append(style);
  document.body.append(dialog);
  const primary = dialog.querySelector('.ww-entry-primary');
  const secondary = dialog.querySelector('.ww-entry-secondary');
  const status = dialog.querySelector('.ww-entry-status');
  // Legal links remain accessible without accepting. The user's incoming page can be reopened with Back.
  dialog.addEventListener('cancel', event => event.preventDefault());
  secondary.addEventListener('click', () => {
    status.hidden = false;
    status.textContent = 'You have not accepted the terms. You can read our terms or privacy policy, or leave this website.';
    primary.focus();
  });
  primary.addEventListener('click', () => {
    for (const storage of ['localStorage', 'sessionStorage']) {
      try { window[storage].setItem(KEY, VERSION); } catch (_) {}
    }
    dialog.close();
    dialog.remove();
  });
  dialog.showModal();
  primary.focus();
})();

{
  const yr=document.getElementById('yr');if(yr)yr.textContent=new Date().getFullYear();
  const copy=document.getElementById('copy');
  if(copy)copy.addEventListener('click',async()=>{try{await navigator.clipboard.writeText('+1 (917) 930-5128');copy.textContent='Copied'}catch(e){copy.textContent='+1 (917) 930-5128'}setTimeout(()=>copy.textContent='Copy number',2200)});

  document.querySelectorAll('footer .fgrid').forEach(grid=>{
    if(!grid.querySelector('.nav-extra')){
      const box=document.createElement('div');box.className='nav-extra';
      box.innerHTML='<h3>Explore</h3><ul><li><a href="/features.html">100 capabilities</a></li><li><a href="/blog.html">Journal</a></li><li><a href="/quote.html">Project planner</a></li><li><a href="/partnerships.html">Partnerships</a></li><li><a href="/reviews.html">Customer reviews</a></li><li><a href="/testimonials.html">Testimonials</a></li><li><a href="/newsletter.html">Newsletter</a></li><li><a href="/support.html">Support and feedback</a></li><li><a href="/careers.html#apply">Careers</a></li></ul>';
      grid.append(box);
    }
  });


  document.querySelectorAll('footer').forEach(footer=>{
    if(footer.querySelector('a[href="/ui-guide.html"]'))return;
    const resources=[...footer.querySelectorAll('h3')].find(h=>h.textContent.trim()==='Resources');
    const list=resources?.parentElement?.querySelector('ul');
    const link=document.createElement('a');link.href='/ui-guide.html';link.textContent='UI guide';
    if(location.pathname==='/ui-guide.html')link.setAttribute('aria-current','page');
    if(list){const li=document.createElement('li');li.append(link);list.append(li);}
    else (footer.querySelector('.fbase,.flinks')||footer).append(link);
  });

  if(location.pathname.startsWith('/careers/')){
    const wrap=document.querySelector('.page-hero .wrap');
    if(wrap&&!wrap.querySelector('a[href="/careers.html#apply"]')){
      const row=document.createElement('div');row.className='cta';
      row.innerHTML='<a class="btn" href="/careers.html#apply">Apply for this role →</a>';
      wrap.append(row);
    }
  }
  const search=document.getElementById('feature-search');
  if(search){
    const cards=[...document.querySelectorAll('.feature-card')],count=document.getElementById('feature-count');
    search.addEventListener('input',()=>{
      const q=search.value.trim().toLowerCase();let visible=0;
      cards.forEach(card=>{const show=!q||card.dataset.search.includes(q);card.hidden=!show;if(show)visible++});
      document.querySelectorAll('.feature-group').forEach(group=>group.hidden=!group.querySelector('.feature-card:not([hidden])'));
      count.textContent='Showing '+visible+' of 100 capabilities.';
    });
  }

  const quoteForm=document.getElementById('quote-form');
  if(quoteForm){
    const service=document.getElementById('q-service'),size=document.getElementById('q-size'),title=document.getElementById('estimate-title'),scope=document.getElementById('estimate-scope'),time=document.getElementById('estimate-time'),hidden=document.getElementById('scope-estimate');
    const catalog={site:['Website project','Discovery, a core page set, responsive implementation, and a review pass.','2–4 weeks'],content:['Content and marketing plan','Channel planning, a starter content calendar, and a first batch of reviewed assets.','1–3 weeks'],ai:['AI assistant or receptionist','Approved knowledge, a clear conversation flow, escalation rules, and review before launch.','2–5 weeks'],automation:['Automation project','Process mapping, one main integration, exception handling, and a handoff guide.','2–6 weeks'],brand:['Brand and content system','Voice direction, visual rules, and a reusable starter template set.','2–4 weeks'],voice:["Advanced AI voice agents","Conversation design, a test line, approved routing, booking or CRM validation and a controlled pilot.","3–6 weeks"],sdr:["AI sales development agents","Targeting rules, verified research, draft sequences, suppression controls and a reply handoff pilot.","3–6 weeks"],reactivation:["AI lead follow-up & reactivation","One lead source, segmentation, approved response and reactivation sequences, stop rules and reporting.","2–4 weeks"],team:["Multi-agent AI operations teams","Workflow architecture, scoped agent roles, shared records, handoffs, test cases and a staged rollout.","4–8 weeks"],distribution:["AI content & distribution systems","Brand guidelines, an editorial calendar, approved content templates, publishing controls and review workflow.","2–5 weeks"],reputation:["AI review & reputation agents","Review-request triggers, eligible customer rules, links, monitoring, response templates and escalation.","1–3 weeks"],vertical:["Industry-specific AI packages","Industry discovery, tailored workflows, approved language, compatibility checks and a supervised pilot.","3–7 weeks"],audit:["AI automation audits & retainers","Workflow inventory, review of approved evidence, prioritized findings and an optional remediation plan.","2–4 weeks"],other:['Custom project','We’ll clarify the goal, deliverables, and simplest practical route during scoping.','Discuss together']};
    const sizes={small:['Focused scope',' one main outcome with a small number of deliverables.',''],medium:['Multi-part scope',' coordinated deliverables across several pages, channels, or workflows.','1–3 weeks'],large:['Full rollout',' multiple stakeholders, systems, integrations, or ongoing review.','3–6 weeks']};
    const update=()=>{const [name,desc,base]=catalog[service.value]||catalog.other,[tier,tail,extra]=sizes[size.value]||sizes.small;title.textContent=tier+' — '+name;scope.textContent=desc+tail;time.textContent=size.value==='small'?base:base+' plus '+extra;hidden.value=tier+'; '+name+'; '+scope.textContent+' Estimated delivery: '+time.textContent+'.'};
    const requestedService=new URLSearchParams(location.search).get('service');
    if(requestedService&&Object.prototype.hasOwnProperty.call(catalog,requestedService)&&Array.from(service.options).some(option=>option.value===requestedService))service.value=requestedService;
    service.addEventListener('change',update);size.addEventListener('change',update);update();
    quoteForm.addEventListener('submit',update);
  }

  document.querySelectorAll('form[data-ops-form]').forEach(form=>{
    const button=form.querySelector('[type=submit]'),status=form.querySelector('.form-status');
    form.addEventListener('submit',event=>{
      const honeypot=form.querySelector('[name=_honey]');
      if(honeypot&&honeypot.value){event.preventDefault();return}
      for(const control of form.querySelectorAll('input,textarea,select')){
        if(control.type==='hidden'||control.name==='_honey')continue;
        if(control.required&&!control.checkValidity()){event.preventDefault();control.reportValidity();return}
        if(control.type==='email'&&control.value&&!control.validity.valid){event.preventDefault();control.reportValidity();return}
      }
      if(status)status.textContent='Sending your message securely…';
      if(button){
        button.disabled=true;button.setAttribute('aria-busy','true');
        window.setTimeout(()=>{
          if(status&&document.contains(form))status.textContent='We could not confirm delivery. If this page has not changed, email support@wholewren.com and mention your form request.';
        },30000);
      }
    });
  });

  document.querySelectorAll('form[data-ops-form]').forEach(form=>{
    const button=form.querySelector('[type=submit]'),status=form.querySelector('.form-status');
    form.addEventListener('submit',event=>{
      const trap=form.querySelector('[name=_honey]');
      if(trap&&trap.value){event.preventDefault();return}
      for(const control of form.querySelectorAll('input,textarea,select')){
        if(control.type==='hidden'||control.name==='_honey')continue;
        if(control.required&&!control.checkValidity()){event.preventDefault();control.reportValidity();return}
        if(control.type==='email'&&control.value&&!control.validity.valid){event.preventDefault();control.reportValidity();return}
      }
      if(status)status.textContent='Sending your message securely…';
      if(button){
        button.disabled=true;button.setAttribute('aria-busy','true');
        window.setTimeout(()=>{
          if(status&&document.contains(form))status.textContent='We could not confirm delivery. If this page has not changed, email support@wholewren.com and mention your form request.';
        },30000);
      }
    });
  });

  if('IntersectionObserver'in window&&!window.matchMedia('(prefers-reduced-motion: reduce)').matches){
    document.documentElement.classList.add('motion-ready');
    const observer=new IntersectionObserver(entries=>entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('is-visible');observer.unobserve(entry.target)}}),{threshold:.08,rootMargin:'0px 0px -32px 0px'});
    document.querySelectorAll('main .band:not(.hero),main .feature-group,.blog-article').forEach(el=>{el.classList.add('reveal');observer.observe(el)});
  }
  const ck=document.getElementById('cookie');
  const get=()=>{try{return localStorage.getItem('ww-cookie')}catch(e){return 'x'}};
  if(ck){if(!get())ck.hidden=false;ck.addEventListener('click',e=>{const b=e.target.closest('[data-cookie]');if(!b)return;try{localStorage.setItem('ww-cookie',b.dataset.cookie)}catch(err){}ck.hidden=true});document.querySelectorAll('[data-cookie-open]').forEach(b=>b.addEventListener('click',()=>{ck.hidden=false;ck.querySelector('button').focus()}))}
  document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('details.menu[open]').forEach(d=>d.open=false)});
}
/* Replace the fallback nav only after the accessible disclosure controls are ready. */
{
  const top = document.querySelector('nav.top');
  const shell = top?.querySelector('.wrap');
  const brand = shell?.querySelector('.mark');
  if (shell && brand) {
    const S = (slug,label) => ['/services/'+slug+'.html',label];
    const I = (slug,label) => ['/industries/'+slug+'.html',label];
    const groups = [
      ['Services', [
        ['Web & local visibility', [S('websites','Website redesign & care'),S('google-business-profile','Local SEO & Google Business Profile'),S('review-management','Reviews & reputation'),S('business-email','Business email')]],
        ['Bookings & operations', [S('lead-follow-up','Lead & quote follow-up'),S('booking-reminders','Booking & reminders'),S('ai-receptionist','AI receptionist'),S('crm-automation','CRM & workflow automation')]],
        ['Content & marketing', [S('social-media-videos','Short-form video production'),S('email-reactivation','Email marketing & reactivation'),S('social-media-management','Social media management')]],
        ['Explore', [['/services.html#advanced-ai-solutions','Advanced AI solutions'],['/services.html','All services'],['/features.html','Capabilities'],['/pricing.html','Pricing'],['/quote.html','Request a quote']]],
      ]],
      ['Industries', [
        ['Home & field services',[I('plumbers-and-hvac','Plumbing & HVAC'),I('contractors','Contractors'),I('cleaning-services','Cleaning services')]],
        ['Appointment businesses',[I('salons-and-spas','Salons & spas'),I('fitness-studios','Fitness studios'),I('auto-repair','Auto repair')]],
        ['Explore',[I('retail-shops','Retail'),I('restaurants','Restaurants'),['/industries.html','All industries']]],
      ]],
      ['Resources', [
        ['Learn',[['/guides.html','Guides'],['/blog.html','Journal'],['/glossary.html','Glossary']]],
        ['Get help',[['/faq.html','FAQs'],['/support.html','Support & feedback'],['/how-it-works.html','How it works']]],
      ]],
      ['Company', [
        ['Wholewren',[['/about.html','About'],['/contact.html','Contact'],['/partnerships.html','Partnerships']]],
        ['Portfolio & design',[['/portfolio.html','Portfolio'],['/projects/','Interactive website examples'],['/ui-guide.html','UI kit'],['/ui-components.html','UI components'],['/designs/','Design reference library']]],
        ['Work with us',[['/careers.html','Careers'],['/sales-partner/','Sales partners'],['/quote.html','Request a quote']]],
      ]],
    ];
    const el = (tag, cls, label) => {
      const n = document.createElement(tag);
      if (cls) n.className = cls;
      if (label) n.textContent = label;
      return n;
    };
    const button = (cls,label,id) => {
      const b = el('button',cls,label);
      b.type = 'button';
      b.setAttribute('aria-controls',id);
      b.setAttribute('aria-expanded','false');
      const arrow = el('span','ww-chevron');
      arrow.setAttribute('aria-hidden','true');
      b.append(arrow);
      return b;
    };
    const primary = el('div','ww-primary');
    primary.id = 'ww-primary-nav';
    const toggle = button('ww-toggle','Menu',primary.id);
    const quote = el('a','ww-quote','Get a quote');
    quote.href = '/quote.html';
    if (location.pathname === '/quote.html') quote.setAttribute('aria-current','page');
    const mobile = matchMedia('(max-width: 810px)');
    let active = null;
    const closeSection = (focus = false) => {
      if (!active) return;
      const [b,p] = active;
      if (focus) b.focus();
      b.setAttribute('aria-expanded','false');
      p.classList.remove('ww-open');
      p.inert = true;
      active = null;
    };
    const openMenu = open => {
      primary.classList.toggle('ww-open',open);
      primary.inert = mobile.matches && !open;
      toggle.setAttribute('aria-expanded',String(open));
      if (!open) closeSection();
    };
    groups.forEach(([label,sections],i) => {
      const id = 'ww-nav-section-'+i;
      const b = button('ww-trigger',label,id);
      const p = el('div','ww-panel');
      p.id = id;
      p.inert = true;
      sections.forEach(([heading,links]) => {
        const group = el('section');
        const h = el('h2','',heading);
        const list = el('ul');
        links.forEach(([href,title]) => {
          const item = el('li');
          const link = el('a','',title);
          link.href = href;
          if (location.pathname === href) link.setAttribute('aria-current','page');
          item.append(link);
          list.append(item);
        });
        group.append(h,list);
        p.append(group);
      });
      b.addEventListener('click', () => {
        const wasOpen = active?.[0] === b;
        closeSection();
        if (wasOpen) return;
        active = [b,p];
        p.inert = false;
        b.setAttribute('aria-expanded','true');
        p.classList.add('ww-open');
      });
      primary.append(b,p);
    });
    toggle.addEventListener('click',() => openMenu(toggle.getAttribute('aria-expanded') !== 'true'));
    mobile.addEventListener('change',() => {
      if (mobile.matches && primary.contains(document.activeElement)) toggle.focus();
      if (!mobile.matches && document.activeElement === toggle) primary.querySelector('button')?.focus();
      openMenu(false);
    });
    document.addEventListener('click',e => { if (!top.contains(e.target)) openMenu(false); });
    top.addEventListener('focusout',e => { if (e.relatedTarget && !top.contains(e.relatedTarget)) openMenu(false); });
    top.addEventListener('keydown',e => {
      if (e.key !== 'Escape') return;
      if (active) { closeSection(true); e.preventDefault(); }
      else if (mobile.matches && toggle.getAttribute('aria-expanded') === 'true') {
        toggle.focus();
        openMenu(false);
        e.preventDefault();
      }
    });
    shell.replaceChildren(brand,toggle,primary,quote);
    top.classList.add('ww-nav');
    openMenu(false);
  }
}


/* Shared loader for the Wholewren website chat. */
(() => {
  if (/^\/admin(?:\.html)?\/?$/.test(window.location.pathname)) return;
  if (document.getElementById('wholewren-chat-loader')) return;
  const script = document.createElement('script');
  script.id = 'wholewren-chat-loader';
  script.type = 'module';
  script.src = '/assets/chat.js?v=chat-20261230.2';
  document.head.append(script);
})();

{
  const yr=document.getElementById('yr');if(yr)yr.textContent=new Date().getFullYear();
  const copy=document.getElementById('copy');
  if(copy)copy.addEventListener('click',async()=>{try{await navigator.clipboard.writeText('+1 (917) 930-5128');copy.textContent='Copied'}catch(e){copy.textContent='+1 (917) 930-5128'}setTimeout(()=>copy.textContent='Copy number',2200)});

  const newLinks=[['/features.html','Capabilities'],['/blog.html','Journal'],['/quote.html','Project planner'],['/partnerships.html','Partnerships']];
  document.querySelectorAll('nav.top .links').forEach(nav=>newLinks.forEach(([href,label])=>{
    if(!nav.querySelector('a[href="'+href+'"]')){const a=document.createElement('a');a.href=href;a.textContent=label;nav.append(a)}
  }));
  document.querySelectorAll('nav.top .menu-panel').forEach(menu=>newLinks.forEach(([href,label])=>{
    if(!menu.querySelector('a[href="'+href+'"]')){const a=document.createElement('a');a.href=href;a.textContent=label;menu.append(a)}
  }));
  document.querySelectorAll('footer .fgrid').forEach(grid=>{
    if(!grid.querySelector('.nav-extra')){
      const box=document.createElement('div');box.className='nav-extra';
      box.innerHTML='<h3>Explore</h3><ul><li><a href="/features.html">100 capabilities</a></li><li><a href="/blog.html">Journal</a></li><li><a href="/quote.html">Project planner</a></li><li><a href="/partnerships.html">Partnerships</a></li><li><a href="/reviews.html">Customer reviews</a></li><li><a href="/testimonials.html">Testimonials</a></li><li><a href="/newsletter.html">Newsletter</a></li><li><a href="/support.html">Support and feedback</a></li><li><a href="/careers.html#apply">Careers</a></li></ul>';
      grid.append(box);
    }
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
    const catalog={site:['Website project','Discovery, a core page set, responsive implementation, and a review pass.','2–4 weeks'],content:['Content and marketing plan','Channel planning, a starter content calendar, and a first batch of reviewed assets.','1–3 weeks'],ai:['AI assistant or receptionist','Approved knowledge, a clear conversation flow, escalation rules, and review before launch.','2–5 weeks'],automation:['Automation project','Process mapping, one main integration, exception handling, and a handoff guide.','2–6 weeks'],brand:['Brand and content system','Voice direction, visual rules, and a reusable starter template set.','2–4 weeks'],other:['Custom project','We’ll clarify the goal, deliverables, and simplest practical route during scoping.','Discuss together']};
    const sizes={small:['Focused scope',' one main outcome with a small number of deliverables.',''],medium:['Multi-part scope',' coordinated deliverables across several pages, channels, or workflows.','1–3 weeks'],large:['Full rollout',' multiple stakeholders, systems, integrations, or ongoing review.','3–6 weeks']};
    const update=()=>{const [name,desc,base]=catalog[service.value]||catalog.other,[tier,tail,extra]=sizes[size.value]||sizes.small;title.textContent=tier+' — '+name;scope.textContent=desc+tail;time.textContent=size.value==='small'?base:base+' plus '+extra;hidden.value=tier+'; '+name+'; '+scope.textContent+' Estimated delivery: '+time.textContent+'.'};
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
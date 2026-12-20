(() => {
  'use strict';
  if (new URL(location.href).searchParams.get('delivery-check') !== '1') return;
  const form=document.querySelector('#contact-form');
  const status=form?.querySelector('.form-status');
  const button=form?.querySelector('[type=submit]');
  if(!form||!status||!button)return;

  const ref='448bad39-6c8c-4334-bcb1-1dc5097387a2';
  const payload = {
    site:'wholewren', kind:'contact', inquiryId:ref,
    name:'Wholewren QA', email:'fixture@example.test',
    message:'Synthetic website contact test. No reply needed.'
  };
  form.removeAttribute('data-ops-form');
  form.removeAttribute('action');
  form.addEventListener('submit',sendCheck);
  for (const [field,key] of [['name','name'],['email','email'],['phone',null],['message','message']]) {
    const input=form.elements.namedItem(field);
    input.value=key?payload[key]:'';
    input.readOnly=true;
  }
  form.elements.namedItem('service').disabled=true;
  const consent=form.elements.namedItem('contact_permission');
  consent.checked=true;
  consent.disabled=true;
  const banner=document.createElement('p');
  banner.className='note';banner.textContent='Delivery check: fictional fields only. This does not send a customer enquiry.';
  form.prepend(banner);
  const challenge=document.createElement('div');status.before(challenge);
  button.textContent='Send test enquiry';
  const turnstileReady=new Promise(resolve=>{
    const script=document.createElement('script');
    script.src='https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
    script.onload=()=>resolve(window.turnstile||null);
    script.onerror=()=>resolve(null);
    document.head.append(script);
  });

  async function sendCheck(event){
    event.preventDefault();
    if(button.disabled)return;
    let widget=null,timer;
    button.disabled=true;
    button.setAttribute('aria-busy','true');
    status.textContent='Checking this test…';
    try {
      const cf=await Promise.race([turnstileReady,new Promise(resolve=>{timer=setTimeout(()=>resolve(null),12000);})]);
      clearTimeout(timer);
      if(!cf)throw Error('Verification did not load.');
      const turnstileToken=await new Promise((resolve,reject)=>{
        const failure=()=>reject(Error('Verification did not finish.'));
        timer=setTimeout(failure,90000);
        widget=cf.render(challenge,{
          sitekey:'0x4AAAAAAG5QMCdHiihB0rko',action:'ww_contact',appearance:'interaction-only',execution:'execute',
          callback:resolve,'error-callback':failure,'expired-callback':failure,'timeout-callback':failure
        });
        cf.execute(widget);
      });
      clearTimeout(timer);
      status.textContent='Sending the fictional enquiry…';
      const response=await fetch('https://contact-relay-check.marksheininwork.workers.dev/contact',{
        method:'POST',headers:{'Content-Type':'application/json'},credentials:'omit',
        body:JSON.stringify({...payload,turnstileToken}),signal:AbortSignal.timeout(42000)
      });
      const receipt=await response.json().catch(()=>({code:'gateway_'+response.status}));
      if(!response.ok||receipt.ok!==true||receipt.inquiryId!==ref)throw Error('No confirmed receipt'+(receipt.code?' ('+receipt.code+')':'')+'.');
      status.textContent='Test enquiry accepted. Reference: '+ref;
    } catch (error) {
      status.textContent=(error instanceof Error?error.message:'No confirmed receipt.')+' This was only a test.';
    } finally {
      clearTimeout(timer);
      if(widget!==null)try{window.turnstile?.remove(widget);}catch{}
      button.disabled=false;
      button.removeAttribute('aria-busy');
    }
  }
})();

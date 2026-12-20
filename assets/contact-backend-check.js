(() => {
  'use strict';
  const test = new URL(location.href).searchParams.get('delivery-check') === '1';
  const form=document.querySelector('#contact-form');
  const status=form?.querySelector('.form-status');
  const button=form?.querySelector('[type=submit]');
  if(!form||!status||!button)return;

  const testRef='448bad39-6c8c-4334-bcb1-1dc5097387a2';
  const payload = {
    site:'wholewren', kind:'contact', inquiryId:testRef,
    name:'Wholewren QA', email:'fixture@example.test',
    message:'Synthetic website contact test. No reply needed.'
  };
  let retryRef=null, retryFingerprint=null;
  form.addEventListener('submit',sendCheck);
  if(test){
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
    button.textContent='Send test enquiry';
  }
  const challenge=document.createElement('div');status.before(challenge);
  const turnstileReady=new Promise(resolve=>{
    const script=document.createElement('script');
    script.src='https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
    script.onload=()=>resolve(window.turnstile||null);
    script.onerror=()=>resolve(null);
    document.head.append(script);
  });
  button.disabled=false;

  async function sendCheck(event){
    event.preventDefault();
    if(button.disabled)return;
    if(!test && !form.reportValidity())return;
    if(form.elements.namedItem('_honey').value){status.textContent='Message not sent.';return;}
    let body;
    if(test){body={...payload};}
    else{
      const data=new FormData(form);
      body={site:'wholewren',kind:'contact',name:String(data.get('name')||'').trim(),email:String(data.get('email')||'').trim(),phone:String(data.get('phone')||'').trim(),service:String(data.get('service')||''),message:String(data.get('message')||'').trim(),consent:String(data.get('contact_permission')||''),honeypot:''};
      const fingerprint=JSON.stringify(body);
      if(fingerprint!==retryFingerprint){retryRef=crypto.randomUUID();retryFingerprint=fingerprint;}
      body.inquiryId=retryRef;
    }
    const ref=body.inquiryId;
    let widget=null,timer;
    button.disabled=true;
    button.setAttribute('aria-busy','true');
    status.textContent=test?'Checking this test…':'Checking for spam…';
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
      status.textContent=test?'Sending the fictional enquiry…':'Sending your enquiry…';
      const endpoint='https://contact-relay-check.marksheininwork.workers.dev/'+(test?'contact':'live-contact');
      const response=await fetch(endpoint,{
        method:'POST',headers:{'Content-Type':'application/json'},credentials:'omit',
        body:JSON.stringify({...body,turnstileToken}),signal:AbortSignal.timeout(42000)
      });
      const receipt=await response.json().catch(()=>({code:'gateway_'+response.status}));
      if(!response.ok||receipt.ok!==true||receipt.inquiryId!==ref)throw Error('No confirmed receipt'+(receipt.code?' ('+receipt.code+')':'')+'.');
      status.textContent=(test?'Test enquiry accepted.':'Your enquiry was received.')+' Reference: '+ref;
      if(!test){form.reset();retryRef=null;retryFingerprint=null;}
    } catch (error) {
      status.textContent=test?(error instanceof Error?error.message:'No confirmed receipt.')+' This was only a test.':'We could not confirm delivery. Your message is still here. Try again, or email support@wholewren.com.';
    } finally {
      clearTimeout(timer);
      if(widget!==null)try{window.turnstile?.remove(widget);}catch{}
      button.disabled=false;
      button.removeAttribute('aria-busy');
    }
  }
})();

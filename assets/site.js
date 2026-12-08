{
  const NS='http://www.w3.org/2000/svg';
  const yr=document.getElementById('yr');if(yr)yr.textContent=new Date().getFullYear();
  const hedge=document.getElementById('hedge');
  if(hedge){
    let seed=7;const r=()=>(seed=seed*16807%2147483647)/2147483647;
    for(let x=-20;x<1240;x+=38){const c=document.createElementNS(NS,'circle');c.setAttribute('cx',x);c.setAttribute('cy',382-r()*18);c.setAttribute('r',26+r()*18);hedge.appendChild(c)}
    const pt=t=>[120+t*1000,330-t*80-Math.sin(t*3.1)*14];
    const lv=document.getElementById('leaves'),bs=document.getElementById('berries');
    for(let i=0;i<26;i++){const t=r();if(t>.52&&t<.62)continue;const[x,y]=pt(t);const u=document.createElementNS(NS,'use');u.setAttribute('href','#leaf');const a=(r()<.5?-1:1)*(30+r()*60);u.setAttribute('transform',`translate(${x},${y}) rotate(${a}) scale(${.8+r()*.6})`);lv.appendChild(u)}
    [.12,.3,.44,.78,.9].forEach(t=>{const[x,y]=pt(t);for(let k=0;k<3;k++){const u=document.createElementNS(NS,'use');u.setAttribute('href','#berry');u.setAttribute('transform',`translate(${x+(k-1)*14},${y+16+(k%2)*10})`);bs.appendChild(u)}});
  }
  const copy=document.getElementById('copy');
  if(copy)copy.addEventListener('click',async()=>{try{await navigator.clipboard.writeText('+1 (917) 930-5128');copy.textContent='Copied'}catch(e){copy.textContent='+1 (917) 930-5128'}setTimeout(()=>copy.textContent='Copy number',2200)});
  const f=document.getElementById('f'),ok=document.getElementById('ok');
  if(f)f.addEventListener('submit',e=>{e.preventDefault();const v=id=>document.getElementById(id).value.trim();const miss=['n','c','m'].filter(id=>!v(id));ok.style.display='block';
    if(miss.length){ok.textContent='Please fill in every field.';document.getElementById(miss[0]).focus();return}
    const sv=document.getElementById('s')?document.getElementById('s').value:'';
    const body='Name: '+v('n')+'\nContact: '+v('c')+'\nService: '+sv+'\n\n'+v('m');
    location.href='mailto:support@wholewren.com?subject='+encodeURIComponent('Enquiry from '+v('n'))+'&body='+encodeURIComponent(body);
    ok.textContent='Your email app should open with the message ready to send. If it does not, email support@wholewren.com or call +1 (917) 930-5128.'});
  const ck=document.getElementById('cookie');
  const get=()=>{try{return localStorage.getItem('ww-cookie')}catch(e){return 'x'}};
  if(ck){
    if(!get())ck.hidden=false;
    ck.addEventListener('click',e=>{const b=e.target.closest('[data-cookie]');if(!b)return;try{localStorage.setItem('ww-cookie',b.dataset.cookie)}catch(err){}ck.hidden=true});
    document.querySelectorAll('[data-cookie-open]').forEach(b=>b.addEventListener('click',()=>{ck.hidden=false;ck.querySelector('button').focus()}));
  }
  document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('details.menu[open]').forEach(d=>d.open=false)});
}

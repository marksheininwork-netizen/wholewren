
(function(){
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
var clamp=function(v,a,b){return Math.max(a,Math.min(b,v))};
/* loader */
var L=$('.loader');
if(L){var n=0,num=$('b',L);var t=setInterval(function(){n=Math.min(100,n+Math.ceil(Math.random()*9));num.textContent=(n<10?'0':'')+n;if(n>=100){clearInterval(t);setTimeout(function(){L.classList.add('done')},250)}},55)}
/* split letters / words */
$$('[data-chars]').forEach(function(el){var i=0,out='';el.textContent.split(' ').forEach(function(w,wi){if(wi)out+='<span class="sp"></span>';out+='<span class="wd">';w.split('').forEach(function(c){out+='<span class="ch" style="--i:'+(i++)+'">'+c+'</span>'});out+='</span>'});el.innerHTML=out});
$$('[data-words]').forEach(function(el){var i=0;el.innerHTML=el.textContent.split(' ').map(function(w){return '<span class="w" style="--i:'+(i++)+'">'+w+'&nbsp;</span>'}).join('')});
/* story */
var S=$('.story');
if(S){var beats=$$('.beat',S),idx=$('.idx em',S),bar=$('.bar',S);
function story(){var r=S.getBoundingClientRect(),p=clamp(-r.top/(r.height-innerHeight),0,.9999);
var k=Math.floor(p*beats.length);beats.forEach(function(b,i){b.classList.toggle('on',i===k);b.classList.toggle('past',i<k)});
if(idx)idx.textContent='0'+(k+1);if(bar)bar.style.transform='scaleX('+p+')'}
addEventListener('scroll',story,{passive:true});story()}
/* parallax skyline */
var sky=$('.sky');
if(sky)addEventListener('scroll',function(){sky.style.transform='translateY('+(scrollY*.18)+'px)'},{passive:true});
/* counters */
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;io.unobserve(e.target);var el=e.target,to=+el.dataset.count,s=performance.now();(function f(t){var q=clamp((t-s)/1600,0,1);el.textContent=Math.round(to*(1-Math.pow(1-q,3))).toLocaleString();if(q<1)requestAnimationFrame(f)})(s)})},{threshold:.5});
$$('[data-count]').forEach(function(el){io.observe(el)});
/* filters */
$$('.filters').forEach(function(f){f.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;$$('button',f).forEach(function(x){x.classList.toggle('on',x===b)});var key=b.dataset.k,val=b.dataset.v;$$('.row').forEach(function(r){r.hidden=!(val==='all'||r.dataset[key]===val)})})});
if(location.hash){var h=location.hash.slice(1),b=$('.filters button[data-v="'+h+'"]');if(b)b.click()}
})();

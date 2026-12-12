
(function(){
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
var clamp=function(v,a,b){return Math.max(a,Math.min(b,v))};
function hex(h){h=h.replace('#','');return[0,2,4].map(function(i){return parseInt(h.substr(i,2),16)})}
function mix(a,b,q){a=hex(a);b=hex(b);return'rgb('+a.map(function(v,i){return Math.round(v+(b[i]-v)*q)}).join(',')+')'}
var B=$('.build');
if(B){
 var sheet=$('.sheet',B),els=$$('.st',B),crane=$('#crane'),rope=$('#rope'),
 num=$('.cap .num',B),h2=$('.cap h2',B),p=$('.cap p',B),day=$('.day b',B),ticks=$$('.ticks i',B),data=JSON.parse($('#stages').textContent);
 var last=-1;
 function tick(){
  var r=B.getBoundingClientRect(),P=clamp(-r.top/(r.height-innerHeight),0,1);
  els.forEach(function(el){var a=+el.dataset.a,b=+el.dataset.b,q=clamp((P-a)/(b-a),0,1),fx=el.dataset.fx;
   if(fx==='draw'){el.style.strokeDashoffset=1-q;el.style.opacity=q>0?1:0}
   else if(fx==='fade'){el.style.opacity=q}
   else if(fx==='rise'){el.style.opacity=q;el.style.transform='translateY('+((1-q)*34)+'px)'}
   else if(fx==='drop'){el.style.opacity=q;el.style.transform='translateY('+(-(1-q)*110)+'px)'}
   else if(fx==='grow'){el.style.opacity=q>0?1:0;el.style.transform='scaleY('+q+')'}});
  var c=clamp(P/.08,0,1)*(1-clamp((P-.66)/.14,0,1));
  if(crane){crane.style.opacity=c;rope.setAttribute('y2',210+Math.sin(P*34)*26+P*30)}
  var q=clamp((P-.52)/.4,0,1);
  sheet.style.background=mix('#1c3d6b','#f6e7c8',q);sheet.style.color=mix('#e6eefb','#1b2430',q);
  $('.grid',sheet).style.opacity=1-q;
  sheet.classList.toggle('painted',P>.9);sheet.classList.toggle('lit',P>.95);
  var k=clamp(Math.floor(P*data.length),0,data.length-1);
  if(k!==last){last=k;num.textContent='0'+(k+1);h2.textContent=data[k][0];p.textContent=data[k][1]}
  ticks.forEach(function(t,i){t.style.setProperty('--f',clamp(P*data.length-i,0,1))});
  day.textContent=String(Math.round(P*148)).padStart(3,'0');
 }
 addEventListener('scroll',tick,{passive:true});addEventListener('resize',tick);tick();
}
/* homes filter */
$$('.pills').forEach(function(f){f.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;$$('button',f).forEach(function(x){x.classList.toggle('on',x===b)});$$('.card[data-beds]').forEach(function(c){c.hidden=!(b.dataset.v==='all'||c.dataset.beds===b.dataset.v)})})});
/* quote */
var r=$('#budget'),o=$('#budget-out');
if(r){var f=function(){o.textContent='$'+(+r.value).toLocaleString()};r.addEventListener('input',f);f()}
})();

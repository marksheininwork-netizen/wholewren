
(function(){
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
/* local clock */
var ck=$('.clock');
if(ck){var tz=ck.dataset.tz||'UTC',city=ck.dataset.city||'LOCAL';
 var f=new Intl.DateTimeFormat('en-GB',{timeZone:tz,hour:'2-digit',minute:'2-digit',second:'2-digit',hour12:false});
 (function t(){ck.textContent=city+'_'+f.format(new Date());setTimeout(t,1000)})()}
/* hover preview */
var list=$('.list'),prev=$('.prev');
if(list&&prev&&matchMedia('(hover:hover)').matches){
 var arts=$$('.art',prev),x=0,y=0,tx=0,ty=0;
 addEventListener('mousemove',function(e){tx=e.clientX;ty=e.clientY});
 (function raf(){x+=(tx-x)*.14;y+=(ty-y)*.14;prev.style.left=x+'px';prev.style.top=y+'px';requestAnimationFrame(raf)})();
 $$('.p',list).forEach(function(p,i){p.addEventListener('mouseenter',function(){prev.classList.add('on');arts.forEach(function(a,k){a.classList.toggle('on',k===i)})});p.addEventListener('mouseleave',function(){prev.classList.remove('on')})})}
/* rail index */
var rail=$$('.rail span');
if(rail.length){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var i=$$('.p').indexOf(e.target);rail.forEach(function(r,k){r.classList.toggle('on',k===i)})}})},{rootMargin:'-45% 0px -45% 0px'});$$('.p').forEach(function(p){io.observe(p)})}
})();

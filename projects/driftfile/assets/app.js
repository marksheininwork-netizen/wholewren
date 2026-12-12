
(function(){
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
/* typed search demo */
var tiles=$('.tiles'),out=$('#typed');
if(tiles&&out){
 var Q=[['yellow jacket from the May shoot',[0,1,2]],['invoices from last quarter',[3,4,5]],['moodboard with greens',[6,7,8]]],qi=0,reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
 var T=$$('.tile',tiles),count=$('#count');
 function show(i){tiles.classList.add('q');T.forEach(function(t,k){t.classList.toggle('m',Q[i][1].indexOf(k)>-1)});count.textContent=Q[i][1].length+' matches'}
 function clear(){tiles.classList.remove('q');T.forEach(function(t){t.classList.remove('m')});count.textContent='12 files'}
 if(reduce){out.textContent=Q[0][0];show(0)}else{
  (function run(){var s=Q[qi][0],n=0;clear();
   (function type(){n++;out.textContent=s.slice(0,n);if(n<s.length){setTimeout(type,48+Math.random()*50)}else{show(qi);setTimeout(erase,3000)}})();
   function erase(){if(n>0){n--;out.textContent=s.slice(0,n);setTimeout(erase,18)}else{qi=(qi+1)%Q.length;setTimeout(run,300)}}
  })()}
}
/* reveal demos */
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.4});
$$('.demo').forEach(function(d){io.observe(d)});
/* pricing toggle */
$$('.toggle').forEach(function(t){t.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;$$('button',t).forEach(function(x){x.classList.toggle('on',x===b)});$$('[data-m]').forEach(function(a){a.textContent=b.dataset.v==='y'?a.dataset.y:a.dataset.m});$$('[data-per]').forEach(function(a){a.textContent=b.dataset.v==='y'?'/mo, billed yearly':'/mo'})})});
})();

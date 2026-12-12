
(function(){
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
/* loader (home only, once per session) */
var L=$('.loader');
if(L){var seen=false;try{seen=sessionStorage.getItem('nf')==='1'}catch(e){}
 if(seen){L.remove()}else{var go=$('button',L);go.addEventListener('click',function(){L.classList.add('out');try{sessionStorage.setItem('nf','1')}catch(e){}setTimeout(function(){L.remove()},1100)});}}
/* filters + counts */
var F=$('.filters');
if(F){var cards=$$('.card');
 $$('button',F).forEach(function(b){var v=b.dataset.v,n=v==='all'?cards.length:cards.filter(function(c){return c.dataset.cats.split(',').indexOf(v)>-1}).length;$('sup',b).textContent=n});
 F.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;$$('button',F).forEach(function(x){x.classList.toggle('on',x===b)});var v=b.dataset.v;
  cards.forEach(function(c){var show=v==='all'||c.dataset.cats.split(',').indexOf(v)>-1;if(show){c.hidden=false;requestAnimationFrame(function(){c.classList.remove('out')})}else{c.classList.add('out');setTimeout(function(){if(c.classList.contains('out'))c.hidden=true},300)}})})}
/* cursor */
var cur=$('.cur');
if(cur&&matchMedia('(hover:hover)').matches){
 addEventListener('mousemove',function(e){cur.style.setProperty('--x',e.clientX+'px');cur.style.setProperty('--y',e.clientY+'px')});
 $$('.card').forEach(function(c){c.addEventListener('mouseenter',function(){cur.classList.add('on')});c.addEventListener('mouseleave',function(){cur.classList.remove('on')})})}
})();

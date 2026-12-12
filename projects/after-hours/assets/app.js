
(function(){
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
var root=document.documentElement,mode=$('.mode');
try{if(localStorage.getItem('ah-theme')==='late')root.dataset.theme='late'}catch(e){}
function label(){if(mode)mode.textContent=root.dataset.theme==='late'?'☀ Daylight':'☾ After hours'}
label();
if(mode)mode.addEventListener('click',function(){if(root.dataset.theme==='late'){delete root.dataset.theme}else{root.dataset.theme='late'}try{localStorage.setItem('ah-theme',root.dataset.theme||'day')}catch(e){}label()});
$$('.filters').forEach(function(f){f.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;$$('button',f).forEach(function(x){x.classList.toggle('on',x===b)});$$('.vent').forEach(function(v){v.hidden=!(b.dataset.v==='all'||v.dataset.p===b.dataset.v)})})});
})();

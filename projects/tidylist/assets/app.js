
(function(){
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
/* task demo */
var list=$('#tasks');
if(list){
 var tasks=[
  {t:'Book the dentist',c:'Home',k:'m',d:false,n:'Ask about Thursday afternoons.',s:['Find the number','Check insurance card']},
  {t:'Send the Q3 plan to the team',c:'Work',k:'',d:true,n:'Attach the final deck, not the draft.',s:['Export PDF','Write two-line summary']},
  {t:'Plan Sunday dinner',c:'Family',k:'s',d:false,n:'Six people, one vegetarian.',s:['Pick a menu','Shopping list','Ask Sam to bring dessert']},
  {t:'Reply to the venue',c:'Work',k:'',d:false,n:'They need a headcount by Friday.',s:['Confirm numbers']},
  {t:'Water the plants',c:'Home',k:'m',d:true,n:'The fern is the dramatic one.',s:['Fern','Monstera']}];
 var sel=0,bar=$('#bar'),cnt=$('#cnt'),det=$('#det');
 function render(){list.innerHTML='';tasks.forEach(function(x,i){var b=document.createElement('button');b.className='t'+(x.d?' done':'')+(i===sel?' sel':'');b.innerHTML='<span class="ck">✓</span><span class="tx"></span><span class="chip '+x.k+'">'+x.c+'</span>';$('.tx',b).textContent=x.t;
  b.addEventListener('click',function(e){if(e.target.closest('.ck')){x.d=!x.d}sel=i;render()});list.appendChild(b)});
  var n=tasks.filter(function(x){return x.d}).length;cnt.textContent=n+' of '+tasks.length+' done';bar.style.width=(n/tasks.length*100)+'%';
  var c=tasks[sel];det.innerHTML='<span class="chip '+c.k+'">'+c.c+'</span><h5></h5><p></p><ul></ul>';$('h5',det).textContent=c.t;$('p',det).textContent=c.n;c.s.forEach(function(s){var li=document.createElement('li');li.textContent=s;$('ul',det).appendChild(li)})}
 $('#add').addEventListener('submit',function(e){e.preventDefault();var i=$('#add input');if(!i.value.trim())return;tasks.unshift({t:i.value.trim(),c:'Inbox',k:'s',d:false,n:'Just added. Add notes, a date or a few steps.',s:['Break it down']});i.value='';sel=0;render()});
 render()}
/* tabs */
$$('.tabs').forEach(function(t){t.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;$$('button',t).forEach(function(x){x.classList.toggle('on',x===b)});$$('.panel').forEach(function(p){p.classList.toggle('on',p.id===b.dataset.p)})})});
/* pricing */
$$('.toggle').forEach(function(t){t.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;$$('button',t).forEach(function(x){x.classList.toggle('on',x===b)});$$('[data-m]').forEach(function(a){a.textContent=b.dataset.v==='y'?a.dataset.y:a.dataset.m})})});
})();

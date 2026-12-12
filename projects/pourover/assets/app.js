
(function(){
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
var clamp=function(v,a,b){return Math.max(a,Math.min(b,v))},ease=function(t){return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2};
var B=$('.build');
if(B){
 var kettle=$('#kettle'),stream=$('#stream'),drip=$('#dripline'),coffee=$('#coffee'),surf=$('#surf'),slurry=$('#slurry'),rip=$$('.ripple',B),dripper=$('#dripper'),steam=$('#steam'),
 h2=$('.cap h2',B),p=$('.cap p',B),tEl=$('#t'),mlEl=$('#ml'),tempEl=$('#temp'),data=JSON.parse($('#stages').textContent),last=-1;
 var TIP=[130,-62],TX=462,TY=292;
 function tick(){
  var r=B.getBoundingClientRect(),P=clamp(-r.top/(r.height-innerHeight),0,1);
  var enter=ease(clamp(P/.1,0,1)),tilt=ease(clamp((P-.1)/.1,0,1)),leave=ease(clamp((P-.86)/.1,0,1));
  var pour=clamp((P-.2)/.66,0,1);
  var th=(28+7*pour)*tilt*(1-leave)*Math.PI/180;
  var tx=TX-(1-enter)*340+leave*260, ty=TY-leave*60;
  var c=Math.cos(th),s=Math.sin(th);
  var px=tx-(TIP[0]*c-TIP[1]*s),py=ty-(TIP[0]*s+TIP[1]*c);
  kettle.setAttribute('transform','translate('+px+' '+py+') rotate('+(th*180/Math.PI)+')');kettle.style.opacity=Math.min(1,enter*3)*(1-leave);
  var on=P>.2&&P<.86;
  /* slurry in dripper */
  var sl=clamp((P-.2)/.06,0,1)*(1-clamp((P-.62)/.28,0,1)*.9);
  var slY=388-62*sl;
  slurry.setAttribute('y',slY);slurry.setAttribute('height',400-slY);
  /* coffee in cup */
  var lvl=545-(545-432)*ease(clamp((P-.24)/.64,0,1));
  coffee.setAttribute('y',lvl);surf.setAttribute('cy',lvl);
  surf.style.opacity=lvl<540?1:0;
  /* streams */
  var w=on?7:0;
  stream.setAttribute('x1',TX);stream.setAttribute('x2',TX);stream.setAttribute('y1',ty);stream.setAttribute('y2',slY+4);stream.style.strokeWidth=w;stream.style.opacity=on?1:0;
  var d=P>.23&&P<.93?1:0;
  drip.setAttribute('y2',lvl);drip.style.opacity=d;
  rip.forEach(function(e){e.setAttribute('cy',lvl);e.style.opacity=d&&lvl<535?1:0});
  var lift=ease(clamp((P-.9)/.07,0,1));
  dripper.setAttribute('transform','translate(0 '+(-lift*150)+')');dripper.style.opacity=1-lift;
  steam.style.opacity=clamp((P-.94)/.05,0,1);
  /* captions */
  var k=clamp(Math.floor(P*data.length),0,data.length-1);
  if(k!==last){last=k;h2.innerHTML=data[k][0];p.textContent=data[k][1]}
  var secs=Math.round(P*210);tEl.textContent=Math.floor(secs/60)+':'+String(secs%60).padStart(2,'0');
  mlEl.textContent=Math.round(clamp((P-.12)/.74,0,1)*320)+' ml';
  tempEl.textContent=Math.round(96-P*8)+'°C';
 }
 addEventListener('scroll',tick,{passive:true});addEventListener('resize',tick);tick();
}
/* ratio calculator */
var cg=$('#cg'),rt=$('#rt');
if(cg){var o1=$('#wo'),o2=$('#cgo'),o3=$('#cups');function f(){var g=+cg.value,r=+rt.value;o2.textContent=g+' g';o1.textContent=Math.round(g*r)+' ml';o3.textContent=(Math.round(g*r/250*10)/10)+' cups'}cg.addEventListener('input',f);rt.addEventListener('change',f);f()}
})();

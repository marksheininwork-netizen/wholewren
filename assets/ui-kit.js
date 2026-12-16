
(() => {
 const $=id=>document.getElementById(id);
 const aria=(element,state)=>element.setAttribute("aria-pressed",String(state));
 const live=$("kit-toast");let timer;
 function announce(value){clearTimeout(timer);live.textContent=value;timer=setTimeout(()=>live.textContent="",5000);}
 document.querySelectorAll("[data-note]").forEach(el=>el.addEventListener("click",()=>announce(el.dataset.note)));
 [["[data-dialog]","kit-dialog"],["[data-sheet]","kit-sheet"]].forEach(([selector,id])=>{
  const dialog=$(id);let opener=null;
  document.querySelectorAll(selector).forEach(button=>button.addEventListener("click",()=>{opener=button;dialog.returnValue="";dialog.showModal();}));
  dialog.addEventListener("close",()=>{if(dialog.returnValue==="confirm")announce("Example confirmed. No data was saved.");opener?.focus();});
 });
 let page=1,area="Projects";
 const setPage=()=>{$("kit-view").querySelector("strong").textContent=area;$("kit-page-label").textContent="Page "+page+" of 3";$("kit-prev").disabled=page===1;$("kit-next").disabled=page===3;};
 document.querySelectorAll("[data-area]").forEach(button=>button.addEventListener("click",()=>{area=button.dataset.area;page=1;document.querySelectorAll("[data-area][aria-pressed]").forEach(tab=>aria(tab,tab.dataset.area===area));setPage();}));
 $("kit-next").addEventListener("click",()=>{page=Math.min(3,page+1);setPage();});$("kit-prev").addEventListener("click",()=>{page=Math.max(1,page-1);setPage();});
 const query=$("kit-query"), core=$("kit-core"), list=[...$("kit-results").children];let scope="all", coreOnly=true;
 function filter(){let total=0;const text=query.value.trim().toLowerCase();list.forEach(item=>{item.hidden=!(item.textContent.toLowerCase().includes(text)&&(scope==="all"||item.dataset.category===scope)&&(!coreOnly||Object.hasOwn(item.dataset,"core")));if(!item.hidden)total++;});$("kit-count").textContent=total?total+" matching "+(total===1?"component":"components"):"No matching components. Try clearing a filter.";}
 query.addEventListener("input",filter);$("kit-clear").addEventListener("click",()=>{query.value="";query.focus();filter();});core.addEventListener("click",()=>{coreOnly=!coreOnly;aria(core,coreOnly);core.querySelector("span").textContent=coreOnly?"×":"+";filter();});
 document.querySelectorAll("[data-scope]").forEach(button=>button.addEventListener("click",()=>{scope=button.dataset.scope;document.querySelectorAll("[data-scope]").forEach(item=>aria(item,item===button));filter();}));filter();
 $("kit-zoom").addEventListener("input",e=>$("kit-zoom-out").textContent=e.target.value+"%");
 const seats=$("kit-seats");
 $("kit-minus").addEventListener("click",()=>seats.stepDown());$("kit-plus").addEventListener("click",()=>seats.stepUp());
 const start=$("kit-progress-start"), bar=$("kit-progress"), status=$("kit-progress-label"), loading=$("kit-busy");
 start.addEventListener("click",()=>{start.disabled=true;loading.hidden=false;bar.value=0;status.textContent="0%";const tick=setInterval(()=>{bar.value+=20;status.textContent=bar.value+"%";if(bar.value===100){clearInterval(tick);start.disabled=false;loading.hidden=true;announce("Example finished.");}},240);});
})();

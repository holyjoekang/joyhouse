const menuButton=document.querySelector(".menu-toggle");
const menu=document.getElementById("nav");
menuButton.hidden=false;
function openMenu(open){menu.classList.toggle("open",open);menuButton.setAttribute("aria-expanded",String(open));}
menuButton.addEventListener("click",()=>openMenu(menuButton.getAttribute("aria-expanded")!=="true"));
document.addEventListener("keydown",event=>{if(event.key==="Escape"&&menu.classList.contains("open")){openMenu(false);menuButton.focus();}});
document.addEventListener("focusin",event=>{if(!event.target.closest(".site-header"))openMenu(false);});
document.addEventListener("click",event=>{if(!event.target.closest(".site-header"))openMenu(false);});

const stage=document.getElementById("garden-stage");
const button=document.getElementById("garden-start");
const status=document.getElementById("garden-status");
let live=null,loading=false,manual=false;

function closeGarden(message) {
  live?.destroy();live=null;
  stage.dataset.state="map";
  button.textContent="3D 산책 시작";button.setAttribute("aria-pressed","false");
  status.textContent=message;
}
async function start(focus=false){
  if(loading||live)return;
  loading=true;button.disabled=true;status.textContent="3D 정원을 여는 중입니다.";
  try {
    const {mountGarden}=await import("./garden-scene.js");
    live=mountGarden(stage,()=>closeGarden("지도를 이용하거나 3D 산책을 다시 시작하세요."));
    stage.dataset.state="live";button.textContent="지도로 보기";button.setAttribute("aria-pressed","true");
    status.textContent="3D 산책 중";if(focus)live.canvas.focus({preventScroll:true});
  }catch{
    closeGarden("이 환경에서는 가벼운 지도로 둘러볼 수 있습니다.");
  }finally{loading=false;button.disabled=false;}
}
button.hidden=false;
button.addEventListener("click",()=>{
  manual=true;
  if(live)closeGarden("지도로 보는 중입니다.");else start(true);
});
// A touch or data-saving visitor gets a working map immediately, and chooses when to load WebGL.
const connection=navigator.connection;
const automatic=matchMedia("(min-width: 900px) and (pointer: fine) and (prefers-reduced-motion: no-preference)").matches &&
  !connection?.saveData && !["slow-2g","2g","3g"].includes(connection?.effectiveType);
if(automatic){
  const observer=new IntersectionObserver(([entry])=>{
    if(!entry.isIntersecting)return;
    observer.disconnect();
    const afterPaint=()=>window.setTimeout(()=>{
      const rect=stage.getBoundingClientRect();
      if(!manual&&!document.hidden&&rect.bottom>0&&rect.top<innerHeight)start();
    },900);
    if(document.readyState==="complete")afterPaint();else window.addEventListener("load",afterPaint,{once:true});
  });observer.observe(stage);
}

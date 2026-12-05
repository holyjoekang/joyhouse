import {wireNavigation} from "./nav-disclosures.js";
wireNavigation("index.html");

const stage = document.getElementById("garden-stage");
const toggle = document.getElementById("garden-start");
const pick = document.getElementById("garden-pick");
const enter = document.getElementById("garden-enter");
const status = document.getElementById("garden-status");
const guide = document.getElementById("garden-guide");
const whisper = document.getElementById("garden-whisper");
const zoom = document.getElementById("garden-expand");
let closestRoom=null, shownRoom=null;
function showNearby(id) {
  closestRoom=id;
  // A visitor following a keyboard link can finish reading as Tori walks on.
  if (whisper.contains(document.activeElement) || (matchMedia("(hover: hover)").matches && whisper.matches(":hover"))) return;
  if (id===shownRoom) return;
  shownRoom=id;
  whisper.hidden=!id;
  if (!id) return;
  const detail=document.getElementById("room-"+id);
  if (!guide.open) detail.open=true;
  whisper.querySelector("strong").textContent=detail.querySelector("summary").textContent;
  whisper.querySelector("p").textContent=detail.querySelector(".room-content p").textContent;
  const shortcuts=[...detail.querySelectorAll(".room-content nav > a")].slice(1,3);
  whisper.querySelector(".whisper-links").replaceChildren(...shortcuts.map(link=>link.cloneNode(true)));
}
whisper.addEventListener("focusout",()=>queueMicrotask(()=>showNearby(closestRoom)));
whisper.addEventListener("pointerleave",()=>showNearby(closestRoom));
whisper.querySelector("button").addEventListener("click",()=>{
  const detail=document.getElementById("room-"+shownRoom);
  if (!detail) return;
  guide.open=detail.open=true;
  detail.querySelector("summary").focus({preventScroll:true});
});
document.addEventListener("keydown",event=>{
  if(event.key==="Escape" && guide.open) {
    guide.open=false;guide.querySelector("summary").focus({preventScroll:true});
  }
});
document.addEventListener("pointerdown",event=>{
  if(guide.open && !guide.contains(event.target))guide.open=false;
});
zoom.addEventListener("click",()=>{
  if(!live)return;
  const follow=zoom.getAttribute("aria-pressed")!=="true";
  zoom.setAttribute("aria-pressed",String(follow));zoom.textContent=follow?"정원 전체":"토리 가까이";
  live.setFollow(follow);
});
const motion = matchMedia("(prefers-reduced-motion: reduce)");
const connection = navigator.connection;
let live = null, pending = null, manual = false;

function closeGarden(message) {
  live?.destroy();
  live = null;
  stage.dataset.state = "map";
  toggle.textContent = "3D 산책 시작";
  toggle.setAttribute("aria-pressed","false");
  enter.hidden = true;
  zoom.hidden=true;zoom.textContent="토리 가까이";zoom.setAttribute("aria-pressed","false");
  showNearby(null);
  status.textContent = message;
}
async function openGarden(focus) {
  if (live) return live;
  if (pending) return pending;
  toggle.disabled = true;
  status.textContent = "토리가 정원으로 나오는 중이에요.";
  pending = (async () => {
    try {
      const festive = document.documentElement.dataset.season==="christmas" ? import("./garden-christmas.js").catch(() => null) : null;
      const [{mountGarden}, decor] = await Promise.all([import("./garden-scene.js"), festive]);
      live = mountGarden(stage, () => closeGarden("가벼운 지도에서 건물 이름을 눌러 들어가세요."),showNearby,decor);
      zoom.hidden=false;
      stage.dataset.state = "live";
      toggle.textContent = "지도로 보기";
      toggle.setAttribute("aria-pressed","true");
      status.textContent = "토리와 함께 3D 산책 중";
      if (focus) live.canvas.focus({preventScroll:true});
      return live;
    } catch {
      closeGarden("이 환경에서는 가벼운 지도로 둘러볼 수 있어요.");
      return null;
    } finally {
      toggle.disabled = false;
      pending = null;
    }
  })();
  return pending;
}
toggle.hidden = pick.hidden = false;
toggle.addEventListener("click", () => {
  manual = true;
  if (live) closeGarden("건물 이름을 눌러 바로 들어가세요.");
  else openGarden(true);
});
pick.addEventListener("click",async () => {
  manual = true;
  pick.disabled = true;
  const garden = await openGarden(false);
  pick.disabled = false;
  if (garden) garden.surprise();
  else {
    const rooms = [...stage.querySelectorAll("[data-room]")];
    const room = rooms[Math.floor(Math.random()*rooms.length)];
    enter.href=room.href;enter.textContent=room.textContent+" 들어가기 →";enter.hidden=false;
    status.textContent="토리가 지도에서 "+room.textContent+"를 골랐어요.";
  }
});
function economical() {
  return motion.matches || connection?.saveData || ["slow-2g","2g","3g"].includes(connection?.effectiveType);
}
// Let the navigable poster paint before starting Three.js, on a phone as well as a desktop.
if (!economical()) {
  let onscreen=false, timer=0;
  function schedule() {
    clearTimeout(timer);
    if (manual || !onscreen || document.hidden || economical() || document.readyState!=="complete") return;
    timer=setTimeout(()=>{
      if (!manual && onscreen && !document.hidden && !economical()) {
        watcher.disconnect();
        openGarden(false);
      }
    },450);
  }
  const watcher=new IntersectionObserver(([entry])=>{onscreen=entry.isIntersecting;schedule();});
  watcher.observe(stage);
  window.addEventListener("load",schedule,{once:true});
  document.addEventListener("visibilitychange",schedule);
}

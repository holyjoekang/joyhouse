import {wireNavigation} from "./nav-disclosures.js";
wireNavigation("index.html");

const stage = document.getElementById("garden-stage");
const toggle = document.getElementById("garden-start");
const pick = document.getElementById("garden-pick");
const enter = document.getElementById("garden-enter");
const status = document.getElementById("garden-status");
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
  status.textContent = message;
}
async function openGarden(focus) {
  if (live) return live;
  if (pending) return pending;
  toggle.disabled = true;
  status.textContent = "토리가 정원으로 나오는 중이에요.";
  pending = (async () => {
    try {
      const {mountGarden} = await import("./garden-scene.js");
      live = mountGarden(stage, () => closeGarden("가벼운 지도에서 건물 이름을 눌러 들어가세요."));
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

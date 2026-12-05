// Home: after the hero and the garden, every menu has its own full-screen 3D chapter.
// Only the chapter on screen runs WebGL; chapters further away are released, so a phone
// never holds more than two live scenes. Source: scripts/assets/home-tours.js
const chapters = [...document.querySelectorAll(".home-chapter")];
const connection = navigator.connection;
const economical = () => connection?.saveData || ["slow-2g", "2g"].includes(connection?.effectiveType);
let scene = null, decor;
const live = new Map();

async function modules() {
  if (!scene) {
    const festive = document.documentElement.dataset.season === "christmas" ? import("./garden-christmas.js").catch(() => null) : null;
    scene = Promise.all([import("./hub-tour-scene.js"), festive]);
  }
  return scene;
}
async function mount(section) {
  if (live.has(section) || economical()) return;
  live.set(section, null);
  try {
    const [{mountTour}, extra] = await modules();
    decor = extra;
    if (!live.has(section)) return;  // scrolled away while loading
    live.set(section, mountTour(section, decor));
  } catch { live.delete(section); }
}
function release(section) {
  const tour = live.get(section);
  live.delete(section);
  tour?.destroy();
}
if (chapters.length && "IntersectionObserver" in window) {
  const near = new IntersectionObserver(entries => {
    for (const e of entries) e.isIntersecting ? mount(e.target) : release(e.target);
  }, {rootMargin: "25% 0px"});
  const begin = () => chapters.forEach(c => near.observe(c));
  if (document.readyState === "complete") begin(); else window.addEventListener("load", begin, {once: true});
}

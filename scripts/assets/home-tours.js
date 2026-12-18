// Home: after the hero and the garden, every menu has its own full-screen 3D chapter.
// Only the chapter on screen runs WebGL; chapters further away are released, so a phone
// never holds more than two live scenes. Source: scripts/assets/home-tours.js
const chapters = [...document.querySelectorAll(".home-chapter")];

// Page through the full-screen scenes with a wheel, including the poster fallback.
const sceneSelector = ".season-hero, .garden-cover, .home-chapter";
const stops = [...document.querySelectorAll(sceneSelector + ", .identity-strip")].filter(el => el.offsetHeight);
const motionPreference = matchMedia("(prefers-reduced-motion: reduce)");
const wheelIdleMs = 180;
let lastWheelTime = -Infinity;

document.getElementById("main").addEventListener("wheel", event => {
  if (event.defaultPrevented || !event.cancelable || event.ctrlKey || event.metaKey ||
      event.shiftKey || event.altKey || event.deltaY <= Math.abs(event.deltaX) ||
      event.target.closest(".garden-guide[open],dialog") || document.documentElement.hasAttribute("data-front")) {
    lastWheelTime = -Infinity;
    return;
  }

  // Keep the tail of a trackpad gesture on the same stop, even over the final text section.
  const now = performance.now();
  if (now - lastWheelTime < wheelIdleMs) {
    lastWheelTime = now;
    event.preventDefault();
    return;
  }

  const scene = event.target.closest(sceneSelector);
  if (!scene) return;
  const next = stops[stops.indexOf(scene) + 1];
  if (!next) return;

  event.preventDefault();
  lastWheelTime = now;
  next.scrollIntoView({block: "start", behavior: motionPreference.matches ? "instant" : "smooth"});
}, {passive: false});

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

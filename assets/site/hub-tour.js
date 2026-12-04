// Tori's tour on each menu's first page. The station list works without this file;
// three.js is fetched only when the tour is on screen and the connection allows it.
const section = document.querySelector(".hub-tour");
if (section) {
  const stage = section.querySelector(".hub-tour-stage");
  const connection = navigator.connection;
  const economical = () => connection?.saveData || ["slow-2g", "2g"].includes(connection?.effectiveType);
  let started = false;
  async function start() {
    if (started || economical()) return;
    started = true;
    try {
      const {mountTour} = await import("./hub-tour-scene.js");
      mountTour(section);
    } catch {
      section.classList.remove("is-live");
      stage.classList.remove("is-live");
    }
  }
  const watcher = new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting) return;
    watcher.disconnect();
    if (document.readyState === "complete") start();
    else window.addEventListener("load", start, {once: true});
  });
  watcher.observe(stage);
}

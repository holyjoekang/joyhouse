// Tori's tour on each menu's first page. The station list works without this file;
// three.js is fetched only when the tour is on screen and the connection allows it.
// Below the tour, every page in the menu is listed from content/hub-directory.json.
// Source: scripts/assets/hub-tour.js (copied by scripts/hub_pages_season.py).
const section = document.querySelector(".hub-tour");
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));
const safe = href => /^(https:\/\/|[a-z0-9][\w.-]*\.html?([?#][^"'<>\s]*)?$|#)/i.test(href) ? href : "#";

async function directory() {
  const hub = section?.dataset.hub;
  if (!hub) return;
  let data;
  try { const r = await fetch("content/hub-directory.json"); if (!r.ok) return; data = (await r.json()).hubs?.[hub]; } catch { return; }
  if (!data?.groups?.length) return;
  const total = data.groups.reduce((n, g) => n + g.items.length, 0);
  const box = document.createElement("section");
  box.className = "hub-directory"; box.id = "hub-directory";
  box.setAttribute("aria-labelledby", "hub-directory-title");
  box.innerHTML = `<div class="hub-directory-head"><div><p>ALL ROOMS · ${esc(data.eyebrow)}</p><h2 id="hub-directory-title">${esc(data.title)}</h2></div><span>${total}개 공간으로 바로 연결됩니다.</span></div>` +
    data.groups.map(g => `<div class="hub-directory-group">${g.title ? `<h3>${esc(g.title)}</h3>` : ""}<ul class="hub-directory-grid">` +
      g.items.map(i => {
        const external = /^https:/.test(i.href);
        return `<li><a href="${esc(safe(i.href))}" style="--dot:${esc(i.color || data.color || "#086c63")}"${external ? ' target="_blank" rel="noopener noreferrer"' : ""}><b>${esc(i.title)}</b>${i.summary ? `<small>${esc(i.summary)}</small>` : ""}<em>${external ? "새 창으로 열기 ↗" : "들어가기 →"}</em></a></li>`;
      }).join("") + `</ul></div>`).join("");
  section.after(box);
}

if (section) {
  const stage = section.querySelector(".hub-tour-stage");
  const connection = navigator.connection;
  const economical = () => connection?.saveData || ["slow-2g", "2g"].includes(connection?.effectiveType);
  let started = false;
  async function start() {
    if (started || economical()) return;
    started = true;
    try {
      const festive = document.documentElement.dataset.season === "christmas" ? import("./garden-christmas.js").catch(() => null) : null;
      const [{mountTour}, decor] = await Promise.all([import("./hub-tour-scene.js"), festive]);
      mountTour(section, decor);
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
  const header = document.querySelector(".site-header");
  const mast = header ? Math.round(header.getBoundingClientRect().height) : 0;
  if (mast > 0) document.documentElement.style.setProperty("--hub-mast", mast + "px");
  directory();
}

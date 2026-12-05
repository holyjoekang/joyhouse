// Shared 3D hover card. Hover (mouse) or first tap (touch) shows what a building is, beside it;
// a click (or a second tap on the same thing) opens it. Source: scripts/assets/scene-hover.js
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));

export function hoverCard(host) {
  const card = document.createElement("div");
  card.className = "scene-card";
  card.hidden = true;
  host.append(card);
  let key = null, pinned = false;
  function place(x, y) {
    const w = host.clientWidth, h = host.clientHeight, cw = card.offsetWidth, ch = card.offsetHeight;
    let left = x + 22, top = y - ch / 2;
    if (left + cw > w - 10) left = x - cw - 22;           // flip to the other side near the edge
    left = Math.max(10, Math.min(left, w - cw - 10));
    top = Math.max(10, Math.min(top, h - ch - 10));
    card.style.left = left + "px"; card.style.top = top + "px";
  }
  return {
    get key() { return key; },
    show(info, x, y, touch = false) {
      if (!info) return this.hide();
      if (key !== info.key) {
        key = info.key;
        const links = (info.links || []).slice(0, 3).map(l => `<a href="${esc(l.href)}">${esc(l.label)}</a>`).join("");
        card.innerHTML = `${info.eyebrow ? `<small>${esc(info.eyebrow)}</small>` : ""}<strong>${esc(info.title)}</strong>${info.text ? `<p>${esc(info.text)}</p>` : ""}` +
          (links ? `<nav aria-label="${esc(info.title)} 바로가기">${links}</nav>` : "") +
          `<a class="scene-card-go" href="${esc(info.href)}">${touch ? "들어가기 →" : "클릭하면 이동합니다 →"}</a>`;
      }
      pinned = touch;
      card.classList.toggle("is-touch", touch);
      card.hidden = false;
      place(x, y);
    },
    hide(force = false) { if (pinned && !force) return; key = null; pinned = false; card.hidden = true; },
    dispose() { card.remove(); },
    card,
  };
}

// Wire a canvas: pick(x, y) returns {key, title, text, href, links} for what is under the pointer, or null.
export function wireHover(canvas, host, pick, {onTap} = {}) {
  const card = hoverCard(host);
  const controller = new AbortController(), opts = {signal: controller.signal};
  let frame = 0, last = null, down = null;
  const local = e => { const r = host.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  canvas.addEventListener("pointermove", e => {
    if (e.pointerType !== "mouse") return;
    last = e;
    if (frame) return;
    frame = requestAnimationFrame(() => {
      frame = 0;
      const [x, y] = local(last), info = pick(last.clientX, last.clientY);
      canvas.style.cursor = info ? "pointer" : "";
      info ? card.show(info, x, y) : card.hide(true);
    });
  }, opts);
  canvas.addEventListener("pointerleave", e => { if (e.pointerType === "mouse") { card.hide(true); canvas.style.cursor = ""; } }, opts);
  canvas.addEventListener("pointerdown", e => { down = {x: e.clientX, y: e.clientY}; }, opts);
  canvas.addEventListener("pointerup", e => {
    if (!down || Math.hypot(e.clientX - down.x, e.clientY - down.y) > 9) { down = null; return; }
    down = null;
    const info = pick(e.clientX, e.clientY);
    if (!info) { card.hide(true); return; }
    if (e.pointerType === "mouse" || card.key === info.key) { location.assign(info.href); return; }
    const [x, y] = local(e);
    card.show(info, x, y, true);
    onTap?.(info);
  }, opts);
  return {card, dispose() { controller.abort(); cancelAnimationFrame(frame); card.dispose(); }};
}

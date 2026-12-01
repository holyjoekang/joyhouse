"""Apply shared accessibility and load-recovery improvements, idempotently."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / 'assets/site/site.js'
source = path.read_text(encoding='utf-8')
if 'function setCanonical(' not in source:
    point = source.index('\nfunction header()')
    source = source[:point] + '''
function setCanonical(path) {
  let link = document.querySelector('link[rel="canonical"]');
  if (!link) { link = document.createElement("link"); link.rel = "canonical"; document.head.append(link); }
  link.href = new URL(path, "https://holyjoekang.github.io/joyhouse/").href;
}
''' + source[point:]
if 'setCanonical(`idea.html?' not in source:
    source = source.replace('  const it = ideas[k], th = themes[it.theme];', '  const it = ideas[k], th = themes[it.theme];\n  setCanonical(`idea.html?id=${encodeURIComponent(it.id)}`);')
if 'setCanonical(`faith-series.html?' not in source:
    source = source.replace('  const list = posts.filter(p => p.series === se.id);', '  const list = posts.filter(p => p.series === se.id);\n  setCanonical(`faith-series.html?s=${encodeURIComponent(se.id)}`);')
if 'setCanonical(`faith-post.html?' not in source:
    source = source.replace('  const same = posts.filter(x => x.series === p.series), s = same.indexOf(p);', '  setCanonical(`faith-post.html?id=${encodeURIComponent(p.id)}`);\n  const same = posts.filter(x => x.series === p.series), s = same.indexOf(p);')
source = source.replace('const json = path => (cache[path] ||= fetch(path, { cache: "no-cache" }).then(r => r.ok ? r.json() : Promise.reject(new Error(path))));', '''const json = path => (cache[path] ||= (async () => {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 15000);
  try {
    const response = await fetch(path, { cache: "no-cache", signal: controller.signal });
    if (!response.ok) throw new Error(`Unable to load ${path}: ${response.status}`);
    return await response.json();
  } catch (error) {
    delete cache[path]; // A failed request must not poison the retry.
    throw error;
  } finally { clearTimeout(timeout); }
})());''')
source = source.replace('function header() {\n  const nav', '''function header() {
  const parent = {"idea.html":"ideas.html", "idea-service.html":"ideas.html", "faith-post.html":"faith.html", "faith-series.html":"faith.html", "mentoring.html":"studio.html", "committee.html":"studio.html", "consulting-hella.html":"studio.html", "consulting-museo.html":"studio.html", "china-bukjunghoe.html":"china.html"}[here];
  const nav''')
source = source.replace("href === here ? ' aria-current=\"page\"' : \"\"", "href === here ? ' aria-current=\"page\"' : href === parent ? ' aria-current=\"location\"' : \"\"")
source = source.replace('<button class="menu-toggle"', '<button type="button" class="menu-toggle"')
if 'href="guide.html"' not in source:
    source = source.replace('<a href="credits.html">사진·그림 출처</a></div>', '<span><a href="guide.html">이용 안내</a> · <a href="credits.html">사진·그림 출처</a></span></div>')
source = source.replace('<nav class="nav" id="nav">', '<nav class="nav" id="nav" aria-label="주 메뉴">')
source = source.replace('''  btn.addEventListener("click", () => {
    const open = navEl.classList.toggle("open");
    btn.setAttribute("aria-expanded", open);
  });''', '''  const setOpen = open => {
    navEl.classList.toggle("open", open);
    btn.setAttribute("aria-expanded", String(open));
  };
  btn.addEventListener("click", () => setOpen(btn.getAttribute("aria-expanded") !== "true"));
  navEl.addEventListener("click", e => { if (e.target.closest("a")) setOpen(false); });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape" && navEl.classList.contains("open")) { setOpen(false); btn.focus(); }
  });
  document.addEventListener("click", e => { if (!e.target.closest(".site-header")) setOpen(false); });
  document.addEventListener("focusin", e => { if (!e.target.closest(".site-header")) setOpen(false); });''')
source = source.replace('<div class="lightbox" role="dialog" aria-modal="true" aria-label="크게 보기"><img alt=""><p></p></div>', '<dialog class="lightbox" aria-label="작품 크게 보기"><button type="button" class="lightbox-close" aria-label="크게 보기 닫기">닫기</button><img alt=""><p></p></dialog>')
start = source.index('function heroSlides() {')
end = source.index('\nasync function creditFor', start)
source = source[:start] + '''function heroSlides() {
  const box = document.querySelector(".hero-slides");
  if (!box) return;
  const imgs = [...box.querySelectorAll("img")];
  if (!imgs.length) return;
  const credit = document.querySelector(".hero .photo-credit"), dots = document.querySelector(".hero-dots");
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  let i = 0, timer, playing = !reduced.matches;
  const buttons = [];
  const show = n => {
    i = (n + imgs.length) % imgs.length;
    imgs.forEach((img, k) => { img.classList.toggle("on", k === i); img.setAttribute("aria-hidden", String(k !== i)); });
    buttons.forEach((b, k) => { b.classList.toggle("on", k === i); b.setAttribute("aria-pressed", String(k === i)); });
    const currentImage = imgs[i];
    if (credit) creditFor(currentImage).then(t => { if (currentImage.classList.contains("on")) credit.innerHTML = t; });
  };
  const pause = document.createElement("button");
  pause.type = "button"; pause.className = "hero-playback";
  const sync = () => {
    clearInterval(timer);
    pause.textContent = playing ? "슬라이드 멈춤" : "슬라이드 재생";
    pause.setAttribute("aria-label", playing ? "배경 사진 자동 전환 멈춤" : "배경 사진 자동 전환 재생");
    if (playing && !document.hidden && imgs.length > 1) timer = setInterval(() => show(i + 1), 6500);
  };
  if (dots) {
    imgs.forEach((_, n) => {
      const b = document.createElement("button"); b.type = "button";
      b.setAttribute("aria-label", `사진 ${n + 1} / ${imgs.length}`);
      b.addEventListener("click", () => { playing = false; show(n); sync(); });
      dots.append(b); buttons.push(b);
    });
    if (imgs.length > 1) { dots.append(pause); pause.addEventListener("click", () => { playing = !playing; sync(); }); }
  }
  show(0); sync();
  document.addEventListener("visibilitychange", sync);
  reduced.addEventListener("change", () => { if (reduced.matches) { playing = false; sync(); } });
}
''' + source[end:]
start = source.index('function lightbox() {')
end = source.index('\nfunction houseMap()', start)
source = source[:start] + '''function lightbox() {
  const box = document.querySelector(".lightbox");
  if (!box) return;
  let opener, previousOverflow;
  const close = () => { if (box.open) box.close(); };
  box.querySelector(".lightbox-close").addEventListener("click", close);
  box.addEventListener("click", e => { if (e.target === box) close(); });
  box.addEventListener("close", () => {
    box.classList.remove("on"); document.body.style.overflow = previousOverflow || "";
    if (opener?.isConnected) opener.focus();
  });
  document.addEventListener("click", e => {
    const art = e.target.closest(".art");
    if (!art || !art.dataset.full) return;
    opener = art; previousOverflow = document.body.style.overflow;
    box.querySelector("img").src = art.dataset.full;
    box.querySelector("img").alt = art.dataset.cap || art.querySelector("img")?.alt || "작품";
    box.querySelector("p").textContent = art.dataset.cap || "";
    box.showModal(); box.classList.add("on"); document.body.style.overflow = "hidden";
    box.querySelector(".lightbox-close").focus();
  });
}
''' + source[end:]
source = source.replace('if (!("IntersectionObserver" in window)) return els.forEach(e => e.classList.add("in"));', 'if (!("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) return els.forEach(e => e.classList.add("in"));')
marker = '// Isolate failures so one unavailable source never stops the other sections.'
start = source.index(marker) if marker in source else source.index('document.querySelectorAll("[data-render]").forEach(el =>')
source = source[:start] + '''// Isolate failures so one unavailable source never stops the other sections.
async function renderSection(el) {
  el.setAttribute("aria-busy", "true");
  try {
    const renderer = R[el.dataset.render];
    if (typeof renderer !== "function") throw new Error(`Unknown renderer: ${el.dataset.render}`);
    await renderer(el);
    reveal();
  } catch (error) {
    console.error(error);
    el.innerHTML = '<div class="load-error" role="status"><p>자료를 불러오지 못했습니다. 연결 상태를 확인한 뒤 다시 시도해 주세요.</p><button type="button" class="load-retry">다시 불러오기</button><a href="index.html">홈으로</a></div>';
    el.querySelector(".load-retry").addEventListener("click", () => renderSection(el));
  } finally { el.setAttribute("aria-busy", "false"); }
}
document.querySelectorAll("[data-render]").forEach(renderSection);
'''
path.write_text(source, encoding='utf-8')

path = ROOT / 'assets/site/site.css'
css = path.read_text(encoding='utf-8')
css = css.replace('--muted: #7b8191;', '--muted: #626b7d;')
marker = '/* Shared accessibility and recovery upgrade */'
css = css.split(marker)[0].rstrip() + '\n\n' + marker + '''
:where(a, button, input, select, textarea, summary, [tabindex]):focus-visible { outline: 3px solid #236aa4; outline-offset: 4px; }
.site-header .nav a[aria-current="location"] { color: var(--navy); font-weight: 700; background: #efe9dd; }
.site-header .menu-toggle { min-height: 44px; }
.lightbox { width: 100vw; height: 100dvh; max-width: none; max-height: none; border: 0; margin: 0; overflow: auto; }
.lightbox:not([open]) { display: none; }
.lightbox::backdrop { background: rgba(8, 12, 24, .92); }
.lightbox img { object-fit: contain; max-height: calc(100dvh - 150px); }
.lightbox-close { position: absolute; top: 16px; right: 20px; padding: 10px 20px; min-height: 44px; border: 1px solid #cfd5e2; border-radius: 8px; background: #fff; color: #14213d; cursor: pointer; font: 600 1rem var(--sans); }
.hero-dots button.hero-playback { width: auto; height: auto; min-height: 36px; padding: 6px 12px; border-radius: 6px; background: #14213de6; color: #fff; font: 500 .875rem var(--sans); border: 1px solid #ffffff80; }
.load-error { margin: 24px auto; max-width: 720px; padding: 24px; border: 1px solid var(--line); border-radius: 10px; background: #fff; color: var(--ink); font: 1rem/1.75 var(--sans); }
.load-error p { margin-bottom: 16px; }
.load-retry { padding: 10px 18px; min-height: 44px; border: 0; border-radius: 7px; background: var(--navy); color: white; font: 600 1rem var(--sans); cursor: pointer; margin-right: 20px; }
[aria-busy="true"] > .load-error .load-retry { opacity: .6; pointer-events: none; }
@media (max-width: 1080px) { .site-header .nav { max-height: calc(100dvh - 68px); overflow-y: auto; overscroll-behavior: contain; } }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { scroll-behavior: auto !important; animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; } }
'''
path.write_text(css, encoding='utf-8')

# Keep the separate showroom renderer and its original generator in sync.
for relative in ['assets/site/idea-service.js', 'scripts/build_idea_services.py']:
    path = ROOT / relative
    text = path.read_text(encoding='utf-8')
    if 'idea-service.html?id=' not in text:
        anchor = '  const canvasHref = `idea.html?id=${encodeURIComponent(idea.id)}`;'
        addition = '''
  let canonical = document.querySelector('link[rel="canonical"]');
  if (!canonical) { canonical = document.createElement('link'); canonical.rel = 'canonical'; document.head.append(canonical); }
  canonical.href = `https://holyjoekang.github.io/joyhouse/idea-service.html?id=${encodeURIComponent(idea.id)}`;'''
        if anchor not in text:
            raise ValueError(f'Canonical insertion anchor missing: {relative}')
        text = text.replace(anchor, anchor + addition)
        path.write_text(text, encoding='utf-8')
print('Updated shared navigation, gallery dialog, slideshow controls and render recovery.')

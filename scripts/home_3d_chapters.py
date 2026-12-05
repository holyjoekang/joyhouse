"""Home: every screen after the hero and the garden is a full-screen 3D chapter, one per menu.

Each chapter reuses Tori's menu tour (content/hub-tours.json, assets/site/hub-tour-scene.js):
Tori walks the island, stops at each room and links into it. December decorations apply.
Only chapters on screen run WebGL (assets/site/home-tours.js).

Idempotent. Run: python scripts/home_3d_chapters.py && python scripts/build_living_lab.py
"""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]


def read(p): return (ROOT / p).read_text(encoding="utf-8")
def write(p, s):
    f = ROOT / p
    if not f.exists() or f.read_text(encoding="utf-8") != s: f.write_text(s, encoding="utf-8", newline="\n")


def replace_once(path, old, new):
    s = read(path)
    if new in s: return
    if s.count(old) != 1: raise SystemExit(f"{path}: anchor not found exactly once: {old[:80]!r}")
    write(path, s.replace(old, new))


shutil.copyfile(ROOT / "scripts/assets/home-tours.js", ROOT / "assets/site/home-tours.js")

# Chapters markup, generated from the tour data with ids unique on the page.
replace_once("scripts/courtyard_home.py", "\n\ndef hub_head():", '''

CHAPTERS = ["about", "journal", "travel", "work", "faith", "lab", "learn"]  # menu order

def home_chapters(registry):
    """One full-screen 3D chapter per menu. Station links work without JavaScript."""
    import json
    from pathlib import Path
    tours = json.loads((Path(__file__).resolve().parents[1] / "content/hub-tours.json").read_text(encoding="utf-8"))["hubs"]
    names = dict(registry["navigation"]) | {"learn.html": "배움과 실습"}
    keys = [k for k in CHAPTERS if k in tours]
    out = []
    for n, key in enumerate(keys, 1):
        t = tours[key]
        hub = key + ".html"
        nxt = f"#chapter-{keys[n]}" if n < len(keys) else "#identity-title"
        items = "".join(f'<li data-color="{escape(s["color"], quote=True)}"><a href="{escape(s["href"], quote=True)}"><b>{escape(s["label"])}</b><span>{escape(s["say"])}</span></a></li>' for s in t["stations"])
        out.append(f\'\'\'<section class="hub-tour home-chapter" id="chapter-{key}" data-hub="{key}" data-theme="{escape(t["theme"], quote=True)}" data-accent="{escape(t["accent"], quote=True)}" aria-labelledby="chapter-{key}-title">
<div class="hub-tour-frame"><div class="hub-tour-stage"><div class="hub-tour-pins" aria-hidden="true"></div></div>
<header class="hub-tour-heading"><p class="hub-tour-eyebrow">{n} / {len(keys)} · {escape(t["place"])}</p><h2 id="chapter-{key}-title">{escape(t["title"])}</h2><p>{escape(t["subtitle"])}</p><a class="hub-tour-hub" href="{hub}">{escape(names.get(hub, key))} 모든 공간 보기 →</a></header>
<div class="hub-tour-caption"><p class="hub-tour-step"></p><h3></h3><p class="hub-tour-say"></p><a class="hub-tour-enter" href="{hub}">들어가기 →</a>
<div class="hub-tour-controls" hidden><button type="button" data-tour="prev" aria-label="이전 장소">‹ 이전</button><button type="button" data-tour="pause" aria-pressed="false">움직임 멈춤</button><button type="button" data-tour="next" aria-label="다음 장소">다음 ›</button></div></div>
<ol class="hub-tour-stations">{items}</ol><a class="hub-tour-scroll" href="{nxt}">아래로 · 다음 장</a></div></section>\'\'\')
    return '<div class="home-chapters">' + "".join(out) + "</div>"


def hub_head():''')
B = "scripts/build_living_lab.py"
replace_once(B, "from courtyard_home import hub_head, garden_hero,", "from courtyard_home import home_chapters, hub_head, garden_hero,")
replace_once(B, '+garden_hero(load("content/courtyard.json"),registry,data) if home else ""',
             '+garden_hero(load("content/courtyard.json"),registry,data)+home_chapters(registry) if home else ""')
replace_once(B, '''{'<script type="module" src="assets/site/season.js"></script>' if home else ""}''',
             '''{'<script type="module" src="assets/site/season.js"></script><script type="module" src="assets/site/home-tours.js"></script>' if home else ""}''')

# Release a scene's GPU context immediately when a chapter scrolls away.
replace_once("assets/site/hub-tour-scene.js", "    renderer.dispose(); canvas.remove();", "    renderer.dispose(); renderer.forceContextLoss(); canvas.remove();")

replace_once("assets/site/hub-tour-scene.js", "  function destroy() {\n    dead = true;", "  function destroy() {\n    if (dead) return;\n    dead = true;")

# The header steps aside for every full-screen 3D screen, not only the garden.
replace_once("scripts/assets/season.js", '''  const frame = document.getElementById("garden-frame");
  if (!frame || !("IntersectionObserver" in window)) return;
  const watch = new IntersectionObserver(([entry]) => {
    document.body.classList.toggle("garden-immersed", entry.intersectionRatio > .9);
  }, {threshold: [0, .5, .9, .95, 1]});
  watch.observe(frame);''', '''  const frames = document.querySelectorAll("#garden-frame, .home-chapter .hub-tour-frame");
  if (!frames.length || !("IntersectionObserver" in window)) return;
  const full = new Set();
  const watch = new IntersectionObserver(entries => {
    for (const e of entries) e.intersectionRatio > .9 ? full.add(e.target) : full.delete(e.target);
    document.body.classList.toggle("garden-immersed", full.size > 0);
  }, {threshold: [0, .5, .9, .95, 1]});
  frames.forEach(f => watch.observe(f));''')
shutil.copyfile(ROOT / "scripts/assets/season.js", ROOT / "assets/site/season.js")

CSS = """
/* home 3D chapters */
.home-chapters .hub-tour{width:100%;margin:0;scroll-snap-align:start;scroll-margin-top:-90px}
.home-chapters .hub-tour-frame{height:100vh;height:100svh;min-height:520px;border-radius:0;box-shadow:none}
.home-chapters .hub-tour-heading{top:calc(var(--mast) + 16px);transition:top .35s ease;max-width:min(560px,60%)}
body.garden-immersed .home-chapters .hub-tour-heading{top:clamp(22px,3vw,40px)}
.home-chapters .hub-tour-heading h2{margin:2px 0 6px;font:700 clamp(1.8rem,3.6vw,3.3rem)/1.15 var(--field-serif,"Noto Serif KR",serif);letter-spacing:-.05em;color:var(--tour-ink,#fff6e0)}
.home-chapters .hub-tour-heading>p:not(.hub-tour-eyebrow){margin:0 0 12px;color:var(--tour-ink,#fff6e0);font-size:clamp(.9rem,1.15vw,1.05rem);line-height:1.6}
.home-chapters .hub-tour-hub{pointer-events:auto;display:inline-flex;align-items:center;min-height:42px;padding:0 16px;border-radius:999px;background:var(--tour-accent,#f2c46d);color:#1b2a33!important;font-weight:700;text-decoration:none;text-shadow:none}
.home-chapters .hub-tour-hub:hover{filter:brightness(1.08);text-decoration:underline}
.home-chapters .hub-tour-hub:focus-visible,.home-chapters .hub-tour-scroll:focus-visible{outline:3px solid #ffe5a9;outline-offset:3px}
.home-chapters .hub-tour-stations{position:absolute;z-index:3;right:clamp(12px,3vw,44px);bottom:clamp(56px,7vh,80px);width:min(560px,calc(100% - 24px));margin:0;grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}
.home-chapters .hub-tour-stations a{background:#ffffffe8}
.home-chapters .hub-tour-stations a span{display:none}
.home-chapters .hub-tour.is-live .hub-tour-stations{display:none}
.home-chapters .hub-tour-scroll{position:absolute;z-index:3;left:50%;bottom:max(12px,env(safe-area-inset-bottom));transform:translateX(-50%);display:grid;justify-items:center;gap:2px;color:var(--tour-ink,#fff6e0);font:700 .78rem/1.3 var(--sans,"Noto Sans KR",sans-serif);text-decoration:none;text-shadow:0 1px 6px #0a1230}
.home-chapters .hub-tour-scroll::after{content:"";width:18px;height:18px;border-right:3px solid currentColor;border-bottom:3px solid currentColor;transform:rotate(45deg);animation:hero-bob 1.8s ease-in-out infinite}
.home-chapters .hub-tour[data-theme=water] .hub-tour-scroll{color:#163a48;text-shadow:0 1px 6px #fff}
@media(max-width:760px){.home-chapters .hub-tour{width:100%;margin:0}.home-chapters .hub-tour-frame{height:100svh;border-radius:0}.home-chapters .hub-tour-heading{max-width:calc(100% - 28px);left:14px}.home-chapters .hub-tour-hub{min-height:38px;font-size:.88rem}.home-chapters .hub-tour-scroll{display:none}.home-chapters .hub-tour-stations{left:10px;right:10px;width:auto;bottom:12px;grid-template-columns:repeat(2,1fr)}}
html[data-season=christmas] .home-chapters .hub-tour-frame::after{content:"";position:absolute;left:0;right:0;top:0;height:26px;z-index:3;pointer-events:none;background:radial-gradient(circle at 12px 12px,#ff4d5e 4px,transparent 5px) 0 0/96px 26px,radial-gradient(circle at 36px 16px,#ffd166 4px,transparent 5px) 0 0/96px 26px,radial-gradient(circle at 60px 12px,#3ddc97 4px,transparent 5px) 0 0/96px 26px,radial-gradient(circle at 84px 16px,#5ec8ff 4px,transparent 5px) 0 0/96px 26px;filter:drop-shadow(0 0 4px #ffd166);opacity:0;transition:opacity .4s}
html[data-season=christmas] body.garden-immersed .home-chapters .hub-tour-frame::after{opacity:1}
html[data-season=christmas] .home-chapters .hub-tour-caption{border-color:#ffd166;background:linear-gradient(140deg,#5a0f1cf0,#1a1d44eb)}
html[data-season=christmas] .home-chapters .hub-tour-eyebrow::after{content:" · MERRY CHRISTMAS";color:#ff9aa6}
@media(max-width:600px){html[data-season=christmas] .home-chapters .hub-tour-eyebrow::after{content:none}}
/* home 3D chapters end */
"""
src = read("scripts/assets/season.css")
start, end = "\n/* home 3D chapters */", "/* home 3D chapters end */\n"
if start in src: src = src[:src.index(start)] + src[src.index(end) + len(end):]
write("scripts/assets/season.css", src.rstrip("\n") + "\n" + CSS.lstrip("\n"))
shutil.copyfile(ROOT / "scripts/assets/season.css", ROOT / "assets/site/season.css")

import json
data = json.loads(read("content/living-lab.json"))
if not any(u.get("version") == "2.6" for u in data["updates"]):
    data["updates"].insert(0, {"version": "2.6", "date": "2026-12-05", "title": "홈 전체를 3D로, 메뉴마다 한 화면씩",
        "items": ["홈에서 정원 아래로 내리면 소개·서재와 글·여행·작업실·신앙가족·AI 실험실·배움이 각각 한 화면 가득 3D 섬으로 이어집니다.",
                  "섬마다 토리가 방 앞에 멈춰 소개하고, 바로 들어가거나 그 메뉴의 모든 공간으로 갈 수 있습니다.",
                  "메뉴 첫 페이지에도 같은 투어와 모든 공간 링크 카드가 있고, 여행·신앙가족 투어를 새로 만들었습니다."],
        "note": "화면에 보이는 섬만 3D로 그리고 지나간 섬은 내려놓아 휴대폰에서도 가볍게 유지합니다.", "experiment": "spatial-ui"})
    write("content/living-lab.json", json.dumps(data, ensure_ascii=False, indent=2) + "\n")
# Browser test: the identity strip now follows seven 3D chapters; nothing in it depends on position.
print("home_3d_chapters: done")

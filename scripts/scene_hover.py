"""Every 3D scene: hover a building (or its name tag) and a card beside it says what it is;
click to open it. On touch, the first tap shows the card and the second tap opens it.

Applies to the home garden, the seven home islands and every menu page's tour.
Shared code: scripts/assets/scene-hover.js -> assets/site/scene-hover.js.
Idempotent. Run: python scripts/scene_hover.py && python scripts/build_living_lab.py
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


shutil.copyfile(ROOT / "scripts/assets/scene-hover.js", ROOT / "assets/site/scene-hover.js")

# --- Home garden -------------------------------------------------------------------------
G = "assets/site/garden-scene.js"
replace_once(G, 'import {nightGarden} from "./garden-night.js";', 'import {nightGarden} from "./garden-night.js";\nimport {wireHover} from "./scene-hover.js";')
replace_once(G, '''  for (const pin of pins) pin.addEventListener("click",event=>{
    if (event.ctrlKey||event.metaKey||event.shiftKey||event.altKey) return;
    event.preventDefault();
    choose(pin.dataset.room);
  },events);''', '''  // Rooms: hover for a card beside the building, click to open (scene-hover.js).
  function roomInfo(room) {
    const detail=document.getElementById("room-"+room.id);
    const links=detail?[...detail.querySelectorAll(".room-content nav > a")].slice(1,4).map(a=>({href:a.getAttribute("href"),label:a.textContent.replace(" ↗","")})):[];
    return {key:room.id,eyebrow:"토리의 정원",title:detail?.querySelector("summary")?.textContent||room.name,text:detail?.querySelector(".room-content p")?.textContent||"",href:room.href,links};
  }
  function roomAt(cx,cy) {
    const rect=canvas.getBoundingClientRect();
    pointer.set(2*(cx-rect.left)/rect.width-1,1-2*(cy-rect.top)/rect.height);
    ray.setFromCamera(pointer,camera);
    const hit=ray.intersectObject(garden,false)[0];
    const room=hit&&stops.find(h=>h.id===garden.userData.zones[hit.faceIndex]);
    return room?roomInfo(room):null;
  }
  const hover=wireHover(canvas,stage,roomAt,{onTap:info=>choose(info.key)});
  for (const pin of pins) {
    const show=()=>{const s=stage.getBoundingClientRect(),p=pin.getBoundingClientRect();hover.card.show(roomInfo(stops.find(h=>h.id===pin.dataset.room)),p.right-s.left,p.top-s.top+p.height/2);};
    pin.addEventListener("mouseenter",show,events);pin.addEventListener("focus",show,events);
    pin.addEventListener("mouseleave",()=>hover.card.hide(true),events);pin.addEventListener("blur",()=>hover.card.hide(true),events);
  }''')
replace_once(G, "    if(room){choose(room.id);return;}", "    if(room)return;  // scene-hover.js shows the card or opens the room")
replace_once(G, "    dead=true;pause();festive?.dispose();clearSelection();", "    dead=true;pause();festive?.dispose();hover.dispose();clearSelection();")

# --- Menu tours (home islands and menu pages) ---------------------------------------------
H = "assets/site/hub-tour-scene.js"
replace_once(H, 'import {makeTori} from "./garden-model.js";', 'import {makeTori} from "./garden-model.js";\nimport {wireHover} from "./scene-hover.js";')
replace_once(H, "  const tops = [], chimneys = [];", "  const tops = [], chimneys = [], pavs = [];")
replace_once(H, "    scene.add(p);\n    tops.push(", "    scene.add(p); pavs.push(p);\n    tops.push(")
replace_once(H, '''  const pins = stations.map(s => {
    const b = document.createElement("button");
    b.type = "button"; b.className = "hub-tour-pin"; b.tabIndex = -1; b.textContent = s.label;
    b.addEventListener("click", () => go(s.i, true));
    pinLayer.append(b);
    return b;
  });''', '''  // Hover a pavilion or the centre landmark for a card beside it; click to open it.
  const heading = section.querySelector(".hub-tour-heading");
  const hubHref = section.querySelector(".hub-tour-hub")?.getAttribute("href") || (section.dataset.hub ? "#hub-directory" : "#");
  const stationInfo = s => ({key: "s" + s.i, eyebrow: "토리의 안내 " + (s.i + 1) + " / " + stations.length, title: s.label, text: s.say, href: s.href});
  const centreInfo = () => ({key: "centre", eyebrow: heading?.querySelector(".hub-tour-eyebrow")?.textContent || "", title: heading?.querySelector("h2")?.textContent || "",
    text: heading?.querySelector("p:not(.hub-tour-eyebrow)")?.textContent || "", href: hubHref,
    links: stations.slice(0, 3).map(s => ({href: s.href, label: s.label}))});
  const ray = new THREE.Raycaster(), pointer = new THREE.Vector2();
  function pickAt(cx, cy) {
    const r = canvas.getBoundingClientRect();
    pointer.set(2 * (cx - r.left) / r.width - 1, 1 - 2 * (cy - r.top) / r.height);
    ray.setFromCamera(pointer, camera);
    const hit = ray.intersectObjects([...pavs, centre], true)[0];
    let o = hit?.object;
    while (o && !pavs.includes(o) && o !== centre) o = o.parent;
    if (!o) return null;
    return o === centre ? centreInfo() : stationInfo(stations[pavs.indexOf(o)]);
  }
  const hover = wireHover(canvas, stage, pickAt, {onTap: info => { if (info.key[0] === "s") go(+info.key.slice(1), true); }});
  const pins = stations.map(s => {
    const b = document.createElement("a");
    b.className = "hub-tour-pin"; b.tabIndex = -1; b.href = s.href; b.textContent = s.label;
    b.addEventListener("mouseenter", () => hover.card.show(stationInfo(s), b.offsetLeft + b.offsetWidth / 2 + 8, b.offsetTop - b.offsetHeight / 2));
    b.addEventListener("mouseleave", () => hover.card.hide(true));
    pinLayer.append(b);
    return b;
  });''')
replace_once(H, "    dead = true; halt(); festive?.dispose();", "    dead = true; halt(); festive?.dispose(); hover.dispose();")

# --- Card styles: home (season.css) and menu pages (hub-season.css) -----------------------
CARD = """
/* scene hover card */
.scene-card{position:absolute;z-index:8;width:min(300px,calc(100% - 20px));padding:12px 15px 13px;border-radius:14px;border:1px solid #ffd98a99;background:linear-gradient(140deg,#0f1d36f5,#1c2448f0);color:#fff6e0;box-shadow:0 14px 34px #05091d80;pointer-events:none;font:400 .88rem/1.5 var(--sans,"Noto Sans KR",sans-serif);animation:scene-card-in .16s ease-out}
.scene-card.is-touch{pointer-events:auto}
.scene-card small{display:block;color:#ffd98a;font-weight:700;font-size:.72rem;letter-spacing:.06em}
.scene-card strong{display:block;margin:2px 0 4px;font:700 1.08rem/1.3 var(--field-serif,"Noto Serif KR",serif);color:#fff7dc}
.scene-card p{margin:0 0 8px;color:#e6e0d2}
.scene-card nav{display:flex;flex-wrap:wrap;gap:4px 10px;margin:0 0 8px}
.scene-card nav a{color:#ffe7ac!important;font-size:.8rem;text-underline-offset:3px}
.scene-card-go{display:inline-flex;align-items:center;min-height:34px;padding:0 13px;border-radius:999px;background:#ffd166;color:#2a1c12!important;font-weight:700;font-size:.82rem;text-decoration:none}
html[data-season=christmas] .scene-card{border-color:#ffd166;background:linear-gradient(140deg,#5a0f1cf5,#1a1d44f0)}
a.hub-tour-pin{text-decoration:none}
@keyframes scene-card-in{from{opacity:0;transform:translateY(4px)}}
@media(prefers-reduced-motion:reduce){.scene-card{animation:none}}
/* scene hover card end */
"""
for src, dst in (("scripts/assets/season.css", "assets/site/season.css"), ("scripts/assets/hub-season.css", "assets/site/hub-season.css")):
    s = read(src)
    a, b = "\n/* scene hover card */", "/* scene hover card end */\n"
    if a in s: s = s[:s.index(a)] + s[s.index(b) + len(b):]
    write(src, s.rstrip("\n") + "\n" + CARD.lstrip("\n"))
    shutil.copyfile(ROOT / src, ROOT / dst)

# --- Browser test: a name tag now opens its room; hovering shows the card ------------------
T = "tests/browser_courtyard.py"
replace_once(T, '''        for name,href in [("소개","about.html"),("서재와 글","journal.html"),("여행·중국","travel.html"),("작업실","work.html"),("AI 실험실","lab.html")]:
            page.locator(".garden-pin",has_text=name).click()
            entry=page.locator("#garden-enter")
            expect(entry).to_be_visible(timeout=18000)
            expect(entry).to_have_attribute("href",href)
            expect(entry).to_contain_text(name)
            expect(page).to_have_url(base)
            expect(page.locator("#garden-whisper")).to_be_visible()
            expect(page.locator("#garden-whisper p")).not_to_be_empty()
        page.get_by_role("button",name="세부 메뉴 모두 보기").click()
        expect(guide.locator("#room-lab")).to_have_attribute("open","")''', '''        for name,href in [("소개","about.html"),("서재와 글","journal.html"),("여행·중국","travel.html"),("작업실","work.html"),("AI 실험실","lab.html")]:
            pin=page.locator(".garden-pin",has_text=name)
            expect(pin).to_have_attribute("href",href)
            pin.hover()
            card=page.locator("#garden-stage .scene-card")
            expect(card).to_be_visible()
            expect(card).to_contain_text(name)
            expect(card.locator(".scene-card-go")).to_have_attribute("href",href)
        page.locator(".garden-pin",has_text="작업실").click()
        expect(page).to_have_url(base+"work.html")
        page.goto(base);to_garden(page)
        page.get_by_role("button",name="3D 산책 시작").click()
        expect(page.locator("#garden-stage")).to_have_attribute("data-state","live",timeout=30000)
        guide.locator(":scope > summary").click()
        guide.locator("#room-lab > summary").click()
        expect(guide.locator("#room-lab")).to_have_attribute("open","")''')
print("scene_hover: done")

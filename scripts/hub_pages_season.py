"""Menu first pages, redesigned like the home.

- Tori's 3D tour fills the first screen of every menu's first page (about, journal, travel, work,
  faith, lab, learn). Travel and faith get tours too.
- Scrolling down lists every page in that menu as linked cards (content/hub-directory.json,
  generated here from content/site-registry.json and content/living-lab.json).
- December (content/season.json) adds snow, a decorated tree, lights, Santa's sleigh and Tori's hat.

Idempotent: anchors are checked, injected blocks are marked. Run:
    python scripts/hub_pages_season.py && python scripts/build_living_lab.py
"""
from pathlib import Path
from html import escape
import json, re, shutil, sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def read(p): return (ROOT / p).read_text(encoding="utf-8")
def write(p, s):
    f = ROOT / p
    if not f.exists() or f.read_text(encoding="utf-8") != s: f.write_text(s, encoding="utf-8", newline="\n")
def load(p): return json.loads(read(p))
def dump(p, d): write(p, json.dumps(d, ensure_ascii=False, indent=2) + "\n")


def replace_once(path, old, new):
    s = read(path)
    if new in s: return
    if s.count(old) != 1: raise SystemExit(f"{path}: anchor not found exactly once: {old[:80]!r}")
    write(path, s.replace(old, new))


# 1. Tours for travel and faith.
tours = load("content/hub-tours.json")
tours["hubs"].setdefault("travel", {
    "title": "토리와 함께 여행길 걷기", "theme": "dusk", "place": "달맞이 문 나루", "ground": "#cdd6dc", "accent": "#e3a15c",
    "subtitle": "해 질 녘 나루에서 토리가 1996년부터 이어진 여행과 베이징·중국 13년으로 안내해요.",
    "stations": [
        {"href": "china.html", "label": "중국관", "color": "#b5483a", "say": "베이징 7년, 중국 총경리 6년. 일곱 해의 생활과 해외사업에서 얻은 경험이 모여 있어요."},
        {"href": "china-bukjunghoe.html", "label": "북정회 포토 에세이", "color": "#6f8fb3", "say": "베이징에서 함께한 사람들과 걸은 길을 사진과 글로 남긴 에세이예요."},
        {"href": "travel.html#main", "label": "다녀간 도시들", "color": "#c9a24a", "say": "1996년부터 다녀간 도시를 지도 위에 점으로 찍었어요. 도시마다 그때의 이야기가 있어요."},
    ]})
for st in tours["hubs"]["travel"]["stations"]:  # tour stations stay on this site
    if st["href"].startswith("https://"): st.update(href="travel.html#main", label="다녀간 도시들", say="1996년부터 다녀간 도시를 지도 위에 점으로 찍었어요. 도시마다 그때의 이야기가 있어요.")
tours["hubs"].setdefault("faith", {
    "title": "토리와 함께 새벽 뜰 거닐기", "theme": "dawn", "place": "새벽 기도 뜰", "ground": "#d8e2cf", "accent": "#7a8f5a",
    "subtitle": "새벽빛이 드는 뜰에서 토리가 말씀 노트와 가족의 이야기로 안내해요.",
    "stations": [
        {"href": "family.html", "label": "가족의 방", "color": "#c98b5f", "say": "고향과 가족, 다음 세대에 남기는 이야기가 있는 방이에요."},
        {"href": "legacy.html", "label": "자녀에게 쓰는 편지", "color": "#8a6fa8", "say": "시간을 건너 아들과 딸에게 전하고 싶은 마음을 편지로 썼어요."},
        {"href": "faith-series.html", "label": "말씀 시리즈", "color": "#5f8a7a", "say": "말씀과 일터, 매일의 삶을 잇는 묵상 노트를 시리즈로 모았어요."},
    ]})
dump("content/hub-tours.json", tours)

# 2. Directory of every page in each menu.
reg, lab = load("content/site-registry.json"), load("content/living-lab.json")
summary = {p["href"]: p.get("summary", "") for p in reg["pages"]}
summary.update({p["href"]: p.get("summary", "") for p in lab["projects"]})
summary.update({r["href"]: r.get("summary", "") for r in lab.get("rooms", [])})
summary.update({"experiment.html?id=" + e["id"]: e["summary"] for e in lab["experiments"]})
summary.update({"lesson.html?id=" + l["id"]: l["summary"] for l in lab["lessons"]})
def described(href):
    """Fall back to the page's own meta description."""
    if summary.get(href): return summary[href]
    f = ROOT / re.split(r"[?#]", href)[0]
    if href.startswith("https://") or not f.is_file(): return ""
    d = re.search(r'<meta name="description" content="([^"]*)"', f.read_text(encoding="utf-8"))
    return d.group(1) if d else ""
nav = dict(reg["navigation"])
HUBS = {
    "about": ("ABOUT", "소개의 모든 공간", "#086c63"), "journal": ("LIBRARY & WRITING", "서재와 글의 모든 공간", "#a17549"),
    "travel": ("TRAVEL & CHINA", "여행·중국의 모든 공간", "#b5483a"), "work": ("WORKSHOP", "작업실의 모든 공간", "#446e68"),
    "faith": ("FAITH & FAMILY", "신앙·가족의 모든 공간", "#7a8f5a"), "lab": ("AI LAB", "AI 실험실의 모든 공간", "#bc6044"),
    "learn": ("LEARNING", "배움과 실습의 모든 공간", "#2f7d8c"),
}
def entries(pairs, seen):
    out = []
    for href, title in pairs:
        if href in seen or href.endswith("index.html"): continue
        seen.add(href)
        out.append({"href": href, "title": title, "summary": described(href)})
    return out
DETAIL = {"experiment.html", "lesson.html", "idea.html", "idea-service.html", "faith-post.html", "legacy-letter.html", "global-sales-chapter.html"}
directory = {"note": "scripts/hub_pages_season.py가 site-registry.json과 living-lab.json에서 생성합니다. 직접 고치지 마세요.", "hubs": {}}
for hub, (eyebrow, title, color) in HUBS.items():
    page = hub + ".html"
    seen = {page}
    groups = [{"title": "", "items": entries(reg["subnavigation"].get(page, []), seen)}]
    more = [(p["href"], p["title"].split(" · ")[-1] if p["title"].startswith("토리아빠") else p["title"]) for p in reg["pages"] if p["group"] == hub]
    # Standalone pages filed under this menu (detail templates that need an id are skipped).
    for href, g in reg["groups"].items():
        if g != hub or href in DETAIL or not (ROOT / href).exists(): continue
        html = read(href)
        t = re.search(r"<title>(.*?)</title>", html, re.S)
        d = re.search(r'<meta name="description" content="([^"]*)"', html)
        name = re.sub(r"\s*[—|]\s*(Joyhouse|.*· Joyhouse)$", "", (t.group(1) if t else href).strip())
        name = name.split(" — ")[0]
        if " · " in name and name.split(" · ")[0] in ("작업실", "컨설팅 룸", "신앙"): name = name.split(" · ", 1)[1] if name.split(" · ")[0] != "신앙" else "말씀 연재 전체"
        more.append((href, name))
        summary.setdefault(href, d.group(1) if d else "")
    if hub == "work":
        elsewhere = {h for k, v in reg["subnavigation"].items() if k != page for h, _ in v}
        more += [(p["href"], p["title"]) for p in lab["projects"] if p.get("showInGarden", True) and p["href"] not in elsewhere]
    if hub == "lab":
        exp = entries([("experiment.html?id=" + e["id"], e["title"]) for e in lab["experiments"]], seen)
        for e, src in zip(exp, [x for x in lab["experiments"] if "experiment.html?id=" + x["id"] in {i["href"] for i in exp}]): e["summary"] = src["summary"]
        if exp: groups.append({"title": "실험 노트", "items": exp})
    if hub == "learn":
        les = entries([("lesson.html?id=" + l["id"], l["title"]) for l in lab["lessons"]], seen)
        for e in les: e["summary"] = next(l["summary"] for l in lab["lessons"] if "lesson.html?id=" + l["id"] == e["href"])
        groups[0]["items"] = les + groups[0]["items"]
    rest = entries(more, seen)
    if rest: groups.append({"title": "더 둘러보기", "items": rest})
    groups = [g for g in groups if g["items"]]
    directory["hubs"][hub] = {"eyebrow": eyebrow, "title": title, "color": color, "groups": groups}
dump("content/hub-directory.json", directory)

# 3. Assets.
for name in ("hub-season.css", "hub-tour.js", "garden-christmas.js"):
    shutil.copyfile(ROOT / "scripts/assets" / name, ROOT / "assets/site" / name)
# Standalone tour styles for pages that do not load living-lab.css (travel, faith).
tour_css = "\n".join(l for l in read("assets/site/living-lab.css").splitlines() if ".hub-tour" in l).replace(".living-lab .hub-tour", ".hub-tour")
write("assets/site/hub-tour.css", "/* Generated by scripts/hub_pages_season.py from living-lab.css. */\n" + tour_css + "\n")

# 4. Scene: two new worlds and December decorations.
S = "assets/site/hub-tour-scene.js"
replace_once(S, "  autumn: { // 단풍 서재: autumn library garden", '''  dusk: { // 달맞이 문 나루: travel at dusk
    sky: [[0,"#141c3c"],[.38,"#2f3f78"],[.6,"#7a5a8f"],[.74,"#e08a6a"],[.87,"#5f6f99"],[1,"#20304f"]],
    moon: {x:.2, y:.22, color:"#ffe7c0", halo:"rgba(255,214,170,.4)"}, stars: 90,
    hills: [["#7c6a92",.74],["#5a6588",.8],["#3c4d6c",.88]],
    ground:"#6b8a7a", edge:"#3e4f52", path:"#d8c4a0", trees:["#3d6656","#4a7461","#2f5547"], treeShape:"pine",
    light:{sky:"#b9c4ff", ground:"#3a4050", hemi:1.3, sun:"#ffc89a", sunI:1}, glowWindows:true,
    center:"moongate", motes:{kind:"float", color:"#ffd9a0", count:28, size:9}
  },
  dawn: { // 새벽 기도 뜰: faith and family at dawn
    sky: [[0,"#3b4a7a"],[.35,"#8a8fc0"],[.58,"#f0c6c0"],[.74,"#fde2b8"],[.88,"#c9d6c8"],[1,"#7d9a94"]],
    sun: {x:.7, y:.6, color:"#fff0c8"}, stars: 12,
    hills: [["#a9a8c8",.74],["#8fa2b0",.8],["#6f8a88",.88]],
    ground:"#8fae86", edge:"#5b6e55", path:"#efe3c6", trees:["#7fa36d","#9cb87a","#6e9363"], treeShape:"round",
    light:{sky:"#fff4e0", ground:"#6a7a60", hemi:1.6, sun:"#fff0d0", sunI:1.3}, glowWindows:false,
    center:"book", motes:{kind:"drift", color:"#ffffff", count:22, size:14}
  },
  autumn: { // 단풍 서재: autumn library garden''')
replace_once(S, "function makeToriFigure() {\n  const root = new THREE.Group(), parts = {}, zones = new Map();\n  for (const f of makeTori())",
             "function makeToriFigure(extra = []) {\n  const root = new THREE.Group(), parts = {}, zones = new Map();\n  for (const f of [...makeTori(), ...extra])")
replace_once(S, "export function mountTour(section) {", "export function mountTour(section, decor = null) {")
replace_once(S, "const {root: dog, parts} = makeToriFigure();", "const {root: dog, parts} = makeToriFigure(decor?.hat ? decor.hat() : []);")
replace_once(S, "  scene.add(dog, shadow);\n", "  scene.add(dog, shadow);\n"
             "  const festive = decor?.tour ? decor.tour(scene, {stations: stations.map(s => ({x: Math.cos(s.angle) * STATION_R, z: Math.sin(s.angle) * STATION_R, lift: theme.water ? .12 : 0})), ground: theme.water ? .12 : 0, island: ISLAND, pathR: PATH_R, batch}) : null;\n")
replace_once(S, "    motes.update(t);\n", "    motes.update(t);\n    festive?.update(clock, dt, reduced.matches);\n")
replace_once(S, "    dead = true; halt(); sizeObserver.disconnect();", "    dead = true; halt(); festive?.dispose(); sizeObserver.disconnect();")

# 5. Generated hub pages: data-hub, a scroll cue, season boot and styles.
B = "scripts/build_living_lab.py"
replace_once(B, '<section class="hub-tour" data-theme=', '<section class="hub-tour" data-hub="{escape(page,quote=True)}" data-theme=')
replace_once(B, '''<button type="button" data-tour="next" aria-label="다음 장소">다음 ›</button></div></div></div>''',
             '''<button type="button" data-tour="next" aria-label="다음 장소">다음 ›</button></div></div><a class="hub-tour-scroll" href="#hub-directory">아래로 · 모든 공간</a></div>''')
replace_once(B, '<link rel="stylesheet" href="assets/site/fieldnotes.css">{cover_style}',
             '<link rel="stylesheet" href="assets/site/fieldnotes.css">{cover_style}{hub_head() if page in HUB_TOUR_PAGES else ""}')
replace_once(B, "from courtyard_home import garden_hero,", "from courtyard_home import hub_head, garden_hero,")
replace_once("scripts/courtyard_home.py", "\n\ndef home_footer():", '''

def hub_head():
    """Season boot and styles for a menu's first page with Tori's tour."""
    return '<link rel="stylesheet" href="assets/site/hub-season.css">' + season_boot(season_data())


def home_footer():''')

# 6. Travel and faith are rendered by site.js; add the tour in marked blocks.
import build_living_lab as bll
from courtyard_home import hub_head
bll.HUB_TOUR_PAGES.update({"travel", "faith"})
for page in ("travel", "faith"):
    f = page + ".html"
    s = read(f)
    s = re.sub(r"<!-- joyhouse:hub-tour-head -->.*?<!-- /joyhouse:hub-tour-head -->", "", s, flags=re.S)
    s = re.sub(r"<!-- joyhouse:hub-tour -->.*?<!-- /joyhouse:hub-tour -->", "", s, flags=re.S)
    head = ('<!-- joyhouse:hub-tour-head --><link rel="stylesheet" href="assets/site/hub-tour.css">' + hub_head() +
            '<script type="module" src="assets/site/hub-tour.js"></script><!-- /joyhouse:hub-tour-head -->')
    if s.count("</head>") != 1 or s.count('<main id="main">') != 1: raise SystemExit(f"{f}: anchors changed")
    s = s.replace("</head>", head + "</head>").replace('<main id="main">', '<main id="main"><!-- joyhouse:hub-tour -->' + bll.hub_tour(page) + "<!-- /joyhouse:hub-tour -->")
    write(f, s)
print("hub_pages_season: done")

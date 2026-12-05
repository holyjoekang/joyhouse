"""Home redesign: a seasonal first screen, then the 3D garden filling a whole screen.

December switches the home to a Christmas party street (Santa, Rudolph, a great tree, lights)
and decorates the 3D garden. Other months show the starlight theme. Themes live in
content/season.json; preview with index.html?season=christmas or ?season=none.

Idempotent: every edit checks its anchor. Run:
    python scripts/christmas_home.py && python scripts/build_living_lab.py
"""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]


def read(p): return (ROOT / p).read_text(encoding="utf-8")
def write(p, s): (ROOT / p).write_text(s, encoding="utf-8", newline="\n")


def replace_once(path, old, new):
    s = read(path)
    if new in s: return
    if s.count(old) != 1: raise SystemExit(f"{path}: anchor not found exactly once: {old[:80]!r}")
    write(path, s.replace(old, new))


# 1. Source assets -> served assets.
for name in ("season.js", "season.css", "garden-christmas.js"):
    shutil.copyfile(ROOT / "scripts/assets" / name, ROOT / "assets/site" / name)

# 2. The decorations reuse the garden's low-poly builder.
replace_once("assets/site/garden-model.js", "\nfunction builder(){", "\nexport function builder(){")

# 3. The scene accepts optional seasonal decorations.
S = "assets/site/garden-scene.js"
replace_once(S, "function makePoodle() {\n  const root = new THREE.Group(), parts = {}, faces = makeTori();",
             "function makePoodle(extra=[]) {\n  const root = new THREE.Group(), parts = {}, faces = [...makeTori(), ...extra];")
replace_once(S, "export function mountGarden(stage, onLost, onNearby) {", "export function mountGarden(stage, onLost, onNearby, decor=null) {")
replace_once(S, "const garden = batch(makeGarden()), {root:dog, parts} = makePoodle();",
             "const garden = batch(decor ? [...makeGarden(), ...decor.faces()] : makeGarden()), {root:dog, parts} = makePoodle(decor ? decor.hat() : []);")
replace_once(S, "  scene.add(garden,shadow,dog,ball);\n", "  scene.add(garden,shadow,dog,ball);\n  const festive = decor ? decor.mount(scene,batch) : null;\n")
replace_once(S, "    night.update(clock,selected || nearby,reduced.matches);\n", "    night.update(clock,selected || nearby,reduced.matches);\n    festive?.update(clock,dt,reduced.matches);\n")
replace_once(S, "    dead=true;pause();clearSelection();", "    dead=true;pause();festive?.dispose();clearSelection();")

# 4. The entry loads December decorations alongside the scene.
replace_once("assets/site/garden-entry.js",
             '      const {mountGarden} = await import("./garden-scene.js");\n      live = mountGarden(stage, () => closeGarden("가벼운 지도에서 건물 이름을 눌러 들어가세요."),showNearby);',
             '      const festive = document.documentElement.dataset.season==="christmas" ? import("./garden-christmas.js").catch(() => null) : null;\n'
             '      const [{mountGarden}, decor] = await Promise.all([import("./garden-scene.js"), festive]);\n'
             '      live = mountGarden(stage, () => closeGarden("가벼운 지도에서 건물 이름을 눌러 들어가세요."),showNearby,decor);')

# 5. HTML: hero on the first screen, a compact label over the full-screen garden.
C = "scripts/courtyard_home.py"
replace_once(C, '''<header class="garden-heading"><a class="garden-author" href="about.html">토리아빠의 Joyhouse</a>
<h1 id="garden-title">토리의 별빛 정원</h1><p>커리어 30년, 걸어온 길과 갈 길을 담은 토리아빠의 집</p></header>''',
             '''<header class="garden-heading"><h2 id="garden-title"><span id="garden-label">{escape(season_data()["default"]["gardenLabel"])}</span></h2></header>''')
replace_once(C, "\n\ndef home_footer():", '''

def season_data():
    import json
    from pathlib import Path
    return json.loads((Path(__file__).resolve().parents[1] / "content/season.json").read_text(encoding="utf-8"))

def season_boot(season):
    """Pick the theme before first paint: ?season=<id|none> wins, otherwise the current month."""
    import json
    months = json.dumps({t["id"]: t["months"] for t in season["themes"]}, separators=(",", ":"))
    return ('<script>(()=>{const t=' + months + ',q=new URLSearchParams(location.search).get("season"),'
            'm=new Date().getMonth()+1,s=q&&(q in t||q==="none")?q:Object.keys(t).find(k=>t[k].includes(m));'
            'if(s&&s!=="none")document.documentElement.dataset.season=s})()</script>')

def season_hero(season):
    """First screen. Text is the default theme; season.js swaps in the active theme and draws the art."""
    d = season["default"]
    return f\'\'\'<section class="season-hero" id="season-hero" aria-labelledby="hero-title"><div class="hero-art" aria-hidden="true"></div>
<div class="hero-copy"><p class="hero-eyebrow">{escape(d["eyebrow"])}</p><h1 id="hero-title">{escape(d["title"])}</h1>
<p class="hero-lede">{escape(d["lede"])}</p><div class="hero-actions"><a class="hero-cta" href="#garden-frame"><span>{escape(d["cta"])}</span> <b aria-hidden="true">↓</b></a><a class="hero-secondary" href="{escape(d["secondary"]["href"], quote=True)}">{escape(d["secondary"]["label"])}</a></div></div>
<a class="hero-scroll" href="#garden-frame">아래로 · 3D 정원</a></section>\'\'\'


def home_footer():''')

# 6. Wire the hero, styles, boot script and module into the generated home.
B = "scripts/build_living_lab.py"
replace_once(B, "from courtyard_home import garden_hero, home_footer, home_header, identity_strip, menu_groups",
             "from courtyard_home import garden_hero, home_footer, home_header, identity_strip, menu_groups, season_boot, season_hero")
replace_once(B, '  garden = garden_hero(load("content/courtyard.json"),registry,data) if home else ""',
             '  garden = season_hero(load("content/season.json"))+garden_hero(load("content/courtyard.json"),registry,data) if home else ""')
replace_once(B, '''<link rel="preload" as="image" href="assets/site/courtyard.webp">' if home else ""''',
             '''<link rel="preload" as="image" href="assets/site/courtyard.webp"><link rel="stylesheet" href="assets/site/season.css">'+season_boot(load("content/season.json")) if home else ""''')
replace_once(B, '''<script type="module" src="assets/site/{entry}.js"></script>{''',
             '''<script type="module" src="assets/site/{entry}.js"></script>{'<script type="module" src="assets/site/season.js"></script>' if home else ""}{''')

# 7. Browser test: the garden is now the second screen.
T = "tests/browser_courtyard.py"
replace_once(T, 'base=f"http://127.0.0.1:{server.server_port}/"\n',
             'base=f"http://127.0.0.1:{server.server_port}/"\n'
             'def to_garden(pg):\n    pg.evaluate("document.getElementById(\'garden-frame\').scrollIntoView()")\n    pg.wait_for_timeout(100)\n')
replace_once(T, "        stage=page.locator(\"#garden-stage\")\n", "        to_garden(page)\n        stage=page.locator(\"#garden-stage\")\n")
s = read(T)
for who in ("page", "desktop", "auto"):
    s = s.replace(f"{who}.goto(base)\n", f"{who}.goto(base);to_garden({who})\n")
s = s.replace("page.reload()\n", "page.reload();to_garden(page)\n")
s = s.replace('assert not page.locator("canvas").count()', 'assert not page.locator("#garden-stage canvas").count()  # the hero\'s snow canvas is not WebGL')
write(T, s)

# 8. Update record (content/living-lab.json), added once.
import json
data = json.loads(read("content/living-lab.json"))
if not any(u.get("version") == "2.5" for u in data["updates"]):
    data["updates"].insert(0, {
        "version": "2.5", "date": "2026-12-05", "title": "첫 화면을 다시 설계하고, 12월에는 크리스마스 거리로",
        "items": [
            "첫 화면은 계절 그림과 소개 문구, 아래로 내리면 3D 정원이 한 화면을 가득 채웁니다. 정원을 보는 동안 상단 메뉴는 잠시 비켜섭니다.",
            "12월에는 산타 썰매와 루돌프가 달 앞을 지나고, 큰 트리와 불빛 줄, 눈 내리는 파티 거리가 첫 화면을 채웁니다.",
            "3D 정원에도 눈 덮인 지붕, 트리, 처마 불빛, 하늘을 도는 썰매, 산타 모자를 쓴 토리가 나타납니다. 12월이 지나면 별빛 정원으로 돌아갑니다."
        ],
        "note": "테마는 content/season.json에서 달별로 정합니다. 주소 뒤에 ?season=christmas 또는 ?season=none을 붙여 미리 볼 수 있습니다. 동작 줄이기 환경에서는 눈과 썰매가 멈춘 그림으로 보입니다.",
        "experiment": "spatial-ui"})
    write("content/living-lab.json", json.dumps(data, ensure_ascii=False, indent=2) + "\n")
print("christmas_home: done")

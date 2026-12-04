"""Give each menu's Tori tour its own world, in the home garden's cinematic style.

about = 달맞이 문 (moonlit night)   lab = 별빛 관측소 (starry observatory)
work  = 노을 공방 마을 (sunset workshops)  learn = 물빛 교실 (morning lake)
journal = 단풍 서재 (autumn library)

Data:   content/hub-tours.json gains theme, place and subtitle per hub.
Build:  replaces hub_tour() in build_living_lab.py (heading, caption and controls overlay the scene),
        replaces the tour CSS block in living-lab.css. 3D themes live in assets/site/hub-tour-scene.js.
Idempotent. Run after add_hub_tours.py: python scripts/theme_hub_tours.py && python scripts/build_living_lab.py
"""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]


def read(p): return (ROOT / p).read_text(encoding="utf-8")
def write(p, s): (ROOT / p).write_text(s, encoding="utf-8", newline="\n")


THEMES = {
    "about": {"theme": "moon", "place": "사랑채 달빛 뜰", "accent": "#f2c46d",
              "subtitle": "달빛 아래 토리가 집주인 토리아빠의 이야기로 안내해요."},
    "lab": {"theme": "star", "place": "별빛 관측소", "accent": "#7fe3e0",
            "subtitle": "별이 쏟아지는 관측소에서 AI 실험의 질문과 결과를 만나요."},
    "work": {"theme": "sunset", "place": "노을 공방 마을", "accent": "#ffb36b",
             "subtitle": "노을 진 공방 마을에서 책과 사업, 멘토링의 작업대를 둘러봐요."},
    "learn": {"theme": "water", "place": "물빛 교실", "accent": "#8fdcf0",
              "subtitle": "아침 호수 위 섬 교실을 건너며 따라 할 수 있는 실습을 골라요."},
    "journal": {"theme": "autumn", "place": "단풍 서재", "accent": "#ffc06e",
                "subtitle": "단풍잎이 내리는 서재 정원에서 삶의 기록을 펼쳐요."},
}

BUILDER_FUNC = '''def hub_tour(page):
 """Tori's tour above a hub page, themed like the home garden. Station list works without JavaScript."""
 tours=load("content/hub-tours.json")["hubs"]
 if page not in tours: return ""
 t=tours[page]
 items="".join(f'<li data-color="{escape(s["color"],quote=True)}"><a href="{escape(s["href"],quote=True)}"><b>{escape(s["label"])}</b><span>{escape(s["say"])}</span></a></li>' for s in t["stations"])
 return f\'\'\'<section class="hub-tour" data-theme="{escape(t["theme"],quote=True)}" aria-labelledby="hub-tour-title" data-ground="{escape(t["ground"],quote=True)}" data-accent="{escape(t["accent"],quote=True)}">
<div class="hub-tour-frame"><div class="hub-tour-stage" id="hub-tour-stage"><div class="hub-tour-pins" aria-hidden="true"></div></div>
<header class="hub-tour-heading"><p class="hub-tour-eyebrow">TORI'S TOUR · {escape(t["place"])}</p><h2 id="hub-tour-title">{escape(t["title"])}</h2><p>{escape(t["subtitle"])}</p></header>
<div class="hub-tour-caption" id="hub-tour-caption"><p class="hub-tour-step"></p><h3></h3><p class="hub-tour-say"></p><a class="hub-tour-enter" href="#">들어가기 →</a>
<div class="hub-tour-controls" hidden><button type="button" data-tour="prev" aria-label="이전 장소">‹ 이전</button><button type="button" data-tour="pause" aria-pressed="false">움직임 멈춤</button><button type="button" data-tour="next" aria-label="다음 장소">다음 ›</button></div></div></div>
<ol class="hub-tour-stations">{items}</ol></section>\'\'\'
'''

CSS = """/* Tori's hub tour (scripts/add_hub_tours.py, themed by scripts/theme_hub_tours.py) */
.hub-tour{--tour-accent:#f2c46d;--tour-ink:#fff6e0;--tour-glass:#10243ae6;--tour-sky:linear-gradient(180deg,#10223d,#334f70 45%,#887d99 75%,#405f73);position:relative;width:min(1440px,calc(100vw - 32px));margin:16px 0 22px calc(50% - min(720px,50vw - 16px));font-family:Arial,"Noto Sans KR",sans-serif}
.hub-tour[data-theme=star]{--tour-glass:#0e1636e8;--tour-sky:linear-gradient(180deg,#070b24,#1b1f52 40%,#3d2f6e 72%,#1d3b55)}
.hub-tour[data-theme=sunset]{--tour-glass:#3a1f2ae6;--tour-sky:linear-gradient(180deg,#2c2350,#8a4a6a 38%,#e8875b 68%,#f7c27a 82%,#6d4a5a)}
.hub-tour[data-theme=water]{--tour-glass:#123a4de6;--tour-sky:linear-gradient(180deg,#9fd0e0,#cfe5e6 45%,#f6dcc4 70%,#8fbfcf)}
.hub-tour[data-theme=autumn]{--tour-glass:#36211be8;--tour-sky:linear-gradient(180deg,#3b2540,#8d4b4a 42%,#d8875a 70%,#f0c18a 84%,#5b3b36)}
.hub-tour-frame{position:relative;isolation:isolate;height:clamp(470px,72vh,700px);border-radius:18px;overflow:hidden;background:var(--tour-sky);color:var(--tour-ink);box-shadow:0 18px 50px #10223d33}
.hub-tour-stage{position:absolute;inset:0;z-index:0}
.hub-tour-stage::before{content:"";position:absolute;inset:0;background-image:radial-gradient(1.2px 1.2px at 17% 14%,#fff3d0 94%,transparent),radial-gradient(1px 1px at 72% 28%,#fff1c8 94%,transparent),radial-gradient(1.4px 1.4px at 41% 9%,#cfefff 94%,transparent);background-size:169px 127px,277px 187px,233px 151px;opacity:.75}
.hub-tour[data-theme=water] .hub-tour-stage::before,.hub-tour-stage.is-live::before{display:none}
.hub-tour-stage canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.hub-tour-pins{position:absolute;inset:0;pointer-events:none;z-index:2}
.living-lab .hub-tour-pin{position:absolute;transform:translate(-50%,-100%);pointer-events:auto;white-space:nowrap;background:var(--tour-glass);color:var(--tour-ink);border:1px solid color-mix(in srgb,var(--tour-accent) 70%,transparent);border-radius:18px;padding:4px 11px;font-size:.78rem;font-weight:700;line-height:1.35;box-shadow:0 3px 12px #0c1a2a55;cursor:pointer}
.living-lab .hub-tour-pin::after{content:"";position:absolute;left:calc(50% - 2.5px);bottom:-7px;width:5px;height:5px;border-radius:50%;background:var(--tour-accent);box-shadow:0 0 8px var(--tour-accent)}
.living-lab .hub-tour-pin:hover{background:var(--tour-accent);color:#1b2a33}
.living-lab .hub-tour-pin[data-active],.hub-tour-stage.is-narrow .hub-tour-pin{display:none}
.hub-tour-heading{position:absolute;z-index:3;left:clamp(18px,3.4vw,52px);top:clamp(18px,3.2vw,40px);max-width:min(560px,70%);pointer-events:none;text-shadow:0 2px 14px #0b1626cc}
.hub-tour[data-theme=water] .hub-tour-heading{text-shadow:0 1px 10px #ffffffcc;--tour-ink:#163a48}
.hub-tour[data-theme=water]{--tour-ink:#fff8ea}
.hub-tour-eyebrow{margin:0 0 4px!important;font-size:.74rem;letter-spacing:.16em;font-weight:700;color:var(--tour-accent)}
.hub-tour[data-theme=water] .hub-tour-eyebrow{color:#0f6a80}
.living-lab .hub-tour-heading h2{font:700 clamp(1.7rem,3.4vw,3.1rem)/1.18 var(--field-serif,Georgia,serif);letter-spacing:-.05em;color:var(--tour-ink);margin:0 0 6px}
.hub-tour-heading p:last-child{margin:0!important;font-size:clamp(.86rem,1.1vw,1.02rem);color:var(--tour-ink);opacity:.92}
.hub-tour-caption{display:none;position:absolute;z-index:3;left:clamp(14px,3.4vw,52px);bottom:clamp(14px,3vw,36px);width:min(380px,calc(100% - 28px));padding:14px 18px 12px;border-radius:14px;border:1px solid color-mix(in srgb,var(--tour-accent) 55%,transparent);background:var(--tour-glass);color:#fff6e0;box-shadow:0 10px 28px #0b162a55;backdrop-filter:blur(6px)}
.hub-tour.is-live .hub-tour-caption{display:block}
.hub-tour-step{margin:0!important;font-size:.74rem;letter-spacing:.06em;color:var(--tour-accent)}
.living-lab .hub-tour-caption h3{font:700 1.3rem/1.3 var(--field-serif,Georgia,serif);color:#fff3d6;margin:2px 0 4px}
.hub-tour-say{margin:0 0 6px!important;font-size:.92rem;line-height:1.6;color:#f2ecdf;min-height:3.2em}
.living-lab .hub-tour-enter{display:inline-flex;min-height:40px;align-items:center;padding:0 14px;border-radius:22px;background:var(--tour-accent);color:#1d2a31;font-weight:700;font-size:.88rem;text-decoration:none}
.hub-tour-controls{display:flex;gap:6px;flex-wrap:wrap;margin-top:10px}
.living-lab .hub-tour-controls button{min-height:40px;padding:0 13px;border:1px solid #ffffff55;border-radius:22px;background:#ffffff14;color:#fff6e0;font-size:.82rem;font-weight:600;cursor:pointer}
.living-lab .hub-tour-controls button:hover{background:#ffffff2e}
.living-lab .hub-tour-controls button[aria-pressed=true]{background:var(--tour-accent);color:#1d2a31;border-color:var(--tour-accent)}
.hub-tour :is(a,button):focus-visible{outline:3px solid #fff1c4;outline-offset:2px;box-shadow:0 0 0 6px #0f2236}
.hub-tour-stations{list-style:none;margin:12px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:8px}
.hub-tour-stations a{display:flex;flex-direction:column;height:100%;padding:10px 14px;border:1px solid var(--lab-line,#d7ddd6);border-radius:10px;background:#fff;text-decoration:none}
.hub-tour-stations a b{font-size:.95rem}.hub-tour-stations a span{font-size:.84rem;color:#566765;line-height:1.5}
.hub-tour.is-live .hub-tour-stations{grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr))}
.hub-tour.is-live .hub-tour-stations a span{display:none}
.hub-tour-stations li[data-active] a{border-color:#183033;box-shadow:inset 0 -3px 0 #183033}
@media(max-width:760px){.hub-tour{width:calc(100vw - 20px);margin-left:calc(50% - 50vw + 10px)}.hub-tour-frame{height:clamp(520px,82svh,640px);border-radius:14px}.hub-tour-heading{max-width:calc(100% - 28px)}.hub-tour-caption{left:10px;right:10px;width:auto;bottom:10px;padding:11px 14px 10px}.hub-tour-say{font-size:.86rem;min-height:0}.living-lab .hub-tour-caption h3{font-size:1.1rem}}
"""


def main():
    data = json.loads(read("content/hub-tours.json"))
    for hub, extra in THEMES.items():
        data["hubs"][hub].update(extra)
    data["note"] = "각 메뉴 첫 페이지 상단 3D 투어. theme: moon·star·sunset·water·autumn (hub-tour-scene.js). 문구는 사이트에 공개된 내용만 쓴다."
    write("content/hub-tours.json", json.dumps(data, ensure_ascii=False, indent=2) + "\n")

    path = "scripts/build_living_lab.py"
    s = read(path)
    s2 = re.sub(r"def hub_tour\(page\):\n.*?\n(?=def generate_pages)", lambda m: BUILDER_FUNC + "\n", s, count=1, flags=re.S)
    if "def hub_tour(page):" not in s2: raise SystemExit("hub_tour() not found; run add_hub_tours.py first")
    write(path, s2)

    css = "assets/site/living-lab.css"
    c = read(css)
    start = c.find("/* Tori's hub tour (scripts/add_hub_tours.py")
    if start < 0: raise SystemExit("tour CSS block not found; run add_hub_tours.py first")
    write(css, c[:start].rstrip("\n") + "\n" + CSS)
    # Keep add_hub_tours.py from restoring the old look if it is run again.
    a = read("scripts/add_hub_tours.py")
    if "theme_hub_tours.py" not in a:
        a = a.replace('if __name__ == "__main__":\n    main()', 'if __name__ == "__main__":\n    main()\n    import theme_hub_tours  # themed redesign replaces the first CSS/markup\n    theme_hub_tours.main()')
        a = a.replace('    write("content/hub-tours.json", json.dumps(TOURS, ensure_ascii=False, indent=2) + "\\n")',
                      '    if not (ROOT / "content/hub-tours.json").exists():\n        write("content/hub-tours.json", json.dumps(TOURS, ensure_ascii=False, indent=2) + "\\n")')
        write("scripts/add_hub_tours.py", a)
    print("Themed tours: " + ", ".join(f"{k}={v['theme']}" for k, v in THEMES.items()))


if __name__ == "__main__":
    main()

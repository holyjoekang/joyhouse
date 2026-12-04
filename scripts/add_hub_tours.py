"""Tori-led 3D tour at the top of each menu's first page (about, lab, work, learn, journal).

Data:   content/hub-tours.json (stations and Tori's lines; edit this, not the pages).
Build:  build_living_lab.py renders the tour as accessible HTML (works without JavaScript);
        assets/site/hub-tour.js loads three.js only when the tour is on screen and lets Tori walk.
Idempotent. Run: python scripts/add_hub_tours.py && python scripts/build_living_lab.py
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]


def read(p): return (ROOT / p).read_text(encoding="utf-8")
def write(p, s): (ROOT / p).write_text(s, encoding="utf-8", newline="\n")


def replace_once(path, old, new):
    s = read(path)
    if new in s: return
    if s.count(old) != 1: raise SystemExit(f"{path}: anchor not found exactly once: {old[:70]!r}")
    write(path, s.replace(old, new))


TOURS = {
    "schemaVersion": 1,
    "note": "각 메뉴 첫 페이지 상단 3D 투어. 토리가 정류장을 차례로 돌며 소개한다. 문구는 사이트에 공개된 내용만 쓴다.",
    "hubs": {
        "about": {
            "title": "토리와 함께 집주인 만나기", "ground": "#cfdcc4", "accent": "#086c63",
            "stations": [
                {"href": "about.html#now", "label": "지금 하는 일", "color": "#d98b5f", "say": "아빠가 요즘 집중하는 세 가지예요. 실험을 기록하고, 배움을 나누고, 다음 30년을 준비해요."},
                {"href": "vision.html", "label": "다음 30년", "color": "#6f8fb3", "say": "배움과 세움의 두 막을 지나, 세 번째 30년은 나눔과 맺음이래요. 비전 지도를 보여 드릴게요."},
                {"href": "contact.html", "label": "연락·협업", "color": "#c9a24a", "say": "사업 상담, 멘토링, AI 워크숍 제안은 여기로 보내 주세요. 아빠가 직접 읽고 답해요."},
                {"href": "guide.html", "label": "처음 오신 분께", "color": "#8a9a5b", "say": "처음이라면 이 안내부터! 공개 기록, 연결 도구, 서비스 시안이 어떻게 다른지 알려 줘요."},
                {"href": "about.html#english", "label": "English", "color": "#a0718f", "say": "영어로 된 짧은 소개도 있어요. Hello from Joyhouse!"}
            ]
        },
        "lab": {
            "title": "토리와 함께 실험실 둘러보기", "ground": "#c9d6d8", "accent": "#bc6044",
            "stations": [
                {"href": "experiment.html?id=weekly-ranking", "label": "주간 순위 실험", "color": "#bc6044", "say": "지난주 2위가 이번 주 1위가 되면 어떻게 계산할까요? 100개 상품을 직접 검산한 실험이에요."},
                {"href": "experiment.html?id=living-lab", "label": "홈페이지 제작 실험", "color": "#425a62", "say": "지금 걷고 있는 이 집도 실험이에요. ChatGPT·Claude와 함께 만든 과정을 기록했어요."},
                {"href": "experiment.html?id=evidence-guide", "label": "출처 있는 안내자", "color": "#6f8fb3", "say": "AI가 답할 때 근거를 함께 보여 줄 수 있을까요? 출처를 제시하는 안내자 실험이에요."},
                {"href": "experiment.html?id=mentoring-actions", "label": "멘토링 → 실행", "color": "#8a9a5b", "say": "멘토링에서 나눈 대화를 다음 만남에 확인할 과제로 바꾸는 실험이에요."},
                {"href": "updates.html", "label": "업데이트 기록", "color": "#c9a24a", "say": "무엇을 왜 바꿨는지 버전별로 남겨요. 이 집이 자라는 일기장이에요."}
            ]
        },
        "work": {
            "title": "토리와 함께 작업실 둘러보기", "ground": "#d6d3c0", "accent": "#446e68",
            "stations": [
                {"href": "global-sales-book.html", "label": "AI 플러스 해외영업", "color": "#bc6044", "say": "30년 해외영업 경험을 AI 시대의 방법으로 정리하는 책이에요. 장별 요약을 먼저 읽어 보세요."},
                {"href": "projects.html", "label": "대표 사업", "color": "#446e68", "say": "Keep50+, Keep121, 이음브릿지. 대표 사업의 대상과 문제, 검증 상태를 비교해요."},
                {"href": "mentoring.html", "label": "스타트업 멘토링", "color": "#c9a24a", "say": "창업가와 함께한 멘토링 기록과 방법을 모았어요."},
                {"href": "ideas.html", "label": "사업 아이디어", "color": "#6f8fb3", "say": "36개 사업 아이디어를 9칸 캔버스로 정리했어요. 마음에 드는 테마를 골라 보세요."},
                {"href": "studio.html", "label": "직접 만든 앱", "color": "#a0718f", "say": "아빠가 직접 만든 AI 앱과 도구들이 있는 작업대예요."}
            ]
        },
        "learn": {
            "title": "토리와 함께 교실 둘러보기", "ground": "#c7d9d3", "accent": "#2f7d8c",
            "stations": [
                {"href": "global-sales-book.html", "label": "해외영업 책 실습", "color": "#bc6044", "say": "책의 장마다 내 회사에 바로 써 보는 AI 실습 요청문이 있어요."},
                {"href": "lesson.html?id=my-first-lab", "label": "내 사이트 개선하기", "color": "#2f7d8c", "say": "내 사이트를 AI와 함께 한 단계씩 고쳐 보는 첫 수업이에요."},
                {"href": "lesson.html?id=evidence-first", "label": "근거 있는 AI 요약", "color": "#6f8fb3", "say": "같은 회의 메모를 두 AI에게 요약시키고, 원문으로 확인해 비교해요."},
                {"href": "lesson.html?id=weekly-data", "label": "주간 데이터 비교", "color": "#8a9a5b", "say": "지난주와 이번 주 목록을 비교하는 계산을 직접 따라 해 봐요."},
                {"href": "making.html", "label": "이 집을 지은 방법", "color": "#c9a24a", "say": "Joyhouse를 처음 지은 절차와 구조를 공개했어요. 내 집을 짓는 데 참고하세요."}
            ]
        },
        "journal": {
            "title": "토리와 함께 기록의 방 둘러보기", "ground": "#dccfbf", "accent": "#a17549",
            "stations": [
                {"href": "library.html", "label": "서재", "color": "#a17549", "say": "최근 읽은 책들이 꽂혀 있어요. 독후감도 함께 볼 수 있어요."},
                {"href": "blog.html", "label": "블로그", "color": "#6f8fb3", "say": "2003년부터 써 온 블로그의 최신 글을 모았어요."},
                {"href": "china.html", "label": "중국관", "color": "#bc6044", "say": "베이징 7년과 중국 총경리 6년. 다섯 번의 중국 이야기가 있어요."},
                {"href": "travel.html", "label": "여행", "color": "#2f7d8c", "say": "다녀간 도시들을 지도에서 찾아보세요. 자주 간 곳 순서도 있어요."},
                {"href": "family.html", "label": "가족의 방", "color": "#c9a24a", "say": "고향과 가족, 다음 세대에 남기는 이야기를 모은 방이에요."},
                {"href": "faith.html", "label": "신앙", "color": "#8a9a5b", "say": "말씀 노트와 일과 신앙에 관한 글이 있어요."}
            ]
        }
    }
}

BUILDER_FUNC = '''def hub_tour(page):
 """Tori's tour above a hub page: accessible station list first, 3D added by hub-tour.js."""
 tours=load("content/hub-tours.json")["hubs"]
 if page not in tours: return ""
 t=tours[page]
 items="".join(f'<li data-color="{escape(s["color"],quote=True)}"><a href="{escape(s["href"],quote=True)}"><b>{escape(s["label"])}</b><span>{escape(s["say"])}</span></a></li>' for s in t["stations"])
 return f\'\'\'<section class="hub-tour" aria-labelledby="hub-tour-title" data-ground="{escape(t["ground"],quote=True)}" data-accent="{escape(t["accent"],quote=True)}">
<div class="hub-tour-stage" id="hub-tour-stage"><div class="hub-tour-pins" aria-hidden="true"></div></div>
<div class="hub-tour-panel"><p class="hub-tour-eyebrow">TORI'S TOUR</p><h2 id="hub-tour-title">{escape(t["title"])}</h2>
<div class="hub-tour-caption" id="hub-tour-caption"><p class="hub-tour-step"></p><h3></h3><p class="hub-tour-say"></p><a class="lab-link" href="#">들어가기 →</a></div>
<div class="hub-tour-controls" hidden><button type="button" data-tour="prev">이전</button><button type="button" data-tour="pause" aria-pressed="false">움직임 멈춤</button><button type="button" data-tour="next">다음</button></div>
<ol class="hub-tour-stations">{items}</ol></div></section>\'\'\'

def generate_pages(data,registry):'''


CSS = """/* Tori's hub tour (scripts/add_hub_tours.py) */
.hub-tour{--tour-accent:#086c63;display:grid;grid-template-columns:minmax(0,1.35fr) minmax(300px,1fr);gap:0;max-width:1328px;margin:22px auto 8px;border:1px solid var(--lab-line,#d7ddd6);border-radius:14px;overflow:hidden;background:#fff}
.hub-tour-stage{position:relative;min-height:clamp(280px,40vh,430px);background:radial-gradient(ellipse at 50% 62%,var(--tour-ground,#cfdcc4) 0 34%,#eef1ea 35% 100%);overflow:hidden}
.hub-tour-stage canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.hub-tour-stage:not(.is-live)::after{content:"🐾";position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-size:2.4rem;opacity:.35}
.hub-tour-pins{position:absolute;inset:0;pointer-events:none}
.living-lab .hub-tour-pin{position:absolute;transform:translate(-50%,-100%);pointer-events:auto;border:0;border-radius:999px;padding:3px 10px;background:#fffdf6e8;color:#183033;font-size:.72rem;font-weight:700;line-height:1.4;box-shadow:0 2px 8px #1830332e;cursor:pointer;white-space:nowrap}
.living-lab .hub-tour-pin[data-active],.hub-tour-stage.is-narrow .hub-tour-pin{display:none}
.living-lab .hub-tour-pin[data-active]{background:var(--tour-accent);color:#fff}
.hub-tour-panel{padding:clamp(18px,2.6vw,30px);display:flex;flex-direction:column;gap:10px;background:#fbfaf6}
.hub-tour-eyebrow{margin:0!important;font-size:.72rem;letter-spacing:.16em;font-weight:700;color:var(--tour-accent)}
.hub-tour-panel h2{font-size:clamp(1.2rem,1.8vw,1.55rem)!important}
.hub-tour-caption{display:none;border-left:4px solid var(--tour-accent);background:#fff;padding:12px 16px;border-radius:0 8px 8px 0;min-height:150px}
.hub-tour.is-live .hub-tour-caption{display:block}
.hub-tour-caption h3{font-size:1.15rem!important;margin:0 0 4px!important}
.hub-tour-step{margin:0!important;font-size:.78rem;color:#566765}
.hub-tour-say{margin:0 0 6px!important;color:#2f4744;font-size:.97rem;line-height:1.65}
.hub-tour-controls{display:flex;gap:8px;flex-wrap:wrap}
.hub-tour-controls button{min-height:44px;padding:0 16px;border:1px solid var(--tour-accent);border-radius:6px;background:#fff;color:var(--tour-accent);font-weight:700;cursor:pointer}
.hub-tour-controls button[aria-pressed=true]{background:var(--tour-accent);color:#fff}
.hub-tour-stations{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.hub-tour-stations a{display:flex;flex-direction:column;padding:8px 12px;border:1px solid var(--lab-line,#d7ddd6);border-radius:8px;background:#fff;text-decoration:none}
.hub-tour-stations a span{font-size:.86rem;color:#566765;line-height:1.5}
.hub-tour.is-live .hub-tour-stations{grid-template-columns:repeat(auto-fill,minmax(130px,1fr))}
.hub-tour.is-live .hub-tour-stations a span{display:none}
.hub-tour-stations li[data-active] a{border-color:var(--tour-accent);box-shadow:inset 3px 0 0 var(--tour-accent)}
@media(max-width:900px){.hub-tour{grid-template-columns:1fr;margin-inline:14px}.hub-tour-stage{min-height:260px}.hub-tour-caption{min-height:0}}
@media(prefers-reduced-motion:reduce){.hub-tour-pin{transition:none}}
"""


def main():
    if not (ROOT / "content/hub-tours.json").exists():
        if not (ROOT / "content/hub-tours.json").exists():
        write("content/hub-tours.json", json.dumps(TOURS, ensure_ascii=False, indent=2) + "\n")
    path = "scripts/build_living_lab.py"
    if "def hub_tour(page):" not in read(path):
        replace_once(path, "def generate_pages(data,registry):", BUILDER_FUNC)
    replace_once(path, '''tabindex="-1">{garden}{identity_strip(profile) if home else ""}<div id="lab-app">''',
                 '''tabindex="-1">{garden}{identity_strip(profile) if home else ""}{hub_tour(page)}<div id="lab-app">''')
    replace_once(path, '''<script type="module" src="assets/site/{entry}.js"></script>''',
                 '''<script type="module" src="assets/site/{entry}.js"></script>{'<script type="module" src="assets/site/hub-tour.js"></script>' if page in HUB_TOUR_PAGES else ""}''')
    replace_once(path, 'def read(path): return (ROOT / path).read_text(encoding="utf-8")',
                 'HUB_TOUR_PAGES = {"about","lab","work","learn","journal"}\ndef read(path): return (ROOT / path).read_text(encoding="utf-8")')
    css = "assets/site/living-lab.css"
    s = read(css)
    marker = "/* Tori's hub tour (scripts/add_hub_tours.py) */"
    s = s.split("\n" + marker)[0].rstrip("\n")
    write(css, s + "\n" + CSS)
    print("Hub tours: " + ", ".join(f"{k} {len(v['stations'])}" for k, v in TOURS["hubs"].items()))


if __name__ == "__main__":
    main()
    import theme_hub_tours  # themed redesign replaces the first CSS/markup
    theme_hub_tours.main()
    import theme_hub_tours  # themed redesign replaces the first CSS/markup
    theme_hub_tours.main()

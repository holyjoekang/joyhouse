"""Build Living AI Lab pages, navigation, downloads and discovery from JSON."""
from pathlib import Path
from html import escape
import json
import re
import site_chrome
import build_travel_2026
import build_yearbook
import build_directory
from courtyard_home import specials
from build_lifeon_research import build as build_lifeon_research
from courtyard_home import home_chapters, hub_head, garden_hero, home_footer, home_header, identity_strip, menu_groups, season_boot, season_hero
ROOT = Path(__file__).resolve().parents[1]
BASE = "https://holyjoekang.github.io/joyhouse/"
PAGES = {
 "index.html": ("home", "토리아빠의 별빛 정원 · Joyhouse", "삼성 30년, 베이징·중국 13년. 토리아빠의 서재와 글, 여행, 작업실, 신앙과 가족, 그리고 AI 실험실을 담은 개인 홈페이지입니다."),
 "about.html": ("about", "토리아빠 소개 · Joyhouse", "배움·채움·나눔. 경험에서 질문을 찾고 AI와 함께 답을 만드는 토리아빠의 개인 실험장."),
 "lab.html": ("lab", "AI 실험실 · Joyhouse", "ChatGPT·Claude를 활용한 실험의 문제, 방법, 결과와 다음 질문을 기록합니다."),
 "work.html": ("work", "직접 만든 프로젝트 · Joyhouse", "직접 만든 서비스와 시제품을 체험하고 만드는 과정을 배웁니다."),
 "learn.html": ("learn", "배움과 실습 · Joyhouse", "예제·요청문·확인 기준으로 따라 하는 AI 실습. 작은 문제부터 직접 만들어 보세요."),
 "journal.html": ("journal", "서재와 글 · Joyhouse", "서재의 책과 독후감, 블로그, 좋아하는 그림, 준비 중인 책. 토리아빠가 읽고 쓰며 쌓은 배움."),
 "contact.html": ("contact", "연락·협업 제안 · Joyhouse", "해외·중국 사업 상담, 스타트업 멘토링, AI 워크숍·강연 제안을 토리아빠(Joe Kang)에게 이메일로 보내 주세요."),
 "updates.html": ("updates", "업데이트 기록 · Joyhouse", "Joyhouse의 개선 이유와 변경 내용을 버전별로 기록합니다."),
 "search.html": ("search", "통합 검색 · Joyhouse", "Joyhouse의 페이지, 프로젝트, 실험과 수업을 찾아보세요."),
 "experiment.html": ("experiment", "실험 노트 · Joyhouse", "AI 실험의 질문, 도구, 확인한 결과와 한계를 함께 살펴봅니다."),
 "lesson.html": ("lesson", "AI 실습 · Joyhouse", "예제와 요청문을 활용해 직접 만들고, 단계별 확인 기준으로 검토합니다."),
}
HUB_TOUR_PAGES = {"about","lab","work","learn","journal"}
def read(path): return (ROOT / path).read_text(encoding="utf-8")
def write(path, value):
 p=ROOT/path; p.parent.mkdir(parents=True,exist_ok=True)
 if not p.exists() or read(path)!=value: p.write_text(value,encoding="utf-8",newline="\n")
def load(path): return json.loads(read(path))
def dump(path,data): write(path,json.dumps(data,ensure_ascii=False,indent=2)+"\n")

def json_ld(profile, page):
 """Person + WebSite structured data from content/profile.json (home and about only)."""
 person={"@type":"Person","@id":BASE+"#person","name":profile["name"],"alternateName":profile["alias"],
  "url":BASE+"about.html","description":profile["headline"],"sameAs":profile["sameAs"],"knowsAbout":profile["knowsAbout"],"email":"mailto:"+profile["contact"]["email"]}
 site={"@type":"WebSite","@id":BASE+"#website","name":"Joyhouse","url":BASE,"inLanguage":"ko-KR",
  "publisher":{"@id":BASE+"#person"},"potentialAction":{"@type":"SearchAction","target":BASE+"search.html?q={query}","query-input":"required name=query"}}
 graph=[person,site] if page=="home" else [person,{"@type":"ContactPage" if page=="contact" else "ProfilePage","url":BASE+page+".html","mainEntity":{"@id":BASE+"#person"}}]
 return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False).replace("</","<\\/")+'</script>'

def contact_fallback(profile):
 c=profile["contact"]
 return '<p><a class="lab-button" href="mailto:'+escape(c["email"],quote=True)+'">'+escape(c["email"])+'</a></p>'

def hub_tour(page):
 """Tori's tour above a hub page, themed like the home garden. Station list works without JavaScript."""
 tours=load("content/hub-tours.json")["hubs"]
 if page not in tours: return ""
 t=tours[page]
 items="".join(f'<li data-color="{escape(s["color"],quote=True)}"><a href="{escape(s["href"],quote=True)}"><b>{escape(s["label"])}</b><span>{escape(s["say"])}</span></a></li>' for s in t["stations"])
 return f'''<section class="hub-tour" data-hub="{escape(page,quote=True)}" data-theme="{escape(t["theme"],quote=True)}" aria-labelledby="hub-tour-title" data-ground="{escape(t["ground"],quote=True)}" data-accent="{escape(t["accent"],quote=True)}">
<div class="hub-tour-frame"><div class="hub-tour-stage" id="hub-tour-stage"><div class="hub-tour-pins" aria-hidden="true"></div></div>
<header class="hub-tour-heading"><p class="hub-tour-eyebrow">TORI'S TOUR · {escape(t["place"])}</p><h2 id="hub-tour-title">{escape(t["title"])}</h2><p>{escape(t["subtitle"])}</p></header>
<div class="hub-tour-caption" id="hub-tour-caption"><p class="hub-tour-step"></p><h3></h3><p class="hub-tour-say"></p><a class="hub-tour-enter" href="#">들어가기 →</a>
<div class="hub-tour-controls" hidden><button type="button" data-tour="prev" aria-label="이전 장소">‹ 이전</button><button type="button" data-tour="pause" aria-pressed="false">움직임 멈춤</button><button type="button" data-tour="next" aria-label="다음 장소">다음 ›</button></div></div><a class="hub-tour-scroll" href="#hub-directory">아래로 · 모든 공간</a></div>
<ol class="hub-tour-stations">{items}</ol></section>'''

def generate_pages(data,registry):
 profile=load("content/profile.json")
 links=" ".join('<a href="'+escape(href)+'">'+escape(label)+'</a>' for href,label in registry["navigation"])
 for filename,(page,title,description) in PAGES.items():
  robot='<meta name="robots" content="noindex,follow">' if page=="search" else ""
  home = page == "home"
  if home: title,description=profile["seo"]["homeTitle"],profile["seo"]["homeDescription"]
  ld=json_ld(profile,page) if page in ("home","about","contact") else ""
  css = "front-base" if home else "site"
  entry = "garden-entry" if home else "site"
  garden = season_hero(load("content/season.json"))+garden_hero(load("content/courtyard.json"),registry,data)+home_chapters(registry) if home else ""
  cover_style = '<link rel="stylesheet" href="assets/site/navigation.css"><link rel="stylesheet" href="assets/site/courtyard.css"><link rel="preload" as="image" href="assets/site/courtyard.webp"><link rel="stylesheet" href="assets/site/season.css"><link rel="stylesheet" href="assets/site/weather.css">'+season_boot(load("content/season.json")) if home else ""
  write(filename,f"""<!doctype html>
<!-- Generated by scripts/build_living_lab.py. Content: content/living-lab.json -->
<html lang="ko" class="living-lab-root"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description,quote=True)}">
<meta name="theme-color" content="#f7f5ef"><meta name="color-scheme" content="light"><link rel="icon" href="assets/site/favicon.svg" type="image/svg+xml"><link rel="canonical" href="{BASE}{filename}">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title,quote=True)}">
<meta property="og:description" content="{escape(description,quote=True)}"><meta property="og:url" content="{BASE}{filename}">
<meta property="og:image" content="{BASE}{'assets/site/courtyard.webp' if home else 'assets/photos/garden-pond.webp'}"><meta name="twitter:card" content="summary_large_image">{robot}{ld}
<link rel="stylesheet" href="assets/site/{css}.css"><link rel="stylesheet" href="assets/site/living-lab.css">
<link rel="stylesheet" href="assets/site/fieldnotes.css">{cover_style}{hub_head() if page in HUB_TOUR_PAGES else ""}
<script type="module" src="assets/site/{entry}.js"></script>{'<script type="module" src="assets/site/season.js"></script><script type="module" src="assets/site/home-tours.js"></script>' if home else ""}{'<script type="module" src="assets/site/hub-tour.js"></script>' if page in HUB_TOUR_PAGES else ""}<script type="module" src="assets/site/living-lab.js"></script>
</head><body class="living-lab" data-lab-page="{page}">
{home_header(registry) if home else ""}<main id="main" class="lab-container" tabindex="-1">{garden}{identity_strip(profile) + specials(load("content/season.json"),registry,load("content/yearbook.json")) if home else ""}{hub_tour(page)}<div id="lab-app">
<section class="lab-fallback"><p class="lab-eyebrow">JOE KANG’S LIVING AI LAB</p>
{"" if home else "<h1>"+escape(title.split(" · ")[0])+"</h1>"}
<p>{escape(description)}</p>{contact_fallback(profile) if page=="contact" else ""}
<nav aria-label="콘텐츠 바로가기">{links}</nav></section></div>
<noscript><p>브라우저에서 JavaScript를 켜면 실험과 비교 노트를 이용할 수 있습니다. <a href="downloads/weekly-data.md">주간 순위 실습 자료</a>와 <a href="downloads/workshop-guide.md">워크숍 가이드</a>는 바로 읽을 수 있습니다.</p></noscript>
</main>{home_footer() if home else ""}</body></html>
""")

def generate_navigation(registry):
 s=read("assets/site/site.js")
 nav_html = json.dumps(menu_groups(registry), ensure_ascii=False)
 s=re.sub(r"^const NAV_HTML = .*?;$",lambda match: "const NAV_HTML = "+nav_html+";",s,count=1,flags=re.M)
 groups={p["href"]:p["group"]+".html" for p in registry["pages"]}
 groups.update({p:g+".html" for p,g in registry["groups"].items()})
 s=re.sub(r"const parent = .*?\[here\];","const parent = "+json.dumps(groups,ensure_ascii=False)+"[here];",s,count=1)
 s=s.replace("<small>Toripapa-house</small>","<small>토리아빠의 집</small>").replace("<small>Living AI Lab</small>","<small>토리아빠의 집</small>")
 s=s.replace('<nav class="nav" id="nav" aria-label="주 메뉴">${nav}<a class="btn-3d"', '<nav class="nav" id="nav" aria-label="주 메뉴">${nav}<a class="nav-search" href="search.html" aria-label="Joyhouse 통합 검색">검색</a><a class="btn-3d"')
 footer='''function footer() {
 document.body.insertAdjacentHTML("beforeend", \x60
'''+site_chrome.footer_html()+'''
<dialog class="lightbox" aria-label="작품 크게 보기"><button type="button" class="lightbox-close" aria-label="크게 보기 닫기">닫기</button><img alt=""><p></p></dialog>\x60);
}
'''
 start=s.index("function footer() {"); end=s.index("/* ── 히어로 슬라이드",start)
 write("assets/site/site.js",s[:start]+footer+"\n"+s[end:])
 marker="/* Living AI Lab shared navigation */"
 css=read("assets/site/site.css").split(marker)[0].rstrip()
 write("assets/site/site.css",css+"\n\n"+marker+"""
body{font-size:18px}
.site-header{background:rgba(247,245,239,.96);border-color:#d7ddd6}
.site-header .wrap{max-width:1328px;height:76px}
.site-header .brand{font-family:Georgia,"Noto Serif KR",serif;font-size:1.45rem;color:#183033}
.site-header .brand-mark{width:38px;height:38px}
.brand small{letter-spacing:.12em;font-size:.62rem;color:#526961}
.nav a{border-radius:4px;font-size:.9rem;min-height:44px;display:flex;align-items:center}
.nav a[aria-current=page],.nav a[aria-current=location]{background:#e4ece2;color:#075f56;font-weight:700}
.nav .nav-search{margin-left:16px;border-left:1px solid #c6d1c7;border-radius:0}
.nav .btn-3d{background:#086c63;font-size:.82rem;padding-inline:15px}
.nav .btn-3d:hover{background:#054e47}
.site-header a:focus-visible,.site-footer a:focus-visible{outline:3px solid #b46122;outline-offset:3px}
.site-footer{background:#e9ede4;color:#243e37;border-top:1px solid #d0d9cb;margin-top:0}
.site-footer .wrap{max-width:1328px}.site-footer .brand{color:#183033}
.site-footer p,.site-footer a{color:inherit}
.site-footer .footer-h{color:#183033;font-family:var(--sans);font-size:.9rem;font-weight:600;margin:0 0 14px}
.site-footer .footer-independence{font-size:.75rem;color:#56675e}
.site-footer .bottom{border-color:#c5d0c0;color:#4c6257}
@media(max-width:1080px){.nav{top:76px;background:#f7f5ef}.nav a{justify-content:flex-start}.nav .nav-search{margin-left:0;border-left:0;border-top:1px solid #d2dbcf}.nav .btn-3d{justify-content:center}}
@media(max-width:560px){body{font-size:17px}.site-header .wrap{height:65px;padding-inline:18px}.site-header .brand{font-size:1.25rem}.site-header .brand-mark{width:32px;height:32px}.nav{top:65px}.site-footer .cols{gap:28px}.site-footer .bottom{font-size:.75rem}}
"""+read("assets/site/navigation.css"))

def generate_downloads(data):
 for l in data["lessons"]:
  parts=[f'# {l["title"]}',l["summary"],f'실습 목표 {l["minutes"]}분 · {len(l["steps"])}단계',"교육용 자료입니다. 계정 준비와 숙련도에 따라 실제 소요 시간이 달라집니다.","## 준비물","\n".join("- "+t for t in l["prerequisites"]),"## 교육용 예제",l["sample"]]
  for i,s in enumerate(l["steps"],1):
   parts += [f'## {i}. {s["title"]}',s["text"],"AI에게 전달할 요청문:\n\n~~~text\n"+s["prompt"]+"\n~~~","- [ ] "+s["check"]]
  parts += ["## 기록할 것","사용한 제품·도구·모델(확인 가능한 경우), 날짜, 입력, 결과, 수정, 한계를 남깁니다.",BASE+"lesson.html?id="+l["id"]]
  write("downloads/"+l["id"]+".md","\n\n".join(parts)+"\n")
 write("downloads/experiment-template.md","""# Joyhouse AI 실험 기록 양식

- 제목 / ID / 기록 책임자:
- 문제와 대상 사용자:
- 성공 기준(목표):
- 상태: 준비 중 / 진행 중 / 완료 / 보류
- 사용한 제품·도구 / 확인 가능한 모델:
- 실행 날짜 / 확인 날짜:
- 공개 가능한 입력·예제 / 요청문:
- 실행 단계:
- 결과물 / 실행 환경 / 재현 방법:
- 관측값(미측정은 미측정으로) / 비교 기준:
- 시간·비용(측정 범위 포함):
- 실패와 한계:
- AI별 제안 / 사람의 최종 판단:
- 근거 URL / 코드 커밋:
- 다음 질문 / 연결된 프로젝트·수업:

AI로 제작한 기능인지, 실행 때 AI를 호출하는 기능인지 구분합니다.
비공개 정보는 제거한 뒤 기록합니다. 추정값은 실제 성과로 표시하지 않습니다.
""")
 write("downloads/workshop-guide.md","""# Joyhouse · 90분 AI 실습 워크숍

목표: 자신의 작은 문제 하나를 정의하고, ChatGPT 또는 Claude로 결과물을 만든 뒤 근거와 한계를 점검합니다.
아래 시간은 진행 계획이며 실제 수강생 완주 시간을 측정한 값이 아닙니다.

| 시간 | 활동 | 결과 |
|---|---|---|
| 0–10분 | Joyhouse 개편 사례와 사람·AI의 역할 보기 | 목표와 확인 기준 이해 |
| 10–25분 | 대상 사용자와 문제 정의 | 한 문장 문제 + 성공 기준 |
| 25–50분 | 개인 홈페이지 또는 근거 확인 실습 | 첫 결과물 |
| 50–65분 | 다른 AI 또는 사람과 검토 | 오류·누락·수정 목록 |
| 65–80분 | 수정 및 직접 실행 확인 | 확인한 결과와 미확인 항목 |
| 80–90분 | 결과 공유와 다음 질문 정리 | 실험 기록 1장 |

## 준비

- ChatGPT 또는 Claude 계정과 브라우저
- 공개 가능한 예제만 사용; 계정 준비와 서비스별 한도는 사전 확인
- 온라인 실습: https://holyjoekang.github.io/joyhouse/learn.html
- 연결이 불안하면 같은 폴더의 실습 Markdown 파일을 사용
- 교사는 강의 보기, 인쇄, 단계별 체크 기능을 시연
- 체크는 해당 브라우저에만 저장되며 학생 정보는 서버에 제출되지 않음

## 회고 질문

1. AI에게 무엇을 맡겼고, 무엇을 직접 결정했나요?
2. 사실과 제안, 미확인 내용을 어떻게 구분했나요?
3. 처음 결과를 실제로 시험했을 때 무엇이 달랐나요?
4. 다음 사람이 재현하려면 어떤 기록이 더 필요할까요?
""")

def update_discovery(registry):
 guide=load("content/guide.json")
 guide["intro"]="토리아빠가 30년 일과 삶의 기록을 모아 둔 개인 홈페이지입니다. 소개부터 읽거나 관심 있는 방부터 둘러보세요."
 path={"id":"ai-lab","title":"AI와 만드는 방법을 배우고 싶어요","text":"실험 기록에서 질문과 검증 과정을 읽고, 예제와 요청문으로 직접 만들어 봅니다.","image":"assets/photos/desk-notebook.webp","links":[{"href":"lab.html","label":"AI 실험실"},{"href":"learn.html","label":"따라 하는 실습"},{"href":"updates.html","label":"업데이트 기록"}]}
 guide["paths"]=[path]+[p for p in guide["paths"] if p["id"]!="ai-lab"]
 new=[p for p in registry["pages"] if (p["href"] in PAGES or p["href"] == build_yearbook.PAGE) and p["href"]!="index.html"]
 targets={p["href"] for p in new}
 guide["entries"]=[[p["href"],p["title"],"tools" if p["group"] in ("lab","learn","work","search") else "life","공개 안내",p["summary"],p["summary"]] for p in new]+[e for e in guide["entries"] if e[0] not in targets]
 for e in guide["entries"]:
  if e[0]=="idea.html?id=oiso-daily100": e[4]="10개 쇼핑몰에서 10개씩 고르는 큐레이션 모델과 주간 순위 시제품."
 dump("content/guide.json",guide)
 sm=load("content/sitemap.json"); welcome=next(g for g in sm["groups"] if g["id"]=="welcome")
 welcome["intro"]="토리아빠의 삶과 일, 기록으로 이어지는 입구입니다."
 welcome["pages"]=[{"href":p["href"],"title":p["title"],"description":p["summary"],"art":i%16} for i,p in enumerate(new)]+[p for p in welcome["pages"] if p["href"] not in targets]
 dump("content/sitemap.json",sm)
 s=read("scripts/upgrade_site_discovery.py")
 s=s.replace("'legacy-letter.html'}","'legacy-letter.html', 'experiment.html', 'lesson.html'}")
 if "# Living AI Lab query routes" not in s:
  start=s.index("    xml = ")
  s=s[:start]+'''    # Living AI Lab query routes
    lab_path = ROOT / 'content/living-lab.json'
    if lab_path.exists():
        lab = json.loads(lab_path.read_text(encoding='utf-8'))
        for collection, page in [('experiments', 'experiment'), ('lessons', 'lesson')]:
            for item in lab.get(collection, []):
                urls.append(BASE + page + '.html?id=' + item['id'])
'''+s[start:]
 write("scripts/upgrade_site_discovery.py",s)

def update_making():
 data=load("content/making.json")
 data["intro"]="이 페이지는 Claude Code로 시작한 초기 제작 과정을 보존한 기록입니다. 아래 숫자는 첫 제작 당시의 스냅샷으로 현재 규모나 누적 성과를 뜻하지 않습니다. 지금은 ChatGPT·Claude를 지속적으로 활용하는 Living AI Lab으로 확장하며, 새 실험과 교육 자료는 AI 실험실·배움 메뉴에 쌓습니다."
 for item in data["stats"]:
  if not item["label"].startswith("초기 기록 · "): item["label"]="초기 기록 · "+item["label"]
 for step in data["steps"]:
  if step["title"].startswith("고치기"): step["text"]="변경은 Python 스크립트로 재현합니다. 재실행 결과가 같은지는 검증하며, 운영 중인 콘텐츠와 기존 URL을 보존합니다."
 data["roadmap"]=["Living AI Lab — ChatGPT·Claude 활용 실험과 검증 기록","배움 — 예제·요청문·확인 기준을 포함한 실습","지속 개선 — 사용자 관찰과 기술 검증을 바탕으로 다음 변경 결정"]
 dump("content/making.json",data)

def build_idea_search_index():
    ideas = load("content/ideas.json")["ideas"]
    records = [
        {
            "title": idea["title"],
            "summary": idea["one"],
            "keywords": " ".join([idea["stage"], *idea.get("tags", [])]),
            "category": "idea",
            "href": "idea.html?id=" + idea["id"],
        }
        for idea in ideas
    ]
    portfolio = load("content/keep-portfolio.json")
    services = [s for group in portfolio["groups"] for s in group["services"]]
    records.append({
        "title": portfolio["title"], "summary": portfolio["headline"],
        "keywords": " ".join(["킵시그널 킵엑스퍼트 킵가이드 킵뉴스 킵트렌드 킵홈 킵머니 킵로샤 중국 물류 수출 AI 강의",
                              *(" ".join(s[:3]) for s in services)]),
        "category": "idea", "href": "ideas.html#keep121",
    })
    dump("content/search-ideas.json", records)

def build_keep_section():
    """Keep the portfolio separate from the numbered canvases, including after regeneration."""
    path = "ideas.html"
    page = read(path)
    anchor = '<section class="block" id="ideas">'
    css = '<link rel="stylesheet" href="assets/site/keep-portfolio.css">'
    if css not in page:
        page = page.replace('</head>', css+'\n</head>', 1)
    if 'id="keep121"' not in page:
        assert anchor in page
        page = page.replace(anchor, '<section id="keep121" class="wrap" data-render="keepPortfolio" aria-labelledby="keep-heading"></section>\n'+anchor, 1)
    title = '아이디어 랩 · Keep121과 창업 아이디어 36 — Joyhouse'
    desc = 'KeepSignal 해외영업 실습과 Keep121 관련 서비스 열한 가지의 활용 계획, 창업 노트 36편의 사업 모델과 검증 과제를 살펴봅니다.'
    page = re.sub(r'<title>.*?</title>', '<title>'+title+'</title>', page)
    for key, text in [('name="description"',desc), ('property="og:description"',desc), ('property="og:title"',title)]:
        page = re.sub(r'<meta '+key+r' content="[^"]*">','<meta '+key+' content="'+text+'">',page)
    write(path, page)

def main():
 for filename in ("season.js", "season.css", "home-tours.js", "weather.js", "weather.css", "weather-scene.js"):
  write("assets/site/"+filename, read("scripts/assets/"+filename))
 write("src/world/christmas.js", read("scripts/assets/christmas-village.js"))
 for page in ("travel.html", "faith.html"):
  write(page, re.sub(r'(<link rel="stylesheet" href="assets/site/hub-season.css">)<script>.*?</script>',
                     lambda m: m[1]+season_boot(load("content/season.json")), read(page)))
 data=load("content/living-lab.json"); registry=load("content/site-registry.json")
 assert data["schemaVersion"]==registry["schemaVersion"]==1
 generate_pages(data,registry); generate_navigation(registry); generate_downloads(data)
 update_discovery(registry); update_making()
 build_keep_section()
 build_travel_2026.build(read, write, load, hub_tour, BASE)
 build_yearbook.build(write, load, BASE)
 build_directory.build(registry, data)
 build_idea_search_index()
 build_lifeon_research()
 site_chrome.apply()  # one footer and font set on every page
 print(f"Built {len(PAGES)} pages, shared navigation, {len(data['lessons'])} lessons and discovery data.")
if __name__=="__main__": main()

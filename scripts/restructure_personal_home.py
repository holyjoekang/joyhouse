"""Return Joyhouse to its original direction: 토리아빠's personal homepage first, AI lab last.

Menu (content/site-registry.json): 소개 · 서재와 글 · 여행·중국 · 작업실 · 신앙·가족 · AI 실험실.
Every page the owner made is reachable from one of the six menus. AI pages move under the last menu.
Home body (fieldnotes.js frontPage): career numbers -> every room of the house -> flagship projects ->
career timeline -> latest posts and books -> cities -> AI lab at the very end.
Idempotent; anchors must exist exactly once or the script stops.
Run: python scripts/restructure_personal_home.py && python scripts/build_living_lab.py
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]


def read(p): return (ROOT / p).read_text(encoding="utf-8")
def write(p, s): (ROOT / p).write_text(s, encoding="utf-8", newline="\n")
def load(p): return json.loads(read(p))
def dump(p, d): write(p, json.dumps(d, ensure_ascii=False, indent=2) + "\n")


def replace_once(path, old, new):
    s = read(path)
    if new in s: return
    if s.count(old) != 1: raise SystemExit(f"{path}: anchor not found exactly once: {old[:70]!r}")
    write(path, s.replace(old, new))


NAVIGATION = [["about.html", "소개"], ["journal.html", "서재와 글"], ["travel.html", "여행·중국"],
              ["work.html", "작업실"], ["faith.html", "신앙·가족"], ["lab.html", "AI 실험실"]]

SUBNAV = {
    "about.html": [["vision.html", "다음 30년 비전"], ["gallery.html#career", "커리어 일곱 장면"], ["contact.html", "연락·협업"],
                   ["guide.html", "처음 오신 분께"], ["sitemap.html", "사이트맵"], ["about.html#english", "English introduction"]],
    "journal.html": [["library.html", "나의 서재"], ["blog.html", "블로그"], ["gallery.html", "그랜드 홀 갤러리"],
                     ["global-sales-book.html", "책 준비 · AI 플러스 해외영업"], ["https://holyjoekang.github.io/mybookshelf/app/", "3D 서고 앱"]],
    "travel.html": [["china.html", "중국관"], ["china-bukjunghoe.html", "북정회 포토 에세이"],
                    ["https://holyjoekang.github.io/my-travel-map/", "나의 여행 지도 앱"]],
    "work.html": [["studio.html", "만든 앱과 경력"], ["projects.html", "대표 사업"], ["ideas.html", "사업 아이디어"],
                  ["validation.html", "아이디어 검증 대장"], ["mentoring.html", "스타트업 멘토링"], ["casebook.html", "실행 예시와 템플릿"],
                  ["keep50plus.html", "Keep50+"], ["senior-neighborhood.html", "라이프온 50+"], ["retirement-bridge.htm", "다음의 시간"],
                  ["https://keep121.co.kr/", "Keep121"], ["https://keepmentor.vercel.app/", "KeepMentor"]],
    "faith.html": [["family.html", "가족의 방"], ["legacy.html", "자녀에게 쓰는 편지"]],
    "lab.html": [["learn.html", "배움과 실습"], ["experiment.html?id=weekly-ranking", "주간 순위 실험"],
                 ["experiment.html?id=living-lab", "홈페이지 제작 실험"], ["oiso.html", "OISO 주간 순위"],
                 ["making.html", "이 집을 지은 방법"], ["updates.html", "업데이트 기록"]],
}

MENU_GUIDE = {
    "about.html": {"title": "소개", "lead": "토리아빠 Joe Kang", "text": "삼성 30년, 베이징과 중국에서 13년. 걸어온 길과 세 번째 30년의 비전을 소개합니다.", "image": "assets/photos/desk-notebook.webp"},
    "journal.html": {"title": "서재와 글", "lead": "읽고 쓰며 쌓은 배움", "text": "서재의 책과 독후감, 2003년부터 써 온 블로그, 좋아하는 그림, 준비 중인 책.", "image": "assets/photos/library-hall.webp"},
    "travel.html": {"title": "여행·중국", "lead": "도시와 사람, 중국 13년", "text": "다녀간 도시들의 지도와 베이징·중국에서 일하고 살며 남긴 이야기.", "image": "assets/photos/great-wall.webp"},
    "work.html": {"title": "작업실", "lead": "직접 만든 것과 만들 것", "text": "직접 만든 앱과 대표 사업, 사업 아이디어, 스타트업 멘토링과 자문의 기록.", "image": "assets/photos/coworking.webp"},
    "faith.html": {"title": "신앙·가족", "lead": "다음 세대에게 남기는 것", "text": "말씀과 일터를 잇는 신앙의 기록, 가족과 자녀에게 쓴 편지.", "image": "assets/photos/family-sunset.webp"},
    "lab.html": {"title": "AI 실험실", "lead": "ChatGPT·Claude와 함께", "text": "이 집을 짓고 가꾸며 시험한 AI 실험과, 따라 할 수 있는 AI 실습.", "image": "assets/photos/ai-render.webp"},
}

GROUP_OF = {  # page -> menu (file stem of its first page)
    "index.html": "home", "about.html": "about", "contact.html": "about", "vision.html": "about", "guide.html": "about",
    "sitemap.html": "about", "3d.html": "about", "credits.html": "about", "search.html": "search",
    "journal.html": "journal", "library.html": "journal", "blog.html": "journal", "gallery.html": "journal", "global-sales-book.html": "journal",
    "travel.html": "travel", "china.html": "travel",
    "work.html": "work", "studio.html": "work", "projects.html": "work", "ideas.html": "work", "validation.html": "work",
    "mentoring.html": "work", "casebook.html": "work",
    "faith.html": "faith", "family.html": "faith", "legacy.html": "faith",
    "lab.html": "lab", "learn.html": "lab", "updates.html": "lab", "making.html": "lab",
}
DETAIL_GROUPS = {"faith-post.html": "faith", "faith-series.html": "faith", "legacy-letter.html": "faith", "china-bukjunghoe.html": "travel",
                 "global-sales-chapter.html": "journal", "lesson.html": "lab", "experiment.html": "lab", "oiso.html": "lab", "ieum.html": "work", "simda.html": "work"}


def registry():
    r = load("content/site-registry.json")
    r["navigation"] = NAVIGATION
    learn = r["subnavigation"].get("learn.html")  # the home garden's 물빛 교실 keeps its own lesson list
    learn = [item for item in learn if item[0] != "global-sales-book.html"]  # the book lives under 서재와 글
    r["subnavigation"] = {**SUBNAV, "learn.html": learn}
    for p in r["pages"]:
        if p["href"] in GROUP_OF: p["group"] = GROUP_OF[p["href"]]
        if p["href"] == "index.html": p["title"], p["summary"] = "Joyhouse · 토리아빠의 집", "커리어 30년, 걸어온 길과 갈 길을 담은 토리아빠의 개인 홈페이지"
        if p["href"] == "journal.html": p["title"], p["summary"] = "서재와 글", "서재의 책, 블로그, 그림, 준비 중인 책"
        if p["href"] == "updates.html": p["title"] = "업데이트 기록"
    r["groups"].update(DETAIL_GROUPS)
    r["menuGuide"] = MENU_GUIDE
    dump("content/site-registry.json", r)


def lab_data():
    d = load("content/living-lab.json")
    if not any(room["href"] == "global-sales-book.html" for room in d["rooms"]):
        d["rooms"].insert(3, {"href": "global-sales-book.html", "title": "책 준비 · AI 플러스 해외영업",
                              "summary": "30년 해외영업 경험을 정리하는 책의 장별 요약.", "image": "assets/photos/desk-notebook.webp"})
    d["journalShelves"] = [
        {"title": "읽고 쓰며 남긴 기록", "id": "reading", "rooms": ["library.html", "blog.html", "gallery.html", "global-sales-book.html"]},
    ]
    d["front"]["homeIntro"] = {
        "eyebrow": "JOYHOUSE · 토리아빠의 집",
        "title": "커리어 30년, 걸어온 길과 갈 길을 담다",
        "text": "1996년 첫 해외 출장부터 베이징 주재, 그리고 세 번째 30년의 준비까지. 읽고, 여행하고, 일하고, 믿고, 가족과 나눈 기록이 방마다 모여 있습니다.",
    }
    dump("content/living-lab.json", d)


def profile():
    p = load("content/profile.json")
    p["seo"]["homeTitle"] = "Joyhouse · 토리아빠 Joe Kang의 집 | 커리어 30년, 걸어온 길과 갈 길"
    p["seo"]["homeDescription"] = "삼성 30년, 베이징·중국 13년. 토리아빠(Joe Kang)의 서재와 글, 여행, 작업실, 신앙과 가족, 그리고 AI 실험실이 이어지는 개인 홈페이지."
    p["headline"] = "삼성 30년, 베이징·중국 13년의 현장 경험을 읽고 쓰고 나누며, 다음 세대를 위한 다리를 놓습니다."
    p["role"] = "경험으로 다리를 놓는 사람"
    dump("content/profile.json", p)


def builder():
    b = "scripts/build_living_lab.py"
    replace_once(b, ' "journal.html": ("journal", "삶의 기록 · Joyhouse", "책과 글, 여행, 중국 생활, 신앙과 가족의 기록이 모인 토리아빠의 집."),',
                 ' "journal.html": ("journal", "서재와 글 · Joyhouse", "서재의 책과 독후감, 블로그, 좋아하는 그림, 준비 중인 책. 토리아빠가 읽고 쓰며 쌓은 배움."),')
    replace_once(b, ' s=s.replace("<small>Toripapa-house</small>","<small>Living AI Lab</small>")',
                 ' s=s.replace("<small>Toripapa-house</small>","<small>토리아빠의 집</small>").replace("<small>Living AI Lab</small>","<small>토리아빠의 집</small>")')
    replace_once(b, '<div><a class="brand" href="index.html">${MARK}<span>Joyhouse<small>Living AI Lab</small></span></a>\n<p>ChatGPT·Claude와 함께 삶과 일을 업그레이드하는 토리아빠의 개인 AI 실험장.<br>배움 · 채움 · 나눔</p>',
                 '<div><a class="brand" href="index.html">${MARK}<span>Joyhouse<small>토리아빠의 집</small></span></a>\n<p>커리어 30년, 걸어온 길과 갈 길을 담은 토리아빠의 개인 홈페이지.<br>배움 · 채움 · 나눔</p>')
    replace_once(b, '''<div><h2 class="footer-h">만들고 배우기</h2><ul><li><a href="lab.html">AI 실험실</a></li><li><a href="work.html">프로젝트</a></li>
<li><a href="learn.html">실습과 교육</a></li><li><a href="updates.html">변화의 기록</a></li><li><a href="making.html">이 집의 시작</a></li></ul></div>''',
                 '''<div><h2 class="footer-h">토리아빠의 집</h2><ul><li><a href="about.html">소개</a></li><li><a href="journal.html">서재와 글</a></li><li><a href="travel.html">여행·중국</a></li>
<li><a href="work.html">작업실</a></li><li><a href="faith.html">신앙·가족</a></li><li><a href="lab.html">AI 실험실</a></li></ul></div>''')
    replace_once(b, '''<li><a href="studio.html">기존 작업실</a></li><li><a href="ideas.html">사업 아이디어</a></li><li><a href="vision.html">다음 30년</a></li></ul></div>''',
                 '''<li><a href="vision.html">다음 30년 비전</a></li><li><a href="gallery.html#career">커리어 일곱 장면</a></li></ul></div>''')
    c = "scripts/courtyard_home.py"
    replace_once(c, 'Joyhouse<small>Living AI Lab</small></a>', 'Joyhouse<small>토리아빠의 집</small></a>')
    replace_once(c, '<h1 id="garden-title">토리의 별빛 정원</h1><p>ChatGPT·Claude와 함께 만드는 나의 AI 실험장</p>',
                 '<h1 id="garden-title">토리의 별빛 정원</h1><p>커리어 30년, 걸어온 길과 갈 길을 담은 토리아빠의 집</p>')
    replace_once(c, '        primary = [(hub, nav[hub] + " 전체 보기"), *registry["subnavigation"][hub]]',
                 '        primary = [(hub, nav.get(hub, {"learn.html": "배움"}.get(hub, hub)) + " 전체 보기"), *registry["subnavigation"][hub]]')
    replace_once(c, '''        used = set(url for url,_ in primary)''', '''        primary = list(dict(reversed(primary)).items())[::-1]  # one link per address, first label wins
        used = set(url for url,_ in primary)''')
    replace_once(c, '''<p>토리아빠(<span lang="en">Joe Kang</span>)의 경험과 AI 실험 플랫폼 · ''', '''<p>토리아빠(<span lang="en">Joe Kang</span>)의 개인 홈페이지 · ''')
    replace_once(c, '''<nav aria-label="추가 안내"><a href="contact.html">연락·협업</a><a href="updates.html">변경 기록</a>''',
                 '''<nav aria-label="추가 안내"><a href="about.html">소개</a><a href="contact.html">연락·협업</a><a href="updates.html">변경 기록</a>''')
    replace_once("scripts/build_living_lab.py", ''' "lab.html": ("lab", "AI 실험실 · Joyhouse",''', ''' "lab.html": ("lab", "AI 실험실 · Joyhouse",''')


HOME_JS_OLD = '''function home() {
  root.innerHTML = frontPage(data, roomCard);
}'''
HOME_JS_NEW = '''async function home() {
  // Personal numbers and lists come from the daily-synced data; a missing file only hides its section.
  const optional = path => getJSON(path).catch(() => null);
  const [timeline, cities, books, posts] = await Promise.all(["data/timeline.json","data/cities.json","data/books_top20.json","data/blog_latest.json"].map(optional));
  root.innerHTML = frontPage(data, roomCard, {registry, timeline, cities, books, posts});
}'''

FRONT_OLD_HEAD = "export function frontPage(data, roomCard) {"
FRONT_NEW = r'''function personalSections(data, extra) {
  const intro = data.front.homeIntro || {};
  const {registry, timeline, cities, books, posts} = extra || {};
  const count = (value, unit, label) => value ? `<div><b>${esc(value)}<small>${esc(unit)}</small></b><span>${esc(label)}</span></div>` : "";
  const stats = `<div class="home-stats">${count(30, "년", "1996년 첫 출장부터")}${count(cities?.cities?.length, "곳", "다녀간 도시")}${count(books?.total, "권", "서재에 꽂힌 책")}${count(timeline?.eras?.length, "시기", "커리어의 장면")}</div>`;
  const guide = registry?.menuGuide || {};
  const sub = registry?.subnavigation || {};
  const rooms = (registry?.navigation || []).map(([href, label]) => {
    const g = guide[href] || {title: label};
    const children = (sub[href] || []).map(([url, name]) => {
      const external = /^https?:/.test(url);
      return `<li><a href="${esc(safeHref(url))}"${external ? ' target="_blank" rel="noopener noreferrer"' : ""}>${esc(name)}${external ? " ↗" : ""}</a></li>`;
    }).join("");
    return `<article class="home-room${href === "lab.html" ? " is-lab" : ""}"><a class="home-room-cover" href="${esc(href)}">${g.image ? `<img src="${esc(g.image)}" alt="" width="480" height="300" loading="lazy">` : ""}<span>${esc(g.lead || "")}</span></a>
      <div><h3><a href="${esc(href)}">${esc(g.title || label)}</a></h3><p>${esc(g.text || "")}</p><ul>${children}</ul></div></article>`;
  }).join("");
  const eras = (timeline?.eras || []).map(e => `<li><span>${esc(e.start.slice(0, 4))}${e.end ? "–" + esc(e.end.slice(0, 4)) : " –"}</span><b>${esc(e.name)}</b><small>${esc(e.role)}</small></li>`).join("");
  const recentPosts = (posts?.posts || []).slice(0, 4).map(p => `<li><a href="${esc(safeHref(p.url))}" target="_blank" rel="noopener noreferrer"><small>${esc(p.category || "블로그")}</small>${esc(p.title)}</a></li>`).join("");
  const recentBooks = (books?.books || []).slice(0, 4).map(b => `<li><a href="${esc(safeHref(b.url))}" target="_blank" rel="noopener noreferrer"><small>${esc(b.read || "")}</small>${esc(b.title)}</a></li>`).join("");
  const topCities = [...(cities?.cities || [])].sort((a, b) => (b.visits || 0) - (a.visits || 0)).slice(0, 8)
    .map(c => `<li><b>${esc(c.name)}</b><span>${esc(c.country || "")} · ${esc(c.visits)}번</span></li>`).join("");
  return `<section class="field-section home-intro" aria-labelledby="home-intro-title"><p class="field-kicker">${esc(intro.eyebrow || "")}</p>
      <h2 id="home-intro-title">${esc(intro.title || "")}</h2><p class="home-intro-text">${esc(intro.text || "")}</p>${stats}</section>
    <section class="field-section" id="house">${chapter("Joyhouse의 방들", "sitemap.html", "전체 지도")}
      <p class="field-featured-intro">토리아빠가 만든 모든 방입니다. 방 이름을 누르면 첫 페이지로, 아래 목록을 누르면 바로 그 방으로 갑니다.</p>
      <div class="home-rooms">${rooms}</div></section>
    ${featuredProjects(data)}
    ${eras ? `<section class="field-section" id="career">${chapter("커리어 30년의 일곱 장면", "gallery.html#career", "커리어 갤러리")}<ol class="home-timeline">${eras}</ol></section>` : ""}
    ${recentPosts || recentBooks ? `<section class="field-section home-two">${recentPosts ? `<div>${chapter("최근에 쓴 글", "blog.html", "블로그")}<ul class="home-list">${recentPosts}</ul></div>` : ""}${recentBooks ? `<div>${chapter("최근에 읽은 책", "library.html", "나의 서재")}<ul class="home-list">${recentBooks}</ul></div>` : ""}</section>` : ""}
    ${topCities ? `<section class="field-section">${chapter("자주 다녀간 도시", "travel.html", "여행 지도")}<ul class="home-cities">${topCities}</ul></section>` : ""}`;
}

export function frontPage(data, roomCard, extra) {'''


def renderer():
    js = "assets/site/living-lab.js"
    if "async function home()" not in read(js): replace_once(js, HOME_JS_OLD, HOME_JS_NEW)
    f = "assets/site/fieldnotes.js"
    s = read(f)
    if "function personalSections" not in s:
        if s.count(FRONT_OLD_HEAD) != 1: raise SystemExit("fieldnotes.js: frontPage anchor drifted")
        s = s.replace(FRONT_OLD_HEAD, FRONT_NEW)
        old = "  return `${featuredProjects(data)}\n    <section class=\"field-feature\" id=\"projects\"><div class=\"field-feature-copy\"><p class=\"field-kicker\">실험 노트 · OISO</p>"
        new = "  return `${personalSections(data, extra)}\n    <section class=\"field-section home-lab-banner\" id=\"ai-lab\"><p class=\"field-kicker\">맨 끝 방 · AI 실험실</p><h2>ChatGPT·Claude와 함께 이 집을 짓고 시험한 기록</h2><p>개인 홈페이지를 가꾸며 해 본 AI 실험과, 누구나 따라 할 수 있는 AI 실습을 모았습니다.</p><a class=\"lab-link\" href=\"lab.html\">AI 실험실 전체 →</a></section>\n    <section class=\"field-feature\" id=\"projects\"><div class=\"field-feature-copy\"><p class=\"field-kicker\">실험 노트 · OISO</p>"
        if s.count(old) != 1: raise SystemExit("fieldnotes.js: return anchor drifted")
        s = s.replace(old, new)
        # The old 'records' block repeated rooms that the new room directory already shows.
        rec_start = s.find('    <section class="field-section" id="house">${chapter("토리아빠의 기록"')
        if rec_start >= 0:
            rec_end = s.index("</section>", rec_start) + len("</section>")
            s = s[:rec_start] + s[rec_end:].lstrip("\n")
        write(f, s)
    css = "assets/site/fieldnotes.css"
    c = read(css)
    marker = "/* personal home sections (scripts/restructure_personal_home.py) */"
    c = c.split("\n" + marker)[0].rstrip("\n")
    write(css, c + "\n" + marker + """
.home-intro{padding-top:clamp(30px,4vw,54px)}
.home-intro h2{font:700 clamp(1.7rem,3vw,2.6rem)/1.3 var(--field-serif);letter-spacing:-.05em;margin:.2em 0 .4em}
.home-intro-text{max-width:46em;color:var(--lab-muted);font-size:1.02rem}
.home-stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;margin-top:22px;border-block:1px solid var(--lab-line)}
.home-stats>div{padding:18px 10px;text-align:center;border-right:1px solid var(--lab-line)}.home-stats>div:last-child{border-right:0}
.home-stats b{display:block;font:700 clamp(1.9rem,3.4vw,2.8rem)/1.1 var(--field-serif);color:#183033}.home-stats small{font-size:.45em;margin-left:2px}
.home-stats span{font-size:.86rem;color:var(--lab-muted)}
.home-rooms{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:22px}
.home-room{border:1px solid var(--lab-line);border-radius:12px;overflow:hidden;background:#fff;display:flex;flex-direction:column}
.home-room-cover{position:relative;display:block;aspect-ratio:16/9;overflow:hidden}
.home-room-cover img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .4s}
.home-room-cover:hover img{transform:scale(1.04)}
.home-room-cover span{position:absolute;left:12px;bottom:10px;background:#102438d9;color:#fff3d6;padding:3px 10px;border-radius:14px;font-size:.78rem;font-weight:700}
.home-room>div{padding:16px 18px 18px}
.home-room h3{margin:0 0 6px}.home-room h3 a{text-decoration:none}
.home-room p{font-size:.93rem;color:var(--lab-muted);margin:0 0 10px}
.home-room ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.home-room li a{display:inline-flex;min-height:34px;align-items:center;padding:2px 10px;border:1px solid var(--lab-line);border-radius:16px;font-size:.84rem;text-decoration:none;background:#fbfaf6}
.home-room li a:hover{border-color:#086c63;color:#086c63}
.home-room.is-lab{background:#f1f4f6;border-style:dashed}
.home-timeline{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,160px),1fr));gap:0;border-top:2px solid #b08d57}
.home-timeline li{padding:14px 12px 10px;border-right:1px solid var(--lab-line);position:relative}
.home-timeline li::before{content:"";position:absolute;top:-7px;left:12px;width:12px;height:12px;border-radius:50%;background:#f7f5ef;border:2px solid #7d5f2e}
.home-timeline span{display:block;font-size:.8rem;color:#7d5f2e;font-weight:700}.home-timeline b{display:block;font-size:1.02rem}.home-timeline small{display:block;font-size:.82rem;color:var(--lab-muted);line-height:1.45}
.home-two{display:grid;grid-template-columns:1fr 1fr;gap:clamp(20px,4vw,56px)}
.home-list{list-style:none;margin:0;padding:0}.home-list li{border-bottom:1px solid var(--lab-line)}
.home-list a{display:block;padding:12px 0;text-decoration:none;line-height:1.5}.home-list a:hover{color:#086c63}
.home-list small{display:block;font-size:.78rem;color:#7d5f2e}
.home-cities{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));gap:10px}
.home-cities li{padding:12px 14px;border:1px solid var(--lab-line);border-radius:10px;background:#fff}.home-cities b{display:block}.home-cities span{font-size:.82rem;color:var(--lab-muted)}
.home-lab-banner{margin-top:clamp(36px,5vw,70px);padding:clamp(22px,3vw,34px);border-radius:14px;background:linear-gradient(135deg,#0e1636,#2b2f63);color:#eef2ff}
.home-lab-banner h2{color:#fff;margin:.2em 0}.home-lab-banner p{color:#d6dcf5}.home-lab-banner .field-kicker{color:#9ff4ff}.home-lab-banner .lab-link{color:#9ff4ff!important}
@media(max-width:760px){.home-stats{grid-template-columns:repeat(2,1fr)}.home-stats>div:nth-child(2){border-right:0}.home-two{grid-template-columns:1fr}}
""")


def tours():
    t = load("content/hub-tours.json")
    j = t["hubs"]["journal"]
    j["title"] = "토리와 함께 서재와 글 둘러보기"
    j["subtitle"] = "단풍잎이 내리는 서재 정원에서 책과 글, 그림을 펼쳐요."
    j["stations"] = [
        {"href": "library.html", "label": "나의 서재", "color": "#a17549", "say": "최근 읽은 책들이 꽂혀 있어요. 독후감도 함께 볼 수 있어요."},
        {"href": "blog.html", "label": "블로그", "color": "#6f8fb3", "say": "2003년부터 써 온 블로그의 최신 글을 모았어요."},
        {"href": "gallery.html", "label": "그랜드 홀", "color": "#bc6044", "say": "아빠가 좋아하는 그림과 커리어의 일곱 장면이 걸린 갤러리예요."},
        {"href": "global-sales-book.html", "label": "책 준비", "color": "#c9a24a", "say": "30년 해외영업 경험을 AI 시대의 방법으로 정리하는 책을 준비하고 있어요."},
        {"href": "travel.html", "label": "여행·중국", "color": "#2f7d8c", "say": "다녀간 도시와 중국 이야기는 여행·중국 메뉴에 있어요."},
        {"href": "faith.html", "label": "신앙·가족", "color": "#8a9a5b", "say": "말씀 노트와 가족에게 쓴 편지는 신앙·가족 메뉴에 있어요."},
    ]
    w = t["hubs"]["work"]
    w["title"] = "토리와 함께 작업실 둘러보기"
    dump("content/hub-tours.json", t)


def tests_and_rules():
    replace_once("tests/check_living_lab.py", 'assert len(reg["navigation"])==5',
                 'assert len(reg["navigation"])==6 and reg["navigation"][-1][0]=="lab.html", "six menus, AI lab last"')
    t = "tests/browser_living_lab.py"
    replace_once(t, '   expect(page.locator("#nav details")).to_have_count(5)', '   expect(page.locator("#nav details")).to_have_count(6)')
    replace_once(t, '''   page.locator("#nav summary",has_text="기록").click()
   expect(page.locator("#nav").get_by_role("link",name="서재",exact=True)).to_be_visible()''',
                 '''   page.locator("#nav summary",has_text="서재와 글").click()
   expect(page.locator("#nav").get_by_role("link",name="나의 서재",exact=True)).to_be_visible()''')
    replace_once(t, '''  groups.nth(2).locator("summary").hover()
  expect(groups.nth(2)).to_have_attribute("open","")
  expect(groups.nth(0)).not_to_have_attribute("open","")
  groups.nth(2).get_by_role("link",name="사업 아이디어").click()''', '''  groups.nth(3).locator("summary").hover()
  expect(groups.nth(3)).to_have_attribute("open","")
  expect(groups.nth(0)).not_to_have_attribute("open","")
  groups.nth(3).get_by_role("link",name="사업 아이디어").click()''')
    replace_once("AGENTS.md", "- Keep the five top-level destinations in content/site-registry.json.",
                 "- Keep the six top-level menus in content/site-registry.json (personal homepage first; AI 실험실 stays last).")


GARDEN_ROOMS_OLD = """ROOMS = {
    "welcome": ("about", "소개 · 달맞이 문", "달 모양 문에서 집주인 토리아빠를 만나요. 지금 하는 일과 앞으로의 30년을 소개합니다."),
    "lab": ("lab", "AI 실험실", "ChatGPT·Claude로 만든 실험의 질문과 결과를 읽고, 제작 과정을 살펴보세요."),
    "work": ("work", "프로젝트 · 작업실", "여행 지도에서 지난 여정을 되짚고, 나의 서재에서 책과 독후감을 만나 보세요."),
    "learn": ("learn", "배움 · 물빛 교실", "물 위에 펼친 책에서 수업을 골라요. 같은 요청으로 두 AI의 답을 비교해 보세요."),
    "library": ("journal", "기록 · 서재", "책장에서 글 한 편을 골라요. 중국에서의 생활, 읽은 책, 가족에게 쓴 편지가 기다립니다."),
}"""
GARDEN_ROOMS_NEW = """ROOMS = {  # personal rooms first, the two AI rooms last
    "welcome": ("about", "소개 · 달맞이 문", "달 모양 문에서 집주인 토리아빠를 만나요. 커리어 30년과 앞으로의 30년을 소개합니다."),
    "library": ("journal", "서재와 글 · 여행·중국 · 신앙·가족", "책장에서 글 한 편을 골라요. 읽은 책과 블로그, 다녀간 도시와 중국 이야기, 가족에게 쓴 편지가 기다립니다."),
    "work": ("work", "작업실", "직접 만든 앱과 대표 사업, 사업 아이디어와 멘토링 기록을 둘러보세요."),
    "lab": ("lab", "AI 실험실", "ChatGPT·Claude로 이 집을 짓고 시험한 실험의 질문과 결과를 읽어 보세요."),
    "learn": ("learn", "AI 배움 · 물빛 교실", "물 위에 펼친 책에서 수업을 골라요. 같은 요청으로 두 AI의 답을 비교해 보세요."),
}
ALSO = {"journal": ("travel", "faith")}  # the library room also opens the travel and faith menus"""


def garden():
    c = "scripts/courtyard_home.py"
    replace_once(c, GARDEN_ROOMS_OLD, GARDEN_ROOMS_NEW)
    replace_once(c, '''        extra = [(p["href"],p["title"]) for p in registry["pages"] if p["group"] == group]
''', '''        extra = [(p["href"],p["title"]) for p in registry["pages"] if p["group"] == group]
        for other_group in ALSO.get(group, ()):
            other_hub = other_group + ".html"
            primary += [(other_hub, nav[other_hub]), *registry["subnavigation"].get(other_hub, [])]
            extra += [(p["href"],p["title"]) for p in registry["pages"] if p["group"] == other_group]
''')


def main():
    registry(); lab_data(); profile(); builder(); renderer(); tours(); garden(); tests_and_rules()
    print("Personal homepage structure: " + " · ".join(label for _, label in NAVIGATION))


if __name__ == "__main__":
    main()

"""HTML-first home. Destination links work while the optional WebGL code downloads."""
from html import escape

def lang_attr(label):
    """Mark English-only link text so screen readers switch pronunciation (WCAG 3.1.2)."""
    return ' lang="en"' if label.isascii() and any(c.isalpha() for c in label) and " " in label else ""

def identity_strip(profile):
    """Who/what in five seconds: name, role, verified proof and next steps, visible without JavaScript."""
    proof = "".join(f"<li>{escape(p)}</li>" for p in profile["proof"])
    actions = "".join(f'<a class="identity-action{" primary" if a.get("primary") else ""}" href="{escape(a["href"],quote=True)}">{escape(a["label"])}</a>' for a in profile["actions"])
    return f'''<section class="identity-strip" aria-labelledby="identity-title"><div class="identity-inner">
<div class="identity-copy"><p class="identity-name">{escape(profile["alias"])} · <span lang="en">{escape(profile["name"])}</span></p>
<h2 id="identity-title">{escape(profile["role"])}</h2><p>{escape(profile["headline"])}</p></div>
<ul class="identity-proof" aria-label="확인된 경력">{proof}</ul>
<nav class="identity-actions" aria-label="다음 단계">{actions}</nav></div></section>'''

def menu_groups(registry):
    groups = []
    for href, label in registry["navigation"]:
        children = [(href, label + " 전체 보기"), *registry["subnavigation"][href]]
        links = "".join(f'<a href="{escape(url)}"{lang_attr(title)}>{escape(title)}</a>' for url, title in children)
        groups.append(f'<details class="nav-group" name="joyhouse-menu" data-parent="{escape(href)}"><summary>{escape(label)}</summary><div class="nav-children">{links}</div></details>')
    return "".join(groups)

def home_header(registry):
    items=menu_groups(registry)
    return f'''<a class="skip" href="#main">본문으로</a>
<header class="site-header"><div class="wrap"><a class="brand" href="index.html">Joyhouse<small>토리아빠의 집</small></a>
<button hidden type="button" class="menu-toggle" aria-expanded="false" aria-controls="nav">메뉴</button>
<nav class="nav" id="nav" aria-label="주 메뉴">{items}<a class="nav-search" href="search.html">검색</a><a class="btn-3d" href="3d.html">3D 투어</a></nav></div></header>'''

ROOMS = {  # menu order: the person's rooms first, the AI pavilion last
    "about": ("about", "소개 · 사랑채", "정원 한가운데 사랑채에서 집주인 토리아빠를 만나요. 커리어 30년과 앞으로의 30년을 소개합니다."),
    "library": ("journal", "서재와 글 · 신앙·가족", "책장에서 글 한 편을 골라요. 읽은 책과 블로그, 말씀 노트, 가족에게 쓴 편지가 기다립니다."),
    "travel": ("travel", "여행·중국 · 달맞이 문", "달 모양 문을 나서면 1996년부터 다녀간 도시와 베이징·중국 13년의 이야기가 펼쳐집니다."),
    "work": ("work", "작업실", "직접 만든 앱과 대표 사업, 사업 아이디어와 멘토링 기록을 둘러보세요."),
    "lab": ("lab", "AI 실험실 · 물빛 정자", "물 위 작은 정자에서 ChatGPT·Claude로 이 집을 짓고 시험한 실험과 따라 하는 AI 실습을 만나요."),
}
ALSO = {"journal": ("faith",), "lab": ("learn",)}  # rooms that also open a second menu

def room_guide(stops, registry, data):
    """Use the shared navigation registry so a new submenu also appears in the garden."""
    assert {s["id"] for s in stops} == set(ROOMS)
    nav = dict(registry["navigation"])
    result = []
    shown = set()  # addresses already listed in an earlier room
    for room_id, (group, title, description) in ROOMS.items():
        hub = group + ".html"
        primary = [(hub, nav.get(hub, {"learn.html": "배움"}.get(hub, hub)) + " 전체 보기"), *registry["subnavigation"][hub]]
        extra = [(p["href"],p["title"]) for p in registry["pages"] if p["group"] == group]
        for other_group in ALSO.get(group, ()):
            other_hub = other_group + ".html"
            primary += [(other_hub, nav.get(other_hub, "배움과 실습")), *registry["subnavigation"].get(other_hub, [])]
            extra += [(p["href"],p["title"]) for p in registry["pages"] if p["group"] == other_group]
        if group == "lab":
            extra.extend(("experiment.html?id="+e["id"], e["title"]) for e in data["experiments"])
        if group == "work":
            direct_ids = {pick["id"] for pick in data["front"]["picks"] if pick.get("openLabel")}
            direct_links = [(p["href"],p["title"]) for p in data["projects"] if p["id"] in direct_ids]
            primary[1:1] = direct_links
            extra.extend((p["href"],p["title"]) for p in data["projects"] if p["href"]!="index.html" and p.get("showInGarden", True))
        if group == "lab":
            extra.extend(("lesson.html?id="+l["id"],l["title"]) for l in data["lessons"])
        if group == "about":
            extra.append(("search.html","통합 검색"))
        def links(items):
            return "".join(f'<a href="{escape(url,quote=True)}"{lang_attr(label)}>{escape(label)}<span aria-hidden="true"> ↗</span></a>' if url.startswith("https://") else f'<a href="{escape(url,quote=True)}"{lang_attr(label)}>{escape(label)}</a>' for url,label in items)
        primary = list(dict(reversed(primary)).items())[::-1]  # one link per address, first label wins
        used = set(url for url,_ in primary) | shown
        more = []
        for url,label in extra:
            if url not in used:
                more.append((url,label))
                used.add(url)
        shown.update(used)
        other = f'<details class="garden-more"><summary>더 둘러보기</summary><div>{links(more)}</div></details>' if more else ""
        opened = " open" if room_id=="about" else ""
        result.append(f'''<details class="garden-room" id="room-{room_id}" name="garden-rooms" data-id="{room_id}"{opened}>
<summary><i aria-hidden="true"></i>{escape(title)}</summary><div class="room-content"><p>{escape(description)}</p>
<nav aria-label="{escape(title)} 세부 메뉴">{links(primary)}{other}</nav></div></details>''')
    return "".join(result)

def garden_hero(stops,registry,data):
    pins = "".join(f'<a class="garden-pin" style="--x:{s["left"]}%;--y:{s["top"]}%" data-room="{escape(s["id"])}" href="{escape(s["href"])}">{escape(s["title"])}</a>' for s in stops)
    sections = room_guide(stops,registry,data)
    return f'''<section class="garden-cover" aria-labelledby="garden-title">
<div class="garden-frame" id="garden-frame"><div class="garden-stage" id="garden-stage" data-state="map">
<div class="map-plane"><img class="garden-poster" src="assets/site/courtyard.webp" width="1166" height="720" fetchpriority="high" alt="달빛 아래 떠 있는 한옥 정원. 토리가 사랑채 앞뜰과 달맞이 문 사이를 걷는다.">
<nav class="garden-pins" aria-label="정원 공간">{pins}</nav></div></div>
<header class="garden-heading"><h2 id="garden-title"><span id="garden-label">{escape(season_data()["default"]["gardenLabel"])}</span></h2></header>
<details class="garden-guide" id="garden-guide"><summary>공간 메뉴</summary><aside aria-label="정원 안내">{sections}<div class="garden-utils"><a href="search.html">통합 검색</a><a href="3d.html">기존 3D 투어</a></div></aside></details>
<div class="garden-whisper" id="garden-whisper" hidden><strong></strong><p></p><div class="whisper-links"></div><button type="button">세부 메뉴 모두 보기 →</button></div>
<div class="garden-controls"><div class="garden-actions"><button hidden type="button" id="garden-pick">토리가 골라줘</button><button hidden type="button" id="garden-expand" aria-pressed="false">토리 가까이</button><button hidden type="button" id="garden-start" aria-pressed="false">3D 산책 시작</button><a id="garden-enter" hidden href="lab.html">방에 들어가기 →</a></div>
<p id="garden-help">길을 누르거나 방향키로 산책하세요. 가까이 가면 공간의 이야기가 열려요.</p><span id="garden-status" role="status"></span></div>
</div></section>'''


def season_data():
    import json
    from pathlib import Path
    return json.loads((Path(__file__).resolve().parents[1] / "content/season.json").read_text(encoding="utf-8"))

def season_boot(season):
    """Full tours are opt-in, even in December. Keep old deep links usable."""
    import json
    ids = json.dumps([t["id"] for t in season["themes"]])
    return ('<script>(()=>{const ids=' + ids + ',q=new URLSearchParams(location.search).get("season"),'
            'd=document.documentElement.dataset;if(ids.includes(q))d.season=q;'
            'else if(q!=="none"&&!/^#(chapter-|room-|garden-)/.test(location.hash))d.front=""})()</script>')

def season_hero(season):
    """First screen. Text is the default theme; season.js swaps in the active theme and draws the art."""
    d = season["default"]
    return f'''<section class="season-hero" id="season-hero" aria-labelledby="hero-title"><div class="hero-art" aria-hidden="true"></div>
<div class="hero-copy"><p class="hero-eyebrow">{escape(d["eyebrow"])}</p><h1 id="hero-title">{escape(d["title"])}</h1>
<p class="hero-lede">{escape(d["lede"])}</p><div class="hero-actions"><a class="hero-cta" href="#garden-frame"><span>{escape(d["cta"])}</span> <b aria-hidden="true">↓</b></a><a class="hero-secondary" href="{escape(d["secondary"]["href"], quote=True)}">{escape(d["secondary"]["label"])}</a></div></div>
<a class="hero-scroll" href="#garden-frame">아래로 · 3D 정원</a>
<div class="sky-bar" hidden>
<div class="sky-place"><button type="button" id="place" aria-haspopup="dialog"><span aria-live="polite"></span> <i></i></button>
<a href="https://open-meteo.com/" target="_blank" rel="noopener">Open-Meteo ↗</a></div>
<div id="skies" role="group" aria-label="날씨 미리보기"></div>
<button type="button" id="motion" aria-label="움직임 멈춤"></button>
</div>
<dialog id="locations" aria-labelledby="location-title"><form method="dialog"><h2 id="location-title">날씨 지역 설정</h2>
<button aria-label="닫기">×</button></form><p>선택한 도시만 이 기기에 저장합니다.</p><div></div></dialog>
</section>'''


def specials(season, registry, issue):
    """Archive links are plain HTML so even a slow connection can enter a tour."""
    names = dict(registry["navigation"]) | {"learn.html": "배움"}
    from build_yearbook import teaser
    cards = [teaser(issue)]
    for theme in season["themes"]:
        key = theme["id"]
        if not key.isascii() or not key.replace("-", "").isalnum() or key == "none":
            raise ValueError(f"Invalid season id: {key}")
        query = "?season=" + key
        url = "index.html" + query
        links = "".join(f'<a href="{url}#chapter-{k}">{escape(names[k+".html"])}</a>' for k in CHAPTERS)
        if theme.get("village"):
            links += f'<a href="{escape(theme["village"])}{query}">3D 마을 ↗</a>'
        cards.append(f'''<article data-special="{key}"><a class="special-art" href="{url}" aria-label="{escape(theme["title"])} 보기"></a>
<div><h3>{escape(theme["title"])}</h3><p>{escape(theme["lede"])}</p>
<a class="special-start" href="{url}">{escape(theme["name"])} 특집 처음부터 보기 →</a>
<nav aria-label="{escape(theme["name"])} 장면"><a href="{url}#garden-frame">3D 정원</a>{links}</nav></div></article>''')
    return '<section id="themes" tabindex="-1"><h2>특집 모아보기</h2>' + "".join(cards) + '</section>'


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
        out.append(f'''<section class="hub-tour home-chapter" id="chapter-{key}" data-hub="{key}" data-theme="{escape(t["theme"], quote=True)}" data-accent="{escape(t["accent"], quote=True)}" aria-labelledby="chapter-{key}-title">
<div class="hub-tour-frame"><div class="hub-tour-stage"><div class="hub-tour-pins" aria-hidden="true"></div></div>
<header class="hub-tour-heading"><p class="hub-tour-eyebrow">{n} / {len(keys)} · {escape(t["place"])}</p><h2 id="chapter-{key}-title">{escape(t["title"])}</h2><p>{escape(t["subtitle"])}</p><a class="hub-tour-hub" href="{hub}">{escape(names.get(hub, key))} 모든 공간 보기 →</a></header>
<div class="hub-tour-caption"><p class="hub-tour-step"></p><h3></h3><p class="hub-tour-say"></p><a class="hub-tour-enter" href="{hub}">들어가기 →</a>
<div class="hub-tour-controls" hidden><button type="button" data-tour="prev" aria-label="이전 장소">‹ 이전</button><button type="button" data-tour="pause" aria-pressed="false">움직임 멈춤</button><button type="button" data-tour="next" aria-label="다음 장소">다음 ›</button></div></div>
<ol class="hub-tour-stations">{items}</ol><a class="hub-tour-scroll" href="{nxt}">아래로 · 다음 장</a></div></section>''')
    return '<div class="home-chapters">' + "".join(out) + "</div>"


def hub_head():
    """Season boot and styles for a menu's first page with Tori's tour."""
    return '<link rel="stylesheet" href="assets/site/hub-season.css">' + season_boot(season_data())


def home_footer():
    import site_chrome  # the same footer as every other page
    return site_chrome.footer_html()

"""Apply the expert review of the personal-homepage restructure (brand copy, IA, QA/accessibility).

Runs after scripts/restructure_personal_home.py. Idempotent; anchors must exist exactly once.
Run: python scripts/restructure_personal_home.py && python scripts/apply_personal_review.py && python scripts/build_living_lab.py
"""
from pathlib import Path
import json, re

from restructure_personal_home import ROOT, read, write, load, dump, replace_once

# Breadcrumbs keep the original room names (레드룸, 블루룸, 맵룸, 오벌 오피스) under the new menu names.
CRUMBS = {
    "blog.html": "서재와 글 / 레드룸", "library.html": "서재와 글 / 블루룸", "gallery.html": "서재와 글 / 그랜드 홀",
    "travel.html": "여행·중국 / 맵룸", "china.html": "여행·중국 / 중국관",
    "faith.html": "신앙·가족 / 신앙", "family.html": "신앙·가족 / 가족의 방들",
    "vision.html": "소개 / 비전룸", "credits.html": "소개 / 출처",
    "studio.html": "작업실 / 오벌 오피스", "ideas.html": "작업실 / 아이디어 랩", "mentoring.html": "작업실 / 스타트업 멘토링",
    "consulting-hella.html": "작업실 / 컨설팅 룸", "consulting-museo.html": "작업실 / 컨설팅 룸", "committee.html": "작업실 / 사업운영위원회",
    "making.html": "AI 실험실 / 이 집을 지은 방법",
}


def copy():
    b = "scripts/build_living_lab.py"
    replace_once(b, '"토리와 한옥 정원을 걸으며 토리아빠가 ChatGPT·Claude로 만든 도구와 실험, AI 수업을 만납니다."',
                 '"삼성 30년, 베이징·중국 13년. 토리아빠의 서재와 글, 여행, 작업실, 신앙과 가족, 그리고 AI 실험실을 담은 개인 홈페이지입니다."')
    replace_once(b, '<li><a href="journal.html">기록의 방</a></li>\n', '<li><a href="about.html#english">English introduction</a></li>\n')
    replace_once(b, '<div><h2 class="footer-h">토리아빠의 집</h2><ul><li><a href="journal.html">서재와 글</a></li>',
                 '<div><h2 class="footer-h">토리아빠의 집</h2><ul><li><a href="about.html">소개</a></li><li><a href="journal.html">서재와 글</a></li>')
    s = read(b).replace('"변화의 기록 · Joyhouse"', '"업데이트 기록 · Joyhouse"').replace('"label":"변화의 기록"', '"label":"업데이트 기록"')
    write(b, s)
    # The builder writes these intros into content/guide.json and content/sitemap.json.
    s = read(b).replace('guide["intro"]="ChatGPT·Claude와 함께 삶과 일을 업그레이드하는 개인 AI 실험장입니다. 체험·실습·기록 중 관심 있는 길부터 시작하세요."',
                        'guide["intro"]="토리아빠가 30년 일과 삶의 기록을 모아 둔 개인 홈페이지입니다. 소개부터 읽거나 관심 있는 방부터 둘러보세요."')
    s = s.replace('welcome["intro"]="AI 실험장과 배움, 삶의 기록으로 이어지는 입구입니다."', 'welcome["intro"]="토리아빠의 삶과 일, 기록으로 이어지는 입구입니다."')
    write(b, s)
    write("scripts/theme_hub_tours.py", read("scripts/theme_hub_tours.py").replace("달맞이 뜰", "달맞이 문"))
    replace_once("assets/site/living-lab.js",
                 'heading("JOURNAL","서재와 여행, 삶의 기록","중국에서 일하며 만난 도시, 읽고 쓴 글, 자녀에게 보낸 편지를 세 갈래로 모았습니다.")',
                 'heading("LIBRARY & WRITING","서재와 글","서재의 책과 독후감, 2003년부터 써 온 블로그, 좋아하는 그림, 준비 중인 책을 모았습니다.")')
    pages = load("content/pages.json")
    for href, crumb in CRUMBS.items():
        if href in pages["heroes"]: pages["heroes"][href]["crumb"] = crumb
    dump("content/pages.json", pages)
    t = read("content/hub-tours.json")
    write("content/hub-tours.json", t.replace('"달맞이 뜰"', '"달맞이 문"'))
    c = "scripts/courtyard_home.py"
    s = read(c).replace('"서재와 글 · 여행 · 신앙과 가족"', '"서재와 글 · 여행·중국 · 신앙·가족"')
    write(c, s)
    # travel.html meta: the city count follows data/cities.json instead of a stale number.
    n = len(load("data/cities.json")["cities"])
    tr = read("travel.html")
    write("travel.html", re.sub(r"다녀간 도시 \d+곳", f"다녀간 도시 {n}곳", tr))


def garden_dedupe():
    """A link shown in an earlier garden room is not repeated under a later room's '더 둘러보기'."""
    c = "scripts/courtyard_home.py"
    replace_once(c, '''    nav = dict(registry["navigation"])
    result = []
''', '''    nav = dict(registry["navigation"])
    result = []
    shown = set()  # addresses already listed in an earlier room
''')
    replace_once(c, '''        used = set(url for url,_ in primary)
''', '''        used = set(url for url,_ in primary) | shown
''')
    replace_once(c, '''        other = f'<details class="garden-more">''', '''        shown.update(used)
        other = f'<details class="garden-more">''')


def home_js():
    f = "assets/site/fieldnotes.js"
    pairs = [
        ('count(timeline?.eras?.length, "시기", "커리어의 장면")', 'count(13, "년", "베이징·중국에서")'),
        ('const stats = `<div class="home-stats">', 'const statCells = `'),
        ('count(13, "년", "베이징·중국에서")}</div>`;', 'count(13, "년", "베이징·중국에서")}`;\n  const stats = (statCells.match(/<div>/g) || []).length >= 2 ? `<div class="home-stats">${statCells}</div>` : "";'),
        ('<a class="home-room-cover" href="${esc(href)}">', '<a class="home-room-cover" href="${esc(safeHref(href))}" aria-hidden="true" tabindex="-1">'),
        ('<h3><a href="${esc(href)}">', '<h3><a href="${esc(safeHref(href))}">'),
        ("const eras = (timeline?.eras || []).map(e => `<li><span>${esc(e.start.slice(0, 4))}${e.end ? \"–\" + esc(e.end.slice(0, 4)) : \" –\"}</span>",
         "const eras = (timeline?.eras || []).filter(e => e && e.start && e.name).map(e => `<li><span>${esc(String(e.start).slice(0, 4))}${e.end ? \"–\" + esc(String(e.end).slice(0, 4)) : \" –\"}</span>"),
        ('<span>${esc(c.country || "")} · ${esc(c.visits)}번</span>', '<span>${esc([c.country, c.visits ? c.visits + "번" : ""].filter(Boolean).join(" · "))}</span>'),
        ('.map(c => `<li><b>', '.filter(c => c && c.name).map(c => `<li><b>'),
        ('<p class="field-kicker">맨 끝 방 · AI 실험실</p>', '<p class="field-kicker">마지막 방 · AI 실험실</p>'),
    ]
    for old, new in pairs:
        replace_once(f, old, new)
    # One AI ending is enough on a personal home: keep the lab banner and the OISO case, drop the lesson promo.
    s = read(f)
    start = s.find('    <section class="field-section field-workshop">')
    if start >= 0:
        end = s.index("</section>", start) + len("</section>\n")
        write(f, s[:start] + s[end:])
    # Render the personal home at once; the synced lists fill in when they arrive.
    replace_once("assets/site/living-lab.js", '''  const optional = path => getJSON(path).catch(() => null);
  const [timeline, cities, books, posts] = await Promise.all(["data/timeline.json","data/cities.json","data/books_top20.json","data/blog_latest.json"].map(optional));
  root.innerHTML = frontPage(data, roomCard, {registry, timeline, cities, books, posts});''', '''  const optional = path => getJSON(path).catch(() => null);
  root.innerHTML = frontPage(data, roomCard, {registry});
  const [timeline, cities, books, posts] = await Promise.all(["data/timeline.json","data/cities.json","data/books_top20.json","data/blog_latest.json"].map(optional));
  if (timeline || cities || books || posts) {
    const y = scrollY;
    root.innerHTML = frontPage(data, roomCard, {registry, timeline, cities, books, posts});
    scrollTo(0, y);
  }''')
    css = "assets/site/fieldnotes.css"
    marker = "/* personal home review fixes (scripts/apply_personal_review.py) */"
    c = read(css).split("\n" + marker)[0].rstrip("\n")
    write(css, c + "\n" + marker + """
.home-lab-banner .lab-link,.field-tool .lab-link{display:inline-flex;align-items:center;min-height:44px}
""")


def main():
    copy(); garden_dedupe(); home_js()
    print("Applied personal homepage review fixes.")


if __name__ == "__main__":
    main()

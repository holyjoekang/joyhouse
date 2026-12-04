"""HTML-first home. Destination links work while the optional WebGL code downloads."""
from html import escape

def menu_groups(registry):
    groups = []
    for href, label in registry["navigation"]:
        children = [(href, label + " 전체 보기"), *registry["subnavigation"][href]]
        links = "".join(f'<a href="{escape(url)}">{escape(title)}</a>' for url, title in children)
        groups.append(f'<details class="nav-group" name="joyhouse-menu" data-parent="{escape(href)}"><summary>{escape(label)}</summary><div class="nav-children">{links}</div></details>')
    return "".join(groups)

def home_header(registry):
    items=menu_groups(registry)
    return f'''<a class="skip" href="#main">본문으로</a>
<header class="site-header"><div class="wrap"><a class="brand" href="index.html">Joyhouse<small>Living AI Lab</small></a>
<button hidden type="button" class="menu-toggle" aria-expanded="false" aria-controls="nav">메뉴</button>
<nav class="nav" id="nav" aria-label="주 메뉴">{items}<a class="nav-search" href="search.html">검색</a><a class="btn-3d" href="3d.html">3D 투어</a></nav></div></header>'''

def garden_hero(stops):
    links="".join(f'<a class="garden-pin" style="--x:{s["left"]}%;--y:{s["top"]}%" data-room="{escape(s["id"])}" href="{escape(s["href"])}">{escape(s["title"])}</a>' for s in stops)
    return f'''<section class="garden-cover" aria-labelledby="garden-title">
<div class="garden-copy"><a href="about.html" class="garden-author">강신조 <i lang="en">Joe Kang</i></a>
<h1 id="garden-title">토리야, <br>어디로 갈까?</h1>
<p>강신조의 AI 실험 정원입니다. 토리가 고른 방에서 ChatGPT·Claude로 만든 도구와 수업, 서재의 기록을 만나 보세요.</p>
<div class="garden-shortcuts"><a href="learn.html">AI 수업 →</a><a href="about.html#english" lang="en">English introduction →</a></div></div>
<div class="garden-frame"><div class="garden-stage" id="garden-stage" data-state="map">
<img class="garden-poster" src="assets/site/courtyard.webp" width="1166" height="720" fetchpriority="high" alt="세 채의 한옥 사이에 강아지 토리가 서 있고, 오른쪽에는 다리와 연못이 있는 정원">
<nav class="garden-pins" aria-label="정원 건물">{links}</nav></div>
<div class="garden-controls"><div class="garden-actions"><button hidden type="button" id="garden-pick">토리가 골라줘</button><button hidden type="button" id="garden-start" aria-pressed="false">3D 산책 시작</button><a id="garden-enter" hidden href="lab.html">방에 들어가기 →</a></div>
<div><p id="garden-help">건물을 고르면 토리가 공을 따라 달려가요. 길을 누르거나 방향키로 직접 산책해 보세요.</p><span id="garden-status" role="status"></span></div></div></div></section>'''

def home_footer():
    return '''<footer class="garden-footer"><div><a class="brand" href="index.html">Joyhouse</a><p>강신조의 AI 실험과 생활 기록</p></div>
<nav aria-label="추가 안내"><a href="updates.html">변경 기록</a><a href="sitemap.html">사이트맵</a><a href="credits.html">사진·그림 출처</a><a href="3d.html">기존 3D 투어</a></nav></footer>'''

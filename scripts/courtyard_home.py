"""HTML-first home. Destination links work while the optional WebGL code downloads."""
from html import escape

def home_header(registry):
    items="".join(f'<a href="{escape(url)}">{escape(label)}</a>' for url,label in registry["navigation"])
    return f'''<a class="skip" href="#main">본문으로</a>
<header class="site-header"><div class="wrap"><a class="brand" href="index.html">Joyhouse<small>Living AI Lab</small></a>
<button hidden type="button" class="menu-toggle" aria-expanded="false" aria-controls="nav">메뉴</button>
<nav class="nav" id="nav" aria-label="주 메뉴">{items}<a class="nav-search" href="search.html">검색</a><a class="btn-3d" href="3d.html">3D 투어</a></nav></div></header>'''

def garden_hero(stops):
    links="".join(f'<a class="garden-pin" style="--x:{s["left"]}%;--y:{s["top"]}%" href="{escape(s["href"])}">{escape(s["title"])}</a>' for s in stops)
    return f'''<section class="garden-cover" aria-labelledby="garden-title">
<div class="garden-copy"><a href="about.html" class="garden-author">강신조 <i lang="en">Joe Kang</i></a>
<h1 id="garden-title">나의 AI <br>실험 정원</h1>
<p>중국에서 일하며 얻은 질문과 일상의 아이디어를 ChatGPT·Claude로 실험합니다. 토리와 정원을 걸으며 제가 만든 도구와 수업을 만나 보세요.</p>
<div class="garden-shortcuts"><a href="learn.html">AI 수업 →</a><a href="about.html#english" lang="en">English introduction →</a></div></div>
<div class="garden-frame"><div class="garden-stage" id="garden-stage" data-state="map">
<img class="garden-poster" src="assets/site/courtyard.webp" width="1166" height="720" fetchpriority="high" alt="세 채의 한옥 사이에 강아지 토리가 서 있고, 오른쪽에는 다리와 연못이 있는 정원">
<nav class="garden-pins" aria-label="정원 건물">{links}</nav></div>
<div class="garden-controls"><button hidden type="button" id="garden-start" aria-pressed="false">3D 산책 시작</button>
<div><p id="garden-help">건물 이름을 눌러 입장하세요. 3D에서는 길을 누르거나 방향키로 토리를 움직이고, 입구에서 Enter를 누르세요.</p><span id="garden-status" role="status"></span></div></div></div></section>'''

def home_footer():
    return '''<footer class="garden-footer"><div><a class="brand" href="index.html">Joyhouse</a><p>강신조의 AI 실험과 생활 기록</p></div>
<nav aria-label="추가 안내"><a href="updates.html">변경 기록</a><a href="sitemap.html">사이트맵</a><a href="credits.html">사진·그림 출처</a><a href="3d.html">기존 3D 투어</a></nav></footer>'''

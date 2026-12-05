"""Add the research view to the existing LifeOn shell and refresh its inline data."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- lifeon:research -->"
END = "<!-- /lifeon:research -->"

def build():
    page = ROOT / "senior-neighborhood.html"
    html = page.read_text(encoding="utf-8")
    data = json.loads((ROOT / "content/lifeon-research.json").read_text(encoding="utf-8"))
    for story in data["stories"]:
        if not (ROOT / story["art"]["src"]).is_file():
            raise FileNotFoundError(story["art"]["src"])
    journeys = json.loads((ROOT / "content/lifeon-current-journeys.json").read_text(encoding="utf-8"))
    simulation = json.loads((ROOT / "content/lifeon-interview-results.json").read_text(encoding="utf-8"))
    for journey in journeys["journeys"]:
        if "image" in journey and not (ROOT / journey["image"]["src"]).is_file():
            raise FileNotFoundError(journey["image"]["src"])
    def inline_json(value):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    pdf = "downloads/senioronline-50plus-strategy.pdf"
    if not (ROOT / pdf).is_file():
        raise FileNotFoundError(pdf)

    if 'data-view="research"' not in html:
        html, count = re.subn(
            r'(<nav class="life-tabs"[^>]*>.*?)(</nav>)',
            r'\1<button type="button" data-view="research" aria-controls="researchView" aria-pressed="false">50+ 이용자·사업 분석</button>\2',
            html, count=1, flags=re.S)
        if not count:
            raise ValueError("LifeOn navigation missing")

    block = f"""{START}
<section id="researchView" hidden aria-labelledby="researchTitle">
  <div class="research-head">
    <time></time>
    <h1 id="researchTitle"></h1>
    <p class="research-intro"></p>
    <div class="research-actions">
      <button type="button" data-research-jump="simulationStudy">가상 인터뷰 결과</button>
      <button type="button" data-research-jump="interviewStudy">현재 시온 살펴보기</button>
      <button type="button" data-research-jump="researchGalleryTitle">영화와 명화 해설</button>
      <a href="{pdf}" download>전체 보고서 내려받기 (PDF · 14쪽)</a>
    </div>
  </div>
  <section id="simulationStudy" tabindex="-1" aria-labelledby="simulationStudyTitle"></section>
  <section id="interviewStudy" tabindex="-1" aria-labelledby="interviewStudyTitle"></section>
  <section class="research-gallery" aria-labelledby="researchGalleryTitle">
    <h2 id="researchGalleryTitle" tabindex="-1">영화와 명화로 읽는 세 번의 선택</h2>
    <div class="research-stories"></div>
  </section>
  <div class="research-facts">
    <h2>시온에는 어떤 활동이 모여 있을까?</h2>
    <dl class="research-metrics" aria-label="시온 서비스 규모"></dl>
    <p class="research-caption"></p>
  </div>
  <div class="research-sections"></div>
</section>
<script type="application/json" id="lifeon-research-data">{inline_json(data)}</script>
<script type="application/json" id="lifeon-interview-data">{inline_json(journeys)}</script>
<script type="application/json" id="lifeon-simulation-data">{inline_json(simulation)}</script>
<noscript><p><a href="{pdf}">50+ 이용자·사업 분석 보고서 (PDF · 14쪽)</a></p></noscript>
{END}"""
    if START in html:
        first = html.index(START)
        last = html.index(END, first) + len(END)
        html = html[:first] + block + html[last:]
    else:
        anchor = '<div id="lifeApp">'
        if anchor not in html:
            raise ValueError("LifeOn app container missing")
        html = html.replace(anchor, block + "\n" + anchor, 1)
    if 'href="assets/site/lifeon-research.css' not in html:
        html = html.replace("</head>", '<link rel="stylesheet" href="assets/site/lifeon-research.css"></head>', 1)
    if 'src="assets/site/lifeon-research.js' not in html:
        html = html.replace("</body>", '<script src="assets/site/lifeon-research.js"></script></body>', 1)
    html = html.replace('src="assets/site/lifeon.js?v=2"', 'src="assets/site/lifeon.js?v=3"')
    for stem in ("lifeon-interviews", "lifeon-simulation"):
        if f'href="assets/site/{stem}.css' not in html:
            html = html.replace("</head>", f'<link rel="stylesheet" href="assets/site/{stem}.css"></head>', 1)
        if f'src="assets/site/{stem}.js' not in html:
            html = html.replace("</body>", f'<script src="assets/site/{stem}.js"></script></body>', 1)
    for stem in ("lifeon-research", "lifeon-interviews", "lifeon-simulation"):
        for extension in ("css", "js"):
            asset = f"{stem}.{extension}"
            html = re.sub(rf'assets/site/{re.escape(asset)}(?:\?v=[^"]*)?"', f'assets/site/{asset}?v=3"', html)
    if html != page.read_text(encoding="utf-8"):
        page.write_text(html, encoding="utf-8")

if __name__ == "__main__":
    build()

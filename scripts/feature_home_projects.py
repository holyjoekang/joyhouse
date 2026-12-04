"""Reorganize the home page's featured projects: each card says WHY it is on the home page.

Data: content/living-lab.json -> front.picks[] {id, why, text, openLabel}; projects[] gains the book.
Render: assets/site/fieldnotes.js frontPage() puts the featured section first, under the identity strip.
Idempotent; anchors must exist exactly once or the script stops.
Run: python scripts/feature_home_projects.py && python scripts/build_living_lab.py
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]


def read(p): return (ROOT / p).read_text(encoding="utf-8")
def write(p, s): (ROOT / p).write_text(s, encoding="utf-8", newline="\n")


BOOK = {
    "id": "global-sales-book", "title": "AI 플러스 해외영업", "tag": "일 · 책 준비",
    "summary": "30년 해외사업 현장의 실제 문제를 AI 에이전트 팀으로 다시 푸는 법. 11개 장의 핵심과 실습 요청문을 미리 공개합니다.",
    "href": "global-sales-book.html", "image": "assets/photos/desk-notebook.webp", "status": "출간 준비",
    "runtime": "장별 요약과 실습 요청문(content/global-sales-book.json)", "tools": ["제작 도구 이력 정리 중"],
    "verification": "원고 요약과 실습 요청문을 공개합니다. 출간 일정과 판매 정보는 확정 전입니다.",
    "verifiedAt": None, "experiment": None, "lesson": None,
}

# Order = priority for the next 30 years: book (core expertise) -> business -> mentoring -> life archives.
PICKS = [
    {"id": "global-sales-book", "openLabel": "책 미리 읽기",
     "why": "30년 해외영업·중국 사업 경험을 AI 시대의 방법으로 정리하는 핵심 작업입니다. 강연·자문·교육이 모두 이 책에서 출발합니다."},
    {"id": "keep121", "openLabel": "Keep121 사이트 방문",
     "text": "시니어 단체여행 인솔자가 전원을 빠르게 확인하고 이탈에 대응하도록 돕는 점호 서비스입니다.",
     "why": "아이디어 랩의 36개 구상 가운데 실제 사업으로 나간 첫 번째 아이디어입니다. 현장 검증을 진행하며 기록합니다."},
    {"id": "keepmentor", "openLabel": "KeepMentor 열기",
     "text": "창업가와 나눈 대화를 다음 만남에서 확인할 과제로 정리합니다.",
     "why": "다음 30년 일의 바탕인 스타트업 멘토링을 꾸준한 실행으로 잇는 도구입니다."},
    {"id": "my-travel-map", "openLabel": "여행 지도 열기",
     "why": "1996년부터의 출장·주재·여행 기록입니다. 해외사업 30년이 어디에서 이루어졌는지 한눈에 보여 줍니다."},
    {"id": "mybookshelf", "openLabel": "서재 둘러보기",
     "why": "읽고 쓰며 배운 기록입니다. 경험을 글과 책으로 나누는 다음 30년의 뿌리입니다."},
]


def data():
    d = json.loads(read("content/living-lab.json"))
    if not any(p["id"] == BOOK["id"] for p in d["projects"]):
        i = next(i for i, p in enumerate(d["projects"]) if p["id"] == "keepmentor")
        d["projects"].insert(i, BOOK)
    ids = {p["id"] for p in d["projects"]}
    assert all(p["id"] in ids for p in PICKS), "every pick needs a project entry"
    d["front"]["picks"] = PICKS
    d["front"]["picksTitle"] = "왜 이 프로젝트들이 첫 화면에 있을까요"
    d["front"]["picksIntro"] = "책, 사업, 멘토링, 삶의 기록. 다음 30년을 이끌 다섯 가지를 고르고 그 이유를 적었습니다."
    write("content/living-lab.json", json.dumps(d, ensure_ascii=False, indent=2) + "\n")


OLD_TOOLS = '''    <section class="field-section">${chapter("직접 만든 도구로 시작하기","work.html","프로젝트 전체")}
    <div class="field-tools">${feature.picks.map(item => {
      const p = data.projects.find(project => project.id === item.id);
      const destination = item.openLabel ? safeHref(p.href) : `work.html#project-${p.id}`;
      return `<article class="field-tool"><div><p class="field-kicker">${esc(p.tag)}</p><h3>${esc(p.title)}</h3><p>${esc(item.text || p.summary)}</p><a class="lab-link" href="${esc(destination)}">${esc(item.openLabel || "프로젝트 보기")} →</a></div><img src="${esc(p.image)}" alt="" width="340" height="260" loading="lazy"></article>`;
    }).join("")}</div></section>
'''

NEW_FUNC = '''function featuredProjects(data) {
  const feature = data.front;
  return `<section class="field-section field-featured" id="featured">${chapter(feature.picksTitle || "대표 프로젝트","work.html","프로젝트 전체")}
    ${feature.picksIntro ? `<p class="field-featured-intro">${esc(feature.picksIntro)}</p>` : ""}
    <div class="field-tools">${feature.picks.map(item => {
      const p = data.projects.find(project => project.id === item.id);
      const destination = item.openLabel ? safeHref(p.href) : `work.html#project-${p.id}`;
      const external = /^https?:/.test(destination);
      return `<article class="field-tool"><div><p class="field-kicker">${esc(p.tag)} · ${esc(p.status)}</p><h3>${esc(p.title)}</h3><p>${esc(item.text || p.summary)}</p>${item.why ? `<p class="field-why"><b>첫 화면에 있는 이유</b>${esc(item.why)}</p>` : ""}<a class="lab-link" href="${esc(destination)}"${external ? ' target="_blank" rel="noopener noreferrer"' : ""}>${esc(item.openLabel || "프로젝트 보기")} →</a></div><img src="${esc(p.image)}" alt="" width="340" height="260" loading="lazy"></article>`;
    }).join("")}</div></section>`;
}

export function frontPage(data, roomCard) {'''


def renderer():
    path = "assets/site/fieldnotes.js"
    s = read(path)
    if "function featuredProjects" not in s:
        assert s.count(OLD_TOOLS) == 1, "fieldnotes.js: featured tools block drifted"
        s = s.replace(OLD_TOOLS, "")
        old_head = "export function frontPage(data, roomCard) {"
        assert s.count(old_head) == 1
        s = s.replace(old_head, NEW_FUNC)
        old_ret = "  return `<section class=\"field-feature\" id=\"projects\">"
        assert s.count(old_ret) == 1, "fieldnotes.js: feature section anchor drifted"
        s = s.replace(old_ret, "  return `${featuredProjects(data)}\n    <section class=\"field-feature\" id=\"projects\">")
        write(path, s)
    css = "assets/site/fieldnotes.css"
    c = read(css)
    if ".field-why" not in c:
        write(css, c.rstrip("\n") + "\n/* featured projects: why on home */\n"
              ".field-featured{padding-top:clamp(28px,4vw,48px)}\n"
              ".field-featured-intro{margin:-6px 0 22px;color:var(--lab-muted);max-width:46em}\n"
              ".field-why{margin:10px 0 12px!important;padding:10px 14px;border-left:3px solid #086c63;background:#eef3ec;color:#24403b!important;font-size:.93rem!important;line-height:1.65}\n"
              ".field-why b{display:block;font-size:.78rem;letter-spacing:.04em;color:#086c63;margin-bottom:2px}\n"
              ".field-featured .field-tools{grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));align-items:stretch}\n"
              ".field-featured .field-tool{grid-template-columns:1fr;align-content:start;align-items:start;padding-top:0;border-top:0}\n"
              ".field-featured .field-tool img{order:-1;aspect-ratio:16/9;border-radius:6px}\n"
              "@media(max-width:800px){.field-featured .field-tool{grid-template-columns:1fr}}\n")


def main():
    data(); renderer()
    print(f"Home featured projects: {len(PICKS)} cards with reasons.")


if __name__ == "__main__":
    main()

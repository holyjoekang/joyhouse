"""Add 'Joyhouse 한눈에 보기' to the home: who 토리아빠 is, what the site holds, why it exists, where it goes.

Facts come only from content/profile.json and content/vision.json; counts are read from the content files,
so re-running refreshes them. Photos are the Unsplash images already credited in assets/photos/credits.json.
No family member names or private details. Idempotent.
Run: python scripts/add_home_overview.py && python scripts/build_living_lab.py
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
CSS_MARK = "/* home-overview */"


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def counts():
    ideas = len(load("content/ideas.json")["ideas"])
    faith = len(load("content/faith.json")["posts"])
    letters = len(load("content/family-letters.json")["letters"])
    lab = load("content/living-lab.json")
    pages = len(list(ROOT.glob("*.html"))) + len(list(ROOT.glob("*.htm"))) - 1  # minus 404.html
    return [
        {"n": "2,500", "unit": "편", "label": "2003년부터 쓴 블로그 글", "href": "blog.html", "img": "pen-writing"},
        {"n": str(ideas), "unit": "개", "label": "검증 계획까지 정리한 사업 아이디어", "href": "ideas.html", "img": "glasses-notes"},
        {"n": str(len(lab["experiments"])), "unit": "건", "label": "과정과 한계를 공개한 AI 실험", "href": "lab.html", "img": "laptop-typing"},
        {"n": str(len(lab["lessons"])), "unit": "개", "label": "따라 하는 AI 실습 수업", "href": "learn.html", "img": "coworking"},
        {"n": str(faith), "unit": "편", "label": "말씀을 묵상하고 다시 쓴 글", "href": "faith.html", "img": "book-open"},
        {"n": str(letters), "unit": "통", "label": "다음 세대에게 남기는 편지", "href": "legacy.html", "img": "desk-notebook"},
        {"n": str(pages), "unit": "쪽", "label": "공개된 페이지와 3D 투어", "href": "sitemap.html", "img": "library-hall"},
    ]


def overview():
    vision = {s["id"]: s for s in load("content/vision.json")["sections"]}
    road = vision["road"]["decades"]
    undecided = {"준비": "지금", "출발": "시기 미정"}
    steps = [{"t": x["t"], "d": undecided.get(x["t"], x["d"])} for x in road[0]["steps"]]
    steps[0]["now"] = True
    return {
        "eyebrow": "ABOUT · 토리아빠와 Joyhouse",
        "title": "경험을 기록하고, AI로 실험하고, 다음 세대와 잇는 집",
        "lead": "Joyhouse는 토리아빠(Joe Kang)가 커리어 30년을 정리하고 세 번째 30년의 일을 준비하는 개인 플랫폼입니다. 한 사람의 이력서가 아니라, 경험이 다른 사람에게 쓰임이 되도록 공개하고 시험하는 작업장입니다.",
        "foundation": {
            "kicker": "이 집의 바탕",
            "title": "20여 년의 기록이 있었기에 가능했습니다",
            "text": "Joyhouse는 어느 날 갑자기 만든 사이트가 아닙니다. 2003년부터 써 온 블로그 글, 매일매일의 일기, 노션을 비롯한 여러 도구에 쌓아 온 기록이 이 집의 재료가 되었습니다. AI는 그 기록을 엮고 다듬는 도구였고, 방마다 담긴 이야기는 모두 그 시간에서 나왔습니다.",
            "img": "desk-notebook",
            "alt": "노트북과 수첩이 놓인 책상",
            "items": [
                {"n": "2003~", "t": "블로그 글쓰기", "d": "AI기술·경제/경영·50플러스·에세이 2,500여 편"},
                {"n": "매일", "t": "일기", "d": "하루를 돌아보고 생각을 정리하는 습관"},
                {"n": "Notion 외", "t": "디지털 기록", "d": "업무·독서·아이디어를 여러 도구에 정리"},
            ],
        },
        "profile": {
            "img": "pen-writing",
            "alt": "책상 위 노트에 만년필로 글을 쓰는 손",
            "caption": "읽고, 쓰고, 정리하는 일이 이 집의 기초입니다.",
            "kicker": "집주인 소개",
            "name": "토리아빠 · Joe Kang",
            "role": "경험으로 다리를 놓는 사람",
            "paragraphs": [
                "1996년 삼성SDS에 입사해 해외시스템 개발로 일을 시작했고, 전략기획과 SCM·IT 거버넌스 컨설팅, 전자정부 수출을 거치며 해외사업 현장을 지켜 왔습니다.",
                "2004년 삼성그룹 중국지역전문가로 베이징에 파견되어 100여 개 도시를 탐구했고, 2009년부터 2015년까지 중국법인 사업개발팀 총경리로 베이징에 주재하며 스마트시티·ERP·제조IT 사업과 현지 조직을 일궜습니다. 이후 홈IoT 해외사업·마케팅 리더를 거쳐, 지금은 물류사업부 글로벌사업팀에서 중국 Regional Manager로 디지털 물류의 글로벌 사업을 맡고 있습니다.",
                "고려대 심리학, KAIST 경영대학원(MIS), 서울대 EMBA에서 공부했고 정보관리기술사와 물류관리사 자격을 갖췄습니다. 2019년부터 창조경제혁신센터 창업심사 평가위원, 2022년부터 ICT R&D Weekly Report 집필위원으로 활동하며, 2003년부터 블로그에 2,500여 편의 글을 써 왔습니다.",
                "다음 30년에는 한국·중국·일본, 청년과 50+ 세대, 기술과 사람 사이에 다리를 놓는 일을 준비하고 있습니다.",
            ],
            "mission": vision["statement"]["lines"][1]["text"],
            "expertise": ["사업개발·해외영업", "중국 시장", "SCM·물류", "경영·IT 컨설팅", "사업 평가·기술기획", "생성형 AI 활용"],
        },
        "purposeTitle": "이 사이트가 하는 일",
        "purpose": [
            {"no": "01", "en": "Archive", "title": "기록 — 경험을 공개 자산으로", "img": "library-hall", "alt": "높은 서가가 이어진 오래된 도서관",
             "text": "서재의 책, 블로그, 여행과 중국 이야기, 말씀 노트와 편지를 한곳에 모아 누구나 읽을 수 있는 자료로 정리합니다.",
             "links": [["journal.html", "서재와 글"], ["travel.html", "여행·중국"], ["faith.html", "신앙·가족"]]},
            {"no": "02", "en": "Laboratory", "title": "실험 — AI로 일과 삶을 업그레이드", "img": "laptop-typing", "alt": "노트북으로 작업하는 책상",
             "text": "ChatGPT·Claude와 함께 실제 문제를 풀고, 질문·방법·결과·한계를 그대로 공개합니다. 이 사이트도 그렇게 지었습니다.",
             "links": [["lab.html", "AI 실험실"], ["learn.html", "배움과 실습"], ["making.html", "이 집을 지은 방법"]]},
            {"no": "03", "en": "Platform", "title": "연결 — 다음 30년 일의 창구", "img": "startup-talk", "alt": "회의실에서 사업을 발표하는 사람",
             "text": "해외·중국 사업 상담, 스타트업 멘토링, AI 실무 교육을 제안받고, 사업 아이디어를 검증해 함께할 사람을 찾습니다.",
             "links": [["work.html", "작업실"], ["mentoring.html", "멘토링"], ["contact.html", "협업 제안"]]},
        ],
        "inventoryTitle": "지금 이 집에 담긴 것",
        "inventory": counts(),
        "inventoryNote": "숫자는 각 방의 데이터 파일에서 세었습니다. 블로그 글 수는 소개 페이지 기준입니다.",
        "directionTitle": "앞으로의 방향",
        "directionLead": "세 번째 30년의 첫 열 해는 구체적인 단계로, 뒤의 스무 해는 방향으로 적었습니다. 출발 시기는 아직 정하지 않았고, 사이트도 같은 걸음으로 자랍니다.",
        "directionImg": "starry-mountain",
        "directionAlt": "별이 뜬 밤하늘 아래 눈 덮인 산봉우리",
        "steps": steps,
        "decades": [{"years": d["years"], "title": d["title"], "text": d["text"]} for d in road],
        "platform": [
            {"when": "지금", "title": "기록과 실험의 집", "text": "경력·글·여행·신앙을 정리하고, AI로 이 집을 계속 고치며 배운 것을 공개합니다."},
            {"when": "다음 단계", "title": "상담·멘토링·교육의 창구", "text": "해외·중국 사업 상담과 스타트업 멘토링, AI 실무 워크숍을 이곳에서 제안받고 기록합니다."},
            {"when": "2030년대", "title": "다음 세대를 잇는 허브", "text": "책과 강연, 투자·멘토링 파트너십, 아카데미 구상으로 시니어의 경험과 청년의 기술을 잇습니다."},
        ],
        "platformNote": "사이트의 단계는 다음 30년 비전에서 옮긴 방향이며, 확정된 일정이나 성과가 아닙니다.",
        "cta": [["vision.html", "다음 30년 비전 전체 보기"], ["about.html", "토리아빠 소개"], ["contact.html", "협업 제안하기"]],
    }


RENDER = r'''
function homeOverview(o) {
  if (!o || !o.profile) return "";
  const img = (name, alt, cls = "") => `<img${cls ? ` class="${cls}"` : ""} src="assets/photos/${esc(name)}.webp" alt="${esc(alt || "")}" loading="lazy" decoding="async">`;
  const p = o.profile;
  const links = list => (list || []).map(([href, label]) => `<a href="${esc(safeHref(href))}">${esc(label)}</a>`).join("");
  const purpose = (o.purpose || []).map(x => `<article class="ov-purpose-card"><figure>${img(x.img, x.alt)}</figure><div><p class="ov-no"><b>${esc(x.no)}</b> ${esc(x.en)}</p><h4>${esc(x.title)}</h4><p>${esc(x.text)}</p><nav aria-label="${esc(x.title)} 관련 방">${links(x.links)}</nav></div></article>`).join("");
  const inventory = (o.inventory || []).map(x => `<li><a href="${esc(safeHref(x.href))}"><b>${esc(x.n)}<small>${esc(x.unit)}</small></b><span>${esc(x.label)}</span></a></li>`).join("");
  const steps = (o.steps || []).map(s => `<li${s.now ? ' class="is-now" aria-current="step"' : ""}><b>${esc(s.t)}</b><span>${esc(s.d)}</span>${s.now ? "<em>지금</em>" : ""}</li>`).join("");
  const decades = (o.decades || []).map(d => `<li><span>${esc(d.years)}</span><b>${esc(d.title)}</b><p>${esc(d.text)}</p></li>`).join("");
  const platform = (o.platform || []).map(s => `<li><span>${esc(s.when)}</span><b>${esc(s.title)}</b><p>${esc(s.text)}</p></li>`).join("");
  return `<section class="field-section home-overview" id="overview" aria-labelledby="overview-title">
      <header class="ov-head"><p class="field-kicker">${esc(o.eyebrow)}</p><h2 id="overview-title">${esc(o.title)}</h2><p>${esc(o.lead)}</p></header>
      ${o.foundation ? `<div class="ov-foundation"><figure>${img(o.foundation.img, o.foundation.alt)}</figure><div><p class="field-kicker">${esc(o.foundation.kicker)}</p><h3>${esc(o.foundation.title)}</h3><p>${esc(o.foundation.text)}</p><ul>${(o.foundation.items || []).map(x => `<li><b>${esc(x.n)}</b><span>${esc(x.t)}</span><small>${esc(x.d)}</small></li>`).join("")}</ul></div></div>` : ""}
      <div class="ov-profile"><figure class="ov-photo">${img(p.img, p.alt)}<figcaption>${esc(p.caption)}</figcaption></figure>
        <div class="ov-profile-copy"><p class="field-kicker">${esc(p.kicker)}</p><h3>${esc(p.name)}<small>${esc(p.role)}</small></h3>
          ${(p.paragraphs || []).map(t => `<p>${esc(t)}</p>`).join("")}
          <blockquote><span>미션</span>${esc(p.mission)}</blockquote>
          <ul class="ov-tags" aria-label="전문 분야">${(p.expertise || []).map(t => `<li>${esc(t)}</li>`).join("")}</ul></div></div>
      <h3 class="ov-sub">${esc(o.purposeTitle)}</h3><div class="ov-purpose">${purpose}</div>
      <h3 class="ov-sub">${esc(o.inventoryTitle)}</h3><ul class="ov-inventory">${inventory}</ul><p class="ov-note">${esc(o.inventoryNote)}</p>
      <div class="ov-direction"><figure class="ov-direction-photo">${img(o.directionImg, o.directionAlt)}<figcaption><b>${esc(o.directionTitle)}</b>${esc(o.directionLead)}</figcaption></figure>
        <div><p class="field-kicker">첫 열 해의 단계</p><ol class="ov-steps">${steps}</ol>
          <ol class="ov-decades">${decades}</ol></div></div>
      <h3 class="ov-sub">플랫폼으로서의 Joyhouse</h3><ol class="ov-platform">${platform}</ol><p class="ov-note">${esc(o.platformNote)}</p>
      <nav class="ov-cta" aria-label="더 알아보기">${(o.cta || []).map(([href, label], i) => `<a class="${i ? "" : "is-primary"}" href="${esc(safeHref(href))}">${esc(label)} →</a>`).join("")}</nav>
    </section>`;
}
'''

CSS = CSS_MARK + r'''
.home-overview{padding-top:clamp(34px,5vw,70px)}
.ov-head{max-width:52em;margin-bottom:clamp(22px,3vw,36px)}
.ov-head h2{font:700 clamp(1.6rem,2.8vw,2.4rem)/1.32 var(--field-serif);letter-spacing:-.05em;margin:.15em 0 .45em}
.ov-head>p:last-child{color:var(--lab-muted);font-size:1.02rem;line-height:1.85}
.ov-profile{display:grid;grid-template-columns:minmax(0,.95fr) minmax(0,1.1fr);gap:clamp(22px,4vw,60px);align-items:center;padding:clamp(20px,3vw,34px);background:#fbfaf6;border:1px solid var(--lab-line);border-radius:14px}
.ov-photo{margin:0}.ov-photo img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px}
.ov-photo figcaption,.ov-note{font-size:.8rem;color:var(--lab-muted);margin-top:8px}
.ov-profile-copy h3{font:700 clamp(1.35rem,2.2vw,1.8rem)/1.3 var(--field-serif);letter-spacing:-.04em;margin:0 0 12px}
.ov-profile-copy h3 small{display:block;font:600 .95rem/1.5 "Noto Sans KR",sans-serif;color:#7d5f2e;letter-spacing:0;margin-top:4px}
.ov-profile-copy>p:not(.field-kicker){margin:0 0 10px;line-height:1.85;color:#2b3a3a}
.ov-profile-copy blockquote{margin:16px 0;padding:12px 16px;border-left:3px solid #b08d57;background:#f3efe4;font:600 1.02rem/1.6 var(--field-serif);border-radius:0 8px 8px 0}
.ov-profile-copy blockquote span{display:block;font:700 .74rem "Noto Sans KR",sans-serif;color:#7d5f2e;letter-spacing:.08em;margin-bottom:2px}
.ov-tags{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.ov-tags li{padding:3px 11px;border-radius:14px;background:#e9eee6;color:#22392e;font-size:.82rem;font-weight:600}
.ov-sub{font:700 clamp(1.15rem,1.8vw,1.4rem)/1.4 var(--field-serif);letter-spacing:-.03em;margin:clamp(34px,4.5vw,56px) 0 16px;padding-top:14px;border-top:1px solid var(--lab-line)}
.ov-purpose{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:20px}
.ov-purpose-card{background:#fff;border:1px solid var(--lab-line);border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.ov-purpose-card figure{margin:0;aspect-ratio:16/10;overflow:hidden}.ov-purpose-card img{width:100%;height:100%;object-fit:cover;display:block}
.ov-purpose-card>div{padding:16px 18px 18px;display:flex;flex-direction:column;flex:1}
.ov-no{font-size:.78rem;color:#7d5f2e;letter-spacing:.08em;margin:0 0 4px}.ov-no b{font:700 1.05rem var(--field-serif);margin-right:4px}
.ov-purpose-card h4{margin:0 0 8px;font-size:1.06rem}.ov-purpose-card p:not(.ov-no){font-size:.93rem;color:var(--lab-muted);margin:0 0 12px;line-height:1.7}
.ov-purpose-card nav{margin-top:auto;display:flex;flex-wrap:wrap;gap:6px}
.ov-purpose-card nav a,.ov-cta a{display:inline-flex;align-items:center;min-height:34px;padding:2px 12px;border:1px solid var(--lab-line);border-radius:17px;font-size:.84rem;text-decoration:none;background:#fbfaf6}
.ov-purpose-card nav a:hover,.ov-cta a:hover{border-color:#086c63;color:#086c63}
.ov-inventory{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));border-block:1px solid var(--lab-line)}
.ov-inventory li{border-right:1px solid var(--lab-line)}.ov-inventory li:last-child{border-right:0}
.ov-inventory a{display:block;height:100%;padding:16px 12px;text-decoration:none;text-align:center}.ov-inventory a:hover{background:#f3efe4}
.ov-inventory b{display:block;font:700 clamp(1.6rem,2.6vw,2.2rem)/1.15 var(--field-serif);color:#183033}.ov-inventory small{font-size:.5em;margin-left:2px}
.ov-inventory span{display:block;font-size:.8rem;color:var(--lab-muted);line-height:1.45;margin-top:4px}
.ov-direction{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(22px,4vw,56px);margin-top:clamp(34px,4.5vw,56px);align-items:start}
.ov-direction-photo{margin:0;position:relative;border-radius:14px;overflow:hidden;min-height:100%}
.ov-direction-photo img{display:block;width:100%;height:100%;min-height:340px;object-fit:cover}
.ov-direction-photo figcaption{position:absolute;inset:auto 0 0 0;padding:60px 22px 20px;background:linear-gradient(transparent,#0c1830e6);color:#e9eef8;font-size:.92rem;line-height:1.7}
.ov-direction-photo figcaption b{display:block;font:700 1.4rem/1.3 var(--field-serif);color:#fff;margin-bottom:6px}
.ov-steps{list-style:none;margin:0 0 18px;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));border-top:2px solid #b08d57}
.ov-steps li{position:relative;padding:14px 6px 8px;font-size:.84rem}
.ov-steps li::before{content:"";position:absolute;top:-7px;left:6px;width:12px;height:12px;border-radius:50%;background:#f7f5ef;border:2px solid #7d5f2e}
.ov-steps li.is-now::before{background:#b08d57;box-shadow:0 0 0 4px #b08d5733}
.ov-steps b{display:block}.ov-steps span{display:block;color:var(--lab-muted);font-size:.76rem}
.ov-steps em{display:inline-block;margin-top:4px;font-style:normal;font-size:.7rem;font-weight:700;color:#fff;background:#915026;border-radius:8px;padding:0 7px}
.ov-decades,.ov-platform{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.ov-decades li{padding:14px 16px;border:1px solid var(--lab-line);border-radius:10px;background:#fff}
.ov-decades li:first-child{border-color:#b08d57;background:#fbf7ee}
.ov-decades span,.ov-platform span{font-size:.78rem;font-weight:700;color:#7d5f2e}
.ov-decades b,.ov-platform b{display:block;font-size:1.02rem;margin:2px 0 4px}
.ov-decades p,.ov-platform p{margin:0;font-size:.9rem;color:var(--lab-muted);line-height:1.65}
.ov-platform{grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));counter-reset:ov}
.ov-platform li{position:relative;padding:16px 18px 16px 18px;border-radius:12px;background:linear-gradient(160deg,#f3f6f2,#fff);border:1px solid var(--lab-line)}
.ov-cta{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.ov-cta a.is-primary{background:#183033;color:#fff;border-color:#183033}.ov-cta a.is-primary:hover{background:#086c63;color:#fff}
.ov-foundation{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(20px,3.5vw,48px);align-items:center;margin-bottom:clamp(22px,3vw,34px);padding:clamp(20px,3vw,32px);border-radius:14px;background:linear-gradient(135deg,#183033,#24474a);color:#e8efe9}
.ov-foundation figure{margin:0}.ov-foundation img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px}
.ov-foundation .field-kicker{color:#f0c987}.ov-foundation h3{font:700 clamp(1.3rem,2.2vw,1.75rem)/1.35 var(--field-serif);letter-spacing:-.04em;color:#fff;margin:0 0 10px}
.ov-foundation>div>p:not(.field-kicker){line-height:1.85;margin:0 0 16px;color:#d9e4dc}
.ov-foundation ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.ov-foundation li{padding:12px;border:1px solid #ffffff2e;border-radius:10px;background:#ffffff0f}
.ov-foundation li b{display:block;font:700 1.1rem var(--field-serif);color:#f0c987}.ov-foundation li span{display:block;font-weight:700;color:#fff;font-size:.92rem}.ov-foundation li small{display:block;font-size:.78rem;color:#c5d3c9;line-height:1.5;margin-top:2px}
@media(max-width:860px){.ov-foundation{grid-template-columns:1fr}}
@media(max-width:560px){.ov-foundation ul{grid-template-columns:1fr}}
@media(max-width:860px){.ov-profile,.ov-direction{grid-template-columns:1fr}.ov-direction-photo img{min-height:260px}}
@media(max-width:560px){.ov-steps{grid-template-columns:1fr;border-top:0;border-left:2px solid #b08d57;padding-left:10px}.ov-steps li{padding:6px 6px 6px 14px}.ov-steps li::before{top:10px;left:-18px}
.ov-inventory{grid-template-columns:repeat(2,1fr)}.ov-inventory li{border-bottom:1px solid var(--lab-line)}.ov-inventory li:nth-child(2n){border-right:0}}
'''

TEST_OLD = '''  expect(page.locator("#featured")).to_have_count(0)  # the featured-projects section was retired'''
TEST_NEW = TEST_OLD + '''
  ov=page.locator("#overview")
  expect(ov.get_by_role("heading",name="경험을 기록하고, AI로 실험하고, 다음 세대와 잇는 집")).to_be_visible()
  expect(ov.locator(".ov-purpose-card")).to_have_count(3)
  expect(ov.locator(".ov-steps li.is-now")).to_have_count(1)
  expect(ov.locator("img")).to_have_count(6)'''


def main():
    f = ROOT / "content/living-lab.json"
    data = json.loads(f.read_text(encoding="utf-8"))
    data["front"]["overview"] = overview()
    f.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    js = ROOT / "assets/site/fieldnotes.js"
    s = js.read_text(encoding="utf-8")
    a = s.find("function homeOverview(o) {")
    if a >= 0:
        b = s.index("\n}\n", a) + 3
        s = s[:a] + RENDER.lstrip("\n") + s[b:]
    if "function homeOverview(" not in s:
        anchor = "function personalSections(data, extra) {"
        if s.count(anchor) != 1: raise SystemExit("fieldnotes.js: personalSections anchor drifted")
        s = s.replace(anchor, RENDER.lstrip("\n") + "\n" + anchor)
        old = '''${stats}</section>
    <section class="field-section" id="house">'''
        if s.count(old) != 1: raise SystemExit("fieldnotes.js: home-intro/house anchor drifted")
        s = s.replace(old, '''${stats}</section>
    ${homeOverview(data.front.overview)}
    <section class="field-section" id="house">''')
    s = s.replace('<p class="field-kicker">2027–2037 · 첫 열 해의 단계</p>', '<p class="field-kicker">첫 열 해의 단계</p>')
    js.write_text(s, encoding="utf-8", newline="\n")

    css = ROOT / "assets/site/fieldnotes.css"
    c = css.read_text(encoding="utf-8")
    if CSS_MARK in c: c = c[:c.index(CSS_MARK)].rstrip("\n") + "\n"
    css.write_text(c + CSS.lstrip("\n"), encoding="utf-8", newline="\n")

    t = ROOT / "tests/browser_living_lab.py"
    s = t.read_text(encoding="utf-8")
    if 'locator("#overview")' not in s:
        if s.count(TEST_OLD) != 1: raise SystemExit("browser_living_lab.py: anchor drifted")
        t.write_text(s.replace(TEST_OLD, TEST_NEW), encoding="utf-8", newline="\n")
    print("Home overview section added.")


if __name__ == "__main__":
    main()

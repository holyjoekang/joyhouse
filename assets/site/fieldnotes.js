import {escapeHTML as esc} from "./living-lab-core.js";

function chapter(title, destination, label) {
  return `<header class="field-chapter"><h2>${esc(title)}</h2><a class="lab-link" href="${destination}">${esc(label)} →</a></header>`;
}

export function rankingTable(study) {
  return `<figure class="field-table"><figcaption>쿠팡 시연 목록 · ${esc(study.previous)} → ${esc(study.current)}</figcaption>
    <table><thead><tr><th scope="col">상품</th><th scope="col">지난주</th><th scope="col">이번 주</th><th scope="col">변동</th></tr></thead>
    <tbody>${study.rows.map(row => {
      const delta = row.previous - row.current;
      const direction = delta > 0 ? "상승" : delta < 0 ? "하락" : "유지";
      return `<tr><th scope="row">${esc(row.title)}</th><td>${row.previous}위</td><td>${row.current}위</td><td>${Math.abs(delta) || ""}${delta ? "칸 " : ""}${direction}</td></tr>`;
    }).join("")}</tbody></table></figure>`;
}

export function frontPage(data, roomCard) {
  const feature = data.front;
  const study = data.rankingStudy;
  const archived = feature.rooms.map(href => data.rooms.find(room => room.href === href));
  return `<section class="field-cover">
    <div class="field-intro"><p class="field-author">강신조 <span lang="en">Joe Kang</span></p>
    <h1>${esc(feature.title)}</h1><p class="field-deck">${esc(feature.intro)}</p>
    <div class="lab-actions"><a class="lab-button" href="experiment.html?id=weekly-ranking">대표 실험 읽기</a><a class="lab-link" href="about.html">강신조 소개 →</a></div>
    <a class="field-en" href="about.html#english" lang="en">English introduction →</a></div>
    <figure class="field-photo"><img src="assets/photos/garden-pond.webp" width="840" height="580" alt="창덕궁 부용지 건너편의 주합루와 나무" fetchpriority="high">
    <figcaption><span>창덕궁 부용지와 주합루 · <a href="credits.html">사진 출처</a></span><a href="3d.html">Joyhouse 3D 산책 ↗</a></figcaption></figure>
    </section>
    <section class="field-feature" id="projects"><div class="field-feature-copy"><p class="field-kicker">실험 노트 · OISO</p>
    <h2>${esc(feature.caseTitle)}</h2><p>${esc(feature.caseIntro)}</p>
    <div class="lab-actions"><a class="lab-link" href="oiso.html#catalog">주간 목록 열기 →</a><a class="lab-link" href="lesson.html?id=weekly-data">예제로 실습하기 →</a></div></div>
    ${rankingTable(study)}</section>
    <section class="field-section">${chapter("직접 만든 도구로 시작하기","work.html","프로젝트 전체")}
    <div class="field-tools">${feature.picks.map(item => {
      const p = data.projects.find(project => project.id === item.id);
      return `<article class="field-tool"><div><p class="field-kicker">${esc(p.tag)}</p><h3>${esc(p.title)}</h3><p>${esc(item.text)}</p><a class="lab-link" href="work.html#project-${esc(p.id)}">프로젝트 보기 →</a></div><img src="${esc(p.image)}" alt="" width="340" height="260" loading="lazy"></article>`;
    }).join("")}</div></section>
    <section class="field-section field-workshop"><div><p class="field-kicker">AI 수업</p><h2>같은 요청으로 두 답을 받아보세요.</h2>
    <p>ChatGPT와 Claude가 같은 회의 메모를 어떻게 요약하는지 살펴보고, 원문으로 확인한 내용을 비교 노트에 남깁니다.</p></div>
    <div><a class="lab-button" href="lesson.html?id=evidence-first#compare">비교 노트 열기</a><a class="lab-link" href="learn.html">실습 전체 →</a></div></section>
    <section class="field-section" id="house">${chapter("강신조의 기록","journal.html","기록의 방 전체")}
    <div class="lab-room-grid">${archived.map(roomCard).join("")}</div></section>
    <p class="field-imprint"><a href="updates.html">Joyhouse v${esc(data.version)} · 변경 기록</a><a href="sitemap.html">수채화 사이트맵 →</a></p>`;
}

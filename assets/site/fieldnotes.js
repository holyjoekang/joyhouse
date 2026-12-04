import {escapeHTML as esc, safeHref} from "./living-lab-core.js";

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

function featuredProjects(data) {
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

function personalSections(data, extra) {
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

export function frontPage(data, roomCard, extra) {
  const feature = data.front;
  const study = data.rankingStudy;
  const archived = feature.rooms.map(href => data.rooms.find(room => room.href === href));
  return `${personalSections(data, extra)}
    <section class="field-section home-lab-banner" id="ai-lab"><p class="field-kicker">맨 끝 방 · AI 실험실</p><h2>ChatGPT·Claude와 함께 이 집을 짓고 시험한 기록</h2><p>개인 홈페이지를 가꾸며 해 본 AI 실험과, 누구나 따라 할 수 있는 AI 실습을 모았습니다.</p><a class="lab-link" href="lab.html">AI 실험실 전체 →</a></section>
    <section class="field-feature" id="projects"><div class="field-feature-copy"><p class="field-kicker">실험 노트 · OISO</p>
    <h2>${esc(feature.caseTitle)}</h2><p>${esc(feature.caseIntro)}</p>
    <div class="lab-actions"><a class="lab-link" href="experiment.html?id=weekly-ranking">대표 실험 읽기 →</a><a class="lab-link" href="oiso.html#catalog">주간 목록 열기 →</a><a class="lab-link" href="lesson.html?id=weekly-data">예제로 실습하기 →</a></div></div>
    ${rankingTable(study)}</section>
    <section class="field-section field-workshop"><div><p class="field-kicker">AI 수업</p><h2>같은 요청으로 두 답을 받아보세요.</h2>
    <p>ChatGPT와 Claude가 같은 회의 메모를 어떻게 요약하는지 살펴보고, 원문으로 확인한 내용을 비교 노트에 남깁니다.</p></div>
    <div><a class="lab-button" href="lesson.html?id=evidence-first#compare">비교 노트 열기</a><a class="lab-link" href="learn.html">실습 전체 →</a></div></section>
    <p class="field-imprint"><a href="updates.html">Joyhouse v${esc(data.version)} · 변경 기록</a><a href="sitemap.html">수채화 사이트맵 →</a></p>`;
}

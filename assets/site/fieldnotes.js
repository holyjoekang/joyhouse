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

function personalSections(data, extra) {
  const intro = data.front.homeIntro || {};
  const {registry, timeline, cities, books} = extra || {};
  const count = (value, unit, label) => value ? `<div><b>${esc(value)}<small>${esc(unit)}</small></b><span>${esc(label)}</span></div>` : "";
  const statCells = `${count(30, "년", "1996년 첫 출장부터")}${count(cities?.cities?.length, "곳", "다녀간 도시")}${count(books?.total, "권", "서재에 꽂힌 책")}${count(13, "년", "베이징·중국에서")}`;
  const stats = (statCells.match(/<div>/g) || []).length >= 2 ? `<div class="home-stats">${statCells}</div>` : "";
  const guide = registry?.menuGuide || {};
  const sub = registry?.subnavigation || {};
  const rooms = (registry?.navigation || []).map(([href, label]) => {
    const g = guide[href] || {title: label};
    const children = (sub[href] || []).map(([url, name]) => {
      const external = /^https?:/.test(url);
      return `<li><a href="${esc(safeHref(url))}"${external ? ' target="_blank" rel="noopener noreferrer"' : ""}>${esc(name)}${external ? " ↗" : ""}</a></li>`;
    }).join("");
    return `<article class="home-room${href === "lab.html" ? " is-lab" : ""}"><a class="home-room-cover" href="${esc(safeHref(href))}" aria-hidden="true" tabindex="-1">${g.image ? `<img src="${esc(g.image)}" alt="" width="480" height="300" loading="lazy">` : ""}<span>${esc(g.lead || "")}</span></a>
      <div><h3><a href="${esc(safeHref(href))}">${esc(g.title || label)}</a></h3><p>${esc(g.text || "")}</p><ul>${children}</ul></div></article>`;
  }).join("");
  const eras = (timeline?.eras || []).filter(e => e && e.start && e.name).map(e => `<li><span>${esc(String(e.start).slice(0, 4))}${e.end ? "–" + esc(String(e.end).slice(0, 4)) : " –"}</span><b>${esc(e.name)}</b><small>${esc(e.role)}</small></li>`).join("");
  return `<section class="field-section home-intro" aria-labelledby="home-intro-title"><p class="field-kicker">${esc(intro.eyebrow || "")}</p>
      <h2 id="home-intro-title">${esc(intro.title || "")}</h2><p class="home-intro-text">${esc(intro.text || "")}</p>${stats}</section>
    <section class="field-section" id="house">${chapter("Joyhouse의 방들", "sitemap.html", "전체 지도")}
      <p class="field-featured-intro">토리아빠가 만든 모든 방입니다. 방 이름을 누르면 첫 페이지로, 아래 목록을 누르면 바로 그 방으로 갑니다.</p>
      <div class="home-rooms">${rooms}</div></section>
    ${eras ? `<section class="field-section" id="career">${chapter("커리어 30년의 일곱 장면", "gallery.html#career", "커리어 갤러리")}<ol class="home-timeline">${eras}</ol></section>` : ""}`;
}

export function frontPage(data, roomCard, extra) {
  return `${personalSections(data, extra)}
    <p class="field-imprint"><a href="updates.html">Joyhouse v${esc(data.version)} · 변경 기록</a><a href="sitemap.html">수채화 사이트맵 →</a></p>`;
}

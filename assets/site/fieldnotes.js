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
    ${homeOverview(data.front.overview)}
    <section class="field-section" id="house">${chapter("Joyhouse의 방들", "sitemap.html", "전체 지도")}
      <p class="field-featured-intro">토리아빠가 만든 모든 방입니다. 방 이름을 누르면 첫 페이지로, 아래 목록을 누르면 바로 그 방으로 갑니다.</p>
      <div class="home-rooms">${rooms}</div></section>
    ${eras ? `<section class="field-section" id="career">${chapter("커리어 30년의 일곱 장면", "gallery.html#career", "커리어 갤러리")}<ol class="home-timeline">${eras}</ol></section>` : ""}`;
}

export function frontPage(data, roomCard, extra) {
  return `${personalSections(data, extra)}
    <p class="field-imprint"><a href="updates.html">Joyhouse v${esc(data.version)} · 변경 기록</a><a href="sitemap.html">수채화 사이트맵 →</a></p>`;
}

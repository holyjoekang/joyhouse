import {escapeHTML as esc, safeHref} from "./living-lab-core.js";

const link = ([label,href]) => `<a href="${esc(safeHref(href))}">${esc(label)}</a>`;

export default function renderPortfolio(el, data) {
  el.innerHTML = `
  <div class="keep-intro"><span class="eyebrow">Keep121 · 2027</span>
    <h2 id="keep-heading">${esc(data.title)}</h2><p>${esc(data.intro)}</p></div>
  <article class="keep-case">
    <div class="keep-question">
      <span>${esc(data.focus)}</span><h3>${esc(data.headline)}</h3>
      <blockquote>${esc(data.case)}</blockquote><p>${esc(data.response)}</p>
    </div>
    <div class="keep-plan">
      <ol>${data.steps.map(([name,text])=>`<li><h4>${esc(name)}</h4><p>${esc(text)}</p></li>`).join("")}</ol>
      <nav aria-label="해외영업 실습과 협업">${data.actions.map(link).join("")}</nav>
    </div>
  </article>
  <h3 class="keep-heading">${esc(data.catalog)}</h3>
  <div class="keep-groups">${data.groups.map(group=>`
    <section><h4>${esc(group.title)}</h4>
      ${group.services.map(([name,task,plan,href])=>`
        <a href="${esc(safeHref(href))}" class="keep-service">
          <strong>${esc(name)}<span aria-hidden="true">↗</span></strong>
          <span>${esc(task)}</span><small>${esc(plan)}</small>
        </a>`).join("")}
    </section>`).join("")}</div>
  <p class="keep-note">${esc(data.note)}</p>
  <nav class="keep-related" aria-label="관련 창업 아이디어와 기록"><b>연결된 아이디어</b>${data.related.map(link).join("")}</nav>`;
}

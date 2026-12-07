import * as wb from './global-sales-workbook.js';
const root = document.getElementById('main');
const kind = document.body.dataset.gsPage;
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const HUB = 'global-sales-book.html', CH = id => 'global-sales-chapter.html?id=' + encodeURIComponent(id);
const FIELDS = [['company','회사 또는 브랜드','예: 우리 회사(익명 가능)','[우리 회사]'],['product','제품·서비스','예: 디지털도어락','[제품]'],['market','검토하는 시장','예: 중국','[대상 시장]'],['team','해외사업 담당 인원','예: 1인','[담당 인원]']];
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch { return false; } }
};
const ctx = () => store.get('gsb-context', {});
const fill = text => { const c = ctx(); return text.replace(/\{(company|product|market|team)\}/g, (_, k) => (c[k] || '').trim() || FIELDS.find(f => f[0] === k)[3]); };
const progress = () => store.get('gsb-progress', {});
const keyOf = (ch, i, j) => `${ch}:${i}:${j}`;
const countDone = ch => { const p = progress(); return ch.exercises.reduce((n, e, i) => n + e.checks.filter((_, j) => p[keyOf(ch.id, i, j)]).length, 0); };
const countAll = ch => ch.exercises.reduce((n, e) => n + e.checks.length, 0);
const label = ch => `${ch.no}장. ${ch.title}`;

function contextForm(data) {
  const c = ctx();
  return `<section class="gs-section gs-context" aria-labelledby="gs-ctx-title"><p class="gs-eyebrow">MY CONTEXT</p><h2 id="gs-ctx-title">내 회사 정보로 실습 프롬프트 채우기</h2><p>입력하면 모든 장의 실습 프롬프트 속 <code>[우리 회사]</code> 같은 빈칸이 바뀝니다. 비워 두면 빈칸 그대로 복사됩니다.</p>
  <form id="gs-ctx" class="gs-ctx-grid">${FIELDS.map(([k, name, ph]) => `<label>${esc(name)}<input name="${k}" value="${esc(c[k] || '')}" placeholder="${esc(ph)}" autocomplete="off" maxlength="60"></label>`).join('')}
  <div class="gs-ctx-actions"><button type="submit" class="gs-btn">저장</button><button type="button" class="gs-btn ghost" id="gs-ctx-clear">지우기</button><span id="gs-ctx-status" role="status" aria-live="polite"></span></div></form>
  <p class="gs-note">${esc(data.privacy)}</p></section>`;
}
function bindContext() {
  const form = document.getElementById('gs-ctx'); if (!form) return;
  const status = document.getElementById('gs-ctx-status');
  form.addEventListener('submit', e => { e.preventDefault(); const v = Object.fromEntries(new FormData(form)); status.textContent = store.set('gsb-context', v) ? '저장했습니다. 장별 실습에 반영됩니다.' : '이 브라우저에서는 저장할 수 없습니다.'; });
  document.getElementById('gs-ctx-clear').addEventListener('click', () => { store.set('gsb-context', {}); form.reset(); form.querySelectorAll('input').forEach(i => i.value = ''); status.textContent = '지웠습니다.'; });
}

function hub(data) {
  document.title = `${data.title} · 책 준비 · Joyhouse`;
  const chapterCard = ch => { const d = countDone(ch), a = countAll(ch); return `<li><a class="gs-card" href="${CH(ch.id)}"><span class="gs-card-no">${String(ch.no).padStart(2,'0')}</span><strong>${esc(ch.title)}</strong><span>${esc(ch.oneLine)}</span><small>실습 ${ch.exercises.length}개${d ? ` · 확인 ${d}/${a}` : ''}</small></a></li>`; };
  root.innerHTML = `<header class="gs-hero"><div class="gs-wrap"><nav class="gs-crumb" aria-label="현재 위치"><a href="learn.html">배움</a> / <span aria-current="page">해외영업 책 준비</span></nav>
  <p class="gs-eyebrow">BOOK IN PROGRESS · 출간 준비</p><h1>${esc(data.title)}</h1><p class="gs-sub">${esc(data.subtitle)}</p><p class="gs-lead">${esc(data.lead)}</p>
  <p class="gs-status">${esc(data.status)}</p><div class="gs-actions"><a class="gs-btn light" href="${CH(data.chapters[0].id)}">1장부터 읽기</a><a class="gs-btn line" href="#gs-ctx-title">실습 준비하기</a><a class="gs-btn line" href="global-sales-intro.html">집필 배경과 목차</a></div></div></header>
  <div class="gs-wrap">
  <section class="gs-section gs-thesis"><p class="gs-eyebrow">ONE LINE</p><blockquote>${esc(data.thesis)}</blockquote><div class="gs-three">${data.propositions.map(([t, s]) => `<article><h3>${esc(t)}</h3><p>${esc(s)}</p></article>`).join('')}</div></section>
  <section class="gs-section"><p class="gs-eyebrow">PROLOGUE</p><h2>${esc(data.prologue.title)}</h2><p class="gs-big">${esc(data.prologue.text)}</p></section>
  <section class="gs-section" aria-labelledby="gs-toc"><p class="gs-eyebrow">CONTENTS</p><h2 id="gs-toc">장별 요약과 실습</h2>
  ${data.parts.map(p => `<div class="gs-part"><div class="gs-part-head"><h3>${esc(p.name)}</h3><p>${esc(p.text)}</p></div><ol class="gs-cards">${data.chapters.filter(c => c.part === p.id).map(chapterCard).join('')}</ol></div>`).join('')}</section>
  <section class="gs-section gs-tinted"><p class="gs-eyebrow">THE CONTRAST</p><h2>시끄러운 실패와 조용한 실패</h2><div class="gs-two"><article><h3>${esc(data.contrast.loud[0])}</h3><p>${esc(data.contrast.loud[1])}</p></article><article><h3>${esc(data.contrast.quiet[0])}</h3><p>${esc(data.contrast.quiet[1])}</p></article></div><p class="gs-big">${esc(data.contrast.lesson)}</p></section>
  <section class="gs-section"><p class="gs-eyebrow">F1 — F6</p><h2>책을 관통하는 여섯 가지 실패 구조</h2><div class="gs-table" role="region" tabindex="0" aria-label="실패 구조 표"><table><thead><tr><th scope="col">구조</th><th scope="col">무슨 일이 생기나</th><th scope="col">다루는 장</th></tr></thead><tbody>${data.failures.map(([k, t, s, ch]) => { const c = data.chapters.find(x => x.id === ch); return `<tr><th scope="row">${esc(k)} ${esc(t)}</th><td>${esc(s)}</td><td><a href="${CH(ch)}">${esc(c ? label(c) : ch)}</a></td></tr>`; }).join('')}</tbody></table></div></section>
  <section class="gs-section"><p class="gs-eyebrow">AI TEAM</p><h2>혼자서 꾸리는 여덟 명의 AI 팀</h2><p>한 번에 세우지 않고, 효과가 눈에 보이는 담당부터 하나씩 세웁니다. 사람이 판단하는 지점은 넘기지 않습니다.</p><ol class="gs-agents">${data.agents.map(([n, d, h]) => `<li><strong>${esc(n)}</strong><span>${esc(d)}</span><small>사람의 몫: ${esc(h)}</small></li>`).join('')}</ol></section>
  <section class="gs-section gs-two"><div><p class="gs-eyebrow">FOR WHOM</p><h2>이런 분께</h2><ul class="gs-readers">${data.readers.map(([t, w, g]) => `<li><strong>${esc(t)}</strong> ${esc(w)}<br><span>→ ${esc(g)}</span></li>`).join('')}</ul></div><div><p class="gs-eyebrow">WHAT IT IS NOT</p><h2>이 책이 아닌 것</h2><ul>${data.notThis.map(s => `<li>${esc(s)}</li>`).join('')}</ul></div></section>
  <section class="gs-section gs-tinted"><p class="gs-eyebrow">PROMPT FRAME</p><h2>모든 실습 프롬프트의 공통 골격</h2><dl class="gs-frame">${data.promptFrame.map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl></section>
  ${contextForm(data)}
  <section class="gs-section"><p class="gs-eyebrow">EPILOGUE</p><h2>${esc(data.epilogue.title)}</h2><p class="gs-big">${esc(data.epilogue.text)}</p><p>${esc(data.appendix)}</p><p class="gs-note">${esc(data.source)}</p>
  <div class="gs-actions"><a class="gs-btn" href="contact.html">해외·중국 사업 상담하기</a><a class="gs-btn ghost" href="casebook.html">실행 예시와 템플릿</a></div></section></div>`;
  bindContext();
}

function chapter(data, id, workbook) {
  const list = data.chapters, i = Math.max(0, list.findIndex(c => c.id === id)), ch = list[i];
  const w = workbook?.chapters?.[ch.id];
  const part = data.parts.find(p => p.id === ch.part), prev = list[i - 1], next = list[i + 1];
  document.title = `${label(ch)} · ${data.title} · Joyhouse`;
  document.querySelector('meta[name="description"]')?.setAttribute('content', ch.oneLine);
  const p = progress(), c = ctx(), empty = !FIELDS.some(([k]) => (c[k] || '').trim());
  root.innerHTML = `<header class="gs-hero gs-hero-ch"><div class="gs-wrap"><nav class="gs-crumb" aria-label="현재 위치"><a href="learn.html">배움</a> / <a href="${HUB}">${esc(data.title)}</a> / <a href="global-sales-intro.html">책 소개</a> / <span aria-current="page">${ch.no}장</span></nav>
  <p class="gs-eyebrow">${esc(part.name)} · CHAPTER ${ch.no}</p><h1>${esc(ch.title)}</h1><p class="gs-lead">${esc(ch.oneLine)}</p></div></header>
  <div class="gs-wrap"><nav class="gs-chips" aria-label="장 이동">${list.map(x => `<a href="${CH(x.id)}"${x.id === ch.id ? ' aria-current="page"' : ''}>${x.no}</a>`).join('')}</nav>
  <section class="gs-section gs-summary wb-reading"><div><p class="gs-eyebrow">SUMMARY</p><h2>이 장의 이야기</h2>${ch.summary.map(s => `<p>${esc(s)}</p>`).join('')}${wb.story(w)}</div><aside><p class="gs-eyebrow">KEY LESSONS</p><h2>가져갈 것</h2><ul class="gs-lessons">${ch.lessons.map(s => `<li>${esc(s)}</li>`).join('')}</ul></aside></section>
  ${wb.diagram(w)}${wb.calculator(ch)}${wb.project(w,ch,fill)}
  <section class="gs-section" aria-labelledby="gs-practice"><p class="gs-eyebrow">PRACTICE</p><h2 id="gs-practice">실습 ${ch.exercises.length}개</h2>
  ${workbook ? `<p class="gs-note">${esc(workbook.disclaimer)}</p>` : ''}
  ${empty ? `<p class="gs-note">프롬프트의 <code>[우리 회사]</code> 같은 빈칸을 미리 채우려면 <a href="${HUB}#gs-ctx-title">내 회사 정보</a>를 먼저 입력하세요.</p>` : ''}
  ${ch.exercises.map((e, n) => `<article class="gs-ex" aria-labelledby="ex-${n}"><header><span class="gs-ex-no">실습 ${n + 1}</span><h3 id="ex-${n}">${esc(e.title)}</h3><span class="gs-time">약 ${e.minutes}분</span></header><p><b>목표</b> ${esc(e.goal)}</p>
  ${wb.lab(w,e,n,ch)}<div class="gs-prompt"><div class="gs-prompt-bar"><span>프롬프트 · ChatGPT나 Claude에 붙여 넣기</span><button type="button" class="gs-btn small" data-copy="${n}">복사</button></div><pre tabindex="0" id="prompt-${n}">${esc(fill(e.prompt))}</pre></div>
  <p class="gs-copy-status" id="copy-${n}" role="status" aria-live="polite"></p><p><b>산출물</b> ${esc(e.output)}</p>
  <fieldset class="gs-checks"><legend>스스로 확인하기</legend>${e.checks.map((s, j) => { const k = keyOf(ch.id, n, j); return `<label><input type="checkbox" data-key="${esc(k)}"${p[k] ? ' checked' : ''}> ${esc(s)}</label>`; }).join('')}</fieldset></article>`).join('')}
  <p class="gs-note">${esc(data.privacy)}</p></section>
  <nav class="gs-pager" aria-label="이전·다음 장">${prev ? `<a href="${CH(prev.id)}">← ${esc(label(prev))}</a>` : `<a href="${HUB}">← 책 소개와 목차</a>`}${next ? `<a href="${CH(next.id)}">${esc(label(next))} →</a>` : `<a href="${HUB}">책 소개와 목차 →</a>`}</nav></div>`;
  wb.bind(w,ch,root);
  root.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', async () => {
    const n = b.dataset.copy, s = document.getElementById('copy-' + n);
    try { await navigator.clipboard.writeText(document.getElementById('prompt-' + n).textContent); s.textContent = '프롬프트를 복사했습니다.'; }
    catch { s.textContent = '자동 복사를 쓸 수 없습니다. 프롬프트를 직접 선택해 복사해 주세요.'; }
  }));
  root.querySelectorAll('input[data-key]').forEach(box => box.addEventListener('change', () => { const all = progress(); if (box.checked) all[box.dataset.key] = 1; else delete all[box.dataset.key]; store.set('gsb-progress', all); }));
}

try {
  const res = await fetch('content/global-sales-book.json', {cache: 'no-cache'});
  if (!res.ok) throw new Error('load');
  const data = await res.json();
  if (!Array.isArray(data.chapters) || !data.chapters.length) throw new Error('empty');
  const workbook = await wb.loadWorkbook();
  if (kind === 'intro') wb.intro(data, root); else if (kind === 'chapter') chapter(data, new URLSearchParams(location.search).get('id'), workbook); else hub(data);
  if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
} catch {
  root.innerHTML = `<div class="gs-wrap gs-loading"><h1>내용을 불러오지 못했습니다.</h1><p>잠시 후 다시 시도해 주세요.</p><button type="button" class="gs-btn" id="gs-retry">다시 시도</button> <a href="learn.html">배움으로 돌아가기</a></div>`;
  document.getElementById('gs-retry').addEventListener('click', () => location.reload());
}

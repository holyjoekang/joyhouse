const root = document.getElementById('main');
const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let data;
function render(id) {
  const item = data.cases.find(c => c.id === id) || data.cases[0];
  root.innerHTML = `<header class="cb-hero"><div class="wrap"><p class="cb-eyebrow">JOYHOUSE / PRACTICE CASEBOOK</p><h1>좋은 구상을<br>실행 가능한 절차로.</h1><p class="cb-intro">문제를 정의하고, 작은 실행을 설계하고, 근거로 다음 단계를 결정합니다. 세 가지 예시를 우리 상황에 맞게 바꿔 사용하세요.</p><p class="cb-disclosure">${esc(data.status)}. 아래의 인원·횟수·기록은 설명을 위한 예시이며 검증된 실적이 아닙니다.</p><div class="cb-links"><a href="projects.html">대표 프로젝트</a><a href="validation.html">검증 현황</a><a href="mentoring.html">멘토링 방식</a></div></div></header>
  <div class="wrap cb-body"><nav class="cb-selector" aria-label="실행 설계 사례 선택">${data.cases.map((c,i)=>`<button type="button" data-case="${esc(c.id)}" aria-pressed="${c.id===item.id}"><small>0${i+1} / ${esc(c.project)}</small><strong>${esc(c.category)}</strong></button>`).join('')}</nav>
  <article aria-labelledby="case-title"><div class="cb-feature"><div><p class="cb-eyebrow">${esc(item.category)} · ${esc(item.project)}</p><h2 id="case-title">${esc(item.title)}</h2><p class="cb-intro">${esc(item.summary)}</p><span class="cb-status">${esc(data.status)}</span></div><figure><img src="${esc(item.image)}" alt="" width="800" height="520"><figcaption>주제 이해를 돕는 이미지 · 실제 수행 현장 아님</figcaption></figure></div>
  <section class="cb-context"><div><p class="cb-eyebrow">01 / CONTEXT</p><h3>시작해야 할 신호</h3><p>${esc(item.trigger)}</p></div><div><h3>먼저 풀 문제</h3><p>${esc(item.problem)}</p></div></section>
  <section class="cb-two"><div><p class="cb-eyebrow">02 / DISCOVERY</p><h3>답보다 먼저, 질문</h3><ul class="cb-questions">${item.questions.map(s=>`<li>${esc(s)}</li>`).join('')}</ul></div><div><p class="cb-eyebrow">03 / WORKFLOW</p><h3>작은 실행의 순서</h3><ol class="cb-steps">${item.workflow.map(s=>`<li>${esc(s)}</li>`).join('')}</ol></div></section>
  <section class="cb-deliverable"><div class="cb-deliverable-head"><div><p class="cb-eyebrow">04 / WORKING DOCUMENT</p><h3>${esc(item.deliverableTitle)}</h3><p>예시 값이 포함된 초안입니다. 다운로드 후 실제 상황으로 바꿔 사용하세요.</p></div><button type="button" id="download-template" class="cb-download">편집용 TXT 다운로드 ↓</button></div><div class="cb-table-scroll" tabindex="0" role="region" aria-label="${esc(item.deliverableTitle)} 예시 표"><table><caption>모든 행은 설명용 예시이며 실제 고객 기록이 아닙니다.</caption><thead><tr>${item.columns.map(s=>`<th scope="col">${esc(s)}</th>`).join('')}</tr></thead><tbody>${item.rows.map(row=>`<tr>${row.map(s=>`<td>${esc(s)}</td>`).join('')}</tr>`).join('')}</tbody></table></div><p id="download-status" role="status"></p><small>파일은 이 브라우저에서 생성됩니다. 입력·제출·전송 기능은 없습니다.</small></section>
  <section class="cb-two cb-evidence"><div><p class="cb-eyebrow">05 / PILOT MEASURES</p><h3>실행 후 무엇을 볼까요?</h3><ul>${item.measurements.map(s=>`<li>${esc(s)}</li>`).join('')}</ul></div><div><p class="cb-eyebrow">06 / EVIDENCE GATE</p><h3>성과라고 말하기 전</h3><p>${esc(item.evidence)}</p><h4>다음 단계의 판단</h4><p>${esc(item.decision)}</p></div></section>
  <footer class="cb-next"><h3>구상과 검증을 함께 살펴보세요</h3><div class="cb-links">${item.links.map(([name,url])=>`<a href="${esc(url)}">${esc(name)} →</a>`).join('')}<a href="projects.html">전체 프로젝트 →</a></div></footer></article></div>`;
  root.querySelectorAll('[data-case]').forEach(button => button.addEventListener('click', () => {
    const id = button.dataset.case;
    const url = new URL(location.href); url.searchParams.set('id', id); history.replaceState(null, '', url);
    render(id); root.querySelector(`[data-case="${id}"]`).focus();
  }));
  document.getElementById('download-template').addEventListener('click', () => {
    const body = [item.deliverableTitle, data.status, '이 문서는 예시 템플릿이며 실제 고객 성과가 아닙니다.', '', '작성자: [기입]', '작성일: [기입]', '대상과 범위: [기입]', '동의·개인정보 처리 기준: [기입]', '', '■ 설명용 예시', item.columns.join(' | '), ...item.rows.map(row=>row.join(' | ')), '', '■ 실제 실행 기록 — 아래 빈칸에 작성하세요', ...item.columns.map(s=>s+': [기입]'), '반대 증거·미해결 사항: [기입]', '관찰 기간·분모·측정 방법: [기입]', '근거 자료 위치와 접근권한: [기입]', '', '■ 파일럿 측정', ...item.measurements, '', '■ 성과 보고 전 필요한 증거', item.evidence, '', '결정: [계속 / 수정 / 보류]', '다음 행동·담당·기한: [기입]'].join('\n');
    const url=URL.createObjectURL(new Blob(['\uFEFF'+body],{type:'text/plain;charset=utf-8'}));
    const a=document.createElement('a'); a.href=url; a.download=`joyhouse-${item.id}-template.txt`; a.click(); setTimeout(()=>URL.revokeObjectURL(url),1000);
    document.getElementById('download-status').textContent='템플릿 다운로드를 요청했습니다. 다운로드 폴더에서 확인하세요.';
  });
}
try {
  const response=await fetch('content/casebook.json', {cache:'no-cache'});
  if(!response.ok) throw new Error('load'); data=await response.json();
  if(!Array.isArray(data.cases)||!data.cases.length) throw new Error('empty');
  render(new URLSearchParams(location.search).get('id'));
} catch(error) {
  root.innerHTML='<div class="wrap cb-loading"><h1>사례집을 불러오지 못했습니다.</h1><p>잠시 후 다시 시도하거나 프로젝트 목록을 확인해 주세요.</p><button type="button" id="retry-casebook">다시 시도</button> <a href="projects.html">대표 프로젝트</a></div>';
  document.getElementById('retry-casebook').addEventListener('click',()=>location.reload());
}

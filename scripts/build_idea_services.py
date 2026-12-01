"""Build the data-driven idea service showroom. Run from any working directory."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = {}
FILES['idea-service.html'] = r'''<!doctype html>
<html lang="ko"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>서비스 쇼룸 · Joyhouse</title>
<meta name="description" content="Joyhouse 아이디어의 서비스 구성과 이용 시나리오를 살펴보고 나에게 맞는 활용 제안서를 만들어 보세요.">
<link rel="icon" href="assets/site/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Noto+Serif+KR:wght@500;700&display=swap">
<link rel="stylesheet" href="assets/site/site.css"><link rel="stylesheet" href="assets/site/idea-service.css">
</head><body class="service-showroom">
<main id="main"><div class="svc-loading" role="status">서비스 소개를 준비하고 있습니다.</div></main>
<noscript><p>이 서비스 소개는 JavaScript가 필요합니다. <a href="ideas.html">아이디어 목록으로 이동</a></p></noscript>
<script type="module" src="assets/site/site.js"></script>
<script type="module" src="assets/site/idea-service.js"></script>
</body></html>
'''
FILES['assets/site/idea-service.js'] = r'''// Service pages are rendered from the canonical idea data, never duplicated business copy.
const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const photo = name => `assets/photos/${name}.webp`;
const profiles = {
  A: {label:'A LIFE WITH POSSIBILITIES', title:'다음 장을, 나답게.', accent:'#24594e', pale:'#e8f2ed', journey:[['나의 출발점 찾기','지금 필요한 변화와 경험, 참여할 수 있는 시간을 정리합니다.'],['나에게 맞는 방식 고르기','관심 있는 프로그램을 골라 작은 시범 참여부터 설계합니다.'],['일상에서 이어가기','실행 결과를 돌아보고 다음 활동과 연결합니다.']], prompt:'새롭게 시작하고 싶은 일이나 필요한 도움을 적어 주세요.', focus:['새로운 활동 시작','경험을 일로 연결','함께할 사람 만나기']},
  B: {label:'CONNECT BEYOND BORDERS', title:'경계를 넘어, 새로운 기회로.', accent:'#933e32', pale:'#f9eeea', journey:[['목적과 조건 정리','방문·교육·교류의 목적과 대상, 일정 조건을 먼저 정리합니다.'],['현지 연결 설계','필요한 파트너와 운영 범위를 확인하고 시범 계획을 만듭니다.'],['실행 후 다음 기회 찾기','현장 피드백을 정리해 후속 교류와 협력으로 이어갑니다.']], prompt:'연결하고 싶은 국가, 대상, 일정 또는 협력 목적을 적어 주세요.', focus:['현지 경험 설계','협력 파트너 탐색','교류 프로그램 기획']},
  C: {label:'A SMARTER WAY TO CONNECT', title:'좋은 상품과 시장을 잇다.', accent:'#254c82', pale:'#eaf0f9', journey:[['상품과 시장 살피기','품목, 거래 대상, 유통 과정에서 해결할 문제를 정리합니다.'],['작은 거래로 확인','샘플·시범 운영으로 수요와 비용, 운영 조건을 확인합니다.'],['반복 가능한 운영 만들기','거래 결과를 바탕으로 판매 채널과 공급 흐름을 개선합니다.']], prompt:'취급 상품, 목표 시장, 가장 먼저 해결할 유통 과제를 적어 주세요.', focus:['판매 채널 확장','운영 효율 개선','새로운 상품 검증']},
  D: {label:'LEARN. BUILD. APPLY.', title:'배운 기술이, 일의 변화로.', accent:'#3452a0', pale:'#edf0fc', journey:[['실제 과제 가져오기','현장에서 반복하는 일과 바꾸고 싶은 작업을 하나 고릅니다.'],['직접 만들며 익히기','현재 수준에 맞는 실습과 시범 적용으로 결과물을 구체화합니다.'],['업무에 연결하기','결과물을 현장에 적용하고 사용성·시간 절감 효과를 확인합니다.']], prompt:'교육 대상, 현재 도구, 자동화하거나 배우고 싶은 업무를 적어 주세요.', focus:['실무 역량 강화','업무 자동화 실습','조직 적용 계획']},
  E: {label:'ROOTED IN LOCAL VALUE', title:'지역의 가능성을, 더 큰 가치로.', accent:'#42603a', pale:'#edf2e9', journey:[['현장 자원 확인','원물·공간·생산 조건과 현재 운영의 어려움을 정리합니다.'],['시제품과 수요 확인','소규모 실험으로 품질, 고객 반응, 운영 조건을 검증합니다.'],['지속 가능한 판로 설계','검증 결과를 바탕으로 반복 생산과 판매 구조를 만듭니다.']], prompt:'원물이나 현장 조건, 생산 규모, 협력하고 싶은 내용을 적어 주세요.', focus:['원물 가치 높이기','시범 생산 설계','지속 가능한 판로']}
};

async function boot() {
  const response = await fetch('content/ideas.json', {cache:'no-cache'});
  if (!response.ok) throw new Error('idea data unavailable');
  const data = await response.json();
  const id = new URLSearchParams(location.search).get('id');
  const idea = data.ideas.find(item => item.id === id);
  const main = document.getElementById('main');
  if (!idea) {
    document.title = '서비스를 찾을 수 없습니다 · Joyhouse';
    main.innerHTML = '<section class="svc-section svc-container"><p class="svc-kicker">IDEA SHOWROOM</p><h1>서비스를 찾을 수 없습니다.</h1><p>아이디어 목록에서 관심 있는 서비스를 다시 선택해 주세요.</p><a class="svc-button" href="ideas.html">아이디어 둘러보기</a></section>';
    return;
  }
  const p = profiles[idea.theme] || profiles.A;
  const theme = data.themes[idea.theme];
  const canvasHref = `idea.html?id=${encodeURIComponent(idea.id)}`;
  let canonical = document.querySelector('link[rel="canonical"]');
  if (!canonical) { canonical = document.createElement('link'); canonical.rel = 'canonical'; document.head.append(canonical); }
  canonical.href = `https://holyjoekang.github.io/joyhouse/idea-service.html?id=${encodeURIComponent(idea.id)}`;
  document.title = `${idea.title} · 서비스 쇼룸 · Joyhouse`;
  document.querySelector('meta[name="description"]').content = idea.one;
  document.body.style.setProperty('--svc-accent', p.accent);
  document.body.style.setProperty('--svc-pale', p.pale);
  const table = item => `<article class="svc-table"><h3>${esc(item.title)}</h3><div class="svc-scroll" tabindex="0" role="region" aria-label="${esc(item.title)}"><table><thead><tr>${item.head.map(h=>`<th scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${item.rows.map(row=>`<tr>${row.map((cell,i)=>i?`<td>${esc(cell)}</td>`:`<th scope="row">${esc(cell)}</th>`).join('')}</tr>`).join('')}</tbody></table></div></article>`;
  const related = data.ideas.filter(item => item.theme === idea.theme && item.id !== idea.id).slice(0,3);
  main.innerHTML = `
  <div class="svc-context svc-container"><a href="ideas.html">아이디어</a><span>/</span><a href="${canvasHref}">사업 캔버스</a><span>/</span><span>서비스 쇼룸</span></div>
  <section class="svc-hero svc-container">
    <div class="svc-hero-copy"><p class="svc-kicker">${p.label}</p><h1>${esc(idea.title)}</h1><p class="svc-intro">${esc(idea.one)}</p><div class="svc-actions"><a class="svc-button" href="#explore">서비스 살펴보기</a><a class="svc-button svc-outline" href="#planner">나의 활용안 만들기</a></div><div class="svc-tags">${idea.tags.map(tag=>`<span>${esc(tag)}</span>`).join('')}</div></div>
    <figure class="svc-hero-image"><img src="${esc(photo(idea.img.hero))}" alt="${esc(idea.title)}의 서비스 주제를 보여주는 이미지" fetchpriority="high"><figcaption><span>${esc(theme.en)}</span><strong>${p.title}</strong></figcaption></figure>
  </section>
  <aside class="svc-concept svc-container"><strong>서비스 기획 쇼룸</strong><p>아이디어를 구체적인 이용 경험으로 보여주는 시안입니다. 현재 단계: ${esc(idea.stage)}. 아래 구성은 제안 내용이며, 신청·결제·실제 서비스 제공은 진행되지 않습니다.</p></aside>
  <section class="svc-section svc-container" id="explore">
    <div class="svc-heading"><div><p class="svc-kicker">THE OPPORTUNITY</p><h2>이런 고민에서 시작했습니다.</h2></div><p>${esc(idea.canvas.value)}</p></div>
    <div class="svc-problems">${idea.problem.map(item=>`<article><span class="svc-line"></span><p>${esc(item)}</p></article>`).join('')}</div>
    <div class="svc-audience"><h3>이런 분과 함께하고 싶습니다.</h3><ul>${idea.customers.map(item=>`<li>${esc(item)}</li>`).join('')}</ul></div>
  </section>
  <section class="svc-band" id="offering"><div class="svc-section svc-container">
    <div class="svc-heading"><div><p class="svc-kicker">DESIGNED FOR YOU</p><h2>구체적으로 무엇을 할 수 있을까요?</h2></div><p>관심 있는 구성을 선택하면 아래 활용안에 담을 수 있습니다.</p></div>
    <div class="svc-offers">${idea.solution.map((item,i)=>`<article class="svc-offer"><span class="svc-offer-label">${esc(idea.tags[i % idea.tags.length] || '서비스 구성')}</span><h3>${esc(item)}</h3><button class="svc-text-button" type="button" data-offer="${i}" aria-pressed="false">활용안에 선택</button></article>`).join('')}</div>
    ${(idea.details || []).length ? `<div class="svc-programs"><h2>서비스를 더 자세히</h2><p class="svc-caption">프로그램·상품 구성과 운영 조건은 사업 기획 단계의 제안입니다. 표의 금액은 확정 판매가가 아닙니다.</p>${idea.details.map(table).join('')}</div>` : ''}
  </div></section>
  <section class="svc-section svc-container svc-editorial"><figure><img src="${esc(photo(idea.img.body))}" alt="${esc(idea.title)} 관련 현장 이미지" loading="lazy"><figcaption>주제 이미지 · <a href="credits.html">사진 출처</a></figcaption></figure><div><p class="svc-kicker">OUR APPROACH</p><h2>이 아이디어만의 접근</h2><p class="svc-editorial-lead">${esc(idea.market.edge)}</p><div class="svc-value"><span>함께 만드는 관계</span><p>${esc(idea.canvas.rel)}</p></div><a class="svc-text-link" href="${canvasHref}">사업 모델과 검증 계획 보기</a></div></section>
  <section class="svc-section svc-container" id="journey"><div class="svc-heading"><div><p class="svc-kicker">YOUR JOURNEY</p><h2>시작은 작고 구체적으로.</h2></div><p>다음은 이 서비스를 활용하기 위한 제안 흐름입니다.</p></div><ol class="svc-journey">${p.journey.map(([title,body])=>`<li><h3>${title}</h3><p>${body}</p></li>`).join('')}</ol></section>
  <section class="svc-planner-band" id="planner"><div class="svc-section svc-container"><div class="svc-heading"><div><p class="svc-kicker">MAKE IT YOURS</p><h2>나의 활용안 만들기</h2></div><p>관심 내용을 정리해 상담·협력 검토에 쓸 수 있는 메모를 만들어 보세요. 입력 내용은 전송하거나 저장하지 않습니다.</p></div><div class="svc-planner-grid"><form id="svc-form"><label for="svc-customer">어떤 입장에서 살펴보고 계신가요?</label><select id="svc-customer">${idea.customers.map((customer,i)=>`<option value="${i}">${esc(customer)}</option>`).join('')}</select><label for="svc-offer">가장 관심 있는 구성</label><select id="svc-offer">${idea.solution.map((solution,i)=>`<option value="${i}">${esc(solution)}</option>`).join('')}</select><label for="svc-focus">지금의 우선순위</label><select id="svc-focus">${p.focus.map(focus=>`<option>${focus}</option>`).join('')}</select><label for="svc-note">추가로 정리할 내용 <span>(선택)</span></label><textarea id="svc-note" maxlength="1200" rows="4" placeholder="${p.prompt}"></textarea><button type="submit" class="svc-button">활용안 만들기</button></form><div class="svc-brief" aria-live="polite" aria-atomic="true"><p class="svc-kicker">YOUR SERVICE BRIEF</p><h3 id="svc-brief-title">관심에서 구체적인 계획으로</h3><div id="svc-brief-content"><p>왼쪽에서 대상과 구성을 선택하세요. 목표와 다음에 확인할 내용을 한 장의 메모로 정리해 드립니다.</p><ul><li>참여·협력 대상</li><li>선택한 서비스 구성</li><li>초기 검토 항목과 다음 단계</li></ul></div><button class="svc-button svc-outline" id="svc-download" type="button" hidden>활용안 내려받기</button></div></div></div></section>
  <section class="svc-section svc-container" id="questions"><div class="svc-heading"><div><p class="svc-kicker">BEFORE WE BEGIN</p><h2>시작하기 전에 확인할 것</h2></div><p>실제 참여나 도입에 앞서 확인해야 할 내용을 공개합니다.</p></div><div class="svc-faq"><details><summary>지금 신청하거나 구매할 수 있나요?</summary><p>현재 페이지는 서비스 기획을 소개하는 쇼룸입니다. 실제 예약·구매·신청을 접수하지 않습니다. 위의 활용안 만들기는 내용을 정리하는 브라우저 내 체험입니다.</p></details><details><summary>가격과 사업 진행 단계는 어디서 확인하나요?</summary><p>현재 단계는 ‘${esc(idea.stage)}’입니다. 수익 모델과 비용 가정, 추진 일정은 <a href="${canvasHref}">표준 사업 캔버스</a>에서 확인할 수 있습니다. 금액과 일정은 기획상의 추정치이며 확정 조건이 아닙니다.</p></details>${idea.risks.slice(0,4).map(([risk,check])=>`<details><summary>${esc(risk)}</summary><p><strong>검토 방향</strong> ${esc(check)}</p></details>`).join('')}</div></section>
  <section class="svc-next svc-container"><div><p class="svc-kicker">FROM IDEA TO POSSIBILITY</p><h2>아이디어의 다음 장을 살펴보세요.</h2><p>고객·수익 구조·실행 로드맵을 표준 사업 캔버스에서 확인할 수 있습니다.</p></div><a class="svc-button" href="${canvasHref}">사업 캔버스로 돌아가기</a></section>
  <section class="svc-section svc-container svc-related"><div class="svc-heading"><div><p class="svc-kicker">MORE POSSIBILITIES</p><h2>함께 살펴볼 아이디어</h2></div><a href="ideas.html">전체 아이디어 보기</a></div><div class="svc-related-grid">${related.map(item=>`<a href="idea.html?id=${encodeURIComponent(item.id)}"><img src="${esc(photo(item.img.hero))}" alt="" loading="lazy"><span>${esc(item.title)}</span><p>${esc(item.one)}</p></a>`).join('')}</div></section>`;

  const form = document.getElementById('svc-form');
  const offerSelect = document.getElementById('svc-offer');
  const offerButtons = [...document.querySelectorAll('[data-offer]')];
  const updateOffer = () => offerButtons.forEach(button => {
    const active = button.dataset.offer === offerSelect.value;
    button.setAttribute('aria-pressed', String(active));
    button.textContent = active ? '활용안에 선택됨' : '활용안에 선택';
  });
  offerButtons.forEach(button => button.addEventListener('click', () => {
    offerSelect.value = button.dataset.offer;
    updateOffer();
    document.getElementById('planner').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});
    offerSelect.focus({preventScroll:true});
  }));
  offerSelect.addEventListener('change', updateOffer);
  updateOffer();
  let brief = '';
  form.addEventListener('submit', event => {
    event.preventDefault();
    const customer = idea.customers[Number(document.getElementById('svc-customer').value)];
    const offer = idea.solution[Number(offerSelect.value)];
    const focus = document.getElementById('svc-focus').value;
    const note = document.getElementById('svc-note').value.trim();
    const checks = idea.risks.slice(0,3).map(([risk,check])=>`${risk}: ${check}`);
    document.getElementById('svc-brief-title').textContent = `${focus} 활용안`;
    document.getElementById('svc-brief-content').innerHTML = `<dl><dt>검토 대상</dt><dd>${esc(customer)}</dd><dt>선택한 구성</dt><dd>${esc(offer)}</dd><dt>우선순위</dt><dd>${esc(focus)}</dd>${note?`<dt>추가 메모</dt><dd>${esc(note)}</dd>`:''}</dl><h4>먼저 확인할 내용</h4><ul>${checks.map(check=>`<li>${esc(check)}</li>`).join('')}</ul><p class="svc-caption">다음 단계: 이 활용안을 바탕으로 대상·범위·일정·예산을 구체화하세요. 자동 추천이나 실제 서비스 접수 결과가 아닙니다.</p>`;
    brief = `${idea.title} — 나의 활용안\n\n검토 대상: ${customer}\n선택한 구성: ${offer}\n우선순위: ${focus}\n추가 메모: ${note || '없음'}\n\n먼저 확인할 내용\n${checks.map(check=>'- '+check).join('\n')}\n\n사업 캔버스: ${new URL(canvasHref,location.href).href}\n\n서비스 기획 검토용 메모입니다. 예약·신청·계약이 접수되지 않았습니다.\n`;
    document.getElementById('svc-download').hidden = false;
  });
  document.getElementById('svc-download').addEventListener('click', () => {
    if (!brief) return;
    const url = URL.createObjectURL(new Blob(['\ufeff',brief],{type:'text/plain;charset=utf-8'}));
    const link = document.createElement('a');
    link.href = url; link.download = `${idea.id}-service-brief.txt`;
    document.body.append(link); link.click(); link.remove();
    setTimeout(()=>URL.revokeObjectURL(url),1000);
  });
  main.querySelectorAll('img').forEach(image => image.addEventListener('error',()=>{image.style.visibility='hidden';}));
}
boot().catch(error=>{
  console.error(error);
  document.getElementById('main').innerHTML = '<section class="svc-section svc-container"><h1>서비스 정보를 불러오지 못했습니다.</h1><p>잠시 후 다시 시도하거나 아이디어 목록으로 돌아가 주세요.</p><a class="svc-button" href="ideas.html">아이디어 목록</a></section>';
});
'''
FILES['assets/site/idea-service.css'] = r'''/* Scoped service-showroom design; global Joyhouse header remains intact. */
.service-showroom{--svc-accent:#24594e;--svc-pale:#e8f2ed;background:#fff;color:#192c35;font-size:16px;line-height:1.8}
.service-showroom *{box-sizing:border-box}.service-showroom [hidden]{display:none!important}
.service-showroom main{overflow:hidden}.svc-container{width:min(1200px,calc(100% - 64px));margin-inline:auto}
.svc-context{display:flex;flex-wrap:wrap;gap:12px;padding-block:26px;color:#5c6b73;font-size:14px}
.svc-context a:hover{color:var(--svc-accent)}.svc-context span:last-child{font-weight:700}
.svc-hero{display:grid;grid-template-columns:1.04fr 1fr;gap:64px;align-items:center;padding-block:36px 64px}
.svc-kicker{color:var(--svc-accent);font-size:14px;font-weight:700;letter-spacing:.12em;margin:0 0 18px}
.svc-hero h1{font-family:'Noto Sans KR',sans-serif;font-size:clamp(2.4rem,4.1vw,4rem);line-height:1.26;letter-spacing:-.055em;margin:0 0 26px;word-break:keep-all;overflow-wrap:anywhere}
.svc-intro{font-size:1.15rem;line-height:1.9;color:#52616a;margin:0 0 32px;word-break:keep-all}
.svc-actions{display:flex;gap:12px;flex-wrap:wrap}.svc-button{display:inline-flex;justify-content:center;align-items:center;min-height:50px;padding:12px 22px;border:1px solid var(--svc-accent);background:var(--svc-accent);color:white;border-radius:7px;font:inherit;font-weight:700;cursor:pointer;text-decoration:none;line-height:1.5;transition:box-shadow .2s,transform .2s}
.svc-button:hover{box-shadow:0 7px 20px #14213d1c;transform:translateY(-2px)}.svc-outline{background:transparent;color:var(--svc-accent)}
.svc-tags{display:flex;gap:9px;flex-wrap:wrap;margin-top:28px}.svc-tags span{font-size:14px;background:var(--svc-pale);color:var(--svc-accent);padding:4px 12px;border-radius:30px}
.svc-hero-image{height:540px;position:relative;margin:0;background:var(--svc-accent);border-radius:8px 80px 8px 8px;overflow:hidden}
.svc-hero-image:after{content:'';position:absolute;inset:30% 0 0;background:linear-gradient(transparent,#0c2329dc);pointer-events:none}.svc-hero-image img{width:100%;height:100%;object-fit:cover}
.svc-hero-image figcaption{position:absolute;bottom:32px;left:32px;right:32px;z-index:1;color:white}.svc-hero-image figcaption span{display:block;font-size:14px;letter-spacing:.1em}.svc-hero-image strong{display:block;font-size:1.65rem;margin-top:8px;font-family:'Noto Serif KR',serif;word-break:keep-all}
.svc-concept{display:flex;align-items:flex-start;gap:24px;border-top:1px solid #dde4e8;border-bottom:1px solid #dde4e8;padding-block:20px;color:#52616a}.svc-concept strong{flex:0 0 auto;color:var(--svc-accent);font-size:14px;padding-top:3px}.svc-concept p{margin:0;font-size:14px;line-height:1.8}
.svc-section{padding-block:84px}.svc-heading{display:flex;align-items:end;justify-content:space-between;gap:42px;margin-bottom:36px}.svc-heading h2,.svc-editorial h2,.svc-next h2,.svc-programs h2{font-size:clamp(1.75rem,2.5vw,2.4rem);line-height:1.45;letter-spacing:-.04em;margin:0;word-break:keep-all}.svc-heading>p{max-width:400px;color:#52616a;margin:0}.svc-heading .svc-kicker{margin-bottom:10px}
.svc-problems{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px}.svc-problems article{border-top:2px solid #dbe4e6;padding-top:22px}.svc-problems p{font-size:1.1rem;margin:0;line-height:1.9}.svc-line{display:block;width:32px;height:3px;background:var(--svc-accent);margin-bottom:18px}
.svc-audience{margin-top:44px;padding:28px 32px;background:#f6f8fa;display:grid;grid-template-columns:1fr 2fr;gap:32px;border-radius:8px}.svc-audience h3{font-size:1.2rem;margin:0}.svc-audience ul{margin:0;padding-left:20px}.svc-audience li+li{margin-top:10px}
.svc-band{background:var(--svc-pale)}.svc-offers{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}.svc-offer{display:flex;flex-direction:column;align-items:start;background:#fff;padding:30px;border-radius:10px;box-shadow:0 10px 28px #14213d05;border:1px solid #14213d08}.svc-offer-label{font-size:14px;font-weight:700;color:var(--svc-accent);margin-bottom:22px}.svc-offer h3{font-size:1.15rem;line-height:1.8;letter-spacing:-.025em;margin:0 0 24px;font-weight:500;word-break:keep-all;overflow-wrap:anywhere}.svc-text-button{margin-top:auto;background:none;border:0;border-bottom:1px solid currentColor;color:var(--svc-accent);font:inherit;font-weight:700;padding:10px 0;cursor:pointer}.svc-text-button[aria-pressed=true]{border-bottom-width:3px}
.svc-programs{margin-top:56px}.svc-caption{font-size:14px;color:#566770}.svc-table{margin-top:30px;background:#fff;border-radius:10px;padding:26px}.svc-table h3{margin:0 0 18px;font-size:1.2rem}.svc-scroll{overflow-x:auto}.svc-table table{width:100%;border-collapse:collapse;font-size:16px;line-height:1.7}.svc-table th,.svc-table td{padding:14px 16px;text-align:left;border-bottom:1px solid #e1e7ea;min-width:110px}.svc-table thead th{background:#f3f6f8}.svc-table tbody th{font-weight:500}
.svc-editorial{display:grid;grid-template-columns:1fr 1fr;gap:72px;align-items:center}.svc-editorial figure{margin:0;background:var(--svc-pale);border-radius:8px;overflow:hidden}.svc-editorial img{width:100%;height:380px;object-fit:cover;display:block}.svc-editorial figcaption{font-size:14px;padding:8px 14px;color:#52616a}.svc-editorial-lead{font-size:1.16rem;line-height:1.95;margin:26px 0}.svc-value{border-left:3px solid var(--svc-accent);padding-left:20px;margin:24px 0}.svc-value span{font-size:14px;color:var(--svc-accent);font-weight:700}.svc-value p{margin:8px 0}.svc-text-link{color:var(--svc-accent);font-weight:700;border-bottom:1px solid currentColor;padding-bottom:4px}
.svc-journey{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;list-style:none;margin:0;padding:0;border-top:1px solid #dbe4e6}.svc-journey li{padding:32px;border-right:1px solid #dbe4e6}.svc-journey li:first-child{padding-left:0}.svc-journey li:last-child{border:0}.svc-journey h3{font-size:1.2rem;color:var(--svc-accent);margin:0 0 14px}.svc-journey p{margin:0;color:#52616a}
.svc-planner-band{background:#152b35;color:#fff}.svc-planner-band .svc-kicker{color:#a9d8d1}.svc-planner-band .svc-heading>p{color:#c1cfd5}.svc-planner-grid{display:grid;grid-template-columns:1fr 1fr;gap:48px}.svc-planner-grid form{display:flex;flex-direction:column;align-items:start}.svc-planner-grid label{display:block;margin:0 0 8px;font-weight:500}.svc-planner-grid label span{font-size:14px;font-weight:400;color:#c1cfd5}
.svc-planner-grid select,.svc-planner-grid textarea{width:100%;min-height:50px;background:#fff;color:#192c35;border:1px solid #adbdc5;border-radius:5px;padding:13px 38px 13px 14px;font:inherit;line-height:1.5;margin:0 0 23px}.svc-planner-grid select{appearance:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8' viewBox='0 0 12 8'%3E%3Cpath d='m1 1 5 5 5-5' fill='none' stroke='%23273943' stroke-width='2'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 14px center}.svc-planner-grid textarea{resize:vertical;padding-right:14px}.svc-planner-grid form>.svc-button{background:#e5f0ed;color:#193f38;border-color:#e5f0ed}
.svc-brief{background:#fff;color:#192c35;padding:34px;border-radius:8px;align-self:start;min-height:390px}.svc-brief .svc-kicker{color:var(--svc-accent)}.svc-brief h3{font-size:1.4rem;line-height:1.5;margin:0 0 24px}.svc-brief ul{padding-left:20px}.svc-brief li{margin-bottom:9px}.svc-brief dt{font-size:14px;color:var(--svc-accent);font-weight:700;margin-top:15px}.svc-brief dd{margin:4px 0 0;white-space:pre-wrap;overflow-wrap:anywhere}.svc-brief h4{margin:24px 0 8px}.svc-brief .svc-button{margin-top:16px}
.svc-faq{border-top:1px solid #dbe4e6}.svc-faq details{border-bottom:1px solid #dbe4e6;padding:20px 0}.svc-faq summary{cursor:pointer;font-weight:700;font-size:1.05rem;line-height:1.7;padding:5px 8px}.svc-faq details p{margin:14px 8px 8px;max-width:900px;color:#52616a}.svc-faq a{text-decoration:underline;color:var(--svc-accent)}
.svc-next{display:flex;align-items:center;justify-content:space-between;gap:32px;background:var(--svc-pale);padding:40px;border-radius:10px}.svc-next h2{font-size:1.6rem}.svc-next p:last-child{color:#52616a;margin-bottom:0}.svc-next .svc-button{flex-shrink:0}.svc-related-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}.svc-related-grid>a{display:block;border:1px solid #e1e7ea;border-radius:8px;overflow:hidden;text-decoration:none;transition:box-shadow .2s}.svc-related-grid>a:hover{box-shadow:0 10px 28px #14213d15}.svc-related-grid img{display:block;width:100%;height:190px;object-fit:cover;background:var(--svc-pale)}.svc-related-grid span{display:block;padding:22px 22px 0;font-size:1.1rem;font-weight:700;line-height:1.7}.svc-related-grid p{padding:0 22px 24px;font-size:16px;color:#52616a;margin:12px 0 0;line-height:1.8}.svc-loading{padding:100px 32px;text-align:center}.service-showroom :is(a,button,select,textarea,summary,[tabindex]):focus-visible{outline:3px solid #db9b24;outline-offset:5px}
@media(max-width:1000px){.svc-hero{gap:32px}.svc-hero-image{height:470px}.svc-heading{gap:24px}.svc-heading>p{max-width:320px}.svc-offers{grid-template-columns:repeat(2,minmax(0,1fr))}.svc-editorial{gap:36px}.svc-planner-grid{gap:28px}.svc-problems{gap:22px}.svc-next{align-items:start;flex-direction:column}}
@media(max-width:720px){.svc-container{width:calc(100% - 36px)}.svc-context{padding-block:20px}.svc-hero{grid-template-columns:1fr;padding-top:12px;gap:28px;padding-bottom:32px}.svc-hero h1{font-size:2.5rem}.svc-hero-image{height:360px;border-radius:6px 56px 6px 6px}.svc-hero-image figcaption{left:24px;bottom:24px}.svc-concept{display:block;padding-block:16px}.svc-concept p{margin-top:8px}.svc-section{padding-block:54px}.svc-heading{display:block;margin-bottom:26px}.svc-heading>p{max-width:none;margin-top:20px}.svc-problems,.svc-offers,.svc-editorial,.svc-planner-grid,.svc-related-grid{grid-template-columns:1fr}.svc-problems{gap:24px}.svc-audience{grid-template-columns:1fr;gap:16px;padding:24px;margin-top:28px}.svc-offer{padding:24px}.svc-offer-label{margin-bottom:12px}.svc-table{padding:18px}.svc-table th,.svc-table td{padding:12px}.svc-editorial{gap:28px}.svc-editorial img{height:290px}.svc-journey{grid-template-columns:1fr}.svc-journey li,.svc-journey li:first-child{padding:24px 0;border-right:0;border-bottom:1px solid #dbe4e6}.svc-brief{padding:24px;min-height:0}.svc-next{padding:28px}.svc-related-grid img{height:220px}.svc-planner-grid select{font-size:16px}.svc-actions .svc-button{flex:1}.svc-next .svc-button{white-space:normal}}
@media(prefers-reduced-motion:reduce){.service-showroom *{scroll-behavior:auto!important;transition:none!important}}
'''

for name, content in FILES.items():
    path = ROOT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')
    print(f'Built {name}')

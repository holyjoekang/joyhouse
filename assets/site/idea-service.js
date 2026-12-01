// Service pages are rendered from the canonical idea data, never duplicated business copy.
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

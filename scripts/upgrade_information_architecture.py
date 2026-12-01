"""Add a purpose-led visitor guide without replacing the Joyhouse visual identity."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = {
 'title':'찾는 목적에 맞춰, Joyhouse 둘러보기',
 'intro':'일과 사업의 경험, 직접 만든 도구, 삶의 기록을 한곳에서 만납니다. 처음 방문하셨다면 관심 있는 길부터 선택해 보세요.',
 'paths':[
  {'id':'work','title':'경험과 사업을 살펴보고 싶어요','text':'커리어와 전문 분야를 이해하고, 멘토링 방법론과 사업 아이디어를 검토합니다.','image':'assets/photos/coworking.webp','links':[{'href':'gallery.html#career','label':'커리어'},{'href':'mentoring.html','label':'멘토링'},{'href':'ideas.html','label':'사업 아이디어'}]},
  {'id':'tools','title':'직접 만든 도구를 써보고 싶어요','text':'AI 앱과 계산 도구를 찾아보고, 새로운 서비스의 시안을 체험합니다.','image':'assets/photos/ai-render.webp','links':[{'href':'studio.html#apps','label':'앱 모음'},{'href':'retirement-bridge.htm','label':'정년 시뮬레이션'},{'href':'making.html','label':'제작 과정'}]},
  {'id':'life','title':'삶의 기록을 천천히 읽고 싶어요','text':'책과 글, 여행과 중국 생활, 신앙과 앞으로의 비전을 따라갑니다.','image':'assets/photos/library-hall.webp','links':[{'href':'blog.html','label':'블로그'},{'href':'library.html','label':'서재'},{'href':'travel.html','label':'여행'}]}
 ],
 'entries':[
  ['gallery.html','커리어와 갤러리','work','공개 기록','삼성SDS에서 쌓은 커리어와 고흐 작품을 함께 살펴보는 입구.','경력 해외사업 소개'],
  ['china.html','중국관','work','공개 기록','중국 생활과 시장·문화에 관한 칼럼과 경험.','중국 글로벌 해외 영업'],
  ['mentoring.html','스타트업 멘토링','work','방법론','단계별 질문, 검증 과제와 멘토링 세션의 진행 방식을 검토.','창업 멘토 자문'],
  ['ideas.html','아이디어 랩','work','사업 구상','사업 캔버스에서 문제·고객·수익·검증 계획을 비교한 뒤 서비스 시안으로 이동.','창업 사업모델 캔버스'],
  ['idea.html?id=ieum-bridge','이음브릿지 · 다음성장','work','사업 구상','B2B 기술기업의 고객 확보와 사업화 지원 모델.','B2B 컨설팅 글로벌'],
  ['idea.html?id=simda-partners','심다 파트너스','work','사업 구상','경험과 네트워크를 다음 세대의 창업에 연결하는 파트너십.','투자 청년 멘토링'],
  ['studio.html#apps','AI 앱 모음','tools','도구 연결','직접 만든 앱을 목적에 따라 살펴보고 해당 도구로 이동.','앱 개발 AI'],
  ['retirement-bridge.htm','나의 정년 시뮬레이션','tools','계산 도구','입력한 가정을 바탕으로 은퇴 전후의 공백과 준비자금을 살펴보기.','은퇴 국민연금 자금 정년'],
  ['making.html','AI와 대화로 지은 집','tools','제작 기록','사이트 제작 절차와 방법, 앞으로의 확장 계획.','바이브코딩 개발 강의 교육'],
  ['idea.html?id=keep50plus','Keep50+','tools','서비스 시안','정년·경력·창업·배움·사회공헌을 연결하는 중장년 서비스 구상.','50플러스 AI 은퇴'],
  ['idea.html?id=senior-neighborhood-3d','라이프온 50+','tools','서비스 시안','취향과 위치를 바탕으로 생활 활동을 탐색하는 시제품.','동네 캘린더 개인화'],
  ['idea.html?id=oiso-daily100','오이소 OISO','tools','서비스 시안','10개 쇼핑몰에서 10개씩 고르는 일일 큐레이션 모델.','쇼핑 커머스 베스트셀러'],
  ['blog.html','50플러스 인사이트','life','공개 기록','오십 이후의 배움, 일상과 생각을 담은 글.','블로그 에세이 글쓰기'],
  ['library.html','나의 서재','life','공개 기록','독서의 기억과 최근 읽은 책을 모은 공간.','독서 책 서평'],
  ['travel.html','여행 지도','life','공개 기록','출장·주재·가족 여행으로 지나온 도시와 시간.','여행 지도 해외'],
  ['faith.html','말씀과 일','life','공개 기록','말씀 묵상과 성경 공부, 일터와 신앙을 연결한 노트.','성경 신앙 묵상'],
  ['vision.html','세 번째 30년','life','비전','축적한 경험을 나누고 다음 삶을 준비하는 방향.','나눔 인생 비전'],
  ['3d.html','3D Joyhouse','life','공간 체험','정원과 방을 직접 걸어보는 가상 공간. 일반 페이지에서도 같은 주제의 기록을 볼 수 있습니다.','3D 투어 정원'],
  ['credits.html','사진·그림 출처','life','이용 안내','사이트에 사용한 사진과 그림의 출처 확인.','저작권 이미지 크레딧']
 ],
 'principles':[
  ['도구와 시안을 구분합니다','도구 연결은 개별 앱으로 이동하는 입구입니다. 서비스 시안은 사업을 설명하고 사용 흐름을 시험하는 화면으로, 실제 신청·구매·계약을 뜻하지 않습니다.'],
  ['계획과 성과를 구분합니다','사업 캔버스의 매출·비용·목표는 계획상의 가정입니다. 검증된 성과와 확정된 거래 조건으로 해석하지 않습니다.'],
  ['협업은 구체적인 과제에서 시작합니다','검토할 문제, 대상 고객, 현재의 증거, 원하는 결과물을 정리하면 사업 아이디어와 멘토링 방법론을 더 실질적으로 활용할 수 있습니다.']
 ],
 'brief':[
  ['문제','누구의 어떤 불편을 해결하려고 하나요?'],['증거','고객 인터뷰·사용 기록·실험에서 무엇을 확인했나요?'],['범위','이번 검토에서 결정할 것과 제외할 것은 무엇인가요?'],['결과물','사업 가설, 고객 검증 계획, 실행 과제 중 무엇이 필요한가요?']
 ]
}

HTML = '''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>이용 안내 · 목적별 둘러보기 — Joyhouse</title><meta name="description" content="Joyhouse의 커리어·사업 아이디어·AI 도구·삶의 기록을 목적별로 찾아보는 이용 안내."><link rel="icon" href="assets/site/favicon.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Noto+Serif+KR:wght@500;700&display=swap"><link rel="stylesheet" href="assets/site/site.css"><link rel="stylesheet" href="assets/site/guide-page.css"></head><body><main id="main"><div data-guide="full"><section class="block"><div class="wrap"><h1>Joyhouse 이용 안내</h1><p>목적별 안내를 불러오고 있습니다.</p><a href="ideas.html">아이디어 랩</a> · <a href="studio.html">AI 작업실</a> · <a href="blog.html">블로그</a></div></section></div></main><script type="module" src="assets/site/site.js"></script><script type="module" src="assets/site/guide-page.js"></script></body></html>
'''
JS = r'''const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const nodes=[...document.querySelectorAll('[data-guide]')];
const links=path=>path.links.map(l=>`<a href="${esc(l.href)}">${esc(l.label)}</a>`).join('');
const cards=paths=>paths.map(p=>`<article class="jh-path"><img src="${esc(p.image)}" alt="" loading="lazy"><div><h3>${esc(p.title)}</h3><p>${esc(p.text)}</p><nav aria-label="${esc(p.title)}">${links(p)}</nav></div></article>`).join('');
async function render(){
 const res=await fetch('content/guide.json',{cache:'no-cache'});if(!res.ok)throw new Error('guide unavailable');const d=await res.json();
 for(const node of nodes){
  if(node.dataset.guide==='compact'){node.innerHTML=`<div class="wrap"><div class="sec-head"><div><span class="eyebrow">Find your way</span><h2>어떤 이야기부터 만나볼까요?</h2></div><a class="btn btn-line" href="guide.html">목적별 이용 안내</a></div><div class="jh-paths">${cards(d.paths)}</div></div>`;continue;}
  node.innerHTML=`<section class="jh-guide-hero"><div class="wrap"><p class="eyebrow">WELCOME TO JOYHOUSE</p><h1>${esc(d.title)}</h1><p class="lead">${esc(d.intro)}</p></div></section><section class="block"><div class="wrap"><div class="jh-paths">${cards(d.paths)}</div></div></section><section class="block alt" id="directory"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Directory</span><h2>필요한 공간 찾기</h2></div><p>공개 기록과 도구 연결, 사업 구상과 서비스 시안을 구분해 보세요.</p></div><div class="jh-guide-controls"><label for="guide-search">검색<input id="guide-search" type="search" placeholder="예: 멘토링, 은퇴, 중국, 독서" autocomplete="off"></label><label for="guide-category">관심 분야<select id="guide-category"><option value="all">전체</option><option value="work">경험과 사업</option><option value="tools">도구와 제작</option><option value="life">삶의 기록</option></select></label></div><p id="guide-count" class="muted" aria-live="polite"></p><div class="jh-directory" id="guide-results"></div></div></section><section class="block"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">How to read</span><h2>이 공간을 읽는 기준</h2></div></div><div class="jh-principles">${d.principles.map(([h,t])=>`<article><h3>${esc(h)}</h3><p>${esc(t)}</p></article>`).join('')}</div></div></section><section class="block alt"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">A useful starting point</span><h2>협업·멘토링 검토를 위한 네 가지 질문</h2></div><a class="btn btn-dark" href="mentoring.html">멘토링 방법론 보기</a></div><dl class="jh-brief">${d.brief.map(([h,t])=>`<div><dt>${esc(h)}</dt><dd>${esc(t)}</dd></div>`).join('')}</dl><p class="muted">이 안내는 별도의 신청이나 개인정보 입력을 요구하지 않습니다.</p></div></section>`;
  const search=node.querySelector('#guide-search'),category=node.querySelector('#guide-category'),result=node.querySelector('#guide-results'),count=node.querySelector('#guide-count');
  const update=()=>{const q=search.value.trim().toLocaleLowerCase('ko-KR'),group=category.value;const selected=d.entries.filter(e=>(group==='all'||e[2]===group)&&(!q||[e[1],e[3],e[4],e[5]].join(' ').toLocaleLowerCase('ko-KR').includes(q)));count.textContent=`${selected.length}개 공간`;result.innerHTML=selected.length?selected.map(([href,title,group,status,text])=>`<a class="jh-directory-card" href="${esc(href)}"><span class="jh-guide-status">${esc(status)}</span><h3>${esc(title)}</h3><p>${esc(text)}</p><span class="jh-guide-open">자세히 보기</span></a>`).join(''):'<p class="jh-guide-empty">일치하는 공간이 없습니다. 검색어를 줄이거나 관심 분야를 전체로 바꿔 주세요.</p>';};
  search.addEventListener('input',update);category.addEventListener('change',update);update();
 }
}
if(nodes.length)render().catch(()=>nodes.forEach(n=>{n.innerHTML='<div class="wrap"><p>이용 안내를 불러오지 못했습니다. 잠시 후 다시 시도해 주세요.</p><a href="studio.html">AI 작업실</a> · <a href="ideas.html">아이디어 랩</a> · <a href="blog.html">블로그</a></div>';}));
'''
CSS = '''.jh-guide-hero{padding:76px 0 36px;background:#14213d;color:#fff}.jh-guide-hero .eyebrow{color:#e8c88c}.jh-guide-hero h1{font-size:clamp(2rem,4.3vw,3.7rem);line-height:1.3;max-width:900px}.jh-guide-hero .lead{max-width:760px;color:#e4e9f1}.jh-paths{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}.jh-path{border:1px solid #dfe2e8;background:white;border-radius:12px;overflow:hidden}.jh-path>img{width:100%;height:170px;object-fit:cover}.jh-path>div{padding:24px}.jh-path h3{font-size:1.25rem;line-height:1.5;margin:0 0 12px}.jh-path p{color:#4a5263;font-size:1rem}.jh-path nav{display:flex;flex-wrap:wrap;gap:10px 18px;margin-top:22px}.jh-path nav a{font-size:1rem;text-decoration:underline;text-underline-offset:4px}.jh-guide-controls{display:grid;grid-template-columns:2fr 1fr;gap:20px;max-width:850px}.jh-guide-controls label{font-size:1rem;font-weight:700;display:grid;gap:8px}.jh-guide-controls input,.jh-guide-controls select{width:100%;min-height:50px;padding:10px 14px;border:1px solid #9da6b7;border-radius:7px;background:#fff;color:#14213d;font:inherit}.jh-directory{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}.jh-directory-card{display:flex;flex-direction:column;padding:24px;background:white;border:1px solid #dfe2e8;border-radius:10px;text-decoration:none;color:#14213d}.jh-directory-card:hover{border-color:#8c6d3d;box-shadow:0 8px 24px #14213d12}.jh-guide-status{font-size:.875rem;color:#4b5c76;font-weight:700}.jh-directory-card h3{font-size:1.22rem;margin:12px 0}.jh-directory-card p{font-size:1rem;color:#4a5263;margin:0 0 24px;flex:1}.jh-guide-open{font-size:.9rem;font-weight:700;color:#735526}.jh-principles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}.jh-principles article{border-top:3px solid #b08d57;padding-top:22px}.jh-principles h3{font-size:1.2rem}.jh-principles p{font-size:1rem;color:#4a5263}.jh-brief{display:grid;grid-template-columns:1fr 1fr;gap:18px}.jh-brief>div{padding:22px;background:white;border:1px solid #dfe2e8;border-radius:9px}.jh-brief dt{font-size:1.1rem;font-weight:700;margin-bottom:8px}.jh-brief dd{font-size:1rem;margin:0;color:#4a5263}.jh-studio-shortcuts{display:flex;gap:12px 24px;flex-wrap:wrap;padding:20px 0;border-bottom:1px solid #e2dfd7;font-size:1rem}.jh-studio-shortcuts a{text-decoration:underline;text-underline-offset:4px}.jh-studio-shortcuts strong{color:#14213d}.jh-guide-empty{grid-column:1/-1;padding:32px;background:#fff}.jh-path a:focus-visible,.jh-directory-card:focus-visible,.jh-guide-controls :focus-visible,.jh-studio-shortcuts a:focus-visible{outline:3px solid #996d24;outline-offset:4px}@media(max-width:900px){.jh-directory{grid-template-columns:repeat(2,minmax(0,1fr))}.jh-paths,.jh-principles{grid-template-columns:1fr}.jh-path{display:grid;grid-template-columns:220px 1fr}.jh-path>img{height:100%;min-height:220px}.jh-guide-hero{padding-top:48px}}@media(max-width:580px){.jh-path{display:block}.jh-path>img{height:170px;min-height:0}.jh-directory,.jh-guide-controls,.jh-brief{grid-template-columns:1fr}.jh-path>div,.jh-directory-card{padding:20px}.jh-guide-hero h1{font-size:2rem}}
'''

for name, text in [('guide.html',HTML),('assets/site/guide-page.js',JS),('assets/site/guide-page.css',CSS),('content/guide.json',json.dumps(DATA,ensure_ascii=False,indent=2)+'\n')]:
 path=ROOT/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text,encoding='utf-8')
for name in ['index.html','studio.html']:
 path=ROOT/name;text=path.read_text(encoding='utf-8')
 if 'assets/site/guide-page.css' not in text:text=text.replace('</head>','<link rel="stylesheet" href="assets/site/guide-page.css">\n</head>')
 if name=='index.html':
  if 'data-guide="compact"' not in text:text=text.replace('<section class="block house"','<section class="block" data-guide="compact" aria-label="목적별 둘러보기"></section>\n\n<section class="block house"',1)
  if 'assets/site/guide-page.js' not in text:text=text.replace('</body>','<script type="module" src="assets/site/guide-page.js"></script>\n</body>')
  text=text.replace('기억에 있는 책 782권과 최근 읽은 20권','독서의 기억과 최근 읽은 책').replace('직접 만든 AI 앱 11개와 커리어 30년','직접 만든 AI 앱과 커리어 30년')
 else:
  if 'jh-studio-shortcuts' not in text:text=text.replace('<!-- making -->','<div class="wrap"><nav class="jh-studio-shortcuts" aria-label="작업실 빠른 이동"><strong>바로 찾기</strong><a href="#apps">직접 만든 앱</a><a href="#mentoring-corner">멘토링</a><a href="#consulting">컨설팅</a><a href="ideas.html">사업 아이디어</a><a href="guide.html">전체 이용 안내</a></nav></div>\n<!-- making -->',1)
 path.write_text(text,encoding='utf-8')
print('Visitor guide added; homepage identity retained; studio shortcuts ready.')

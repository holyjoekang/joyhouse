import {escapeHTML as esc, safeHref, byId, buildSearchIndex, searchEntries, progressKey, parseProgress} from "./living-lab-core.js";
const root=document.getElementById("lab-app");
const page=document.body.dataset.labPage;
const link=(href,label,cls="lab-link")=>'<a class="'+cls+'" href="'+esc(safeHref(href))+'"'+(/^https?:/.test(href)?' target="_blank" rel="noopener noreferrer"':'')+'>'+esc(label)+(/^https?:/.test(href)?' ↗':'')+'</a>';
const tag=(text,cls="")=>'<span class="lab-badge '+cls+'">'+esc(text)+'</span>';
const expLink=id=>"experiment.html?id="+encodeURIComponent(id);
const lessonLink=id=>"lesson.html?id="+encodeURIComponent(id);
const heading=(eyebrow,title,description)=>'<header class="lab-page-heading"><p class="lab-eyebrow">'+esc(eyebrow)+'</p><h1>'+esc(title)+'</h1><p class="lab-lead">'+esc(description)+'</p></header>';
const sectionHead=(small,title,href,label)=>'<div class="lab-section-head"><div><p class="lab-eyebrow">'+esc(small)+'</p><h2>'+esc(title)+'</h2></div>'+(href?link(href,label):"")+'</div>';
const notice=text=>'<p class="lab-note">'+esc(text)+'</p>';
const image=(src,alt)=>'<img src="'+esc(src)+'" alt="'+esc(alt)+'" loading="lazy" width="800" height="500">';
async function getJSON(path) {
  const controller=new AbortController();const timer=setTimeout(()=>controller.abort(),12000);
  try {const r=await fetch(path,{signal:controller.signal,cache:"no-cache"});if(!r.ok)throw Error("HTTP "+r.status);return await r.json();} finally {clearTimeout(timer);}
}
let data,registry;
const projectCard=(p,mode="use")=>'<article class="lab-project">'+
  '<a class="lab-project-image" href="'+esc(safeHref(p.href))+'"'+(/^https?:/.test(p.href)?' target="_blank" rel="noopener noreferrer"':"")+'>'+image(p.image,p.title+'의 주제를 표현한 표지')+'</a>'+
  '<div class="lab-card-content"><div class="lab-tags">'+tag(p.status)+tag(p.tag,"plain")+'</div><h3>'+esc(p.title)+'</h3><p>'+esc(p.summary)+'</p>'+
  (mode==="learn"?'<dl class="lab-facts"><dt>제작 도구</dt><dd>'+p.tools.map(esc).join("<br>")+'</dd><dt>실행 방식</dt><dd>'+esc(p.runtime)+'</dd></dl>':'<p class="lab-runtime">'+esc(p.runtime)+'</p>')+
  '<div class="lab-card-actions">'+link(p.href,"체험하기","lab-link")+(p.experiment?link(expLink(p.experiment),"만드는 법","lab-link"):link("studio.html#apps","기존 앱 기록","lab-link"))+'</div>'+
  (mode==="learn"&&p.lesson?'<div class="lab-lesson-link">'+link(lessonLink(p.lesson),"관련 실습 따라 하기")+'</div>':"")+
  '<details class="lab-verify"><summary>확인 범위'+(p.verifiedAt?' · '+esc(p.verifiedAt):' · 점검 전')+'</summary><p>'+esc(p.verification)+'</p></details></div></article>';
const experimentCard=e=>'<article class="lab-experiment"><div class="lab-tags">'+tag(e.status,e.status==="진행 중"?"active":"")+tag(e.topic,"plain")+'</div><h3>'+link(expLink(e.id),e.title)+'</h3><p>'+esc(e.summary)+'</p><div class="lab-card-foot"><span>'+esc(e.date)+' · '+(e.status==="준비 중"?"계획 등록":"기록 갱신")+'</span>'+link(expLink(e.id),"실험 노트 →")+'</div></article>';
const lessonCard=l=>'<article class="lab-lesson-card"><span class="lab-eyebrow">'+esc(l.level)+' · '+l.minutes+'분 실습 목표</span><h3>'+link(lessonLink(l.id),l.title)+'</h3><p>'+esc(l.summary)+'</p><div class="lab-card-foot"><span>'+l.steps.length+'단계 · 요청문 포함</span>'+link(lessonLink(l.id),"따라 해보기 →")+'</div></article>';
function modeControl() {return '<div class="lab-mode" role="group" aria-label="프로젝트 보기 방식"><button type="button" data-mode="use" aria-pressed="true">체험하기</button><button type="button" data-mode="learn" aria-pressed="false">만드는 법</button></div>';}
function setupProjects(items,host,filter) {
  let mode="use";const render=()=>{
    const value=filter?.value||"all";
    const filtered=items.filter(p=>value==="all"||p.status===value);
    host.innerHTML=filtered.map(p=>projectCard(p,mode)).join("")||notice("해당하는 프로젝트가 없습니다.");
    const count=document.getElementById("project-count");if(count)count.textContent=filtered.length+"개 프로젝트";
  };
  document.querySelectorAll("[data-mode]").forEach(b=>b.addEventListener("click",()=>{
    mode=b.dataset.mode;document.querySelectorAll("[data-mode]").forEach(v=>v.setAttribute("aria-pressed",String(v===b)));render();
  }));
  filter?.addEventListener("change",render);render();
}
function home() {
  const current=data.experiments[0];
  root.innerHTML='<section class="lab-home-hero"><div class="lab-hero-copy"><p class="lab-eyebrow">JOE KANG’S LIVING AI LAB</p><h1>ChatGPT·Claude와 함께,<br><em>삶과 일을 계속<br>업그레이드합니다.</em></h1><p class="lab-lead">'+esc(data.description)+'</p><div class="lab-actions">'+link("lab.html","AI 실험 둘러보기","lab-button")+link("learn.html","만드는 과정 배우기","lab-button secondary")+'</div><p class="lab-byline">기획과 최종 판단은 강신조가,<br class="lab-mobile-break"> 제작과 탐구는 ChatGPT·Claude와 함께합니다.</p></div>'+
  '<aside class="lab-hero-art"><img src="assets/photos/garden-pond.webp" width="800" height="900" alt="궁궐과 정원에서 시작된 Joyhouse의 공간" fetchpriority="high"><div class="lab-art-caption"><span>경험이 실험이 되고,<br>실험이 배움이 되는 집.</span>'+link("3d.html","집 둘러보기 ↗")+'</div></aside></section>'+
  '<div class="lab-principles"><p><b>배움</b><span>질문하고 실험합니다.</span></p><p><b>채움</b><span>직접 쓰고 고칩니다.</span></p><p><b>나눔</b><span>다시 만들 수 있게 공개합니다.</span></p></div>'+
  '<section class="lab-section lab-current">'+sectionHead("IN THE LAB","지금, 이 집을 다시 설계합니다.","updates.html","변화의 기록 →")+'<div class="lab-current-grid"><div><div class="lab-tags">'+tag(current.status,"active")+tag(current.date,"plain")+'</div><h3>'+esc(current.title)+'</h3><p>'+esc(current.question)+'</p>'+link(expLink(current.id),"문제부터 개선 과정까지 →")+'</div><div class="lab-current-note"><span class="lab-note-index">01</span><p>사람이 방향을 정하고<br>AI와 만들고 검토하고<br><strong>배운 것을 다음 사람에게.</strong></p></div></div></section>'+
  '<section class="lab-section" id="projects">'+sectionHead("SELECTED WORK","직접 쓰는 것에서 시작합니다.","work.html","프로젝트 모두 보기 →")+modeControl()+'<div class="lab-project-grid" id="home-projects"></div></section>'+
  '<section class="lab-section lab-tinted">'+sectionHead("LEARN BY DOING","나의 문제로, 작게 시작해 보세요.","learn.html","배움 둘러보기 →")+'<div class="lab-three">'+data.lessons.map(lessonCard).join("")+'</div></section>'+
  '<section class="lab-section" id="house">'+sectionHead("A HOUSE OF STORIES","실험의 재료는 삶 속에 있습니다.","journal.html","기록의 방으로 →")+'<div class="lab-room-grid">'+data.rooms.slice(0,4).map(roomCard).join("")+'</div><div class="lab-map-links">'+link("sitemap.html","수채화 지도로 둘러보기")+link("3d.html","3D 정원과 집 걷기")+'</div></section>'+
  '<section class="lab-person"><div><p class="lab-eyebrow">JOE KANG · 강신조</p><h2>배우고, 채우고,<br>다음 사람에게 나눕니다.</h2></div><div><p>해외사업과 멘토링, 책과 여행에서 얻은 경험을 AI와 연결합니다. Joyhouse는 그 질문과 시행착오가 계속 쌓이는 개인의 공간입니다.</p>'+link("about.html","집주인과 지금 하는 일 →")+'</div></section>';
  setupProjects(data.projects.filter(p=>p.featured),document.getElementById("home-projects"));
}
function work() {
  root.innerHTML=heading("PROJECTS","직접 만들고, 써보고, 고칩니다.","서비스의 결과와 제작 과정을 함께 살펴보세요. 프로젝트마다 운영 상태와 확인 범위를 표시합니다.")+
  '<div class="lab-toolbar">'+modeControl()+'<label>상태 <select id="project-filter"><option value="all">전체</option>'+[...new Set(data.projects.map(p=>p.status))].map(s=>'<option>'+esc(s)+'</option>').join("")+'</select></label><span id="project-count" role="status"></span></div>'+
  '<div class="lab-project-grid" id="project-results"></div>'+
  '<section class="lab-section">'+sectionHead("KEEP EXPLORING","사업과 경험으로 더 깊이")+'<div class="lab-link-cards">'+[['studio.html#apps','기존 앱과 작업실','개별 앱·경력·멘토링·컨설팅의 기록'],['projects.html','대표 사업 포트폴리오','사업별 고객과 제공 범위'],['ideas.html','사업 아이디어','문제·고객·수익·검증 계획'],['validation.html','검증 대장','가정에서 확인된 사실로']].map(([href,title,text])=>'<article><h3>'+link(href,title)+'</h3><p>'+esc(text)+'</p></article>').join("")+'</div></section>'+
  notice("제작에 사용한 AI와 서비스 실행 방식은 서로 다릅니다. 이 목록은 모든 서비스가 실시간 AI를 호출하거나 운영 성과가 검증되었다는 뜻이 아닙니다.");
  setupProjects(data.projects,document.getElementById("project-results"),document.getElementById("project-filter"));
}
const roomCard=r=>'<a class="lab-room" href="'+esc(safeHref(r.href))+'">'+image(r.image,"")+'<div><h3>'+esc(r.title)+'</h3><p>'+esc(r.summary)+'</p><span>기록 읽기 →</span></div></a>';
function journal() {
  root.innerHTML=heading("JOURNAL","삶의 기록이, 새로운 질문이 됩니다.","읽고, 걷고, 만나고, 일하며 쌓인 기록. AI 실험의 출발점이 되는 강신조의 이야기를 만납니다.")+
  '<div class="lab-room-grid journal-grid">'+data.rooms.map(roomCard).join("")+'</div>'+
  '<section class="lab-map-banner"><div><p class="lab-eyebrow">EXPLORE THE HOUSE</p><h2>나에게 맞는 길로 둘러보세요.</h2><p>수채화 지도에서 방을 찾거나 3D 정원을 걸어볼 수 있습니다.</p><div class="lab-actions">'+link("sitemap.html","수채화 사이트맵","lab-button")+link("3d.html","3D 투어","lab-button secondary")+'</div></div>'+image("assets/photos/palace-roofs.webp","궁궐의 기와지붕")+'</section>';
}
function lab() {
  root.innerHTML=heading("AI EXPERIMENTS","새로운 기술을, 내 삶의 문제에.","ChatGPT·Claude를 지속적으로 활용해 만들고 비교합니다. 성공한 결과와 아직 모르는 것, 다음 검증을 함께 남깁니다.")+
  '<div class="lab-toolbar"><div class="lab-mode" role="group" aria-label="실험 상태">'+["전체","진행 중","준비 중"].map((s,i)=>'<button type="button" data-exp-filter="'+esc(s)+'" aria-pressed="'+(i===0)+'">'+esc(s)+'</button>').join("")+'</div><span id="experiment-count" role="status"></span></div><div class="lab-two" id="experiment-results"></div>'+
  '<section class="lab-section" id="radar">'+sectionHead("AI RADAR","관찰하고, 시험하고, 선택합니다.")+'<p class="lab-section-intro">공식 문서와 직접 적용한 기록을 연결합니다. 관찰 항목은 기능의 도입이나 효과가 검증되었다는 뜻이 아닙니다.</p><div class="lab-radar">'+data.radar.map(r=>'<article><div>'+tag(r.status,r.status==="채택"?"active":"")+'<h3>'+esc(r.title)+'</h3><p>'+esc(r.summary)+'</p></div><div>'+link(r.source,r.sourceLabel)+(r.experiment?link(expLink(r.experiment),"연결된 실험 →"):"")+'<small>문서 확인 '+esc(r.checkedAt)+'</small></div></article>').join("")+'</div></section>'+
  '<section class="lab-section lab-tinted">'+sectionHead("WORKING AGREEMENT","AI와 일하는 우리의 기준")+'<div class="lab-three"><article><span class="lab-step-no">01</span><h3>사람이 문제를 정합니다.</h3><p>문제·성공 기준·공개 범위를 먼저 정하고, 최종 결과를 판단합니다.</p></article><article><span class="lab-step-no">02</span><h3>기여를 정확히 남깁니다.</h3><p>제품과 도구, 확인 가능한 모델, 입력과 산출물을 구분해 기록합니다.</p></article><article><span class="lab-step-no">03</span><h3>검증 뒤에 배웁니다.</h3><p>다른 AI의 검토와 실제 실행 확인을 함께 사용하고, 실패도 기록합니다.</p></article></div></section>';
  const render=status=>{const items=data.experiments.filter(e=>status==="전체"||e.status===status);document.getElementById("experiment-results").innerHTML=items.map(experimentCard).join("");document.getElementById("experiment-count").textContent=items.length+"개 실험";};
  document.querySelectorAll("[data-exp-filter]").forEach(b=>b.addEventListener("click",()=>{document.querySelectorAll("[data-exp-filter]").forEach(v=>v.setAttribute("aria-pressed",String(v===b)));render(b.dataset.expFilter);}));
  render("전체");
}
function notFound(kind,href) {root.innerHTML=heading("NOT FOUND",kind+"을 찾을 수 없습니다.","주소가 바뀌었거나 아직 공개되지 않은 기록입니다.")+link(href,"목록에서 다시 찾기","lab-button");}
function detailMeta(item,kind) {
 const url=new URL(kind+".html?id="+encodeURIComponent(item.id),"https://holyjoekang.github.io/joyhouse/").href;
 document.querySelector('link[rel="canonical"]')?.setAttribute("href",url);
 document.querySelector('meta[name="description"]')?.setAttribute("content",item.summary);
 document.querySelector('meta[property="og:url"]')?.setAttribute("content",url);
 document.querySelector('meta[property="og:title"]')?.setAttribute("content",item.title+" · Joyhouse");
 document.querySelector('meta[property="og:description"]')?.setAttribute("content",item.summary);
}
function experiment() {
  const item=byId(data.experiments,new URLSearchParams(location.search).get("id"));
  if(!item){notFound("실험","lab.html");return;}
  document.title=item.title+" · AI 실험실 — Joyhouse";detailMeta(item,"experiment");
  root.innerHTML='<p class="lab-breadcrumb">'+link("lab.html","AI 실험실")+' / 실험 노트</p>'+heading(item.topic,item.title,item.summary)+
  '<div class="lab-tags">'+tag(item.status,item.status==="진행 중"?"active":"")+tag(item.date+" · 기록 갱신","plain")+'</div>'+
  '<div class="lab-detail-layout"><article class="lab-reading"><section><h2>시작한 질문</h2><p class="lab-question">'+esc(item.question)+'</p></section>'+
  (item.before?'<section><h2>무엇이 달라지나요?</h2><div class="lab-compare"><article><span>이전</span><h3>'+esc(item.before.title)+'</h3><p>'+esc(item.before.text)+'</p></article><article><span>이번 개편</span><h3>'+esc(item.after.title)+'</h3><p>'+esc(item.after.text)+'</p></article></div></section>':"")+
  '<section><h2>실험 방법</h2><ol class="lab-method">'+item.method.map(m=>'<li>'+esc(m)+'</li>').join("")+'</ol></section>'+
  '<section><h2>'+(item.result.length?"현재까지의 결과":"실행 결과")+'</h2>'+(item.result.length?'<ul>'+item.result.map(r=>'<li>'+esc(r)+'</li>').join("")+'</ul>':notice("실행 전입니다. 결과는 실제로 시험한 뒤 추가합니다."))+'</section>'+
  (item.metrics.length?'<section><h2>확인할 기준</h2><div class="lab-metrics">'+item.metrics.map(m=>'<article><h3>'+esc(m.label)+'</h3><p>'+esc(m.target)+'</p>'+tag(m.observed??"미측정")+'</article>').join("")+'</div>'+notice("목표와 관측값을 구분합니다. 목표가 달성되었다는 뜻은 아닙니다.")+'</section>':"")+
  '<section><h2>한계와 사람의 판단</h2><ul>'+item.limitations.map(t=>'<li>'+esc(t)+'</li>').join("")+'</ul></section>'+
  '<section class="lab-next"><p class="lab-eyebrow">NEXT QUESTION</p><h2>다음에는</h2><p>'+esc(item.next)+'</p></section></article>'+
  '<aside class="lab-evidence"><h2>실험 정보</h2><dl><dt>도구·기여</dt><dd>'+(item.tools.length?item.tools.map(esc).join("<br>"):"실행 전 · 도구 기록 예정")+'</dd><dt>실행 모델</dt><dd>'+esc(item.model??"미기록")+'</dd><dt>시간·비용</dt><dd>미측정</dd><dt>기록 책임</dt><dd>강신조 · Joyhouse</dd></dl>'+
  '<h3>연결된 프로젝트</h3>'+item.projects.map(id=>byId(data.projects,id)).filter(Boolean).map(p=>link(p.href,p.title)).join("")+
  '<h3>참고 기록</h3>'+(item.sources.length?item.sources.map(s=>link(s.href,s.label)).join(""):"<p>실행 시 출처를 기록합니다.</p>")+
  '<h3>함께 배워 보기</h3>'+data.lessons.filter(l=>l.experiment===item.id).map(l=>link(lessonLink(l.id),l.title)).join("")+
  '<a class="lab-link" href="downloads/experiment-template.md" download>실험 기록 양식 받기 ↓</a></aside></div>';
}
function learn() {
  root.innerHTML=heading("LEARN BY DOING","쓰는 사람에서, 만드는 사람으로.","Joyhouse의 실제 문제를 따라가며 AI와 일하는 방법을 배웁니다. 준비물과 예제, 요청문, 확인 기준을 한곳에 모았습니다.")+
  '<div class="lab-three">'+data.lessons.map(lessonCard).join("")+'</div>'+
  '<section class="lab-section lab-learning-path">'+sectionHead("YOUR NEXT STEP","내 속도로 깊어지는 배움")+'<ol><li><b>10분 · 이해</b><p>문제와 결과, 실패에서 배운 점을 읽습니다.</p>'+link(expLink("living-lab"),"개편 사례 읽기")+'</li><li><b>30분 · 실습</b><p>예제와 요청문으로 작은 결과물을 만듭니다.</p>'+link(lessonLink("my-first-lab"),"첫 실습 시작")+'</li><li><b>90분 · 워크숍</b><p>문제 정의·제작·검토·공유의 흐름을 적용합니다.</p>'+link("downloads/workshop-guide.md","진행 가이드 받기 ↓")+'</li></ol></section>'+
  '<section class="lab-section lab-tinted">'+sectionHead("TEACH & SHARE","강의에서도 바로 따라갈 수 있게")+'<p>각 수업에서 강의 보기를 켜면 큰 글씨로 단계를 진행할 수 있습니다. 예제 자료와 체크리스트를 내려받아 네트워크 연결이 어려울 때도 활용하세요.</p>'+notice("표시된 시간은 실습 목표입니다. 계정 준비와 숙련도에 따라 달라지며, 아직 수강생 완주율을 측정하지 않았습니다.")+
  '<div class="lab-actions">'+link("making.html","초기 제작 이야기","lab-button secondary")+link("downloads/experiment-template.md","실험 기록 양식 ↓","lab-button secondary")+'</div></section>';
}
function lesson() {
  const item=byId(data.lessons,new URLSearchParams(location.search).get("id"));
  if(!item){notFound("수업","learn.html");return;}
  document.title=item.title+" · 배움 — Joyhouse";detailMeta(item,"lesson");
  let saved=null;try{saved=localStorage.getItem(progressKey(item.id));}catch{}
  const progress=parseProgress(saved,item.steps.length);
  root.innerHTML='<p class="lab-breadcrumb">'+link("learn.html","배움")+' / '+esc(item.level)+'</p>'+heading("HANDS-ON · "+item.minutes+"분 실습 목표",item.title,item.summary)+
  '<div class="lab-lesson-tools"><button type="button" id="present-mode" aria-pressed="false">강의 보기</button><button type="button" id="print-lesson">인쇄</button><a href="downloads/'+esc(item.id)+'.md" download>실습 자료 ↓</a><span role="status" id="lesson-progress"></span></div>'+
  '<div class="lab-detail-layout"><article class="lab-reading"><section><h2>준비물</h2><ul>'+item.prerequisites.map(p=>'<li>'+esc(p)+'</li>').join("")+'</ul>'+notice("이 페이지는 AI를 자동 호출하지 않습니다. 요청문과 예제를 복사해 사용 중인 도구에 전달하세요. 개인·고객의 비공개 자료는 예제로 사용하지 않습니다.")+'</section>'+
  '<section class="lab-example"><h2>시작할 예제</h2><pre id="lesson-sample">'+esc(item.sample)+'</pre><button type="button" data-copy="lesson-sample">예제 복사</button></section>'+
  item.steps.map((s,i)=>'<section class="lab-lesson-step" id="step-'+i+'"><p class="lab-eyebrow">STEP '+(i+1)+' / '+item.steps.length+'</p><h2>'+esc(s.title)+'</h2><p>'+esc(s.text)+'</p><div class="lab-prompt"><div><strong>AI에게 전달할 요청문</strong><button type="button" data-copy="prompt-'+i+'">복사</button></div><pre id="prompt-'+i+'">'+esc(s.prompt)+'</pre></div><label class="lab-check"><input type="checkbox" data-step="'+i+'"'+(progress[i]?" checked":"")+'><span>'+esc(s.check)+'</span></label>'+(i<item.steps.length-1?link("#step-"+(i+1),"다음 단계 →"):'<p class="lab-done">결과물과 배운 점을 남기면 이번 실습이 완성됩니다.</p>')+'</section>').join("")+
  '<section><h2>내 문제에 적용해 보기</h2><p>예제의 상황을 자신의 문제로 바꾸고, 입력·도구·날짜·결과·검토 내용을 기록해 보세요.</p>'+link(expLink(item.experiment),"연결된 실험 읽기 →")+'</section></article>'+
  '<aside class="lab-evidence"><h2>실습 순서</h2><nav aria-label="실습 단계">'+item.steps.map((s,i)=>link("#step-"+i,(i+1)+". "+s.title)).join("")+'</nav><p>체크한 진행 상황은 이 브라우저에만 저장됩니다. 계정 간 동기화나 제출은 없습니다.</p><button type="button" id="reset-progress">진행 체크 초기화</button><p id="storage-note" role="status"></p></aside></div><p id="copy-status" class="lab-copy-status" role="status" aria-live="polite"></p>';
  const update=()=>{document.getElementById("lesson-progress").textContent=progress.filter(Boolean).length+" / "+progress.length+"단계 확인";};update();
  document.querySelectorAll("[data-step]").forEach(box=>box.addEventListener("change",()=>{progress[Number(box.dataset.step)]=box.checked;try{localStorage.setItem(progressKey(item.id),JSON.stringify(progress));}catch{document.getElementById("storage-note").textContent="저장할 수 없어 현재 화면에서만 체크가 유지됩니다.";}update();}));
  document.getElementById("reset-progress").addEventListener("click",()=>{progress.fill(false);document.querySelectorAll("[data-step]").forEach(b=>b.checked=false);try{localStorage.removeItem(progressKey(item.id));}catch{}update();});
  document.getElementById("present-mode").addEventListener("click",e=>{const on=document.body.classList.toggle("lab-presenting");e.currentTarget.setAttribute("aria-pressed",String(on));e.currentTarget.textContent=on?"강의 보기 종료":"강의 보기";});
  document.getElementById("print-lesson").addEventListener("click",()=>window.print());
  document.querySelectorAll("[data-copy]").forEach(b=>b.addEventListener("click",async()=>{try{if(!navigator.clipboard)throw Error();await navigator.clipboard.writeText(document.getElementById(b.dataset.copy).textContent);document.getElementById("copy-status").textContent="복사했습니다. 사용 중인 AI 도구에 붙여 넣으세요.";}catch{const el=document.getElementById(b.dataset.copy);const sel=window.getSelection();const range=document.createRange();range.selectNodeContents(el);sel.removeAllRanges();sel.addRange(range);document.getElementById("copy-status").textContent="자동 복사를 사용할 수 없습니다. 선택된 문장을 직접 복사하세요.";}}));
}
function about() {
  root.innerHTML=heading("ABOUT JOE KANG","배움 · 채움 · 나눔","경험을 쌓는 시간을 지나, 경험이 다음 사람의 가능성이 되도록 나누고 싶습니다.")+
  '<section class="lab-about-grid"><div>'+image("assets/photos/desk-notebook.webp","배움과 기록을 상징하는 노트")+'</div><article><p class="lab-eyebrow">강신조 · JOE KANG</p><h2>경험에서 질문을 찾고,<br>AI와 함께 답을 만듭니다.</h2><p>삼성SDS에서 해외사업과 중국 시장, 기술과 물류의 현장을 경험했습니다. 책을 읽고, 여행하며, 창업가와 대화하는 시간에도 새로운 질문을 만납니다.</p><p>Joyhouse는 그 경험을 ChatGPT·Claude와 연결하는 개인 실험장입니다. 필요한 도구를 만들고 직접 써보며, 시행착오를 교육 사례로 남깁니다.</p>'+link("gallery.html#career","커리어의 일곱 장면 →")+'</article></section>'+
  '<section class="lab-section lab-tinted" id="now">'+sectionHead("NOW · "+data.updatedAt,"지금 집중하는 것")+'<div class="lab-three"><article><h3>실험을 기록하기</h3><p>결과뿐 아니라 입력·도구·검증·사람의 판단까지 남깁니다.</p>'+link("lab.html","실험실 →")+'</article><article><h3>배움을 나누기</h3><p>AI를 처음 쓰는 사람도 따라 할 수 있는 작은 실습을 만듭니다.</p>'+link("learn.html","배움 →")+'</article><article><h3>다음 30년 준비하기</h3><p>현장의 경험을 다음 세대와 사회에 연결하는 길을 찾습니다.</p>'+link("vision.html","비전 →")+'</article></div></section>'+
  '<section class="lab-section lab-reading"><h2>이 집을 함께 만드는 방법</h2><p>강신조가 목적과 우선순위를 정하고 최종 결과를 판단합니다. ChatGPT·Claude는 탐구·설계·제작·검토를 돕습니다. 실험마다 실제로 사용한 도구를 구분하며, 정확한 모델이나 성과를 확인하지 못했을 때는 추측하지 않습니다.</p><p>Joyhouse는 개인이 운영하는 독립 프로젝트입니다.</p><div class="lab-actions">'+link("https://blog.naver.com/joekang","블로그에서 만나기","lab-button secondary")+link("https://github.com/holyjoekang/joyhouse","공개 소스 보기","lab-button secondary")+'</div></section>'+
  '<section class="lab-english" lang="en"><p class="lab-eyebrow">A PERSONAL LIVING LAB</p><h2>Experience becomes experiments.<br>Experiments become learning.</h2><p>Joe Kang builds with ChatGPT and Claude, tests AI in real life and work, and shares what he learns. Every experiment separates the idea, the evidence and the next question.</p></section>';
}
function updates() {
  root.innerHTML=heading("CHANGELOG","조금씩, 더 나은 집으로","무엇이 달라졌고 왜 바꿨는지 기록합니다. 날짜는 실제 변경 기록이며, 자동으로 오늘 날짜로 바꾸지 않습니다.")+
  data.updates.map(u=>'<article class="lab-release"><div><span class="lab-eyebrow">'+esc(u.date)+'</span><b>v'+esc(u.version)+'</b></div><div><h2>'+esc(u.title)+'</h2><ul>'+u.items.map(t=>'<li>'+esc(t)+'</li>').join("")+'</ul><p class="lab-note">'+esc(u.note)+'</p>'+link(expLink("living-lab"),"개편 실험 기록 →")+'</div></article>').join("")+
  '<section class="lab-section">'+sectionHead("THE NEXT CHAPTER","다음 검증")+'<div class="lab-three"><article><h3>처음 온 사람의 이해</h3><p>AI 실험장이라는 목적과 대표 프로젝트를 쉽게 찾는지 확인합니다.</p></article><article><h3>실습의 재현성</h3><p>처음 사용하는 사람이 예제와 확인 기준만으로 완주하는지 시험합니다.</p></article><article><h3>근거를 갖춘 AI 안내</h3><p>공개 자료 검색을 바탕으로 도입 필요성과 실행 환경을 검토합니다.</p></article></div>'+link("https://github.com/holyjoekang/joyhouse/blob/main/CHANGELOG.md","초기부터의 개발 이력 ↗")+'</section>';
}
function search() {
  const index=buildSearchIndex(data,registry);
  const params=new URLSearchParams(location.search);const value=(params.get("q")||"").slice(0,120);
  root.innerHTML=heading("FIND YOUR WAY","찾고 싶은 것이 있나요?","프로젝트, 실험, 수업과 기록의 방을 제목·소개에서 찾습니다. 입력한 검색어는 외부 AI 서비스로 전송하지 않습니다.")+
  '<form class="lab-search-form" role="search"><label for="search-input">검색어</label><div><input id="search-input" type="search" maxlength="120" placeholder="예: Claude, 여행, 멘토링" value="'+esc(value)+'" autocomplete="off"><button type="submit" class="lab-button">찾기</button></div></form>'+
  '<div class="lab-toolbar"><label for="search-category">분류</label><select id="search-category"><option value="all">전체</option><option value="project">프로젝트</option><option value="experiment">실험</option><option value="lesson">수업</option><option value="page">페이지</option></select><span id="search-count" role="status" aria-live="polite"></span></div><div class="lab-search-results" id="search-results"></div>';
  const input=document.getElementById("search-input"),category=document.getElementById("search-category");
  const render=()=>{const results=searchEntries(index,input.value,category.value);document.getElementById("search-count").textContent=results.length+"개 결과";document.getElementById("search-results").innerHTML=results.length?results.map(r=>'<article><span class="lab-eyebrow">'+esc({page:"페이지",project:"프로젝트",experiment:"실험",lesson:"수업"}[r.category])+'</span><h2>'+link(r.href,r.title)+'</h2><p>'+esc(r.summary)+'</p></article>').join(""):'<div class="lab-empty"><h2>일치하는 기록이 없습니다.</h2><p>짧은 단어로 다시 찾거나 다른 분류를 선택해 보세요.</p>'+link("sitemap.html","수채화 사이트맵")+'</div>';};
  input.addEventListener("input",render);category.addEventListener("change",render);
  document.querySelector(".lab-search-form").addEventListener("submit",e=>{e.preventDefault();const u=new URL(location.href);input.value.trim()?u.searchParams.set("q",input.value.trim()):u.searchParams.delete("q");history.replaceState(null,"",u);render();});
  render();
}
const routes={home,work,journal,lab,experiment,learn,lesson,about,updates,search};
async function boot(){
 if(!root)return;root.setAttribute("aria-busy","true");
 try{[data,registry]=await Promise.all([getJSON("content/living-lab.json"),getJSON("content/site-registry.json")]);(routes[page]||home)();}
 catch(error){root.innerHTML='<div class="lab-empty"><h1>자료를 불러오지 못했습니다.</h1><p>잠시 후 다시 시도해 주세요. 기존 기록과 도구는 아래에서 계속 이용할 수 있습니다.</p><button type="button" id="lab-retry" class="lab-button">다시 불러오기</button><div class="lab-actions">'+link("studio.html","기존 작업실")+link("sitemap.html","사이트맵")+'</div></div>';document.getElementById("lab-retry").addEventListener("click",boot);console.error("Living Lab data load failed",error);}
 finally{root.setAttribute("aria-busy","false");}
}
boot();


"""Build the evidence planning register from original idea canvases."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
source = json.loads((ROOT / 'content/ideas.json').read_text(encoding='utf-8'))
records = []
for idea in source['ideas']:
    risks = [{'hypothesis': r[0], 'experiment': r[1],
              'artifact': f'「{r[0]}」 확인 기록: 검토 대상·실행일·원문 근거·반대 증거·후속 조치',
              'criterion': f'「{r[1]}」의 실행 가능 여부와 남은 조건을 확인할 근거를 확보한다. 수치 기준·대상·기간은 실행 전에 정한다.'}
             for r in idea['risks']]
    records.append(dict(id=idea['id'], no=idea['no'], theme=idea['theme'], title=idea['title'],
        one=idea['one'], stage=idea['stage'], problem=idea['problem'], customers=idea['customers'],
        risks=risks, image=f"assets/photos/{idea['img']['hero']}.webp",
        canvasHref=f"idea.html?id={idea['id']}", evidenceStatus='검증 자료 미등록'))
data = dict(schemaVersion=1, reviewedAt='2026-12-02', themes=source['themes'], ideas=records,
    reviewNote='기존 사업 캔버스를 검증 계획으로 정리한 날짜입니다. 고객 검증일이나 성과 확인일이 아닙니다.')
(ROOT / 'content/validation.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

html = '''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>아이디어 검증 기록실 · Joyhouse</title>
<meta name="description" content="36개 사업 아이디어의 고객 문제와 가정을 비교하고, 실험 계획과 근거를 내 브라우저에 기록하는 검증 작업실.">
<link rel="canonical" href="https://holyjoekang.github.io/joyhouse/validation.html">
<link rel="icon" href="assets/site/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Noto+Serif+KR:wght@500;700&display=swap">
<link rel="stylesheet" href="assets/site/site.css"><link rel="stylesheet" href="assets/site/validation.css"></head>
<body><main id="main"><div id="validation-app" class="val-shell"><p role="status">검증 계획을 불러오는 중입니다…</p></div>
<noscript>검증 기록실에는 JavaScript가 필요합니다. <a href="ideas.html">아이디어 목록</a>에서 사업 내용을 확인하세요.</noscript></main>
<script type="module" src="assets/site/site.js"></script><script type="module" src="assets/site/validation.js"></script></body></html>'''
(ROOT / 'validation.html').write_text(html, encoding='utf-8')

css = '''.val-shell{max-width:1280px;margin:auto;padding:40px 24px 80px;color:#17352f}.val-hero{display:grid;grid-template-columns:1.5fr 1fr;background:#153f36;color:white;border-radius:20px;overflow:hidden;margin:20px 0 28px}.val-hero>div{padding:38px}.val-hero h1{font-size:clamp(30px,4vw,48px);line-height:1.3;margin:12px 0 20px;color:white}.val-hero p{line-height:1.9}.val-hero img{width:100%;height:100%;object-fit:cover;min-height:260px}.val-eyebrow{font-size:13px;letter-spacing:.13em;font-weight:700}.val-note{background:#eff5f1;padding:18px 22px;border-left:3px solid #547b64;line-height:1.8;margin:20px 0}.val-toolbar,.val-actions{display:flex;gap:12px;flex-wrap:wrap;align-items:end}.val-toolbar label{flex:1;min-width:180px}.val-shell label{display:block;font-weight:600}.val-shell input:not([type=checkbox]),.val-shell select,.val-shell textarea{display:block;width:100%;padding:11px 12px;border:1px solid #a5b8ae;border-radius:6px;font:inherit;font-size:16px;background:white;color:#17352f;margin-top:6px}.val-shell textarea{min-height:110px;resize:vertical}.val-shell button,.val-button{border:1px solid #8ba99b;background:white;color:#17352f;border-radius:7px;padding:11px 14px;cursor:pointer;font:inherit;font-size:15px;text-decoration:none;display:inline-block}.val-shell button:hover,.val-button:hover{background:#e5eee8}.val-shell :focus-visible{outline:3px solid #b17e1a;outline-offset:3px}.val-workbench{display:grid;grid-template-columns:310px minmax(0,1fr);gap:30px;margin-top:20px}.val-list{max-height:880px;overflow:auto;padding:3px}.val-list button{display:block;width:100%;text-align:left;margin-bottom:8px;padding:16px}.val-list button[aria-current=true]{background:#153f36;color:white;border-color:#153f36}.val-list small{display:block;margin-top:7px;opacity:.85}.val-detail{border:1px solid #d1ded6;border-radius:12px;padding:28px;background:#fff;min-width:0}.val-detail h2{font-size:30px;line-height:1.4;margin:8px 0 16px}.val-detail h3{font-size:21px;margin:28px 0 12px}.val-detail p,.val-detail li{line-height:1.85}.val-detail ul{padding-left:22px}.val-stage{display:flex;gap:8px;flex-wrap:wrap}.val-stage span{background:#eef2ed;border-radius:4px;padding:5px 9px;font-size:13px}.val-risk{border-top:1px solid #d1ded6;padding:18px 0}.val-risk summary{font-weight:700;cursor:pointer;line-height:1.7}.val-risk dt{font-size:13px;color:#527266;font-weight:700;margin-top:14px}.val-risk dd{margin:5px 0;line-height:1.8}.val-form{display:grid;gap:18px}.val-checks{border:0;padding:0;margin:0}.val-checks legend{font-weight:700;margin-bottom:10px}.val-checks label{display:flex;gap:10px;font-weight:400;align-items:start;margin:10px 0;line-height:1.6}.val-checks input{width:20px;height:20px;flex-shrink:0}.val-save{min-height:28px;font-size:14px;color:#536d60}.val-transfer{margin-top:32px;border-top:1px solid #ccd9d0;padding-top:24px}.val-transfer p{line-height:1.8}.val-confirm{padding:15px;background:#fff3dc;margin-top:12px}.val-muted{color:#5a7065;font-size:14px}.val-empty{padding:25px;background:#f4f6f2}.val-hidden{display:none!important}@media(max-width:800px){.val-shell{padding:20px 16px 50px}.val-hero{grid-template-columns:1fr}.val-hero>div{padding:25px}.val-hero img{max-height:200px;min-height:0}.val-workbench{grid-template-columns:1fr}.val-list{max-height:270px}.val-detail{padding:21px}.val-detail h2{font-size:26px}}'''
(ROOT / 'assets/site/validation.css').write_text(css, encoding='utf-8')

js = r'''// Local planning notes are never public evidence or server submissions.
const KEY='joyhouse.validation.v1';
const CHECKS=['실험 대상·기간·담당자 정의','실행 전 판단 기준 작성','원문 근거와 반대 증거 기록','다음 행동과 남은 가정 검토'];
const escape=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const empty=()=>({notes:'',evidenceRef:'',criterion:'',decision:'undecided',checks:[false,false,false,false],updatedAt:''});
export function validateBackup(value,ids){
 if(!value||typeof value!=='object'||Array.isArray(value)||value.schemaVersion!==1||!value.entries||typeof value.entries!=='object'||Array.isArray(value.entries))throw Error('백업 형식 또는 버전이 맞지 않습니다.');
 const clean=Object.create(null);
 for(const [id,v] of Object.entries(value.entries)){
  if(!ids.includes(id)||!v||typeof v!=='object'||Array.isArray(v))throw Error('알 수 없는 아이디어 또는 잘못된 기록입니다.');
  const row=empty();
  for(const k of ['notes','evidenceRef','criterion']){if(typeof v[k]!=='string'||v[k].length>10000)throw Error('메모 형식 또는 길이를 확인하세요.');row[k]=v[k];}
  if(!['undecided','proceed','revise','hold'].includes(v.decision))throw Error('판단 값이 올바르지 않습니다.');
  if(!Array.isArray(v.checks)||v.checks.length!==4||v.checks.some(x=>typeof x!=='boolean'))throw Error('체크리스트 형식이 올바르지 않습니다.');
  if(typeof v.updatedAt!=='string'||(v.updatedAt!==''&&!/^\d{4}-\d{2}-\d{2}T/.test(v.updatedAt))||(v.updatedAt!==''&&!Number.isFinite(Date.parse(v.updatedAt))))throw Error('메모 수정일 형식이 올바르지 않습니다.');
  clean[id]={...row,decision:v.decision,checks:[...v.checks],updatedAt:v.updatedAt};
 }return clean;
}
async function start(){
 const app=document.getElementById('validation-app');
 try{
  const response=await fetch('content/validation.json');if(!response.ok)throw Error('계획 데이터를 불러오지 못했습니다.');
  const data=await response.json(),ids=data.ideas.map(i=>i.id);let entries=Object.create(null),warning='';
  try{const raw=localStorage.getItem(KEY);if(raw)entries=validateBackup(JSON.parse(raw),ids);}catch{warning='저장된 기록을 읽을 수 없습니다. 현재는 빈 기록을 표시합니다. 백업을 가져오거나 새로 기록해 주세요.';}
  let selected=ids.includes(new URLSearchParams(location.search).get('id'))?new URLSearchParams(location.search).get('id'):ids[0];
  app.innerHTML=`<nav aria-label="현재 위치"><a href="ideas.html">아이디어</a> / 검증 기록실</nav><section class="val-hero"><div><span class="val-eyebrow">IDEA VALIDATION WORKSPACE</span><h1>좋은 가정을,<br>확인 가능한 근거로.</h1><p>36개 아이디어의 고객 문제와 위험을 실험 계획으로 연결합니다. 실제 확인한 내용과 다음 결정을 직접 기록하세요.</p></div><img src="${escape(data.ideas[0].image)}" alt=""></section><div class="val-note"><strong>계획과 증거를 구분합니다.</strong><br>아래 단계는 기존 캔버스의 작성 상태입니다. 이 기록실에 검토된 인터뷰·실증 자료는 등록되지 않았습니다. 실험안과 판단 기준은 제안이며, 체크리스트와 개인 판단은 공식 검증 완료를 뜻하지 않습니다.<br><span class="val-muted">내용 정리일 ${escape(data.reviewedAt)} · ${escape(data.reviewNote)}</span></div><div class="val-toolbar"><label>아이디어 검색<input id="val-search" type="search" placeholder="제목, 고객, 문제, 가정"></label><label>분야<select id="val-theme"><option value="">전체 분야</option>${Object.entries(data.themes).map(([key,t])=>`<option value="${escape(key)}">${escape(t.name)}</option>`).join('')}</select></label></div><p id="val-count" role="status"></p><div class="val-workbench"><nav id="val-list" class="val-list" aria-label="검증할 아이디어"></nav><article id="val-detail" class="val-detail" aria-label="선택한 아이디어 검증 계획"></article></div><section class="val-transfer"><h2>내 기록 보관</h2><p>입력한 내용은 <strong>이 기기의 현재 브라우저에만 저장</strong>됩니다. 서버 전송·회원 간 공유·첨부파일 업로드는 제공하지 않습니다. 브라우저 데이터 삭제 시 사라질 수 있으므로 JSON 백업을 내려받으세요. 가져오기는 같은 아이디어의 기존 개인 기록을 교체합니다. 개인정보와 기밀 원문 대신 익명화한 요약·문서 참조를 기록하세요.</p><div class="val-actions"><button id="val-export">전체 기록 백업 다운로드</button><label class="val-button" for="val-import">백업 가져오기</label><input id="val-import" type="file" accept="application/json,.json" aria-label="JSON 백업 파일 선택"><button id="val-reset">전체 개인 기록 초기화</button></div><div id="val-confirm" class="val-confirm val-hidden"><p>이 브라우저의 36개 아이디어 개인 기록을 모두 지울까요? 먼저 백업을 내려받을 수 있습니다.</p><button id="val-reset-yes">전체 기록 지우기</button> <button id="val-reset-no">취소</button></div><p id="val-transfer-status" role="status">${escape(warning)}</p></section>`;
  const $=id=>document.getElementById(id);
  function persist(){try{localStorage.setItem(KEY,JSON.stringify({schemaVersion:1,entries}));return true;}catch{$('val-transfer-status').textContent='브라우저 저장 공간에 저장하지 못했습니다. 현재 기록을 백업 다운로드로 보관하세요.';return false;}}
  function list(){const q=$('val-search').value.trim().toLocaleLowerCase(),theme=$('val-theme').value;const rows=data.ideas.filter(i=>(!theme||i.theme===theme)&&JSON.stringify([i.title,i.one,i.customers,i.problem,i.risks]).toLocaleLowerCase().includes(q));$('val-count').textContent=`${rows.length} / ${ids.length}개 아이디어 · 공개 근거 자료 미등록`;$('val-list').innerHTML=rows.length?rows.map(i=>`<button data-id="${escape(i.id)}" aria-current="${i.id===selected}"><strong>${escape(i.title)}</strong><small>${escape(data.themes[i.theme].name)} · 원문 단계: ${escape(i.stage)}</small></button>`).join(''):'<p class="val-empty">검색 결과가 없습니다. 검색어나 분야를 바꿔 보세요.</p>';}
  function detail(){const i=data.ideas.find(x=>x.id===selected),v=entries[selected]||empty();$('val-detail').innerHTML=`<span class="val-eyebrow">${escape(data.themes[i.theme].en)}</span><h2>${escape(i.title)}</h2><div class="val-stage"><span>원문 작성 단계: ${escape(i.stage)}</span><span>증거 상태: ${escape(i.evidenceStatus)}</span></div><p>${escape(i.one)}</p><a class="val-button" href="${escape(i.canvasHref)}">표준 사업 캔버스 보기 →</a><h3>누구의 어떤 문제인가</h3><ul>${i.customers.map(t=>`<li>${escape(t)}</li>`).join('')}</ul><ul>${i.problem.map(t=>`<li>${escape(t)}</li>`).join('')}</ul><h3>다음 가정과 실험안</h3><p class="val-muted">기존 캔버스의 위험·대응안을 가져왔습니다. 아직 실행 결과가 아닙니다. 우선 첫 가정부터 검토하고 필요한 순서로 바꾸세요.</p>${i.risks.map((r,n)=>`<details class="val-risk" ${n===0?'open':''}><summary>${n+1}. ${escape(r.hypothesis)}</summary><dl><dt>제안된 확인 방법</dt><dd>${escape(r.experiment)}</dd><dt>필요한 산출물</dt><dd>${escape(r.artifact)}</dd><dt>판단 기준 초안</dt><dd>${escape(r.criterion)}</dd></dl></details>`).join('')}<h3>내 실험 기록</h3><p class="val-muted">아래 기록은 개인 입력입니다. 실제 고객 검증일은 자동 생성하지 않습니다.</p><form id="val-form" class="val-form"><label>실행 전 판단 기준<textarea name="criterion" maxlength="10000" placeholder="선택한 가정, 대상, 기간, 관찰할 행동과 진행·수정·중단 기준">${escape(v.criterion)}</textarea></label><label>관찰 내용과 반대 증거<textarea name="notes" maxlength="10000" placeholder="실제 관찰한 내용만 기록하세요. 계획이나 추정은 구분해 적어 주세요.">${escape(v.notes)}</textarea></label><label>근거 참조<textarea name="evidenceRef" maxlength="10000" placeholder="익명 문서명·참조 위치·실제 확인일. 이 칸에 적어도 파일이 업로드되거나 근거가 검토되지는 않습니다.">${escape(v.evidenceRef)}</textarea></label><fieldset class="val-checks"><legend>작업 체크리스트 · 검증 등급이 아닙니다</legend>${CHECKS.map((c,n)=>`<label><input type="checkbox" name="check${n}" ${v.checks[n]?'checked':''}>${escape(c)}</label>`).join('')}</fieldset><label>내 다음 판단<select name="decision">${[['undecided','아직 판단하지 않음'],['proceed','다음 실험 진행'],['revise','가정·대상 수정'],['hold','보류']].map(([k,t])=>`<option value="${k}" ${v.decision===k?'selected':''}>${t}</option>`).join('')}</select></label><p id="val-save" class="val-save" role="status">${v.updatedAt?'개인 메모 수정 시각: '+escape(new Date(v.updatedAt).toLocaleString('ko-KR'))+' · 고객 검증일이 아닙니다.':'아직 개인 기록이 없습니다.'}</p></form>`;
   $('val-form').addEventListener('submit',e=>e.preventDefault());$('val-form').addEventListener('input',()=>{const f=$('val-form');entries[selected]={notes:f.elements.notes.value,evidenceRef:f.elements.evidenceRef.value,criterion:f.elements.criterion.value,decision:f.elements.decision.value,checks:CHECKS.map((_,n)=>f.elements['check'+n].checked),updatedAt:new Date().toISOString()};const saved=persist();$('val-save').textContent=saved?'이 브라우저에 저장됨 · 개인 메모 수정 시각: '+new Date().toLocaleString('ko-KR')+' · 고객 검증일이 아닙니다.':'브라우저 저장 실패 · 백업 다운로드로 보관하세요.';});
  }
  $('val-search').addEventListener('input',list);$('val-theme').addEventListener('change',list);$('val-list').addEventListener('click',e=>{const b=e.target.closest('button[data-id]');if(!b)return;selected=b.dataset.id;const u=new URL(location.href);u.searchParams.set('id',selected);history.replaceState(null,'',u);list();detail();});
  $('val-export').addEventListener('click',()=>{const blob=new Blob([JSON.stringify({schemaVersion:1,exportedAt:new Date().toISOString(),entries},null,2)],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='joyhouse-validation-backup.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);});
  $('val-import').addEventListener('change',async e=>{const file=e.target.files[0];if(!file)return;try{if(file.size>2000000)throw Error('2MB 이하 JSON 파일을 선택하세요.');const imported=validateBackup(JSON.parse(await file.text()),ids);entries={...entries,...imported};const saved=persist();detail();$('val-transfer-status').textContent=`${Object.keys(imported).length}개 기록을 가져왔습니다. 같은 아이디어의 기존 기록은 가져온 기록으로 교체되었습니다.${saved?'':' 브라우저 저장은 실패했습니다. 백업을 내려받으세요.'}`;}catch(error){$('val-transfer-status').textContent='가져오지 못했습니다. 기존 기록은 유지됩니다. '+error.message;}e.target.value='';});
  $('val-reset').addEventListener('click',()=>{$('val-confirm').classList.remove('val-hidden');$('val-reset-no').focus();});$('val-reset-no').addEventListener('click',()=>{$('val-confirm').classList.add('val-hidden');$('val-reset').focus();});$('val-reset-yes').addEventListener('click',()=>{try{localStorage.removeItem(KEY);entries=Object.create(null);detail();$('val-transfer-status').textContent='이 브라우저의 개인 기록을 지웠습니다. 공개 사업 캔버스와 검증 계획은 유지됩니다.';$('val-confirm').classList.add('val-hidden');$('val-reset').focus();}catch{$('val-transfer-status').textContent='브라우저 기록을 지우지 못했습니다. 브라우저 저장 설정을 확인하세요.';}});
  list();detail();
 }catch(error){app.innerHTML='<h1>검증 기록실</h1><p>계획을 불러오지 못했습니다. 새로고침 후 다시 시도해 주세요.</p><a href="ideas.html">아이디어 목록으로 돌아가기</a>';}
}
if(typeof document!=='undefined')start();
'''
(ROOT / 'assets/site/validation.js').write_text(js, encoding='utf-8')
print(f'Built validation register: {len(records)} ideas')

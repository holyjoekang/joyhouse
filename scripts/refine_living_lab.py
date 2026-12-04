from pathlib import Path
import json
p=Path(__file__).resolve().parents[1]
s=(p/'assets/site/living-lab.js').read_text(encoding='utf-8')
marker='function detailMeta(item,kind) {'
if marker not in s:
 s=s.replace('function experiment() {',"""function detailMeta(item,kind) {
 const url=new URL(kind+".html?id="+encodeURIComponent(item.id),"https://holyjoekang.github.io/joyhouse/").href;
 document.querySelector('link[rel="canonical"]')?.setAttribute("href",url);
 document.querySelector('meta[name="description"]')?.setAttribute("content",item.summary);
 document.querySelector('meta[property="og:url"]')?.setAttribute("content",url);
 document.querySelector('meta[property="og:title"]')?.setAttribute("content",item.title+" · Joyhouse");
 document.querySelector('meta[property="og:description"]')?.setAttribute("content",item.summary);
}
function experiment() {""")
 s=s.replace('document.title=item.title+" · AI 실험실 — Joyhouse";','document.title=item.title+" · AI 실험실 — Joyhouse";detailMeta(item,"experiment");')
 s=s.replace('document.title=item.title+" · 배움 — Joyhouse";','document.title=item.title+" · 배움 — Joyhouse";detailMeta(item,"lesson");')
(p/'assets/site/living-lab.js').write_text(s,encoding='utf-8')
f=p/'content/living-lab.json'
d=json.loads(f.read_text(encoding='utf-8'))
for l in d['lessons']:
 l['sample']=l['sample'].replace('\\n','\n')
f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# Release evidence: preserve the actual run URL; never turn this into a daily stamp.
d['projects'][0]['verification']='2026-12-04 코드·콘텐츠와 신규 10개 화면을 1440/768/390px에서 검증했습니다. 실제 방문자 이해도·교육 효과는 아직 측정하지 않았습니다.'
d['projects'][0]['verifiedAt']='2026-12-04'
e=d['experiments'][0]
result='1440/768/390px에서 신규 10개 화면과 검색·진행 저장·잘못된 주소·자료 로딩 실패 복구를 브라우저 검사로 확인했습니다.'
if result not in e['result']: e['result'].insert(2,result)
sources=[
 {'label':'브라우저·전체 경로 검사 기록','href':'https://github.com/holyjoekang/joyhouse/actions/runs/47310037273'},
 {'label':'이번 개편 코드와 변경 내용','href':'https://github.com/holyjoekang/joyhouse/pull/32'}
]
for source in sources:
 if not any(s['href']==source['href'] for s in e['sources']): e['sources'].append(source)
f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')



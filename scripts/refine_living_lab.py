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


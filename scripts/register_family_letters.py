import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
p=root/'content/sitemap.json'
d=json.loads(p.read_text(encoding='utf-8'))
life=next(g for g in d['groups'] if g['id']=='life')
if not any(x['href']=='legacy.html' for x in life['pages']):
    life['pages'].append({'href':'legacy.html','title':'유산의 방 · 자녀에게 쓰는 편지','description':'아빠가 남긴 79개의 편지와 156개의 사진을 첫 편지부터 차례로 읽습니다.','art':10})
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=root/'assets/site/family-letters.js'
s=p.read_text(encoding='utf-8').replace('제목, 본문 또는 편지 번호','제목, 미리보기 또는 편지 번호').replace('x.title,x.searchText,label(x)','x.title,x.excerpt,label(x)')
p.write_text(s,encoding='utf-8')

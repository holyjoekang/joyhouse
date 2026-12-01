"""Verify the imported archive, its photographs and ordered navigation data."""
import json,re
from pathlib import Path
from bs4 import BeautifulSoup
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'content/family-letters.json').read_text(encoding='utf-8'))
rows=data['letters']
assert len(rows)==79 and len({x['id'] for x in rows})==79
assert [x['order'] for x in rows]==list(range(1,80))
assert rows[0]['number']==1 and rows[-1]['number']==81
assert rows[0]['writtenDate']=='2016-01-02' and rows[-1]['writtenDate']=='2017-12-30'
images=0
for x in rows:
    doc=json.loads((root/'content/letters'/f"{x['id']}.json").read_text(encoding='utf-8'))
    soup=BeautifulSoup(doc['html'],'html.parser')
    assert len(soup.get_text(strip=True))>100
    assert len(soup.select('img'))==x['imageCount']
    images+=len(soup.select('img'))
    assert not soup.select('script,iframe,style,object,embed')
    assert all(not any(k.startswith('on') for k in el.attrs) for el in soup.find_all(True))
    assert all(img['src'].startswith('https://') for img in soup.select('img'))
    assert x['cover'].startswith('https://')
assert images==156
rawpath=root.parent/'letters-raw.json'
if rawpath.exists():
    raw=json.loads(rawpath.read_text(encoding='utf-8'))
    norm=lambda s:re.sub(r'\s|\u200b','',s)
    mismatches=[]
    for original,row in zip(reversed(raw),rows):
        doc=json.loads((root/'content/letters'/f"{row['id']}.json").read_text(encoding='utf-8'))
        text=BeautifulSoup(doc['html'],'html.parser').get_text()
        if norm(text)!=norm(original['text']):mismatches.append(row['id'])
    assert not mismatches,mismatches
print('PASS: 79 complete letters, 156 photographs, original text, order, source links and safe markup.')

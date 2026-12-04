"""Import the author's 79 public Naver letters, retaining order and photographs."""
import json, re, sys
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from bs4 import BeautifulSoup, Comment

ROOT = Path(__file__).resolve().parents[1]
from anonymize_children import anonymize  # children appear only as 아들 and 딸
def write(path, text):
    text=anonymize(text)
    p=ROOT/path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding='utf-8')
def clean_html(raw):
    soup=BeautifulSoup(raw,'html.parser')
    for e in soup.select('script,style,iframe,object,embed,noscript,button,input'):
        e.decompose()
    for e in list(soup.find_all(id=re.compile(r'^ssp-|^adpost'))): e.decompose()
    for e in soup.find_all(string=lambda x:isinstance(x,Comment)): e.extract()
    for e in list(soup.find_all(True)):
        if e.name is None: continue
        if e.name=='img':
            src=e.get('data-lazy-src') or e.get('data-src') or e.get('src','')
            alt=e.get('alt','')
            e.attrs={'src':src,'alt':alt or '편지 원문에 담긴 사진','loading':'lazy','decoding':'async','referrerpolicy':'no-referrer'}
        elif e.name=='a':
            href=e.get('href','')
            if href.startswith(('https://','http://')): e.attrs={'href':href,'target':'_blank','rel':'noopener noreferrer'}
            else: e.unwrap()
        elif e.name in ('p','br','strong','b','em','i','u','blockquote','ul','ol','li','h2','h3','h4','table','tbody','thead','tr','td','th','hr','figure','figcaption'):
            e.attrs={}
        else: e.unwrap()
    for e in list(soup.find_all('p')):
        if not e.get_text().replace('\u200b','').strip() and not e.find('img'):e.decompose()
    return str(soup).strip()

def main(source):
    raw=json.loads(Path(source).read_text(encoding='utf-8'))
    assert len(raw)==79
    rows=[]
    for order,x in enumerate(reversed(raw),1):
        title=x['title'].strip(); ident=parse_qs(urlsplit(x['url']).query)['logNo'][0]
        match=re.search(r'(\d+)\s*(?:번째|th|rd|nd)', title)
        number=int(match.group(1)) if match else next((n for s,n in [('첫째',1),('두번째',2),('세번째',3),('다섯번째',5),('여섯번째',6),('열한번째',11),('열번째',10)] if s in title), None)
        date=re.search(r'(20\d{2})\s*\.\s*(\d{1,2})\s*\.\s*(\d{1,2})',title)
        written='-'.join([date[1],date[2].zfill(2),date[3].zfill(2)]) if date else ''
        body=clean_html(x['html'])
        cover=x['cover']
        match_cover=next((i['src'] for i in x['images'] if i['src'].split('?')[0]==cover.split('?')[0]),None)
        cover=match_cover or cover
        text=BeautifulSoup(body,'html.parser').get_text(' ',strip=True).replace('\u200b','')
        short=title.split('_',1)[-1] if '_' in title else re.sub(r'^20\d{2}\s*\.\s*\d+\s*\.\s*\d+\s*','',title)
        row={'id':ident,'order':order,'number':number,'title':title,'shortTitle':short,'writtenDate':written,'publishedDate':x['date'].strip(),'cover':cover,'source':'https://blog.naver.com/joekang/'+ident,'imageCount':len(x['images']),'excerpt':text.replace(title,'',1).strip()[:130],'searchText':text}
        rows.append(row)
        write('content/letters/'+ident+'.json',json.dumps({'id':ident,'html':body},ensure_ascii=False,separators=(',',':'))+'\n')
    assert len({x['id'] for x in rows})==79
    numbers={x['number'] for x in rows if x['number']}
    meta={'title':'자녀에게 쓰는 편지','author':'토리아빠','sourceCategory':'https://blog.naver.com/PostList.naver?blogId=joekang&categoryNo=20','count':79,'imageCount':sum(x['imageCount'] for x in rows),'importedAt':'2026-12-02','letters':rows}
    for row in rows: row.pop('searchText',None)
    write('content/family-letters.json',json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
    head='''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer"><link rel="icon" href="assets/site/favicon.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700&family=Noto+Serif+KR:wght@400;500;600&display=swap"><link rel="stylesheet" href="assets/site/site.css"><link rel="stylesheet" href="assets/site/family-letters.css">'''
    for name,title,mode in [('legacy.html','유산의 방 · 자녀에게 쓰는 79개의 편지','shelf'),('legacy-letter.html','자녀에게 쓰는 편지 · 유산의 방','letter')]:
        write(name,head+f'<title>{title} — Joyhouse</title><meta name="description" content="아빠가 자녀에게 남긴 79개의 편지. 원문과 사진, 그날의 마음을 순서대로 읽습니다."><link rel="canonical" href="https://holyjoekang.github.io/joyhouse/{name}"><meta property="og:title" content="{title}"><meta property="og:image" content="{rows[0]["cover"]}"></head><body><main id="main"><div id="letters-app" data-mode="{mode}" aria-busy="true"><div class="letter-wrap loading-message"><h1>{title}</h1><p role="status">편지함을 열고 있습니다.</p></div></div><noscript><p>편지를 읽으려면 JavaScript를 켜 주세요. <a href="https://blog.naver.com/joekang">네이버 원문 보기</a></p></noscript></main><script type="module" src="assets/site/site.js"></script><script type="module" src="assets/site/family-letters.js"></script></body></html>')
    p=ROOT/'family.html'; s=p.read_text(encoding='utf-8')
    s=s.replace('현재는 방의 구성을 소개하는 공개 시안입니다. 가족 사진과 개인 기록을 위한 별도 접근 제한 공간은 준비 중입니다.','유산의 방에서 블로그에 공개한 ‘자녀에게 쓰는 편지’ 79편을 사진과 함께 읽을 수 있습니다. 다른 가족 기록 공간은 준비 중입니다.')
    soup=BeautifulSoup(s,'html.parser')
    for card in soup.select('article.card'):
        if card.h3 and card.h3.get_text()=='유산의 방':
            card['id']='legacy';card.img['src']=rows[0]['cover'];card.img['alt']='자녀에게 쓰는 편지 대표사진';card.img['referrerpolicy']='no-referrer'
            card.p.string='아빠가 자녀에게 남긴 79개의 편지. 사진과 함께, 첫 편지부터 차례로 읽습니다.'
            old=card.select_one('.lock')
            if old:
                a=soup.new_tag('a',href='legacy.html');a['class']='btn btn-dark';a.string='79개의 편지 읽기 →';old.replace_with(a)
    write('family.html',str(soup))
    print(json.dumps({'count':len(rows),'photos':meta['imageCount'],'missingNumbers':sorted(set(range(1,82))-numbers),'first':rows[0]['title'],'last':rows[-1]['title']},ensure_ascii=False))

if __name__=='__main__':main(sys.argv[1])

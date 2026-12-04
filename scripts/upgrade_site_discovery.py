"""Generate discovery assets after page generation. No third-party packages."""
import json
from pathlib import Path
from html.parser import HTMLParser
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://holyjoekang.github.io/joyhouse/'
PARAMETER_PAGES = {'idea.html', 'idea-service.html', 'faith-post.html', 'faith-series.html', 'legacy-letter.html', 'experiment.html', 'lesson.html', 'global-sales-chapter.html'}

def main():
    urls = []
    for p in sorted(ROOT.iterdir()):
        if p.suffix not in ('.html', '.htm') or p.name in PARAMETER_PAGES | {'404.html'}: continue
        if 'noindex' in p.read_text(encoding='utf-8').lower(): continue
        urls.append(BASE + p.name)
    data = json.loads((ROOT / 'content/ideas.json').read_text(encoding='utf-8'))
    for idea in data['ideas']:
        urls.append(BASE + 'idea.html?id=' + idea['id'])
        if idea.get('page', {}).get('href', '').startswith('idea-service.html?'):
            urls.append(BASE + idea['page']['href'])
    # Faith records are included only when the source is available, never guessed.
    faith_path = ROOT / 'content/faith.json'
    if faith_path.exists():
        faith = json.loads(faith_path.read_text(encoding='utf-8'))
        for item in faith.get('posts', []):
            if item.get('id'): urls.append(BASE + 'faith-post.html?id=' + item['id'])
        for item in faith.get('series', []):
            if item.get('id') and item.get('featured'): urls.append(BASE + 'faith-series.html?s=' + item['id'])
    letters_path = ROOT / 'content/family-letters.json'
    if letters_path.exists():
        for item in json.loads(letters_path.read_text(encoding='utf-8')).get('letters', []):
            urls.append(BASE + 'legacy-letter.html?id=' + item['id'])
    # Living AI Lab query routes
    lab_path = ROOT / 'content/living-lab.json'
    if lab_path.exists():
        lab = json.loads(lab_path.read_text(encoding='utf-8'))
        for collection, page in [('experiments', 'experiment'), ('lessons', 'lesson')]:
            for item in lab.get(collection, []):
                urls.append(BASE + page + '.html?id=' + item['id'])
    # Book summary chapters (scripts/build_global_sales_book.py)
    book_path = ROOT / 'content/global-sales-book.json'
    if book_path.exists():
        for ch in json.loads(book_path.read_text(encoding='utf-8')).get('chapters', []):
            urls.append(BASE + 'global-sales-chapter.html?id=' + ch['id'])
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += ''.join('  <url><loc>' + escape(u) + '</loc></url>\n' for u in dict.fromkeys(urls))
    xml += '</urlset>\n'
    (ROOT / 'sitemap.xml').write_text(xml, encoding='utf-8')
    error = '''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="description" content="Joyhouse에서 페이지를 찾을 수 없습니다. 홈 또는 공간 안내에서 원하는 콘텐츠를 찾아보세요."><title>페이지를 찾을 수 없습니다 · Joyhouse</title><style>
*{box-sizing:border-box}body{margin:0;background:#f4f7f8;color:#182b38;font:1rem/1.8 system-ui,sans-serif}main{max-width:760px;margin:12vh auto;padding:40px 24px}p{max-width:600px}h1{font-size:clamp(2rem,5vw,3.3rem);line-height:1.3;letter-spacing:-.05em}a{color:#164d68;text-underline-offset:5px}nav{display:flex;gap:14px;flex-wrap:wrap;margin-top:32px}nav a{padding:12px 20px;border:1px solid #aebdc5;border-radius:8px;background:#fff;text-decoration:none}a:focus-visible{outline:3px solid #b68131;outline-offset:4px}.brand{font-size:1.4rem;font-weight:700}.code{color:#526771;letter-spacing:.1em;margin-top:48px}
</style></head><body><main><a class="brand" href="/joyhouse/index.html">Joyhouse</a><p class="code">PAGE NOT FOUND · 404</p><h1>이 페이지를 찾을 수 없습니다.</h1><p>주소가 변경되었거나 링크가 잘못되었을 수 있습니다. Joyhouse 공간 안내에서 목적에 맞는 콘텐츠를 다시 찾아보세요.</p><nav aria-label="다시 시작하기"><a href="/joyhouse/index.html">홈으로</a><a href="/joyhouse/guide.html">공간 안내</a><a href="/joyhouse/ideas.html">아이디어 랩</a><a href="/joyhouse/studio.html">작업실</a></nav></main></body></html>
'''
    (ROOT / '404.html').write_text(error, encoding='utf-8')
    print(f'Generated sitemap with {len(set(urls))} URLs and a standalone 404 page.')

if __name__ == '__main__': main()

"""Validate every catalog -> canvas -> detail journey without network access."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit, parse_qs

ROOT = Path(__file__).resolve().parents[1]
errors = []


def check(condition, message):
    if not condition:
        errors.append(message)


data = json.loads((ROOT / 'content/ideas.json').read_text(encoding='utf-8'))
ideas = data['ideas']
check(len(ideas) == 36, f'Expected 36 ideas, found {len(ideas)}')
ids = [idea['id'] for idea in ideas]
check(len(ids) == len(set(ids)), 'Duplicate idea identifiers')
canvas_keys = ('part', 'act', 'res', 'value', 'rel', 'chan', 'seg', 'cost', 'rev')
generic_count = 0
for idea in ideas:
    ident = idea['id']
    for key in canvas_keys:
        value = idea.get('canvas', {}).get(key)
        check(isinstance(value, str) and bool(value.strip()), f'{ident}: empty canvas {key}')
    check(idea.get('theme') in data['themes'], f'{ident}: unknown theme')
    for key in ('problem', 'solution', 'customers', 'roadmap', 'risks'):
        check(bool(idea.get(key)), f'{ident}: missing {key}')
    page = idea.get('page', {})
    check(bool(page.get('label')), f'{ident}: missing detail link label')
    check(not page.get('direct'), f'{ident}: catalog bypasses canvas')
    href = page.get('href', '')
    check(bool(href), f'{ident}: missing detail route')
    route = urlsplit(href)
    if route.scheme or route.netloc:
        check(route.scheme == 'https', f'{ident}: insecure detail URL')
        continue
    target = (ROOT / route.path).resolve()
    check(target.is_relative_to(ROOT.resolve()), f'{ident}: route escapes project')
    check(target.is_file(), f'{ident}: missing detail file {route.path}')
    if route.path == 'idea-service.html':
        generic_count += 1
        check(parse_qs(route.query).get('id') == [ident], f'{ident}: wrong detail id')
    elif route.path == 'idea.html':
        errors.append(f'{ident}: detail points back to canvas')

site = (ROOT / 'assets/site/site.js').read_text(encoding='utf-8')
card = site.split('const ideaCard =', 1)[-1].split('R.ideas =', 1)[0]
check('idea.html?id=' in card, 'Catalog cards do not link to standard canvas')
check('direct' not in card and 'it.page.href' not in card, 'Catalog card retains direct route branch')
check('it.page.href' in site, 'Canvas does not expose a detail site link')
check(generic_count == 31, f'Expected 31 newly covered detail sites, found {generic_count}')
if generic_count:
    html = (ROOT / 'idea-service.html').read_text(encoding='utf-8') if (ROOT / 'idea-service.html').exists() else ''
    check('assets/site/site.js' in html, 'New detail sites lack standard Joyhouse header renderer')
    for src in re.findall(r'(?:src|href)=[\"\']([^\"\']+)[\"\']', html):
        route = urlsplit(src)
        if route.scheme or route.netloc or not route.path or route.path.startswith('#'):
            continue
        check((ROOT / route.path).is_file(), f'Detail template missing dependency: {route.path}')

if errors:
    print('\n'.join('FAIL: ' + error for error in errors))
    raise SystemExit(1)
print(f'PASS: {len(ideas)} complete canvases; {generic_count} new detail journeys; all local detail routes and template dependencies resolve.')

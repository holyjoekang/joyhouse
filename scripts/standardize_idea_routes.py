"""Keep every idea on the canvas-first journey; safe to rerun."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / 'content/ideas.json'
data = json.loads(path.read_text(encoding='utf-8'))
for idea in data['ideas']:
    if not idea.get('page'):
        idea['page'] = {'href': 'idea-service.html?id=' + idea['id'], 'label': '서비스 상세 사이트 보기'}
    idea['page']['direct'] = False
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

path = ROOT / 'assets/site/site.js'
text = path.read_text(encoding='utf-8')
text = text.replace('${it.page?.direct ? esc(it.page.href) : `idea.html?id=${esc(it.id)}`}', 'idea.html?id=${esc(it.id)}')
text = text.replace('${esc(it.page.label)} →', '${esc(it.page.label)}')
text = text.replace('hero.style.backgroundImage = `url(\'${photo(it.img.hero)}\')`;', 'hero.style.backgroundImage = `url(\'${it.cover || photo(it.img.hero)}\')`;')
path.write_text(text, encoding='utf-8')
print(f"Standardized {len(data['ideas'])} canvas-first journeys.")

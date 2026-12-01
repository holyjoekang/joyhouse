"""Connect the professional portfolio to existing journeys, idempotently."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
def write(path, text):
    (ROOT / path).write_text(text, encoding='utf-8')

d = json.loads((ROOT / 'content/guide.json').read_text(encoding='utf-8'))
entries = [
 ['projects.html', '대표 사업 포트폴리오', 'work', '사업 제안', 'Keep50+·Keep121·이음브릿지의 대상 고객, 제공 범위와 파일럿 설계를 비교합니다.', '대표 사업 협업 파일럿 제안'],
 ['casebook.html', '실행 예시와 실무 템플릿', 'work', '설계 예시', '고객 발굴, 경력 전환, 단체 이동 안전의 실행 흐름과 결과물 예시. 실제 고객 성과와 구분합니다.', '사례 템플릿 인터뷰 실행'],
 ['validation.html', '아이디어 검증 대장', 'work', '검증 계획', '36개 아이디어의 가설·실험·필요 증거를 검토하고 이 브라우저에 실행 메모를 남깁니다.', '검증 실험 증거 가설 대장']
]
d['entries'] = entries + [e for e in d['entries'] if e[0] not in {x[0] for x in entries}]
d['paths'][0]['links'] = [{'href':'projects.html','label':'대표 사업'}, {'href':'casebook.html','label':'실행 예시'}, {'href':'validation.html','label':'검증 대장'}]
write('content/guide.json', json.dumps(d, ensure_ascii=False, indent=2)+'\n')
for name in ['ideas.html', 'studio.html', 'mentoring.html']:
    s = (ROOT / name).read_text(encoding='utf-8')
    if 'data-professional-links' not in s:
        marker = '<section class="page-hero" data-render="hero"></section>'
        assert marker in s, name
        s = s.replace(marker, marker+'\n<div class="wrap" data-professional-links></div>', 1)
        s = s.replace('</body>', '<script type="module" src="assets/site/professional-links.js"></script>\n</body>')
    write(name, s)
s = (ROOT / 'assets/site/site.js').read_text(encoding='utf-8')
old = '<div class="hero-cta"><a class="btn btn-primary" href="${esc(it.page.href)}">${esc(it.page.label)}</a></div>'
new = '<div class="hero-cta"><a class="btn btn-primary" href="${esc(it.page.href)}">${esc(it.page.label)}</a><a class="btn btn-line" href="validation.html?id=${encodeURIComponent(it.id)}">이 아이디어 검증하기</a></div>'
if old in s:
    s = s.replace(old, new, 1)
else:
    assert new in s, 'Canvas integration anchor missing'
write('assets/site/site.js', s)
write('assets/site/professional-links.js', '''// Navigation is derived from the same directory data as the homepage.
for (const root of document.querySelectorAll('[data-professional-links]')) {
  const nav = document.createElement('nav');
  nav.className = 'jh-studio-shortcuts';
  nav.setAttribute('aria-label', '사업 설계와 실행');
  const title = document.createElement('strong'); title.textContent = '사업을 실행으로'; nav.append(title);
  root.append(nav);
  try {
    const response = await fetch('content/guide.json', {signal: AbortSignal.timeout(12000)});
    if (!response.ok) throw new Error('Directory unavailable');
    const data = await response.json();
    for (const entry of data.entries.filter(e => ['projects.html','casebook.html','validation.html'].includes(e[0]))) {
      const link = document.createElement('a'); link.href = entry[0]; link.textContent = entry[1]; nav.append(link);
    }
  } catch {
    const link = document.createElement('a'); link.href = 'guide.html'; link.textContent = '전체 이용 안내'; nav.append(link);
  }
}
''')
print('Integrated flagship portfolio, casebook and validation journeys.')

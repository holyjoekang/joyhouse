"""Idempotent metadata pass; run after page-generating scripts."""
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://holyjoekang.github.io/joyhouse/'
QUERY_PAGES = {'idea.html', 'idea-service.html', 'faith-post.html', 'faith-series.html'}
DESCRIPTIONS = {
 'ieum.html': '이음브릿지 · 다음성장: B2B 기술기업의 고객 확보와 사업화를 지원하는 전문가 협업 사업의 공동 창업 검토안.',
 'retirement-bridge.htm': '나의 정년 시뮬레이션: 은퇴 시점과 연금 수급 사이의 생활비 공백을 입력 조건으로 살펴보는 계획 도구.',
 'senior-neighborhood.html': '라이프온 50+: 취미, 경력, 위치와 가용 시간에 맞는 일상 활동과 캘린더를 설계하는 개인 맞춤 생활 에이전트 시제품.',
 'simda.html': '심다 파트너스: 동문들의 경험과 네트워크를 청년 창업가에게 연결하는 투자·멘토링 파트너십 사업 제안.'
}

def main():
    changed = []
    for p in sorted(ROOT.iterdir()):
        # 3D is maintained independently; query pages receive ID-aware metadata at runtime.
        if p.suffix not in ('.html', '.htm') or p.name in {'3d.html', '404.html'}: continue
        s = p.read_text(encoding='utf-8')
        additions = []
        if p.name in DESCRIPTIONS and not re.search(r'<meta\b[^>]*name=["\']description["\']', s, re.I):
            additions.append('<meta name="description" content="' + escape(DESCRIPTIONS[p.name], quote=True) + '">')
        # Never consolidate all dynamic records into a bare shell canonical.
        if p.name not in QUERY_PAGES:
            if not re.search(r'<link\b[^>]*rel=["\']canonical["\']', s, re.I):
                additions.append('<link rel="canonical" href="' + BASE + p.name + '">')
            if not re.search(r'property=["\']og:url["\']', s, re.I):
                additions.append('<meta property="og:url" content="' + BASE + p.name + '">')
            if not re.search(r'property=["\']og:type["\']', s, re.I):
                additions.append('<meta property="og:type" content="website">')
            title = re.search(r'<title>(.*?)</title>', s, re.I | re.S)
            if title and not re.search(r'property=["\']og:title["\']', s, re.I):
                additions.append('<meta property="og:title" content="' + escape(title.group(1), quote=True) + '">')
        if not re.search(r'rel=["\']sitemap["\']', s, re.I):
            additions.append('<link rel="sitemap" type="application/xml" href="' + BASE + 'sitemap.xml">')
        if additions:
            block = '\n' + '\n'.join(additions) + '\n'
            if re.search(r'</head\s*>', s, re.I):
                s = re.sub(r'</head\s*>', lambda _: block + '</head>', s, count=1, flags=re.I)
            else:
                # Legacy .htm uses an implicit HTML head; insert before its style block.
                s = re.sub(r'<style\b', lambda _: block + '<style', s, count=1, flags=re.I)
            p.write_text(s, encoding='utf-8'); changed.append(p.name)
    print('Updated metadata: ' + ', '.join(changed))

if __name__ == '__main__': main()

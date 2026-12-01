"""Add verified deployment gates and complete entry-asset versioning."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
p = ROOT / '.github/workflows/pages.yml'
s = p.read_text(encoding='utf-8')
marker = '      # 배포마다 코드 폴더 이름을 바꿔'
gate = '''      - name: 사이트 경로와 아이디어 연결 검증
        run: |
          python scripts/upgrade_site_discovery.py
          python scripts/audit_site.py
          python tests/check_idea_journeys.py
'''
if 'python scripts/audit_site.py' not in s:
    s = s.replace(marker, gate + marker)
old = '''          sed -i -E "s#assets/site/(site|hella|museo|mentoring|meetings)\\.(css|js)\\"#assets/site/\\1.\\2?v=$V\\"#" *.html'''
lines = s.splitlines()
lines = ['          python scripts/version_site_assets.py --version "$V"' if 'sed -i -E' in line and 'assets/site/' in line else line for line in lines]
p.write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('Deployment checks and cache versioning updated.')

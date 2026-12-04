from pathlib import Path
p=Path(__file__).resolve().parents[1]
f=p/'.github/workflows/pages.yml'
s=f.read_text(encoding='utf-8')
if 'python scripts/build_living_lab.py' not in s:
 s=s.replace('          python scripts/upgrade_site_discovery.py','          python scripts/build_living_lab.py\n          python tests/check_living_lab.py\n          node --test tests/living-lab.test.mjs\n          python scripts/upgrade_site_discovery.py')
f.write_text(s,encoding='utf-8')
f=p/'CLAUDE.md';s=f.read_text(encoding='utf-8')
line='- Living AI Lab: follow docs/living-ai-lab-principles.md; build with python scripts/build_living_lab.py and run its checks.\n'
if line not in s: f.write_text(s.rstrip()+'\n'+line,encoding='utf-8')
f=p/'README.md';s=f.read_text(encoding='utf-8')
marker='<!-- LIVING-AI-LAB -->'
if marker not in s:
 s += '\n\n'+marker+'\n## Living AI Lab\n\nChatGPT·Claude와 함께 삶과 일을 업그레이드하는 개인 AI 실험장. 소개·AI 실험실·프로젝트·배움·기록의 다섯 입구에서 기존 방과 앱을 연결합니다.\n\n콘텐츠는 content/living-lab.json, 탐색 구조는 content/site-registry.json에서 관리합니다. 변경 후 python scripts/build_living_lab.py로 페이지와 실습 자료를 생성합니다. 운영·검증 절차는 [Living AI Lab 기준](docs/living-ai-lab-principles.md)을 따릅니다.\n'
f.write_text(s,encoding='utf-8')


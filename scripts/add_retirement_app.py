"""Register the retirement planner first in the existing data-driven app list."""
import json
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, help='Standalone planner HTML to import')
    args = parser.parse_args()
    app = ROOT / 'retirement-bridge.htm'
    if args.source:
        html = args.source.read_text(encoding='utf-8')
        html = html.replace('<nav><a href="#compare">', '<nav><a href="studio.html#apps">Joyhouse 작업실</a><a href="#compare">', 1)
        app.write_text(html, encoding='utf-8')
    if not app.exists():
        raise SystemExit('Supply --source for the first import')
    path = ROOT / 'content/rooms/oval.json'
    room = json.loads(path.read_text(encoding='utf-8'))
    entry = {
        'id': 'retirement-bridge', 'type': 'monitor',
        'x': 0.92, 'z': 0.45, 'facing': 'west', 'w': 1.6,
        'group': '노후·생활 설계',
        'title': '다음의 시간 · 정년·국민연금',
        'desc': '출생연도와 만 나이로 현행 제도와 정년연장 중재안을 비교하고, 국민연금 수급 시점·소득 공백·필요 생활자금·조기 및 연기 수령을 계산합니다. 2026.11.29 기준 미확정 중재안 시행 가정입니다.',
        'tech': 'HTML · JavaScript · 개인정보 전송 없음',
        'links': [
            {'label': '시뮬레이터 열기', 'url': 'retirement-bridge.htm'},
            {'label': '소스 보기', 'url': 'https://github.com/holyjoekang/joyhouse/blob/main/retirement-bridge.htm'}
        ],
        'bg': '#132d43'
    }
    items = [i for i in room['items'] if i.get('id') != entry['id']]
    first = next(i for i, item in enumerate(items) if item['type'] == 'monitor')
    items.insert(first, entry)
    room['items'] = items
    for item in items:
        if item.get('type') == 'sign' and item.get('title') == 'AI-Apps 작업실':
            item['text'] = '직접 만든 앱을 모니터에 모았습니다. 모니터를 누르면 설명과 앱·소스(GitHub)로 이어집니다.'
    path.write_text(json.dumps(room, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    path = ROOT / 'studio.html'
    text = path.read_text(encoding='utf-8').replace('직접 만든 AI 앱 11개', '직접 만든 AI 앱')
    text = text.replace('class="grid grid-3" data-render="apps"', 'class="grid grid-3" id="apps" data-render="apps"')
    path.write_text(text, encoding='utf-8')
    path = ROOT / 'content/pages.json'
    pages = json.loads(path.read_text(encoding='utf-8'))
    for item in pages['rooms']:
        if item.get('href') == 'studio.html':
            item['text'] = item['text'].replace('직접 만든 AI 앱 11개', '직접 만든 AI 앱')
    path.write_text(json.dumps(pages, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    assert next(i for i in items if i['type'] == 'monitor')['id'] == entry['id']
    print('Registered retirement planner as the first app; existing app order preserved.')

if __name__ == '__main__':
    main()

"""Version entry assets and their local module imports in the deployment copy."""
import argparse
import re
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--version', required=True)
    p.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    a = p.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_-]+', a.version): raise SystemExit('Invalid version')
    count = 0
    entry = re.compile(r'''(assets/site/[^"'<>?\s]+\.(?:js|css)|assets/site/courtyard\.webp)(?:\?[^"'<>\s]*)?(?=["'])''')
    local = re.compile(r'''((?:from\s*|import\s*\()\s*["'])(\.{1,2}/[^"'?]+\.js)(?:\?[^"']*)?(["'])''')
    for file in list(a.root.glob('*.html')) + list(a.root.glob('*.htm')):
        text = file.read_text(encoding='utf-8')
        changed, n = entry.subn(lambda m: m[1] + '?v=' + a.version, text)
        if n: file.write_text(changed, encoding='utf-8'); count += n
    for file in (a.root / 'assets/site').glob('*.js'):
        text = file.read_text(encoding='utf-8')
        changed, n = local.subn(lambda m: m[1] + m[2] + '?v=' + a.version + m[3], text)
        if n: file.write_text(changed, encoding='utf-8'); count += n
    print(f'Versioned {count} local asset references.')

if __name__ == '__main__': main()

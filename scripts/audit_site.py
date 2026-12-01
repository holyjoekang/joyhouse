"""Audit static site references without network requests.

Run in a full checkout: python scripts/audit_site.py
For a connector snapshot: --snapshot PATH ({inventory: [...], files: {path: text}}).
Dynamic paths and external URLs need separate runtime checks; this is not Lighthouse.
"""
import argparse
import json
import posixpath
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.meta, self.ids = [], {}, []
        self.has_title = False
        self.canonical = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'title': self.has_title = True
        if tag == 'meta': self.meta[a.get('name', a.get('property', ''))] = a.get('content', '')
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical = True
        if a.get('id'): self.ids.append(a['id'])
        for key in ('href', 'src'):
            if a.get(key): self.refs.append(a[key])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--snapshot', type=Path)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    if args.snapshot:
        snapshot = json.loads(args.snapshot.read_text(encoding='utf-8'))
        inventory = set(snapshot['inventory'])
        files = snapshot['files']
    else:
        inventory = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.parts}
        files = {p: (ROOT / p).read_text(encoding='utf-8') for p in inventory if p.endswith(('.html', '.htm', '.js', '.css')) and not p.startswith('scripts/')}
    missing, metadata, duplicate_ids = [], [], []
    checked, skipped = 0, 0
    def check(source, ref, kind='reference', relative=True):
        nonlocal checked, skipped
        if not ref or '${' in ref or '{' in ref or ref.startswith(('#', '//')):
            skipped += 1; return
        u = urlsplit(ref)
        if u.scheme or not u.path:
            skipped += 1; return
        path = unquote(u.path)
        if path.startswith('/joyhouse/'): path = path[len('/joyhouse/'):]
        elif path.startswith('/'):
            skipped += 1; return
        elif relative: path = posixpath.join(posixpath.dirname(source), path)
        path = posixpath.normpath(path)
        if path.endswith('/'): path += 'index.html'
        checked += 1
        if path not in inventory:
            missing.append({'source': source, 'reference': ref, 'resolved': path, 'kind': kind})
    html_count = 0
    for path, text in sorted(files.items()):
        if path.endswith(('.html', '.htm')):
            html_count += 1
            page = Page(); page.feed(text)
            for ref in page.refs: check(path, ref)
            duplicate_ids.extend({'source': path, 'id': x} for x in sorted(set(page.ids)) if page.ids.count(x) > 1)
            gaps = []
            if not page.has_title: gaps.append('title')
            for key in ('description', 'viewport'):
                if not page.meta.get(key): gaps.append(key)
            if gaps: metadata.append({'source': path, 'missing': gaps})
        elif path.endswith('.js'):
            for ref in re.findall(r'''(?:from\s*|import\s*\()\s*["'](\.[^"']+)["']''', text):
                check(path, ref, 'module import')
        elif path.endswith('.css'):
            for ref in re.findall(r'''url\(\s*["']?([^\s\)'";]+)''', text):
                check(path, ref, 'CSS asset')
    report = {
        'scope': {'source_files': len(files), 'html_pages': html_count, 'inventory_files': len(inventory), 'references_checked': checked, 'references_skipped': skipped},
        'missing_local_targets': missing, 'metadata_gaps': metadata, 'duplicate_html_ids': duplicate_ids,
        'limits': ['External URL availability not requested.', 'Dynamic template strings, runtime DOM, keyboard interaction and query-specific content require browser checks.', 'Metadata warnings are not search-indexing guarantees.']
    }
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 1 if missing or duplicate_ids else 0

if __name__ == '__main__':
    raise SystemExit(main())

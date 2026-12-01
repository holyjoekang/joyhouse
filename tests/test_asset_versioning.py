"""Deployment-copy versioning must cover htm pages and imported modules."""
import subprocess
import tempfile
from pathlib import Path

script = Path(__file__).resolve().parents[1] / 'scripts/version_site_assets.py'
with tempfile.TemporaryDirectory(prefix='joyhouse-cache-') as name:
    root = Path(name)
    (root / 'assets/site').mkdir(parents=True)
    (root / 'index.html').write_text('<script src="assets/site/site.js"></script>', encoding='utf-8')
    (root / 'retirement.htm').write_text('<link href="assets/site/new.css?v=old">', encoding='utf-8')
    (root / 'assets/site/site.js').write_text('import("./vision.js"); import x from "./child.js";', encoding='utf-8')
    for _ in range(2):
        subprocess.run(['python', str(script), '--root', str(root), '--version', 'abc123'], check=True)
    assert '?v=abc123' in (root / 'index.html').read_text(encoding='utf-8')
    assert 'new.css?v=abc123' in (root / 'retirement.htm').read_text(encoding='utf-8')
    js = (root / 'assets/site/site.js').read_text(encoding='utf-8')
    assert './vision.js?v=abc123' in js and './child.js?v=abc123' in js
    assert '?v=abc123?v=' not in js
print('PASS: HTML, HTM and module dependency cache versioning is idempotent.')

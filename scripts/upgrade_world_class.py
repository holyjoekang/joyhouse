"""World-class phase 1: privacy, accessibility tokens, image weight and safer deploy.

Idempotent. Every text edit checks its anchor so a drifted file fails loudly instead of silently.
Run: python scripts/upgrade_world_class.py && python scripts/build_living_lab.py
"""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
MARK = "/* world-class phase 1 */"


def read(p): return (ROOT / p).read_text(encoding="utf-8")
def write(p, s): (ROOT / p).write_text(s, encoding="utf-8", newline="\n")


def replace_once(path, old, new):
    s = read(path)
    if new in s: return
    if s.count(old) != 1: raise SystemExit(f"{path}: anchor not found exactly once: {old[:70]!r}")
    write(path, s.replace(old, new))


NAV_MARK = "/* Living AI Lab shared navigation */"


def append_block(path, css):
    """Add (or refresh) the marked block. In site.css it goes before the navigation block,
    because build_living_lab.py regenerates everything after NAV_MARK."""
    s = read(path)
    block = MARK + "\n" + css.strip() + "\n" + MARK + " end\n"
    s = re.sub(re.escape(MARK) + r"\n.*?" + re.escape(MARK) + r" end\n", "", s, flags=re.S)
    if NAV_MARK in s:
        head, tail = s.split(NAV_MARK, 1)
        s = head.rstrip("\n") + "\n" + block + "\n" + NAV_MARK + tail
    else:
        s = s.rstrip("\n") + "\n" + block
    write(path, s)


EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def redact_letters():
    """Published letters must not expose personal or third-party e-mail addresses."""
    count = 0
    for p in sorted((ROOT / "content/letters").glob("*.json")):
        s = p.read_text(encoding="utf-8")
        new, n = EMAIL.subn("[이메일 비공개]", s)
        new = new.replace("[mailto:[이메일 비공개]]", "")
        if n:
            json.loads(new)
            p.write_text(new, encoding="utf-8", newline="\n")
            count += n
    return count


def accessibility_css():
    # Gold (#b08d57) is 2.9:1 on paper: keep it for lines, use a darker tone for text (~5.3:1).
    replace_once("assets/site/site.css", "  --gold: #b08d57;", "  --gold: #b08d57;\n  --gold-text: #7d5f2e;")
    append_block("assets/site/site.css", """
html{scroll-padding-top:90px}
.eyebrow,.card-kicker,.pin-list b,.quote cite,.make-no,.v-act-no,.v-act-verb{color:var(--gold-text)}
.site-footer .footer-h{font:600 .95rem var(--sans);margin:0 0 14px}
""")
    append_block("assets/site/front-base.css", """
html{scroll-padding-top:90px}
""")
    append_block("assets/site/living-lab.css", """
.living-lab input:not([type=checkbox]):not([type=radio]),.living-lab select,.living-lab textarea{border-color:#6f7f78}
""")
    append_block("assets/site/courtyard.css", """
.garden-frame :is(a,button,summary):focus-visible{outline:3px solid #ffe5a9;outline-offset:2px;box-shadow:0 0 0 6px #102438}
.garden-heading::before{content:"";position:absolute;inset:-18px -28px -14px -22px;z-index:-1;border-radius:18px;background:radial-gradient(ellipse at 30% 45%,#10243899 0,#10243855 55%,transparent 80%)}
@media(max-width:600px){.garden-heading p,.garden-controls p{font-size:.85rem}}
.identity-strip{background:#f7f5ef;border-bottom:1px solid #d7ddd6;color:#183033}
.identity-inner{max-width:1328px;margin:auto;padding:clamp(28px,4vw,48px) clamp(18px,4vw,48px);display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:18px 48px;align-items:center}
.identity-name{margin:0;font-weight:700;color:#086c63;letter-spacing:.02em}
.identity-copy h2{margin:.2em 0 .3em;font:700 clamp(1.6rem,3vw,2.5rem)/1.25 var(--field-serif,Georgia,serif);letter-spacing:-.04em}
.identity-copy>p:last-child{margin:0;max-width:44em;color:#3d5351;line-height:1.7}
.identity-proof{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.identity-proof li{border:1px solid #c6d1c7;background:#fff;border-radius:999px;padding:6px 14px;font-size:.9rem;color:#2f4744}
.identity-actions{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:10px}
.identity-action{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border:1px solid #086c63;border-radius:6px;color:#086c63;font-weight:700;text-decoration:none}
.identity-action.primary{background:#086c63;color:#fff}
.identity-action:hover{background:#e4ece2}.identity-action.primary:hover{background:#054e47}
.identity-action:focus-visible{outline:3px solid #b46122;outline-offset:3px}
@media(max-width:760px){.identity-inner{grid-template-columns:1fr}}
""")


def compress_atlas():
    """3.7 MB PNG sprite -> WebP for the page, 1200x630 JPEG for link previews."""
    png = ROOT / "assets/site/watercolor-atlas.png"
    webp = ROOT / "assets/site/watercolor-atlas.webp"
    og = ROOT / "assets/site/og-sitemap.jpg"
    if png.exists():
        from PIL import Image
        im = Image.open(png).convert("RGB")
        im.save(webp, "WEBP", quality=82, method=6)
        w, h = im.size
        crop_h = round(w * 630 / 1200)
        top = (h - crop_h) // 2
        im.crop((0, top, w, top + crop_h)).resize((1200, 630), Image.LANCZOS).save(og, "JPEG", quality=84, optimize=True, progressive=True)
        png.unlink()
    for path in ("assets/site/sitemap.css", "scripts/build_visual_sitemap.py", "sitemap.html"):
        s = read(path)
        s = s.replace("https://holyjoekang.github.io/joyhouse/assets/site/watercolor-atlas.png", "https://holyjoekang.github.io/joyhouse/assets/site/og-sitemap.jpg")
        s = s.replace("watercolor-atlas.png", "watercolor-atlas.webp")
        write(path, s)


def safer_deploy():
    """Publish only the public site, not scripts, tests, internal docs or agent instructions."""
    replace_once(".github/workflows/pages.yml", """      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with:
          path: .""", """      - name: 공개 파일만 _site로 모으기
        run: |
          rsync -a --delete \\
            --exclude '.git' --exclude '.github' --exclude '_site' \\
            --exclude 'scripts' --exclude 'tests' --exclude 'docs' --exclude 'test-results' \\
            --exclude '/README.md' --exclude '/CHANGELOG.md' --exclude '/CLAUDE.md' --exclude '/AGENTS.md' \\
            ./ _site/
          test -f _site/index.html && test -f _site/.nojekyll && test ! -e _site/scripts
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with:
          path: _site""")
    replace_once(".github/workflows/living-lab-check.yml", """          python tests/check_idea_journeys.py
      - name: Install browser test tools""", """          python tests/check_idea_journeys.py
          python tests/check_world_class.py
      - name: Run remaining unit checks
        run: |
          python -m pip install beautifulsoup4==4.12.3
          python tests/check_family_letters.py
          python tests/check_validation.py
          python tests/test_asset_versioning.py
          python tests/test_travel_cities.py
          node --test tests/direct.test.mjs tests/travel-layout.test.mjs tests/travel-nature.test.mjs
          node --test tests/trust-3d.test.cjs
      - name: Install browser test tools""")


def main():
    n = redact_letters()
    accessibility_css()
    compress_atlas()
    safer_deploy()
    print(f"World-class phase 1 applied. Redacted {n} e-mail address(es).")


if __name__ == "__main__":
    main()

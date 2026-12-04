"""Guards for world-class phase 1: privacy, identity, structured data, discovery and deploy scope."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://holyjoekang.github.io/joyhouse/"
errors = []


def check(ok, msg):
    if not ok: errors.append(msg)


email = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
for p in (ROOT / "content/letters").glob("*.json"):
    check(not email.search(p.read_text(encoding="utf-8")), f"e-mail address published in {p.name}")

home = (ROOT / "index.html").read_text(encoding="utf-8")
profile = json.loads((ROOT / "content/profile.json").read_text(encoding="utf-8"))
check('class="identity-strip"' in home and profile["role"] in home, "home is missing the identity strip")
check(f'<title>{profile["seo"]["homeTitle"]}</title>' in home, "home title is not taken from profile.json")
for page in ("index.html", "about.html"):
    html = (ROOT / page).read_text(encoding="utf-8")
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    check(m is not None, f"{page} has no JSON-LD")
    if m:
        types = {n["@type"] for n in json.loads(m.group(1))["@graph"]}
        check("Person" in types, f"{page} JSON-LD lacks Person")

for page in ("index.html", "about.html", "contact.html", "lab.html", "work.html", "learn.html", "journal.html", "updates.html", "search.html", "experiment.html", "lesson.html"):
    html = (ROOT / page).read_text(encoding="utf-8")
    check('rel="icon"' in html, f"{page} has no favicon")
    check('name="twitter:card"' in html, f"{page} has no twitter:card")
    fallback = re.search(r'<section class="lab-fallback">(.*?)</section>', html, re.S)
    check(fallback and "<p></p>" not in fallback.group(1) and '<p class="lab-eyebrow"></p>' not in fallback.group(1), f"{page} renders an empty fallback paragraph")

contact = (ROOT / "contact.html").read_text(encoding="utf-8")
check(f'href="mailto:{profile["contact"]["email"]}"' in contact, "contact.html has no working mailto fallback")
check('href="contact.html"' in home and 'href="contact.html"' in (ROOT / "assets/site/site.js").read_text(encoding="utf-8"), "contact page is not linked from home and shared footer")

sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
for hub in ("index.html", "about.html", "lab.html", "work.html", "learn.html", "journal.html", "updates.html"):
    check(f"<loc>{BASE}{hub}</loc>" in sitemap, f"sitemap.xml is missing {hub}")

check("world-class phase 1" in (ROOT / "assets/site/site.css").read_text(encoding="utf-8"), "site.css lost the accessibility block")
check(not (ROOT / "assets/site/watercolor-atlas.png").exists(), "3.7 MB atlas PNG is back; use the WebP")
for p in ("assets/site/sitemap.css", "sitemap.html"):
    check("watercolor-atlas.png" not in (ROOT / p).read_text(encoding="utf-8"), f"{p} still references the PNG atlas")

pages = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
check("path: _site" in pages and "path: .\n" not in pages, "deploy must upload only _site")

tours = json.loads((ROOT / "content/hub-tours.json").read_text(encoding="utf-8"))["hubs"]
for hub, tour in tours.items():
    html = (ROOT / f"{hub}.html").read_text(encoding="utf-8")
    check('class="hub-tour"' in html and "assets/site/hub-tour.js" in html, f"{hub}.html is missing Tori's tour")
    check(html.count("<li data-color=") == len(tour["stations"]), f"{hub}.html tour does not list every station")
    for s in tour["stations"]:
        check((ROOT / s["href"].split("?")[0].split("#")[0]).exists(), f"{hub} tour links to a missing page: {s['href']}")

if errors:
    raise SystemExit("FAIL:\n- " + "\n- ".join(errors))
print("PASS: hub tours, privacy, identity strip, JSON-LD, favicons, sitemap hubs, image weight and deploy scope.")


# Children's names never appear on the public site (scripts/anonymize_children.py).
import sys as _sys
_sys.path.insert(0, str(ROOT / "scripts"))
from anonymize_children import LEFTOVER as _NAMES
for _p in [*(ROOT / "content/letters").glob("*.json"), ROOT / "content/family-letters.json", ROOT / "content/faith.json"]:
    assert not _NAMES.search(_p.read_text(encoding="utf-8")), f"child name in {_p.name}"
print("PASS: children appear only as 아들 and 딸.")

"""Content integrity and generated-page checks. Does not call external services."""
import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit, parse_qs

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import build_living_lab as builder
parser=argparse.ArgumentParser()
parser.add_argument("--inventory",type=Path)
args=parser.parse_args()
inventory={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}
if args.inventory:
 remote=json.loads(args.inventory.read_text(encoding="utf-8"))
 inventory.update(x["path"] for x in remote["tree"] if x["type"]=="blob")
data=builder.load("content/living-lab.json")
reg=builder.load("content/site-registry.json")
assert len(reg["navigation"])==6 and reg["navigation"][-1][0]=="lab.html", "six menus, AI lab last"
assert all(x in data["tagline"] for x in ("ChatGPT","Claude"))
ids={}
for collection in ("projects","experiments","lessons"):
 values=[x["id"] for x in data[collection]]
 assert len(values)==len(set(values)),collection
 assert all(re.fullmatch(r"[a-z0-9-]+",v) for v in values)
 ids[collection]=set(values)
for p in data["projects"]:
 assert p["runtime"] and p["tools"] and p["verification"]
 if p["experiment"]: assert p["experiment"] in ids["experiments"]
 if p["lesson"]: assert p["lesson"] in ids["lessons"]
for e in data["experiments"]:
 assert e["status"] in ("準備中","준비 중","진행 중","완료","보류")
 assert all(p in ids["projects"] for p in e["projects"])
 assert e["question"] and e["method"] and e["limitations"] and e["next"]
 if e["status"]=="준비 중":
  assert not e["result"],"Planned experiments must not claim results"
  assert all(m["observed"] is None for m in e["metrics"])
 for m in e["metrics"]: assert m["label"] and m["target"] and "observed" in m
for l in data["lessons"]:
 assert l["experiment"] in ids["experiments"]
 assert l["prerequisites"] and l["sample"] and len(l["steps"])>=3
 assert "\\n" not in l["sample"],"Sample contains literal slash-n"
 assert (ROOT/f'downloads/{l["id"]}.md').is_file()
 assert all(s["title"] and s["text"] and s["prompt"] and s["check"] for s in l["steps"])
def references(obj):
 if isinstance(obj,dict):
  for k,v in obj.items():
   if k in ("href","image") and isinstance(v,str):
    u=urlsplit(v)
    if not u.scheme:
     assert u.path in inventory,(k,v)
     if u.path in ("lesson.html","experiment.html"):
      collection="lessons" if u.path=="lesson.html" else "experiments"
      assert parse_qs(u.query).get("id",[""])[0] in ids[collection],v
   references(v)
 elif isinstance(obj,list):
  for v in obj: references(v)
references(data);references(reg)
for p in builder.PAGES:
 s=builder.read(p)
 assert 'id="main"' in s and 'id="lab-app"' in s and '<noscript>' in s
 assert 'living-lab.js' in s and 'rel="canonical"' in s
 assert 'lang="ko"' in s and 'name="description"' in s
# Build again: page content, discovery entries and labels must not drift or duplicate.
watched=list(builder.PAGES)+["assets/site/site.js","assets/site/site.css","content/guide.json","content/sitemap.json","content/making.json","scripts/upgrade_site_discovery.py"]
before={p:builder.read(p) for p in watched}
builder.main()
assert before=={p:builder.read(p) for p in watched},"Generator must be idempotent"
assert builder.read("assets/site/site.js").count('class="nav-search"')==1
assert "experiment.html" in builder.read("scripts/upgrade_site_discovery.py")
print(f"PASS: {len(data['projects'])} projects, {len(data['experiments'])} experiments, {len(data['lessons'])} lessons; references, provenance and repeatable build.")


"""Build all room directories from the same registry used by the menus."""
from pathlib import Path
import json, re

ROOT = Path(__file__).resolve().parents[1]


def read(p): return (ROOT / p).read_text(encoding="utf-8")
def write(p, s):
    f = ROOT / p
    if not f.exists() or f.read_text(encoding="utf-8") != s: f.write_text(s, encoding="utf-8", newline="\n")
def dump(p, d): write(p, json.dumps(d, ensure_ascii=False, indent=2) + "\n")


def build(reg, lab):
    summary = {p["href"]: p.get("summary", "") for p in reg["pages"]}
    summary.update({p["href"]: p.get("summary", "") for p in lab["projects"]})
    summary.update({"ideas.html#keep121": "서비스별 쓰임을 살펴보고 해외영업 회신 실험 계획을 읽습니다.", "index.html#themes": "연말연시 특집과 크리스마스 마을, 여행 사진을 다시 만납니다."})
    summary.update({r["href"]: r.get("summary", "") for r in lab.get("rooms", [])})
    summary.update({"experiment.html?id=" + e["id"]: e["summary"] for e in lab["experiments"]})
    summary.update({"lesson.html?id=" + l["id"]: l["summary"] for l in lab["lessons"]})
    def described(href):
        """Fall back to the page's own meta description."""
        if summary.get(href): return summary[href]
        f = ROOT / re.split(r"[?#]", href)[0]
        if href.startswith("https://") or not f.is_file(): return ""
        d = re.search(r'<meta name="description" content="([^"]*)"', f.read_text(encoding="utf-8"))
        return d.group(1) if d else ""
    nav = dict(reg["navigation"])
    HUBS = {
        "about": ("ABOUT", "소개의 모든 공간", "#086c63"), "journal": ("LIBRARY & WRITING", "서재와 글의 모든 공간", "#a17549"),
        "travel": ("TRAVEL & CHINA", "여행·중국의 모든 공간", "#b5483a"), "work": ("WORKSHOP", "작업실의 모든 공간", "#446e68"),
        "faith": ("FAITH & FAMILY", "신앙·가족의 모든 공간", "#7a8f5a"), "lab": ("AI LAB", "AI 실험실의 모든 공간", "#bc6044"),
        "learn": ("LEARNING", "배움과 실습의 모든 공간", "#2f7d8c"),
    }
    def entries(pairs, seen):
        out = []
        for href, title in pairs:
            if href in seen or href.endswith("index.html"): continue
            seen.add(href)
            out.append({"href": href, "title": title, "summary": described(href)})
        return out
    DETAIL = {"experiment.html", "lesson.html", "idea.html", "idea-service.html", "faith-post.html", "legacy-letter.html", "global-sales-chapter.html"}
    directory = {"note": "scripts/build_directory.py가 site-registry.json과 living-lab.json에서 생성합니다. 직접 고치지 마세요.", "hubs": {}}
    for hub, (eyebrow, title, color) in HUBS.items():
        page = hub + ".html"
        seen = {page}
        groups = [{"title": "", "items": entries(reg["subnavigation"].get(page, []), seen)}]
        more = [(p["href"], p["title"].split(" · ")[-1] if p["title"].startswith("토리아빠") else p["title"]) for p in reg["pages"] if p["group"] == hub]
        # Standalone pages filed under this menu (detail templates that need an id are skipped).
        for href, g in reg["groups"].items():
            if g != hub or href in DETAIL or not (ROOT / href).exists(): continue
            html = read(href)
            t = re.search(r"<title>(.*?)</title>", html, re.S)
            d = re.search(r'<meta name="description" content="([^"]*)"', html)
            name = re.sub(r"\s*[—|]\s*(Joyhouse|.*· Joyhouse)$", "", (t.group(1) if t else href).strip())
            name = name.split(" — ")[0]
            if " · " in name and name.split(" · ")[0] in ("작업실", "컨설팅 룸", "신앙"): name = name.split(" · ", 1)[1] if name.split(" · ")[0] != "신앙" else "말씀 연재 전체"
            more.append((href, name))
            summary.setdefault(href, d.group(1) if d else "")
        if hub == "work":
            elsewhere = {h for k, v in reg["subnavigation"].items() if k != page for h, _ in v}
            more += [(p["href"], p["title"]) for p in lab["projects"] if p.get("showInGarden", True) and p["href"] not in elsewhere]
        if hub == "lab":
            exp = entries([("experiment.html?id=" + e["id"], e["title"]) for e in lab["experiments"]], seen)
            for e, src in zip(exp, [x for x in lab["experiments"] if "experiment.html?id=" + x["id"] in {i["href"] for i in exp}]): e["summary"] = src["summary"]
            if exp: groups.append({"title": "실험 노트", "items": exp})
        if hub == "learn":
            les = entries([("lesson.html?id=" + l["id"], l["title"]) for l in lab["lessons"]], seen)
            for e in les: e["summary"] = next(l["summary"] for l in lab["lessons"] if "lesson.html?id=" + l["id"] == e["href"])
            groups[0]["items"] = les + groups[0]["items"]
        rest = entries(more, seen)
        if rest: groups.append({"title": "더 둘러보기", "items": rest})
        groups = [g for g in groups if g["items"]]
        directory["hubs"][hub] = {"eyebrow": eyebrow, "title": title, "color": color, "groups": groups}
    dump("content/hub-directory.json", directory)

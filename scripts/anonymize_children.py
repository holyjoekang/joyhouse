"""Keep the children's names off the public site: they appear only as 아들 and 딸 (두 자녀).

Covers the prayer list (content/faith.json and its source script), the 79 family letters
(content/letters/*.json, content/family-letters.json). scripts/build_family_letters.py calls
anonymize() on every file it writes, so a re-import cannot bring the names back.
Korean particles follow the new word (보석이가 -> 아들이, Sally는 -> 딸은).
Idempotent. Run: python scripts/anonymize_children.py
"""
from pathlib import Path
import json, re

ROOT = Path(__file__).resolve().parents[1]
ROLE = {"보석이": "아들", "보석": "아들", "Harry Kang군": "아들", "Harry": "아들",
        "효정이": "딸", "효정": "딸", "Sally Kang양": "딸", "Sally": "딸"}
# Particles that change once the name ends in a consonant (아들, 딸).
PARTICLE = {"가": "이", "는": "은", "와": "과", "를": "을", "야": "아", "랑": "이랑"}
NAME = re.compile(r"(Harry Kang군|Sally Kang양|보석이|효정이|보석|효정|Harry(?! Potter)|Sally)()(가|는|와|를|야|랑)?(?![가-힣])|"
                  r"(Harry Kang군|Sally Kang양|보석이|효정이|Harry(?! Potter)|Sally)")
LEFTOVER = re.compile(r"보석이|효정이|보석 명문대|효정 상위권|Harry(?! Potter)|Sally")


def _swap(m):
    if m.group(4):
        return ROLE[m.group(4)]
    word = ROLE[m.group(1)]
    return word + (m.group(2) or "") + PARTICLE.get(m.group(3) or "", m.group(3) or "")


def anonymize(text):
    return NAME.sub(_swap, text)


def main():
    targets = [*sorted((ROOT / "content/letters").glob("*.json")), ROOT / "content/family-letters.json",
               ROOT / "content/faith.json", ROOT / "scripts/faith_prayer_banners.py"]
    changed = 0
    for p in targets:
        s = p.read_text(encoding="utf-8")
        new = anonymize(s)
        new = new.replace("부부의 사랑과 자녀의 자립", "부부의 사랑과 두 자녀의 자립")
        if p.suffix == ".json": json.loads(new)
        if new != s:
            p.write_text(new, encoding="utf-8", newline="\n")
            changed += 1
    left = [p.name for p in targets if LEFTOVER.search(p.read_text(encoding="utf-8"))]
    if left: raise SystemExit(f"names remain in: {left}")
    b = ROOT / "scripts/build_family_letters.py"
    s = b.read_text(encoding="utf-8")
    hook = "def write(path, text):\n    p=ROOT/path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding='utf-8')"
    if "anonymize(text)" not in s:
        if s.count(hook) != 1: raise SystemExit("build_family_letters.py: write() anchor drifted")
        s = s.replace(hook, "from anonymize_children import anonymize  # children appear only as 아들 and 딸\n"
                      "def write(path, text):\n    text=anonymize(text)\n    p=ROOT/path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding='utf-8')")
        b.write_text(s, encoding="utf-8", newline="\n")
    t = ROOT / "tests/check_world_class.py"
    s = t.read_text(encoding="utf-8")
    if "anonymize_children" not in s:
        s += '''

# Children's names never appear on the public site (scripts/anonymize_children.py).
import sys as _sys
_sys.path.insert(0, str(ROOT / "scripts"))
from anonymize_children import LEFTOVER as _NAMES
for _p in [*(ROOT / "content/letters").glob("*.json"), ROOT / "content/family-letters.json", ROOT / "content/faith.json"]:
    assert not _NAMES.search(_p.read_text(encoding="utf-8")), f"child name in {_p.name}"
print("PASS: children appear only as 아들 and 딸.")
'''
        t.write_text(s, encoding="utf-8", newline="\n")
    print(f"Anonymized children's names in {changed} files.")


if __name__ == "__main__":
    main()

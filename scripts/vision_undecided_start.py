"""The start of the third 30 years is not decided yet: drop '2027 하반기' and the fixed 2027.9 start.

Edits content/vision.json and its generator scripts/vision_third30.py so a re-run keeps the wording. Idempotent.
Run: python scripts/vision_undecided_start.py && python scripts/add_home_overview.py && python scripts/build_living_lab.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPLACE = [
    ("57~87세 · 2027 하반기~2057", "57~87세 · 다음 30년"),
    ("1970년에 태어나 1996년 2월 삼성에 입사했습니다. 2027년 하반기, 새로운 30년이 시작됩니다.",
     "1970년에 태어나 1996년 2월 삼성SDS에 입사했습니다. 새로운 30년의 출발 시기는 아직 정하지 않았습니다."),
    ('"2026.10~27.8"', '"지금"'),
    ('"2027.9~28"', '"시기 미정"'),
]


def main():
    for rel in ["content/vision.json", "scripts/vision_third30.py"]:
        f = ROOT / rel
        s = f.read_text(encoding="utf-8")
        for old, new in REPLACE:
            s = s.replace(old, new)
        if "하반기" in s: raise SystemExit(f"{rel}: '하반기' still present")
        f.write_text(s, encoding="utf-8", newline="\n")
    print("Vision start date marked undecided.")


if __name__ == "__main__":
    main()

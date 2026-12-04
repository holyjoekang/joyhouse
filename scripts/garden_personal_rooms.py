"""Give the home garden to the person: the big central house becomes 소개 · 사랑채, AI moves to the small water pavilion.

Stops (garden-model.js ids): about (central house, 소개) · library (서재와 글 + 신앙·가족) · travel (달맞이 문, 여행·중국)
· work (작업실) · lab (물빛 정자, AI 실험실 + 배움). The tour walks them in menu order, AI last.
Then render the poster/pins (scripts/render_courtyard.py) and build (scripts/build_living_lab.py).
Idempotent; anchors must exist exactly once.
"""
from pathlib import Path
import subprocess, sys

ROOT = Path(__file__).resolve().parents[1]


def edit(path, pairs):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if new in s and old not in s: continue
        if s.count(old) != 1: raise SystemExit(f"{path}: anchor not found exactly once: {old[:70]!r}")
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")


def main():
    edit("assets/site/garden-model.js", [
        ('{id:"lab", name:"AI 실험실", href:"lab.html", x:-2.9', '{id:"about", name:"소개 · 사랑채", href:"about.html", x:-2.9'),
        ('{id:"library",name:"서재",href:"library.html"', '{id:"library",name:"서재와 글",href:"journal.html"'),
        ('{id:"welcome",name:"달맞이 문",href:"about.html"', '{id:"travel",name:"여행·중국",href:"travel.html"'),
        ('{id:"learn",name:"물빛 교실",href:"learn.html"', '{id:"lab",name:"AI 실험실",href:"lab.html"'),
        ('  b.setZone("welcome");', '  b.setZone("travel");'),
        ('  b.setZone("learn");', '  b.setZone("lab");'),
    ])
    edit("assets/site/garden-scene.js", [('const tourOrder = ["welcome","lab","work","learn","library"];',
                                          'const tourOrder = ["about","library","travel","work","lab"];  // menu order, AI last')])
    edit("assets/site/garden-night.js", [('room.id==="learn" ? .36', 'room.id==="lab" ? .36')])
    edit("scripts/courtyard_home.py", [
        ('''ROOMS = {  # personal rooms first, the two AI rooms last
    "welcome": ("about", "소개 · 달맞이 문", "달 모양 문에서 집주인 토리아빠를 만나요. 커리어 30년과 앞으로의 30년을 소개합니다."),
    "library": ("journal", "서재와 글 · 여행·중국 · 신앙·가족", "책장에서 글 한 편을 골라요. 읽은 책과 블로그, 다녀간 도시와 중국 이야기, 가족에게 쓴 편지가 기다립니다."),
    "work": ("work", "작업실", "직접 만든 앱과 대표 사업, 사업 아이디어와 멘토링 기록을 둘러보세요."),
    "lab": ("lab", "AI 실험실", "ChatGPT·Claude로 이 집을 짓고 시험한 실험의 질문과 결과를 읽어 보세요."),
    "learn": ("learn", "AI 배움 · 물빛 교실", "물 위에 펼친 책에서 수업을 골라요. 같은 요청으로 두 AI의 답을 비교해 보세요."),
}
ALSO = {"journal": ("travel", "faith")}  # the library room also opens the travel and faith menus''',
         '''ROOMS = {  # menu order: the person's rooms first, the AI pavilion last
    "about": ("about", "소개 · 사랑채", "정원 한가운데 사랑채에서 집주인 토리아빠를 만나요. 커리어 30년과 앞으로의 30년을 소개합니다."),
    "library": ("journal", "서재와 글 · 신앙·가족", "책장에서 글 한 편을 골라요. 읽은 책과 블로그, 말씀 노트, 가족에게 쓴 편지가 기다립니다."),
    "travel": ("travel", "여행·중국 · 달맞이 문", "달 모양 문을 나서면 1996년부터 다녀간 도시와 베이징·중국 13년의 이야기가 펼쳐집니다."),
    "work": ("work", "작업실", "직접 만든 앱과 대표 사업, 사업 아이디어와 멘토링 기록을 둘러보세요."),
    "lab": ("lab", "AI 실험실 · 물빛 정자", "물 위 작은 정자에서 ChatGPT·Claude로 이 집을 짓고 시험한 실험과 따라 하는 AI 실습을 만나요."),
}
ALSO = {"journal": ("faith",), "lab": ("learn",)}  # rooms that also open a second menu'''),
        ('            primary += [(other_hub, nav[other_hub]), *registry["subnavigation"].get(other_hub, [])]',
         '            primary += [(other_hub, nav.get(other_hub, "배움과 실습")), *registry["subnavigation"].get(other_hub, [])]'),
        ('        if group == "learn":\n            extra.extend(("lesson.html?id="', '        if group == "lab":\n            extra.extend(("lesson.html?id="'),
        ('''        opened = " open" if room_id=="welcome" else ""''', '''        opened = " open" if room_id=="about" else ""'''),
        ('토리가 달맞이 문과 물빛 교실 사이를 걷는다.', '토리가 사랑채 앞뜰과 달맞이 문 사이를 걷는다.'),
    ])
    edit("tests/browser_courtyard.py", [
        ('[("서재","library.html"),("AI 실험실","lab.html"),("작업실","work.html"),("달맞이 문","about.html"),("물빛 교실","learn.html")]',
         '[("소개","about.html"),("서재와 글","journal.html"),("여행·중국","travel.html"),("작업실","work.html"),("AI 실험실","lab.html")]'),
        ('expect(guide.locator("#room-learn")).to_have_attribute("open","")', 'expect(guide.locator("#room-lab")).to_have_attribute("open","")'),
        ('html.locator(".garden-pin",has_text="서재").click()\n        expect(html).to_have_url(base+"library.html")',
         'html.locator(".garden-pin",has_text="서재와 글").click()\n        expect(html).to_have_url(base+"journal.html")'),
    ])
    # The about-page tour shares the garden's name for the house of 소개.
    edit("scripts/theme_hub_tours.py", [('"about": {"theme": "moon", "place": "달맞이 문"', '"about": {"theme": "moon", "place": "사랑채 달빛 뜰"')])
    edit("content/hub-tours.json", [('"place": "달맞이 문"', '"place": "사랑채 달빛 뜰"')])
    subprocess.run([sys.executable, str(ROOT / "scripts/render_courtyard.py")], check=True)
    print("Garden: 소개 · 서재와 글 · 여행·중국 · 작업실 · AI 실험실 (small pavilion, last)")


if __name__ == "__main__":
    main()

"""Trim the home to what only the home shows: intro numbers, 'Joyhouse의 방들' and the career timeline.

Removed because each repeats a room the directory already introduces: featured projects
('왜 이 프로젝트들이 첫 화면에 있을까요'), recent posts and books (서재와 글), most-visited cities (여행·중국),
and the AI lab banner with the OISO case (AI 실험실). front.picks stays in content/living-lab.json
because the garden's 작업실 room still lists those direct links.
Idempotent. Run: python scripts/drop_home_featured.py && python scripts/build_living_lab.py
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def main():
    f = ROOT / "assets/site/fieldnotes.js"
    s = f.read_text(encoding="utf-8")
    s = s.replace("    ${featuredProjects(data)}\n", "")
    start = s.find("function featuredProjects(data) {")
    if start >= 0:
        end = s.index("\n}\n", start) + 3
        s = s[:start] + s[end:].lstrip("\n")
    if "featuredProjects" in s: raise SystemExit("fieldnotes.js: featuredProjects still referenced")
    a = s.find("  const recentPosts = ")
    if a >= 0:
        s = s[:a] + s[s.index('  return `<section class="field-section home-intro"', a):]
    a = s.find("\n    ${recentPosts || recentBooks ?")
    if a >= 0:
        s = s[:a] + s[s.index("`;\n}\n\nexport function frontPage", a):]
    a = s.find("export function frontPage(data, roomCard, extra) {")
    if a >= 0 and "home-lab-banner" in s:
        b = s.index("\n}\n", a) + 3
        s = s[:a] + '''export function frontPage(data, roomCard, extra) {
  return `${personalSections(data, extra)}
    <p class="field-imprint"><a href="updates.html">Joyhouse v${esc(data.version)} · 변경 기록</a><a href="sitemap.html">수채화 사이트맵 →</a></p>`;
}
''' + s[b:]
    s = s.replace("  const {registry, timeline, cities, books, posts} = extra || {};", "  const {registry, timeline, cities, books} = extra || {};")
    f.write_text(s, encoding="utf-8", newline="\n")

    t = ROOT / "tests/browser_living_lab.py"
    s = t.read_text(encoding="utf-8")
    old = '''  picks=page.locator(".field-tools")
  expect(picks.get_by_role("heading",name="KeepMentor")).to_be_visible()
  expect(picks.get_by_role("heading",name="바로타")).to_have_count(0)
  work_menu=page.locator("#room-work")
  expect(work_menu.locator('a[href*="barota-five"]')).to_have_count(0)
  for label,url in [("여행 지도 열기","https://holyjoekang.github.io/my-travel-map/"),("서재 둘러보기","https://holyjoekang.github.io/mybookshelf/app/")]:
   expect(picks.get_by_role("link",name=label+" →")).to_have_attribute("href",url)
   expect(work_menu.locator(f'a[href="{url}"]')).to_have_count(1)'''
    new = '''  expect(page.locator("#featured")).to_have_count(0)  # the featured-projects section was retired
  work_menu=page.locator("#room-work")
  expect(work_menu.locator('a[href*="barota-five"]')).to_have_count(0)
  for url in ["https://holyjoekang.github.io/my-travel-map/","https://holyjoekang.github.io/mybookshelf/app/"]:
   expect(work_menu.locator(f'a[href="{url}"]')).to_have_count(1)'''
    if new not in s:
        if s.count(old) != 1: raise SystemExit("browser_living_lab.py: picks anchor drifted")
        t.write_text(s.replace(old, new), encoding="utf-8", newline="\n")
    js = ROOT / "assets/site/living-lab.js"
    j = js.read_text(encoding="utf-8")
    j = j.replace('''  const [timeline, cities, books, posts] = await Promise.all(["data/timeline.json","data/cities.json","data/books_top20.json","data/blog_latest.json"].map(optional));
  if (timeline || cities || books || posts) {''', '''  const [timeline, cities, books] = await Promise.all(["data/timeline.json","data/cities.json","data/books_top20.json"].map(optional));
  if (timeline || cities || books) {''').replace("frontPage(data, roomCard, {registry, timeline, cities, books, posts})", "frontPage(data, roomCard, {registry, timeline, cities, books})")
    js.write_text(j, encoding="utf-8", newline="\n")
    s = t.read_text(encoding="utf-8")
    s = s.replace('''  page.get_by_role("link",name="대표 실험 읽기 →").click()''', '''  expect(page.locator("#ai-lab, #projects, .home-cities, .home-list")).to_have_count(0)  # rooms are not repeated below
  go("experiment.html?id=weekly-ranking")''')
    t.write_text(s, encoding="utf-8", newline="\n")
    print("Home trimmed to intro, rooms and career.")


if __name__ == "__main__":
    main()

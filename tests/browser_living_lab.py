"""Real browser journeys against a complete checkout; Playwright is CI-only."""
from functools import partial
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
import json
from playwright.sync_api import sync_playwright,expect
from reader_journeys import check_readers
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"test-results"
OUT.mkdir(exist_ok=True)
class QuietHandler(SimpleHTTPRequestHandler):
 def log_message(self,*args): pass
server=ThreadingHTTPServer(("127.0.0.1",0),partial(QuietHandler,directory=str(ROOT)))
Thread(target=server.serve_forever,daemon=True).start()
BASE=f"http://127.0.0.1:{server.server_port}/"
data=json.loads((ROOT/"content/living-lab.json").read_text(encoding="utf-8"))
routes=["index.html","about.html","lab.html","work.html","learn.html","journal.html","updates.html","search.html","experiment.html?id=living-lab","lesson.html?id=my-first-lab"]
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch()
  context=browser.new_context(viewport={"width":1440,"height":1000},reduced_motion="reduce")
  page=context.new_page()
  errors=[]
  page.on("pageerror",lambda error:errors.append(str(error)))
  def go(route):
   page.goto(BASE+route,wait_until="networkidle")
   expect(page.locator("#lab-app")).to_have_attribute("aria-busy","false")
   expect(page.locator("#main h1")).to_have_count(1)
  for width in [1440,768,390]:
   page.set_viewport_size({"width":width,"height":1000 if width>600 else 844})
   for route in routes:
    go(route)
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"),(route,width,"horizontal overflow")
    assert page.locator("#lab-retry").count()==0,(route,"data failure")
    # All visible images must load; scroll lazy images into view.
    for img in page.locator("#lab-app img").all():
     img.scroll_into_view_if_needed()
     expect(img).to_be_visible()
     expect(img).to_have_js_property("complete",True)
     assert img.evaluate("(img)=>img.naturalWidth>0"),(route,img.get_attribute("src"))
   go("index.html")
   page.screenshot(path=str(OUT/f"home-{width}.png"),full_page=True)
  page.set_viewport_size({"width":390,"height":844})
  go("index.html")
  toggle=page.get_by_role("button",name="메뉴",exact=True)
  toggle.click()
  expect(toggle).to_have_attribute("aria-expanded","true")
  lab_menu=page.locator('#nav details[data-parent="lab.html"]')
  lab_menu.locator("summary").click()
  expect(lab_menu.locator("a").last).to_be_visible()
  page.keyboard.press("Escape")
  expect(lab_menu.locator("summary")).to_be_focused()
  expect(toggle).to_have_attribute("aria-expanded","true")
  lab_menu.locator("summary").press("Enter")
  lab_menu.get_by_role("link",name="AI 실험실 전체 보기").click()
  expect(page).to_have_url(BASE+"lab.html")
  toggle.click();page.keyboard.press("Escape")
  expect(toggle).to_have_attribute("aria-expanded","false")
  expect(toggle).to_be_focused()
  page.get_by_role("button",name="준비 중",exact=True).click()
  expect(page.locator(".lab-experiment")).to_have_count(sum(e["status"]=="준비 중" for e in data["experiments"]))
  page.get_by_role("button",name="진행 중",exact=True).click()
  expect(page.locator(".lab-experiment")).to_have_count(sum(e["status"]=="진행 중" for e in data["experiments"]))
  go("work.html")
  page.get_by_role("button",name="만드는 법",exact=True).click()
  expect(page.locator(".lab-facts")).to_have_count(len(data["projects"]))
  page.locator("#project-filter").select_option(label="시제품")
  expect(page.locator(".lab-project")).to_have_count(sum(p["status"]=="시제품" for p in data["projects"]))
  go("search.html")
  page.locator("#search-input").fill("주간")
  page.locator("#search-category").select_option("lesson")
  expect(page.locator(".lab-search-results article")).to_have_count(1)
  page.locator(".lab-search-results a").click()
  expect(page).to_have_url(BASE+"lesson.html?id=weekly-data")
  expect(page.locator('link[rel="canonical"]')).to_have_attribute("href","https://holyjoekang.github.io/joyhouse/lesson.html?id=weekly-data")
  box=page.locator("[data-step]").first
  box.check();page.reload(wait_until="networkidle")
  expect(page.locator("[data-step]").first).to_be_checked()
  expect(page.locator("#lesson-progress")).to_contain_text("1 / 4")
  page.get_by_role("button",name="강의 보기",exact=True).click()
  expect(page.locator("body")).to_have_class("living-lab lab-presenting")
  page.get_by_role("button",name="강의 보기 종료",exact=True).click()
  page.get_by_role("button",name="진행 체크 초기화").click()
  expect(page.locator("[data-step]").first).not_to_be_checked()
  page.locator("[data-copy]").first.click()
  expect(page.locator("#copy-status")).not_to_be_empty()
  for route in ["lesson.html?id=missing","experiment.html?id=%3Cscript%3E"]:
   go(route);expect(page.locator("#lab-app h1")).to_contain_text("찾을 수 없습니다")
  # Network failure keeps a retry and existing-room routes; retry really recovers.
  page.route("**/content/living-lab.json",lambda r:r.fulfill(status=503,body="unavailable"))
  go("learn.html")
  expect(page.locator("#lab-retry")).to_be_visible()
  page.unroute("**/content/living-lab.json")
  page.locator("#lab-retry").click()
  expect(page.locator(".lab-lesson-card")).to_have_count(3)
  # Storage restrictions do not prevent completing a lesson.
  private=browser.new_context(viewport={"width":390,"height":844})
  private.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
  pp=private.new_page()
  pp.goto(BASE+"lesson.html?id=evidence-first",wait_until="networkidle")
  pp.locator("[data-step]").first.check()
  expect(pp.locator("#storage-note")).to_contain_text("현재 화면")
  go("index.html")
  expect(page.locator("#featured")).to_have_count(0)  # the featured-projects section was retired
  ov=page.locator("#overview")
  expect(ov.get_by_role("heading",name="경험을 기록하고, AI로 실험하고, 다음 세대와 잇는 집")).to_be_visible()
  expect(ov.locator(".ov-purpose-card")).to_have_count(3)
  expect(ov.locator(".ov-steps li.is-now")).to_have_count(1)
  expect(ov.locator("img")).to_have_count(6)
  work_menu=page.locator("#room-work")
  expect(work_menu.locator('a[href*="barota-five"]')).to_have_count(0)
  for url in ["https://holyjoekang.github.io/my-travel-map/","https://holyjoekang.github.io/mybookshelf/app/"]:
   expect(work_menu.locator(f'a[href="{url}"]')).to_have_count(1)
  expect(page.locator("#ai-lab, #projects, .home-cities, .home-list")).to_have_count(0)  # rooms are not repeated below
  go("experiment.html?id=weekly-ranking")
  expect(page.locator(".field-table")).to_contain_text("컴팩트 전자레인지")
  expect(page.locator(".lab-reading")).to_contain_text("상승 48개")
  page.locator(".lab-evidence a[href*=weekly-data]").click()
  page.get_by_role("link",name="비교 노트 작성").click()
  form=page.locator(".sheet-form")
  expect(form.locator("textarea[name=prompt]")).to_contain_text("지난주")
  for field,value in [("ChatGPT","A 답변"),("Claude","B 답변"),("judgment","상품 ID로 대조했다.")]:
   form.locator(f"textarea[name={field}]").fill(value)
  with page.expect_download() as event:
   form.get_by_role("button",name="비교 노트 내려받기").click()
  download=event.value
  assert download.suggested_filename=="joyhouse-weekly-data-comparison.txt"
  note=Path(download.path()).read_text(encoding="utf-8-sig")
  assert all(v in note for v in ["주간","A 답변","B 답변","상품 ID로 대조했다."])
  go("search.html?q=심다&type=idea")
  expect(page.locator("#search-results a").first).to_contain_text("심다")
  page.locator("#search-input").fill("블루베리")
  page.reload(wait_until="networkidle")
  expect(page.locator("#search-input")).to_have_value("블루베리")
  expect(page.locator("#search-category")).to_have_value("idea")
  expect(page.locator("#search-results a").first).to_contain_text("블루베리")
  go("about.html#english")
  expect(page.locator("#english")).to_be_in_viewport()
  # Keyboard skip link works, and the old rooms retain the shared new navigation.
  go("index.html");page.keyboard.press("Tab")
  expect(page.locator(".skip")).to_be_focused()
  page.keyboard.press("Enter")
  expect(page.locator("#main")).to_be_focused()
  for route in ["studio.html","making.html","family.html","sitemap.html"]:
   page.goto(BASE+route,wait_until="networkidle")
   expect(page.locator("#nav details")).to_have_count(6)
   page.locator(".menu-toggle").click()
   page.locator("#nav summary",has_text="서재와 글").click()
   expect(page.locator("#nav").get_by_role("link",name="나의 서재",exact=True)).to_be_visible()
  page.set_viewport_size({"width":1440,"height":980})
  go("index.html?season=christmas")
  # A small wheel notch advances one screen; a continuous gesture stays on its landing.
  page.mouse.move(720, 450)
  page.mouse.wheel(0, 20)
  page.wait_for_function("Math.abs(document.querySelector('.garden-cover').getBoundingClientRect().top) < 2")
  page.wait_for_timeout(250)  # a separate wheel gesture
  page.mouse.wheel(0, 30)
  page.wait_for_function("Math.abs(document.querySelector('#chapter-about').getBoundingClientRect().top) < 2")
  page.wait_for_timeout(250)
  page.evaluate("""() => {
   const wheel = node => node.dispatchEvent(new WheelEvent('wheel', {deltaY: 2, bubbles: true, cancelable: true}));
   wheel(document.querySelector('#chapter-about'));
   for (let i = 0; i < 8; i++) wheel(document.querySelector('#chapter-journal'));
  }""")
  page.wait_for_function("Math.abs(document.querySelector('#chapter-journal').getBoundingClientRect().top) < 2")
  go("index.html")
  groups=page.locator("#nav details")
  groups.nth(0).locator("summary").hover()
  expect(groups.nth(0)).to_have_attribute("open","")
  groups.nth(3).locator("summary").hover()
  expect(groups.nth(3)).to_have_attribute("open","")
  expect(groups.nth(0)).not_to_have_attribute("open","")
  groups.nth(3).get_by_role("link",name="사업 아이디어").click()
  expect(page).to_have_url(BASE+"ideas.html")
  for width in (1366, 390):
   page.set_viewport_size({"width":width,"height":900})
   go("search.html?q=KeepSignal&type=idea")
   page.locator('#search-results a[href="ideas.html#keep121"]').click()
   expect(page.locator("#keep121 a.keep-service")).to_have_count(11)
   expect(page.locator(".idea-card")).to_have_count(36)
   assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"),width
   page.locator("#keep121").screenshot(path=str(OUT/f"keep-portfolio-{width}.png"))
   page.locator('#keep121 a[href="experiment.html?id=export-reply"]').click()
   expect(page.locator(".lab-metrics article")).to_have_count(3)
   expect(page.locator(".lab-metrics")).to_contain_text("미측정")
   page.locator('.lab-evidence a[href="ideas.html#keep121"]').click()
   page.locator('.idea-filter [data-f="D"]').click()
   expect(page.locator('.idea-card:visible:not([data-theme="D"])')).to_have_count(0)
   page.locator('.keep-related a[href*="sme-ax-consulting"]').click()
   expect(page.locator('.idea-ps')).to_be_visible()
  assert not errors,errors
  private.close();context.close()
  check_readers(browser,BASE)
  browser.close()
  print("PASS: 30 responsive page visits; navigation, filters, search, lesson state, clipboard, failure recovery, storage restrictions and preserved rooms.")
finally:
 server.shutdown()


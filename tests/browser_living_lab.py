"""Real browser journeys against a complete checkout; Playwright is CI-only."""
from functools import partial
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
import json
from playwright.sync_api import sync_playwright,expect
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
   expect(page.locator("#lab-app h1")).to_have_count(1)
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
  page.locator("#nav").get_by_role("link",name="AI 실험실",exact=True).click()
  expect(page).to_have_url(BASE+"lab.html")
  toggle.click();page.keyboard.press("Escape")
  expect(toggle).to_have_attribute("aria-expanded","false")
  expect(toggle).to_be_focused()
  page.get_by_role("button",name="준비 중",exact=True).click()
  expect(page.locator(".lab-experiment")).to_have_count(5)
  page.get_by_role("button",name="진행 중",exact=True).click()
  expect(page.locator(".lab-experiment")).to_have_count(1)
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
  # Keyboard skip link works, and the old rooms retain the shared new navigation.
  go("index.html");page.keyboard.press("Tab")
  expect(page.locator(".skip")).to_be_focused()
  page.keyboard.press("Enter")
  expect(page.locator("#main")).to_be_focused()
  for route in ["studio.html","making.html","family.html","sitemap.html"]:
   page.goto(BASE+route,wait_until="networkidle")
   expect(page.locator("#nav a")).to_have_count(7)
  assert not errors,errors
  private.close();context.close();browser.close()
  print("PASS: 30 responsive page visits; navigation, filters, search, lesson state, clipboard, failure recovery, storage restrictions and preserved rooms.")
finally:
 server.shutdown()


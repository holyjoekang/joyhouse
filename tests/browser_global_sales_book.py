"""Workbook regression checks on desktop/mobile using the local checkout."""
import json
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
BOOK=json.loads((ROOT/"content/global-sales-book.json").read_text(encoding="utf-8"))
WORK=json.loads((ROOT/"content/global-sales-workbook.json").read_text(encoding="utf-8"))
assert len(BOOK["chapters"])==11
assert sum(len(c["exercises"]) for c in BOOK["chapters"])==29
assert all(len(WORK["chapters"][c["id"]]["labs"])==len(c["exercises"]) for c in BOOK["chapters"])
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(("127.0.0.1",0),partial(Quiet,directory=str(ROOT)))
Thread(target=server.serve_forever,daemon=True).start()
base=f"http://127.0.0.1:{server.server_port}/"
try:
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        context=browser.new_context(viewport={"width":1440,"height":900},permissions=["clipboard-read","clipboard-write"],accept_downloads=True,reduced_motion="reduce")
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        def go(route):
            page.goto(base+route,wait_until="domcontentloaded")
            expect(page.locator("#main h1")).to_be_visible()
            assert not page.locator("#gs-retry").count()
        for width in (1440,390):
            page.set_viewport_size({"width":width,"height":900})
            go("global-sales-intro.html")
            expect(page.locator(".wb-toc a")).to_have_count(11)
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),("intro",width)
            go("global-sales-book.html")
            expect(page.locator('a[href="global-sales-intro.html"]').first).to_be_visible()
            expect(page.locator(".wb-deliver li")).to_have_count(len(WORK["hub"]["deliverables"]))
            page.wait_for_load_state("load")
            wide=page.evaluate("[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1&&!e.closest('.gs-table,.wb-svg,.wb-gantt')).slice(0,6).map(e=>e.tagName+'.'+e.className+':'+Math.round(e.getBoundingClientRect().right))")
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),("hub",width,wide)
            for ch in BOOK["chapters"]:
                go("global-sales-chapter.html?id="+ch["id"])
                expect(page.locator(".gs-ex")).to_have_count(len(ch["exercises"]))
                expect(page.locator(".wb-lab")).to_have_count(len(ch["exercises"]))
                expect(page.locator("#wb-visuals .wb-viz").first).to_be_visible()
                assert page.locator(".wb-outs .wb-art, .wb-outs .wb-viz").count()>=len(ch["exercises"]),ch["id"]
                expect(page.locator("#wb-project-text")).to_be_attached()
                assert not page.locator(".wb-story, [data-wb-node]").count()
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),(ch["id"],width)
        go("global-sales-book.html")
        page.locator('input[name="company"]').fill("검증회사")
        page.locator('#gs-ctx button[type="submit"]').click()
        go("global-sales-chapter.html?id=ch06")
        expect(page.locator("#wb-project-text")).to_contain_text("검증회사")
        expect(page.locator("#prompt-0")).to_contain_text("[담당 인원]")
        page.locator('[data-wb-copy="wb-sample-0"]').click()
        expect(page.locator("#copy-0")).to_contain_text("복사")
        with page.expect_download() as d:
            page.locator('[data-wb-save="wb-result-0"]').click()
        assert d.value.suggested_filename=="ch06-wb-result-0.md"
        page.locator("#wb-range-0").fill("10")
        expect(page.locator("#wb-calctext")).to_contain_text("월 영업이익: 12,500")
        page.locator("input[data-key]").first.check()
        page.reload(wait_until="domcontentloaded")
        expect(page.locator("input[data-key]").first).to_be_checked()
        assert not errors,errors
        browser.close()
finally:
    server.shutdown()
print("Global sales workbook desktop/mobile checks passed.")

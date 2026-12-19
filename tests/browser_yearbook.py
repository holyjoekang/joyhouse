"""Season boundaries, all menus, article anchors and a local-only New Year letter."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
out = root / "test-results"
out.mkdir(exist_ok=True)


class Silent(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check(browser, base):
    ctx = browser.new_context(reduced_motion="reduce", accept_downloads=True)
    ctx.route("https://**/*", lambda r: r.abort())
    page = ctx.new_page()
    page.set_default_timeout(12000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(base+"yearbook.html")
    expect(page.locator(".yb-post")).to_have_count(5)
    expect(page.locator(".yb-tools a")).to_have_count(6)
    assert page.locator(".yb-cover img").evaluate("e => e.naturalWidth > 0")
    nav = page.locator("#nav")
    toggle = page.locator(".menu-toggle")
    for w,h in [(1440,900),(1090,415),(768,1024),(390,844),(320,540)]:
        page.set_viewport_size({"width":w,"height":h})
        page.screenshot(path=out/f"yearbook-{w}.png")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"), w
        if w <= 1080:
            toggle.click()
        expect(nav.locator("summary")).to_have_count(6)
        for group in nav.locator("details").all():
            summary = group.locator("summary")
            summary.focus()
            page.keyboard.press("Enter")
            last = group.locator("a").last
            last.scroll_into_view_if_needed()
            expect(last).to_be_in_viewport(ratio=.95)
            assert group.locator("a").evaluate_all("els=>els.every(a=>a.offsetHeight>=44 && a.getBoundingClientRect().right<=innerWidth+1)")
            page.keyboard.press("Escape")
            expect(summary).to_be_focused()
        if w <= 1080:
            page.keyboard.press("Escape")
            expect(toggle).to_be_focused()
    for anchor in ("memory", "posts", "keep", "plan", "note"):
        page.locator(f'.yb-index a[href="#{anchor}"]').click()
        expect(page.locator(f"#{anchor} h2")).to_be_in_viewport()
        top = page.locator("#"+anchor).bounding_box()["y"]
        assert 64 <= top <= 100, (anchor, top)
    for i, text in enumerate(("설산의 아침","함께 걷기")):
        page.locator("textarea").nth(i).fill(text)
    with page.expect_download() as dl:
        page.locator("#note button").click()
    letter = dl.value.path().read_text(encoding="utf-8-sig")
    assert "설산의 아침" in letter and "함께 걷기" in letter
    page.goto(base+"search.html?q=2027+새해")
    page.locator('#search-results a[href="yearbook.html"]').click()
    expect(nav.locator('a[href="yearbook.html"]')).to_have_attribute("aria-current","page")
    page.goto(base+"yearbook.html#keep")
    expect(page.locator("#keep h2")).to_be_in_viewport()
    page.goto(base+"journal.html")
    expect(page.locator('#hub-directory a[href="yearbook.html"]')).to_have_count(1)
    page.route("**/weather-scene.js*", lambda r:r.abort())
    for date,title in [("2026-12-19","크리스마스"),("2026-12-26","새해"),("2027-01-31","새해"),("2027-02-01","별빛")]:
        page.clock.set_fixed_time(date+"T00:00:00Z")
        page.goto(base)
        expect(page.locator("html")).to_have_attribute("data-season-ready","")
        expect(page.locator("#hero-title")).to_contain_text(title)
        expect(page.locator(".hero-issue")).to_have_count(int(title!="별빛"))
        if title=="새해":
            for w,h in [(1440,900),(768,1024),(390,844),(320,540)]:
                page.set_viewport_size({"width":w,"height":h})
                assert page.evaluate("document.querySelector('.hero-copy').getBoundingClientRect().bottom < document.querySelector('.sky-bar').getBoundingClientRect().top"), w
                if date=="2026-12-26":
                    page.screenshot(path=out/f"new-year-{w}.png")
            page.locator(".hero-issue").click()
            expect(page.locator(".yb-post")).to_have_count(5)
    page.locator(".hero-secondary").click()
    page.locator(".issue-open").click()
    expect(page.locator(".yb-post")).to_have_count(5)
    assert not errors, errors
    ctx.close()


with ThreadingHTTPServer(("127.0.0.1",0),partial(Silent,directory=str(root))) as server:
    Thread(target=server.serve_forever,daemon=True).start()
    with sync_playwright() as pw:
        check(pw.chromium.launch(),f"http://127.0.0.1:{server.server_port}/")
    server.shutdown()
print("PASS: yearbook, menus, issue links, KST dates, download and search")

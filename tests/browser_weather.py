"""Weather and archive journeys with deterministic network, date and GPU."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
out = ROOT / "test-results"
out.mkdir(exist_ok=True)

class Handler(SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.0"
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(ROOT)))
Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}/"

def check(page):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda msg: errors.append(msg.text) if "Shader Error" in msg.text else None)
    page.context.route("https://fonts.**/*", lambda r: r.abort())
    def report(route):
        # Include a cold API response while the renderer is downloading.
        from time import sleep
        sleep(1.2)
        route.fulfill(json={"current":{
            "weather_code":61 if "latitude=35.18" in route.request.url else 0,
            "is_day":0, "temperature_2m":-3, "wind_speed_10m":8}})
    page.route("https://api.open-meteo.com/**", report)
    page.clock.set_fixed_time("2026-12-18T13:00:00Z")
    page.goto(base)
    hero = page.locator("#season-hero")
    expect(hero.locator("canvas")).to_be_visible(timeout=15000)
    expect(hero.locator("h1")).to_have_text("토리의 크리스마스 거리")
    expect(page.locator(".home-chapters")).to_be_hidden()
    expect(page.locator(".garden-cover")).to_be_hidden()
    expect(page.locator("#place")).to_contain_text("서울 · 맑음 -3°C")
    expect(hero).to_have_attribute("data-phase","night")
    sky_patch = {"x":250,"y":85,"width":1100,"height":160}
    page.locator("#motion").click()
    before = page.screenshot(clip=sky_patch)
    page.evaluate("""() => new Promise(resolve => {
      const control = document.getElementById('motion');
      control.click();
      let frames = 0;
      function check() {
        if (++frames < 8) requestAnimationFrame(check);
        else { control.click(); resolve(); }
      }
      requestAnimationFrame(check);
    })""")
    assert page.screenshot(clip=sky_patch)!=before, "Sleigh and lights should animate"
    for width,height in [(1440,900),(390,844),(320,680),(768,1024),(1024,720)]:
        page.set_viewport_size({"width":width,"height":height})
        page.wait_for_timeout(320)
        page.screenshot(path=out / f"sky-{width}.png")
        print(width,page.locator(".hero-copy").bounding_box(),page.locator(".sky-bar").bounding_box(),flush=True)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1")
        assert page.locator(".hero-copy").evaluate("e => e.getBoundingClientRect().bottom < document.querySelector('.sky-bar').getBoundingClientRect().top")
    page.set_viewport_size({"width":1280,"height":800})
    for sky in ["rain","snow","cloud","storm","fog","clear"]:
        page.locator(f'[data-sky="{sky}"][type=button]').click()
        expect(hero).to_have_attribute("data-sky",sky)
        expect(page.locator("#place")).to_contain_text("미리보기")
        if sky in ("snow","rain"):
            page.screenshot(path=out / f"sky-{sky}.png")
    page.locator("#place").click()
    page.emulate_media(reduced_motion="reduce")
    page.get_by_role("button",name="부산",exact=True).click()
    expect(page.locator("#place")).to_contain_text("부산 · 비")
    page.reload()
    expect(page.locator("#place")).to_contain_text("부산 · 비")
    page.locator(".hero-secondary").click()
    page.locator("#themes").screenshot(path=out/"themes.png")
    assert page.evaluate("new Set([...document.querySelectorAll('[id]')].map(e=>e.id)).size===document.querySelectorAll('[id]').length")
    page.locator(".special-start").click()
    expect(page.locator("html")).to_have_attribute("data-season","christmas")
    expect(page.locator(".home-chapter")).to_have_count(7)
    expect(page.locator(".garden-cover")).to_be_visible()
    expect(page.locator(".sleigh").first).to_be_attached()
    page.goto(base+"about.html")
    assert not page.locator("html").get_attribute("data-season")
    page.wait_for_load_state("networkidle")
    page.goto(base+"faith.html?season=christmas")
    expect(page.locator("html")).to_have_attribute("data-season","christmas")
    page.clock.set_fixed_time("2027-04-15T03:00:00Z")
    page.route("https://api.open-meteo.com/**",lambda r:r.abort())
    page.goto(base)
    expect(page.locator("#place")).to_contain_text("날씨 연결 안 됨")
    expect(hero.locator("h1")).to_have_text("토리의 별빛 정원")
    expect(hero).to_have_attribute("data-phase","day")
    expect(hero.locator("canvas")).to_be_visible()
    page.screenshot(path=out/"sky-day.png")
    # A fresh visit without the renderer also checks that no prior module cache is needed.
    fallback = page.context.new_page()
    page.close()
    fallback.on("pageerror",lambda error: errors.append(str(error)))
    fallback.clock.set_fixed_time("2026-12-18T03:00:00Z")
    fallback.route("https://api.open-meteo.com/**",lambda r:r.abort())
    fallback.route("**/weather-scene.js*",lambda r:r.abort())
    fallback.goto(base,wait_until="domcontentloaded")
    expect(fallback.locator("#season-hero")).to_have_attribute("data-fallback","true")
    expect(fallback.locator(".hero-art>svg").first).to_be_visible()
    expect(fallback.locator(".sleigh animateMotion").first).to_be_attached()
    expect(fallback.locator("#season-hero")).to_have_attribute("data-phase","day")
    fallback.screenshot(path=out/"street-day.png")
    start = fallback.locator(".hero-art .sleigh").bounding_box()
    fallback.wait_for_timeout(450)
    assert fallback.locator(".hero-art .sleigh").bounding_box()["x"] != start["x"]
    fallback.clock.set_fixed_time("2026-12-18T13:00:00Z")
    fallback.locator('[data-sky="snow"][type=button]').click()
    expect(fallback.locator("#season-hero")).to_have_attribute("data-phase","night")
    fallback.screenshot(path=out/"street-night.png")
    expect(fallback.locator(".hero-secondary")).to_have_attribute("href","#themes")
    fallback.close()
    assert not errors,errors
    print("PASS: weather, preview, fallback, city persistence, calendar and tours.")

try:
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        context=browser.new_context(viewport={"width":1440,"height":900}, reduced_motion="no-preference")
        check(context.new_page())
        browser.close()
finally:
    server.shutdown()

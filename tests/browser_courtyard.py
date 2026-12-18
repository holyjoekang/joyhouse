"""Verify the HTML map, real WebGL movement and cold mobile transfer separately."""
import json
import gzip
from pathlib import Path
from functools import partial
from threading import Thread
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright, expect

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"test-results"
OUT.mkdir(exist_ok=True)
class Silent(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(("127.0.0.1",0), partial(Silent,directory=str(ROOT)))
Thread(target=server.serve_forever,daemon=True).start()
base=f"http://127.0.0.1:{server.server_port}/"
tour=base+"?season=none"
def to_garden(pg):
    pg.evaluate("document.getElementById('garden-frame').scrollIntoView()")
    pg.wait_for_timeout(100)
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        ctx=browser.new_context(viewport={"width":390,"height":844},has_touch=True,is_mobile=True,reduced_motion="reduce")
        page=ctx.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        cdp=ctx.new_cdp_session(page)
        cdp.send("Network.enable")
        cdp.send("Network.emulateNetworkConditions",{"offline":False,"latency":40,"downloadThroughput":1250000,"uploadThroughput":625000})
        page.goto(tour,wait_until="load")
        expect(page.locator(".garden-pin")).to_have_count(5)
        expect(page.locator(".garden-poster")).to_have_js_property("complete",True)
        assert page.locator(".garden-poster").evaluate("el => el.naturalWidth")>0
        assert not page.locator("#garden-stage canvas").count()  # the hero's snow canvas is not WebGL
        first=page.evaluate("""() => ({ loadMs:Math.round(performance.getEntriesByType('navigation')[0].loadEventEnd),posterEndMs: Math.round(performance.getEntriesByType('resource').find(r=>r.name.includes('courtyard.webp')).responseEnd), requests:performance.getEntriesByType('resource').map(r=>new URL(r.name).pathname) })""")
        assert not any("three-r180" in path or "garden-scene" in path or "garden-model" in path or path.endswith("/site.js") for path in first["requests"])
        assert (ROOT/"assets/site/courtyard.webp").stat().st_size<=55*1024
        to_garden(page)
        stage=page.locator("#garden-stage")
        viewport=page.viewport_size
        box=stage.bounding_box()
        assert abs(box["width"]-viewport["width"])<=2 and abs(box["height"]-viewport["height"])<=2,box
        guide=page.locator("#garden-guide")
        guide.locator(":scope > summary").click()
        registry=json.loads((ROOT/"content/site-registry.json").read_text(encoding="utf-8"))
        expected={url for url,_ in registry["navigation"]}
        expected.update(url for children in registry["subnavigation"].values() for url,_ in children)
        links=set(guide.locator("a").evaluate_all("elements => elements.map(a=>a.getAttribute('href'))"))
        assert expected.issubset(links),expected-links
        guide.locator(":scope > summary").click()
        page.screenshot(path=str(OUT/"courtyard-mobile.png"))
        page.get_by_role("button",name="3D 산책 시작").click()
        expect(page.locator("#garden-stage")).to_have_attribute("data-state","live",timeout=30000)
        canvas=page.locator("#garden-stage canvas")
        expect(canvas).to_be_focused()
        def frame():return canvas.screenshot()
        before=frame()
        page.keyboard.down("ArrowDown")
        page.wait_for_timeout(350)
        page.keyboard.up("ArrowDown")
        assert frame()!=before, "Arrow keys must visibly move Tori"
        page.locator("#garden-expand").click()
        expect(page.locator("#garden-expand")).to_have_attribute("aria-pressed","true")
        page.get_by_role("button",name="정원 전체",exact=True).click()
        for name,href in [("소개","about.html"),("서재와 글","journal.html"),("여행·중국","travel.html"),("작업실","work.html"),("AI 실험실","lab.html")]:
            pin=page.locator(".garden-pin",has_text=name)
            expect(pin).to_have_attribute("href",href)
            pin.hover()
            card=page.locator("#garden-stage .scene-card")
            expect(card).to_be_visible()
            expect(card).to_contain_text(name)
            expect(card.locator(".scene-card-go")).to_have_attribute("href",href)
        page.locator(".garden-pin",has_text="작업실").click()
        expect(page).to_have_url(base+"work.html")
        page.goto(tour);to_garden(page)
        page.get_by_role("button",name="3D 산책 시작").click()
        expect(page.locator("#garden-stage")).to_have_attribute("data-state","live",timeout=30000)
        guide.locator(":scope > summary").click()
        guide.locator("#room-lab > summary").click()
        expect(guide.locator("#room-lab")).to_have_attribute("open","")
        course=guide.get_by_role("link",name="주간 데이터 비교",exact=True)
        expect(course).to_be_visible()
        course.click()
        expect(page).to_have_url(base+"lesson.html?id=weekly-data")
        page.goto(tour);to_garden(page)
        page.get_by_role("button",name="3D 산책 시작").click()
        page.get_by_role("button",name="토리가 골라줘").click()
        expect(page.locator("#garden-enter")).to_be_visible(timeout=18000)
        chosen=page.locator("#garden-enter").get_attribute("href")
        page.locator("#garden-enter").click()
        expect(page).to_have_url(base+chosen)
        page.goto(tour);to_garden(page)
        page.get_by_role("button",name="3D 산책 시작").click()
        expect(page.locator("#garden-stage")).to_have_attribute("data-state","live")
        page.get_by_role("button",name="지도로 보기").click()
        expect(canvas).to_have_count(0)
        page.route("**/garden-scene.js*",lambda r:r.abort())
        page.reload();to_garden(page)
        page.get_by_role("button",name="3D 산책 시작").click()
        expect(page.locator("#garden-status")).to_contain_text("지도로")
        page.locator(".garden-pin",has_text="AI 실험실").click()
        expect(page).to_have_url(base+"lab.html")
        nojs=browser.new_context(java_script_enabled=False,viewport={"width":390,"height":844})
        html=nojs.new_page()
        html.goto(base)
        html.locator(".garden-pin",has_text="서재와 글").click()
        expect(html).to_have_url(base+"journal.html")
        nojs.close()
        ctx.close()
        desktop=browser.new_page(viewport={"width":1440,"height":900},reduced_motion="no-preference")
        desktop.goto(tour);to_garden(desktop)
        expect(desktop.locator("#garden-stage")).to_have_attribute("data-state","live",timeout=30000)
        desktop.screenshot(path=str(OUT/"courtyard-desktop.png"))
        desktop.mouse.move(720,450)
        desktop.mouse.wheel(0,30)
        desktop.wait_for_function("Math.abs(document.querySelector('#chapter-about').getBoundingClientRect().top) < 2")
        desktop.locator("#chapter-learn").evaluate("node => node.scrollIntoView({behavior:'instant'})")
        desktop.mouse.wheel(0,30)
        expect(desktop.locator("#identity-title")).to_be_in_viewport()
        desktop.close()  # release the desktop WebGL contexts before mobile auto-start
        phone=browser.new_context(viewport={"width":390,"height":844},has_touch=True,is_mobile=True,reduced_motion="no-preference")
        auto=phone.new_page()
        auto.goto(tour);to_garden(auto)
        expect(auto.locator("#garden-stage")).to_have_attribute("data-state","live",timeout=30000)
        auto_canvas=auto.locator("#garden-stage canvas")
        before=auto_canvas.screenshot()
        auto.wait_for_timeout(450)
        assert before!=auto_canvas.screenshot(),"Tori should move on the first mobile screen without input"
        expect(auto.locator("#garden-whisper")).to_be_visible(timeout=15000)
        auto.screenshot(path=str(OUT/"courtyard-auto-mobile.png"))
        phone.close()
        # Record separate size for deferred rendering, including both upstream modules.
        engine=sum(len(gzip.compress((ROOT/p).read_bytes())) for p in ["assets/three-r180/three.core.min.js","assets/three-r180/three.module.min.js","assets/site/garden-model.js","assets/site/garden-scene.js","assets/site/garden-night.js"])
        result={"mobileScenario":"390px, reduced motion, first visit, HTTP localhost, 10 Mbps, 40ms latency, uncompressed static server","posterBytes":(ROOT/"assets/site/courtyard.webp").stat().st_size,"threeBytesBeforeInteractionReducedMotion":0,"deferred3DGzipBytes":engine,**first}
        print("COURTYARD_MEASUREMENT "+json.dumps(result,ensure_ascii=False))
        (OUT/"courtyard-performance.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
        assert not errors,errors
        browser.close()
finally:
    server.shutdown()

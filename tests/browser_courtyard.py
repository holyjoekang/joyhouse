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
        page.goto(base,wait_until="load")
        expect(page.locator(".garden-pin")).to_have_count(3)
        expect(page.locator(".garden-poster")).to_have_js_property("complete",True)
        assert page.locator(".garden-poster").evaluate("el => el.naturalWidth")>0
        assert not page.locator("canvas").count()
        first=page.evaluate("""() => ({ loadMs:Math.round(performance.getEntriesByType('navigation')[0].loadEventEnd),posterEndMs: Math.round(performance.getEntriesByType('resource').find(r=>r.name.includes('courtyard.webp')).responseEnd), requests:performance.getEntriesByType('resource').map(r=>new URL(r.name).pathname) })""")
        assert not any("three-r180" in path or "garden-scene" in path or "garden-model" in path or path.endswith("/site.js") for path in first["requests"])
        assert (ROOT/"assets/site/courtyard.webp").stat().st_size<=55*1024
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
        canvas.click(position={"x":int(canvas.bounding_box()["width"]*.54),"y":int(canvas.bounding_box()["height"]*.64)})
        for name,href in [("서재","library.html"),("AI 실험실","lab.html"),("작업실","work.html")]:
            page.locator(".garden-pin",has_text=name).click()
            entry=page.locator("#garden-enter")
            expect(entry).to_be_visible(timeout=18000)
            expect(entry).to_have_attribute("href",href)
            expect(entry).to_contain_text(name)
            expect(page).to_have_url(base)
        page.get_by_role("button",name="토리가 골라줘").click()
        expect(page.locator("#garden-enter")).to_be_visible(timeout=18000)
        chosen=page.locator("#garden-enter").get_attribute("href")
        page.locator("#garden-enter").click()
        expect(page).to_have_url(base+chosen)
        page.goto(base)
        page.get_by_role("button",name="3D 산책 시작").click()
        expect(page.locator("#garden-stage")).to_have_attribute("data-state","live")
        page.get_by_role("button",name="지도로 보기").click()
        expect(canvas).to_have_count(0)
        page.route("**/garden-scene.js*",lambda r:r.abort())
        page.reload()
        page.get_by_role("button",name="3D 산책 시작").click()
        expect(page.locator("#garden-status")).to_contain_text("지도로")
        page.locator(".garden-pin",has_text="AI 실험실").click()
        expect(page).to_have_url(base+"lab.html")
        nojs=browser.new_context(java_script_enabled=False,viewport={"width":390,"height":844})
        html=nojs.new_page()
        html.goto(base)
        html.locator(".garden-pin",has_text="서재").click()
        expect(html).to_have_url(base+"library.html")
        nojs.close()
        desktop=browser.new_page(viewport={"width":1440,"height":900},reduced_motion="no-preference")
        desktop.goto(base)
        expect(desktop.locator("#garden-stage")).to_have_attribute("data-state","live",timeout=30000)
        desktop.screenshot(path=str(OUT/"courtyard-desktop.png"))
        phone=browser.new_context(viewport={"width":390,"height":844},has_touch=True,is_mobile=True,reduced_motion="no-preference")
        auto=phone.new_page()
        auto.goto(base)
        expect(auto.locator("#garden-stage")).to_have_attribute("data-state","live",timeout=30000)
        auto_canvas=auto.locator("#garden-stage canvas")
        before=auto_canvas.screenshot()
        auto.wait_for_timeout(450)
        assert before!=auto_canvas.screenshot(),"Tori should move on the first mobile screen without input"
        auto.screenshot(path=str(OUT/"courtyard-auto-mobile.png"))
        phone.close()
        # Record separate size for deferred rendering, including both upstream modules.
        engine=sum(len(gzip.compress((ROOT/p).read_bytes())) for p in ["assets/three-r180/three.core.min.js","assets/three-r180/three.module.min.js","assets/site/garden-model.js","assets/site/garden-scene.js"])
        result={"mobileScenario":"390px, reduced motion, first visit, HTTP localhost, 10 Mbps, 40ms latency, uncompressed static server","posterBytes":(ROOT/"assets/site/courtyard.webp").stat().st_size,"threeBytesBeforeInteractionReducedMotion":0,"deferred3DGzipBytes":engine,**first}
        print("COURTYARD_MEASUREMENT "+json.dumps(result,ensure_ascii=False))
        (OUT/"courtyard-performance.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
        assert not errors,errors
        browser.close()
finally:
    server.shutdown()

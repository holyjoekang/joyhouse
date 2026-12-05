"""Check the reading scale against rendered content, including asynchronously replaced articles."""
from playwright.sync_api import expect


def check_readers(browser, base):
    context = browser.new_context(viewport={"width": 375, "height": 812}, reduced_motion="reduce")
    # Remote photos and fonts are not dependencies of reading or adjusting the text.
    context.route("https://**/*", lambda route: route.abort())
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))

    def open_page(path):
        page.goto(base + path, wait_until="domcontentloaded")
        expect(page.locator(".jh-size").first).to_be_visible()

    def choose(label):
        box = page.locator(".jh-size").first
        if box.get_attribute("open") is None:
            box.locator("summary").click()
        box.get_by_role("radio", name=label, exact=True).check()
        expect(box.locator("output")).to_have_text(label)
        return box

    open_page("legacy.html")
    expect(page.locator(".letter-card")).to_have_count(79)
    expect(page.locator(".jh-size output")).to_have_text("보통")
    page.get_by_role("link", name="첫 편지부터 읽기", exact=False).click()
    text = page.locator(".letter-body p").first
    expect(text).to_have_css("font-size", "18px")
    expect(text).to_have_css("line-height", "29.52px")
    expect(page.locator(".reader-heading h1")).to_have_css("font-size", "28px")
    expect(text).to_have_css("color", "rgb(41, 41, 41)")
    assert text.bounding_box()["x"] == 16
    for size, label in [(16, "작게"), (18, "보통"), (20, "크게"), (22, "아주크게"), (24, "최대크게")]:
        box = choose(label)
        expect(text).to_have_css("font-size", f"{size}px")
    page.keyboard.press("Escape")
    expect(box.locator("summary")).to_be_focused()
    page.locator(".reader-pager a").first.click()
    expect(page.locator(".letter-body p").first).to_have_css("font-size", "24px")
    page.reload()
    expect(page.locator(".jh-size output")).to_have_text("최대크게")
    expect(page.get_by_role("button", name="인쇄", exact=True)).to_be_visible()
    for route, selector in [
        ("faith-post.html?id=entrust", ".faith-article > p"),
        ("global-sales-chapter.html?id=ch01", ".gs-summary p:not(.gs-eyebrow)"),
        ("experiment.html?id=weekly-ranking", ".lab-question"),
        ("lesson.html?id=my-first-lab", ".lab-lesson-step > p:not([class])"),
        ("idea.html?id=simda-partners", ".idea-ps li"),
        ("casebook.html", ".cb-context p:not(.cb-eyebrow)"),
    ]:
        open_page(route)
        expect(page.locator(selector).first).to_have_css("font-size", "24px")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), route
    page.locator("[data-case]").nth(1).click()
    expect(page.locator(".jh-size")).to_have_count(1)
    expect(page.locator(".jh-size output")).to_have_text("최대크게")
    page.set_viewport_size({"width": 1440, "height": 900})
    open_page("legacy-letter.html?id=221730425079")
    assert page.locator(".letter-body").bounding_box()["width"] == 740
    assert not errors, errors
    context.close()

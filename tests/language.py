"""Run with Python, Playwright and Edge. No network or web server required."""
from pathlib import Path
from playwright.sync_api import expect, sync_playwright

root = Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(reduced_motion="reduce")
    page.set_default_timeout(4500)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("https://**/*", lambda route: route.abort())
    toggle = page.locator(".language-switch")
    page.goto((root / "index.html").as_uri())
    assert toggle.inner_text() == "繁體"
    original = page.locator("main").inner_text()
    toggle.focus()
    page.keyboard.press("Enter")
    assert page.locator("html").get_attribute("lang") == "zh-TW"
    assert "葉君豪" in page.locator("#fde-title").inner_text()
    assert "課程" in page.locator("#resource-search").get_attribute("placeholder")
    for width in (320, 375, 414, 768, 1061, 1280, 1440):
        page.set_viewport_size({"width": width, "height": 900})
        assert page.locator(".header-inner").evaluate("""header => {
            const brand = header.querySelector('.brand').getBoundingClientRect()
            const actions = header.querySelector('.header-links').getBoundingClientRect()
            return header.scrollWidth <= header.clientWidth + 1 && brand.right <= actions.left
        }"""), width
    toggle.click()
    assert page.locator("main").inner_text() == original
    search = page.locator("#resource-search")
    search.fill("课程")
    titles = page.locator(".resource-card h3").all_inner_texts()
    search.fill("課程")
    assert titles and titles == page.locator(".resource-card h3").all_inner_texts()
    toggle.click()
    assert search.input_value() == "課程"
    page.locator("#clear-resource").click()
    page.locator('[data-kind="doubao"]').click()
    page.locator("#btn-load-more").click()
    assert page.locator(".resource-card").count() == 54
    assert "顯示" in page.locator("#resource-count").inner_text()
    page.reload()
    assert toggle.inner_text() == "简体"
    page.locator('.nav a[href="quiz.html"]').click()
    page.wait_for_url("**/quiz.html", wait_until="domcontentloaded")
    assert "練習" in page.title(), page.title()
    page.locator("#choices button").first.click()
    assert "正確答案" in page.locator("#answer").inner_text()
    toggle.click()
    assert "正确答案" in page.locator("#answer").inner_text()
    assert page.locator("#next").is_enabled()
    toggle.click()
    page.locator("#next").click()
    assert "單選" in page.locator("#question").inner_text()
    for path in ("practices/2128038374506561536.html", "doubao/articles/row-003.html"):
        page.goto((root / path).as_uri())
        page.locator("#seg-search").fill("這")
        assert page.locator("#transcript-body mark").first.inner_text() == "這", path
    page.add_init_script("""Object.defineProperty(navigator, 'clipboard', {
        value: {writeText: async text => {window.copiedText = text}}
    })""")
    page.goto((root / "courses/2128452387520569344.html").as_uri())
    copy = page.locator("pre .copy-btn").first
    copy.click()
    copied = page.evaluate("window.copiedText")
    assert "這個" in copied and "複製" not in copied, copied
    expect(copy).to_have_text("已複製")
    toggle.click()
    expect(copy).to_have_text("复制")
    page.goto((root / "courses/2128098579874451456.html").as_uri())
    code = page.locator(".prompt-box code").first
    source = code.inner_text()
    toggle.click()
    assert code.inner_text() == source
    assert not errors, errors
    browser.close()
    print("Language switching, mobile layout, persistence, search and quiz state passed.")

"""Optional Playwright smoke test. Run from the repository root with Chromium installed."""
from pathlib import Path
from shutil import which
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright


def local_only(route):
    url = urlsplit(route.request.url)
    path = Path(unquote(url.path).lstrip("/") or "index.html").resolve()
    if url.hostname == "local.test" and path.is_relative_to(Path.cwd()) and path.is_file():
        route.fulfill(path=path)
    else:
        route.abort()


def exercise(page, width):
    page.set_viewport_size({"width": width, "height": 900})
    page.goto("https://local.test/")
    if width < 900:
        page.click(".menu-toggle")
        page.click('.mobile-drawer summary:text("Industries")')
        assert page.locator('.mobile-drawer a:text("Diagnostic labs")').is_visible()
        page.keyboard.press("Escape")
    page.locator(".voice-actions a").first.click()
    assert page.inner_text("[data-enquiry-heading]").startswith("Request a live")
    page.click("#contact-form button")
    assert page.locator("[name=name]").evaluate("e => e === document.activeElement")
    page.goto("https://local.test/ai-pbx-pricing-pakistan.html#estimate")
    page.click("#estimate button")
    assert "400" in page.inner_text("#estimate output")
    page.fill("[name=days]", "1")
    page.fill("[name=duration]", "1")
    page.fill("[name=share]", "100")
    for count, expected in [(200, "Starter"), (201, "Essential"), (401, "Growth"),
                            (751, "Business"), (1401, "Scale"), (2501, "Discuss")]:
        page.fill("[name=calls]", str(count))
        page.click("#estimate button")
        assert expected in page.inner_text("#estimate [role=status]")
    page.fill("[name=share]", "0")
    page.click("#estimate button")
    assert not page.locator("#estimate a:visible").count()
    for path in ["", "customers.html", "contact.html", "ai-pbx-pricing-pakistan.html", "receptionist-guide.html",
                 "compare-business-calling.html", "industries/diagnostic-labs.html",
                 "industries/small-business.html", "ai-receptionist-pakistan.html",
                 "products/srlines-pbx.html"]:
        page.goto("https://local.test/" + path)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), path
    page.goto("https://local.test/customers.html")
    links = page.locator(".brands a")
    assert links.count() == 8
    links.first.focus()
    for index in range(8):
        assert links.nth(index).evaluate("el => el === document.activeElement")
        assert links.nth(index).inner_text().strip(" →")
        page.keyboard.press("Tab")
    print(width, "OK")


if __name__ == "__main__":
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=which("chromium"))
        page = browser.new_page(reduced_motion="reduce")
        page.route("**/*", local_only)
        for width in (320, 360, 390, 768, 1024, 1440):
            exercise(page, width)
        browser.close()

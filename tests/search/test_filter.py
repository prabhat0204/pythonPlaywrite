from playwright.sync_api import sync_playwright

def test_apply_filters(page):
    page.goto("http://example.com")
    page.select_option("select#filter-dropdown", "filter-value")
    page.check("input#filter-checkbox")
    page.wait_for_selector(".results")
    results = page.query_selector_all(".results .result-item")
    for result in results:
        assert "expected-filter-value" in result.inner_text()

def test_alert_handling(page):
    page.goto("http://example.com")
    page.on("dialog", lambda dialog: dialog.accept())
    page.click("button#trigger-alert")

def test_dropdown_selection(page):
    page.goto("http://example.com")
    page.select_option("select#filter-dropdown", "filter-value")

def test_multiple_windows(page):
    page.goto("http://example.com")
    with page.context.new_page() as new_page:
        new_page.goto("http://example.com/another-page")
        assert new_page.title() == "Another Page"

def test_user_actions(page):
    page.goto("http://example.com")
    page.hover("button#hover-button")
    page.mouse.click(100, 200)
    page.keyboard.type("Sample text")

def test_xpath_css_locators(page):
    page.goto("http://example.com")
    element_css = page.locator("css=.results .result-item")
    element_xpath = page.locator("xpath=//div[@class='result-item']")
    assert element_css.count() > 0
    assert element_xpath.count() > 0

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        test_apply_filters(page)
        test_alert_handling(page)
        test_dropdown_selection(page)
        test_multiple_windows(page)
        test_user_actions(page)
        test_xpath_css_locators(page)

        context.close()
        browser.close()

if __name__ == "__main__":
    run_tests()
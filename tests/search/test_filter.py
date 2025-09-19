from playwright.sync_api import sync_playwright

def setup():
    global browser, context, page
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("http://your-application-url.com")

def apply_filters():
    page.fill("input[name='filter-name']", "example filter")
    page.select_option("select[name='filter-dropdown']", "filter-value")
    page.click("button#apply-filters")
    page.wait_for_selector("div.results")

def validate_filtered_results():
    results = page.locator("div.results")
    assert results.count() > 0, "No results found after applying filters"
    for result in results:
        assert "expected value" in result.inner_text(), "Filtered result does not match expected value"

def handle_alerts():
    page.on("dialog", lambda dialog: dialog.accept())

def teardown():
    page.close()
    context.close()
    browser.close()

def test_filter_application():
    setup()
    handle_alerts()
    apply_filters()
    validate_filtered_results()
    teardown()

if __name__ == "__main__":
    test_filter_application()
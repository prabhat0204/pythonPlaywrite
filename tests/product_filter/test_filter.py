from playwright.sync_api import sync_playwright

def setup_browser():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()
    return page, context, playwright

def test_filter_functionality():
    page, context, playwright = setup_browser()
    try:
        page.on("dialog", lambda dialog: dialog.accept())
        page.goto("https://example.com/products")
        page.select_option("select#filter", "filter_value")
        page.click("button#apply-filters")
        page.wait_for_selector("div.product")
        assert page.locator("div.product").count() > 0
        
        # Example of handling multiple tabs
        new_page = context.new_page()
        new_page.goto("https://example.com/another-page")
        new_page.close()
    finally:
        context.close()
        playwright.stop()

if __name__ == "__main__":
    test_filter_functionality()
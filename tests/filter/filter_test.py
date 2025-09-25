from playwright.sync_api import sync_playwright

def setup_browser():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()
    return page, context, playwright

def test_filter_application():
    page, context, playwright = setup_browser()
    try:
        page.goto("http://example.com/filters")
        
        # Handle alert dialog
        def handle_alert(dialog):
            print(dialog.message)
            dialog.accept()
        
        page.on("dialog", handle_alert)

        # Apply filter
        page.select_option("select#filter-dropdown", "filter_value")
        page.click("button#apply-filters")
        
        # Wait for results
        page.wait_for_selector("div.result", timeout=5000)
        results = page.query_selector_all("div.result")
        
        # Verify results
        assert len(results) > 0, "No results found after applying filters."
        
        # Handle multiple windows/tabs
        page.click("a[target='_blank']")
        new_page = context.pages[-1]
        new_page.wait_for_load_state("load")
        # Perform actions on the new page if necessary
        new_page.close()
    finally:
        context.close()
        playwright.stop()

test_filter_application()
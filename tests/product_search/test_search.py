from playwright.sync_api import sync_playwright

def setup_browser():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()
    return page, context, playwright

def test_search_functionality():
    page, context, playwright = setup_browser()
    try:
        page.goto("https://example.com/product-search")
        page.fill("input[name='search']", "query")
        page.click("button[type='submit']")
        page.wait_for_selector("div.search-results", timeout=5000)
        
        # Handle alerts
        page.on("dialog", lambda dialog: dialog.accept())
        
        # Assert search results
        assert page.locator("div.search-results").is_visible()
        assert page.locator("div.search-results").inner_text() == "Expected Result"
        
        # Example of handling dropdown
        page.select_option("select#dropdown", "option_value")
        
        # Example of handling multiple windows/tabs
        page.click("a[target='_blank']")
        new_page = context.pages[-1]
        new_page.wait_for_load_state("load")
        
        # Example of user actions
        page.hover("button#hover")
        page.keyboard.type("Some text")
        
        # Example of drag and drop
        page.drag_and_drop("source_selector", "target_selector")
        
    finally:
        context.close()
        playwright.stop()

test_search_functionality()
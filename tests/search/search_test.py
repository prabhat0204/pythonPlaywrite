from playwright.sync_api import sync_playwright

def test_search_functionality():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        context = browser.new_context()
        page = context.new_page()

        # Navigate to search page
        page.goto("https://example.com/search")

        # Input search query
        page.fill("input[name='search']", "query")

        # Handle alerts
        page.on("dialog", lambda dialog: dialog.accept())

        # Interact with dropdown
        page.select_option("select#dropdown", "option_value")

        # Assert search results
        page.wait_for_selector("div.results", timeout=5000)
        assert page.locator("div.results").is_visible()
        assert page.locator("div.results").inner_text() == "Expected Result"

        # Handle multiple windows/tabs
        page.click("a[target='_blank']")
        new_page = context.wait_for_event("page")
        new_page.wait_for_load_state("load")

        # Close new tab
        new_page.close()

        # Close context and browser
        context.close()
        browser.close()
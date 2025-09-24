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

        # Handle potential alerts
        def handle_dialog(dialog):
            print(dialog.message)
            dialog.accept()
        page.on("dialog", handle_dialog)

        # Wait for search results to appear
        page.wait_for_selector("div.results")

        # Assert search results
        assert page.locator("div.results").is_visible()
        assert "expected result" in page.locator("div.results").text_content()

        # Handle dropdown selection
        page.select_option("select#dropdown", "option_value")

        # Handle multiple windows/tabs
        with page.expect_popup() as popup_info:
            page.click("a[target='_blank']")
        new_page = popup_info.value
        new_page.wait_for_load_state("load")

        # Close the new tab
        new_page.close()

        # Close context and browser
        context.close()
        browser.close()
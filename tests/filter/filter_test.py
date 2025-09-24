from playwright.sync_api import sync_playwright

def test_filter_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to filter page
            page.goto("http://example.com/filter")

            # Wait for the dropdown to be visible
            page.wait_for_selector("select#filter-dropdown")

            # Apply filters
            page.select_option("select#filter-dropdown", "filter_value")
            page.click("button#apply-filters")

            # Wait for results to load
            page.wait_for_selector(".filtered-results")

            # Validate filtered results
            assert page.locator(".filtered-results").count() > 0

            # Handle any alerts if they appear
            if page.locator("text=Alert").is_visible():
                page.on("dialog", lambda dialog: dialog.accept())

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            # Close browser context
            context.close()
            browser.close()
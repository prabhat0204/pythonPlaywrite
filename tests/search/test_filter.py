from playwright.sync_api import sync_playwright

def run_filter_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Navigate to the application
        page.goto("http://example.com")

        # Handle alerts if any
        page.on("dialog", lambda dialog: dialog.accept())

        # Apply filters
        # Example: Selecting a dropdown option
        page.select_option("select#filter-dropdown", "filter-value")

        # Example: Checking a checkbox
        page.check("input#filter-checkbox")

        # Wait for results to update
        page.wait_for_selector(".results")

        # Verify that the displayed results match the applied filters
        results = page.query_selector_all(".results .result-item")
        for result in results:
            assert "expected-filter-value" in result.inner_text()

        # Close the browser context
        context.close()
        browser.close()

if __name__ == "__main__":
    run_filter_test()
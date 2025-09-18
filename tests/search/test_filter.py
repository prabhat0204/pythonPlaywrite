import asyncio
from playwright.sync_api import sync_playwright

def run_filter_test():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()

        # Navigate to the application
        page.goto('http://example.com')

        # Apply filters
        page.click('selector-for-filter-button')
        page.select_option('selector-for-dropdown', 'value')

        # Wait for results to update
        page.wait_for_selector('selector-for-updated-results')

        # Verify filtered results
        results = page.query_selector_all('selector-for-results')
        assert len(results) > 0  # Example assertion

        # Handle alerts
        def handle_dialog(dialog):
            dialog.accept()
        page.on('dialog', handle_dialog)

        # Close browser
        browser.close()

# Entry point for the test
if __name__ == "__main__":
    run_filter_test()
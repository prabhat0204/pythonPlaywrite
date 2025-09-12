import asyncio
from playwright.sync_api import sync_playwright

def run_playwright_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()

        # Test Case 1: Verify sorting functionality - 'Z to A'
        page.goto('URL_OF_THE_PAGE')
        page.select_option('SELECTOR_FOR_DROPDOWN', 'Z to A')
        selected_value = page.locator('SELECTOR_FOR_DROPDOWN').input_value()
        assert selected_value == 'Z to A', f"Expected 'Z to A', but got {selected_value}"

        # Test Case 2: Verify sorting functionality - Price High to Low
        page.goto('URL_OF_THE_PAGE')
        page.select_option('SELECTOR_FOR_DROPDOWN', 'Price: High to Low')
        selected_value = page.locator('SELECTOR_FOR_DROPDOWN').input_value()
        assert selected_value == 'Price: High to Low', f"Expected 'Price: High to Low', but got {selected_value}"

        browser.close()

if __name__ == "__main__":
    run_playwright_tests()
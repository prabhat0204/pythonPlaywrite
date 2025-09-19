import asyncio
from playwright.sync_api import sync_playwright

def setup_playwright():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        return page, browser

def apply_filters(page):
    # Locate and apply filters
    page.click('selector_for_filter')
    page.select_option('selector_for_dropdown', 'option_value')

def verify_filtered_results(page):
    # Verify the results after applying filters
    results = page.locator('selector_for_results').all_text_contents()
    assert 'expected_result' in results

def handle_alerts(page):
    # Handle alerts if necessary
    page.on('dialog', lambda dialog: dialog.accept())

def test_filter_functionality():
    page, browser = setup_playwright()
    try:
        apply_filters(page)
        verify_filtered_results(page)
        handle_alerts(page)
    finally:
        page.close()
        browser.close()

if __name__ == "__main__":
    test_filter_functionality()
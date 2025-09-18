from playwright.sync_api import sync_playwright

def test_search_functionality():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        page.goto('http://example.com')
        
        # Search input handling
        page.wait_for_selector('input[name="search"]')
        page.fill('input[name="search"]', 'query')
        page.click('button[type="submit"]')
        
        # Result validation
        page.wait_for_selector('.search-results')
        results = page.query_selector_all('.search-results .result-item')
        assert len(results) > 0, "No results found"
        
        browser.close()

if __name__ == "__main__":
    test_search_functionality()
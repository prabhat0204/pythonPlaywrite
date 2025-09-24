from playwright.sync_api import sync_playwright

def test_search_functionality():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        
        # Handling alerts
        context.on('dialog', lambda dialog: dialog.accept())
        
        page = context.new_page()
        
        # Navigate to the search page
        page.goto('URL_OF_SEARCH_PAGE')
        
        # Input search query
        page.fill('SELECTOR_FOR_SEARCH_INPUT', 'SEARCH_QUERY')
        
        # Perform search action
        page.click('SELECTOR_FOR_SEARCH_BUTTON')
        
        # Explicit wait for search results
        page.wait_for_selector('SELECTOR_FOR_RESULT', timeout=5000)
        
        # Validate search results
        assert page.is_visible('SELECTOR_FOR_RESULT')
        results_text = page.locator('SELECTOR_FOR_RESULT').text_content()
        assert 'EXPECTED_TEXT' in results_text
        
        # Handling dropdowns
        page.select_option('SELECTOR_FOR_DROPDOWN', 'VALUE')
        
        # Handling multiple windows/tabs
        page.on('popup', lambda popup: popup.wait_for_load_state('domcontentloaded'))
        
        # Close context and browser
        context.close()
        browser.close()
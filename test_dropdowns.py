from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # Test Case: test_multiple_selection
    def test_multiple_selection():
        page.goto("http://example.com/login")
        page.fill("input[name='username']", "testuser")
        page.fill("input[name='password']", "password")
        page.click("button[type='submit']")
        
        page.goto("http://example.com/dropdown")
        dropdown = page.locator("select[multiple]")
        dropdown.select_option(["option1", "option2"])
        
        selected_options = dropdown.evaluate("el => Array.from(el.selectedOptions).map(option => option.value)")
        assert "option1" in selected_options
        assert "option2" in selected_options

    # Test Case: test_sorting_dropdown
    def test_sorting_dropdown():
        page.goto("http://example.com/sorting")
        sorting_dropdown = page.locator("select#sort")
        
        sorting_dropdown.select_option("high-to-low")
        # Add assertions to verify sorting
        high_to_low_items = page.locator(".item").all_text_contents()
        assert high_to_low_items == sorted(high_to_low_items, reverse=True)

        sorting_dropdown.select_option("low-to-high")
        # Add assertions to verify sorting
        low_to_high_items = page.locator(".item").all_text_contents()
        assert low_to_high_items == sorted(low_to_high_items)

    # Run tests
    test_multiple_selection()
    test_sorting_dropdown()

    # Teardown
    context.close()
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
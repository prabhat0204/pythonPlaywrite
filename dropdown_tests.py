from playwright.sync_api import sync_playwright

def test_dropdown_options(page):
    page.goto("https://example.com/dropdown")
    dropdown = page.locator("select#myDropdown")
    options = dropdown.locator("option")
    option_values = options.all_text_contents()
    assert "Option 1" in option_values
    assert "Option 2" in option_values
    assert "Option 3" in option_values

def test_sorting_options(page):
    page.goto("https://example.com/sorting")
    page.select_option("select#sortDropdown", "ascending")
    sorted_items = page.locator(".item").all_text_contents()
    assert sorted_items == sorted(sorted_items)

def test_multiple_selection(page):
    page.goto("https://example.com/multi-select")
    multi_select = page.locator("select#multiSelect")
    multi_select.select_option(["option1", "option2"])
    selected_options = multi_select.locator("option:checked").all_text_contents()
    assert "Option 1" in selected_options
    assert "Option 2" in selected_options

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Setup: Navigate to the URL and perform login
        page.goto("https://example.com/login")
        page.fill("input[name='username']", "testuser")
        page.fill("input[name='password']", "password")
        page.click("button[type='submit']")
        page.wait_for_navigation()

        # Run tests
        try:
            test_dropdown_options(page)
            test_sorting_options(page)
            test_multiple_selection(page)
        except AssertionError as e:
            print(f"Test failed: {e}")

        # Teardown: Close the browser
        context.close()
        browser.close()

if __name__ == "__main__":
    run_tests()
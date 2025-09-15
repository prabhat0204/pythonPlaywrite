from playwright.sync_api import sync_playwright

def test_verify_dropdown_options(page):
    dropdown = page.locator("select#dropdown")
    options = dropdown.locator("option")
    expected_options = ["Option 1", "Option 2", "Option 3"]
    actual_options = [option.inner_text() for option in options]
    assert actual_options == expected_options, f"Expected {expected_options}, but got {actual_options}"

def test_select_option(page):
    dropdown = page.locator("select#dropdown")
    dropdown.select_option("Option 2")
    selected_option = dropdown.locator("option:checked").inner_text()
    assert selected_option == "Option 2", f"Expected 'Option 2', but got '{selected_option}'"

def test_multiple_selection(page):
    multi_dropdown = page.locator("select#multi-dropdown")
    multi_dropdown.select_option(["Option 1", "Option 3"])
    selected_options = multi_dropdown.locator("option:checked")
    selected_texts = [option.inner_text() for option in selected_options]
    assert sorted(selected_texts) == ["Option 1", "Option 3"], f"Expected ['Option 1', 'Option 3'], but got {selected_texts}"

def test_sort_dropdown_options(page):
    dropdown = page.locator("select#dropdown")
    initial_options = dropdown.locator("option")
    initial_texts = [option.inner_text() for option in initial_options]
    dropdown.select_option("Option 3")
    page.locator("button#sort-button").click()
    sorted_options = dropdown.locator("option")
    sorted_texts = [option.inner_text() for option in sorted_options]
    assert sorted_texts == sorted(initial_texts), "Dropdown options are not sorted correctly"

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Setup: Navigate to the dropdown test page
        page.goto("http://example.com/dropdown")

        # Execute tests
        test_verify_dropdown_options(page)
        test_select_option(page)
        test_multiple_selection(page)
        test_sort_dropdown_options(page)

        # Teardown: Close browser
        context.close()
        browser.close()

if __name__ == "__main__":
    run_tests()
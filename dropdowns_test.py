from playwright.sync_api import sync_playwright

def test_dropdowns(dropdown_url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(dropdown_url)

        # Locate the single selection dropdown and attempt to select multiple options
        single_select_dropdown = page.locator('select#single-select')
        single_select_dropdown.select_option('option1')
        single_select_dropdown.select_option('option2')  # This should not be allowed

        # Verify that only the first selection is retained
        selected_value = single_select_dropdown.input_value()
        assert selected_value == 'option1', f"Expected 'option1', but got '{selected_value}'"

        # Locate the multiple selection dropdown and select multiple options
        multiple_select_dropdown = page.locator('select#multiple-select')
        multiple_select_dropdown.select_option('option1')
        multiple_select_dropdown.select_option('option2')

        # Verify that both selections are retained
        selected_values = multiple_select_dropdown.all_selected_options()
        selected_values_text = [option.inner_text() for option in selected_values]
        assert 'option1' in selected_values_text and 'option2' in selected_values_text, \
            f"Expected both 'option1' and 'option2' to be selected, but got {selected_values_text}"

        browser.close()

if __name__ == "__main__":
    test_dropdowns("http://example.com/dropdowns")  # Replace with the actual URL for the dropdowns test
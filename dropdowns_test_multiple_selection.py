from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    try:
        page.goto("URL_OF_YOUR_TEST_PAGE")  # Replace with the actual URL

        # Select the dropdown element
        dropdown = page.locator("SELECTOR_FOR_DROPDOWN")  # Replace with the actual selector
        dropdown.select_option("Option1")
        dropdown.select_option("Option2")

        # Assert the selected options
        selected_options = dropdown.evaluate("select => Array.from(select.selectedOptions).map(option => option.value)")
        assert "Option1" in selected_options, "Option1 is not selected"
        assert "Option2" in selected_options, "Option2 is not selected"

    finally:
        context.close()
        browser.close()

with sync_playwright() as playwright:
    run(playwright)
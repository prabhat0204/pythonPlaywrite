from playwright.sync_api import sync_playwright

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Navigate to the page with the dropdown
        page.goto("URL_OF_THE_PAGE_WITH_DROPDOWN")

        # Locate the dropdown menu and select 'Z to A'
        dropdown = page.locator("SELECTOR_FOR_DROPDOWN")
        dropdown.select_option("Z to A")

        # Assert the selected value
        selected_value = dropdown.input_value()
        assert selected_value == "Z to A", f"Expected 'Z to A', but got '{selected_value}'"

        # Close the browser
        context.close()
        browser.close()

if __name__ == "__main__":
    run_test()
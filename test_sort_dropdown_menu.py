from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    try:
        # Navigate to the login page
        page.goto("https://example.com/login")

        # Perform login actions
        page.fill("input[name='username']", "your_username")
        page.fill("input[name='password']", "your_password")
        page.click("button[type='submit']")

        # Wait for navigation after login
        page.wait_for_navigation()

        # Navigate to the page with the dropdown
        page.goto("https://example.com/sort-dropdown")

        # Select 'Z to A' from the dropdown
        dropdown = page.locator("select#sort-dropdown")
        dropdown.select_option(value="Z to A")

        # Assert the selected value
        selected_value = dropdown.input_value()
        assert selected_value == "Z to A", f"Expected 'Z to A', but got '{selected_value}'"

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Close the browser
        context.close()
        browser.close()

with sync_playwright() as playwright:
    run(playwright)
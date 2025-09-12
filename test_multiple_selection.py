from playwright.sync_api import sync_playwright

def test_multiple_selection():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to the main website and login
            page.goto("https://example-main-website.com")
            page.fill("input[name='username']", "your_username")
            page.fill("input[name='password']", "your_password")
            page.click("button[type='submit']")
            page.wait_for_navigation()

            # Verify the dropdown does not allow multiple selections
            dropdown_main = page.locator("select#main-dropdown")
            dropdown_main.select_option("option1")
            dropdown_main.select_option("option2")
            selected_options = dropdown_main.evaluate("select => Array.from(select.selectedOptions).map(option => option.value)")
            assert len(selected_options) == 1, "Main website dropdown should not allow multiple selections."

            # Navigate to another website
            page.goto("https://example-another-website.com")

            # Verify the dropdown allows multiple selections
            dropdown_another = page.locator("select#another-dropdown")
            dropdown_another.select_option("option1")
            dropdown_another.select_option("option2")
            selected_options_another = dropdown_another.evaluate("select => Array.from(select.selectedOptions).map(option => option.value)")
            assert len(selected_options_another) > 1, "Another website dropdown should allow multiple selections."

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            # Close the browser context and browser
            context.close()
            browser.close()

if __name__ == "__main__":
    test_multiple_selection()
from playwright.sync_api import sync_playwright

BASE_URL = "http://example.com"
VALID_USERNAME = "user@example.com"
VALID_PASSWORD = "securepassword"
INVALID_USERNAME = "invalid@example.com"
INVALID_PASSWORD = "wrongpassword"
EXPECTED_TITLE = "Expected Page Title"

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        
        # Test: Valid Login
        page = context.new_page()
        page.goto(BASE_URL)
        page.fill("input[name='username']", VALID_USERNAME)
        page.fill("input[name='password']", VALID_PASSWORD)
        page.click("button[type='submit']")
        assert page.title() == EXPECTED_TITLE
        page.close()

        # Test: Invalid Login
        page = context.new_page()
        page.goto(BASE_URL)
        page.fill("input[name='username']", INVALID_USERNAME)
        page.fill("input[name='password']", INVALID_PASSWORD)
        page.click("button[type='submit']")
        assert page.locator("text=Invalid credentials").is_visible()
        page.close()

        # Example: Handling Alerts
        page = context.new_page()
        page.on("dialog", lambda dialog: dialog.accept())
        page.goto(BASE_URL)
        page.click("button#trigger-alert")  # Assuming this button triggers an alert
        page.close()

        # Example: Dropdown Interaction
        page = context.new_page()
        page.goto(BASE_URL)
        page.select_option("select#dropdown_id", "option_value")  # Replace with actual dropdown ID and value
        page.close()

        # Example: Handling Multiple Windows/Tabs
        page = context.new_page()
        page.goto(BASE_URL)
        page.click("a#open-new-tab")  # Assuming this link opens a new tab
        new_page = context.pages[-1]  # Get the new tab
        assert new_page.title() == "Expected New Tab Title"  # Replace with actual expected title
        new_page.close()
        page.close()

        context.close()
        browser.close()

if __name__ == "__main__":
    run_tests()
from playwright.sync_api import sync_playwright
from utils.constants import *

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()

        # Test: Valid Login
        page = context.new_page()
        page.goto(LOGIN_URL)
        page.fill(USERNAME_SELECTOR, VALID_USER)
        page.fill(PASSWORD_SELECTOR, VALID_PASSWORD)
        page.click(LOGIN_BUTTON_SELECTOR)
        assert page.url == EXPECTED_URL
        page.close()

        # Test: Invalid Login
        page = context.new_page()
        page.goto(LOGIN_URL)
        page.fill(USERNAME_SELECTOR, INVALID_USER)
        page.fill(PASSWORD_SELECTOR, INVALID_PASSWORD)
        page.click(LOGIN_BUTTON_SELECTOR)
        assert page.inner_text("div.error") == EXPECTED_ERROR_MESSAGE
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
        page.select_option(DROPDOWN_SELECTOR, "option_value")  # Replace with actual option value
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
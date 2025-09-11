import pytest
from playwright.sync_api import sync_playwright
from utils.constants import LOGIN_URL, VALID_USERNAME, INVALID_USERNAME, PASSWORD, USERNAME_SELECTOR, PASSWORD_SELECTOR, LOGIN_BUTTON_SELECTOR, DROPDOWN_SELECTOR

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()

def test_login_with_valid_credentials(browser):
    page = browser.new_page()
    page.goto(LOGIN_URL)
    page.fill(USERNAME_SELECTOR, VALID_USERNAME)
    page.fill(PASSWORD_SELECTOR, PASSWORD)
    page.click(LOGIN_BUTTON_SELECTOR)
    page.wait_for_url("https://example.com/dashboard")  # Adjust expected URL as necessary
    page.close()

def test_login_with_invalid_credentials(browser):
    page = browser.new_page()
    page.goto(LOGIN_URL)
    page.fill(USERNAME_SELECTOR, INVALID_USERNAME)
    page.fill(PASSWORD_SELECTOR, PASSWORD)
    page.click(LOGIN_BUTTON_SELECTOR)
    page.wait_for_selector("text=Invalid credentials")  # Adjust expected error message as necessary
    assert page.is_visible("text=Invalid credentials")
    page.close()

def test_dropdown_selection(browser):
    page = browser.new_page()
    page.goto(LOGIN_URL)
    page.select_option(DROPDOWN_SELECTOR, "option_value")  # Replace with actual option value
    assert page.locator(DROPDOWN_SELECTOR).input_value() == "option_value"  # Validate selection
    page.close()

def test_alert_handling(browser):
    page = browser.new_page()
    page.goto(LOGIN_URL)
    page.on("dialog", lambda dialog: dialog.accept())  # Handle alert by accepting it
    page.click("button#trigger-alert")  # Replace with actual button that triggers alert
    page.close()

def test_multiple_windows(browser):
    page = browser.new_page()
    page.goto(LOGIN_URL)
    page.click("a#open-new-tab")  # Replace with actual link that opens a new tab
    new_page = page.context.pages[-1]  # Get the new page
    new_page.wait_for_load_state("load")
    assert new_page.url == "https://example.com/new-tab"  # Adjust expected URL as necessary
    new_page.close()
    page.close()
from playwright.sync_api import sync_playwright
from utils.config import *

def test_login_with_valid_credentials():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(LOGIN_URL)
        page.fill(USERNAME_SELECTOR, "valid_user")
        page.fill(PASSWORD_SELECTOR, "valid_password")
        page.click(LOGIN_BUTTON_SELECTOR)
        page.wait_for_selector("h1")  # Wait for the title element to appear
        assert page.title() == EXPECTED_TITLE
        browser.close()

def test_login_with_invalid_credentials():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(LOGIN_URL)
        page.fill(USERNAME_SELECTOR, "invalid_user")
        page.fill(PASSWORD_SELECTOR, "invalid_password")
        page.click(LOGIN_BUTTON_SELECTOR)
        page.wait_for_selector("#error")  # Wait for the error message to appear
        error_message = page.inner_text("#error")
        assert error_message == ERROR_MESSAGE_INVALID_CREDENTIALS
        browser.close()

def test_alert_handling():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(f"{BASE_URL}/alert")
        
        def handle_dialog(dialog):
            assert dialog.type == "alert"
            assert dialog.message == "This is an alert"
            dialog.accept()
        
        page.on("dialog", handle_dialog)
        page.click("#trigger-alert")  # Button that triggers the alert
        page.wait_for_timeout(1000)  # Wait for the alert to be handled
        browser.close()

def test_dropdown_selection():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(f"{BASE_URL}/dropdown")
        page.select_option("#dropdown", "option_value")  # Select an option from the dropdown
        selected_value = page.locator("#dropdown").input_value()
        assert selected_value == "option_value"
        browser.close()
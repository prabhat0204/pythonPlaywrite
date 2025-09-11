from playwright.sync_api import sync_playwright, Page, Locator

# URLs
BASE_URL = "http://example.com"
LOGIN_URL = f"{BASE_URL}/login"

# Timeouts
IMPLICIT_WAIT = 5000  # milliseconds
EXPLICIT_WAIT = 10000  # milliseconds

# Selectors
USERNAME_SELECTOR = "#username"
PASSWORD_SELECTOR = "#password"
LOGIN_BUTTON_SELECTOR = "#login-button"
DROPDOWN_SELECTOR = "#dropdown"
ALERT_SELECTOR = "#alert"
PRICE_SELECTOR = ".price"

# Expected Values
VALID_USERNAME = "user@example.com"
VALID_PASSWORD = "password123"
INVALID_USERNAME = "invalid_user"
INVALID_PASSWORD = "wrong_password"
EXPECTED_ERROR_MESSAGE = "Invalid credentials"
EXPECTED_DROPDOWN_OPTION = "Option 1"

def test_login_valid_credentials():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(LOGIN_URL)
        page.fill(USERNAME_SELECTOR, VALID_USERNAME)
        page.fill(PASSWORD_SELECTOR, VALID_PASSWORD)
        page.click(LOGIN_BUTTON_SELECTOR)
        page.wait_for_timeout(EXPLICIT_WAIT)
        assert page.url == BASE_URL, "Login failed, URL did not change."
        browser.close()

def test_login_invalid_credentials():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(LOGIN_URL)
        page.fill(USERNAME_SELECTOR, INVALID_USERNAME)
        page.fill(PASSWORD_SELECTOR, INVALID_PASSWORD)
        page.click(LOGIN_BUTTON_SELECTOR)
        page.wait_for_timeout(EXPLICIT_WAIT)
        error_message = page.locator(ALERT_SELECTOR).inner_text()
        assert error_message == EXPECTED_ERROR_MESSAGE, "Error message did not match."
        browser.close()

def test_dropdown_selection():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(LOGIN_URL)
        page.select_option(DROPDOWN_SELECTOR, EXPECTED_DROPDOWN_OPTION)
        selected_option = page.locator(DROPDOWN_SELECTOR).input_value()
        assert selected_option == EXPECTED_DROPDOWN_OPTION, "Dropdown selection did not match."
        browser.close()

def test_alert_handling():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        def handle_dialog(dialog):
            assert dialog.type == 'alert', "Dialog type is not alert."
            dialog.accept()
        
        page.on("dialog", handle_dialog)
        page.goto(LOGIN_URL)
        page.click(ALERT_SELECTOR)  # Assuming this triggers an alert
        page.wait_for_timeout(EXPLICIT_WAIT)
        browser.close()
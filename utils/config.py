from playwright.sync_api import sync_playwright

BASE_URL = 'http://example.com'
USERNAME = 'valid_user'
PASSWORD = 'valid_password'
INVALID_USERNAME = 'invalid_user'
INVALID_PASSWORD = 'invalid_pass'
LOGIN_URL = f'{BASE_URL}/login'
EXPECTED_TITLE = 'Expected Title'
EXPECTED_ERROR_MESSAGE = 'Expected Error Message'
DROPDOWN_SELECTOR = '#dropdown'
TIMEOUT = 10000

def test_login_valid():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(LOGIN_URL)
        page.fill('#username', USERNAME)
        page.fill('#password', PASSWORD)
        page.click('#login-button')
        assert page.title() == EXPECTED_TITLE
        browser.close()

def test_login_invalid():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(LOGIN_URL)
        page.fill('#username', INVALID_USERNAME)
        page.fill('#password', INVALID_PASSWORD)
        page.click('#login-button')
        assert page.locator('.error-message').inner_text() == EXPECTED_ERROR_MESSAGE
        browser.close()

def test_dropdown_selection():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.select_option(DROPDOWN_SELECTOR, 'Option')
        assert page.locator(DROPDOWN_SELECTOR).input_value() == 'Option'
        browser.close()

def test_alert_handling():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.on('dialog', lambda dialog: dialog.accept())
        page.click('#trigger-alert')  # Assuming this button triggers an alert
        browser.close()

def test_explicit_wait():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(LOGIN_URL)
        page.fill('#username', USERNAME)
        page.fill('#password', PASSWORD)
        page.click('#login-button')
        page.wait_for_selector('.welcome-message', timeout=TIMEOUT)
        assert page.locator('.welcome-message').inner_text() == 'Welcome!'
        browser.close()
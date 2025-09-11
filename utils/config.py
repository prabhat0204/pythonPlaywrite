from playwright.sync_api import sync_playwright

BASE_URL = "https://example.com"
VALID_USERNAME = "user@example.com"
VALID_PASSWORD = "securepassword"
INVALID_USERNAME = "invalid@example.com"
INVALID_PASSWORD = "wrongpassword"
PRODUCT_PAGE_URL = f"{BASE_URL}/product"
DROPDOWN_ID = "dropdown-id"
EXPECTED_BACKGROUND_COLOR = "#ffffff"
EXPECTED_FONT_FAMILY = "Arial, sans-serif"

def test_login_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.goto(BASE_URL)

        page.fill('#username', VALID_USERNAME)
        page.fill('#password', VALID_PASSWORD)
        page.click('#login-button')

        page.wait_for_selector('#welcome-message')
        assert page.locator('#welcome-message').inner_text() == "Welcome!"

        context.close()
        browser.close()

def test_alert_handling():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        page.on('dialog', lambda dialog: dialog.accept())
        page.goto(f"{BASE_URL}/alert-page")
        page.click('#trigger-alert')

        context.close()
        browser.close()

def test_dropdown_selection():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.goto(PRODUCT_PAGE_URL)

        page.select_option(DROPDOWN_ID, 'option-value')
        assert page.locator(DROPDOWN_ID).input_value() == 'option-value'

        context.close()
        browser.close()

def test_multiple_windows():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.goto(BASE_URL)

        new_page = context.new_page()
        new_page.goto(f"{BASE_URL}/new-window")
        assert new_page.title() == "New Window Title"

        new_page.close()
        context.close()
        browser.close()
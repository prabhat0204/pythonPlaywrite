from playwright.sync_api import sync_playwright, Page

BASE_URL = "http://example.com"
VALID_CREDENTIALS = {
    "username": "valid_user",
    "password": "valid_pass"
}
INVALID_CREDENTIALS = {
    "username": "invalid_user",
    "password": "invalid_pass"
}
DROPDOWN_ID = "dropdown_id"
PRODUCT_PAGE_URL = "http://example.com/product"
SELECTORS = {
    "username": "#username",
    "password": "#password",
    "login_button": "#login",
    "alert": ".alert",
    "dropdown": f"#{DROPDOWN_ID}"
}

def test_login_with_valid_credentials():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.fill(SELECTORS["username"], VALID_CREDENTIALS["username"])
        page.fill(SELECTORS["password"], VALID_CREDENTIALS["password"])
        page.click(SELECTORS["login_button"])
        page.wait_for_selector(SELECTORS["alert"], timeout=5000)
        assert page.locator(SELECTORS["alert"]).is_visible()
        browser.close()

def test_login_with_invalid_credentials():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.fill(SELECTORS["username"], INVALID_CREDENTIALS["username"])
        page.fill(SELECTORS["password"], INVALID_CREDENTIALS["password"])
        page.click(SELECTORS["login_button"])
        page.wait_for_selector(SELECTORS["alert"], timeout=5000)
        assert page.locator(SELECTORS["alert"]).is_visible()
        browser.close()

def test_dropdown_selection():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.select_option(SELECTORS["dropdown"], "option_value")
        page.wait_for_selector(SELECTORS["alert"], timeout=5000)
        assert page.locator(SELECTORS["alert"]).is_visible()
        browser.close()
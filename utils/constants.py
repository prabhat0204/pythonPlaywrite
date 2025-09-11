from playwright.sync_api import Page, expect, sync_playwright

BASE_URL = "http://example.com"
VALID_USERNAME = "valid_user"
VALID_PASSWORD = "valid_password"
INVALID_USERNAME = "invalid_user"
INVALID_PASSWORD = "invalid_password"
EXPECTED_TITLE = "Welcome Page"

def test_login_success(page: Page):
    page.goto(BASE_URL)
    page.fill('input[name="username"]', VALID_USERNAME)
    page.fill('input[name="password"]', VALID_PASSWORD)
    page.click('button[type="submit"]')
    expect(page).to_have_title(EXPECTED_TITLE)

def test_login_failure(page: Page):
    page.goto(BASE_URL)
    page.fill('input[name="username"]', INVALID_USERNAME)
    page.fill('input[name="password"]', INVALID_PASSWORD)
    page.click('button[type="submit"]')
    expect(page.locator('.error-message')).to_be_visible()

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        test_login_success(page)
        test_login_failure(page)
        browser.close()

if __name__ == "__main__":
    run_tests()
from playwright.sync_api import sync_playwright

class Constants:
    LOGIN_URL = "http://example.com/login"
    VALID_USERNAME = "validUser"
    VALID_PASSWORD = "validPassword"
    INVALID_USERNAME = "invalidUser"
    INVALID_PASSWORD = "invalidPassword"
    EXPECTED_TITLE = "Dashboard"

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        page.goto(Constants.LOGIN_URL)
        page.fill("#username", Constants.VALID_USERNAME)
        page.fill("#password", Constants.VALID_PASSWORD)
        page.click("#loginButton")
        
        page.on("dialog", lambda dialog: dialog.accept())
        
        page.wait_for_selector("h1")  # Wait for the expected element after login
        assert page.title() == Constants.EXPECTED_TITLE
        
        context.close()
        browser.close()
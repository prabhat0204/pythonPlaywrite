from playwright.sync_api import sync_playwright
from utils.constants import BASE_URL, VALID_USERNAME, VALID_PASSWORD, EXPECTED_TITLE

def test_login_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        page.goto(BASE_URL)
        page.fill('input[name="username"]', VALID_USERNAME)
        page.fill('input[name="password"]', VALID_PASSWORD)
        page.click('button[type="submit"]')
        
        # Handle alert if it appears
        page.wait_for_event('dialog')
        dialog = page.context.wait_for_event('dialog')
        dialog.accept()  # Accept the alert
        
        page.wait_for_selector('h1')
        assert page.title() == EXPECTED_TITLE
        
        context.close()
        browser.close()
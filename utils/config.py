from playwright.sync_api import sync_playwright
from utils.config import URL, USERNAME, PASSWORD

def test_login_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        # Handling alerts
        page.on("dialog", lambda dialog: dialog.accept())
        
        page.goto(URL)
        page.fill('#username', USERNAME)
        page.fill('#password', PASSWORD)
        page.click('#login')
        
        # Wait for a specific element to ensure login was successful
        page.wait_for_selector('#welcome-message', timeout=5000)
        
        context.close()
        browser.close()
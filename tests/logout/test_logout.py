from playwright.sync_api import sync_playwright

def test_logout():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        # Navigate to the application
        page.goto("http://example.com")
        
        # Perform login if necessary
        # page.fill("input[name='username']", "user")
        # page.fill("input[name='password']", "pass")
        # page.click("button[type='submit']")
        
        # Handle alerts if necessary
        page.on('dialog', lambda dialog: dialog.accept())
        
        # Navigate to the logout option
        page.click("selector_for_logout_option")  # Replace with actual selector
        
        # Confirm successful logout
        page.wait_for_selector("selector_for_login_page")  # Replace with actual selector
        assert page.url == "http://example.com/login"  # Replace with actual URL
        
        context.close()
        browser.close()
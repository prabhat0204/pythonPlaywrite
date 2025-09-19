from playwright.sync_api import sync_playwright

def test_logout():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        # Navigate to the application and log in
        page.goto("https://example.com/login")
        page.fill("input[name='username']", "testuser")
        page.fill("input[name='password']", "password")
        page.click("button[type='submit']")
        page.wait_for_selector("selector-for-logged-in-element")  # Replace with actual selector
        
        # Handle alerts if necessary
        page.on('dialog', lambda dialog: dialog.accept())
        
        # Navigate to the logout option
        page.click("selector-for-logout-menu")  # Replace with actual selector
        page.click("selector-for-logout-button")  # Replace with actual selector
        
        # Confirm successful logout
        page.wait_for_url("https://example.com/login")
        assert page.is_visible("input[name='username']")  # Replace with actual selector
        
        context.close()
        browser.close()

if __name__ == "__main__":
    test_logout()
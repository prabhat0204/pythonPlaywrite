from playwright.sync_api import sync_playwright

def test_valid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Navigate to the login page
        page.goto("https://example.com/login")
        
        # Enter username
        page.fill("input[name='username']", "testuser")
        
        # Enter password
        page.fill("input[name='password']", "password123")
        
        # Submit the login form
        page.click("button[type='submit']")
        
        # Wait for navigation after login
        page.wait_for_navigation()
        
        # Verify successful login
        assert page.url == "https://example.com/dashboard"
        assert page.is_visible("text=Welcome, testuser")
        
        # Close the browser context
        context.close()
        browser.close()

if __name__ == "__main__":
    test_valid_login()
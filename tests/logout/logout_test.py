from playwright.sync_api import sync_playwright

def test_logout():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Navigate to user profile
        page.goto("https://example.com/user-profile")
        
        # Wait for the logout button to be visible and then trigger logout
        page.wait_for_selector("button#logout")  # Replace with actual selector
        page.click("button#logout")
        
        # Handle any alerts if they appear
        page.on("dialog", lambda dialog: dialog.accept())
        
        # Wait for the URL to change to the login page
        page.wait_for_url("https://example.com/login")
        
        # Assertion of successful logout
        assert page.url == "https://example.com/login"
        
        context.close()
        browser.close()
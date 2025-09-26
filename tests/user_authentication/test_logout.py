from playwright.sync_api import sync_playwright

def test_logout():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # Navigate to user profile
            page.goto("https://example.com/user-profile")
            page.wait_for_selector("button#logout")  # Explicit wait for logout button
            
            # Click logout button
            page.click("button#logout")
            
            # Assert successful logout
            page.wait_for_url("https://example.com/login")  # Wait for the URL to change
            assert page.url == "https://example.com/login"
        
        finally:
            context.close()
            browser.close()
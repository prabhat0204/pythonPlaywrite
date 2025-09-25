from playwright.sync_api import sync_playwright

def test_logout():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # Navigate to user profile
            page.goto("https://example.com/user-profile")
            page.wait_for_selector("selector-for-logout-button")  # Explicit wait for logout button
            
            # Trigger logout
            page.click("selector-for-logout-button")
            page.wait_for_selector("selector-for-login-button")  # Wait for login button to appear
            
            # Assertion for successful logout
            assert page.is_visible("selector-for-login-button")
        
        except Exception as e:
            print(f"An error occurred: {e}")
        
        finally:
            context.close()
            browser.close()
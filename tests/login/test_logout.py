from playwright.sync_api import sync_playwright

def test_logout_success():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        # Navigate to the application
        page.goto("http://example.com")
        
        # Perform login (if necessary)
        # page.fill("input[name='username']", "user")
        # page.fill("input[name='password']", "pass")
        # page.click("button[type='submit']")
        
        # Locate and click the logout button
        logout_button = page.locator("css=button.logout")  # Example CSS selector
        logout_button.click()
        
        # Wait for any alerts and handle them if necessary
        page.wait_for_event("dialog")
        dialog = page.wait_for_event("dialog")
        dialog.accept()  # Accept the alert if it appears
        
        # Wait for the navigation to the login page
        page.wait_for_url("http://example.com/login")
        
        # Assert that the user is on the login page
        assert page.url == "http://example.com/login"
        assert page.locator("input[name='username']").is_visible()  # Check for username field
        
        # Close the browser and context
        context.close()
        browser.close()

test_logout_success()
from playwright.sync_api import sync_playwright
import pytest

def test_invalid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # Navigate to the login page
            page.goto("http://example.com/login")
            
            # Fill in the username
            page.fill("input[name='username']", "invalid_user")
            
            # Click the login button
            page.click("button[type='submit']")
            
            # Validate the error message
            if page.locator(".error-message").count() > 0:
                error_message = page.locator(".error-message").inner_text()
                assert error_message == "Invalid username or password."
            else:
                pytest.fail("Error message element not found.")
        
        finally:
            # Close the browser
            context.close()
            browser.close()
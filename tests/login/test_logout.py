from playwright.sync_api import sync_playwright

def test_logout_redirects_to_login_page():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        # Navigate to the application
        page.goto("http://example.com")
        
        # Perform logout action
        page.click("selector_for_logout_button")
        
        # Wait for any alerts and handle them if necessary
        page.wait_for_event("dialog")
        dialog = page.wait_for_event("dialog")
        dialog.accept()  # Accept the alert if it appears
        
        # Wait for the navigation to the login page
        page.wait_for_url("http://example.com/login")
        
        # Assert redirection to login page
        assert page.url == "http://example.com/login"
        
        context.close()
        browser.close()

def test_successful_logout():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        # Navigate to the application
        page.goto("http://example.com")
        
        # Perform logout action
        page.click("selector_for_logout_button")
        
        # Wait for any alerts and handle them if necessary
        page.wait_for_event("dialog")
        dialog = page.wait_for_event("dialog")
        dialog.accept()  # Accept the alert if it appears
        
        # Verify session termination
        page.wait_for_selector("selector_for_user_specific_element", timeout=5000)
        assert page.locator("selector_for_user_specific_element").count() == 0
        
        context.close()
        browser.close()

test_logout_redirects_to_login_page()
test_successful_logout()
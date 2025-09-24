from playwright.sync_api import sync_playwright

def test_login_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        
        # Handle JavaScript alerts
        context.on("dialog", lambda dialog: dialog.accept())
        
        page = context.new_page()
        
        # Navigate to the login page
        page.goto("http://example.com/login")
        
        # Input credentials
        page.fill("input[name='username']", "test_user")
        page.fill("input[name='password']", "test_password")
        
        # Click the submit button
        page.click("button[type='submit']")
        
        # Wait for the success element and assert its visibility
        page.wait_for_selector("selector_for_success_element")
        assert page.is_visible("selector_for_success_element")
        
        # Example of handling a dropdown
        page.select_option("select[name='dropdown']", "option_value")
        
        # Example of handling multiple windows/tabs
        page.click("a[target='_blank']")
        new_page = page.wait_for_event("popup")
        new_page.wait_for_load_state("domcontentloaded")
        
        # Close context and browser
        context.close()
        browser.close()
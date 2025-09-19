from playwright.sync_api import sync_playwright

def test_logout_process():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        # Step 1: Log in to the application
        page.goto("http://example.com/login")
        page.fill("input[name='username']", "testuser")
        page.fill("input[name='password']", "password")
        page.click("button[type='submit']")
        
        # Step 2: Wait for the page to load and check if logged in
        page.wait_for_selector("button#logout")
        
        # Step 3: Click the logout button
        page.click("button#logout")
        
        # Step 4: Wait for the URL to change and assert redirection to the login page
        page.wait_for_url("http://example.com/login")
        assert page.url == "http://example.com/login"
        
        # Step 5: Close the browser context
        context.close()
        browser.close()

def test_session_management():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        # Log in the user
        page.goto("http://example.com/login")
        page.fill("input[name='username']", "testuser")
        page.fill("input[name='password']", "password")
        page.click("button[type='submit']")
        
        # Ensure the user is logged in
        page.wait_for_selector("button#logout")
        assert page.url != "http://example.com/login"
        
        # Click the logout button
        page.click("button#logout")
        
        # Assert that the session is terminated
        page.wait_for_url("http://example.com/login")
        assert page.url == "http://example.com/login"
        
        context.close()
        browser.close()
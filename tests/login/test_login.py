from playwright.sync_api import sync_playwright

def test_successful_login():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        page.goto("https://example.com/login")
        
        # Input user credentials
        page.fill("input[name='username']", "test_user")
        page.fill("input[name='password']", "secure_password")
        
        # Click login button
        page.click("button[type='submit']")
        
        # Wait for navigation and assert successful login
        page.wait_for_navigation()
        assert page.is_visible("text=Welcome, test_user")
        
        # Close browser
        browser.close()

def test_failed_login():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        page.goto("https://example.com/login")
        
        # Input invalid user credentials
        page.fill("input[name='username']", "invalid_user")
        page.fill("input[name='password']", "wrong_password")
        
        # Click login button
        page.click("button[type='submit']")
        
        # Wait for error message and assert failed login
        page.wait_for_selector("text=Invalid credentials")
        assert page.is_visible("text=Invalid credentials")
        
        # Close browser
        browser.close()

def test_login_with_alert():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        page.goto("https://example.com/login")
        
        # Input user credentials
        page.fill("input[name='username']", "test_user")
        page.fill("input[name='password']", "secure_password")
        
        # Click login button
        page.click("button[type='submit']")
        
        # Handle alert
        page.on("dialog", lambda dialog: dialog.accept())
        
        # Wait for navigation and assert successful login
        page.wait_for_navigation()
        assert page.is_visible("text=Welcome, test_user")
        
        # Close browser
        browser.close()

def test_login_with_dropdown():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        page.goto("https://example.com/login")
        
        # Select user role from dropdown
        page.select_option("select[name='user_role']", "admin")
        
        # Input user credentials
        page.fill("input[name='username']", "test_user")
        page.fill("input[name='password']", "secure_password")
        
        # Click login button
        page.click("button[type='submit']")
        
        # Wait for navigation and assert successful login
        page.wait_for_navigation()
        assert page.is_visible("text=Welcome, test_user")
        
        # Close browser
        browser.close()

def test_login_multiple_windows():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        page.goto("https://example.com/login")
        
        # Input user credentials
        page.fill("input[name='username']", "test_user")
        page.fill("input[name='password']", "secure_password")
        
        # Click login button
        page.click("button[type='submit']")
        
        # Wait for navigation and assert successful login
        page.wait_for_navigation()
        assert page.is_visible("text=Welcome, test_user")
        
        # Open a new tab
        new_page = context.new_page()
        new_page.goto("https://example.com/dashboard")
        
        # Assert the new page content
        assert new_page.is_visible("text=Dashboard")
        
        # Close browsers
        new_page.close()
        browser.close()
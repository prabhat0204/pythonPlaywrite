from playwright.sync_api import sync_playwright

def setup_browser():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    return playwright, browser, context

def teardown_browser(playwright, browser, context):
    context.close()
    browser.close()
    playwright.stop()

def test_login_success():
    playwright, browser, context = setup_browser()
    page = context.new_page()
    
    page.goto("https://example.com/login")
    page.fill("input[name='username']", "testuser")
    page.fill("input[name='password']", "password123")
    page.click("button[type='submit']")
    
    page.wait_for_url("https://example.com/dashboard")
    assert page.url == "https://example.com/dashboard"
    
    teardown_browser(playwright, browser, context)

def test_login_failure():
    playwright, browser, context = setup_browser()
    page = context.new_page()
    
    page.goto("https://example.com/login")
    page.fill("input[name='username']", "wronguser")
    page.fill("input[name='password']", "wrongpassword")
    page.click("button[type='submit']")
    
    page.wait_for_selector("text=Invalid username or password")
    assert page.is_visible("text=Invalid username or password")
    
    teardown_browser(playwright, browser, context)

def test_alert_handling():
    playwright, browser, context = setup_browser()
    page = context.new_page()
    
    page.goto("https://example.com/login")
    page.on("dialog", lambda dialog: dialog.accept())
    page.click("button#trigger-alert")
    
    teardown_browser(playwright, browser, context)

def test_dropdown_selection():
    playwright, browser, context = setup_browser()
    page = context.new_page()
    
    page.goto("https://example.com/settings")
    page.select_option("select#dropdown", "option_value")
    
    assert page.locator("select#dropdown").input_value() == "option_value"
    
    teardown_browser(playwright, browser, context)

def test_multiple_windows():
    playwright, browser, context = setup_browser()
    page = context.new_page()
    
    page.goto("https://example.com")
    page.click("a[target='_blank']")  # Assuming this opens a new tab
    new_page = context.pages[-1]  # Get the new page
    new_page.bring_to_front()  # Bring the new page to the front
    
    assert new_page.url == "https://example.com/new_page"
    
    teardown_browser(playwright, browser, context)
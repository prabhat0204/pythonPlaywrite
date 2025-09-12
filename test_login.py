from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    try:
        # Test 1: Validate the web page title
        page.goto("https://example.com/login")
        assert page.title() == "Login - Example"

        # Test 2: Validate login form attributes
        assert page.locator("input[name='username']").is_visible()
        assert page.locator("input[name='password']").is_visible()
        assert page.locator("button[type='submit']").is_visible()

        # Test 3: Validate CSS properties of the login button
        login_button = page.locator("button[type='submit']")
        assert login_button.evaluate("el => window.getComputedStyle(el).backgroundColor") == "rgb(0, 123, 255)"  # Example RGB value

        # Test 4: Successful login scenario
        page.fill("input[name='username']", "valid_user")
        page.fill("input[name='password']", "valid_password")
        page.click("button[type='submit']")
        page.wait_for_navigation()
        assert page.title() == "Dashboard - Example"

        # Test 5: Failed login scenario
        page.goto("https://example.com/login")
        page.fill("input[name='username']", "invalid_user")
        page.fill("input[name='password']", "invalid_password")
        page.click("button[type='submit']")
        assert page.locator(".error-message").is_visible()
        assert page.locator(".error-message").inner_text() == "Invalid username or password."

    finally:
        context.close()
        browser.close()

with sync_playwright() as playwright:
    run(playwright)
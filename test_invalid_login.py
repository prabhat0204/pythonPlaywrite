from playwright.sync_api import sync_playwright

def test_invalid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://example.com/login")

        # Fill in the login form with invalid credentials
        page.fill("input[name='username']", "invalid_user")
        page.fill("input[name='password']", "invalid_password")
        page.click("button[type='submit']")

        # Wait for the error message to appear
        page.wait_for_selector(".error-message", timeout=5000)

        # Validate the error message
        if page.is_visible(".error-message"):
            error_message = page.inner_text(".error-message")
            assert "Invalid username or password." in error_message

        # Close the browser
        browser.close()

if __name__ == "__main__":
    test_invalid_login()
from playwright.sync_api import sync_playwright

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to the login page
            page.goto("http://example.com/login")

            # Test: Validate the title of the page
            assert page.title() == "Login Page"

            # Test: Check form attributes
            username_input = page.locator("input[name='username']")
            password_input = page.locator("input[name='password']")
            login_button = page.locator("button[type='submit']")

            assert username_input.is_visible()
            assert password_input.is_visible()
            assert login_button.is_visible()

            # Test: Check CSS properties
            assert username_input.evaluate("el => window.getComputedStyle(el).border") == "1px solid rgb(0, 0, 0)"
            assert password_input.evaluate("el => window.getComputedStyle(el).border") == "1px solid rgb(0, 0, 0)"

            # Test: Successful login
            username_input.fill("valid_user")
            password_input.fill("valid_password")
            login_button.click()

            # Validate successful login
            assert page.url == "http://example.com/dashboard"
            assert page.locator("text=Welcome, valid_user").is_visible()

            # Test: Failed login
            page.goto("http://example.com/login")
            username_input.fill("invalid_user")
            password_input.fill("invalid_password")
            login_button.click()

            # Validate failed login
            assert page.locator("text=Invalid username or password").is_visible()

        except Exception as e:
            print(f"An error occurred: {e}")

        finally:
            # Cleanup
            context.close()
            browser.close()

if __name__ == "__main__":
    run_tests()
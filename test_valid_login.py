from playwright.sync_api import sync_playwright

def run_login_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to the login page
            page.goto("http://example.com/login")

            # Fill in the username and password
            page.fill("input[name='username']", "testuser")
            page.fill("input[name='password']", "password123")

            # Click the login button
            page.click("button[type='submit']")

            # Wait for the page to load and verify successful login by checking the page title
            page.wait_for_load_state("networkidle")
            title = page.title()
            assert "Dashboard" in title, f"Expected title to contain 'Dashboard', but got '{title}'"

        except Exception as e:
            print(f"An error occurred during the login test: {e}")

        finally:
            # Close the browser
            context.close()
            browser.close()

if __name__ == "__main__":
    run_login_test()
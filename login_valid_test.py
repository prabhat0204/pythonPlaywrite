from playwright.sync_api import sync_playwright

def run_test():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    
    try:
        # Navigate to the login page
        page.goto("http://example.com/login")

        # Fill in the login form
        page.fill("input[name='username']", "valid_user")
        page.fill("input[name='password']", "valid_password")
        page.click("button[type='submit']")

        # Wait for navigation and check the title
        page.wait_for_timeout(2000)  # Wait for navigation
        assert page.title() == "Dashboard - Example", "Login failed or title mismatch"

        # Verify presence of specific elements on the dashboard
        assert page.is_visible("selector_for_dashboard_element"), "Dashboard element not found"

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # Clean up
        context.close()
        browser.close()
        playwright.stop()

if __name__ == "__main__":
    run_test()
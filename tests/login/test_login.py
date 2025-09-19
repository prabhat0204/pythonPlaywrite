from playwright.sync_api import sync_playwright

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Test Case 1: Successful Login
        page.goto("http://example.com/login")
        page.fill("input[name='username']", "valid_user")
        page.fill("input[name='password']", "valid_password")
        page.click("button[type='submit']")
        page.wait_for_url("http://example.com/dashboard")
        assert page.url == "http://example.com/dashboard"

        # Test Case 2: Invalid Login
        page.goto("http://example.com/login")
        page.fill("input[name='username']", "invalid_user")
        page.fill("input[name='password']", "invalid_password")
        page.click("button[type='submit']")
        page.wait_for_selector("text=Invalid credentials")
        assert page.is_visible("text=Invalid credentials")

        # Test Case 3: Empty Fields Validation
        page.goto("http://example.com/login")
        page.click("button[type='submit']")
        page.wait_for_selector("text=Username is required")
        page.wait_for_selector("text=Password is required")
        assert page.is_visible("text=Username is required")
        assert page.is_visible("text=Password is required")

        browser.close()

if __name__ == "__main__":
    run_tests()
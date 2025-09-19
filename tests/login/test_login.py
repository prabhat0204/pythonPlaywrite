from playwright.sync_api import sync_playwright

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Test Case 1: User Authentication
        page.goto("http://example.com/login")
        page.fill("input[name='username']", "valid_user")
        page.fill("input[name='password']", "valid_password")
        page.click("button[type='submit']")
        page.wait_for_url("http://example.com/dashboard")
        assert page.url == "http://example.com/dashboard"

        # Test Case 2: Input Validation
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

        # Test Case 4: Session Management
        page.goto("http://example.com/login")
        page.fill("input[name='username']", "valid_user")
        page.fill("input[name='password']", "valid_password")
        page.click("button[type='submit']")
        page.wait_for_url("http://example.com/dashboard")
        assert page.url == "http://example.com/dashboard"
        
        # Refresh the page to check session persistence
        page.reload()
        assert page.url == "http://example.com/dashboard"

        # Log out
        page.click("text=Logout")
        page.wait_for_url("http://example.com/login")
        assert page.url == "http://example.com/login"

        browser.close()

if __name__ == "__main__":
    run_tests()
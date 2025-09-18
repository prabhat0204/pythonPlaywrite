from playwright.sync_api import sync_playwright

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Test: Login with valid credentials
        page.goto("http://example.com/login")
        page.fill("input[name='username']", "valid_user")
        page.fill("input[name='password']", "valid_password")
        page.click("button[type='submit']")

        # Test: Login with invalid credentials
        page.goto("http://example.com/login")
        page.fill("input[name='username']", "invalid_user")
        page.fill("input[name='password']", "invalid_password")
        page.click("button[type='submit']")

        # Test: Alert handling
        page.goto("http://example.com/login")
        page.click("button[type='submit']")
        page.on("dialog", lambda dialog: dialog.accept())

        # Test: Dropdown selection
        page.goto("http://example.com/login")
        page.select_option("select[name='options']", "option_value")

        browser.close()

if __name__ == "__main__":
    run_tests()
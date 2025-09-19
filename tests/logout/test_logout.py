from playwright.sync_api import sync_playwright

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            test_logout_success(page)
            test_logout_with_alert(page)
            test_logout_from_dropdown(page)
        finally:
            browser.close()

def test_logout_success(page):
    page.goto("http://example.com/dashboard")
    page.click("text=Logout")
    page.wait_for_url("http://example.com/login")
    assert page.is_visible("text=You have been logged out")

def test_logout_with_alert(page):
    page.goto("http://example.com/dashboard")
    page.click("text=Logout")
    page.wait_for_timeout(1000)  # Wait for alert to appear
    page.on("dialog", lambda dialog: dialog.accept())  # Accept the alert
    page.wait_for_url("http://example.com/login")
    assert page.is_visible("text=You have been logged out")

def test_logout_from_dropdown(page):
    page.goto("http://example.com/dashboard")
    page.click("css=.dropdown-toggle")  # Open dropdown
    page.click("text=Logout")  # Select logout from dropdown
    page.wait_for_url("http://example.com/login")
    assert page.is_visible("text=You have been logged out")

if __name__ == "__main__":
    run_tests()
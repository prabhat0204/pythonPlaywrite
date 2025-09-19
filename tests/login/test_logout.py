from playwright.sync_api import sync_playwright

def test_logout_interaction(page):
    page.goto("http://example.com")
    page.click("selector-for-logout-button")
    assert page.url == "http://example.com/login"

def test_session_management(page):
    page.goto("http://example.com")
    page.click("selector-for-logout-button")
    assert page.url == "http://example.com/login"
    # Check if session is terminated by trying to access a protected resource
    page.goto("http://example.com/protected")
    assert page.url == "http://example.com/login"

def test_access_protected_page_after_logout(page):
    page.goto("http://example.com")
    page.click("selector-for-logout-button")
    page.goto("http://example.com/protected")
    assert page.url == "http://example.com/login"

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        try:
            test_logout_interaction(page)
            test_session_management(page)
            test_access_protected_page_after_logout(page)
        finally:
            browser.close()
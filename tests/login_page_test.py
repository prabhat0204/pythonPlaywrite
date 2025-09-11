import pytest
from playwright.sync_api import sync_playwright

class LoginPageTest:
    @pytest.fixture(scope="class")
    def browser(self):
        with sync_playwright() as p:
            browser = p.chromium.launch()
            yield browser
            browser.close()

    def test_title_validation(self, browser):
        page = browser.new_page()
        page.goto("https://example.com/login")
        assert page.title() == "Login Page"
        page.close()

    def test_form_attributes(self, browser):
        page = browser.new_page()
        page.goto("https://example.com/login")
        form = page.locator("form#login-form")
        assert form.get_attribute("method") == "post"
        page.close()

    def test_css_properties(self, browser):
        page = browser.new_page()
        page.goto("https://example.com/login")
        login_button = page.locator("#login-button")
        css_properties = login_button.evaluate("el => getComputedStyle(el)")
        assert css_properties['backgroundColor'] == 'rgb(0, 123, 255)'  # Example assertion
        page.close()

    def test_valid_login(self, browser):
        page = browser.new_page()
        page.goto("https://example.com/login")
        page.fill("input[name='username']", "validUser")
        page.fill("input[name='password']", "validPassword")
        page.click("#login-button")
        page.wait_for_url("https://example.com/dashboard")
        assert page.url == "https://example.com/dashboard"
        page.close()

    def test_invalid_login(self, browser):
        page = browser.new_page()
        page.goto("https://example.com/login")
        page.fill("input[name='username']", "invalidUser")
        page.fill("input[name='password']", "invalidPassword")
        page.click("#login-button")
        assert page.locator(".error-message").is_visible()
        page.close()

    def test_alert_handling(self, browser):
        page = browser.new_page()
        page.goto("https://example.com/login")
        page.on("dialog", lambda dialog: dialog.accept())
        page.click("#trigger-alert")
        page.close()
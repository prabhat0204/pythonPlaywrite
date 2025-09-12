import pytest
from playwright.sync_api import sync_playwright

class TestLoginPage:
    @pytest.fixture(scope="module")
    def browser(self):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            yield browser
            browser.close()

    @pytest.fixture(scope="function")
    def page(self, browser):
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()

    def test_successful_login(self, page):
        page.goto("https://example.com/login")
        page.fill("input[name='username']", "valid_user")
        page.fill("input[name='password']", "valid_password")
        page.click("button[type='submit']")
        page.wait_for_selector("text=Welcome", timeout=5000)
        assert page.is_visible("text=Welcome")

    def test_unsuccessful_login(self, page):
        page.goto("https://example.com/login")
        page.fill("input[name='username']", "invalid_user")
        page.fill("input[name='password']", "invalid_password")
        page.click("button[type='submit']")
        page.wait_for_selector("text=Invalid credentials", timeout=5000)
        assert page.is_visible("text=Invalid credentials")
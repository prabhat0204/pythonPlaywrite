import asyncio
import pytest
from playwright.async_api import async_playwright
from login_page import LoginPage

class TestLogin:
    @pytest.fixture(scope="function")
    async def setup_browser(self):
        async with async_playwright() as playwright:
            browser = await playwright.chromium.launch()
            page = await browser.new_page()
            yield page
            await browser.close()

    @pytest.mark.asyncio
    async def test_valid_login(self, setup_browser):
        page = setup_browser
        login_url = "https://example.com/login"
        dashboard_url = "https://example.com/dashboard"
        username = "testuser"
        password = "password123"

        await page.goto(login_url)

        login_page = LoginPage(page)
        await login_page.fill_username(username)
        await login_page.fill_password(password)
        await login_page.submit()

        await page.wait_for_selector("text=Welcome")
        assert await page.is_visible("text=Welcome")
        assert page.url == dashboard_url
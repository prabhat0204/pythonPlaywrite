import asyncio
import pytest
from playwright.async_api import async_playwright, expect
from login_page import LoginPage

class TestLogin:
    @pytest.fixture(scope="function")
    async def setup_browser(self):
        async with async_playwright() as playwright:
            browser = await playwright.chromium.launch()
            context = await browser.new_context()
            page = await context.new_page()
            yield page, context
            await context.close()
            await browser.close()

    @pytest.mark.asyncio
    @pytest.mark.parametrize("username, password", [
        ("valid_username", "valid_password")
    ])
    async def test_valid_login(self, setup_browser, username, password):
        page, context = setup_browser
        login_url = "https://example.com/login"
        dashboard_url = "https://example.com/dashboard"

        await page.goto(login_url)

        login_page = LoginPage(page)
        await login_page.fill_username(username)
        await login_page.fill_password(password)
        await login_page.submit()

        await expect(page).to_have_url(dashboard_url)
        await expect(page.locator("text=Welcome")).to_be_visible()
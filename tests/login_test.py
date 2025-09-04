import pytest
from playwright.async_api import async_playwright

class LoginTest:
    @pytest.fixture(scope="class")
    async def setup(self):
        async with async_playwright() as p:
            self.browser = await p.chromium.launch()
            self.page = await self.browser.new_page()
            await self.page.goto("https://example.com/login")
            yield
            await self.page.close()
            await self.browser.close()

    @pytest.mark.asyncio
    async def test_valid_login(self, setup):
        await self.page.fill("input[name='username']", "testuser")
        await self.page.fill("input[name='password']", "password123")
        await self.page.click("button[type='submit']")
        
        await self.page.wait_for_navigation()
        
        assert self.page.url == "https://example.com/dashboard"
        welcome_message = await self.page.locator("h1").inner_text()
        assert welcome_message == "Welcome, testuser!"
package test_login

import asyncio
from playwright.async_api import async_playwright
from teardown import Teardown

class LoginPageTest:
    async def setup(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch()
        self.page = await self.browser.new_page()

    async def test_valid_login(self):
        await self.page.goto('https://example.com/login')
        await self.page.fill('input[name="username"]', 'valid_user')
        await self.page.fill('input[name="password"]', 'valid_password')
        await self.page.click('button[type="submit"]')
        assert await self.page.is_visible('text=Welcome')

    async def test_invalid_login(self):
        await self.page.goto('https://example.com/login')
        await self.page.fill('input[name="username"]', 'invalid_user')
        await self.page.fill('input[name="password"]', 'invalid_password')
        await self.page.click('button[type="submit"]')
        assert await self.page.is_visible('text=Invalid credentials')

    async def teardown(self):
        await self.browser.close()
        await self.playwright.stop()

async def run_tests():
    test_instance = LoginPageTest()
    await test_instance.setup()
    await test_instance.test_valid_login()
    await test_instance.test_invalid_login()
    await test_instance.teardown()

if __name__ == "__main__":
    asyncio.run(run_tests())
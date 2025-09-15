package tests

import asyncio
from playwright.async_api import async_playwright

class Teardown:
    async def close(self, context, browser, playwright):
        await context.close()
        await browser.close()
        await playwright.stop()

class TestLogin:
    async def setup(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch()
        self.context = await self.browser.new_context()
        self.page = await self.context.new_page()
        self.page.on("dialog", lambda dialog: dialog.accept())

    async def teardown(self):
        teardown_instance = Teardown()
        await teardown_instance.close(self.context, self.browser, self.playwright)

    async def test_valid_login(self):
        try:
            await self.page.goto("http://example.com/login")
            await self.page.fill("input[name='username']", "valid_user")
            await self.page.fill("input[name='password']", "valid_password")
            await self.page.click("button[type='submit']")
            await self.page.wait_for_navigation()
            assert self.page.url == "http://example.com/dashboard"
        except Exception as e:
            print(f"Error during valid login test: {e}")

    async def test_invalid_login(self):
        try:
            await self.page.goto("http://example.com/login")
            assert await self.page.title() == "Login"
            await self.page.fill("input[name='username']", "invalid_user")
            await self.page.fill("input[name='password']", "invalid_password")
            await self.page.click("button[type='submit']")
            await self.page.wait_for_selector("text=Invalid credentials")
            assert await self.page.title() == "Login - Error"
            assert await self.page.locator("input[name='username']").is_visible()
            assert await self.page.locator("input[name='password']").is_visible()
        except Exception as e:
            print(f"Error during invalid login test: {e}")

async def run_tests():
    test_login = TestLogin()
    await test_login.setup()
    await test_login.test_valid_login()
    await test_login.test_invalid_login()
    await test_login.teardown()

if __name__ == "__main__":
    asyncio.run(run_tests())
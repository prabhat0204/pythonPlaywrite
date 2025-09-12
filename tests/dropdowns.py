import asyncio
from playwright.async_api import async_playwright, Page

class DropdownTest:
    async def setup(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch()
        self.context = await self.browser.new_context()
        self.page = await self.context.new_page()

    async def teardown(self):
        await self.context.close()
        await self.browser.close()
        await self.playwright.stop()

    async def login(self, username, password):
        await self.page.goto("https://example.com/login")
        await self.page.fill("input[name='username']", username)
        await self.page.fill("input[name='password']", password)
        await self.page.click("button[type='submit']")
        await self.page.wait_for_navigation()

    async def select_multiple_options(self, options):
        dropdown = self.page.locator("select[multiple]")
        await dropdown.select_options(options)

    async def verify_selected_options(self, expected_options):
        selected_options = await self.page.eval_on_selector("select[multiple]", "select => Array.from(select.selectedOptions).map(option => option.value)")
        assert set(selected_options) == set(expected_options), f"Expected {expected_options}, but got {selected_options}"

    async def run_test(self):
        await self.setup()
        try:
            await self.login("testuser", "testpassword")
            await self.select_multiple_options(["option1", "option2"])
            await self.verify_selected_options(["option1", "option2"])
        finally:
            await self.teardown()

if __name__ == "__main__":
    test = DropdownTest()
    asyncio.run(test.run_test())
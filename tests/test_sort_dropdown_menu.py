import asyncio
from playwright.async_api import async_playwright

class TestSortDropdownMenu:
    async def setup_method(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch()
        self.context = await self.browser.new_context()
        self.page = await self.context.new_page()

    async def teardown_method(self):
        await self.browser.close()
        await self.playwright.stop()

    async def test_sort_dropdown(self):
        await self.page.goto('https://example.com/login')
        await self.page.fill('input[name="username"]', 'testuser')
        await self.page.fill('input[name="password"]', 'password')
        await self.page.click('button[type="submit"]')
        await self.page.wait_for_navigation()

        await self.page.click('select#sort-dropdown')
        await self.page.select_option('select#sort-dropdown', 'Z to A')

        selected_value = await self.page.locator('select#sort-dropdown option:checked').inner_text()
        assert selected_value == 'Z to A', f'Expected "Z to A", but got "{selected_value}"'

    async def run(self):
        await self.setup_method()
        try:
            await self.test_sort_dropdown()
        finally:
            await self.teardown_method()

if __name__ == '__main__':
    test = TestSortDropdownMenu()
    asyncio.run(test.run())
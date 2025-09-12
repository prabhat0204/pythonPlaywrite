import asyncio
import pytest
from playwright.async_api import async_playwright

class TestSortDropdownMenu:
    @pytest.fixture(scope="class")
    async def setup(self):
        async with async_playwright() as p:
            self.browser = await p.chromium.launch()
            self.context = await self.browser.new_context()
            self.page = await self.context.new_page()
            yield
            await self.page.close()
            await self.context.close()
            await self.browser.close()

    async def login(self):
        await self.page.goto("https://example.com/login")
        await self.page.fill("input[name='username']", "testuser")
        await self.page.fill("input[name='password']", "password")
        await self.page.click("button[type='submit']")
        await self.page.wait_for_navigation()

    async def test_sort_dropdown(self, setup):
        await self.login()
        await self.page.goto("https://example.com/sort-dropdown")

        dropdown = self.page.locator("select#sort-options")
        await dropdown.select_option("option[value='asc']")

        selected_value = await dropdown.input_value()
        assert selected_value == "asc", "The selected value should be 'asc'"

        # Verify the sorting functionality
        items = await self.page.locator(".item").all_text_contents()
        assert items == sorted(items), "Items should be sorted in ascending order"

        await self.page.locator("select#sort-options").select_option("option[value='desc']")
        selected_value = await dropdown.input_value()
        assert selected_value == "desc", "The selected value should be 'desc'"

        items = await self.page.locator(".item").all_text_contents()
        assert items == sorted(items, reverse=True), "Items should be sorted in descending order"
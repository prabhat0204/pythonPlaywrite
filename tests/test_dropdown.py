import asyncio
from playwright.async_api import async_playwright
import pytest

class DropdownPage:
    def __init__(self, page):
        self.page = page

    async def login(self, username, password):
        await self.page.goto('https://example.com/login')
        await self.page.fill('input[name="username"]', username)
        await self.page.fill('input[name="password"]', password)
        await self.page.click('button[type="submit"]')
        await self.page.wait_for_navigation()

    async def navigate_to_dropdown(self):
        await self.page.goto('https://example.com/dropdown')

    async def select_sort_option(self, option):
        await self.page.select_option('select#sort-options', option)

    async def get_selected_value(self):
        return await self.page.locator('select#sort-options').input_value()

    async def get_sorted_items(self):
        return await self.page.locator('.item').all_text_contents()

@pytest.mark.asyncio
async def test_dropdown_sorting():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        dropdown_page = DropdownPage(page)

        # Simulate login
        await dropdown_page.login('testuser', 'password123')

        # Navigate to the dropdown page
        await dropdown_page.navigate_to_dropdown()

        # Interact with the dropdown
        await dropdown_page.select_sort_option('Z to A')

        # Verify the selected value
        selected_value = await dropdown_page.get_selected_value()
        assert selected_value == 'Z to A', f'Expected "Z to A", but got "{selected_value}"'

        # Verify sorting functionality
        sorted_items = await dropdown_page.get_sorted_items()
        assert sorted_items == sorted(sorted_items, reverse=True), 'Items are not sorted from Z to A'

        # Teardown
        await context.close()
        await browser.close()
import asyncio
from playwright.async_api import async_playwright
import pytest

@pytest.mark.asyncio
async def test_dropdown_sorting():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        # Simulate login
        await page.goto('https://example.com/login')
        await page.fill('input[name="username"]', 'testuser')
        await page.fill('input[name="password"]', 'password123')
        await page.click('button[type="submit"]')
        await page.wait_for_navigation()

        # Navigate to the dropdown page
        await page.goto('https://example.com/dropdown')

        # Interact with the dropdown
        await page.click('select#sort-options')
        await page.select_option('select#sort-options', 'Z to A')

        # Verify the selected value
        selected_value = await page.locator('select#sort-options').input_value()
        assert selected_value == 'Z to A', f'Expected "Z to A", but got "{selected_value}"'

        # Verify sorting functionality (this part may vary based on the actual implementation)
        sorted_items = await page.locator('.item').all_text_contents()
        assert sorted_items == sorted(sorted_items, reverse=True), 'Items are not sorted from Z to A'

        # Teardown
        await context.close()
        await browser.close()
import asyncio
import pytest
from playwright.async_api import async_playwright

class TestDropdown:
    @pytest.mark.asyncio
    async def test_sorting_dropdown(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            context = await browser.new_context()
            page = await context.new_page()

            try:
                # Navigate to the specified URL
                await page.goto('https://example.com/login')

                # Perform login actions
                await page.fill('input[name="username"]', 'your_username')
                await page.fill('input[name="password"]', 'your_password')
                await page.click('button[type="submit"]')

                # Wait for navigation after login
                await page.wait_for_navigation()

                # Select 'Z to A' from the dropdown
                await page.select_option('select#sortDropdown', {'label': 'Z to A'})

                # Assert that the selected value matches the expected outcome
                selected_value = await page.locator('select#sortDropdown').input_value()
                assert selected_value == 'Z to A'
            finally:
                # Close the browser context and browser
                await context.close()
                await browser.close()
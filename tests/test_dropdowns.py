import pytest
from playwright.async_api import async_playwright

class TestDropdowns:

    @pytest.mark.asyncio
    async def test_multiple_selection(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            page = await browser.new_page()
            await page.goto('http://example.com/dropdown')  # Replace with the actual URL

            # Locate the dropdown and select multiple options
            dropdown = page.locator('select[multiple]')
            await dropdown.select_option(['option1', 'option2'])  # Replace with actual option values

            # Verify the selections
            selected_options = await dropdown.evaluate('select => Array.from(select.selectedOptions).map(option => option.value)')
            assert 'option1' in selected_options
            assert 'option2' in selected_options

            await browser.close()
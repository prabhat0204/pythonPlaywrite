import pytest
from playwright.async_api import async_playwright

@pytest.mark.asyncio
async def test_filter_functionality():
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        # Navigate to filter page
        await page.goto('URL_OF_FILTER_PAGE')
        
        # Handle alerts if any
        page.on("dialog", lambda dialog: dialog.accept())
        
        # Apply filters
        await page.select_option('SELECTOR_FOR_DROPDOWN', 'VALUE')
        await page.check('SELECTOR_FOR_CHECKBOX')
        
        # Wait for results to update
        await page.wait_for_selector('RESULT_SELECTOR', timeout=5000)
        
        # Verify filtered results
        results = await page.inner_text('RESULT_SELECTOR')
        assert 'EXPECTED_TEXT' in results
        
        # Close browser
        await browser.close()
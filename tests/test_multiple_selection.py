import pytest
from playwright.async_api import async_playwright

@pytest.mark.asyncio
async def test_multiple_selection():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        await page.goto('http://example.com/login')
        await page.fill('input[name="username"]', 'your_username')
        await page.fill('input[name="password"]', 'your_password')
        await page.click('button[type="submit"]')
        
        await page.goto('http://example.com/dropdown_page')
        dropdown = page.locator('select[multiple]')
        
        is_multiple = await dropdown.evaluate('select => select.multiple')
        assert is_multiple is True, "Dropdown should allow multiple selections"
        
        options_count = await dropdown.locator('option').count()
        assert options_count > 0, "Dropdown should have options"
        
        await browser.close()
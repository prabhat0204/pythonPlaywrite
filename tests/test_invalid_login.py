import pytest
from playwright.async_api import async_playwright

@pytest.mark.asyncio
async def test_invalid_login():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        await page.goto('https://example.com/login')
        await page.fill('input[name="username"]', 'invalid_user')
        await page.fill('input[name="password"]', 'invalid_password')
        await page.click('button[type="submit"]')
        
        error_message = await page.locator('.error-message').inner_text()
        assert error_message == 'Invalid username or password.'
        
        await context.close()
        await browser.close()
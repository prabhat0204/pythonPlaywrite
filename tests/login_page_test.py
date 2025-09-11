import pytest
from playwright.async_api import async_playwright

@pytest.fixture
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        yield context
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_login_button_css(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    
    login_button = await page.query_selector("button#login")
    css_attributes = await login_button.evaluate("element => getComputedStyle(element)")
    
    assert css_attributes['color'] == "expected_color_value"
    
    await page.close()
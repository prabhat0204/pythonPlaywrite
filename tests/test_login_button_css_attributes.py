import asyncio
from playwright.async_api import async_playwright

async def test_login_button_css_attributes():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        await page.goto('https://example.com')  # Replace with the actual URL
        
        login_button = page.locator('css=button.login')  # Update the selector as needed
        background_color = await login_button.evaluate('element => getComputedStyle(element).backgroundColor')
        
        expected_color = 'rgb(255, 0, 0)'  # Replace with the expected color value
        assert background_color == expected_color, f'Expected {expected_color}, but got {background_color}'
        
        await context.close()
        await browser.close()

if __name__ == '__main__':
    asyncio.run(test_login_button_css_attributes())
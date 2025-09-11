import asyncio
from playwright.async_api import async_playwright

async def run_test():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto('http://example.com')  # Replace with the actual URL

        login_button = page.locator('button.login')  # Adjust the selector as needed
        css_value = await login_button.evaluate('element => getComputedStyle(element).color')

        expected_color = 'rgb(255, 0, 0)'  # Replace with the expected color value
        assert css_value == expected_color, f'Expected color {expected_color}, but got {css_value}'

        await context.close()
        await browser.close()

if __name__ == '__main__':
    asyncio.run(run_test())
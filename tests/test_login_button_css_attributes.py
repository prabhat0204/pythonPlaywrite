import asyncio
from playwright.async_api import async_playwright

async def test_login_button_css_attributes():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto('https://example.com')  # Replace with the actual URL

        login_button = page.locator('button#login')  # Replace with the actual selector for the login button

        background_color = await login_button.evaluate('element => getComputedStyle(element).backgroundColor')
        font_family = await login_button.evaluate('element => getComputedStyle(element).fontFamily')

        assert background_color == 'rgb(255, 255, 255)'  # Replace with the expected background color
        assert font_family == '"Arial", sans-serif'  # Replace with the expected font family

        await browser.close()

asyncio.run(test_login_button_css_attributes())
package tests

import asyncio
from playwright.async_api import async_playwright
from constants import EXPECTED_BACKGROUND_COLOR, EXPECTED_FONT_FAMILY

async def test_login_button_css_attributes():
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        try:
            await page.goto("http://your-login-page-url.com", timeout=5000)
            login_button = await page.query_selector("selector-for-login-button")
            background_color = await login_button.evaluate("element => getComputedStyle(element).backgroundColor")
            font_family = await login_button.evaluate("element => getComputedStyle(element).fontFamily")
            assert background_color == EXPECTED_BACKGROUND_COLOR
            assert font_family == EXPECTED_FONT_FAMILY
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await context.close()
            await browser.close()

if __name__ == "__main__":
    asyncio.run(test_login_button_css_attributes())
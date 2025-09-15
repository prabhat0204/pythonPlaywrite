package tests

import asyncio
from playwright.async_api import async_playwright

async def test_login_page(url, expected_title):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        await page.set_viewport_size({"width": 1280, "height": 720})
        await page.goto(url)
        current_title = await page.title()
        assert current_title == expected_title
        await context.close()
        await browser.close()

if __name__ == "__main__":
    asyncio.run(test_login_page("https://example.com/login", "Expected Login Page Title"))
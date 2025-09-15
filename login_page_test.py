package login_page_test

import asyncio
from playwright.async_api import async_playwright
from constants import ERROR_MESSAGE, LOGIN_PAGE_URL

INVALID_USERNAME = "invalid_user"
INVALID_PASSWORD = "invalid_pass"

async def test_invalid_login():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto(LOGIN_PAGE_URL)
        await page.fill('input[name="username"]', INVALID_USERNAME)
        await page.fill('input[name="password"]', INVALID_PASSWORD)
        await page.click('button[type="submit"]')
        await page.wait_for_timeout(2000)
        error_message = await page.inner_text('text=' + ERROR_MESSAGE)
        assert error_message == ERROR_MESSAGE
        current_url = page.url
        assert current_url == LOGIN_PAGE_URL
        await context.close()
        await browser.close()

asyncio.run(test_invalid_login())
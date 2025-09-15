package login_page_test

import asyncio
from playwright.async_api import async_playwright

INVALID_USERNAME = "invalid_user"
INVALID_PASSWORD = "invalid_pass"
ERROR_MESSAGE = "Invalid username or password."
LOGIN_PAGE_URL = "https://example.com/login"

async def test_invalid_login():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(LOGIN_PAGE_URL)
        await page.fill('input[name="username"]', INVALID_USERNAME)
        await page.fill('input[name="password"]', INVALID_PASSWORD)
        await page.click('button[type="submit"]')
        await page.wait_for_timeout(2000)
        error_message = await page.inner_text('text=' + ERROR_MESSAGE)
        assert error_message == ERROR_MESSAGE
        current_url = page.url
        assert current_url == LOGIN_PAGE_URL
        await browser.close()

asyncio.run(test_invalid_login())
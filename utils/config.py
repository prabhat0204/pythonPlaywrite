import asyncio
from playwright.async_api import async_playwright

APPLICATION_URL = "https://example.com"
EXPECTED_TITLE = "Example Domain"
EXPECTED_CSS_VALUE = "color: red;"
VALID_CREDENTIALS = {
    "username": "validUser",
    "password": "validPass"
}
INVALID_CREDENTIALS = {
    "username": "invalidUser",
    "password": "invalidPass"
}

async def setup():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        return page, browser

async def teardown(browser):
    await browser.close()

if __name__ == "__main__":
    asyncio.run(setup())
import asyncio
from playwright.async_api import async_playwright

APPLICATION_URL = "https://example.com"
EXPECTED_TITLE = "Example Domain"
EXPECTED_CSS_VALUE = "color: red;"
VALID_USERNAME = "validUser"
VALID_PASSWORD = "validPass"
INVALID_USERNAME = "invalidUser"
INVALID_PASSWORD = "invalidPass"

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
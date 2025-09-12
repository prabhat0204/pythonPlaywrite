import asyncio
from playwright.async_api import async_playwright, Page, Locator

async def setup_browser() -> Page:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        return page, context

async def teardown_browser(context):
    await context.close()

async def test_invalid_login():
    page, context = await setup_browser()
    try:
        # Navigate to the login page
        await page.goto("https://example.com/login")

        # Fill in invalid credentials
        await page.fill("input[name='username']", "invalid_user")
        await page.fill("input[name='password']", "invalid_pass")

        # Click the login button
        await page.click("button[type='submit']")

        # Wait for the error message to appear
        error_message_locator = page.locator("text='Invalid username or password'")
        await error_message_locator.wait_for(state='visible')

        # Assert that the error message is displayed
        assert await error_message_locator.is_visible(), "Error message not displayed"

    except Exception as e:
        print(f"Test failed: {e}")
    finally:
        await teardown_browser(context)

if __name__ == "__main__":
    asyncio.run(test_invalid_login())
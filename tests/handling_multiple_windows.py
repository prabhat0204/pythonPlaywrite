import asyncio
from playwright.async_api import async_playwright, Page

async def test_multiple_windows(page: Page):
    await page.goto('https://example.com')

    # Open a new tab
    page2 = await page.context.new_page()
    await page2.goto('https://example.org')

    # Switch to the first tab
    await page.bring_to_front()

    # Perform actions in the first tab
    await page.click('selector_for_element')
    
    # Assert an expected outcome in the first tab
    assert await page.locator('selector_for_element').is_visible()

    # Switch back to the second tab
    await page2.bring_to_front()

    # Perform actions in the second tab
    await page2.click('selector_for_another_element')

    # Assert an expected outcome in the second tab
    assert await page2.locator('selector_for_another_element').is_visible()

    # Close tabs
    await page.close()
    await page2.close()

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        await test_multiple_windows(page)
        await context.close()
        await browser.close()

asyncio.run(run())
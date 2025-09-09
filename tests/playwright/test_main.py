import asyncio
import sys
from playwright.async_api import async_playwright

async def run(playwright, url):
    browser = await playwright.chromium.launch()
    context = await browser.new_context()
    page = await context.new_page()

    try:
        await page.goto(url)

        # Handling an alert
        await page.evaluate("() => window.alert('Test Alert')")
        await page.on("dialog", lambda dialog: dialog.accept())

        # Interacting with a dropdown
        await page.select_option("select#dropdown", "option_value")

        # Waiting for an element
        await page.wait_for_selector("div#result", timeout=5000)

        # Handling multiple tabs
        async def handle_new_page(new_page):
            await new_page.wait_for_load_state("domcontentloaded")
            print("New tab opened:", new_page.url)

        page.on("popup", handle_new_page)

        # Complex user interactions
        await page.click("button#submit")
        await page.fill("input#username", "test_user")
        await page.press("input#username", "Enter")

        # Assertions
        assert await page.inner_text("div#result") == "Expected Result"

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        await context.close()
        await browser.close()

async def main():
    if len(sys.argv) < 2:
        print("Usage: python test_main.py <url>")
        return

    url = sys.argv[1]
    try:
        async with async_playwright() as playwright:
            await run(playwright, url)
    except Exception as e:
        print(f"An error occurred while running Playwright: {e}")

if __name__ == "__main__":
    asyncio.run(main())
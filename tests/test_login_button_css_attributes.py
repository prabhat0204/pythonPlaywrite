import asyncio
from playwright.async_api import async_playwright

async def run(playwright):
    browser = await playwright.chromium.launch()
    context = await browser.new_context()
    page = await context.new_page()

    try:
        await page.goto("https://example.com")  # Replace with the actual URL

        # Locate the login button using a CSS selector
        login_button = page.locator("button.login")  # Update the selector as needed

        # Get the CSS value of the button
        color = await login_button.evaluate("element => getComputedStyle(element).color")

        # Assert the expected color value
        expected_color = "rgb(255, 0, 0)"  # Replace with the expected color value
        assert color == expected_color, f"Expected color {expected_color}, but got {color}"
    finally:
        await context.close()
        await browser.close()

async def main():
    async with async_playwright() as playwright:
        await run(playwright)

if __name__ == "__main__":
    asyncio.run(main())
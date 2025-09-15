package tests

import asyncio
from playwright.async_api import async_playwright

async def test_confirmation_alert():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto("http://example.com/confirmation_alert")

        try:
            await page.click("button#trigger-alert")
            alert = await page.wait_for_event("dialog", timeout=5000)
            alertText = alert.message
            await alert.accept()
            # Optional logic to dismiss the alert if needed
            # await alert.dismiss()
        except Exception as e:
            print(f"Error: {e}")
        finally:
            await context.close()
            await browser.close()

if __name__ == "__main__":
    asyncio.run(test_confirmation_alert())
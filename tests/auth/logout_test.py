import asyncio
from playwright.async_api import async_playwright

class LogoutTest:
    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            context = await browser.new_context()
            page = await context.new_page()

            try:
                # Navigate to user dashboard
                await page.goto('https://example.com/dashboard')

                # Click logout button
                await page.click('button#logout')

                # Wait for navigation after logout
                await page.wait_for_navigation()

                # Assert successful logout
                assert await page.is_visible('text=You have been logged out'), "Logout was not successful."

            finally:
                await context.close()
                await browser.close()

if __name__ == "__main__":
    asyncio.run(LogoutTest().run())
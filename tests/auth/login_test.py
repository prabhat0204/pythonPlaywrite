import asyncio
from playwright.async_api import async_playwright

class LoginTest:
    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            context = await browser.new_context()
            page = await context.new_page()

            try:
                await page.goto("https://example.com/login")
                
                # Input credentials
                await page.fill("input[name='username']", "your_username")
                await page.fill("input[name='password']", "your_password")
                await page.click("button[type='submit']")

                # Wait for navigation after login
                await page.wait_for_navigation()

                # Assertion to check successful login
                assert await page.is_visible("text=Welcome, your_username"), "Login failed: Welcome message not visible."

            except Exception as e:
                print(f"An error occurred: {e}")
            finally:
                await context.close()
                await browser.close()

if __name__ == "__main__":
    test = LoginTest()
    asyncio.run(test.run())
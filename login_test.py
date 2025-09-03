import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        # Launch browser (headless=False to see the browser)
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        try:
            # Navigate to login page
            await page.goto("https://example.com/login")

            # Enter username and password
            await page.fill("#username", "testuser")
            await page.fill("#password", "securepassword")

            # Click login button
            await page.click("#loginButton")

            # Wait for dashboard to appear
            await page.wait_for_selector("#dashboard", timeout=5000)

            # Verify login success
            dashboard_visible = await page.is_visible("#dashboard")
            if dashboard_visible:
                print("Login successful!")
            else:
                print("Login failed.")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            # Close browser
            await browser.close()

if __name__ == "__main__":
    asyncio.run(main())

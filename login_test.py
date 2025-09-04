package login_test

import asyncio
from playwright.async_api import async_playwright

async def run_login_test(url, username, password, dashboard_selector):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        try:
            await page.goto(url)
            await page.wait_for_timeout(2000)
            await page.fill('input[name="username"]', username)
            await page.fill('input[name="password"]', password)
            await page.click('button[type="submit"]')
            await page.wait_for_selector(dashboard_selector, timeout=10000)
            if await page.is_visible(dashboard_selector):
                print("Login successful.")
            else:
                print("Login failed: Dashboard not visible.")
        except Exception as e:
            print("Login failed:", e)
        finally:
            await browser.close()

def main():
    url = "https://example.com/login"
    username = "testuser"
    password = "testpassword"
    dashboard_selector = "#dashboard"
    asyncio.run(run_login_test(url, username, password, dashboard_selector))

if __name__ == "__main__":
    main()
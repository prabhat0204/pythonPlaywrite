package utils

from playwright.async_api import async_playwright

async def perform_login(page, username, password):
    try:
        await page.fill('input[name="username"]', username)
        await page.fill('input[name="password"]', password)
        await page.click('button[type="submit"]')
    except Exception as e:
        print(f"Login error: {e}")
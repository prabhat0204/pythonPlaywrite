package utils

from playwright.async_api import Page, TimeoutError

async def perform_login(page: Page, username: str, password: str) -> bool:
    try:
        await page.fill('input[name="username"]', username)
        await page.fill('input[name="password"]', password)
        await page.click('button[type="submit"]')
        await page.wait_for_selector('selector-for-success-message', timeout=5000)
        return True
    except TimeoutError:
        return False
    except Exception as e:
        return False
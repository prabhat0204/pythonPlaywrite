package tests.utils

import asyncio
from playwright.async_api import Page, TimeoutError

async def perform_login(page: Page, username: str, password: str) -> None:
    try:
        await page.wait_for_load_state('networkidle')
        await page.fill('input[name="username"]', username)
        await page.fill('input[name="password"]', password)
        await page.click('button[type="submit"]')
    except TimeoutError:
        raise Exception("Page did not load in time.")
    except Exception as e:
        raise Exception(f"An error occurred during login: {str(e)}")
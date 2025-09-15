package utils

import asyncio
from playwright.async_api import Page

async def perform_login(page: Page, username: str, password: str) -> None:
    await page.fill('input[name="username"]', username)
    await page.fill('input[name="password"]', password)
    await page.click('button[type="submit"]')
    await page.wait_for_navigation()
package utils

import asyncio
from playwright.async_api import async_playwright

async def initialize_browser():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        return browser

async def tear_down_browser(browser):
    await browser.close()
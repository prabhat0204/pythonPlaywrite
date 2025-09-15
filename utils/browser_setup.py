package utils

from playwright.async_api import async_playwright

async def setup_browser():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        return browser, page

async def close_browser(browser):
    await browser.close()
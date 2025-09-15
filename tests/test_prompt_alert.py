package tests

import asyncio
from playwright.async_api import async_playwright

async def test_prompt_alert():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto('http://example.com/alerts')

        try:
            await page.click('button#simple-alert')
            await page.wait_for_event('dialog')
            await page.locator('dialog').accept()

            await page.click('button#confirm-alert')
            await page.wait_for_event('dialog')
            await page.locator('dialog').dismiss()

            await page.click('button#prompt-alert')
            await page.wait_for_event('dialog')
            await page.locator('dialog').fill('Test input')
            await page.locator('dialog').accept()

        except Exception as e:
            print(f'Error handling alert: {e}')

        await page.close()
        await context.close()
        await browser.close()

asyncio.run(test_prompt_alert())
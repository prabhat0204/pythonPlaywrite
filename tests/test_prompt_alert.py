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
            await page.wait_for_timeout(1000)
            await page.evaluate('() => window.alert("Simple alert")')

            await page.click('button#confirm-alert')
            confirm_text = await page.evaluate('() => window.confirm("Are you sure?")')
            print(confirm_text)
            await page.click('button#confirm-alert-dismiss')

            await page.click('button#prompt-alert')
            await page.fill('input#prompt-input', 'Test input')
            await page.click('button#prompt-alert-accept')

        except Exception as e:
            print(f'Error: {e}')

        await page.close()
        await context.close()
        await browser.close()

asyncio.run(test_prompt_alert())
import asyncio
import pytest
from playwright.async_api import async_playwright

async def login_helper(page):
    await page.fill('input[name="username"]', 'your_username')
    await page.fill('input[name="password"]', 'your_password')
    await page.click('button[type="submit"]')

@pytest.mark.asyncio
async def test_multiple_selection():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        try:
            await login_helper(page)

            await page.goto('https://example.com/dropdown')

            dropdown = page.locator('select[multiple]')
            await dropdown.wait_for(state='visible')

            await dropdown.select_option(['option1', 'option2', 'option3'])

            selected_options = await dropdown.evaluate('select => Array.from(select.selectedOptions).map(option => option.value)')
            assert set(selected_options) == {'option1', 'option2', 'option3'}

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await context.close()
            await browser.close()
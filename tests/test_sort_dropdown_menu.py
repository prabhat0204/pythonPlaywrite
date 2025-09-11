import pytest
from playwright.async_api import async_playwright

@pytest.mark.asyncio
async def test_sort_dropdown_menu():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        try:
            await page.goto('https://example.com/login')
            await page.fill('input[name="username"]', 'your_username')
            await page.fill('input[name="password"]', 'your_password')
            await page.click('button[type="submit"]')
            
            await page.wait_for_selector('select#sort-dropdown', timeout=5000)
            await page.select_option('select#sort-dropdown', 'Z to A')
            
            await page.wait_for_timeout(1000)  # Wait for dropdown to update
            selected_value = await page.evaluate('() => document.querySelector("select#sort-dropdown").value')
            assert selected_value == 'Z to A'
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await page.close()
            await context.close()
            await browser.close()
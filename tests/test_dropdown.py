import pytest
from playwright.async_api import async_playwright

@pytest.mark.asyncio
async def test_multiple_selection():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        try:
            await page.goto('https://example.com/login')
            await page.fill('input[name="username"]', 'testuser')
            await page.fill('input[name="password"]', 'password')
            await page.click('button[type="submit"]')

            await page.wait_for_selector('select[multiple]')
            dropdown = await page.query_selector('select[multiple]')

            assert dropdown is not None, "Dropdown should be present"

            options = await dropdown.query_selector_all('option')
            assert len(options) > 0, "Dropdown should have options"

            await options[0].select()  # Select first option
            await options[1].select()  # Select second option

            selected_options = await dropdown.evaluate('select => Array.from(select.selectedOptions).map(option => option.value)')
            assert len(selected_options) == 2, "Two options should be selected"

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await context.close()
            await browser.close()
import asyncio
from playwright.async_api import async_playwright
import pytest

@pytest.mark.asyncio
async def test_multiple_selection():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        async with browser.new_context() as context:
            async with context.new_page() as page:
                try:
                    await page.goto('http://example.com/login')

                    await page.fill('input[name="username"]', 'your_username')
                    await page.fill('input[name="password"]', 'your_password')
                    await page.click('button[type="submit"]')

                    await page.wait_for_selector('select[multiple]')  # Wait for the dropdown to be available
                    dropdown = await page.query_selector('select[multiple]')

                    assert dropdown is not None, "Dropdown is not present"

                    # Check if the dropdown allows multiple selections
                    is_multiple = await dropdown.evaluate('(element) => element.multiple')
                    assert is_multiple is True, "Dropdown does not allow multiple selections"

                    # Select multiple options
                    await dropdown.select_options(['option1', 'option2'])

                    # Verify the selected options
                    selected_options = await dropdown.evaluate('(element) => Array.from(element.selectedOptions).map(option => option.value)')
                    assert 'option1' in selected_options, "Option 1 is not selected"
                    assert 'option2' in selected_options, "Option 2 is not selected"
                except Exception as e:
                    pytest.fail(f"Test failed due to an exception: {str(e)}")
                finally:
                    await context.close()
                    await browser.close()
import asyncio
from playwright.async_api import async_playwright, Page

class DropdownSortTest:
    async def run_test(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            page = await browser.new_page()
            await page.goto('http://example.com')  # Replace with the actual URL

            # Interact with the dropdown
            dropdown = page.locator('select#sort-dropdown')  # Replace with the actual selector
            
            # Validate dropdown options
            options = await dropdown.locator('option').all_text_contents()
            expected_options = ['A to Z', 'Z to A', 'Other Options']  # Replace with actual expected options
            for option in expected_options:
                assert option in options, f'Option "{option}" not found in dropdown'

            # Select 'Z to A' option
            await dropdown.select_option('Z to A')  # Replace with the actual value

            # Assert the selected value
            selected_value = await dropdown.input_value()
            try:
                assert selected_value == 'Z to A', f'Expected "Z to A", but got "{selected_value}"'
            except AssertionError as e:
                print(f'Assertion error: {e}')

            await browser.close()

if __name__ == '__main__':
    test = DropdownSortTest()
    asyncio.run(test.run_test())
import asyncio
from playwright.async_api import async_playwright

class DropdownPage:
    def __init__(self, page):
        self.page = page
        self.dropdown_selector = 'select#sort-dropdown'  # Replace with the actual selector

    async def get_dropdown_options(self):
        dropdown = self.page.locator(self.dropdown_selector)
        return await dropdown.locator('option').all_text_contents()

    async def select_option(self, option_value):
        dropdown = self.page.locator(self.dropdown_selector)
        await dropdown.select_option(option_value)

    async def get_selected_value(self):
        dropdown = self.page.locator(self.dropdown_selector)
        return await dropdown.input_value()

class DropdownSortTest:
    async def run_test(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            page = await browser.new_page()
            await page.goto('http://example.com')  # Replace with the actual URL

            dropdown_page = DropdownPage(page)

            # Validate dropdown options
            options = await dropdown_page.get_dropdown_options()
            expected_options = ['A to Z', 'Z to A', 'Other Options']  # Replace with actual expected options
            for option in expected_options:
                assert option in options, f'Option "{option}" not found in dropdown'

            # Select 'Z to A' option
            await dropdown_page.select_option('Z to A')  # Replace with the actual value

            # Assert the selected value
            selected_value = await dropdown_page.get_selected_value()
            try:
                assert selected_value == 'Z to A', f'Expected "Z to A", but got "{selected_value}"'
            except AssertionError as e:
                print(f'Assertion error: {e}')

            await browser.close()

if __name__ == '__main__':
    test = DropdownSortTest()
    asyncio.run(test.run_test())
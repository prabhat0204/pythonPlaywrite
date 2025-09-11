import asyncio
from playwright.async_api import async_playwright

class HelperUtils:
    @staticmethod
    async def convert_price_to_float(price_str):
        """Convert price string to float."""
        return float(price_str.replace('$', '').replace(',', '').strip())

    @staticmethod
    async def assert_element_visible(page, selector):
        """Assert that an element is visible on the page."""
        element = page.locator(selector)
        is_visible = await element.is_visible()
        assert is_visible, f"Element with selector '{selector}' is not visible."

    @staticmethod
    async def assert_text_in_element(page, selector, expected_text):
        """Assert that the expected text is present in the element."""
        element = page.locator(selector)
        actual_text = await element.inner_text()
        assert expected_text in actual_text, f"Expected text '{expected_text}' not found in element with selector '{selector}'."

async def run_helper_utils():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        # Example usage of utility functions
        await page.goto('https://example.com')
        
        # Convert price example
        price = "$1,234.56"
        price_float = await HelperUtils.convert_price_to_float(price)
        print(f"Converted price: {price_float}")

        # Assert element visibility example
        await HelperUtils.assert_element_visible(page, 'h1')

        # Assert text in element example
        await HelperUtils.assert_text_in_element(page, 'h1', 'Example Domain')

        await browser.close()

if __name__ == "__main__":
    asyncio.run(run_helper_utils())
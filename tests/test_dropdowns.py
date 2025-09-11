import asyncio
from playwright.async_api import async_playwright

class TestDropdowns:
    async def test_multiple_selection(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            context = await browser.new_context()
            page = await context.new_page()
            await page.goto("http://example.com")  # Replace with the actual URL

            # Locate the dropdown element
            dropdown = page.locator("select[multiple]")  # Adjust the selector as needed

            # Check if the dropdown is a multiple selection type
            is_multiple = await dropdown.evaluate("select => select.multiple")
            assert is_multiple, "The dropdown is not a multiple selection type."

            # Select multiple options
            await dropdown.select_options(["option1", "option2"])  # Replace with actual option values

            # Verify the selections
            selected_options = await dropdown.evaluate("select => Array.from(select.selectedOptions).map(option => option.value)")
            assert "option1" in selected_options, "Option 'option1' is not selected."
            assert "option2" in selected_options, "Option 'option2' is not selected."

            await context.close()
            await browser.close()

if __name__ == "__main__":
    asyncio.run(TestDropdowns().test_multiple_selection())
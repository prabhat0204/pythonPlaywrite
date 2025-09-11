import asyncio
from playwright.async_api import async_playwright

class DropdownsTest:
    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            context = await browser.new_context()
            page = await context.new_page()

            await page.goto("https://example.com/products")

            # Select the dropdown for sorting
            await page.select_option("select#sort", "price")

            # Wait for the products to be sorted
            await page.wait_for_timeout(1000)  # Adjust timeout as necessary

            # Retrieve product prices
            prices = await page.locator(".product-price").all_text_contents()
            prices = [float(price.replace("$", "").replace(",", "")) for price in prices]

            # Validate that prices are sorted
            assert prices == sorted(prices), "Prices are not sorted correctly"

            await browser.close()

if __name__ == "__main__":
    test = DropdownsTest()
    asyncio.run(test.run())
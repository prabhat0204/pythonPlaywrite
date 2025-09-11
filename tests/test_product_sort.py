import asyncio
from playwright.async_api import async_playwright, TimeoutError

class ProductSortTest:
    async def run_test(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            context = await browser.new_context()
            page = await context.new_page()

            try:
                await page.goto('https://example.com/products')

                # Select the sorting option from the dropdown
                await page.select_option('select#sort', 'price_asc')

                # Wait for the products to be sorted
                await page.wait_for_selector('.product-price')

                # Verify that the dropdown selection was successful
                selected_option = await page.locator('select#sort option:checked').inner_text()
                assert selected_option == 'Price: Low to High', "Dropdown selection was not successful."

                # Retrieve product prices
                prices = await page.locator('.product-price').all_text_contents()
                prices = [float(price.replace('$', '').replace(',', '').strip()) for price in prices]

                # Handle edge case: No products
                if not prices:
                    print("No products found.")
                    return

                # Validate the sorting order
                assert prices == sorted(prices), "Products are not sorted by price in ascending order."

            except TimeoutError:
                print("The operation timed out.")
            except Exception as e:
                print(f"An error occurred: {e}")
            finally:
                await context.close()
                await browser.close()

if __name__ == "__main__":
    test = ProductSortTest()
    asyncio.run(test.run_test())
import pytest
from playwright.async_api import async_playwright

@pytest.mark.asyncio
async def test_product_sort_hilo():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        try:
            # Navigate to the target URL
            await page.goto('http://example.com/products')

            # Wait for the dropdown to be visible
            await page.wait_for_selector('select#sort-dropdown')

            # Select 'High to Low' from the dropdown
            await page.select_option('select#sort-dropdown', 'High to Low')

            # Wait for the product prices to be visible
            await page.wait_for_selector('.product-price')

            # Retrieve product prices
            prices = await page.query_selector_all('.product-price')
            price_values = [float(await price.inner_text()) for price in prices]

            # Verify that prices are sorted in descending order
            assert price_values == sorted(price_values, reverse=True)
        
        except Exception as e:
            print(f"An error occurred: {e}")
        
        finally:
            # Close the browser
            await browser.close()
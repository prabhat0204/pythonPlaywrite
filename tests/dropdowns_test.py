import asyncio
from playwright.async_api import async_playwright

async def test_product_sorting():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        try:
            await page.goto('https://example.com/products')  # Replace with the actual URL
            
            # Select 'lohi' option from the dropdown
            await page.select_option('select#sort', 'lohi')  # Adjust the selector as needed
            
            # Wait for the products to be sorted
            await page.wait_for_selector('.product-price', timeout=5000)  # Adjust timeout as necessary
            
            # Retrieve product prices
            prices = await page.locator('.product-price').all_text_contents()  # Adjust the selector as needed
            
            # Convert prices to float for comparison
            prices = [float(price.replace('$', '').replace(',', '').strip()) for price in prices]
            
            # Validate that prices are sorted correctly
            assert prices == sorted(prices), "Prices are not sorted correctly"
        
        except Exception as e:
            print(f"An error occurred: {e}")
        
        finally:
            await browser.close()

if __name__ == "__main__":
    asyncio.run(test_product_sorting())
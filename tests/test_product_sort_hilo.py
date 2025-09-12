import asyncio
from playwright.async_api import async_playwright

async def test_product_sort_hilo():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()

        # Navigate to the login page
        await page.goto('https://example.com/login')

        # Perform login actions
        await page.fill('input[name="username"]', 'your_username')
        await page.fill('input[name="password"]', 'your_password')
        await page.click('button[type="submit"]')

        # Wait for navigation after login
        await page.wait_for_navigation()

        # Navigate to the product page
        await page.goto('https://example.com/products')

        # Interact with the sorting dropdown
        await page.select_option('select#sort', 'price_high_to_low')

        # Wait for products to be sorted
        await page.wait_for_timeout(2000)  # Adjust timeout as necessary

        # Retrieve and verify product prices
        prices = await page.locator('.product-price').all_text_contents()
        sorted_prices = sorted(prices, key=lambda x: float(x.replace('$', '').replace(',', '')), reverse=True)

        assert prices == sorted_prices, "Product prices are not sorted high to low."

        # Close the browser
        await browser.close()

asyncio.run(test_product_sort_hilo())
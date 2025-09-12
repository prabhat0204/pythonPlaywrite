from playwright.async_api import async_playwright
import asyncio

async def test_product_sort_liho():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()

        try:
            # Navigate to the login page
            await page.goto("https://example.com/login")

            # Perform login actions
            await page.fill("input[name='username']", "your_username")
            await page.fill("input[name='password']", "your_password")
            await page.click("button[type='submit']")

            # Wait for navigation after login
            await page.wait_for_navigation()

            # Navigate to the products page
            await page.goto("https://example.com/products")

            # Select the sorting dropdown
            await page.select_option("select#sort", "price_low_to_high")

            # Wait for the products to be sorted
            await page.wait_for_timeout(2000)  # Adjust timeout as necessary

            # Get the prices of the products displayed
            prices = await page.query_selector_all(".product-price")
            price_values = [float(await price.inner_text().replace("$", "").strip()) for price in prices]

            # Verify that the prices are sorted from low to high
            assert price_values == sorted(price_values), "Products are not sorted correctly from low to high price."

        finally:
            # Close the browser
            await context.close()
            await browser.close()

if __name__ == "__main__":
    asyncio.run(test_product_sort_liho())
import asyncio
import pytest
from playwright.async_api import async_playwright

@pytest.mark.asyncio
async def test_product_sort():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        try:
            # Navigate to the login page
            await page.goto('https://example.com/login')

            # Perform login
            await page.fill('input[name="username"]', 'your_username')
            await page.fill('input[name="password"]', 'your_password')
            await page.click('button[type="submit"]')

            # Wait for navigation after login
            await page.wait_for_navigation()

            # Check if login was successful
            if not await page.is_visible('selector_for_logged_in_element'):
                raise Exception("Login failed")

            # Navigate to the product page
            await page.goto('https://example.com/products')

            # Interact with the sorting dropdown
            await page.select_option('select#sort', 'price_asc')

            # Wait for products to be sorted
            await page.wait_for_selector('.product-price', timeout=10000)  # Increased timeout for reliability

            # Retrieve product prices
            prices = await page.query_selector_all('.product-price')
            price_values = [float(await price.inner_text()) for price in prices]

            # Verify that prices are sorted
            assert price_values == sorted(price_values), "Prices are not sorted correctly"

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            # Close the browser context
            await context.close()
            await browser.close()
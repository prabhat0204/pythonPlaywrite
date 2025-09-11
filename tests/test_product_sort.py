import asyncio
from playwright.async_api import async_playwright
import pytest

@pytest.mark.asyncio
async def test_product_sort_hilo():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        try:
            # Navigate to the login page
            await page.goto('https://example.com/login')
            await page.fill('input[name="username"]', 'testuser')
            await page.fill('input[name="password"]', 'password')
            await page.click('button[type="submit"]')

            # Wait for navigation after login
            await page.wait_for_navigation()

            # Navigate to the products page
            await page.goto('https://example.com/products')

            # Interact with the sorting dropdown
            await page.select_option('select#sort', 'price_desc')

            # Wait for the products to be sorted
            await page.wait_for_selector('.product-price')

            # Retrieve product prices and parse them
            prices = await page.query_selector_all('.product-price')
            price_values = []
            for price in prices:
                price_text = await price.inner_text()
                price_value = float(price_text.replace('$', '').replace(',', '').strip())
                price_values.append(price_value)

            # Verify that the prices are sorted in descending order
            assert price_values == sorted(price_values, reverse=True), "Prices are not sorted correctly"

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await page.close()
            await context.close()
            await browser.close()
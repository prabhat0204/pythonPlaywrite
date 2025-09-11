import asyncio
from playwright.async_api import async_playwright
import pytest

@pytest.mark.asyncio
async def test_product_sort():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        try:
            # Navigate to the login page
            await page.goto('https://example.com/login')

            # Perform login action
            await page.fill('input[name="username"]', 'your_username')
            await page.fill('input[name="password"]', 'your_password')
            await page.click('button[type="submit"]')

            # Wait for navigation and check if login was successful
            await page.wait_for_navigation()
            assert await page.is_visible('selector-for-logged-in-element'), "Login failed"

            # Navigate to the products page
            await page.goto('https://example.com/products')

            # Interact with the sorting dropdown
            await page.select_option('select#sort', 'price_asc')

            # Wait for the products to be sorted
            await page.wait_for_selector('selector-for-product-price', timeout=5000)

            # Collect product prices
            prices = await page.query_selector_all('selector-for-product-price')
            prices_list = [float(await price.inner_text()) for price in prices]

            # Verify the sorting order
            assert prices_list == sorted(prices_list), "Products are not sorted correctly"

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await context.close()
            await browser.close()
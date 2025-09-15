package tests

import asyncio
from playwright.async_api import async_playwright

URL = "https://example.com/inventory"
lohiOption = "lohi"

async def test_product_sort_liho():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        try:
            await page.goto(URL)
            await page.fill('input[name="username"]', 'your_username')
            await page.fill('input[name="password"]', 'your_password')
            await page.click('button[type="submit"]')
            await page.select_option('select#sort', lohiOption)
            productPrices = await page.query_selector_all('.product-price')
            prices = [float(await price.inner_text()) for price in productPrices]
            sortedPrices = sorted(prices)
            assert prices == sortedPrices, "Prices are not sorted in ascending order"
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await context.close()
            await browser.close()

asyncio.run(test_product_sort_liho())
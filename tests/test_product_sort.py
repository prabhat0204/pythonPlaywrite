import asyncio
from playwright.async_api import async_playwright

async def login(page):
    await page.goto('https://example.com/login')
    await page.fill('input[name="username"]', 'your_username')
    await page.fill('input[name="password"]', 'your_password')
    await page.click('button[type="submit"]')
    await page.wait_for_navigation()

async def test_product_sort_liho():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        await login(page)
        
        await page.goto('https://example.com/products')
        
        # Ensure the sorting dropdown is present
        await page.wait_for_selector('select#sort')
        await page.select_option('select#sort', 'price_low_to_high')
        
        await page.wait_for_selector('.product-price')
        prices = await page.query_selector_all('.product-price')
        
        price_values = []
        for price in prices:
            price_text = await price.inner_text()
            price_values.append(float(price_text.replace('$', '').replace(',', '')))
        
        assert price_values == sorted(price_values), "Prices are not sorted correctly"
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(test_product_sort_liho())
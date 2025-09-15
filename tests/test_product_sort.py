package tests

import asyncio
from playwright.async_api import async_playwright

URL = "http://example.com/inventory"
hiloOption = "HILO"
lohiOption = "LOHI"

async def login(page):
    try:
        await page.fill('input[name="username"]', 'your_username')
        await page.fill('input[name="password"]', 'your_password')
        await page.click('button[type="submit"]')
    except Exception as e:
        print(f"Login error: {e}")

async def test_product_sort_hilo():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        try:
            await page.goto(URL)
            await login(page)
            await page.select_option('select#sort', hiloOption)
            await page.wait_for_timeout(1000)
            prices = await page.query_selector_all('.product-price')
            displayed_prices_hilo = [float(await price.inner_text()) for price in prices]
            sorted_prices_hilo = sorted(displayed_prices_hilo, reverse=True)
            if displayed_prices_hilo != sorted_prices_hilo:
                print("HILO sorting verification failed.")
            assert displayed_prices_hilo == sorted_prices_hilo
            
            await page.select_option('select#sort', lohiOption)
            await page.wait_for_timeout(1000)
            prices = await page.query_selector_all('.product-price')
            displayed_prices_lohi = [float(await price.inner_text()) for price in prices]
            sorted_prices_lohi = sorted(displayed_prices_lohi)
            if displayed_prices_lohi != sorted_prices_lohi:
                print("LOHI sorting verification failed.")
            assert displayed_prices_lohi == sorted_prices_lohi
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await browser.close()

if __name__ == "__main__":
    asyncio.run(test_product_sort_hilo())
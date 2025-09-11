import asyncio
import pytest
from playwright.async_api import async_playwright
from utils.login_page import LoginPage

@pytest.fixture(scope="function")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        yield context
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_product_sort_liho(browser_context):
    page = await browser_context.new_page()
    login_page = LoginPage(page)
    
    try:
        await login_page.login("username", "password")
        await page.goto("https://example.com/products")
        
        await page.select_option("select#sort", "high-to-low")
        await page.wait_for_selector(".product-price")
        
        product_prices = await page.query_selector_all(".product-price")
        
        prices = []
        for price in product_prices:
            price_text = await price.inner_text()
            prices.append(float(price_text.replace('$', '').replace(',', '')))
        
        assert prices == sorted(prices, reverse=True)
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        await page.close()
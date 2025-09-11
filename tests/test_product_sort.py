import asyncio
from playwright.async_api import async_playwright
import pytest

@pytest.mark.asyncio
async def test_product_sort_hilo():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto('https://example.com/products')

        # Select sorting option from dropdown (High to Low)
        await page.select_option('select#sort', 'price_desc')
        
        # Wait for products to load
        await page.wait_for_selector('.product-price', timeout=5000)

        # Retrieve product prices
        prices = await page.eval_on_selector_all('.product-price', 'elements => elements.map(el => parseFloat(el.textContent.replace("$", "")))')

        # Sort prices in descending order
        sorted_prices = sorted(prices, reverse=True)

        # Validate sorting order
        assert prices == sorted_prices, "Product prices are not sorted from high to low."
        assert len(prices) == len(sorted_prices), "Number of products does not match after sorting."

        await browser.close()

@pytest.mark.asyncio
async def test_product_sort_liho():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto('https://example.com/products')

        # Select sorting option from dropdown (Low to High)
        await page.select_option('select#sort', 'price_asc')
        
        # Wait for products to load
        await page.wait_for_selector('.product-price', timeout=5000)

        # Retrieve product prices
        prices = await page.eval_on_selector_all('.product-price', 'elements => elements.map(el => parseFloat(el.textContent.replace("$", "")))')

        # Sort prices in ascending order
        sorted_prices = sorted(prices)

        # Validate sorting order
        assert prices == sorted_prices, "Product prices are not sorted from low to high."
        assert len(prices) == len(sorted_prices), "Number of products does not match after sorting."

        await browser.close()
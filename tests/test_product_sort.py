from playwright.sync_api import sync_playwright
import pytest

@pytest.fixture(scope="function")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

async def test_product_sort_hilo(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    await page.fill("input[name='username']", "testuser")
    await page.fill("input[name='password']", "password")
    await page.click("button[type='submit']")
    await page.goto("https://example.com/products")
    
    await page.select_option("select#sort", "high-to-low")
    prices = await page.query_selector_all(".product-price")
    
    # Extract and validate prices
    extracted_prices = [float(await price.inner_text()) for price in prices]
    assert extracted_prices == sorted(extracted_prices, reverse=True)
    
    await page.close()

async def test_product_sort_liho(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    await page.fill("input[name='username']", "testuser")
    await page.fill("input[name='password']", "password")
    await page.click("button[type='submit']")
    await page.goto("https://example.com/products")
    
    await page.select_option("select#sort", "low-to-high")
    prices = await page.query_selector_all(".product-price")
    
    # Extract and validate prices
    extracted_prices = [float(await price.inner_text()) for price in prices]
    assert extracted_prices == sorted(extracted_prices)
    
    await page.close()
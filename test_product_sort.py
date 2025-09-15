from playwright.sync_api import sync_playwright
import pytest

def test_product_sort_hilo():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={'width': 1280, 'height': 800})
        page = context.new_page()
        
        # Navigate to the product page
        page.goto('https://example.com/products')
        
        # Perform login if necessary
        # page.fill('input[name="username"]', 'your_username')
        # page.fill('input[name="password"]', 'your_password')
        # page.click('button[type="submit"]')
        
        # Select 'High to Low' from the dropdown
        page.select_option('select#product_sort', 'hilo')
        
        # Retrieve product prices
        prices = page.query_selector_all('.product-price')
        price_values = [float(price.inner_text().replace('$', '').replace(',', '').strip()) for price in prices]
        
        # Sort prices in descending order
        sorted_prices = sorted(price_values, reverse=True)
        
        # Assert that the prices are sorted correctly
        assert price_values == sorted_prices, "Prices are not sorted in descending order"
        
        # Close the browser
        browser.close()
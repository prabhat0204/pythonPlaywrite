import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()

def test_add_to_cart(browser):
    context = browser.new_context()
    page = context.new_page()
    page.goto("http://example.com")  # Replace with the actual URL

    page.click("text='Add to Cart'")  # Adjust selector as necessary

    cart_text = page.inner_text("selector-for-cart")  # Replace with actual cart selector
    assert cart_text == "Cart (1)", f"Expected 'Cart (1)', but got '{cart_text}'"

    context.close()
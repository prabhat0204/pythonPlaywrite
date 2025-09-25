from playwright.sync_api import sync_playwright

def setup():
    global browser, page
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch()
    page = browser.new_page()
    page.goto("http://example.com")  # Replace with the actual URL

def test_add_to_cart():
    # Wait for the 'Add to Cart' button to be visible and then click it
    page.wait_for_selector("text='Add to Cart'")
    page.click("text='Add to Cart'")  # Use appropriate selector
    
    # Wait for the cart count to be updated
    page.wait_for_selector("#cart-count")  # Use appropriate selector
    cart_count = page.inner_text("#cart-count")  # Use appropriate selector
    assert cart_count == "1", "Cart count did not update correctly"

def teardown():
    page.close()
    browser.close()

if __name__ == "__main__":
    setup()
    try:
        test_add_to_cart()
    finally:
        teardown()
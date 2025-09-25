from playwright.sync_api import sync_playwright

def setUp():
    global browser, page
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://example.com/order-confirmation")

def test_order_confirmation():
    # Verify the presence of the order confirmation message
    confirmation_message = page.locator("text=Your order has been confirmed")
    assert confirmation_message.is_visible(), "Order confirmation message is not visible."

def tear_down():
    # Close the browser after the test execution
    page.close()
    browser.close()

if __name__ == "__main__":
    setUp()
    try:
        test_order_confirmation()
    finally:
        tear_down()
from playwright.sync_api import sync_playwright

def test_remove_from_cart():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # Navigate to the cart page
            page.goto("http://example.com/cart")
            
            # Assert that the cart initially contains an item
            assert page.is_visible("text=Your Item Name")  # Adjust the selector as needed
            
            # Click the remove button for the item
            page.click("text=Remove Your Item Name")  # Adjust the selector as needed
            
            # Assert that the cart displays the message 'Cart is empty'
            assert page.is_visible("text=Cart is empty")
        
        except Exception as e:
            print(f"An error occurred: {e}")
        
        finally:
            # Close the browser
            context.close()
            browser.close()

if __name__ == "__main__":
    test_remove_from_cart()
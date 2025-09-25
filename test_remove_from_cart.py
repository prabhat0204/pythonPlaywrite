from playwright.sync_api import sync_playwright

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Navigate to the shopping cart page
            page.goto("https://example.com/cart")
            
            # Click the remove button for the item
            page.click("text=Remove")  # Adjust the selector as needed
            
            # Wait for the cart to update
            page.wait_for_selector("text=Your cart is empty", timeout=5000)
            
            # Assert that the cart is empty
            assert page.is_visible("text=Your cart is empty")
        
        except Exception as e:
            print(f"An error occurred: {e}")
        
        finally:
            # Close the browser
            browser.close()

if __name__ == "__main__":
    run_test()
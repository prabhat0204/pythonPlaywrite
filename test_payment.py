from playwright.sync_api import sync_playwright

def run_payment_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to the payment page
            page.goto("https://example.com/payment")

            # Fill in payment details
            page.fill("input[name='cardNumber']", "4111111111111111")
            page.fill("input[name='expiryDate']", "12/25")
            page.fill("input[name='cvv']", "123")
            page.fill("input[name='cardHolderName']", "John Doe")

            # Submit the payment
            page.click("button[type='submit']")

            # Wait for the success message
            page.wait_for_selector("text=Payment Successful", timeout=5000)

            # Verify the success message
            success_message = page.locator("text=Payment Successful")
            assert success_message.is_visible(), "Payment was not successful"

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            # Close the browser context and browser
            context.close()
            browser.close()

if __name__ == "__main__":
    run_payment_test()
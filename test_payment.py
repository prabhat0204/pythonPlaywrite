from playwright.sync_api import sync_playwright

def test_payment():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to the checkout page
            page.goto("https://example.com/checkout")

            # Fill in payment details
            page.fill("input[name='cardNumber']", "4111111111111111")
            page.fill("input[name='expiryDate']", "12/23")
            page.fill("input[name='cvv']", "123")
            page.fill("input[name='cardholderName']", "John Doe")

            # Submit the payment
            page.click("button[type='submit']")

            # Verify the success message
            success_message = page.locator("text=Payment Successful")
            assert success_message.is_visible(), "Success message not visible"
            assert success_message.inner_text() == "Payment Successful", "Success message text does not match"

        except Exception as e:
            print(f"An error occurred: {e}")

        finally:
            # Clean up resources
            context.close()
            browser.close()

if __name__ == "__main__":
    test_payment()
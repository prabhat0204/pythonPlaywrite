from playwright.sync_api import sync_playwright

def test_confirmation_alert():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        context = browser.new_context()
        page = context.new_page()

        try:
            page.goto("http://example.com")  # Replace with the actual URL

            # Trigger the confirmation alert
            page.click("button#confirm")  # Replace with the actual selector that triggers the alert

            # Wait for the confirmation alert
            page.wait_for_function("() => window.confirm !== undefined")

            # Handle the confirmation alert
            alert_text = page.evaluate("() => window.confirm('Are you sure?')")  # Replace with actual alert text if needed
            print(f"Alert text: {alert_text}")

            # Accept the alert
            page.evaluate("() => window.confirm = () => true")

            # Alternatively, to dismiss the alert, use:
            # page.evaluate("() => window.confirm = () => false")

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            context.close()
            browser.close()

if __name__ == "__main__":
    test_confirmation_alert()
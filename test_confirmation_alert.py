from playwright.sync_api import sync_playwright

def test_confirmation_alert():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            page.goto("http://example.com")  # Replace with the actual URL
            page.click("button#confirm")  # Replace with the actual selector for the button that triggers the alert
            
            # Wait for the confirmation alert to appear
            dialog = page.wait_for_event("dialog")
            print(dialog.message())  # Print the alert text
            
            # Accept the alert
            dialog.accept()
            
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            context.close()
            browser.close()

test_confirmation_alert()
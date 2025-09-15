from playwright.sync_api import sync_playwright

def test_handle_simple_alert():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            page.goto("http://example.com")  # Replace with the actual URL that triggers the alert
            
            # Set up the dialog handler before triggering the alert
            page.on("dialog", lambda dialog: dialog.accept())
            
            # Trigger the alert (this will depend on the actual implementation)
            page.click("button#trigger-alert")  # Replace with the actual selector
            
            # Wait for a short period to ensure the alert has time to appear
            page.wait_for_timeout(1000)  # Adjust timeout as necessary
            
            # Optionally, you can verify if the alert was handled correctly
            # For example, check if a certain element is visible after the alert
            assert page.is_visible("div#alert-handled")  # Replace with the actual selector
            
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            context.close()
            browser.close()

test_handle_simple_alert()
from playwright.sync_api import sync_playwright

def test_handle_simple_alert():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            page.goto("http://example.com")  # Replace with the actual URL that triggers the alert
            
            # Ensure the page is fully loaded
            page.wait_for_load_state("load")
            
            # Set up an event listener for the alert
            page.on("dialog", lambda dialog: dialog.accept())
            
            # Trigger the alert (replace with the actual action that triggers the alert)
            page.click("button#trigger-alert")  # Replace with the actual selector
            
            # Optionally, wait for a moment to ensure the alert is handled
            page.wait_for_timeout(1000)
            
            # Verify that the alert was handled (if applicable)
            # This could be a check for a change in the page or a message
            if page.locator("div#alert-handled").is_visible():
                print("Alert was handled successfully.")
            else:
                print("Alert handling verification failed.")
            
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            context.close()
            browser.close()

if __name__ == "__main__":
    test_handle_simple_alert()
from playwright.sync_api import sync_playwright

def test_confirmation_alert():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            page.goto("http://example.com")  # Replace with the actual URL
            page.click("button#confirm")  # Replace with the actual selector for the button that triggers the alert
            
            # Handle the confirmation alert
            with page.expect_popup() as popup_info:
                page.click("button#confirm")  # Trigger the confirmation alert
            popup = popup_info.value
            
            # Accept the confirmation alert
            popup.accept()
            
            # Verify the expected outcome after accepting the alert
            assert page.locator("div#result").inner_text() == "Confirmed"  # Replace with the actual expected outcome
            
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            browser.close()

if __name__ == "__main__":
    test_confirmation_alert()
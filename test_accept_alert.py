from playwright.sync_api import sync_playwright

def test_accept_alert(url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            page.goto(url)
            page.on("dialog", lambda dialog: dialog.accept())
            page.click("button#alertButton")  # Replace with the actual selector for the button that triggers the alert
            
            # Wait for the alert to appear
            page.wait_for_timeout(2000)  # Simulate a wait time
            
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            context.close()
            browser.close()

if __name__ == "__main__":
    test_accept_alert("http://example.com")  # Replace with the actual URL as needed
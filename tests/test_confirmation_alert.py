from playwright.sync_api import sync_playwright

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Launch Edge browser
        context = browser.new_context()
        page = context.new_page()
        
        try:
            page.goto("http://example.com")  # Replace with the actual URL
            page.click("button#confirm")  # Replace with the actual selector for the button that triggers the alert
            
            # Wait for the confirmation alert
            page.wait_for_timeout(1000)  # Adjust timeout as necessary
            
            # Handle the confirmation alert
            alert_text = page.evaluate("() => window.confirm('Are you sure?')")  # Replace with actual alert text if needed
            print(alert_text)  # Print alert text
            
            # Accept the alert
            page.evaluate("() => window.confirm = () => true")
            
            # Additional assertions can be added here
            
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            context.close()
            browser.close()

if __name__ == "__main__":
    run_test()
from playwright.sync_api import sync_playwright

def test_prompt_alert():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Launching Edge browser
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to the URL
            page.goto("http://example.com")  # Replace with the actual URL

            # Handling simple alert
            page.click("button#simple-alert")  # Replace with the actual selector
            alert = page.wait_for_event("dialog")
            assert alert.message == "This is a simple alert"
            alert.accept()

            # Handling confirmation alert
            page.click("button#confirm-alert")  # Replace with the actual selector
            confirm = page.wait_for_event("dialog")
            assert confirm.message == "Are you sure?"
            confirm.accept()  # or confirm.dismiss() based on the test case

            # Handling prompt alert
            page.click("button#prompt-alert")  # Replace with the actual selector
            prompt = page.wait_for_event("dialog")
            assert prompt.message == "Please enter your name:"
            prompt.accept("John Doe")  # Replace with the desired input

            # Additional assertions can be added here

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            # Cleanup
            context.close()
            browser.close()

if __name__ == "__main__":
    test_prompt_alert()
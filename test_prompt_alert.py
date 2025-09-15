from playwright.sync_api import sync_playwright

def test_prompt_alert():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            page.goto("http://example.com")  # Replace with the actual URL

            # Handling simple alert
            page.click("button#simple-alert")  # Replace with the actual selector
            page.wait_for_event("dialog")
            alert = page.wait_for_event("dialog")
            print(alert.message)  # Log alert message
            alert.accept()  # Accept the alert

            # Handling confirmation alert
            page.click("button#confirmation-alert")  # Replace with the actual selector
            page.wait_for_event("dialog")
            confirm = page.wait_for_event("dialog")
            print(confirm.message)  # Log confirmation message
            confirm.accept()  # Accept the confirmation

            # Handling prompt alert
            page.click("button#prompt-alert")  # Replace with the actual selector
            page.wait_for_event("dialog")
            prompt = page.wait_for_event("dialog")
            print(prompt.message)  # Log prompt message
            prompt.accept("Test input")  # Provide input and accept

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            context.close()
            browser.close()

test_prompt_alert()
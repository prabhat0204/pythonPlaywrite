from playwright.sync_api import sync_playwright

def run_alert_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()  # Launching Chromium browser
        context = browser.new_context()
        page = context.new_page()

        try:
            page.goto("http://example.com/alert")  # Replace with the actual URL that triggers alerts

            # Handling simple alert
            page.on("dialog", lambda dialog: dialog.accept())  # Accept the alert
            page.click("button#simple-alert")  # Replace with the actual selector for the simple alert button

            # Handling confirmation alert
            confirmation_text = ""
            def handle_confirmation(dialog):
                nonlocal confirmation_text
                confirmation_text = dialog.message
                dialog.accept()  # Accept the confirmation
            page.on("dialog", handle_confirmation)
            page.click("button#confirmation-alert")  # Replace with the actual selector for the confirmation alert button
            print(f"Confirmation alert text: {confirmation_text}")

            # Handling prompt alert
            def handle_prompt(dialog):
                dialog.accept("Test input")  # Send input to the prompt
            page.on("dialog", handle_prompt)
            page.click("button#prompt-alert")  # Replace with the actual selector for the prompt alert button

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            context.close()  # Ensure context is closed
            browser.close()  # Ensure browser is closed

if __name__ == "__main__":
    run_alert_tests()
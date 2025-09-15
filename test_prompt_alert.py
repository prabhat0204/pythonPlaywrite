from playwright.sync_api import sync_playwright

def test_prompt_alert():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        def handle_dialog(dialog):
            if dialog.type == "alert":
                dialog.accept()
            elif dialog.type == "confirm":
                dialog.accept()
            elif dialog.type == "prompt":
                dialog.accept("Test input")

        page.on("dialog", handle_dialog)

        try:
            page.goto("http://example.com/alert")  # Replace with the actual URL that triggers alerts

            # Handling simple alert
            page.click("button#simple-alert")  # Replace with the actual selector for the simple alert button
            page.wait_for_timeout(1000)  # Wait for the alert to appear

            # Handling confirmation alert
            page.click("button#confirm-alert")  # Replace with the actual selector for the confirmation alert button
            page.wait_for_timeout(1000)  # Wait for the confirmation alert to appear

            # Handling prompt alert
            page.click("button#prompt-alert")  # Replace with the actual selector for the prompt alert button
            page.wait_for_timeout(1000)  # Wait for the prompt alert to appear

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            context.close()
            browser.close()

test_prompt_alert()
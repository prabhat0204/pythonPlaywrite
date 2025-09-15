from playwright.sync_api import sync_playwright

def run_alert_management_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Test: Accepting an alert
            page.goto("http://example.com/alert")
            page.click("button#trigger-alert")
            page.wait_for_timeout(1000)  # Wait for alert to appear
            page.on("dialog", lambda dialog: dialog.accept())
            print("Alert accepted.")

            # Test: Dismissing an alert
            page.goto("http://example.com/confirm")
            page.click("button#trigger-confirm")
            page.wait_for_timeout(1000)  # Wait for confirm dialog to appear
            page.on("dialog", lambda dialog: dialog.dismiss())
            print("Alert dismissed.")

            # Test: Retrieving alert text
            page.goto("http://example.com/prompt")
            page.click("button#trigger-prompt")
            page.wait_for_timeout(1000)  # Wait for prompt dialog to appear
            page.on("dialog", lambda dialog: print("Prompt text:", dialog.message()))
            print("Prompt text retrieved.")

            # Test: Sending input to a prompt
            page.goto("http://example.com/prompt")
            page.click("button#trigger-prompt")
            page.wait_for_timeout(1000)  # Wait for prompt dialog to appear
            page.on("dialog", lambda dialog: dialog.accept("Test input"))
            print("Input sent to prompt.")

        except Exception as e:
            print(f"An error occurred: {e}")

        finally:
            context.close()
            browser.close()

if __name__ == "__main__":
    run_alert_management_tests()
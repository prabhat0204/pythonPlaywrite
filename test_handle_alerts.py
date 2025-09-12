from playwright.sync_api import sync_playwright

def run_tests():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Test handling of a simple alert
            page.goto("http://example.com/alert")
            page.on("dialog", lambda dialog: dialog.accept())
            page.click("button#simple-alert")
            page.wait_for_selector("text=Alert was handled")
            assert page.locator("text=Alert was handled").is_visible(), "Simple alert was not handled correctly."

            # Test handling of a confirmation alert
            page.goto("http://example.com/confirm")
            page.on("dialog", lambda dialog: dialog.accept())
            page.click("button#confirm-alert")
            page.wait_for_selector("text=Confirm was accepted")
            assert page.locator("text=Confirm was accepted").is_visible(), "Confirmation alert was not accepted correctly."

            # Test handling of a prompt alert
            page.goto("http://example.com/prompt")
            page.on("dialog", lambda dialog: dialog.accept("Test input"))
            page.click("button#prompt-alert")
            page.wait_for_selector("text=Prompt was accepted with input: Test input")
            assert page.locator("text=Prompt was accepted with input: Test input").is_visible(), "Prompt alert was not handled correctly."

            # Test handling of a confirmation alert with cancel
            page.goto("http://example.com/confirm")
            page.on("dialog", lambda dialog: dialog.dismiss())
            page.click("button#confirm-alert")
            page.wait_for_selector("text=Confirm was dismissed")
            assert page.locator("text=Confirm was dismissed").is_visible(), "Confirmation alert was not dismissed correctly."

        finally:
            context.close()
            browser.close()

if __name__ == "__main__":
    run_tests()
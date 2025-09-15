from playwright.sync_api import sync_playwright

def test_handle_prompt_alert():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            page.goto("http://example.com")  # Replace with the actual URL

            def handle_dialog(dialog):
                assert dialog.type == "prompt"
                dialog.accept("Test input")  # Provide input to the prompt

            page.on("dialog", handle_dialog)

            # Trigger the prompt alert
            page.click("button#trigger-prompt")  # Replace with the actual selector

            # Add a wait to ensure the prompt is handled
            page.wait_for_timeout(1000)  # Adjust timeout as necessary

            # Validate the outcome after handling the prompt
            assert page.locator("selector-for-result").inner_text() == "Expected Result"  # Replace with actual validation

        except AssertionError as ae:
            print(f"Assertion error occurred: {ae}")
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            context.close()
            browser.close()

if __name__ == "__main__":
    test_handle_prompt_alert()
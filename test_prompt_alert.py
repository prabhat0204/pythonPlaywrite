from playwright.sync_api import sync_playwright
import pytest

def test_prompt_alert():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Navigate to the URL
        page.goto("http://example.com")  # Replace with the actual URL

        # Function to handle the prompt alert
        def handle_prompt(prompt):
            return "User input"  # Replace with the desired input for the prompt

        # Set up the event listener for the prompt
        page.on("dialog", lambda dialog: dialog.accept(handle_prompt(dialog.message)))

        # Trigger the prompt alert
        page.evaluate("() => { setTimeout(() => { prompt('Please enter something:'); }, 1000); }")

        # Wait for a while to ensure the prompt is handled
        page.wait_for_timeout(2000)

        # Add assertions or further interactions as needed
        # Example: assert page.locator("selector").text_content() == "Expected Text"

        # Cleanup
        context.close()
        browser.close()

if __name__ == "__main__":
    pytest.main()
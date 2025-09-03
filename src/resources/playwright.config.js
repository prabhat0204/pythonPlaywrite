from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    # Navigate to a URL
    page.goto("https://example.com", timeout=30000)

    # Wait for an element and interact with it
    page.locator("#some-element").wait_for(state="visible", timeout=30000)
    page.locator("#some-element").click()

    # Assert an element's text
    assert page.locator("#some-element").inner_text() == "Expected Text"

    # Close the context and browser
    context.close()
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
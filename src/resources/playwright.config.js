from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    # Example of navigating to a URL
    page.goto("https://example.com")

    # Example of waiting for an element and interacting with it
    page.wait_for_selector("#some-element")
    page.click("#some-element")

    # Example of asserting an element's text
    assert page.locator("#some-element").inner_text() == "Expected Text"

    # Close the context and browser
    context.close()
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
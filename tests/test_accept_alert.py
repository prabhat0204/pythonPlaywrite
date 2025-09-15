from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch()  # Launching Edge browser
    context = browser.new_context()
    page = context.new_page()

    try:
        page.goto("http://example.com")  # Replace with the actual URL

        # Handling simple alert
        def handle_simple_alert(dialog):
            print(f"Simple Alert: {dialog.message}")
            dialog.accept()

        page.on("dialog", handle_simple_alert)
        page.evaluate("() => alert('This is a simple alert');")

        # Handling confirmation alert
        def handle_confirmation_alert(dialog):
            print(f"Confirmation Alert: {dialog.message}")
            dialog.accept()  # or dialog.dismiss() to cancel

        page.on("dialog", handle_confirmation_alert)
        page.evaluate("() => confirm('This is a confirmation alert');")

        # Handling prompt alert
        def handle_prompt_alert(dialog):
            print(f"Prompt Alert: {dialog.message}")
            dialog.accept("Response from prompt")  # Provide response

        page.on("dialog", handle_prompt_alert)
        page.evaluate("() => prompt('This is a prompt alert', 'default value');")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        context.close()
        browser.close()

with sync_playwright() as playwright:
    run(playwright)
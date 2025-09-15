from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()

    try:
        page.goto("http://example.com/alert")  # Replace with the actual URL that triggers alerts

        # Handle simple alert
        page.click("button#simple-alert")  # Replace with the actual selector for the simple alert button
        page.on("dialog", lambda dialog: dialog.accept())  # Accept the alert
        print("Simple alert accepted.")

        # Handle confirmation alert
        page.click("button#confirmation-alert")  # Replace with the actual selector for the confirmation alert button
        page.on("dialog", lambda dialog: print(f"Confirmation alert text: {dialog.message}") or dialog.dismiss())  # Log text and dismiss
        print("Confirmation alert dismissed.")

        # Handle prompt alert
        page.click("button#prompt-alert")  # Replace with the actual selector for the prompt alert button
        page.on("dialog", lambda dialog: dialog.accept("John Doe"))  # Send input to the prompt alert
        print("Prompt alert input sent.")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        context.close()
        browser.close()

with sync_playwright() as playwright:
    run(playwright)
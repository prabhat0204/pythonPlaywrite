from playwright.sync_api import sync_playwright
import pytest

def test_accept_alert():
    with sync_playwright() as p:
        browser = p.chromium.launch()  # Launching Chromium, change to p.edge.launch() for Edge
        context = browser.new_context()
        page = context.new_page()

        # Navigate to the URL that triggers alerts
        page.goto("URL_THAT_TRIGGERS_ALERTS")

        # Set up dialog event listeners
        page.on("dialog", lambda dialog: dialog.accept() if dialog.type == "alert" else dialog.dismiss() if dialog.type == "confirm" else dialog.accept("input text"))

        try:
            # Trigger the alert
            page.click("SELECTOR_FOR_ALERT_TRIGGER")  # Replace with the actual selector
        except Exception as e:
            print(f"Error occurred: {e}")

        # Close the browser
        context.close()
        browser.close()
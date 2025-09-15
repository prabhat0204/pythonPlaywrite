from playwright.sync_api import sync_playwright

def run_alerts_management_tests():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            test_accept_alert(page)
            test_dismiss_alert(page)
            test_get_alert_text(page)
            test_send_input_to_prompt(page)
        finally:
            page.close()
            context.close()
            browser.close()

def test_accept_alert(page):
    try:
        page.goto("http://example.com/alert")
        page.click("button#alertButton")
        page.wait_for_timeout(1000)  # Wait for alert to appear
        page.on("dialog", lambda dialog: dialog.accept())
    except Exception as e:
        print(f"Error accepting alert: {e}")

def test_dismiss_alert(page):
    try:
        page.goto("http://example.com/confirm")
        page.click("button#confirmButton")
        page.wait_for_timeout(1000)  # Wait for confirm dialog to appear
        page.on("dialog", lambda dialog: dialog.dismiss())
    except Exception as e:
        print(f"Error dismissing alert: {e}")

def test_get_alert_text(page):
    try:
        page.goto("http://example.com/alert")
        page.click("button#alertButton")
        page.wait_for_timeout(1000)  # Wait for alert to appear
        alert_text = []

        def handle_dialog(dialog):
            alert_text.append(dialog.message())
            dialog.accept()

        page.on("dialog", handle_dialog)
        page.wait_for_timeout(1000)  # Wait for dialog to be handled
        print(f"Alert text: {''.join(alert_text)}")
    except Exception as e:
        print(f"Error retrieving alert text: {e}")

def test_send_input_to_prompt(page):
    try:
        page.goto("http://example.com/prompt")
        page.click("button#promptButton")
        page.wait_for_timeout(1000)  # Wait for prompt dialog to appear

        def handle_dialog(dialog):
            dialog.accept("Test input")

        page.on("dialog", handle_dialog)
        page.wait_for_timeout(1000)  # Wait for dialog to be handled
    except Exception as e:
        print(f"Error sending input to prompt: {e}")

if __name__ == "__main__":
    run_alerts_management_tests()
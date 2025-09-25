from playwright.sync_api import sync_playwright
import pytest

def set_up():
    global browser, page
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch()
    page = browser.new_page()
    page.goto("https://example.com/order-confirmation")
    page.wait_for_load_state("networkidle")

def test_order_confirmation():
    # Assert the presence of the order confirmation message
    confirmation_message = page.locator("text=Your order has been confirmed")
    page.wait_for_selector("text=Your order has been confirmed")
    assert confirmation_message.is_visible()

    # Example of handling an alert
    page.on("dialog", lambda dialog: dialog.accept())

    # Example of interacting with a dropdown
    page.select_option("select#dropdown", "option_value")

    # Example of user actions
    page.click("button#submit")
    page.fill("input#name", "Test User")
    page.hover("div#hoverable")

def tear_down():
    page.close()
    browser.close()

if __name__ == "__main__":
    set_up()
    try:
        test_order_confirmation()
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        tear_down()
from playwright.sync_api import sync_playwright

def custom_wait_for_selector(page, selector, timeout=5000):
    page.wait_for_selector(selector, timeout=timeout)

def test_alert_handling(page):
    page.goto("http://example.com/alert")
    page.click("button#trigger-alert")
    page.on("dialog", lambda dialog: dialog.accept())
    # Add assertions or further actions after alert handling

def test_dropdown_selection(page):
    page.goto("http://example.com/dropdown")
    page.select_option("select#dropdown", "option_value")
    # Add assertions or further actions after dropdown selection

def test_explicit_waits(page):
    page.goto("http://example.com/explicit-wait")
    custom_wait_for_selector(page, "div#expected-element", timeout=5000)
    # Add assertions or further actions after waiting for the element

def test_multiple_tabs(page):
    page.goto("http://example.com")
    page.click("a#open-new-tab")
    new_page = page.context.pages[-1]
    new_page.bring_to_front()
    # Add assertions or further actions in the new tab

def test_user_actions(page):
    page.goto("http://example.com/user-actions")
    page.click("button#submit")
    page.fill("input#username", "testuser")
    page.keyboard.press("Enter")
    # Add assertions or further actions after user actions

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        test_alert_handling(page)
        test_dropdown_selection(page)
        test_explicit_waits(page)
        test_multiple_tabs(page)
        test_user_actions(page)
        browser.close()

if __name__ == "__main__":
    run_tests()
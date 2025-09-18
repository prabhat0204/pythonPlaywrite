from playwright.sync_api import sync_playwright

def wait_for_element(page, selector, timeout=5000):
    page.wait_for_selector(selector, timeout=timeout)

def wait_for_alert(page, timeout=5000):
    dialog = page.wait_for_event('dialog', timeout=timeout)
    return dialog.message

def wait_for_dropdown(page, selector, value, timeout=5000):
    wait_for_element(page, selector, timeout)
    page.select_option(selector, value)

def test_case_1(page):
    page.goto("https://example.com")
    wait_for_element(page, "css=selector")
    page.click("css=button")
    alert_text = wait_for_alert(page)
    print(f"Alert text: {alert_text}")

def test_case_2(page):
    page.goto("https://example.com")
    wait_for_dropdown(page, "select#dropdown", "value")
    page.click("css=submit-button")

def test_case_3(page):
    page.goto("https://example.com")
    page.click("css=button-open-new-tab")
    new_page = page.context.new_page()
    new_page.bring_to_front()
    wait_for_element(new_page, "css=selector-in-new-tab")
    new_page.close()

def test_case_4(page):
    page.goto("https://example.com")
    page.hover("css=hover-element")
    page.drag_and_drop("css=source", "css=target")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        try:
            test_case_1(page)
            test_case_2(page)
            test_case_3(page)
            test_case_4(page)
        finally:
            browser.close()
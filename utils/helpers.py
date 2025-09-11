from playwright.sync_api import sync_playwright, Page

def wait_for_element_to_be_visible(page: Page, selector: str):
    page.wait_for_selector(selector, state='visible')

def login(page: Page, username: str, password: str):
    page.fill("#username", username)
    page.fill("#password", password)
    page.click("#login-button")

def test_login_flow(page: Page):
    page.goto("https://example.com/login")
    login(page, "test_user", "test_password")
    wait_for_element_to_be_visible(page, "#welcome-message")
    assert page.is_visible("#welcome-message")

def test_alert_handling(page: Page):
    page.goto("https://example.com/alert")
    page.on("dialog", lambda dialog: dialog.accept())
    page.click("#trigger-alert")
    # Additional assertions can be added here

def test_dropdown_selection(page: Page):
    page.goto("https://example.com/dropdown")
    page.select_option("#dropdown", "option_value")
    assert page.locator("#selected-option").inner_text() == "Expected Option"

def test_multiple_tabs(page: Page):
    page.goto("https://example.com")
    new_page = page.context.new_page()
    new_page.goto("https://example.com/another-page")
    assert new_page.title() == "Another Page Title"
    new_page.close()

def test_user_actions(page: Page):
    page.goto("https://example.com/actions")
    page.hover("#hover-element")
    page.click("#click-element")
    page.fill("#input-field", "Some text")
    page.keyboard.press("Enter")
    assert page.is_visible("#result-message")

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        test_login_flow(page)
        test_alert_handling(page)
        test_dropdown_selection(page)
        test_multiple_tabs(page)
        test_user_actions(page)

        context.close()
        browser.close()

if __name__ == "__main__":
    run_tests()
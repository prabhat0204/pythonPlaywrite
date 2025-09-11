from playwright.sync_api import Page

def login(page: Page, username: str, password: str):
    page.fill("input[name='username']", username)
    page.fill("input[name='password']", password)
    page.click("button[type='submit']")

def log_error(exception: Exception):
    print(f"Error occurred: {exception}")

def wait_for_element(page: Page, selector: str, timeout: int = 30000):
    page.wait_for_selector(selector, timeout=timeout)

def handle_alert(page: Page):
    page.on("dialog", lambda dialog: dialog.accept())

def select_dropdown_option(page: Page, selector: str, option_value: str):
    page.select_option(selector, option_value)

def navigate_to_page(page: Page, url: str):
    page.goto(url)

def assert_element_visible(page: Page, selector: str):
    assert page.is_visible(selector), f"Element {selector} is not visible"

def setup_browser():
    from playwright.sync_api import sync_playwright
    p = sync_playwright().start()
    browser = p.chromium.launch()
    return browser, p

def teardown_browser(browser, p):
    browser.close()
    p.stop()
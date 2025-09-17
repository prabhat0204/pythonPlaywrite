from playwright.sync_api import sync_playwright

def setup_module(module):
    global browser, context, page
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()

def teardown_module(module):
    context.close()
    browser.close()
    playwright.stop()

def test_login_valid_credentials():
    page.goto("https://example.com/login")
    page.fill("input[name='username']", "valid_user")
    page.fill("input[name='password']", "valid_password")
    page.click("button[type='submit']")
    assert page.url == "https://example.com/dashboard"

def test_alert_handling():
    page.goto("https://example.com/alert")
    page.click("button#trigger-alert")
    page.on("dialog", lambda dialog: dialog.accept())

def test_select_dropdown():
    page.goto("https://example.com/form")
    page.select_option("select#dropdown", "option_value")

def test_explicit_wait():
    page.goto("https://example.com")
    page.wait_for_selector("input[name='username']")
    page.fill("input[name='username']", "user")

def test_implicit_wait():
    page.goto("https://example.com")
    page.wait_for_selector("input[name='username']", timeout=5000)
    page.fill("input[name='username']", "user")

def test_multiple_tabs():
    page.goto("https://example.com")
    page.click("a[target='_blank']")
    new_page = context.pages[-1]
    new_page.wait_for_load_state("load")
    assert new_page.url == "https://example.com/new_tab"

def test_user_actions():
    page.goto("https://example.com")
    page.hover("button#hover-button")
    page.drag_and_drop("div#source", "div#target")

def test_xpath_locator():
    page.goto("https://example.com")
    page.click("//button[text()='Submit']")
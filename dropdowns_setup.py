from playwright.sync_api import sync_playwright

def setup():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    return playwright, browser, context, page

def teardown(playwright, browser, context):
    context.close()
    browser.close()
    playwright.stop()

def login(page):
    page.goto("http://example.com/login")
    page.fill("input#username", "your_username")
    page.fill("input#password", "your_password")
    page.click("button#login")
    page.wait_for_navigation()

def test_sort_dropdown_menu():
    playwright, browser, context, page = setup()
    try:
        login(page)
        page.goto("http://example.com")
        page.select_option("select#sort", "name")
        page.wait_for_timeout(1000)  # Wait for the dropdown to sort
        assert page.locator("selector-for-sorted-items").is_visible()
    finally:
        teardown(playwright, browser, context)

def test_multiple_selection():
    playwright, browser, context, page = setup()
    try:
        login(page)
        page.goto("http://example.com")
        page.select_option("select#multi-select", ["option1", "option2"])
        page.wait_for_timeout(1000)  # Wait for the selection to process
        assert page.locator("selector-for-selected-options").count() == 2
    finally:
        teardown(playwright, browser, context)

def test_product_sort_high_to_low():
    playwright, browser, context, page = setup()
    try:
        login(page)
        page.goto("http://example.com")
        page.select_option("select#sort", "price-desc")
        page.wait_for_timeout(1000)  # Wait for the sorting to complete
        assert page.locator("selector-for-high-to-low").is_visible()
    finally:
        teardown(playwright, browser, context)

def test_product_sort_low_to_high():
    playwright, browser, context, page = setup()
    try:
        login(page)
        page.goto("http://example.com")
        page.select_option("select#sort", "price-asc")
        page.wait_for_timeout(1000)  # Wait for the sorting to complete
        assert page.locator("selector-for-low-to-high").is_visible()
    finally:
        teardown(playwright, browser, context)

if __name__ == "__main__":
    test_sort_dropdown_menu()
    test_multiple_selection()
    test_product_sort_high_to_low()
    test_product_sort_low_to_high()
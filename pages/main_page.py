from playwright.sync_api import sync_playwright, TimeoutError

class MainPage:
    def __init__(self, page):
        self.page = page
        self.alert_button = page.locator('button#alert')
        self.dropdown = page.locator('select#dropdown')
        self.input_field = page.locator('input#inputField')
        self.new_tab_button = page.locator('button#newTab')
        self.mouse_hover_element = page.locator('div#hoverElement')
        self.assertion_element = page.locator('div#assertionElement')

    def click_alert_button(self):
        try:
            self.alert_button.click(timeout=5000)
            self.page.wait_for_timeout(1000)  # Wait for alert to be visible
        except TimeoutError:
            print("Alert button click timed out.")

    def select_dropdown_option(self, option_value):
        try:
            self.dropdown.select_option(option_value, timeout=5000)
        except TimeoutError:
            print("Dropdown selection timed out.")

    def fill_input_field(self, text):
        try:
            self.input_field.fill(text, timeout=5000)
        except TimeoutError:
            print("Filling input field timed out.")

    def open_new_tab(self):
        try:
            self.new_tab_button.click(timeout=5000)
            self.page.wait_for_timeout(1000)  # Wait for new tab to open
        except TimeoutError:
            print("Opening new tab timed out.")

    def hover_over_element(self):
        try:
            self.mouse_hover_element.hover(timeout=5000)
        except TimeoutError:
            print("Hovering over element timed out.")

    def assert_element_visible(self):
        assert self.assertion_element.is_visible(timeout=5000), "Assertion element is not visible"

def run(playwright):
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()
    
    main_page = MainPage(page)
    
    try:
        page.goto('https://example.com', wait_until='load')
        main_page.click_alert_button()
        main_page.select_dropdown_option('option1')
        main_page.fill_input_field('Sample text')
        main_page.open_new_tab()
        main_page.hover_over_element()
        main_page.assert_element_visible()
    finally:
        context.close()
        browser.close()

with sync_playwright() as playwright:
    run(playwright)
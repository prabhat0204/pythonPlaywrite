from playwright.sync_api import Page, Browser, BrowserType, Dialog

class TestPage:
    def __init__(self, page: Page):
        self.page = page

    def navigate_to_page(self, url: str):
        self.page.goto(url)

    def click_button(self, selector: str):
        self.wait_for_element(selector)
        self.page.click(selector)

    def fill_form(self, selector: str, value: str):
        self.wait_for_element(selector)
        self.page.fill(selector, value)

    def handle_alert(self):
        self.page.on("dialog", lambda dialog: dialog.accept())

    def select_dropdown(self, selector: str, value: str):
        self.wait_for_element(selector)
        self.page.select_option(selector, value)

    def wait_for_element(self, selector: str):
        self.page.wait_for_selector(selector)

    def drag_and_drop(self, source_selector: str, target_selector: str):
        source = self.page.locator(source_selector)
        target = self.page.locator(target_selector)
        source.drag_to(target)

    def hover_element(self, selector: str):
        self.wait_for_element(selector)
        self.page.hover(selector)

    def open_new_tab(self, url: str):
        new_page = self.page.context.new_page()
        new_page.goto(url)

    def assert_element_visible(self, selector: str):
        if not self.page.is_visible(selector):
            raise Exception(f"Element {selector} is not visible")

    def close_browser(self, browser: Browser):
        browser.close()
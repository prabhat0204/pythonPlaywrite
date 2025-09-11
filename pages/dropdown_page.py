from playwright.sync_api import Page, expect

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page

    def login(self, username: str, password: str):
        self.page.fill("#username", username)
        self.page.fill("#password", password)
        self.page.click("#login-button")

    def select_option(self, dropdown_selector: str, option_value: str):
        self.page.select_option(dropdown_selector, option_value)

    def get_selected_value(self, dropdown_selector: str):
        return self.page.locator(dropdown_selector).input_value()

    def check_multiple_selection(self, checkbox_selector: str):
        self.page.check(checkbox_selector)

    def handle_alert(self):
        self.page.on("dialog", lambda dialog: dialog.accept())

    def switch_to_new_window(self):
        with self.page.context.new_page() as new_page:
            return new_page

def test_single_dropdown_selection(page: Page):
    dropdown_page = DropdownPage(page)
    dropdown_page.login("user", "pass")
    dropdown_page.select_option("#single-select", "option1")
    selected_value = dropdown_page.get_selected_value("#single-select")
    expect(selected_value).to_equal("option1")

def test_multiple_dropdown_selection(page: Page):
    dropdown_page = DropdownPage(page)
    dropdown_page.login("user", "pass")
    dropdown_page.check_multiple_selection("#multi-select option1")
    dropdown_page.check_multiple_selection("#multi-select option2")
    selected_values = dropdown_page.get_selected_value("#multi-select")
    expect(selected_values).to_contain("option1")
    expect(selected_values).to_contain("option2")
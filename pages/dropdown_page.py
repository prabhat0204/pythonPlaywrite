from playwright.sync_api import Page

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page
        self.dropdown_selector = 'select#dropdown'  # Update with the actual selector

    def select_option_z_to_a(self):
        self.page.select_option(self.dropdown_selector, 'Z to A')

    def get_selected_value(self):
        selected_option = self.page.query_selector(f'{self.dropdown_selector} option:checked')
        return selected_option.inner_text() if selected_option else None
from playwright.sync_api import Page

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page

    def select_option(self, dropdown_selector: str, option_value: str):
        self.page.select_option(dropdown_selector, option_value)

    def get_selected_value(self, dropdown_selector: str) -> str:
        selected_option = self.page.query_selector(f"{dropdown_selector} option:checked")
        return selected_option.get_attribute("value") if selected_option else None
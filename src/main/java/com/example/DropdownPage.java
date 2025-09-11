from playwright.sync_api import Page

class DropdownHandler:
    def __init__(self, page: Page):
        self.page = page

    def wait_for_dropdown(self, locator: str):
        self.page.wait_for_selector(locator, state='visible')

    def select_option(self, locator: str, option_value: str):
        self.wait_for_dropdown(locator)
        self.page.select_option(locator, option_value)

    def verify_selected_option(self, locator: str, expected_value: str):
        selected_value = self.page.locator(locator).input_value()
        assert selected_value == expected_value, f"Expected {expected_value}, but got {selected_value}"

    def select_multiple_options(self, locator: str, option_values: list):
        self.wait_for_dropdown(locator)
        self.page.select_option(locator, option_values)

    def verify_multiple_selected_options(self, locator: str, expected_values: list):
        selected_values = self.page.locator(locator).all_inner_texts()
        assert set(selected_values) == set(expected_values), f"Expected {expected_values}, but got {selected_values}"

    def is_dropdown_enabled(self, locator: str) -> bool:
        return self.page.locator(locator).is_enabled()

    def is_dropdown_visible(self, locator: str) -> bool:
        return self.page.locator(locator).is_visible()
from playwright.sync_api import Page, Locator

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page
        self.dropdown_locator = page.locator('select#dropdown')  # Adjust the selector as needed

    def wait_for_dropdown(self):
        self.dropdown_locator.wait_for(state='visible')  # Waits for the dropdown to be visible

    def select_option(self, option_value: str):
        self.wait_for_dropdown()  # Ensure the dropdown is visible before interacting
        self.dropdown_locator.select_option(option_value)  # Select the option

    def get_selected_value(self) -> str:
        selected_option = self.dropdown_locator.locator('option:checked')  # Get the selected option
        return selected_option.inner_text()  # Retrieves the text of the currently selected option

# Example usage:
# from playwright.sync_api import sync_playwright

# with sync_playwright() as p:
#     browser = p.chromium.launch()
#     page = browser.new_page()
#     dropdown_page = DropdownPage(page)
#     page.goto('http://example.com')  # Replace with the actual URL
#     dropdown_page.select_option('option_value')  # Replace with the actual option value
#     selected_value = dropdown_page.get_selected_value()
#     print(selected_value)
#     browser.close()
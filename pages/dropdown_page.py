from playwright.sync_api import Page, sync_playwright
from typing import List

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page

    def select_option(self, selector: str, option_value: str) -> None:
        self.page.locator(selector).select_option(option_value)

    def get_selected_value(self, selector: str) -> str:
        return self.page.locator(selector).input_value()

    def select_multiple_options(self, selector: str, option_values: List[str]) -> None:
        for value in option_values:
            self.select_option(selector, value)

    def retrieve_product_prices(self, selector: str) -> List[str]:
        return self.page.evaluate("() => Array.from(document.querySelectorAll(arguments[0]), element => element.textContent)", selector)

    def handle_alert(self):
        self.page.on('dialog', lambda dialog: dialog.accept())

    def open_new_tab(self, url: str) -> Page:
        new_page = self.page.context.new_page()
        new_page.goto(url)
        return new_page

    def wait_for_element(self, selector: str):
        self.page.wait_for_selector(selector)

def run_playwright_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        dropdown_page = DropdownPage(page)
        page.goto('https://example.com')  # Replace with the actual URL
        dropdown_page.select_option('select#dropdown', 'Option 1')
        assert dropdown_page.get_selected_value('select#dropdown') == 'Option 1', "Selected value does not match expected."

        dropdown_page.handle_alert()
        new_tab = dropdown_page.open_new_tab('https://example.com/new')  # Replace with the actual URL
        dropdown_page.wait_for_element('h1')
        
        new_tab.close()  # Close the new tab after use
        context.close()
        browser.close()

if __name__ == "__main__":
    run_playwright_tests()
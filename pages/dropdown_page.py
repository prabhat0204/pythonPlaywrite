from playwright.sync_api import Page, sync_playwright

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page

    def select_option(self, selector: str, option_value: str):
        self.page.select_option(selector, option_value)

    def get_selected_value(self, selector: str) -> str:
        return self.page.input_value(selector)

def test_dropdown_interaction(page: Page):
    dropdown_page = DropdownPage(page)
    dropdown_page.select_option('#myDropdown', 'Option1')
    selected_value = dropdown_page.get_selected_value('#myDropdown')
    assert selected_value == 'Option1'

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()
    page.goto('http://example.com')  # Replace with the actual URL
    test_dropdown_interaction(page)
    browser.close()

if __name__ == "__main__":
    with sync_playwright() as playwright:
        run(playwright)
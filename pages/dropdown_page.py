from playwright.sync_api import Page, sync_playwright

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page
        self.dropdown_selector = 'select#dropdown'  # Example selector

    def select_option(self, option: str):
        self.page.locator(self.dropdown_selector).select_option(option)

    def get_selected_value(self) -> str:
        return self.page.locator(self.dropdown_selector).input_value()

    def verify_selected_value(self, expected_value: str):
        assert self.get_selected_value() == expected_value, f"Expected {expected_value}, but got {self.get_selected_value()}"

    def handle_alert(self):
        self.page.on('dialog', lambda dialog: dialog.accept())

    def open_new_tab(self, url: str):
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
        dropdown_page.select_option('Option 1')
        dropdown_page.verify_selected_value('Option 1')
        
        dropdown_page.handle_alert()
        new_tab = dropdown_page.open_new_tab('https://example.com/new')  # Replace with the actual URL
        dropdown_page.wait_for_element('h1')
        
        new_tab.close()  # Close the new tab after use
        context.close()
        browser.close()

if __name__ == "__main__":
    run_playwright_tests()
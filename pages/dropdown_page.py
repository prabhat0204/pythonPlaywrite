from playwright.sync_api import Page, sync_playwright
from typing import List

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page

    def login(self, username: str, password: str):
        self.page.fill('input[name="username"]', username)
        self.page.fill('input[name="password"]', password)
        self.page.click('button[type="submit"]')

    def select_sort_option(self, option: str):
        self.page.select_option('select#sort-options', option)

    def get_selected_value(self) -> str:
        return self.page.evaluate('() => document.querySelector("select#sort-options").value')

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
        dropdown_page.login('test_user', 'secure_password')
        dropdown_page.select_sort_option('Price: Low to High')
        selected_value = dropdown_page.get_selected_value()
        assert selected_value == 'Price: Low to High', "Selected value does not match expected."

        dropdown_page.handle_alert()
        new_tab = dropdown_page.open_new_tab('https://example.com/new')  # Replace with the actual URL
        dropdown_page.wait_for_element('h1')
        
        new_tab.close()  # Close the new tab after use
        context.close()
        browser.close()

if __name__ == "__main__":
    run_playwright_tests()
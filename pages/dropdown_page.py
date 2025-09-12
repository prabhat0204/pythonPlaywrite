from playwright.sync_api import Page, sync_playwright

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page

    def login(self, username: str, password: str):
        self.page.fill('input[name="username"]', username)
        self.page.fill('input[name="password"]', password)
        self.page.click('button[type="submit"]')

    def select_sort_option(self, option_value: str):
        self.page.select_option('select#sort-options', option_value)

    def get_selected_option(self):
        return self.page.locator('select#sort-options option:checked').inner_text()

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
        dropdown_page.login('testuser', 'password123')
        dropdown_page.select_sort_option('option1')
        selected_option = dropdown_page.get_selected_option()
        print(f'Selected option: {selected_option}')
        
        dropdown_page.handle_alert()
        new_tab = dropdown_page.open_new_tab('https://example.com')
        dropdown_page.wait_for_element('h1')
        
        context.close()
        browser.close()

if __name__ == "__main__":
    run_playwright_tests()
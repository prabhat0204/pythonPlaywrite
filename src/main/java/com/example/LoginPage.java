from playwright.sync_api import Page, sync_playwright

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def enter_username(self, username: str):
        self.page.wait_for_selector('input[name="username"]')
        self.page.locator('input[name="username"]').fill(username)

    def enter_password(self, password: str):
        self.page.wait_for_selector('input[name="password"]')
        self.page.locator('input[name="password"]').fill(password)

    def click_login_button(self):
        self.page.wait_for_selector('button[type="submit"]')
        self.page.locator('button[type="submit"]').click()

    def verify_successful_login(self):
        self.page.wait_for_selector('selector-for-success-element')
        assert self.page.locator('selector-for-success-element').is_visible()

    def handle_alerts(self):
        self.page.on('dialog', lambda dialog: dialog.accept())

    def handle_error_messages(self):
        self.page.wait_for_selector('selector-for-error-message')
        assert self.page.locator('selector-for-error-message').is_visible()

def run_login_test():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto('https://example.com/login')

        login_page = LoginPage(page)
        login_page.enter_username('testuser')
        login_page.enter_password('password123')
        login_page.click_login_button()
        login_page.handle_alerts()
        login_page.verify_successful_login()
        login_page.handle_error_messages()

        browser.close()

if __name__ == "__main__":
    run_login_test()
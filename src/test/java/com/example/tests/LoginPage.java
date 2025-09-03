from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_locator = page.locator('input[name="username"]')
        self.password_locator = page.locator('input[name="password"]')
        self.submit_button_locator = page.locator('button[type="submit"]')
        self.welcome_message_locator = page.locator('text=Welcome')

    def fill_username(self, username: str):
        self.username_locator.fill(username)

    def fill_password(self, password: str):
        self.password_locator.fill(password)

    def submit(self):
        self.submit_button_locator.click()

    def is_welcome_message_visible(self) -> bool:
        return self.welcome_message_locator.is_visible()

def run_playwright_test():
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()

        login_page = LoginPage(page)
        page.goto('https://example.com/login')
        login_page.fill_username('testuser')
        login_page.fill_password('password123')
        login_page.submit()

        assert login_page.is_welcome_message_visible()

        context.close()
        browser.close()

if __name__ == "__main__":
    run_playwright_test()
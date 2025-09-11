from playwright.sync_api import Page, sync_playwright

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_locator = 'input[name="username"]'
        self.password_locator = 'input[name="password"]'
        self.login_button_locator = 'button[type="submit"]'
        self.error_message_locator = '.error-message'

    def fill_username(self, username: str):
        self.page.fill(self.username_locator, username)

    def fill_password(self, password: str):
        self.page.fill(self.password_locator, password)

    def click_login(self):
        self.page.click(self.login_button_locator)

    def get_error_message(self):
        return self.page.text_content(self.error_message_locator)

    def is_username_visible(self):
        return self.page.is_visible(self.username_locator)

    def is_password_visible(self):
        return self.page.is_visible(self.password_locator)

    def is_login_button_visible(self):
        return self.page.is_visible(self.login_button_locator)

    def get_username_placeholder(self):
        return self.page.get_attribute(self.username_locator, 'placeholder')

    def get_password_placeholder(self):
        return self.page.get_attribute(self.password_locator, 'placeholder')

def run_login_test():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()

        login_page = LoginPage(page)
        page.goto('https://example.com/login')

        login_page.fill_username('testuser')
        login_page.fill_password('wrongpassword')
        login_page.click_login()

        error_message = login_page.get_error_message()
        assert error_message == 'Invalid username or password', "Error message did not match"

        context.close()
        browser.close()

if __name__ == "__main__":
    run_login_test()
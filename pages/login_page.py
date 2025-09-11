from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator('input[name="username"]')
        self.password_input = page.locator('input[name="password"]')
        self.login_button = page.locator('button[type="submit"]')
        self.error_message = page.locator('.error-message')

    def get_username_placeholder(self):
        return self.username_input.get_attribute('placeholder')

    def get_password_placeholder(self):
        return self.password_input.get_attribute('placeholder')

    def is_login_button_visible(self):
        return self.login_button.is_visible()

    def fill_username(self, username):
        self.username_input.fill(username)

    def fill_password(self, password):
        self.password_input.fill(password)

    def click_login_button(self):
        self.login_button.click()

    def is_error_message_visible(self):
        return self.error_message.is_visible()

    def get_login_button_css_attributes(self):
        return self.login_button.evaluate('el => getComputedStyle(el)')

    def handle_alerts(self):
        self.page.on('dialog', lambda dialog: dialog.accept())

    def select_dropdown_option(self, selector, value):
        self.page.locator(selector).select_option(value)

    def wait_for_element(self, selector):
        self.page.wait_for_selector(selector)

    def open_new_tab(self):
        return self.page.context.new_page()
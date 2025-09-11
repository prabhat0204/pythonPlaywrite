class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_locator = 'input[name="username"]'
        self.password_locator = 'input[name="password"]'
        self.login_button_locator = 'button[type="submit"]'
        self.error_message_locator = '.error-message'

    def fill_username(self, username):
        self.page.fill(self.username_locator, username)

    def fill_password(self, password):
        self.page.fill(self.password_locator, password)

    def click_login(self):
        self.page.click(self.login_button_locator)

    def get_error_message(self):
        return self.page.text_content(self.error_message_locator)

    def is_error_message_visible(self):
        return self.page.is_visible(self.error_message_locator)
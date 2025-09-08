from playwright.sync_api import sync_playwright

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_locator = page.locator("input[name='username']")
        self.password_locator = page.locator("input[name='password']")
        self.login_button_locator = page.locator("button[type='submit']")
        self.alert_locator = page.locator("div.alert")

    def fill_username(self, username):
        try:
            self.username_locator.fill(username)
        except Exception as e:
            print(f"Error filling username: {e}")

    def fill_password(self, password):
        try:
            self.password_locator.fill(password)
        except Exception as e:
            print(f"Error filling password: {e}")

    def click_login(self):
        try:
            self.login_button_locator.click()
        except Exception as e:
            print(f"Error clicking login button: {e}")

    def wait_for_alert(self):
        try:
            self.alert_locator.wait_for(state='visible')
        except Exception as e:
            print(f"Error waiting for alert: {e}")

    def get_alert_text(self):
        try:
            if self.alert_locator.is_visible():
                return self.alert_locator.text_content()
            else:
                return "No alert present"
        except Exception as e:
            print(f"Error getting alert text: {e}")
            return None

def run_login_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            page.goto("https://example.com/login")
            
            login_page = LoginPage(page)
            login_page.fill_username("testuser")
            login_page.fill_password("testpassword")
            login_page.click_login()
            
            login_page.wait_for_alert()
            alert_text = login_page.get_alert_text()
            print(f"Alert: {alert_text}")
        finally:
            context.close()
            browser.close()

if __name__ == "__main__":
    run_login_test()
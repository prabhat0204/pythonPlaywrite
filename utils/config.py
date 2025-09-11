from playwright.sync_api import sync_playwright, Page, Locator

class Config:
    LOGIN_URL = "https://example.com/login"
    BASE_URL = "https://example.com"
    TIMEOUT = 30  # seconds

def login(page: Page, username: str, password: str):
    page.fill("input[name='username']", username)
    page.fill("input[name='password']", password)
    page.click("button[type='submit']")
    page.wait_for_navigation(timeout=Config.TIMEOUT * 1000)

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to the login page
            page.goto(Config.LOGIN_URL, timeout=Config.TIMEOUT * 1000)

            # Perform login
            login(page, "your_username", "your_password")

            # Check for alerts or notifications after login
            if page.locator("div.alert").is_visible():
                alert_message = page.locator("div.alert").inner_text()
                print(f"Alert: {alert_message}")

            # Additional actions can be performed here

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            # Close the context and browser
            context.close()
            browser.close()

if __name__ == "__main__":
    main()
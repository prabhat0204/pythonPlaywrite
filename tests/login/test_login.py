from playwright.sync_api import sync_playwright, expect

def run_login_test():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()

        # Navigate to the login page
        page.goto("https://example.com/login")

        # Fill in the login form
        page.fill("input[name='username']", "your_username")
        page.fill("input[name='password']", "your_password")
        
        # Submit the form
        page.click("button[type='submit']")

        # Wait for the landing page to load and assert successful login
        page.wait_for_selector("selector_for_success_element")
        expect(page.locator("selector_for_success_element")).to_be_visible()

        # Handle alerts if they appear
        page.on("dialog", lambda dialog: dialog.accept() if dialog.type == "alert" else dialog.dismiss())

        # Handle dropdown if present
        page.select_option("select[name='user_role']", "desired_role")

        # Close the browser
        browser.close()

if __name__ == "__main__":
    run_login_test()
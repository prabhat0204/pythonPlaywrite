from playwright.sync_api import sync_playwright

def test_login_valid():
    login_url = "https://example.com/login"
    username = "valid_username"
    password = "valid_password"
    
    with sync_playwright() as p:
        # Setup: Launch the browser and create a new context and page
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # Navigate to the login page
            page.goto(login_url)
            
            # Perform login with valid credentials
            page.fill('input[name="username"]', username)
            page.fill('input[name="password"]', password)
            page.click('button[type="submit"]')
            
            # Wait for the page to load and check for successful login
            page.wait_for_load_state('networkidle')
            assert page.title() == "Dashboard - My Application", "Login failed or title mismatch: expected 'Dashboard - My Application', got '{}'".format(page.title())
        
        except Exception as e:
            print(f"An error occurred during the login test: {e}")
        
        finally:
            # Teardown: Close the browser
            context.close()
            browser.close()

if __name__ == "__main__":
    test_login_valid()
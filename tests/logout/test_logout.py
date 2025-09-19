from playwright.sync_api import sync_playwright

def test_logout_process(page):
    # Navigate to the application
    page.goto("http://example.com")
    
    # Perform login (if necessary)
    page.fill("input[name='username']", "testuser")
    page.fill("input[name='password']", "password")
    page.click("button[type='submit']")
    
    # Wait for the page to load
    page.wait_for_load_state("networkidle")
    
    # Click on the logout button
    page.click("button#logout")
    
    # Handle any alerts if they appear
    page.wait_for_timeout(1000)  # Adjust timeout as necessary
    if page.is_visible("div.alert"):
        page.click("div.alert button.close")  # Close alert if present
    
    # Verify session termination
    assert page.url == "http://example.com/login"
    
    # Verify redirection to the login page
    assert page.is_visible("input[name='username']")

def test_logout_with_dropdown(page):
    # Navigate to the application
    page.goto("http://example.com")
    
    # Perform login (if necessary)
    page.fill("input[name='username']", "testuser")
    page.fill("input[name='password']", "password")
    page.click("button[type='submit']")
    
    # Wait for the page to load
    page.wait_for_load_state("networkidle")
    
    # Interact with a dropdown if necessary
    page.select_option("select#user-options", "logout")
    
    # Click on the logout button
    page.click("button#logout")
    
    # Verify session termination and redirection
    assert page.url == "http://example.com/login"
    assert page.is_visible("input[name='username']")

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        test_logout_process(page)
        test_logout_with_dropdown(page)
        
        browser.close()

if __name__ == "__main__":
    run_tests()
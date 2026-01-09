from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        # Launch browser (headless=False means you will see the browser open)
        browser = p.chromium.launch(headless=False)
        
        # Create a new page
        page = browser.new_page()
        
        # Go to Google
        page.goto("https://www.google.com")
        
        # Get and Print the title
        title = page.title()
        print(f"The title of the page is: {title}")
        
        # Close the browser
        browser.close()

if __name__ == "__main__":
    run()
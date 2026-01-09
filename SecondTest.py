import time
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        # 1. Browser Launch (slow_mo=1000 ka matlab har action ke baad 1 second ruko)
        # Isse aapko sab kuch hotay hue saaf dikhega.
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # 2. Website par jao
        print("Opening Wikipedia...")
        page.goto("https://www.wikipedia.org/")

        # 3. Search Bar dhoondo aur type karo
        # Hum 'input' tag dhoond rahe hain jiska name 'search' hai
        print("Typing query...")
        page.fill('input[name="search"]', "Artificial Intelligence")

        # 4. Search Button par click karo
        print("Clicking search button...")
        page.click('button[type="submit"]')

        # 5. Result page load hone ka wait karo
        # Hum wait kar rahe hain jab tak main heading (h1) screen par na aa jaye
        page.wait_for_selector('#firstHeading')
        
        # 6. Heading text nikalo (Scraping)
        heading_text = page.text_content('#firstHeading')
        print(f"Success! We reached the page: {heading_text}")

        # 7. Saboot ke liye Screenshot lo
        page.screenshot(path="wiki_result.png")
        print("Screenshot saved as 'wiki_result.png'")

        # Thoda ruko taaki aap result dekh sako phir band karo
        time.sleep(3)
        browser.close()

if __name__ == "__main__":
    run()
import time
from playwright.sync_api import sync_playwright

def test_login():
    with sync_playwright() as p:
        # Browser kholo (slow_mo=1000 taaki aap typing dekh sakein)
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        print("1. Login Page par ja rahe hain...")
        page.goto("https://www.saucedemo.com/")

        # --- STEP 1: Username daalo ---
        # Hum ID selector use kar rahe hain ('#user-name')
        print("2. Username type kar rahe hain...")
        page.fill("#user-name", "standard_user")

        # --- STEP 2: Password daalo ---
        print("3. Password type kar rahe hain...")
        page.fill("#password", "secret_sauce")

        # --- STEP 3: Login Button click karo ---
        print("4. Button click kar rahe hain...")
        page.click("#login-button")

        # --- STEP 4: VALIDATION (Check karo login hua ya nahi) ---
        # Login ke baad URL change ho kar '/inventory.html' ho jana chahiye
        
        current_url = page.url  # Browser ka current URL nikalo
        
        if "inventory" in current_url:
            print("✅ TEST PASSED: Login Successful! Hum Dashboard par hain.")
            
            # Extra confirm: Check karo ki 'Products' heading dikh rahi hai ya nahi
            heading = page.text_content(".title") 
            print(f"Page Title Found: {heading}")
            
        else:
            print("❌ TEST FAILED: Login nahi hua.")
            # Agar fail hua toh error message print karo
            error_msg = page.text_content("[data-test='error']")
            print(f"Error Message: {error_msg}")

        # Thodi der ruko aur band karo
        time.sleep(2)
        browser.close()

if __name__ == "__main__":
    test_login()
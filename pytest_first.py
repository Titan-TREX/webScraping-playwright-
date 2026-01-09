import re
from playwright.sync_api import Page, expect

# TEST 1: Sahi Password se Login check karna (Positive Test)
def test_valid_login(page: Page):
    # 1. Site kholo
    page.goto("https://www.saucedemo.com/")

    # 2. Details bharo
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    
    # 3. Click karo
    page.click("#login-button")

    # 4. ASSERTION (Saboot Check karna)
    # Hum Playwright ke 'expect' function ka use karte hain.
    # Check karo ki URL mein 'inventory' shabd aa gaya hai
    expect(page).to_have_url(re.compile(".*inventory"))
    
    # Check karo ki 'Products' heading dikh rahi hai
    expect(page.locator(".title")).to_have_text("Products")

# TEST 2: Galat Password check karna (Negative Test)
def test_invalid_login(page: Page):
    page.goto("https://www.saucedemo.com/")

    page.fill("#user-name", "standard_user")
    page.fill("#password", "wrong_password_123") # Galat Password
    page.click("#login-button")

    # Yahan hum expect kar rahe hain ki Error Message aana chahiye
    error_message = page.locator("[data-test='error']")
    
    # Check karo ki error message visible hai aur sahi text likha hai
    expect(error_message).to_be_visible()
    expect(error_message).to_contain_text("Username and password do not match")
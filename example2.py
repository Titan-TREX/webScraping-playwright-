import csv
from playwright.sync_api import sync_playwright

def scrape_only_name_price():
    with sync_playwright() as p:
        # Browser start
        browser = p.chromium.launch(headless=False) # Headless=True (Fast speed ke liye)
        page = browser.new_page()
        
        page.goto("http://books.toscrape.com/")
        print("🚀 Scraping shuru ho rahi hai...")

        # CSV File banayi (Sirf 2 headers ke saath)
        with open("clean_data.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Book Name", "Price"])  # Sirf Name aur Price header

            page_number = 1
            
            while True:
                # 1. Saari kitabein dhoondo
                books = page.locator("article.product_pod").all()
                
                print(f"📄 Page {page_number}: {len(books)} kitabein process ho rahi hain...")

                for book in books:
                    # --- YAHAN HAI VO JAADOO (Sirf 2 cheezein) ---
                    
                    # 1. NAAM NIKALA (Title attribute se, taaki pura naam mile)
                    name = book.locator("h3 a").get_attribute("title")
                    
                    # 2. PRICE NIKALI (Text se)
                    price = book.locator(".price_color").inner_text()
                    
                    # CSV mein likh diya
                    writer.writerow([name, price])

                # --- NEXT PAGE LOGIC ---
                next_button = page.locator("li.next a")
                
                if next_button.count() > 0:
                    next_button.click()
                    # Wait karo naya data aane ka (IMPORTANT)
                    # wait_for_timeout thoda safe rehta hai scraping mein
                    page.wait_for_timeout(1000) 
                    page_number += 1
                else:
                    print("✅ Kaam Khatam! Saare pages scrape ho gaye.")
                    break

        browser.close()

if __name__ == "__main__":
    scrape_only_name_price()
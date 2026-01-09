import time
import random
from playwright.sync_api import sync_playwright

# ==========================================
# 1. LOGIN DETAILS
# ==========================================
LINKEDIN_EMAIL = "summertrainee1@gmail.com" 
LINKEDIN_PASSWORD = "Mera pakistan"   

# ==========================================
# 2. LINKS LIST
# ==========================================
profile_urls = [
    "https://www.linkedin.com/in/usman12096/",
    "https://www.linkedin.com/in/uzma-shoaib-0b6582183/",
    "https://www.linkedin.com/in/rameen-tauseef-81bb47246/",
    "https://www.linkedin.com/in/saleha-zia-rajput-12257b206/",
    "https://www.linkedin.com/in/rahman-sharif-a27b65135/",
    "https://www.linkedin.com/in/wajid-ali-chaudhary/",
    "https://www.linkedin.com/in/basit-zaman-ahmad-78222847/",
    "https://www.linkedin.com/in/faiq-jawed-5347b8151/",
    "https://www.linkedin.com/in/laraib-zamir-21197865/"
]

data_list = []

def run():
    print("Browser start ho raha hai (Playwright)...")
    
    with sync_playwright() as p:
        # Browser Launch (Headless=False matlab browser dikhayega)
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # ==========================================
        # 3. LOGIN LOGIC
        # ==========================================
        print("Login kiya ja raha hai...")
        try:
            page.goto("https://www.linkedin.com/login")
            
            # Playwright mein 'fill' use hota hai (send_keys ki jagah)
            page.fill("#username", LINKEDIN_EMAIL)
            page.fill("#password", LINKEDIN_PASSWORD)
            
            # Enter dabana
            page.press("#password", "Enter")
            
            print("Login Done. Waiting...")
            page.wait_for_timeout(5000) # 5 seconds wait
            
        except Exception as e:
            print(f"Login mein masla: {e}")
            browser.close()
            return

        print("\nScraping shuru ho rahi hai...\n")

        # ==========================================
        # 4. SCRAPING LOOP
        # ==========================================
        for link in profile_urls:
            try:
                page.goto(link)
                # Playwright smart wait karta hai, lekin hum safe side ke liye thoda rukte hain
                page.wait_for_timeout(3000) 

                # --- A. NAME ---
                try:
                    # 'h1' tag dhoondo aur uska text nikalo
                    if page.locator("h1").count() > 0:
                        name = page.locator("h1").inner_text()
                    else:
                        name = "Name Not Found"
                except: name = "Name Not Found"

                # --- B. JOB TITLE ---
                try:
                    # '.text-body-medium' class dhoondo (Pehli wali)
                    if page.locator(".text-body-medium").count() > 0:
                        job = page.locator(".text-body-medium").first.inner_text()
                    else:
                        job = "Job Not Found"
                except: job = "Job Not Found"

                # --- C. EXPERIENCE (The Main Logic) ---
                try:
                    # Experience section dhoondo
                    exp_locator = page.locator("#experience")
                    
                    if exp_locator.count() > 0:
                        # Scroll kar ke wahan jao
                        exp_locator.scroll_into_view_if_needed()
                        page.wait_for_timeout(1000)
                        
                        # XPath wahi purana wala use kiya hai
                        # Note: Playwright mein find_elements ki jagah '.all()' loop use hota hai
                        all_jobs = page.locator("//section[div[@id='experience']]//ul/li").all()
                        
                        job_history = []
                        
                        for item in all_jobs:
                            raw_text = item.inner_text()
                            
                            if raw_text.strip():
                                # Safai: New Line ko Pipe (|) bana diya
                                clean_job_line = raw_text.replace("\n", " | ")
                                # Star lagaya
                                job_history.append(f"* {clean_job_line}")
                        
                        # Jod diya
                        experience = "\n".join(job_history)
                    else:
                        experience = "Experience Section Not Found"

                except Exception as e:
                    experience = "Error finding experience"

                # --- PRINTING ---
                print(f"Name: {name}")
                print(f"Link: {link}")
                print("-" * 40)

                data_list.append({
                    "Name": name,
                    "Job Title": job,
                    "Experience": experience,
                    "Link": link
                })

            except Exception as e:
                print(f"Error on {link}: {e}")

            # Random wait taake account block na ho
            time.sleep(random.randint(2, 4))

        # Browser band karein
        browser.close()

# Code run karna
if __name__ == "__main__":
    run()

    # ==========================================
    # 5. SAVE TO TEXT FILE
    # ==========================================
    if data_list:
        file_name = "linkedin_data_playwright.txt"
        
        with open(file_name, "w", encoding="utf-8") as f:
            f.write("LINKEDIN PROFILES DATA (PLAYWRIGHT)\n")
            f.write("========================================\n\n")
            
            for person in data_list:
                f.write(f"Name: {person['Name']}\n")
                f.write(f"Job:  {person['Job Title']}\n")
                f.write(f"Link: {person['Link']}\n")
                f.write("Experience:\n")
                f.write(f"{person['Experience']}\n")
                f.write("\n" + "-"*50 + "\n\n")
                
        print(f"\n✅ Data save ho gaya hai: '{file_name}'")
    else:
        print("\n❌ Koi data nahi mila.")
import time
import random
from playwright.sync_api import sync_playwright

# ==========================================
# 1. ACCOUNTS LIST
# ==========================================
ACCOUNTS = [
    {"email": "summertrainee1@gmail.com", "password": "Mera pakistan"},
    {"email": "aliaqeel9297@gmail.com", "password": "Mera pakistan"},
]

# ==========================================
# 2. SAARI URLS KI LIST
# ==========================================
ALL_URLS = [
    "https://www.linkedin.com/in/usman12096/",
    "https://www.linkedin.com/in/uzma-shoaib-0b6582183/",
    "https://www.linkedin.com/in/rameen-tauseef-81bb47246/",
    "https://www.linkedin.com/in/saleha-zia-rajput-12257b206/",
    "https://www.linkedin.com/in/rahman-sharif-a27b65135/",
    "https://www.linkedin.com/in/wajid-ali-chaudhary/",
    "https://www.linkedin.com/in/basit-zaman-ahmad-78222847/",
    "https://www.linkedin.com/in/faiq-jawed-5347b8151/",
    "https://www.linkedin.com/in/laraib-zamir-21197865/",
    "https://www.linkedin.com/in/ayesha-saikhani/",
]

# ==========================================
# 3. SETTINGS
# ==========================================
PROFILES_PER_ACCOUNT = 5 # Har account kitni profiles scrape karega
data_list = []

def run_scraper():
    global_index = 0  # Global Counter
    
    with sync_playwright() as p:
        
        # --- ACCOUNT LOOP ---
        for acc in ACCOUNTS:
            
            if global_index >= len(ALL_URLS):
                print("✅ Saari URLs scrape ho chuki hain!")
                break
                
            print("\n" + "="*50)
            print(f"🔹 Switching to Account: {acc['email']}")
            print("="*50)

            # Browser Setup
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            
            try:
                # --- LOGIN ---
                print("Logging in...")
                page.goto("https://www.linkedin.com/login")
                page.fill("#username", acc['email'])
                page.fill("#password", acc['password'])
                page.press("#password", "Enter")
                page.wait_for_timeout(5000) 
                
                # Check Verification/Block
                if "checkpoint" in page.url or "challenge" in page.url:
                    print(f"⚠️ Account Verification Mang Raha Hai: {acc['email']}")
                    browser.close()
                    continue # Next account par jao
                
                print("Login Successful!")
                
                # --- SCRAPING LOOP FOR CURRENT ACCOUNT ---
                count_in_this_session = 0
                
                while count_in_this_session < PROFILES_PER_ACCOUNT and global_index < len(ALL_URLS):
                    
                    url = ALL_URLS[global_index]
                    print(f"\n[{global_index + 1}/{len(ALL_URLS)}] Scraping: {url}")
                    
                    try:
                        page.goto(url)
                        page.wait_for_timeout(3000)
                        
                        # --- A. NAME ---
                        name = page.locator("h1").inner_text().strip() if page.locator("h1").count() > 0 else "Not Found"
                        
                        # --- B. EXPERIENCE ---
                        experience = "Not Found"
                        try:
                            if page.locator("#experience").count() > 0:
                                 # Scroll taake content load ho
                                 page.locator("#experience").scroll_into_view_if_needed()
                                 page.wait_for_timeout(1000)
                                 
                                 all_jobs = page.locator("//section[div[@id='experience']]//ul/li").all()
                                 job_list = []
                                 for j in all_jobs:
                                     txt = j.inner_text().strip()
                                     if txt:
                                         clean_txt = txt.replace("\n", " | ")
                                         job_list.append(f"* {clean_txt}")
                                 
                                 experience = "\n".join(job_list)
                        except Exception as e:
                            print(f"Experience Error: {e}")

                        # --- C. SKILLS (Fixed Logic) ---
                        skills_text = "Skills Not Found"
                        try:
                            # Scroll to bottom
                            page.keyboard.press("End")
                            page.wait_for_timeout(1000)

                            # Locate Section with text 'Skills'
                            skills_section = page.locator("main section").filter(has=page.locator("span", has_text="Skills")).first
                            
                            if skills_section.count() > 0:
                                skills_section.scroll_into_view_if_needed()
                                
                                # Check "Show all" button
                                show_all_btn = skills_section.locator("a, button").filter(has_text="Show all").first
                                
                                extracted_skills = []
                                
                                if show_all_btn.count() > 0 and show_all_btn.is_visible():
                                    show_all_btn.click()
                                    page.wait_for_timeout(2000) # Wait for modal
                                    # Modal se skills uthao
                                    skill_items = page.locator("div[role='dialog'] ul li span[aria-hidden='true']").all()
                                    extracted_skills = [s.inner_text().strip() for s in skill_items]
                                else:
                                    # Inline list se skills uthao
                                    skill_items = skills_section.locator("ul > li span[aria-hidden='true']").all()
                                    extracted_skills = [s.inner_text().strip() for s in skill_items]
                                
                                # Clean & Join
                                unique_skills = list(set(extracted_skills))
                                if unique_skills:
                                    skills_text = ", ".join(unique_skills)
                                else:
                                    skills_text = "No Skills Listed"
                        except Exception as e:
                            print(f"Skills Error: {e}")
                            
                        # --- D. SAVE DATA TO LIST ---
                        full_entry = (
                            f"Name: {name}\n"
                            f"Link: {url}\n"
                            f"Skills: {skills_text}\n"
                            f"Experience:\n{experience}\n"
                            f"{'-'*50}"
                        )
                        data_list.append(full_entry)
                        print(f"✅ Data Collected: {name}")

                    except Exception as e:
                        print(f"❌ Error scraping URL: {e}")

                    # Update Counters
                    global_index += 1
                    count_in_this_session += 1
                    
                    # Random Wait (Safety)
                    time.sleep(random.randint(3, 6))
                
                print(f"\n💤 Account {acc['email']} ki limit poori ho gayi. Logging out...")
                
            except Exception as e:
                print(f"Account Login Error: {e}")
            
            finally:
                browser.close()
                print("Browser Closed. Waiting 5 seconds before next account...")
                time.sleep(5)

# Run Scraper
run_scraper()

# ==========================================
# 4. SAVE TO FILE
# ==========================================
if data_list:
    file_name = "multi_account_data.txt"
    with open(file_name, "w", encoding="utf-8") as f:
        f.write("LINKEDIN SCRAPED DATA\n")
        f.write("=====================\n\n")
        f.write("\n\n".join(data_list))
    print(f"\n✅ File Saved: {file_name}")
else:
    print("\n❌ Koi Data Save Nahi Hua.")
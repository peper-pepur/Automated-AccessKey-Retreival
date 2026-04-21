import os
import time
from selenium import webdriver
from selenium.webdriver.chrome import service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# ================= CONFIGURATION =================
DRIVER_PATH = r"" #insert operadriver.exe path here
OPERA_PATH = r"" #insert operagx.exe path here

print("⚙️ Setting up drivers...")
webdriver_service = service.Service(DRIVER_PATH)
options = webdriver.ChromeOptions()
options.binary_location = OPERA_PATH

options.add_experimental_option('w3c', True)
options.add_experimental_option("detach", True) 
options.add_argument('--remote-debugging-port=9222')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--no-first-run') 
options.add_argument('--disable-background-networking')

driver = webdriver.Chrome(service=webdriver_service, options=options)

# ================= THE AUTOMATION =================
try:
    driver.get("https://botongtomasino.ust.edu.ph/Admin/SearchStudent")
    print("\n✅ Browser connected! PLEASE LOG IN MANUALLY NOW.")
    print("⏳ The script will start entering IDs in 30 seconds...\n")
    time.sleep(30)

    if not os.path.exists('ids.txt'):
        print("❌ ERROR: 'ids.txt' not found!")
        exit()

    with open('ids.txt', 'r') as f:
        student_ids = [line.strip() for line in f if line.strip()]

    print(f"📋 Found {len(student_ids)} IDs to process. Starting loop...")

    with open('output_notes.txt', 'w') as notes_file:
        for student_id in student_ids:
            try:
                search_box = driver.find_element(By.CSS_SELECTOR, "input[type='text']")
                search_box.clear()
                search_box.send_keys(student_id)
                search_box.send_keys(Keys.RETURN)
                
                time.sleep(2) 

                access_key = driver.find_element(By.XPATH, '//*[@id="result"]/table/tbody/tr/td[2]').text

                notes_file.write(access_key + "\n")
                notes_file.flush()

                print(f"✅ Processed {student_id} -> Saved: {access_key}")

            except Exception as e:
                print(f"⚠️ Skipped {student_id} (Error: {type(e).__name__})")
                notes_file.write("NOT FOUND\n")

finally:
    print("\n🎉 All done! Open 'output_notes.txt' to see just the keys.")
    driver.quit()
import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BRAIN_DIR = r"C:\Users\FIVE STAR COMPUTER\.gemini\antigravity\brain\9d461925-190a-40e8-8890-12eb25141ad2\screenshots"
LOCAL_DIR = r"c:\Users\FIVE STAR COMPUTER\Desktop\ParametricLabs\screenshots"
os.makedirs(BRAIN_DIR, exist_ok=True)
os.makedirs(LOCAL_DIR, exist_ok=True)

chrome_options = Options()
chrome_options.add_argument("--headless=new")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--window-size=1440,900")

driver = webdriver.Chrome(options=chrome_options)

try:
    # 1. Desktop Services Section
    driver.get("http://localhost:8000/#services")
    time.sleep(1.5)
    services_el = driver.find_element("id", "services")
    driver.execute_script("arguments[0].scrollIntoView(true);", services_el)
    time.sleep(1.0)
    
    p1 = os.path.join(LOCAL_DIR, "unique-services-desktop.png")
    p1_brain = os.path.join(BRAIN_DIR, "unique-services-desktop.png")
    driver.save_screenshot(p1)
    with open(p1, 'rb') as f_in, open(p1_brain, 'wb') as f_out:
        f_out.write(f_in.read())
    print("Captured:", p1)

    # 2. Desktop Portfolio Section
    driver.get("http://localhost:8000/#work")
    time.sleep(1.5)
    work_el = driver.find_element("id", "work")
    driver.execute_script("arguments[0].scrollIntoView(true);", work_el)
    time.sleep(1.0)

    p2 = os.path.join(LOCAL_DIR, "unique-portfolio-desktop.png")
    p2_brain = os.path.join(BRAIN_DIR, "unique-portfolio-desktop.png")
    driver.save_screenshot(p2)
    with open(p2, 'rb') as f_in, open(p2_brain, 'wb') as f_out:
        f_out.write(f_in.read())
    print("Captured:", p2)

    # 3. Work Page Full
    driver.get("http://localhost:8000/work/")
    time.sleep(1.5)
    p3 = os.path.join(LOCAL_DIR, "unique-work-page.png")
    p3_brain = os.path.join(BRAIN_DIR, "unique-work-page.png")
    driver.save_screenshot(p3)
    with open(p3, 'rb') as f_in, open(p3_brain, 'wb') as f_out:
        f_out.write(f_in.read())
    print("Captured:", p3)

    # 4. Services Page Full
    driver.get("http://localhost:8000/services/")
    time.sleep(1.5)
    p4 = os.path.join(LOCAL_DIR, "unique-services-page.png")
    p4_brain = os.path.join(BRAIN_DIR, "unique-services-page.png")
    driver.save_screenshot(p4)
    with open(p4, 'rb') as f_in, open(p4_brain, 'wb') as f_out:
        f_out.write(f_in.read())
    print("Captured:", p4)

finally:
    driver.quit()

print("Screenshot capture complete.")


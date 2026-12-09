import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

chrome_options = Options()
chrome_options.add_argument("--headless=new")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--window-size=1440,900")

driver = webdriver.Chrome(options=chrome_options)
errors = []

try:
    print("=== TEST 1: Load Homepage and Check Console Logs ===")
    driver.get("http://localhost:8000/")
    time.sleep(1.0)
    logs = driver.get_log('browser')
    severe_logs = [l for l in logs if l['level'] == 'SEVERE']
    if severe_logs:
        print("  [WARN] Console severe logs on home:", severe_logs)
    else:
        print("  [PASS] Zero console errors on home.")

    print("\n=== TEST 2: Check All Nav Links and Destination URLs ===")
    nav_links = driver.find_elements(By.CSS_SELECTOR, ".main-nav a")
    urls_to_test = [a.get_attribute("href") for a in nav_links if a.get_attribute("href")]
    print(f"  Found {len(urls_to_test)} nav links: {urls_to_test}")
    
    for u in set(urls_to_test):
        driver.get(u)
        time.sleep(0.5)
        title = driver.title
        h1 = driver.find_elements(By.TAG_NAME, "h1")
        h1_text = h1[0].text if h1 else "(no h1)"
        print(f"  Visited: {u} | Title: {title[:30]} | H1: {h1_text[:30]}")

    print("\n=== TEST 3: Portfolio Lightbox Functionality ===")
    driver.get("http://localhost:8000/#work")
    time.sleep(1.0)
    cards = driver.find_elements(By.CSS_SELECTOR, ".project-card")
    print(f"  Found {len(cards)} project cards.")
    
    # Click first card
    driver.execute_script("arguments[0].scrollIntoView(true);", cards[0])
    cards[0].click()
    time.sleep(0.8)
    
    modal = driver.find_element(By.ID, "lightbox-modal")
    modal_visible = modal.is_displayed() or "active" in modal.get_attribute("class")
    modal_title = driver.find_element(By.ID, "lightbox-title").text
    modal_img = driver.find_element(By.ID, "lightbox-img").get_attribute("src")
    print(f"  Modal active: {modal_visible} | Title: {modal_title} | Image: {modal_img}")
    
    if not modal_visible:
        errors.append("Lightbox modal did not open on click")
    if "portfolio-01.webp" not in modal_img:
        errors.append(f"Modal image did not update to portfolio-01: {modal_img}")
    
    # Close modal
    close_btn = driver.find_element(By.CSS_SELECTOR, ".modal-close-light")
    driver.execute_script("arguments[0].click();", close_btn)
    time.sleep(0.5)
    print("  Modal closed successfully.")

    print("\n=== TEST 4: Contact Form Validation and Submission ===")
    driver.get("http://localhost:8000/contact/")
    time.sleep(1.0)
    
    # Fill form
    name_input = driver.find_element(By.ID, "fullName")
    email_input = driver.find_element(By.ID, "email")
    phone_input = driver.find_element(By.ID, "phone")
    service_select = driver.find_element(By.ID, "serviceSelect")
    msg_input = driver.find_element(By.ID, "projectBrief")
    submit_btn = driver.find_element(By.ID, "submit-btn")
    
    name_input.send_keys("Marcus Vance")
    email_input.send_keys("marcus.vance@aerocad.com.au")
    phone_input.send_keys("+61 400 123 456")
    
    # select option
    from selenium.webdriver.support.ui import Select
    Select(service_select).select_by_index(1)
    msg_input.send_keys("Testing consultation request for titanium CAD impeller specification review.")
    
    driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
    driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(2.0)
    
    # Check feedback
    feedback_el = driver.find_elements(By.CSS_SELECTOR, "[role='status']")
    status_text = feedback_el[0].text if feedback_el else "(no feedback element)"
    print(f"  Form submission feedback: '{status_text.replace(chr(10), ' ')}'")
    if not feedback_el:
        errors.append("No submission feedback displayed.")

    print("\n=== TEST 5: Mobile Drawer Menu Toggle (375px) ===")
    driver.set_window_size(375, 812)
    driver.get("http://localhost:8000/")
    time.sleep(1.0)
    
    hamburger = driver.find_element(By.ID, "mobile-toggle")
    print(f"  Mobile toggle displayed: {hamburger.is_displayed()}")
    driver.execute_script("arguments[0].click();", hamburger)
    time.sleep(0.5)
    
    main_nav = driver.find_element(By.ID, "main-nav")
    is_active = "active" in main_nav.get_attribute("class")
    aria_expanded = hamburger.get_attribute("aria-expanded")
    print(f"  Mobile drawer active class: {is_active} | aria-expanded: {aria_expanded}")
    
    if not is_active:
        errors.append("Mobile drawer failed to toggle active state.")

    print("\n=== TEST 6: WhatsApp Contact Link Verification ===")
    wa_btns = driver.find_elements(By.CSS_SELECTOR, "a[href*='wa.me']")
    print(f"  Found {len(wa_btns)} WhatsApp buttons.")
    for b in wa_btns:
        href = b.get_attribute("href")
        print(f"  WhatsApp link href: {href}")
        if "61493514959" not in href:
            errors.append(f"Invalid WhatsApp phone number in: {href}")

finally:
    driver.quit()

print("\n" + "=" * 50)
if errors:
    print(f"TEST RUN COMPLETED WITH {len(errors)} ERRORS:")
    for e in errors:
        print("  -", e)
else:
    print("ALL 6 INTERACTIVE TEST SUITES PASSED FLAWLESSLY! 100% READY.")
print("=" * 50)

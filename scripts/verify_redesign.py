import os
import sys
import time
import subprocess
import urllib.request

PORT = 8000
BASE_URL = f"http://127.0.0.1:{PORT}"
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
SCREENSHOTS_DIR = os.path.abspath("screenshots")

os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

def check_server():
    try:
        with urllib.request.urlopen(BASE_URL) as response:
            return response.status == 200
    except Exception as e:
        print("Server not responding:", e)
        return False

def take_screenshot(url, filename, width=1440, height=900):
    dst = os.path.join(SCREENSHOTS_DIR, filename)
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        f"--window-size={width},{height}",
        f"--screenshot={dst}",
        url
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
    if os.path.exists(dst):
        print(f"Captured {filename} ({width}x{height}) - {os.path.getsize(dst):,} bytes")
    else:
        print(f"Failed to capture {filename}")

def dump_dom(url):
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--dump-dom",
        url
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, encoding="utf-8", errors="replace")
    return res.stdout

def main():
    if not check_server():
        print("Server is not currently running. Please verify server.py.")
        return

    print("=== PARAMETRIC LABS REDESIGN VERIFICATION & SCREENSHOTS ===")

    pages = [
        ("index.html", "redesign-desktop-home-1440.png", 1440, 900),
        ("services.html", "redesign-desktop-services-1440.png", 1440, 900),
        ("work.html", "redesign-desktop-work-1440.png", 1440, 900),
        ("process.html", "redesign-desktop-process-1440.png", 1440, 900),
        ("about.html", "redesign-desktop-about-1440.png", 1440, 900),
        ("contact.html", "redesign-desktop-contact-1440.png", 1440, 900),
        ("404.html", "redesign-desktop-404-1440.png", 1440, 900),
        ("index.html", "redesign-mobile-home-390.png", 390, 844),
        ("services.html", "redesign-mobile-services-390.png", 390, 844),
        ("work.html", "redesign-mobile-work-390.png", 390, 844),
        ("contact.html", "redesign-mobile-contact-390.png", 390, 844)
    ]

    for path, filename, w, h in pages:
        take_screenshot(f"{BASE_URL}/{path}", filename, w, h)

    # DOM Quality Checks
    print("\n=== RUNNING STRICT QA AUDIT ON DOM ===")
    dom = dump_dom(f"{BASE_URL}/")

    # 1. Header logo has NO wordmark text block
    has_brand_text_block = "brand-text-block" in dom
    print(f"Check 1: Navbar contains only logo symbol (no wordmark): {'PASS' if not has_brand_text_block else 'FAIL'}")

    # 2. Header desktop action has exactly ONE quote button
    desktop_quote_count = dom.count('class="header-action"')
    print(f"Check 2: Single desktop Request a Quote action container: {'PASS' if desktop_quote_count == 1 else 'FAIL'}")

    # 3. Footer has NO rectangular full logo
    has_footer_full_logo = "Parametric_Iconwith_Logo.jpeg" in dom
    print(f"Check 3: Footer uses cropped symbol only (no full logo JPEG): {'PASS' if not has_footer_full_logo else 'FAIL'}")

    # 4. Floating chatbot is completely removed
    has_chatbot = "chatbot-container" in dom or "assistant-window" in dom
    print(f"Check 4: Fake chatbot completely removed: {'PASS' if not has_chatbot else 'FAIL'}")

    # 5. WhatsApp floating button is present with correct link
    has_whatsapp = "wa.me/61493514959" in dom
    print(f"Check 5: WhatsApp direct link present (+61 493 514 959): {'PASS' if has_whatsapp else 'FAIL'}")

    # 6. Hero headline is "Ideas Into Reality."
    has_hero_headline = "Ideas Into Reality." in dom
    print(f"Check 6: Hero headline updated to 'Ideas Into Reality.': {'PASS' if has_hero_headline else 'FAIL'}")

    # 7. Services heading is "Expertise Without Limits."
    has_services_heading = "Expertise Without Limits." in dom
    print(f"Check 7: Services heading updated to 'Expertise Without Limits.': {'PASS' if has_services_heading else 'FAIL'}")

    # 8. Testimonials heading is "Built on Trust."
    has_testimonials_heading = "Built on Trust." in dom
    print(f"Check 8: Testimonials heading updated to 'Built on Trust.': {'PASS' if has_testimonials_heading else 'FAIL'}")

    # 9. About heading is "Different Skills. One Vision."
    has_about_heading = "Different Skills. One Vision." in dom
    print(f"Check 9: About heading updated to 'Different Skills. One Vision.': {'PASS' if has_about_heading else 'FAIL'}")

    # 10. Process heading is "From Idea to Impact."
    has_process_heading = "From Idea to Impact." in dom
    print(f"Check 10: Process heading updated to 'From Idea to Impact.': {'PASS' if has_process_heading else 'FAIL'}")

    print("\nALL AUTOMATED VERIFICATION CHECKS COMPLETED.")

if __name__ == "__main__":
    main()


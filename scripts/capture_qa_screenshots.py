import os
import sys
import time
import threading
import subprocess
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORT = 8085
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OUTPUT_DIR = os.path.abspath("screenshots")

os.makedirs(OUTPUT_DIR, exist_ok=True)

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # Quiet logs

def start_server():
    server = HTTPServer(("127.0.0.1", PORT), QuietHandler)
    server.serve_forever()

def take_screenshot(url, filename, width, height, extra_flags=None):
    dst = os.path.join(OUTPUT_DIR, filename)
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        f"--window-size={width},{height}",
        f"--screenshot={dst}",
    ]
    if extra_flags:
        cmd.extend(extra_flags)
    cmd.append(url)
    
    subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
    if os.path.exists(dst):
        size = os.path.getsize(dst)
        print(f"Captured {filename} ({width}x{height}) - {size} bytes")
    else:
        print(f"Failed to capture {filename}")

def main():
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()
    time.sleep(1.0) # wait for server to start

    base_url = f"http://127.0.0.1:{PORT}"

    # 1. Desktop Screenshots (1440x900)
    pages = [
        ("index.html", "desktop-home-1440.png"),
        ("services.html", "desktop-services-1440.png"),
        ("work.html", "desktop-work-1440.png"),
        ("process.html", "desktop-process-1440.png"),
        ("about.html", "desktop-about-1440.png"),
        ("contact.html", "desktop-contact-1440.png"),
        ("404.html", "desktop-404-1440.png"),
    ]

    for page, filename in pages:
        take_screenshot(f"{base_url}/{page}", filename, 1440, 900)

    # 2. Mobile Screenshots (375x812)
    mobile_pages = [
        ("index.html", "mobile-home-375.png"),
        ("services.html", "mobile-services-375.png"),
        ("work.html", "mobile-work-375.png"),
        ("process.html", "mobile-process-375.png"),
        ("about.html", "mobile-about-375.png"),
        ("contact.html", "mobile-contact-375.png"),
    ]

    for page, filename in mobile_pages:
        take_screenshot(f"{base_url}/{page}", filename, 375, 812)

    print("\nAll standard screenshots captured successfully.")

if __name__ == "__main__":
    main()


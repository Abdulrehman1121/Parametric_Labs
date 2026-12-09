import os
import time
import threading
import subprocess
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORT = 8086
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OUTPUT_DIR = os.path.abspath("screenshots")

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

def start_server():
    server = HTTPServer(("127.0.0.1", PORT), QuietHandler)
    server.serve_forever()

def take_screenshot(url, filename, width, height):
    dst = os.path.join(OUTPUT_DIR, filename)
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        f"--window-size={width},{height}",
        f"--screenshot={dst}",
        url
    ]
    subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
    if os.path.exists(dst):
        print(f"Captured {filename} ({width}x{height}) - {os.path.getsize(dst)} bytes")
    else:
        print(f"Failed {filename}")

def main():
    # 1. Create temporary test HTML for Mobile Menu Open
    with open("index.html", "r", encoding="utf-8") as f:
        home_html = f.read()
    
    # Inject auto-trigger script right before </body>
    mobile_menu_html = home_html.replace(
        "</body>",
        """<script>
        window.addEventListener('DOMContentLoaded', () => {
          setTimeout(() => {
            const btn = document.getElementById('menu-toggle');
            if (btn) btn.click();
          }, 300);
        });
        </script></body>"""
    )
    with open("test-mobile-menu.html", "w", encoding="utf-8") as f:
        f.write(mobile_menu_html)

    # 2. Create temporary test HTML for Lightbox Open
    with open("work.html", "r", encoding="utf-8") as f:
        work_html = f.read()

    lightbox_html = work_html.replace(
        "</body>",
        """<script>
        window.addEventListener('DOMContentLoaded', () => {
          setTimeout(() => {
            if (typeof openLightbox === 'function') openLightbox(1);
          }, 300);
        });
        </script></body>"""
    )
    with open("test-lightbox.html", "w", encoding="utf-8") as f:
        f.write(lightbox_html)

    # 3. Create temporary test HTML for Demo Form Modal Open
    with open("contact.html", "r", encoding="utf-8") as f:
        contact_html = f.read()

    modal_html = contact_html.replace(
        "</body>",
        """<script>
        window.addEventListener('DOMContentLoaded', () => {
          setTimeout(() => {
            if (typeof showDemoSetupModal === 'function') {
              showDemoSetupModal('David Campbell', 'david@test.com.au', 'Engineering & CAD Solutions', 'Comprehensive chassis FEA stress analysis and CAD geometry validation.');
            }
          }, 300);
        });
        </script></body>"""
    )
    with open("test-contact-modal.html", "w", encoding="utf-8") as f:
        f.write(modal_html)

    # Start server
    t = threading.Thread(target=start_server, daemon=True)
    t.start()
    time.sleep(1.0)

    base = f"http://127.0.0.1:{PORT}"

    # Capture interactive states
    take_screenshot(f"{base}/test-mobile-menu.html", "interactive-mobile-menu-375.png", 375, 812)
    take_screenshot(f"{base}/test-lightbox.html", "interactive-lightbox-1440.png", 1440, 900)
    take_screenshot(f"{base}/test-contact-modal.html", "interactive-contact-modal-1440.png", 1440, 900)

    # Cleanup temporary test files
    for tmp in ["test-mobile-menu.html", "test-lightbox.html", "test-contact-modal.html"]:
        if os.path.exists(tmp):
            os.remove(tmp)
            print(f"Cleaned up {tmp}")

if __name__ == "__main__":
    main()

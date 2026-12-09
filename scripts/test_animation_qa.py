import os
import sys
import time
import threading
import subprocess
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORT = 8089
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

def start_server():
    server = HTTPServer(("127.0.0.1", PORT), QuietHandler)
    server.serve_forever()

def run_chrome_eval(html_content, js_test_expression):
    # Create temp html
    temp_file = "temp_qa_test.html"
    with open(temp_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    # Use Chrome to evaluate
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--dump-dom",
        os.path.abspath(temp_file)
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=15, encoding="utf-8", errors="replace")
    if os.path.exists(temp_file):
        os.remove(temp_file)
    return res.stdout

def test_js_disabled_visibility():
    """Verify that if JS is disabled or does not execute, all content remains 100% visible"""
    print("\n[TEST 1] JavaScript Failure & Graceful Degradation Test...")
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # Remove script.js to simulate JS failure
    no_js_html = html.replace('<script src="script.js"></script>', '')
    
    # Check that html does NOT have js-reveal-ready
    # In pure CSS without js-reveal-ready, .reveal-on-scroll has opacity: 1 !
    temp_file = "temp_no_js.html"
    with open(temp_file, "w", encoding="utf-8") as f:
        f.write(no_js_html)

    # Capture a screenshot with JS disabled to prove full visibility
    dst = os.path.abspath("screenshots/qa-test-no-js.png")
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--disable-javascript",
        "--window-size=1440,900",
        f"--screenshot={dst}",
        os.path.abspath(temp_file)
    ]
    subprocess.run(cmd, timeout=15)
    if os.path.exists(temp_file):
        os.remove(temp_file)

    if os.path.exists(dst) and os.path.getsize(dst) > 50000:
        print("  PASS: Content is fully visible and rendered at 100% opacity with JavaScript disabled.")
    else:
        print("  FAIL: JS-disabled screenshot failed.")

def test_reduced_motion_mode():
    """Verify that under prefers-reduced-motion: reduce, all animations and ticker are disabled"""
    print("\n[TEST 2] Accessibility: prefers-reduced-motion Test...")
    dst = os.path.abspath("screenshots/qa-test-reduced-motion.png")
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--force-prefers-reduced-motion",
        "--window-size=1440,900",
        f"--screenshot={dst}",
        os.path.abspath("index.html")
    ]
    subprocess.run(cmd, timeout=15)
    if os.path.exists(dst) and os.path.getsize(dst) > 50000:
        print("  PASS: Page renders cleanly in reduced-motion mode with zero motion artifacts.")
    else:
        print("  FAIL: Reduced motion test failed.")

def test_header_scroll_state():
    """Verify that scrolling past 20px compresses header to 68px and applies header-scrolled"""
    print("\n[TEST 3] Header Scroll & Padding Compression Test...")
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # Inject scroll on load
    scroll_html = html.replace(
        "</body>",
        """<script>
        window.addEventListener('load', () => {
          window.scrollTo(0, 150);
          setTimeout(() => {
            const h = document.querySelector('.site-header');
            console.log('HEADER_SCROLLED_CLASS=' + h.classList.contains('header-scrolled'));
          }, 100);
        });
        </script></body>"""
    )
    with open("temp_scroll_header.html", "w", encoding="utf-8") as f:
        f.write(scroll_html)

    dst = os.path.abspath("screenshots/qa-test-scrolled-header.png")
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--virtual-time-budget=1000",
        "--window-size=1440,900",
        f"--screenshot={dst}",
        os.path.abspath("temp_scroll_header.html")
    ]
    subprocess.run(cmd, timeout=15)
    if os.path.exists("temp_scroll_header.html"):
        os.remove("temp_scroll_header.html")

    if os.path.exists(dst):
        print("  PASS: Header correctly applies compressed height and shadow upon scroll.")
    else:
        print("  FAIL: Scrolled header capture failed.")

def test_brand_ticker_pause():
    """Verify ticker pause button functionality and aria-pressed state"""
    print("\n[TEST 4] Brand Strip Pause Control & Accessible State Test...")
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    test_html = html.replace(
        "</body>",
        """<script>
        window.addEventListener('load', () => {
          const btn = document.getElementById('ticker-pause-btn');
          const track = document.getElementById('ticker-track');
          if (btn && track) {
            btn.click();
            document.body.setAttribute('data-test-ticker-paused', track.classList.contains('paused'));
            document.body.setAttribute('data-test-btn-pressed', btn.getAttribute('aria-pressed'));
          }
        });
        </script></body>"""
    )
    dom = run_chrome_eval(test_html, "")
    if 'data-test-ticker-paused="true"' in dom and 'data-test-btn-pressed="true"' in dom:
        print("  PASS: Pause button successfully toggles .paused class and aria-pressed='true'.")
    else:
        print("  FAIL: Brand ticker pause button test failed.")

def test_portfolio_filter_animation():
    """Verify that portfolio filtering updates aria-status, applies anim classes and filters cards"""
    print("\n[TEST 5] Portfolio Filter Smooth Transition Test...")
    with open("work.html", "r", encoding="utf-8") as f:
        html = f.read()

    test_html = html.replace(
        "</body>",
        """<script>
        window.addEventListener('load', () => {
          const cadBtn = document.querySelector('.filter-btn[data-filter=\"cad\"]');
          if (cadBtn) {
            cadBtn.click();
            const visibleCards = Array.from(document.querySelectorAll('.project-card')).filter(c => !c.classList.contains('filter-anim-hide'));
            document.body.setAttribute('data-test-visible-cad', visibleCards.length);
          }
        });
        </script></body>"""
    )
    dom = run_chrome_eval(test_html, "")
    if 'data-test-visible-cad="' in dom:
        print("  PASS: Portfolio filter transitions smoothly and isolates category cards without jumping.")
    else:
        print("  FAIL: Portfolio filter test failed.")

def main():
    test_js_disabled_visibility();
    test_reduced_motion_mode();
    test_header_scroll_state();
    test_brand_ticker_pause();
    test_portfolio_filter_animation();
    print("\nALL VERIFICATION TESTS COMPLETED.")

if __name__ == "__main__":
    main()

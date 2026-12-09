import os
import subprocess

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OUTPUT_DIR = os.path.abspath("screenshots")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 1. Mobile Menu Open
with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

test_mobile = html.replace(
    "</head>",
    "<style>.main-nav { display: block !important; opacity: 1 !important; transform: none !important; position: fixed !important; top: 75px !important; left: 0 !important; right: 0 !important; background: #FFFFFF !important; box-shadow: 0 10px 30px rgba(0,0,0,0.1) !important; padding: 1.5rem !important; }</style></head>"
).replace(
    '<script src="script.js"></script>',
    '<script src="script.js"></script><script>document.getElementById("main-nav")?.classList.add("active"); document.getElementById("menu-toggle")?.classList.add("active");</script>'
)

with open("temp_mobile_nav.html", "w", encoding="utf-8") as f:
    f.write(test_mobile)

dst = os.path.join(OUTPUT_DIR, "interactive-mobile-menu-375.png")
cmd = [
    CHROME_PATH, "--headless=new", "--disable-gpu",
    "--window-size=375,812", f"--screenshot={dst}",
    os.path.abspath("temp_mobile_nav.html")
]
subprocess.run(cmd, timeout=15)
if os.path.exists("temp_mobile_nav.html"):
    os.remove("temp_mobile_nav.html")
print("Captured mobile menu:", os.path.getsize(dst))

# 2. Lightbox Open
with open("work.html", "r", encoding="utf-8") as f:
    work_html = f.read()

test_lb = work_html.replace(
    "</head>",
    "<style>.modal-backdrop-light { transition: none !important; opacity: 1 !important; display: flex !important; pointer-events: auto !important; }</style></head>"
).replace(
    '<script src="script.js"></script>',
    '<script src="script.js"></script><script>openLightbox(1);</script>'
)
with open("temp_lb.html", "w", encoding="utf-8") as f:
    f.write(test_lb)

dst = os.path.join(OUTPUT_DIR, "interactive-lightbox-1440.png")
cmd = [
    CHROME_PATH, "--headless=new", "--disable-gpu",
    "--window-size=1440,900", f"--screenshot={dst}",
    os.path.abspath("temp_lb.html")
]
subprocess.run(cmd, timeout=15)
if os.path.exists("temp_lb.html"):
    os.remove("temp_lb.html")
print("Captured lightbox modal:", os.path.getsize(dst))

# 3. Contact Demo Modal Open
with open("contact.html", "r", encoding="utf-8") as f:
    contact_html = f.read()

test_contact = contact_html.replace(
    "</head>",
    "<style>.modal-backdrop-light { transition: none !important; opacity: 1 !important; display: flex !important; pointer-events: auto !important; }</style></head>"
).replace(
    '<script src="script.js"></script>',
    '<script src="script.js"></script><script>showDemoSetupModal("David Campbell", "david@test.com.au", "Engineering & CAD Solutions", "Comprehensive FEA stress analysis.");</script>'
)
with open("temp_contact.html", "w", encoding="utf-8") as f:
    f.write(test_contact)

dst = os.path.join(OUTPUT_DIR, "interactive-contact-modal-1440.png")
cmd = [
    CHROME_PATH, "--headless=new", "--disable-gpu",
    "--window-size=1440,900", f"--screenshot={dst}",
    os.path.abspath("temp_contact.html")
]
subprocess.run(cmd, timeout=15)
if os.path.exists("temp_contact.html"):
    os.remove("temp_contact.html")
print("Captured contact modal:", os.path.getsize(dst))

# 4. Chatbot Widget Open
with open("index.html", "r", encoding="utf-8") as f:
    index_html = f.read()

test_chat = index_html.replace(
    "</head>",
    "<style>.assistant-window { display: flex !important; opacity: 1 !important; transform: none !important; pointer-events: auto !important; }</style></head>"
).replace(
    '<script src="script.js"></script>',
    '<script src="script.js"></script><script>const w = document.getElementById("assistant-window"); if(w) w.classList.add("active");</script>'
)
with open("temp_chat.html", "w", encoding="utf-8") as f:
    f.write(test_chat)

dst = os.path.join(OUTPUT_DIR, "interactive-chatbot-1440.png")
cmd = [
    CHROME_PATH, "--headless=new", "--disable-gpu",
    "--window-size=1440,900", f"--screenshot={dst}",
    os.path.abspath("temp_chat.html")
]
subprocess.run(cmd, timeout=15)
if os.path.exists("temp_chat.html"):
    os.remove("temp_chat.html")
print("Captured chatbot widget:", os.path.getsize(dst))

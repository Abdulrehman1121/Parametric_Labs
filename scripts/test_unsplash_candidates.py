import urllib.request
import json

# Let's search Unsplash API or test curated high-quality photos:
# We can curate specific photo IDs known for engineering, CAD, AI, architecture:
# For example:
# - CAD / Mechanical Gearbox: photo-1581092160607-ee22621dd758 (mechanical gears / precision engineering)
#   or photo-1581092335397-9583fe92d232 (high-tech engineering hardware)
# - AI / Neural Network: photo-1618005182384-a83a8bd57fbe or photo-1620712943543-bcc4688e7485 (neural network / AI visual)
#   or photo-1558494949-ef010cbdcc31 (data servers / networking)
# - Chatbot / Conversational UI / Tablet: photo-1551288049-bebda4e38f71 (modern analytics dashboard / UI)
# - 3D Animation / Fluid kinetic: photo-1634017839464-5c339ebe3cb4 (3D geometric render / kinetic wave)
# - Precision Handheld Instrument: photo-1581091226825-a6a2a5aee158 (precision robotics / sensor instrument)
# - Process / Blueprints table: photo-1503387762-592deb58ef4e (architectural blueprints / drafting table)
# - Studio exterior / Modern architecture: photo-1486406146926-c627a92ad1ab (modern architectural glass & concrete)

candidates = {
    "cad_engineering": "https://images.unsplash.com/photo-1581092160607-ee22621dd758?auto=format&fit=crop&w=1200&q=85",
    "ai_automation": "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?auto=format&fit=crop&w=1200&q=85",
    "ai_chatbot": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1200&q=85",
    "3d_animation": "https://images.unsplash.com/photo-1634017839464-5c339ebe3cb4?auto=format&fit=crop&w=1200&q=85",
    "precision_handheld": "https://images.unsplash.com/photo-1581092335397-9583fe92d232?auto=format&fit=crop&w=1200&q=85",
    "nexaflow_logistics": "https://images.unsplash.com/photo-1504384308090-c894fdcc538d?auto=format&fit=crop&w=1200&q=85",
    "process_table": "https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=1200&q=85",
    "contact_studio": "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=1200&q=85"
}

for name, url in candidates.items():
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = resp.read()
            print(f"OK: {name:20s} ({len(data)} bytes)")
    except Exception as e:
        print(f"FAIL: {name:20s} ({e})")


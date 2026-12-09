import os
import re
import glob
from collections import defaultdict

html_files = [f for f in glob.glob('**/*.html', recursive=True) if not any(x in f for x in ['.gemini', 'node_modules', 'brain'])]
js_files = [f for f in glob.glob('**/*.js', recursive=True) if not any(x in f for x in ['.gemini', 'node_modules', 'brain'])]

pattern = re.compile(r'["\'\(]([^"\'\)]+\.(?:webp|jpg|jpeg|png|svg|avif))["\'\)]', re.IGNORECASE)

# Let's inspect index.html, services.html, work.html, process.html, about.html, contact.html specifically
key_pages = ['index.html', 'services.html', 'work.html', 'process.html', 'about.html', 'contact.html', 'script.js']

print("--- Image references in key files ---")
for fpath in key_pages:
    if not os.path.exists(fpath):
        continue
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    matches = pattern.findall(content)
    # filter to assets/images
    assets = [m for m in matches if 'assets/images' in m]
    print(f"\n{fpath}: ({len(assets)} images)")
    for a in assets:
        print(f"  {a}")

# Check files on disk in assets/images
print("\n--- Files in assets/images ---")
if os.path.exists('assets/images'):
    imgs = os.listdir('assets/images')
    for img in sorted(imgs):
        size = os.path.getsize(os.path.join('assets/images', img))
        print(f"  {img} ({size} bytes)")


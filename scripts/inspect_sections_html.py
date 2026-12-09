with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re

print("=== HERO SECTION ===")
m = re.search(r'(<section[^>]*hero[^>]*>.*?</section>)', text, re.DOTALL)
if m: print(m.group(1)[:600])

print("\n=== BRAND STRIP SECTION ===")
m = re.search(r'(<section[^>]*brand-strip[^>]*>.*?</section>)', text, re.DOTALL)
if m: print(m.group(1)[:600])

print("\n=== PROCESS SECTION ===")
m = re.search(r'(<section[^>]*id="process"[^>]*>.*?</section>)', text, re.DOTALL)
if m: print(m.group(1)[:600])

print("\n=== STATS SECTION ===")
m = re.search(r'(<section[^>]*stats[^>]*>.*?</section>)', text, re.DOTALL)
if not m:
    m = re.search(r'(<div[^>]*stats-banner[^>]*>.*?</div>)', text, re.DOTALL)
if m: print(m.group(1)[:600])

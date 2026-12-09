import glob
import re

pages = ['index.html', 'services.html', 'work.html', 'process.html', 'about.html', 'contact.html']

for page in pages:
    with open(page, 'r', encoding='utf-8') as f:
        html = f.read()
    print(f"=== {page} ===")
    classes = set(re.findall(r'class="([^"]*)"', html))
    card_classes = [c for c in classes if any(k in c for k in ['card', 'grid', 'step', 'intro', 'header', 'bio', 'media'])]
    for cc in sorted(card_classes)[:15]:
        print(" ", cc)

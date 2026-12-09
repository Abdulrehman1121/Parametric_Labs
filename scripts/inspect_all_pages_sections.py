import glob

pages = ['index.html', 'services.html', 'work.html', 'process.html', 'about.html', 'contact.html']

for p in pages:
    with open(p, 'r', encoding='utf-8') as f:
        content = f.read()
    import re
    sections = re.findall(r'<section[^>]*class="([^"]*)"', content)
    ids = re.findall(r'<section[^>]*id="([^"]*)"', content)
    print(f"=== {p} ===")
    print("  classes:", sections[:8])
    print("  ids:", ids[:8])

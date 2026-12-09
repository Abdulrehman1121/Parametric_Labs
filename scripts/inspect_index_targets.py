with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx1 = text.find('brand-strip-section')
print("=== BRAND STRIP ===")
print(text[idx1:idx1+800])

idx2 = text.find('stats-banner')
print("\n=== STATS BANNER ===")
print(text[idx2:idx2+800])

with open('style.css', 'r', encoding='utf-8') as f:
    css = f.read()

import re
print("=== HEADER STYLES ===")
idx = css.find('.site-header')
print(css[idx:idx+600])

print("\n=== BRAND STRIP STYLES ===")
idx = css.find('.brand-strip')
print(css[idx:idx+600])

print("\n=== PROCESS STYLES ===")
idx = css.find('process')
while idx != -1:
    print(css[max(0, idx-30):idx+250])
    print("---")
    idx = css.find('process', idx + 100)
    if idx > 25000: break

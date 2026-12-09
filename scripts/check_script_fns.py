with open('script.js', 'r', encoding='utf-8') as f:
    js = f.read()

print("Functions in script.js:")
import re
fns = re.findall(r'function\s+([a-zA-Z0-9_]+)\s*\(', js)
print(fns)

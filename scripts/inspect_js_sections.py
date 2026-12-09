with open('script.js', 'r', encoding='utf-8') as f:
    js = f.read()

import re
print("Length of script.js:", len(js))

# Let's inspect sections in script.js
sections = re.findall(r'/\* =+.*?\*/', js, re.DOTALL)
for s in sections:
    print(s[:100].strip())

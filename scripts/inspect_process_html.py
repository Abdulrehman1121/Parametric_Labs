with open('process.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'<div class="process-[^"]*"[^>]*>|<h3>[^<]*</h3>|<div class="step-[^"]*"[^>]*>', text)
for m in matches[:15]:
    print(m)

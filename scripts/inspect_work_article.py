with open('work.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'<article[^>]*class="([^"]*)"', text)
print("Article classes in work.html:", matches[:10])

idx = text.find('<article')
print(text[idx:idx+800])

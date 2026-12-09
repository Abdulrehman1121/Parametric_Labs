with open('script.js', 'r', encoding='utf-8') as f:
    js = f.read()

idx1 = js.find('1. HEADER & NAVIGATION')
idx3 = js.find('3. PORTFOLIO FILTER')
print(js[idx1:idx3])

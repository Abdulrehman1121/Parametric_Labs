with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('brand-strip-section')
print(repr(text[idx:idx+900]))

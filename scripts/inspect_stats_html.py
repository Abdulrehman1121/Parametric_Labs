with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="stats-banner"')
print(text[idx-50:idx+1200])

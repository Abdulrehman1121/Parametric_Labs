with open('style.css', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('.process-layout-track')
print(text[idx:idx+1000])

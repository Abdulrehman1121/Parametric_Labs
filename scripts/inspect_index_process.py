with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('process-layout-track')
print(text[idx-200:idx+400])

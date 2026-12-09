with open('style.css', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('.portfolio-card')
if idx != -1:
    print(text[idx:idx+800])
else:
    print("portfolio-card not found")
    idx = text.find('portfolio')
    print(text[idx:idx+600])

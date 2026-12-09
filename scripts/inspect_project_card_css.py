with open('style.css', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('.project-card')
print(text[idx:idx+800])

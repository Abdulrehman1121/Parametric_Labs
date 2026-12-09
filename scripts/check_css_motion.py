with open('style.css', 'r', encoding='utf-8') as f:
    text = f.read()

print("File size:", len(text))
# Check if prefers-reduced-motion exists
idx = text.find('prefers-reduced-motion')
if idx != -1:
    print("Found existing prefers-reduced-motion at", idx)
    print(text[idx:idx+400])

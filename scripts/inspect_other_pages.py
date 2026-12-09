from bs4 import BeautifulSoup

for page in ['process.html', 'contact.html', 'about.html']:
    with open(page, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    print(f"=== {page} ===")
    for img in soup.find_all('img'):
        print(f"  src={img.get('src')} | alt={img.get('alt')}")


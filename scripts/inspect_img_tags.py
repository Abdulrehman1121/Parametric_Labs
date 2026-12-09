from bs4 import BeautifulSoup
import glob

pages = ['index.html', 'services.html', 'work.html', 'process.html', 'about.html', 'contact.html']

for page in pages:
    print(f"\n==================== {page} ====================")
    with open(page, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    for img in soup.find_all('img'):
        src = img.get('src')
        alt = img.get('alt', '')
        parent = img.parent.name
        grandparent = img.parent.parent.name if img.parent.parent else ''
        # find closest section or div with id/class
        container = img.find_parent(['section', 'header', 'footer', 'div'])
        c_info = f"{container.name}#{container.get('id', '')}.{'.'.join(container.get('class', []))}" if container else ''
        print(f"  [{c_info[:40]}] src={src} | alt={alt[:30]}")


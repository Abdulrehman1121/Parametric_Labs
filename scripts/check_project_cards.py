from bs4 import BeautifulSoup

for page in ['index.html', 'work.html']:
    with open(page, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    cards = soup.select('.project-card')
    print(f"=== {page}: {len(cards)} cards ===")
    for c in cards:
        pid = c.get('data-project-id')
        title = c.select_one('.project-title')
        img = c.select_one('img')
        t_text = title.get_text(strip=True) if title else ""
        i_src = img.get('src') if img else ""
        print(f"  Card {pid}: title={t_text} | img={i_src}")


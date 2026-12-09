from bs4 import BeautifulSoup

for page in ['index.html', 'services.html']:
    with open(page, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    cards = soup.select('.service-card')
    print(f"=== {page}: {len(cards)} service cards ===")
    for c in cards:
        num = c.select_one('.service-number')
        title = c.select_one('.service-title')
        img = c.select_one('img')
        n_text = num.get_text(strip=True) if num else ""
        t_text = title.get_text(strip=True) if title else ""
        i_src = img.get('src') if img else ""
        print(f"  Service {n_text}: title={t_text:32s} | img={i_src}")


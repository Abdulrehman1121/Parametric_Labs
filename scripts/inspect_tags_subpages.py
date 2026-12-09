with open('services.html', 'r', encoding='utf-8') as f:
    s_html = f.read()

import re
print("--- SERVICES TAGS ---")
print(re.findall(r'<(?:article|div|section)[^>]*class="([^"]*service[^"]*)"', s_html)[:10])

with open('about.html', 'r', encoding='utf-8') as f:
    a_html = f.read()
print("--- ABOUT TAGS ---")
print(re.findall(r'<(?:article|div|section)[^>]*class="([^"]*about[^"]*)"', a_html)[:10])

with open('contact.html', 'r', encoding='utf-8') as f:
    c_html = f.read()
print("--- CONTACT TAGS ---")
print(re.findall(r'<(?:article|div|section)[^>]*class="([^"]*contact[^"]*)"', c_html)[:10])

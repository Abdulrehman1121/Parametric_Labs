import os
import re

# 1. Update services.html
with open('services.html', 'r', encoding='utf-8') as f:
    s_html = f.read()

if 'blueprint-line-accent' not in s_html:
    s_html = re.sub(
        r'(<header class="page-intro-header"[^>]*>.*?<p class="section-lead"[^>]*>.*?</p>)',
        r'\1\n        <span class="blueprint-line-accent" aria-hidden="true" style="margin: 0.75rem auto 0;"></span>',
        s_html,
        flags=re.DOTALL
    )

s_html = s_html.replace('class="service-detail-item"', 'class="service-detail-item reveal-on-scroll"')
with open('services.html', 'w', encoding='utf-8') as f:
    f.write(s_html)
print("Updated services.html")

# 2. Update work.html
with open('work.html', 'r', encoding='utf-8') as f:
    w_html = f.read()

if 'blueprint-line-accent' not in w_html:
    w_html = re.sub(
        r'(<header class="page-intro-header"[^>]*>.*?<p class="section-lead"[^>]*>.*?</p>)',
        r'\1\n        <span class="blueprint-line-accent" aria-hidden="true" style="margin: 0.75rem auto 0;"></span>',
        w_html,
        flags=re.DOTALL
    )

w_html = w_html.replace('class="portfolio-grid"', 'class="portfolio-grid stagger-grid reveal-on-scroll"')
with open('work.html', 'w', encoding='utf-8') as f:
    f.write(w_html)
print("Updated work.html")

# 3. Update process.html
with open('process.html', 'r', encoding='utf-8') as f:
    p_html = f.read()

if 'blueprint-line-accent' not in p_html:
    p_html = re.sub(
        r'(<header class="page-intro-header"[^>]*>.*?<p class="section-lead"[^>]*>.*?</p>)',
        r'\1\n        <span class="blueprint-line-accent" aria-hidden="true" style="margin: 0.75rem auto 0;"></span>',
        p_html,
        flags=re.DOTALL
    )

p_html = p_html.replace('class="process-layout-track"', 'class="process-layout-track reveal-on-scroll"')
p_html = p_html.replace('class="faq-accordion-wrap"', 'class="faq-accordion-wrap reveal-on-scroll"')
with open('process.html', 'w', encoding='utf-8') as f:
    f.write(p_html)
print("Updated process.html")

# 4. Update about.html
with open('about.html', 'r', encoding='utf-8') as f:
    a_html = f.read()

if 'blueprint-line-accent' not in a_html:
    a_html = re.sub(
        r'(<header class="page-intro-header"[^>]*>.*?<p class="section-lead"[^>]*>.*?</p>)',
        r'\1\n        <span class="blueprint-line-accent" aria-hidden="true" style="margin: 0.75rem auto 0;"></span>',
        a_html,
        flags=re.DOTALL
    )

a_html = a_html.replace('class="container about-split-view">\n      <div>', 'class="container about-split-view">\n      <div class="reveal-on-scroll">')
a_html = a_html.replace('class="about-studio-frame"', 'class="about-studio-frame reveal-on-scroll"')
a_html = a_html.replace('class="about-specs-grid"', 'class="about-specs-grid stagger-grid reveal-on-scroll"')
with open('about.html', 'w', encoding='utf-8') as f:
    f.write(a_html)
print("Updated about.html")

# 5. Update contact.html
with open('contact.html', 'r', encoding='utf-8') as f:
    c_html = f.read()

if 'blueprint-line-accent' not in c_html:
    c_html = re.sub(
        r'(<header class="page-intro-header"[^>]*>.*?<p class="section-lead"[^>]*>.*?</p>)',
        r'\1\n        <span class="blueprint-line-accent" aria-hidden="true" style="margin: 0.75rem auto 0;"></span>',
        c_html,
        flags=re.DOTALL
    )

c_html = c_html.replace('class="container contact-layout-grid">\n      <!-- Left Column: Direct Contact Info & Verification Badges -->\n      <div>', 'class="container contact-layout-grid">\n      <!-- Left Column: Direct Contact Info & Verification Badges -->\n      <div class="reveal-on-scroll">')
c_html = c_html.replace('<div class="card" style="padding: 2.25rem;', '<div class="card reveal-on-scroll" style="padding: 2.25rem;')
with open('contact.html', 'w', encoding='utf-8') as f:
    f.write(c_html)
print("Updated contact.html")

# 6. Update 404.html
with open('404.html', 'r', encoding='utf-8') as f:
    four_html = f.read()

if 'blueprint-line-accent' not in four_html:
    four_html = four_html.replace(
        '<span class="badge" style="margin-bottom: 1rem;">Error 404 &bull; Coordinate Not Located</span>',
        '<span class="badge" style="margin-bottom: 1rem;">Error 404 &bull; Coordinate Not Located</span>\n          <span class="blueprint-line-accent" aria-hidden="true" style="margin: 0.5rem auto 1.25rem;"></span>'
    )
    with open('404.html', 'w', encoding='utf-8') as f:
        f.write(four_html)
print("Updated 404.html")

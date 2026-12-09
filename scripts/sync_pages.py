import os
import re

subdirs = ['services', 'work', 'process', 'about', 'contact', 'privacy', 'terms']

for folder in subdirs:
    root_file = f"{folder}.html"
    dest_file = os.path.join(folder, "index.html")

    if not os.path.exists(root_file):
        print(f"Skipping {root_file} (not found)")
        continue

    with open(root_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Adjust asset links for 1 level deeper
    content = content.replace('href="style.css"', 'href="../style.css"')
    content = content.replace('href="parametric-icon.png"', 'href="../parametric-icon.png"')
    content = content.replace('src="parametric-icon.png"', 'src="../parametric-icon.png"')
    content = content.replace('src="script.js"', 'src="../script.js"')

    # Adjust relative image links
    content = re.sub(r'src="(?:./)?assets/', 'src="../assets/', content)
    content = re.sub(r'href="(?:./)?assets/', 'href="../assets/', content)

    # Adjust navigation links
    content = content.replace('href="./"', 'href="../"')
    content = content.replace('href="services/"', 'href="../services/"')
    content = content.replace('href="work/"', 'href="../work/"')
    content = content.replace('href="process/"', 'href="../process/"')
    content = content.replace('href="about/"', 'href="../about/"')
    content = content.replace('href="contact/"', 'href="../contact/"')
    content = content.replace('href="privacy/"', 'href="../privacy/"')
    content = content.replace('href="terms/"', 'href="../terms/"')
    content = re.sub(r'href="services/#', 'href="../services/#', content)

    with open(dest_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Synchronized {dest_file} from {root_file}")

print("Directory index synchronization completed.")


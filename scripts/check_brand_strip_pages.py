import glob

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if 'brand-strip' in c:
        print(f, "has brand-strip")

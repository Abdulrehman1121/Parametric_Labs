import os
import hashlib
from PIL import Image

def get_hash(path):
    with open(path, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

files = os.listdir('assets/images')
hashes = {}
duplicates = []

for f in sorted(files):
    p = os.path.join('assets/images', f)
    if os.path.isfile(p):
        h = get_hash(p)
        if h in hashes:
            duplicates.append((f, hashes[h]))
        else:
            hashes[h] = f

print("--- Exact file duplicates by MD5 hash ---")
for d, orig in duplicates:
    print(f"{d} is identical to {orig}")

print("\n--- Image dimensions and descriptions ---")
for f in sorted(files):
    p = os.path.join('assets/images', f)
    if os.path.isfile(p) and (f.endswith('.webp') or f.endswith('.jpg') or f.endswith('.png')):
        try:
            im = Image.open(p)
            print(f"{f:35s}: {im.size} {im.format} ({os.path.getsize(p)} bytes)")
        except Exception as e:
            print(f"{f:35s}: error {e}")


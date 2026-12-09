import os
from PIL import Image

files = sorted(os.listdir('assets/images'))
print(f"Total files in assets/images: {len(files)}")
for f in files:
    p = os.path.join('assets/images', f)
    if os.path.isfile(p):
        print(f"  {f} ({os.path.getsize(p)} bytes)")


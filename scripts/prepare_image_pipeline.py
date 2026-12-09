import os
import glob
from PIL import Image

BRAIN_DIR = r"C:\Users\FIVE STAR COMPUTER\.gemini\antigravity\brain\9d461925-190a-40e8-8890-12eb25141ad2"
DEST_DIR = r"c:\Users\FIVE STAR COMPUTER\Desktop\ParametricLabs\assets\images"

def convert_and_save(src_path, dest_filename, size=(800, 600), quality=88):
    os.makedirs(DEST_DIR, exist_ok=True)
    dest_path = os.path.join(DEST_DIR, dest_filename)
    try:
        with Image.open(src_path) as im:
            im = im.convert("RGB")
            # crop to aspect ratio if needed
            w, h = im.size
            target_w, target_h = size
            target_ratio = target_w / target_h
            current_ratio = w / h

            if current_ratio > target_ratio:
                # too wide, crop sides
                new_w = int(target_ratio * h)
                offset = (w - new_w) // 2
                im = im.crop((offset, 0, offset + new_w, h))
            elif current_ratio < target_ratio:
                # too tall, crop top/bottom
                new_h = int(w / target_ratio)
                offset = (h - new_h) // 2
                im = im.crop((0, offset, w, offset + new_h))

            im = im.resize(size, Image.Resampling.LANCZOS)
            im.save(dest_path, "WEBP", quality=quality)
            print(f"Processed: {src_path} -> {dest_path} ({os.path.getsize(dest_path)} bytes)")
            return True
    except Exception as e:
        print(f"Error processing {src_path}: {e}")
        return False

print("Image pipeline ready.")


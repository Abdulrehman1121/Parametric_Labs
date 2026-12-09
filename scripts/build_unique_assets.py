import os
import urllib.request
import numpy as np
from PIL import Image
import itertools

BRAIN_DIR = r"C:\Users\FIVE STAR COMPUTER\.gemini\antigravity\brain\9d461925-190a-40e8-8890-12eb25141ad2"
DEST_DIR = r"c:\Users\FIVE STAR COMPUTER\Desktop\ParametricLabs\assets\images"
os.makedirs(DEST_DIR, exist_ok=True)

def process_image(src, dest_name, size=(800, 600), quality=88):
    dest_path = os.path.join(DEST_DIR, dest_name)
    im = None
    if src.startswith("http://") or src.startswith("https://"):
        req = urllib.request.Request(src, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15) as resp:
            import io
            im = Image.open(io.BytesIO(resp.read()))
    else:
        # local file path
        if not os.path.isabs(src):
            src = os.path.join(BRAIN_DIR, src)
        im = Image.open(src)
    
    im = im.convert("RGB")
    w, h = im.size
    target_w, target_h = size
    target_ratio = target_w / target_h
    current_ratio = w / h

    if current_ratio > target_ratio:
        # crop sides
        new_w = int(target_ratio * h)
        offset = (w - new_w) // 2
        im = im.crop((offset, 0, offset + new_w, h))
    elif current_ratio < target_ratio:
        # crop top/bottom
        new_h = int(w / target_ratio)
        offset = (h - new_h) // 2
        im = im.crop((0, offset, w, offset + new_h))

    im = im.resize(size, Image.Resampling.LANCZOS)
    im.save(dest_path, "WEBP", quality=quality)
    print(f"SAVED: {dest_name:32s} | size={im.size} | bytes={os.path.getsize(dest_path)}")
    return dest_path

manifest = {
    # 10 Services
    "service-3d-modelling.webp": "service_3d_modelling_new_1794443692629.jpg",
    "service-3d-animation.webp": "https://images.unsplash.com/photo-1634017839464-5c339ebe3cb4?auto=format&fit=crop&w=1200&q=85",
    "service-engineering-cad.webp": "https://images.unsplash.com/photo-1581092160607-ee22621dd758?auto=format&fit=crop&w=1200&q=85",
    "service-civil-architecture.webp": "project_lumina_1793206544444.jpg",
    "service-web-development.webp": "project_vertex_1794443651992.jpg",
    "service-branding.webp": "service_branding_1794443685901.jpg",
    "service-ai-automation.webp": "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?auto=format&fit=crop&w=1200&q=85",
    "service-ai-chatbot.webp": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1200&q=85",
    "service-stress-simulation.webp": "service_stress_simulation_1794443646111.jpg",
    "service-design-optimisation.webp": "service_design_optimisation_1794443665572.jpg",

    # 6 Portfolio Projects
    "portfolio-01.webp": "project_aerovane_1793206474705.jpg",
    "portfolio-02.webp": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1200&q=85",
    "portfolio-03.webp": "project_nexus_1793206620423.jpg",
    "portfolio-04.webp": "https://images.unsplash.com/photo-1504384308090-c894fdcc538d?auto=format&fit=crop&w=1200&q=85",
    "portfolio-05.webp": "https://images.unsplash.com/photo-1507238691740-187a5b1d37b8?auto=format&fit=crop&w=1200&q=85",
    "portfolio-06.webp": "https://images.unsplash.com/photo-1581092580497-e0d23cbdf1dc?auto=format&fit=crop&w=1200&q=85",

    # Process and Contact Pages
    "process-workflow.webp": "https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=1200&q=85",
    "contact-studio.webp": "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=1200&q=85"
}

print("=== Generating and converting all assets ===")
for dest, src in manifest.items():
    size = (1200, 675) if dest.startswith("process-") or dest.startswith("contact-") else (800, 600)
    process_image(src, dest, size=size)

print("\n=== Pairwise image difference audit across all generated assets ===")
vectors = {}
for dest in manifest.keys():
    p = os.path.join(DEST_DIR, dest)
    im = Image.open(p).convert("RGB").resize((32, 32), Image.Resampling.LANCZOS)
    vectors[dest] = np.array(im, dtype=np.float32)

flagged = 0
for f1, f2 in itertools.combinations(sorted(vectors.keys()), 2):
    v1 = vectors[f1]
    v2 = vectors[f2]
    diff = np.mean(np.abs(v1 - v2))
    corr = np.corrcoef(v1.flatten(), v2.flatten())[0, 1]
    if diff < 15.0 or corr > 0.85:
        print(f"WARNING: High similarity between {f1} and {f2} (diff={diff:.2f}, corr={corr:.2f})")
        flagged += 1

if flagged == 0:
    print("ALL 18 ASSETS ARE 100% DISTINCT AND UNIQUE! ZERO DUPLICATES FOUND!")
else:
    print(f"Total flagged pairs: {flagged}")


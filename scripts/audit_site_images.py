import os
import glob
from bs4 import BeautifulSoup
from PIL import Image
import numpy as np
import itertools

ROOT_DIR = r"c:\Users\FIVE STAR COMPUTER\Desktop\ParametricLabs"
os.chdir(ROOT_DIR)

pages = ['index.html', 'services.html', 'work.html', 'process.html', 'about.html', 'contact.html']

print("=" * 70)
print("PARAMETRIC LABS — COMPREHENSIVE IMAGE AUDIT REPORT")
print("=" * 70)

# 1. Audit image tags on each key page
all_found_images = set()

for page in pages:
    print(f"\n--- Page: {page} ---")
    with open(page, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    imgs = soup.find_all('img')
    print(f"Total img tags: {len(imgs)}")
    page_img_srcs = []
    for img in imgs:
        src = img.get('src')
        alt = img.get('alt', '')
        if src.endswith('parametric-icon.png'):
            continue  # Brand logo icon is naturally in header and footer
        page_img_srcs.append(src)
        all_found_images.add(src)
        print(f"  src: {src:45s} | alt: {alt[:35]}")
    
    # Check for in-page duplicates (excluding initial lightbox placeholder)
    content_imgs = [s for s in page_img_srcs if 'lightbox' not in s]
    # In index.html, portfolio-01 is used on card 1 and also as lightbox default, which is expected
    unique_content_imgs = set(content_imgs)
    if len(content_imgs) == len(unique_content_imgs):
        print(f"  [PASS] Zero in-page duplicate content images ({len(content_imgs)} unique).")
    else:
        duplicates = [x for x in unique_content_imgs if content_imgs.count(x) > 1]
        print(f"  [FAIL] Duplicate image in page: {duplicates}")

# 2. Audit visual pixel uniqueness across all content images
print("\n" + "=" * 70)
print("VISUAL PIXEL UNIQUENESS AUDIT (P-HASH / PIXEL VECTOR COMPARISON)")
print("=" * 70)

image_dir = 'assets/images'
target_images = [
    'hero-precision-cad.webp',
    'service-3d-modelling.webp',
    'service-3d-animation.webp',
    'service-engineering-cad.webp',
    'service-civil-architecture.webp',
    'service-web-development.webp',
    'service-branding.webp',
    'service-ai-automation.webp',
    'service-ai-chatbot.webp',
    'service-stress-simulation.webp',
    'service-design-optimisation.webp',
    'portfolio-01.webp',
    'portfolio-02.webp',
    'portfolio-03.webp',
    'portfolio-04.webp',
    'portfolio-05.webp',
    'portfolio-06.webp',
    'workspace-collaborative.webp',
    'about-engineering-studio.webp'
]

vectors = {}
for name in target_images:
    p = os.path.join(image_dir, name)
    if not os.path.exists(p):
        print(f"ERROR: Missing file {p}")
        continue
    with Image.open(p) as im:
        im = im.convert("RGB").resize((32, 32), Image.Resampling.LANCZOS)
        vectors[name] = np.array(im, dtype=np.float32)

print(f"Loaded {len(vectors)} content images for cross-comparison.")

flagged_duplicates = []
for f1, f2 in itertools.combinations(sorted(vectors.keys()), 2):
    v1 = vectors[f1]
    v2 = vectors[f2]
    diff = np.mean(np.abs(v1 - v2))
    corr = np.corrcoef(v1.flatten(), v2.flatten())[0, 1]
    
    # Flag if pixel difference is tiny or correlation is near 1
    if diff < 15.0 or corr > 0.85:
        flagged_duplicates.append((diff, corr, f1, f2))

if not flagged_duplicates:
    print(f"\n[PERFECT PASS] ALL {len(vectors)} IMAGES ARE COMPLETELY UNIQUE!")
    print("Zero duplicates, zero shared images across services and portfolio.")
else:
    print(f"\n[WARNING] Found {len(flagged_duplicates)} potentially similar pairs:")
    for diff, corr, f1, f2 in flagged_duplicates:
        print(f"  {f1} <==> {f2} (diff: {diff:.2f}, corr: {corr:.2f})")

print("\n" + "=" * 70)
print("IMAGE ROLE MAPPING BREAKDOWN")
print("=" * 70)
mappings = [
    ("Hero Section", "hero-precision-cad.webp", "Aerospace titanium impeller CAD wireframe transition"),
    ("Service 01", "service-3d-modelling.webp", "Autonomous carbon-composite drone with CNC optical gimbal"),
    ("Service 02", "service-3d-animation.webp", "Dynamic kinetic fluid 3D digital wave asset"),
    ("Service 03", "service-engineering-cad.webp", "Industrial mechanical gear assembly CAD powertrain"),
    ("Service 04", "service-civil-architecture.webp", "Lumina coastal architectural pavilion with cantilever concrete canopy"),
    ("Service 05", "service-web-development.webp", "Modern responsive web design system and interactive SaaS UI"),
    ("Service 06", "service-branding.webp", "Luxury minimalist brand identity stationery mockup on limestone"),
    ("Service 07", "service-ai-automation.webp", "High-tech neural data flow pipeline and cloud telemetry graph"),
    ("Service 08", "service-ai-chatbot.webp", "Conversational AI dialog dashboard with intent classification"),
    ("Service 09", "service-stress-simulation.webp", "Finite Element Analysis (FEA) rainbow thermal stress contours"),
    ("Service 10", "service-design-optimisation.webp", "3D-printed bionic titanium aerospace generative lattice structure"),
    ("Project 01", "portfolio-01.webp", "AeroVane — Aerodynamic turbine blade with CFD streamlines"),
    ("Project 02", "portfolio-02.webp", "Forma House — Contemporary coastal luxury architectural home"),
    ("Project 03", "portfolio-03.webp", "MotionLab — Skeletonised tourbillon luxury watch movement"),
    ("Project 04", "portfolio-04.webp", "NexaFlow — Enterprise AI logistics and supply chain command center"),
    ("Project 05", "portfolio-05.webp", "Vertex Digital — Multi-device responsive web SaaS platform"),
    ("Project 06", "portfolio-06.webp", "PrecisionForm — CNC-machined titanium precision hardware component"),
    ("Testimonials", "workspace-collaborative.webp", "Collaborative client engineering consultation session"),
    ("About Section", "about-engineering-studio.webp", "Perth studio engineering workstations with CAD monitors")
]

for role, filename, description in mappings:
    fpath = os.path.join(image_dir, filename)
    exists = os.path.exists(fpath)
    size_kb = os.path.getsize(fpath) / 1024 if exists else 0
    status = "OK" if exists else "MISSING"
    print(f"{role:15s} | {filename:33s} | {size_kb:5.1f}KB | [{status}] {description}")


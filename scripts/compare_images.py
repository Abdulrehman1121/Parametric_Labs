from PIL import Image
import os
import itertools
import numpy as np

def get_image_vector(path):
    try:
        im = Image.open(path).convert('RGB').resize((32, 32), Image.Resampling.LANCZOS)
        return np.array(im, dtype=np.float32)
    except Exception as e:
        return None

img_dir = 'assets/images'
files = [f for f in os.listdir(img_dir) if f.endswith('.webp') or f.endswith('.jpg')]

vectors = {}
for f in files:
    p = os.path.join(img_dir, f)
    vec = get_image_vector(p)
    if vec is not None:
        vectors[f] = vec

print(f"Loaded {len(vectors)} images.")

# Compute pairwise mean squared error or normalized cross correlation
similar_pairs = []
for f1, f2 in itertools.combinations(sorted(vectors.keys()), 2):
    v1 = vectors[f1]
    v2 = vectors[f2]
    # normalize
    diff = np.mean(np.abs(v1 - v2))
    corr = np.corrcoef(v1.flatten(), v2.flatten())[0, 1]
    if diff < 25.0 or corr > 0.85:
        similar_pairs.append((diff, corr, f1, f2))

similar_pairs.sort(key=lambda x: x[0])

print(f"\nFound {len(similar_pairs)} visually similar pairs (diff < 25 or corr > 0.85):")
for diff, corr, f1, f2 in similar_pairs:
    print(f"diff={diff:6.2f} | corr={corr:5.2f} | {f1} <==> {f2}")


from PIL import Image
import numpy as np

pairs = [
    ('service-ai-automation.webp', 'service-branding.webp'),
    ('service-branding.webp', 'service-web-development.webp'),
    ('service-ai-chatbot.webp', 'service-ai-automation.webp'),
    ('service-3d-modelling.webp', 'service-civil-architecture.webp'),
    ('service-engineering-cad.webp', 'service-stress-simulation.webp'),
    ('service-engineering-cad.webp', 'service-design-optimisation.webp'),
    ('portfolio-05.webp', 'portfolio-08.webp'),
    ('portfolio-01.webp', 'portfolio-06.webp')
]

for f1, f2 in pairs:
    im1 = np.array(Image.open('assets/images/' + f1).convert('RGB'))
    im2 = np.array(Image.open('assets/images/' + f2).convert('RGB'))
    diff = np.abs(im1.astype(float) - im2.astype(float)).mean()
    max_diff = np.abs(im1.astype(float) - im2.astype(float)).max()
    print(f"{f1} vs {f2}: mean pixel diff = {diff:.2f}, max pixel diff = {max_diff:.2f}")


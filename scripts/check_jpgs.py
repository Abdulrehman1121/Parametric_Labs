from PIL import Image
import numpy as np

jpg_projects = [
    'project-aerovane.jpg',
    'project-apex.jpg',
    'project-kinetix.jpg',
    'project-lumina.jpg',
    'project-nexus.jpg',
    'project-omniassist.jpg',
    'project-solaris.jpg',
    'project-stratos.jpg',
    'project-veloce.jpg'
]

for p in jpg_projects:
    im = Image.open('assets/images/' + p)
    print(f"{p}: size={im.size}, format={im.format}")

jpg_services = [
    'service-1-3d-model.jpg',
    'service-2-animation.jpg',
    'service-3-cad.jpg',
    'service-4-architecture.jpg',
    'service-5-web.jpg',
    'service-6-branding.jpg',
    'service-7-ai-auto.jpg',
    'service-8-chatbot.jpg',
    'service-9-stress.jpg',
    'service-10-optimization.jpg'
]

print("\nServices JPG:")
for s in jpg_services:
    im = Image.open('assets/images/' + s)
    print(f"{s}: size={im.size}, format={im.format}")


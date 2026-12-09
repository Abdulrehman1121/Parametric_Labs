from PIL import Image
import numpy as np

for i in range(1, 11):
    f = f'assets/images/service-{i}-*.jpg'
    import glob
    matches = glob.glob(f)
    if matches:
        p = matches[0]
        im = Image.open(p)
        arr = np.array(im)
        print(f"{os.path.basename(p)}: shape={arr.shape}, mean_rgb={arr.mean(axis=(0,1))}, std_rgb={arr.std(axis=(0,1))}")


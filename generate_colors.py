
from PIL import Image
import os
import pandas as pd
import numpy as np

def generate_hsv_cube_images(
    n_hue=30, n_saturation=30, n_value=30,   # 10*7*3=210 images (~200)
    size=256,
    save_path='red_different_sat'
):
    os.makedirs(save_path, exist_ok=True)
    image_info = []

    # PIL uses 0–255 for H, S, V (OpenCV H is 0-179, but here we use PIL!)
    hue_values =[0] # [int(h) for h in np.linspace(0, 255, n_hue, endpoint=True)]
    sat_values = [int(s) for s in np.linspace(0, 255, n_saturation)]
   # val_values = [int(v) for v in np.linspace(0, 255, n_value)]
   # sat_values = [200]
    val_values = [200]  
    idx = 1
    for h in hue_values:
        for s in sat_values:
            for v in val_values:
                color_hsv = (h, s, v)
                # Solid HSV image, then convert to RGB
                img = Image.new('HSV', (size, size), color_hsv).convert('RGB')
                filename = f"h{h}_s{s}_v{v}.png"
                img.save(os.path.join(save_path, filename), quality=95)
                image_info.append((filename, h, s, v))
                idx += 1

    # Save CSV for reference
    df = pd.DataFrame(image_info, columns=['Filename', 'Hue', 'Saturation', 'Value'])
    df.to_csv(os.path.join(save_path, 'image_data.csv'), index=False)
    print(f"Saved {len(image_info)} images and CSV to {save_path}")

if __name__ == "__main__":
    generate_hsv_cube_images()


from PIL import Image
import os
import pandas as pd
import numpy as np

def generate_rgb_cube_images(
    n_red=6, n_green=6, n_blue=6,   # 10*7*3=210 images (~200)
    size=256,
    save_path='no_figure_all_colors_RGB'
):
    os.makedirs(save_path, exist_ok=True)
    image_info = []

    # PIL uses 0–255 for H, S, V (OpenCV ris 0-179, but here we use PIL!)
    red_values = [int(s) for s in np.linspace(0, 255, n_red)] # [int(h) for rin np.linspace(0, 255, n_hue, endpoint=True)]
    green_values = [int(s) for s in np.linspace(0, 255, n_green)]
    blue_values = [int(v) for v in np.linspace(0, 255, n_blue)]
 

    for r in red_values:
        for g in green_values:
            for b in blue_values:
                color_rgb = (r, g, b)
                # Solid HSV image, then convert to RGB
                img = Image.new('RGB', (size, size), color_rgb)
                filename = f"r{r}_g{g}_b{b}.png"
                img.save(os.path.join(save_path, filename), quality=95)
                image_info.append((filename, r, g, b))
    

    # Save CSV for reference
    df = pd.DataFrame(image_info, columns=['Filename', 'Red', 'Green', 'Blue'])
    df.to_csv(os.path.join(save_path, 'image_data.csv'), index=False)
    print(f"Saved {len(image_info)} images and CSV to {save_path}")

if __name__ == "__main__":
    generate_rgb_cube_images()

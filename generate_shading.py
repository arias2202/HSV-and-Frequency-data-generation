from PIL import Image
import os
import pandas as pd
import numpy as np

def generate_value_gradient_images(
    n_hue=10, 
    n_saturation=4, 
    n_center_value=7,   # Number of center values you want to try
    size=256,
    value_range=100,    # Total span of value from left to right (in HSV 0-255)
    save_path='shading_all_colors'
):
    os.makedirs(save_path, exist_ok=True)
    image_info = []

    hue_values = [int(h) for h in np.linspace(0, 255, n_hue)] # or use linspace for more
    sat_values = [int(s) for s in np.linspace(0, 255, n_saturation)]
    center_values = [int(v) for v in np.linspace(60, 200, n_center_value)]

    for h in hue_values:
        for s in sat_values:
            for center_v in center_values:
                # Build HSV array with horizontal gradient
                hsv_img = np.zeros((size, size, 3), dtype=np.uint8)
                for x in range(size):
                    rel_x = (x - size//2) / (size//2)
                    v = int(center_v + rel_x * (value_range/2))
                    v = max(0, min(255, v))
                    hsv_img[:, x, 0] = h
                    hsv_img[:, x, 1] = s
                    hsv_img[:, x, 2] = v

                img = Image.fromarray(hsv_img, mode='HSV').convert('RGB')
                filename = f"h{h}_s{s}_centerV{center_v}.png"
                img.save(os.path.join(save_path, filename), quality=95)
                image_info.append((filename, h, s, center_v, value_range))

    df = pd.DataFrame(image_info, columns=['Filename', 'Hue', 'Saturation', 'CenterValue', 'ValueRange'])
    df.to_csv(os.path.join(save_path, 'image_data.csv'), index=False)
    print(f"Saved {len(image_info)} images and CSV to {save_path}")

if __name__ == "__main__":
    generate_value_gradient_images()

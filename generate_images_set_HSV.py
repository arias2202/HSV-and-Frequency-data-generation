import os
import numpy as np
from PIL import Image, ImageDraw
import csv

def hsv_to_rgb_pil(h, s, v):
    """Convert HSV (0-255) to RGB (tuple 0-255)."""
    return Image.new('HSV', (1,1), (int(h), int(s), int(v))).convert('RGB').getpixel((0,0))

def draw_shape_on_transparent(shape, size, color_rgb, img_size=256):
    """Draws a shape (square, circle, star) centered on transparent background."""
    img = Image.new("RGBA", (img_size, img_size), (0,0,0,0))
    draw = ImageDraw.Draw(img)
    pad = (img_size - size)//2
    if shape == "square":
        draw.rectangle([pad, pad, pad+size, pad+size], fill=color_rgb)
    elif shape == "circle":
        draw.ellipse([pad, pad, pad+size, pad+size], fill=color_rgb)
    elif shape == "star":
        cx, cy = img_size//2, img_size//2
        r1, r2 = size//2, size//4
        points = []
        for i in range(10):
            angle = np.pi/2 + i*np.pi/5
            r = r1 if i%2==0 else r2
            x = cx + r * np.cos(angle)
            y = cy - r * np.sin(angle)
            points.extend([x, y])
        draw.polygon(points, fill=color_rgb)
    else:
        raise ValueError(f"Unknown shape: {shape}")
    return img

def create_image(shape, color_hsv, bg_hsv, figure_size, img_size=256):
    """Creates and returns an image with a single colored shape on a colored background."""
    color_rgb = hsv_to_rgb_pil(*color_hsv)
    bg_rgb = hsv_to_rgb_pil(*bg_hsv)
    img = Image.new("RGBA", (img_size, img_size), bg_rgb+(255,))
    if shape is not None:  # Only draw if shape is not None
        shape_img = draw_shape_on_transparent(shape, figure_size, color_rgb, img_size)
        img.alpha_composite(shape_img)
    return img

def export_csv(image_info, csv_path):
    """Exports image info to a CSV file."""
    with open(csv_path, "w", newline="") as csvfile:
        fieldnames = ["filename", "shape", "hue", "saturation", "value"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for row in image_info:
            writer.writerow(row)

def main():
    # ==== PARAMETERS ====
    num_hues = 5         # X
    num_saturations = 3  # Z
    num_values = 3       # Y

    img_size = 256
    figure_size = 150
    background_hsv =[(0, 0, 127), (0,0,0)]   # Grayish BG
    shapes = ["square", "circle", "star"]
    output_dir = "mixed_background_all_colors"

    os.makedirs(output_dir, exist_ok=True)

    # ==== COLOR GRID ====
    hues = np.linspace(0, 255, num=num_hues, dtype=int)
    sats = np.linspace(0, 255, num=num_saturations, dtype=int)
    vals = np.linspace(0, 255, num=num_values, dtype=int)

    # ==== MAIN LOOP ====
    image_info = []
    for h in hues:
        for s in sats:
            for v in vals:
                color_hsv = (int(h), int(s), int(v))
                # --- FIGURE IMAGES ---
                for shape in shapes:
                    for background in background_hsv:
                        img = create_image(shape, color_hsv, background, figure_size, img_size)
                        color = 'red' if background == (0,0,0) else 'gray'
                        filename = f"{shape}_h{h}_s{s}_v{v}_b{color}.png"
                        img.convert("RGB").save(os.path.join(output_dir, filename))
                        image_info.append({
                            "filename": filename,
                            "shape": shape,
                            "hue": h,
                            "saturation": s,
                            "value": v
                        })
                # --- NO FIGURE IMAGE ---
                nofig_img = create_image(None, color_hsv, color_hsv, figure_size, img_size)
                nofig_filename = f"no_figure_h{h}_s{s}_v{v}.png"
                nofig_img.convert("RGB").save(os.path.join(output_dir, nofig_filename))
                image_info.append({
                    "filename": nofig_filename,
                    "shape": "no_figure",
                    "hue": h,
                    "saturation": s,
                    "value": v
                })

    # ==== EXPORT CSV ====
    csv_path = os.path.join(output_dir, "image_data.csv")
    export_csv(image_info, csv_path)

    print(f"Done! Images and CSV saved to '{output_dir}'.")

if __name__ == "__main__":
    main()

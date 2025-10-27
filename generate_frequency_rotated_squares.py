import numpy as np
from PIL import Image
import math
import os

# Parameters
image_size = 256
angle_step = 22.5
angles = [angle for angle in np.arange(0, 360, angle_step)]

stripe_widths = [w for w in range(1, 129) if 256 % w == 0]

output_dir = "rotated_frequency_squares"
os.makedirs(output_dir, exist_ok=True)

def create_diagonal_stripes(width, height, stripe_width, angle_deg):
    angle_rad = math.radians(angle_deg)
    image = np.zeros((height, width), dtype=np.uint8)
    for y in range(height):
        for x in range(width):
            projection = int((x * math.cos(angle_rad) + y * math.sin(angle_rad)) / stripe_width)
            color = 255 if projection % 2 == 0 else 0
            image[y, x] = color
    return Image.fromarray(image)

for stripe_width in stripe_widths:
    for angle in angles:
        img = create_diagonal_stripes(image_size, image_size, stripe_width, angle)
        filename = f"f_{stripe_width}_a_{int(angle)}.png"
        img.save(os.path.join(output_dir, filename))

print(f" images in '{output_dir}'")

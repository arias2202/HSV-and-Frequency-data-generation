import numpy as np
from PIL import Image, ImageDraw
import math
import os

def create_left_aligned_stripe_pattern(width, height, stripe_width):
    img = Image.new('L', (width, height), color=0)
    draw = ImageDraw.Draw(img)

    for x in range(0, width, stripe_width):
        color = 255 if (x // stripe_width) % 2 == 0 else 0
        draw.rectangle([x, 0, x + stripe_width - 1, height], fill=color)

    return img

def center_crop_fixed(img, crop_size):
    w, h = img.size
    left = (w - crop_size) // 2
    top = (h - crop_size) // 2
    return img.crop((left, top, left + crop_size, top + crop_size))

def generate_images():
    base_size = 512
    crop_size = 256
    angle_step = 22.5

    for stripe_width in range(1, 256 + 1):
        if base_size % stripe_width != 0:
            continue

        f_label = str(stripe_width)

        img = create_left_aligned_stripe_pattern(base_size, base_size, stripe_width)

        # Save unrotated crop
        crop = center_crop_fixed(img, crop_size)
        crop.save(f'f_{f_label}_a_0.png')

        # Pad image so that any rotation stays within bounds
        pad_size = int(base_size * math.sqrt(2))
        padded = Image.new('L', (pad_size, pad_size), color=0)
        offset = (pad_size - base_size) // 2
        padded.paste(img, (offset, offset))

        for i in range(1, int(360 / angle_step)):
            angle = i * angle_step
            rotated = padded.rotate(angle, resample=Image.BICUBIC, center=(pad_size // 2, pad_size // 2))
            crop = center_crop_fixed(rotated, crop_size)
            crop.save(f'f_{f_label}_a_{int(angle)}.png')

if __name__ == '__main__':
    os.makedirs("frequency_squares", exist_ok=True)
    os.chdir("frequency_squares")
    generate_images()

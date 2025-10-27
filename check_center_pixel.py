from PIL import Image
import os

def check_center_pixels(directory):
    results = []
    for filename in os.listdir(directory):
        if filename.endswith('_a_0.png'):
            path = os.path.join(directory, filename)
            img = Image.open(path).convert('L')
            center_pixel_128 = img.getpixel((128, 128))
            center_pixel_129 = img.getpixel((129, 128))
            same = center_pixel_128 == center_pixel_129
            results.append((filename, center_pixel_128, center_pixel_129, same))
    return results

if __name__ == '__main__':
    directory = 'frequency_squares'
    results = check_center_pixels(directory)
    for filename, p128, p129, same in results:
        if same == False:
            print(f"{filename}: pixel[128]={p128}, pixel[129]={p129}, same={same}")

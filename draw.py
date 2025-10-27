from PIL import Image, ImageDraw

im = Image.new('RGB', (256, 256), (128, 128, 128))
draw = ImageDraw.Draw(im)



square_size = 150  # or any size you want less than 256

# Calculate top-left and bottom-right corners of the square
left = (256 - square_size) // 2
top = (256 - square_size) // 2
right = left + square_size
bottom = top + square_size

# Draw the square (e.g., black outline)
draw.rectangle([left, top, right, bottom], fill=(0, 192, 192))




im.show()


im.save('data/1.jpg', quality=95)



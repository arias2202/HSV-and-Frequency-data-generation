from PIL import Image, ImageDraw
import random
import pandas as pd

# Function to generate n images with random shapes and sizes but the same color
def generate_images(n, color=(255, 0, 0)):
    """
    Generate images with random shapes (rectangle, circle, ellipse) and random sizes but same color.
    
    Args:
        n (int): Number of images to generate.
        color (tuple): RGB color to use for the shape (default is red).
    
    Returns:
        List of tuples containing image filename, shape, size, and color.
    """
    # Function to draw the selected shape
    def draw_shape(draw, shape, size, color):
        # Get the image dimensions
        width, height = 256, 256
        
        if shape == "rectangle":
            # Rectangle size
            left = (width - size) // 2
            top = (height - size) // 2
            right = left + size
            bottom = top + size
            draw.rectangle([left, top, right, bottom], fill=color)

        elif shape == "circle":
            # Circle size
            radius = size // 2
            left = (width - size) // 2
            top = (height - size) // 2
            right = left + size
            bottom = top + size
            draw.ellipse([left, top, right, bottom], fill=color)

        elif shape == "ellipse":
            # Ellipse size (with different width and height)
            width_ellipse = size[0]
            height_ellipse = size[1]
            left = (256 - width_ellipse) // 2
            top = (256 - height_ellipse) // 2
            right = left + width_ellipse
            bottom = top + height_ellipse
            draw.ellipse([left, top, right, bottom], fill=color)

    # List to store image filenames and their corresponding shape and size parameters
    image_info = []

    # Loop to generate n images
    for i in range(1, n + 1):
        # Create a new image with a gray background
        im = Image.new('RGB', (256, 256), (128, 128, 128))
        draw = ImageDraw.Draw(im)

        # Randomly choose a shape
        shape = random.choice(["rectangle", "circle", "ellipse"])

        # Random size for the shape (rectangle and circle are same size, ellipse has width and height)
        if shape == "ellipse":
            size = (random.randint(50, 150), random.randint(50, 150))  # Width, Height for ellipse
        else:
            size = random.randint(50, 150)  # Same size for rectangle and circle

        # Draw the selected shape
        draw_shape(draw, shape, size, color)

        # Save the image with a name like '1.jpg', '2.jpg', etc.
        filename = f'{i}.jpg'
        im.save(f'different_shape/{filename}', quality=95)

        # Store the filename, shape, size, and color in the image_info list
        image_info.append((filename, shape, size, color))

    # Return the list of image info (filenames, shapes, sizes, and colors)
    return image_info


# Function to export image data to an Excel file
def export_to_excel(image_data, filename='image_data.csv'):
    # Convert the image data into a DataFrame
    df = pd.DataFrame(image_data, columns=['Filename', 'Shape', 'Size', 'Color'])

    # Save the DataFrame to an Excel file
    df.to_csv(filename, index=False)

    print(f"Image data exported to {filename}")


# Example of usage:
n = 100  # Number of images to generate
color = (255, 0, 0)  # Fixed color (e.g., red)

image_data = generate_images(n, color)

# Export the image data to an Excel file
export_to_excel(image_data, 'different_shape/image_data.csv')

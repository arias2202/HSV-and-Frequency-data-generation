from PIL import Image, ImageDraw
import random
import pandas as pd
import os
import math

def generate_images(
    n,
    ini_figure,
    ini_color_figure,
    ini_color_background,
    ini_save_path,
    ini_figure_size=150,
    random_rotate=False,
    random_size=False
):
    """
    Genera n imatges RGB on tots els colors es defineixen en HSV,
    amb possibilitat de rotació i mida aleatòria.
    """
    def random_color():
        # Retorna un color HSV aleatori (to, saturació, valor)
        return (random.randint(0, 255), 200, 200)

    image_info = []

    def hsv_to_rgb(hsv_tuple):
        # Converteix una tupla HSV a una tupla RGB utilitzant PIL
        return Image.new('HSV', (1, 1), hsv_tuple).convert('RGB').getpixel((0, 0))

    def draw_shape_on_transparent(shape, size, color_rgb):
        # Dibuixa la figura sobre un fons transparent (RGBA)
        shape_img = Image.new('RGBA', (256, 256), (0,0,0,0))
        shape_draw = ImageDraw.Draw(shape_img)
        if shape == "square":
            # Calcula coordenades centrades
            if isinstance(size, (list, tuple)):
                w, h = size
            else:
                w = h = size
            left = (256 - w) // 2
            top = (256 - h) // 2
            right = left + w
            bottom = top + h
            shape_draw.rectangle([left, top, right, bottom], fill=color_rgb+(255,))
        elif shape == "circle":
            # Dibuixa un cercle centrat
            d = size if isinstance(size, int) else min(size)
            left = (256 - d) // 2
            top = (256 - d) // 2
            right = left + d
            bottom = top + d
            shape_draw.ellipse([left, top, right, bottom], fill=color_rgb+(255,))
        elif shape == "ellipse":
            # Dibuixa una el·lipse centrada
            if isinstance(size, (list, tuple)):
                w, h = size
            else:
                w = size
                h = int(size / 2)
            left = (256 - w) // 2
            top = (256 - h) // 2
            right = left + w
            bottom = top + h
            shape_draw.ellipse([left, top, right, bottom], fill=color_rgb+(255,))
        elif shape == "star":
            # Dibuixa una estrella de 5 puntes centrada
            if isinstance(size, int):
                outer_radius = size // 2
                inner_radius = int(outer_radius * 0.5)
            else:
                outer_radius = min(size) // 2
                inner_radius = int(outer_radius * 0.5)
            center = (128, 128)
            num_points = 5
            angle = -math.pi / 2  # Comença a la part superior

            points = []
            for i in range(num_points * 2):
                r = outer_radius if i % 2 == 0 else inner_radius
                x = center[0] + int(r * math.cos(angle))
                y = center[1] + int(r * math.sin(angle))
                points.append((x, y))
                angle += math.pi / num_points
            shape_draw.polygon(points, fill=color_rgb+(255,))
        return shape_img

    for i in range(1, n + 1):
        # Assigna color de fons (HSV)
        color_background_hsv = ini_color_background
        figure = ini_figure
        color_figure_hsv = ini_color_figure
        figure_size = ini_figure_size

        # Si color de fons és random
        if color_background_hsv == (500,500,500):
            color_background_hsv = random_color()

        # Si volem mida random
        if random_size:
            if figure == 'ellipse':
                figure_size = [random.randint(50, 150), random.randint(50, 150)]
            else:
                figure_size = random.randint(50, 150)

        # Si color de figura és random
        if color_figure_hsv == (500,500,500):
            color_figure_hsv = random_color()

        # Si figura és random
        if figure == 'random':
            figure = random.choice(["square", "circle", "star"])

        # Converteix HSV a RGB per a la imatge i la figura
        color_background_rgb = hsv_to_rgb(color_background_hsv)
        color_figure_rgb = hsv_to_rgb(color_figure_hsv)

        # Crea la imatge de fons RGB
        im = Image.new('RGB', (256, 256), color_background_rgb)
        im = im.convert('RGBA')  # Permet treballar amb transparències

        # Dibuixa la figura sobre transparent
        shape_img = draw_shape_on_transparent(figure, figure_size, color_figure_rgb)

        # Rotació aleatòria si cal
        angle = 0
        if random_rotate:
            angle = random.randint(0, 359)
            shape_img = shape_img.rotate(angle, resample=Image.BICUBIC, expand=False)
        im.alpha_composite(shape_img)

        filename = f'{figure}_{i}.png'
        final_rgb = im.convert('RGB')
        final_rgb.save(f'{ini_save_path}/{filename}', quality=95)

        # Desa informació de la imatge
        image_info.append((filename, figure, color_figure_hsv, color_background_hsv, figure_size, angle if random_rotate else None))

    return image_info

def export_to_excel(image_data, filename='image_data.csv'):
    # Desa la informació en un CSV per tenir registre de les característiques
    df = pd.DataFrame(image_data, columns=['Filename', 'Figura', 'HSV_Figura', 'HSV_Fons', 'Mida', 'AngleRotació'])
    df.to_csv(filename, index=False)
    print(f"Dades de les imatges exportades a {filename}")

if __name__ == "__main__":
    figura = 'all_figures'
    color = 'all_colors'
    save_path = figura+'_'+color
    os.makedirs(save_path, exist_ok=True)
    n = 500
    image_data = generate_images(
        n,
        'random',
        (500,500,500),  
        (0,0,127),      
        save_path,
        ini_figure_size=150,
        random_rotate=False,
        random_size=False
    )
    export_to_excel(image_data, save_path+'/image_data.csv')

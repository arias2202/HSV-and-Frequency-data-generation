from PIL import Image, ImageDraw
import random
import pandas as pd

def generate_images(n, ini_figure, ini_color_figure, ini_color_background, ini_save_path, ini_figure_size=150):
    """
    Genera n imatges amb colors random, en figura o en fons
    """


    def random_color():
        """
        Genera un color aleatòri
        """
        return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

    # Guardarem la informació de les imatges
    image_info = []
    
    def draw_shape(draw, shape, size, color):
        # Get the image dimensions
        width, height = 256, 256
        
        if shape == "rectangle":
            left = (width - size) // 2
            top = (height - size) // 2
            right = left + size
            bottom = top + size
            draw.rectangle([left, top, right, bottom], fill=color)

        elif shape == "circle":
            radius = size // 2
            left = (width - size) // 2
            top = (height - size) // 2
            right = left + size
            bottom = top + size
            draw.ellipse([left, top, right, bottom], fill=color)
            
        elif shape == "ellipse":
            size =[size, size/2] 
            width_ellipse = size[0]
            height_ellipse = size[1]
            left = (256 - width_ellipse) // 2
            top = (256 - height_ellipse) // 2
            right = left + width_ellipse
            bottom = top + height_ellipse
            draw.ellipse([left, top, right, bottom], fill=color)

    
    for i in range(1, n + 1):

        color_background = ini_color_background
        figure = ini_figure
        color_figure = ini_color_figure
        color_background = ini_color_background
        figure_size = ini_figure_size
        
        # En cas de voler background random
        if color_background == (500,500,500):
            color_background = random_color() 
            
        im = Image.new('RGB', (256, 256), color_background) # Generem la nova imatge
        draw = ImageDraw.Draw(im)
        
        # En cas de voler mida figura random
        if figure == 'ellipse' and figure_size == 0:
            figure_size =[random.randint(50, 150), random.randint(50, 150)]
        
        elif figure_size == 0: 
            figure_size = random.randint(50, 150)


        # En cas de voler color de figura random   
        if color_figure == (500,500,500):
            color = random_color()
        else:
            color = color_figure
        
        # En cas de voler figura random
        if figure == 'random':
            figure = random.choice(["rectangle", "circle", "ellipse"])         

        draw_shape(draw, figure, figure_size, color)
        
        # # Posició per centrar la figura
        # left = (256 - figure_size) // 2
        # top = (256 - figure_size) // 2
        # # right = left + figure_size
        # # bottom = top + figure_size

        # # Canviem color de la figura
        
        
        # #Dibuixem la figura que vulguem 
        # if figura == 'quadrat':
        #     draw.rectangle([left, top, right, bottom], fill = color) 
        # if figura == 'cercle':
        #     draw.ellipse([left, top, right, bottom], fill=color)
        
        # Guardem la imatge 1.jpg, 2.jpg...
        filename = f'{i}.jpg'
        im.save(f'{save_path}/{filename}', quality=95)

        # Guardem la informació de la imatge
        image_info.append((filename, figure, color, color_background, figure_size))
        
    return image_info


# Guardem les dades en un excel
def export_to_excel(image_data, filename='image_data.csv'):
    
    df = pd.DataFrame(image_data, columns=['Filename', 'Figure', 'Color', 'BackgroundColor', 'Figsize'])

    df.to_csv(filename, index=False)

    print(f"Image data exported to {filename}")


if __name__ == "__main__":
    save_path = 'prova'
    n = 20  
   # random = (500,500,500) per color
  # random = 0 per size 
    image_data = generate_images(n, 'random', (255,0,0), (125,125,125), save_path, 150)

    export_to_excel(image_data, 'prova/image_data.csv')

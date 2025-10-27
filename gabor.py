import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

# Mida de la imatge
size = 256

periods = [p for p in range(128, 170,10)]

# Orientacions cada 22.5 graus
orientations = [theta for theta in np.arange(0, 360, 22.5)]

# Carpeta de sortida
output_dir = "gabor_filters"
os.makedirs(output_dir, exist_ok=True)

# Generador de filtres de Gabor
for period in periods:
    lambd = period
    sigma = 0.56 * lambd  # escala recomanada
    gamma = 1.0           # relació d’aspecte: circular
    psi = 0               # fase: 0
    
    for theta_deg in orientations:
        theta_rad = np.deg2rad(theta_deg)
        kernel = cv2.getGaborKernel((size, size), sigma, theta_rad, lambd, gamma, psi, ktype=cv2.CV_64F)
        
        # Normalitzar per visualitzar millor
        norm_kernel = cv2.normalize(kernel, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

        # Guardar la imatge
        filename = f"f_{lambd}_a_{int(theta_deg)}.png"
        filepath = os.path.join(output_dir, filename)
        cv2.imwrite(filepath, norm_kernel)

print(f"S'han generat {len(periods) * len(orientations)} filtres de Gabor a la carpeta '{output_dir}'")

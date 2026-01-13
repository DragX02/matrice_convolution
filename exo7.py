import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import convolve2d
from PIL import Image

image = np.array(Image.open("image.jpg").convert('L'))

noyau_rehausseur = np.array([
    [0, -0.5, 0],
    [-0.5, 3, -0.5],
    [0, -0.5, 0]
])

resultat_rehausse = convolve2d(image, noyau_rehausseur, mode='same')

noyau_contour = np.array([
    [0, -0.5, 0],
    [-0.5, 2, -0.5],
    [0, -0.5, 0]
])

resultat_contour = convolve2d(image, noyau_contour, mode='same')

resultat_final = 255 - np.abs(resultat_contour)

plt.figure(figsize=(15, 5))
plt.subplot(1, 3, 1)
plt.imshow(image, cmap='gray')
plt.title('Originale')

plt.subplot(1, 3, 2)
plt.imshow(resultat_rehausse, cmap='gray')
plt.title('Contours Réhaussés')

plt.subplot(1, 3, 3)
plt.imshow(resultat_final, cmap='gray')
plt.title('Inversé')

plt.show()
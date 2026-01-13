import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import convolve2d
from PIL import Image

img = Image.open("image.jpg").convert('L')
img = img.resize((512, 512))
data = np.array(img)

noyau_v = np.array([
    [-1, 0, 1],
    [-2, 0, 2],
    [-1, 0, 1]
])

noyau_h = np.array([
    [-1, -2, -1],
    [0, 0, 0],
    [1, 2, 1]
])

somme_v = convolve2d(data, noyau_v, mode='same')
somme_h = convolve2d(data, noyau_h, mode='same')

norme = np.sqrt(somme_v**2 + somme_h**2)

resultat = 255 - norme

plt.figure(figsize=(10, 10))

plt.subplot(2, 2, 1)
plt.imshow(data, cmap='gray')
plt.title('Originale')

plt.subplot(2, 2, 2)
plt.imshow(somme_v, cmap='gray')
plt.title('Vertical ')

plt.subplot(2, 2, 3)
plt.imshow(somme_h, cmap='gray')
plt.title('Horizontal')

plt.subplot(2, 2, 4)
plt.imshow(resultat, cmap='gray')
plt.title('Final Inversé')

plt.show()
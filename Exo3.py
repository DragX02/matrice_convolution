import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import convolve2d
from PIL import Image

img = Image.open("image.jpg").convert('L')
img = img.resize((512, 512))
data = np.array(img)

noyau3 = np.ones((3, 3)) / 9

lisse3 = convolve2d(data, noyau3, mode='same')

noyau10 = np.ones((10, 10)) / 100

lisse10 = convolve2d(data, noyau10, mode='same')

plt.figure(figsize=(15, 5))
plt.subplot(1, 3, 1)
plt.imshow(data, cmap='gray')
plt.title('Origine')

plt.subplot(1, 3, 2)
plt.imshow(lisse3, cmap='gray')
plt.title(' 3x3')

plt.subplot(1, 3, 3)
plt.imshow(lisse10, cmap='gray')
plt.title(' 10x10')

plt.show()
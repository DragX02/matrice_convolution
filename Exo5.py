import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import convolve2d
from PIL import Image

img = Image.open("image.jpg").convert('L')
img = img.resize((512, 512))
data = np.array(img)

gauss = np.array([
    [1, 2, 1],
    [2, 4, 2],
    [1, 2, 1]
]) / 16

res_gauss = convolve2d(data, gauss, mode='same')

horizontal = np.array([
    [0, 0, 0],
    [1, 1, 1],
    [0, 0, 0]
]) / 3

res_dir = convolve2d(data, horizontal, mode='same')

plt.figure(figsize=(12, 4))
plt.subplot(1, 3, 1)
plt.imshow(data, cmap='gray')
plt.title('Originale')

plt.subplot(1, 3, 2)
plt.imshow(res_gauss, cmap='gray')
plt.title('Gaussien')

plt.subplot(1, 3, 3)
plt.imshow(res_dir, cmap='gray')
plt.title('Directionnel (Horizontal)')

plt.show()
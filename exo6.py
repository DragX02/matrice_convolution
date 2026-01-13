import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import median_filter
from PIL import Image

img = Image.open("image.jpg").convert('L')
img = img.resize((512, 512))
data = np.array(img)

resultat = median_filter(data, size=5)

plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.imshow(data, cmap='gray')
plt.title('Originale')

plt.subplot(1, 2, 2)
plt.imshow(resultat, cmap='gray')
plt.title('Filtre')

plt.show()
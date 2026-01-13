import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

img = Image.open("image.jpg").convert('L')
data = np.array(img)

x1, y1 = 50, 200
x2, y2 = 450, 250

length = int(np.hypot(x2 - x1, y2 - y1))
x = np.linspace(x1, x2, length)
y = np.linspace(y1, y2, length)

intensities = data[y.astype(int), x.astype(int)]

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.imshow(data, cmap='gray')
plt.plot([x1, x2], [y1, y2], 'y')

plt.subplot(1, 2, 2)
plt.plot(intensities)
plt.title("Profil d'intensité")
plt.grid()

plt.show()
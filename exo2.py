"""
Docstring for exo2
Le résultat de l'exo n°2 avec scipy.signal n'est pas identique. Cela est dû à deux
 raisons :
Scipy effectue une vraie convolution, ce qui l'oblige à retourner le noyau à 180°, 
alors que votre calcul manuel appliquait le masque tel quel.
L'algorithme gère les contours différemment de votre consigne qui demandait une simple 
recopie des pixels.
"""

import numpy as np
from scipy.signal import convolve2d

image = np.array([
    [2, 0, 2, 3, 9],
    [5, 4, 2, 0, 2],
    [3, 4, 5, 6, 1],
    [2, 3, 1, 0, 5],
    [1, 0, 1, 4, 4]
])

noyau = np.array([
    [-1, 0, 1],
    [-1, 0, 1],
    [-1, 0, 1]
])

resultat_scipy = convolve2d(image, noyau, mode='same')

print(resultat_scipy)
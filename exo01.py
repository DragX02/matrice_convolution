import numpy as np

def calcul_convolution(matrice, masque):
    h = matrice.shape[0]
    l = matrice.shape[1]
    resultat = np.copy(matrice)

    for i in range(1, h - 1):
        for j in range(1, l - 1):
            somme = 0
            somme += masque[0, 0] * matrice[i - 1, j - 1]
            somme += masque[0, 1] * matrice[i - 1, j]
            somme += masque[0, 2] * matrice[i - 1, j + 1]
            somme += masque[1, 0] * matrice[i, j - 1]
            somme += masque[1, 1] * matrice[i, j]
            somme += masque[1, 2] * matrice[i, j + 1]
            somme += masque[2, 0] * matrice[i + 1, j - 1]
            somme += masque[2, 1] * matrice[i + 1, j]
            somme += masque[2, 2] * matrice[i + 1, j + 1]
            
            resultat[i, j] = somme
            
    return resultat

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

nouvelle_image = calcul_convolution(image, noyau)
print(nouvelle_image)
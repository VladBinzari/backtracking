import random


def citeste_matrice(cale):

    with open(cale, "r") as f:
        n = int(f.readline().strip())
        matrice = []
        for _ in range(n):
            row = list(map(int, f.readline().split()))
            matrice.append(row)
    return n, matrice


def genereaza_matrice_aleatorie(n, seed=None):
 
    if seed is not None:
        random.seed(seed)
    matrice = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            d = random.randint(1, 100)
            matrice[i][j] = d
            matrice[j][i] = d
    return matrice

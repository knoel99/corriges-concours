# Agro-Véto TB — Algorithmique et informatique 2024 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

## 1. Manipulation d’images

### A — Questions 1 à 4

1. `L[1]` renvoie la deuxième ligne, soit `[0, 254, 255]`.
2. `L[1][1]` renvoie son deuxième pixel, soit `254`.
3. `len(L)` vaut `2`, le nombre de lignes.
4. `len(L[1])` vaut `3`, le nombre de colonnes.

### A — Question 5

La réponse **(b)** est `[[0, 0, 0], [0, 0, 0]]`. On réutilise la fonction donnée dans l’énoncé.

```python
def mz(n, m):
    return [[0] * m for _ in range(n)]
```

### B — Question 6

Pour une image rectangulaire non vide, il y a autant de pixels que le produit du nombre de lignes par celui des colonnes.

```python
def taille(L):
    if not L:
        return 0
    return len(L) * len(L[0])
```

### B — Question 7

On conserve l’image d’entrée et on initialise la nouvelle matrice dans `N`. L’initialisation imprimée dans le sujet écrase `L` alors que le résultat attendu se nomme `N`.

```python
def negatif(L):
    if not L:
        return []
    N = mz(len(L), len(L[0]))
    for i in range(len(L)):
        for j in range(len(L[i])):
            N[i][j] = 255 - L[i][j]
    return N
```

### B — Question 8

Le seuil doit figurer dans la signature comme le demande le texte. La matrice est initialement noire. On passe au blanc pour les valeurs au moins égales à `s`.

```python
def monochrome(L, s):
    if not L:
        return []
    M = mz(len(L), len(L[0]))
    for i in range(len(L)):
        for j in range(len(L[i])):
            if L[i][j] >= s:
                M[i][j] = 255
    return M
```

### B — Question 9

Pour une largeur de `m` colonnes, l’indice symétrique de `j` vaut `m - 1 - j`.

```python
def reflexion(L):
    if not L:
        return []
    m = len(L[0])
    R = mz(len(L), m)
    for i in range(len(L)):
        for j in range(m):
            R[i][j] = L[i][m - 1 - j]
    return R
```

### B — Question 10

On échange les dimensions lors de l’allocation et les indices lors de la copie. Pour l’image de la partie A, le résultat est `[[200, 0], [100, 254], [155, 255]]`.

```python
def transpose(L):
    if not L:
        return []
    n, m = len(L), len(L[0])
    T = mz(m, n)
    for i in range(n):
        for j in range(m):
            T[j][i] = L[i][j]
    return T
```

## 2. Tri chronologique des images

### Question 11

Au début du tour d’indice `i`, les `i` premières positions contiennent les `i` plus petits éléments dans l’ordre. Le scan cherche la position du minimum restant et l’échange étend ce préfixe d’une place. Le tri s’effectue dans la liste fournie.

```python
def selection(L):
    for i in range(len(L) - 1):
        p = i
        for j in range(i + 1, len(L)):
            if L[j] < L[p]:
                p = j
        L[i], L[p] = L[p], L[i]
    return L
```

### Question 12

On compare les dates, situées à l’indice 1 des fiches, puis on échange les fiches entières. Le format aaaammjj de dates valides fait coïncider ordre numérique et ordre chronologique.

```python
def selection_photos(photos):
    for i in range(len(photos) - 1):
        p = i
        for j in range(i + 1, len(photos)):
            if photos[j][1] < photos[p][1]:
                p = j
        photos[i], photos[p] = photos[p], photos[i]
    return photos
```

### Question 13

Si la valeur est présente, son indice est entre `a` et `b`, bornes comprises. Après un échec au milieu, cette position doit être exclue. Cela réduit strictement l’intervalle. La dernière position de la liste est `len(T) - 1`.

```python
def dicho(x, T):
    a, b = 0, len(T) - 1
    while a <= b:
        m = (a + b) // 2
        if x == T[m]:
            return True
        if x < T[m]:
            b = m - 1
        else:
            a = m + 1
    return False
```

### Question 14

La fonction ci-dessous remplace la version de la question 13 pour l’appel demandé `dicho(d, photos)`. Une occurrence suffit même en présence de plusieurs clichés datés du même jour.

```python
def dicho(d, photos):
    a, b = 0, len(photos) - 1
    while a <= b:
        m = (a + b) // 2
        date = photos[m][1]
        if d == date:
            return True
        if d < date:
            b = m - 1
        else:
            a = m + 1
    return False
```

## 3. Gestion des images

### Question 15

Dans chaque fiche, le nom du patient se trouve à l’indice 2. L’ensemble obtenu sur les cinq exemples contient DUKIC, MOING et KARL.

```python
patients = set()
for fiche in images.values():
    patients.add(fiche[2])
print(patients)
```

### Question 16

La date du 1er mars 2024 est l’entier `20240301`. Pour les cinq exemples imprimés, le décompte vaut zéro.

```python
nombre = 0
for fiche in images.values():
    if fiche[1] == 20240301:
        nombre += 1
print(nombre)
```

### Question 17

Pour chaque fracture (indice 4), on recueille le nom du laboratoire (indice 3). Les cinq fiches du sujet donnent RADIO1 et OCEANA.

```python
laboratoires = set()
for fiche in images.values():
    if fiche[4] == "FRACTURE":
        laboratoires.add(fiche[3])
print(laboratoires)
```

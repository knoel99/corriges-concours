# Agro-Véto TB — Algorithmique et informatique 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1 — Listes et matrices

> [!INDICATION]
> Le premier indice désigne une ligne entière et le second un élément de cette ligne. Pour construire une matrice modifiable, chaque ligne doit être une nouvelle liste.

**1a (i–iv).** La liste extérieure a longueur 4. `matA[2]` est une liste de valeur `[7, 4, 1, 2, 5]` et de longueur 5. `matA[2][1]` est l’entier 4.

**1b.** La fonction à choisir est **`zeros3`**. Elle recrée une ligne à chaque tour et ajoute la liste entière à la matrice. Une écriture équivalente, pour réutilisation, est donnée ci-dessous.

```python
def zeros(n, p):
    return [[0] * p for _ in range(n)]
```

**1c.** On restitue les éléments dans l’ordre inverse, grâce à une tranche de pas $-1$ qui construit une nouvelle liste.

```python
def miroir(liste):
    return liste[::-1]
```

## 2 — Sommes minimales

> [!INDICATION]
> Tracez les sommes cumulées sur les bords, où un seul trajet est possible. Dans une case intérieure, toute dernière étape arrive de gauche ou de dessus. Comparez les coûts totaux déjà inscrits dans ces deux cases.

**2a (i–ii).** La première matrice s’écrit `[[9, 2], [3, 6], [4, 7]]`. La seconde liste représente $\begin{pmatrix}9&3&4\\2&6&7\end{pmatrix}$.

**2b (i–ii).** La première ligne des sommes vaut $(5,14,16)$ et la première colonne $(5,13,15)^t$. On complète :
$$S=\begin{pmatrix}5&14&16\\13&20&17\\15&20&20\end{pmatrix}.$$
À la dernière case on ajoute 3 au plus petit des coûts 20 et 17. Le coût total demandé est **20**.

**2c.** Les matrices étudiées ont au moins une ligne et une colonne. La fonction complète le canevas du sujet :

```python
def mat_sommes_minimales(matA):
    n = len(matA)
    p = len(matA[0])
    matS = zeros(n, p)
    matS[0][0] = matA[0][0]
    for i in range(n - 1):
        matS[i + 1][0] = matS[i][0] + matA[i + 1][0]
    for j in range(p - 1):
        matS[0][j + 1] = matS[0][j] + matA[0][j + 1]
    for i in range(n - 1):
        for j in range(p - 1):
            if matS[i + 1][j] < matS[i][j + 1]:
                precedent = matS[i + 1][j]
            else:
                precedent = matS[i][j + 1]
            matS[i + 1][j + 1] = precedent + matA[i + 1][j + 1]
    return matS
```

**2d.** Le coin inférieur droit est la dernière case de la dernière ligne.

```python
def somme_minimale(matA):
    return mat_sommes_minimales(matA)[-1][-1]
```

## 3 — Reconstruire un chemin

> [!INDICATION]
> Lisez séparément ce que chaque fonction ajoute à la liste, la condition qui prolonge sa boucle et l’ordre du résultat. Sur la première ligne, il n’existe aucun prédécesseur au-dessus même si Python accepte l’indice $-1$.

La réponse **visée est `chemin2`**. L’option 1 affiche des valeurs et ne renvoie pas de liste de coordonnées. L’option 3 s’arrête dès que l’un des indices vaut zéro, donc avant l’origine en général. L’option 4 renvoie le trajet dans le sens opposé.

Pour une exécution littérale, les quatre propositions appellent `sommes_minimales(A)` alors que les noms définis sont `mat_sommes_minimales` et `matA`. L’option 2 doit aussi imposer un déplacement vers la gauche sur la première ligne. Sans cette précaution, `matS[-1][j]` désigne la dernière ligne et peut conduire à un indice de ligne invalide dans le chemin. Voici la version exécutable pour toute matrice rectangulaire non vide.

```python
def chemin(matA):
    matS = mat_sommes_minimales(matA)
    i, j = len(matA) - 1, len(matA[0]) - 1
    liste = [(i, j)]
    while i != 0 or j != 0:
        if j == 0 or (i > 0 and matS[i - 1][j] < matS[i][j - 1]):
            i -= 1
        else:
            j -= 1
        liste.append((i, j))
    return miroir(liste)
```

Sur la matrice A du sujet, on obtient `[(0, 0), (1, 0), (1, 1), (1, 2), (2, 2)]`, de somme 26.

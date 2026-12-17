# Agro-Véto TB — Algorithmique et informatique 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1 — Représentation du labyrinthe

> [!INDICATION]
> Placez d’abord les deux flèches sur la grille d’indices. Vérifiez ensuite que toutes les cases du trajet de la figure sont traversables dans la matrice proposée.

**1a.** La proposition **`maze4`** est celle qui place correctement les deux repères, 2 en $[0,0]$ et 3 en $[6,2]$. La matrice imprimée contient toutefois des murs sur le trajet attendu, notamment aux cases $[2,2]$, $[3,2]$ et $[5,2]$, qui doivent être libres. L’array correct peut être obtenu en reprenant les cases de `maze3`, en mettant 0 en $[6,6]$ puis 3 en $[6,2]$. Le rapport de jury précise qu’une réponse cohérente ou le signalement de la coquille donnait tous les points.

**1b.** **`chemin1`** part de $[0,0]$, traverse des cases voisines successives et arrive en $[6,2]$.

**1c.** On parcourt la matrice ligne par ligne et on retient les positions marquées 2 et 3.

```python
import random as rd
import numpy as np

def entreeSortie(lab):
    n, p = lab.shape
    for i in range(n):
        for j in range(p):
            if lab[i, j] == 2:
                entree = [i, j]
            elif lab[i, j] == 3:
                sortie = [i, j]
    return [entree, sortie]
```

## 2 — Retour sur trace

> [!INDICATION]
> Testez les bornes avant tout accès au tableau. Conservez les marques lorsque vous quittez une impasse, sinon elle pourrait être explorée une seconde fois.

**2a–b.** Les indices valides vont de zéro inclus au nombre de lignes ou de colonnes exclu. Les valeurs 0, 2 et 3 désignent les cases traversables non encore visitées.

```python
def vide(lab, x, y):
    n, p = lab.shape
    return 0 <= x < n and 0 <= y < p and lab[x, y] in (0, 2, 3)

def voisinsNonVisites(lab, i, j):
    liste = []
    cases = [[i + 1, j], [i - 1, j], [i, j - 1], [i, j + 1]]
    for x, y in cases:
        if vide(lab, x, y):
            liste.append([x, y])
    return liste
```

**2c–d.** `chemin.pop()` retire le dernier élément sur place. On retrouve ensuite l’ancienne case en lisant la nouvelle extrémité de la liste. Une copie de la matrice permet un nouvel appel sur la grille d’origine.

```python
def cheminSolution(lab):
    lab = lab.copy()
    entree, sortie = entreeSortie(lab)
    i, j = entree
    chemin = [entree]
    lab[i, j] = 4
    while [i, j] != sortie:
        liste = voisinsNonVisites(lab, i, j)
        if liste:
            i, j = rd.choice(liste)
            lab[i, j] = 4
            chemin.append([i, j])
        else:
            chemin.pop()
            i, j = chemin[-1]
    return chemin
```

Dans un labyrinthe parfait, la sortie est accessible depuis l’entrée. Le marquage empêche de recommencer l’exploration d’une même branche.

## 3 — Compression

> [!INDICATION]
> Un changement de direction s’observe en comparant deux déplacements. La case commune aux deux déplacements est celle qu’il faut conserver.

**3a.** De l’entrée à la sortie, le trajet compressé de la figure 1 est `[[7,0], [0,0], [0,2], [4,2], [4,10], [0,10]]`.

**3b–c.** On soustrait les coordonnées de deux cases successives. Après conservation des deux extrémités, seules les cases intérieures où cette différence change sont nécessaires.

```python
def direction(chemin, k):
    i, j = chemin[k]
    suivant_i, suivant_j = chemin[k + 1]
    return [suivant_i - i, suivant_j - j]

def compression(chemin):
    dir_prec = direction(chemin, 0)
    resultat = [chemin[0]]
    for k in range(1, len(chemin) - 1):
        dir_actuelle = direction(chemin, k)
        if dir_prec != dir_actuelle:
            resultat.append(chemin[k])
            dir_prec = dir_actuelle
    resultat.append(chemin[-1])
    return resultat
```

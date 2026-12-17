# Agro-Véto TB — Algorithmique et informatique 2021 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1 — Coupes contiguës

**1a.** La coupe `t[1:5]` contient `[-4, 1, -1, -9]` et vaut **−13**. Les sommes cumulées sont $0,4,0,1,0,-9,-1,-4$. La plus forte baisse entre deux valeurs dans cet ordre est de 4 à −9.

**1b.** Le second indice de coupe est exclu. La fonction est appelée avec des indices valides.

```python
def somme(t, i, j):
    total = 0
    for k in range(i, j):
        total += t[k]
    return total
```

## 2 — Recherche exhaustive

**2a.** La fonction correcte est **`somme_min_brute3`**.

**2b.** Le couple initial représente la première coupe, même si toutes les sommes sont positives. En cas d’égalité on conserve une coupe déjà trouvée.

```python
def coupe_min(t):
    minimum = t[0]
    debut, fin = 0, 1
    for i in range(len(t)):
        for j in range(i + 1, len(t) + 1):
            valeur = somme(t, i, j)
            if valeur < minimum:
                minimum = valeur
                debut, fin = i, j
    return debut, fin
```

## 3 — Un départ fixé

**3a.** Au départ la coupe contient seulement `t[i]`. À l’itération d’indice `k`, sa somme devient celle de `t[i:k+1]`.

```python
def min_coupe(t, i):
    total = t[i]
    minimum = total
    for k in range(i + 1, len(t)):
        total += t[k]
        minimum = min(minimum, total)
    return minimum
```

**3b.** Chaque coupe a un unique départ. On compare donc les minima correspondant aux différents départs.

```python
def somme_min_coupe(t):
    n = len(t)
    s_min = t[0]
    for i in range(n):
        s = min_coupe(t, i)
        if s < s_min:
            s_min = s
    return s_min
```

## 4 — Programmation dynamique

**4a.** On a $x_1=y_1=t_0$, car le préfixe de longueur 1 possède une seule coupe non vide.

**4b.** Une coupe se terminant à la case $j$ contient soit cette seule case, soit une coupe finissant à la case précédente suivie de $t_j$. On met à jour `y` en premier afin que `x` puisse tenir compte de cette nouvelle coupe. Le dernier indice vaut `len(t)-1`.

```python
def somme_min_dyn(t):
    x = y = t[0]
    for j in range(1, len(t)):
        y = min(y + t[j], t[j])
        x = min(x, y)
    return x
```

Les fonctions de recherche de minimum supposent la liste non vide, comme la définition de la coupe optimale. La dernière version prend un temps linéaire en sa longueur et un espace auxiliaire constant.

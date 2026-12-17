# Agro-Véto TB — Algorithmique et informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

## Préliminaire — Question 1

> [!INDICATION]
> Pour simuler une loi de Bernoulli, testez mentalement les probabilités 0 et 1. Elles permettent de distinguer immédiatement les deux sens possibles de l’inégalité.

Un tirage uniforme sur $[0,1[$ se trouve dans $[0,p[$ avec probabilité $p$. Le test strict donne toujours zéro si $p=0$, toujours un si $p=1$.

```python
from random import random

def ber(p):
    return int(random() < p)
```



## Partie 1 — Trafic dans un tunnel

> [!INDICATION]
> Tracez une ligne vide sous la ligne de départ. Le véhicule devant une voiture bloquée peut partir au même tour sans rendre sa case immédiatement disponible. À la question 6, vérifiez l’ancienne case d’entrée avant de tirer l’arrivée d’un véhicule.

### Questions 2 à 4

**2.** La liste contient huit cases, donc `len(T)` vaut `8`.

**3.** L’indice 1 désigne la deuxième case, occupée, donc `T[1]` vaut `1`.

**4.** Dans la configuration donnée, les voitures situées aux indices 1, 3 et 6 peuvent avancer. Celle d’indice 5 reste bloquée par sa voisine. L’état suivant est `[0, 0, 1, 0, 1, 1, 0, 1]`. Les mouvements se décident tous sur l’état de départ.

### Question 5

On lit exclusivement dans `T` et on écrit dans une liste neuve. La voiture éventuellement présente dans la dernière case disparaît. Il suffit de parcourir les positions qui la précèdent.

```python
def tunnel(T):
    L = [0] * len(T)
    for i in range(len(T) - 1):
        if T[i] == 1 and T[i + 1] == 0:
            L[i + 1] = 1
        if T[i] == 1 and T[i + 1] == 1:
            L[i] = 1
    return L
```

### Question 6

L’arrivée d’un nouveau véhicule dépend de l’occupation de la première case **avant** les déplacements.

```python
def tunnel2(T, p):
    L = tunnel(T)
    if T[0] == 0:
        L[0] = ber(p)
    return L
```

### Question 7

Le corps du programme affiche l’état initial puis les $n$ états successifs. Le texte appelle cette fonction `evol` et le squelette `evol2`. On reprend ici le nom du squelette.

```python
def evol2(T, n, p):
    L = T
    print(L)
    for _ in range(n):
        L = tunnel2(L, p)
        print(L)
```



## Partie 2 — Motif sur un coquillage

> [!INDICATION]
> Dans la table de huit triplets, regroupez les cas où le résultat vaut 1. Ils ont une somme impaire. À la Q11, cherchez visuellement la boucle emboîtée, l’addition et l’instruction de retour. Le rapport insiste sur l’indentation.

### Questions 8 et 9

**8.** Les deux extrémités valent zéro. Pour chaque triplet intérieur, le résultat est 1 s’il comprend un ou trois chiffres 1. La nouvelle ligne est `[0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 0]`.

**9.** Cette règle est celle de la parité, que calcule le reste de la somme des trois cases modulo 2.

```python
def coq(T):
    L = [0] * len(T)
    for i in range(1, len(T) - 1):
        L[i] = (T[i - 1] + T[i] + T[i + 1]) % 2
    return L
```

### Question 10

À chaque itération, la nouvelle ligne devient la référence pour l’étape suivante. L’historique obtenu comprend la ligne initiale et $n$ autres lignes.

```python
def evol4(T, n):
    A = [T]
    L = T
    for _ in range(n):
        L = coq(L)
        A.append(L)
    return A
```

### Question 11

C’est **`prop3`**. La boucle des colonnes se trouve dans celle des lignes, l’addition se trouve dans la boucle des colonnes et le retour se trouve après les deux boucles. La somme des valeurs d’une grille binaire compte les cases blanches. Pour la grille carrée de côté `len(M)`, on divise donc cette somme par `len(M) ** 2`.



## Partie 3 — Évolution d’une grille

> [!INDICATION]
> Dans la grille de sortie, commencez par conserver l’état d’une case déjà à 1. Pour les autres, distinguez le comptage des voisins dans la grille d’entrée et le tirage unique dans la grille de sortie. Au coin, les bornes du rectangle de recherche doivent rester dans la grille.

### Question 12

Le modèle de l’énoncé fait évoluer simultanément toutes les cases. Son algorithme pour **une étape** peut s’écrire en pseudo-code.

```text
Créer une grille A de même taille que T.
Pour chaque ligne i et chaque colonne j de T :
    Si T[i][j] vaut 1, écrire 1 dans A[i][j].
    Sinon :
        Mettre le compteur k à zéro.
        Pour chaque ligne r entre max(0, i-1) et min(n-1, i+1), bornes incluses :
            Pour chaque colonne c entre max(0, j-1) et min(n-1, j+1), bornes incluses :
                Si (r, c) est différent de (i, j), ajouter T[r][c] à k.
        Écrire ber(k*p) dans A[i][j].
Renvoyer A.
```

Ici $n$ est le nombre de lignes de la grille carrée $T$. Les bornes limitent automatiquement le voisinage à trois cases dans un coin, cinq sur un bord et huit à l’intérieur. Le paramètre du tirage reste entre 0 et 0,8 puisque $0\leq p\leq0{,}1$. Seul l’état antérieur intervient dans le calcul d’une nouvelle case.

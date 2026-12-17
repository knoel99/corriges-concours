# Agro-Véto TB — Algorithmique et informatique 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1 — Lancers d’une pièce

> [!INDICATION]
> Fixez une convention pour le résultat de chaque lancer. Le dernier lancer, celui qui donne face, fait aussi partie du temps d’attente.

**1–2.** On code pile par `1` et face par `0`. L’intervalle des tirages uniformes strictement inférieurs à $p$ a pour longueur $p$. La somme des résultats compte les piles.

```python
from random import random


def pile(p):
    if random() < p:
        return 1
    return 0


def lancers_piece(n, p):
    return sum(pile(p) for _ in range(n))
```

**3–4.** Il faut au moins un lancer. Chaque pile observé avant le premier face impose un lancer supplémentaire. Pour $p<1$, la probabilité d’attendre encore après $m$ lancers vaut $p^m$ et tend vers zéro.

```python
def premier_face(p):
    nombre = 1
    while pile(p) == 1:
        nombre += 1
    return nombre


def liste_nb_lancers(n, p):
    return [premier_face(p) for _ in range(n)]
```

**5–6.** On compte les temps égaux à $k$ puis on divise par le nombre d’expériences, supposé strictement positif. La question 6 omet le biais de la pièce dans ses arguments. Une valeur par défaut de $1/2$ permet l’appel à deux arguments demandé et permet aussi d’expliciter un autre biais.

```python
def nb_occurrences(liste, k):
    return sum(valeur == k for valeur in liste)


def frequence(n, k, p=0.5):
    temps = liste_nb_lancers(n, p)
    return nb_occurrences(temps, k) / n
```

Pour $k\geq1$, la probabilité estimée est $p^{k-1}(1-p)$.

## 2 — Résultats consécutifs

> [!INDICATION]
> Pour repérer le dernier maximum en cas d’égalité, autorisez le remplacement de l’ancien indice lorsque les longueurs sont égales.

**1a–b.** `suite` est une chaîne de caractères (`str`). Exactement dix lettres sont ajoutées, chacune pouvant être `F` ou `P`. Cocher la proposition formée d’un `F` puis de neuf `P`, et celle formée de dix `F` (en bas à gauche et en haut à droite).

**2.** Choisir `double_face1` et `double_face3`. La deuxième fonction décide dès la première position. La quatrième compte les `F`, qui peuvent être séparés.

**3a–c.** Résultats dans l’ordre : `1`, `3`, `4`. Le code essaie chaque départ et mesure la suite de `P` qui commence à cet indice. Les blocs de `F` ne contribuent pas au maximum.

**4.** Pour une chaîne non vide, comparer chaque caractère au caractère de départ du bloc. Après chaque bloc, avancer directement au suivant. L’appel sur `"PFFFPFPPPF"` renvoie `6`. Pour la chaîne vide, aucun indice n’existe, ce que représente `None`.

```python
def index_sous_chaine_max(ch):
    meilleur_indice = None
    maximum = 0
    debut = 0
    while debut < len(ch):
        fin = debut + 1
        while fin < len(ch) and ch[fin] == ch[debut]:
            fin += 1
        if fin - debut >= maximum:
            maximum = fin - debut
            meilleur_indice = debut
        debut = fin
    return meilleur_indice
```

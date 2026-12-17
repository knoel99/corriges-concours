# Agro-Véto TB — Algorithmique et informatique 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1 — Conversions

> [!INDICATION]
> Une chaîne conserve les zéros en tête. Convertissez chaque caractère séparément pour conserver sa position.

**a.i–ii.** `ch[0]` est une chaîne (`str`) de valeur `"1"`. `int(ch[0])` est l’entier (`int`) de valeur `1`.

**b.** Parcourir les caractères dans leur ordre donne les chiffres dans le même ordre.

```python
def stringToList(ch):
    return [int(caractere) for caractere in ch]
```

**c.** `"4" + str(2)` est la chaîne `"42"`, obtenue par concaténation.

**d.** Chaque élément de la liste représente un seul chiffre. On concatène donc les représentations sans séparateur.

```python
def listToString(chiffres):
    return "".join(str(chiffre) for chiffre in chiffres)
```

## 2.1 — Tirage et comparaison

> [!INDICATION]
> Un chiffre présent deux fois dans la proposition et une fois dans la solution ne peut compter qu’une seule fois parmi les chiffres communs.

**a–b.** Chaque appel à `randint(0, 9)` fournit un chiffre, bornes comprises. La liste des effectifs comprend dix cases, même si certains chiffres sont absents.

```python
from random import randint


def generateurSolution(n):
    return [randint(0, 9) for _ in range(n)]


def distribution(chiffres):
    effectifs = [0] * 10
    for chiffre in chiffres:
        effectifs[chiffre] += 1
    return effectifs
```

**c.** Cocher `nbEntiersCommuns4`. Pour chaque chiffre, son nombre de paires possibles est le minimum des deux effectifs. L’addition donne trois pour les listes `[4, 7, 7, 1]` et `[4, 4, 7, 7]`.

```python
def nbEntiersCommuns(liste1, liste2):
    a, b = distribution(liste1), distribution(liste2)
    return sum(min(a[k], b[k]) for k in range(10))
```

**d.** Compter les indices où les deux chiffres sont égaux.

```python
def bienPlaces(proposition, solution):
    return sum(p == s for p, s in zip(proposition, solution))
```

## 2.2 — Programme principal

> [!INDICATION]
> Le nombre total de chiffres communs inclut les chiffres déjà bien placés. Un succès au douzième tour doit aussi donner la victoire.

```python
nbChiffres = 4
nbEssaisMax = 12
nbEssais = 0
nbBienPlaces = 0
solution = generateurSolution(nbChiffres)
print("Vous avez au plus", nbEssaisMax, "essais.")
while nbEssais < nbEssaisMax and nbBienPlaces < nbChiffres:
    print("Nombre d'essais restants :", nbEssaisMax - nbEssais)
    proposition = stringToList(input("Entrez une proposition : "))
    nbBienPlaces = bienPlaces(proposition, solution)
    nbMalPlaces = nbEntiersCommuns(proposition, solution) - nbBienPlaces
    print("Nombre de chiffres bien placés :", nbBienPlaces)
    print("Nombre de chiffres mal placés :", nbMalPlaces)
    nbEssais += 1
if nbBienPlaces == nbChiffres:
    print("GAGNÉ !")
else:
    print("PERDU ! La solution était", listToString(solution))
```

Le programme suppose, comme l’énoncé, que chaque proposition contient exactement quatre chiffres. La solution `[0, 4, 7, 1]` s’affiche ainsi `0471` en cas de défaite.

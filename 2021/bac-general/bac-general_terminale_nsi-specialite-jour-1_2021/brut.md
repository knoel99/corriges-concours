# Bac général Terminale — NSI (spécialité) — jour 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/960bbe415c315d60b316ae1a2dfd7dffbf2df895#diff-a61885666dc3a98b1428d5f6d8963c57d21685c2634616111e9401a93b0cb376) |

## Présentation du sujet

L’épreuve dure 3 h 30. Le candidat traite trois exercices parmi cinq. Chaque exercice vaut 4 points. Les cinq sont corrigés ici dans l’ordre du sujet.

Les exercices portent sur les bases de données, les piles, les processus et le routage, le parcours d’un labyrinthe et le comptage d’inversions dans un tableau.

## Exercice 1 — Bases de données

### Q1

#### Solution

Les attributs `idPiece` et `idActeur` appartiennent à la clé primaire de `Role` et sont des clés étrangères. Pour insérer un rôle, il faut donc une ligne dans `Piece` et une ligne dans `Acteur` portant les identifiants indiqués. **Les deux tables étant vides, l’insertion est impossible.**

### Q2

#### Solution

```sql
INSERT INTO Role (idPiece, idActeur, nomRole)
VALUES (46721, 389761, 'Tartuffe');
```

### Q3

#### Solution

La requête remplace par **`Anglais`** la valeur de l’attribut `langue` dans toutes les lignes de `Piece` dont la langue vaut `Américain` ou `Britannique`.

### Q4

#### Solution

**a. Nom et prénom des artistes nés après 1990**

```sql
SELECT nom, prenom
FROM Acteur
WHERE anneeNaiss > 1990;
```

**b. Année de naissance du plus jeune artiste**

```sql
SELECT MAX(anneeNaiss)
FROM Acteur;
```

**c. Noms des rôles de Vincent Macaigne**

```sql
SELECT Role.nomRole
FROM Role
JOIN Acteur ON Role.idActeur = Acteur.idActeur
WHERE Acteur.nom = 'Macaigne' AND Acteur.prenom = 'Vincent';
```

**d. Titres des pièces écrites en russe dans lesquelles a joué Jeanne Balibar**

```sql
SELECT Piece.titre
FROM Piece
JOIN Role ON Piece.idPiece = Role.idPiece
JOIN Acteur ON Role.idActeur = Acteur.idActeur
WHERE Piece.langue = 'Russe'
  AND Acteur.nom = 'Balibar'
  AND Acteur.prenom = 'Jeanne';
```

## Exercice 2 — Piles et programmation orientée objet

### Q1

#### Solution

**a. Création de la pile**

```python
pile1 = Pile()
pile1.empiler(7)
pile1.empiler(5)
pile1.empiler(2)
```

**b. Affichage**

On dépile `2`, puis on empile `5` et enfin `2`. L’affichage est **`7, 5, 5, 2`**.

### Q2

#### Solution

**a. Affichages**

| Cas | Affichage |
| --- | --- |
| 1 | `3, 2` |
| 2 | `3, 2, 5, 7` |
| 3 | `3` |
| 4 | `pile vide` |

**b. Rôle de `mystere`**

La fonction dépile `pile` et empile les éléments retirés dans une nouvelle pile. Elle s’arrête à la première occurrence de `element` rencontrée depuis le sommet, en l’incluant, ou lorsque la pile de départ est épuisée. **La pile renvoyée contient les éléments retirés dans l’ordre inverse de leur ordre initial du fond vers le sommet.**

### Q3

#### Solution

```python
def etendre(pile1, pile2):
    while not pile2.est_vide():
        pile1.empiler(pile2.depiler())
```

Le sommet de `pile2` est transféré en premier et son fond en dernier. **`pile2` est vide à la fin**.

### Q4

#### Solution

```python
def supprime_toutes_occurences(pile, element):
    elements_conserves = Pile()
    while not pile.est_vide():
        sommet = pile.depiler()
        if sommet != element:
            elements_conserves.empiler(sommet)
    etendre(pile, elements_conserves)
```

Le premier transfert écarte les occurrences à supprimer. Le second rétablit l’ordre initial des éléments conservés. Dans l’exemple, l’affichage final est **`7, 2, 3`**.

## Exercice 3 · Partie A — Processus

### Q1

#### Solution

La première commande est **`/sbin/init`**, de PID 1 et de PPID 0.

### Q2

#### Solution

Dans l’extrait, les processus actifs sont **5440** et **5450**. Le premier caractère de leur état `STAT` est `R` (respectivement `R` et `R+`).

### Q3

#### Solution

`ps` a pour PPID 1912. Il a donc été lancé depuis **le processus `Bash` de PID 1912**. Les autres commandes lancées directement depuis ce processus dans l’extrait sont **`Bash`** (PID 2014 et 2013) et **`python programme1.py`** (PID 5437). `python programme2.py` a pour parent direct le `Bash` de PID 2013.

### Q4

#### Solution

En supposant une attribution croissante des PID au cours de ces lancements, **`python programme1.py` a été lancé avant `python programme2.py`**. Son PID 5437 est inférieur au PID 5440 de la seconde commande.

### Q5

#### Solution

**L’ordre de fin est indéterminable.** Il dépend entre autres du travail restant à chacun des processus, des éventuelles attentes et de l’ordonnancement. Le tableau donne leur état à un instant donné.

## Exercice 3 · Partie B — Routage

Le schéma de la page 7 donne un débit de 100 Mbit/s sur A–B, B–C, C–E et E–F, et de 10 Mbit/s sur A–D, C–D et D–E.

### Q1

#### Solution

RIP compte un saut par liaison. En remontant depuis F, E est à un saut, C et D à deux, A et B à trois.

| Machine | Prochain saut | Distance |
| --- | --- | ---: |
| A | D | 3 |
| B | C | 3 |
| C | E | 2 |
| D | E | 2 |
| E | F | 1 |

### Q2

#### Solution

Pour un débit $d$ exprimé en bit/s, le coût de la liaison est donné par

$$
c(d) = \frac{10^8}{d}
$$

Les liaisons à 100 Mbit/s coûtent 1. Celles à 10 Mbit/s coûtent 10. Les meilleures routes de A, B, C et E passent par les liaisons de coût 1. Depuis D, les distances par E, C et A valent respectivement 11, 12 et 14. On retient la route par E.

| Machine | Prochain saut | Distance |
| --- | --- | ---: |
| A | B | 4 |
| B | C | 3 |
| C | E | 2 |
| D | E | 11 |
| E | F | 1 |

### Q3

#### Solution

La route RIP **A → D → E → F** est limitée à **10 Mbit/s** par ses liaisons A–D et D–E. Les liaisons de la route OSPF **A → B → C → E → F** sont toutes à **100 Mbit/s**. **OSPF fournit donc le meilleur débit entre A et F** dans ce réseau.

## Exercice 4 · Partie A — Représentation d’un labyrinthe

### Q1

#### Solution

Le départ se situe en deuxième ligne, première colonne, soit aux indices `(1, 0)`.

```python
lab2[1][0] = 2
```

### Q2

#### Solution

```python
def est_valide(i, j, n, m):
    return 0 <= i < n and 0 <= j < m
```

### Q3

#### Solution

```python
def depart(lab):
    n = len(lab)
    m = len(lab[0])
    for i in range(n):
        for j in range(m):
            if lab[i][j] == 2:
                return (i, j)
```

### Q4

#### Solution

```python
def nb_cases_vides(lab):
    nombre = 0
    for ligne in lab:
        for case in ligne:
            if case in (0, 2, 3):
                nombre += 1
    return nombre
```

Le départ et l’arrivée sont inclus dans le comptage. Pour `lab2` corrigé, on obtient **19**.

## Exercice 4 · Partie B — Recherche d’une solution dans un labyrinthe

### Q1

#### Solution

La case du haut est marquée 4, celle de droite est hors du tableau. Les cases du bas et de gauche sont libres. La fonction renvoie **`[(2, 2), (1, 1)]`**, dans un ordre quelconque.

### Q2

#### Solution

**a. Suite des opérations sur `chemin`**

```python
chemin.append((3, 3))
chemin.append((3, 4))
chemin.pop()
chemin.pop()
chemin.pop()
chemin.append((1, 4))
chemin.append((1, 5))
```

Les trois retraits ramènent à `(1, 3)`. Le chemin final est **`[(1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (1, 5)]`**.

**b. Fonction de recherche du chemin**

```python
def solution(lab):
    chemin = [depart(lab)]
    case = chemin[0]
    i = case[0]
    j = case[1]
    while lab[i][j] != 3:
        lab[i][j] = 4
        cases_libres = voisines(i, j, lab)
        if cases_libres:
            chemin.append(cases_libres[0])
        else:
            chemin.pop()
        i, j = chemin[-1]
    return chemin
```

`chemin` relie le départ à la case courante. Chaque avancée ajoute une case jamais visitée. Un retrait intervient quand tous les voisins accessibles ont déjà été visités, et les marques empêchent de réexplorer la branche abandonnée. La grille est finie et contient un chemin vers l’arrivée, que le parcours atteint avant d’épuiser la liste. La fonction **renvoie le chemin solution**.

## Exercice 5 — Questions préliminaires

### Q1

#### Solution

Les indices vérifient $1<3$ et les valeurs correspondantes vérifient $8>7$. **`(1, 3)` forme une inversion.**

### Q2

#### Solution

Les valeurs à comparer sont `tab[2]`, qui vaut 3, et `tab[3]`, qui vaut 7. Comme $3<7$, **`(2, 3)` est exclu des inversions**.

## Exercice 5 · Partie A — Méthode itérative

### Q1

#### Solution

**a. Valeurs renvoyées**

| Cas | Valeur renvoyée |
| --- | ---: |
| 1 | 0 |
| 2 | 1 |
| 3 | 2 |

**b. Rôle de `fonction1`**

La fonction compte **les inversions dont le premier indice est `i`**. Elle examine les indices `j` strictement supérieurs à `i` et retient ceux pour lesquels `tab[j] < tab[i]`.

### Q2

#### Solution

```python
def nombre_inversion(tab):
    total = 0
    for i in range(len(tab)):
        total += fonction1(tab, i)
    return total


nombre_inversions = nombre_inversion
```

Chaque inversion est comptée à partir de son premier indice. Le second nom reprend la graphie des exemples d’appels de l’énoncé.

### Q3

#### Solution

Pour un tableau de longueur $n$, le temps d’exécution est **quadratique**, d’ordre $\Theta(n^2)$.

## Exercice 5 · Partie B — Méthode récursive

### Q1

#### Solution

**Le tri fusion** a une complexité en temps d’ordre $\Theta(n\log n)$ dans le pire cas.

### Q2

#### Solution

```python
def moitie_gauche(tab):
    indice_coupure = (len(tab) + 1) // 2
    return tab[:indice_coupure]
```

La tranche est un nouveau tableau. Si la longueur est impaire, elle comprend l’élément central.

### Q3

#### Solution

```python
def nb_inversions_rec(tab):
    if len(tab) <= 1:
        return 0

    gauche = moitie_gauche(tab)
    droite = moitie_droite(tab)
    inversions_gauche = nb_inversions_rec(gauche)
    inversions_droite = nb_inversions_rec(droite)

    gauche_triee = tri(gauche)
    droite_triee = tri(droite)
    inversions_croisees = nb_inv_tab(gauche_triee, droite_triee)
    return inversions_gauche + inversions_droite + inversions_croisees
```

Une inversion est interne à l’une des deux moitiés ou relie une position de gauche à une position de droite. Les deux appels récursifs traitent les inversions internes. Trier séparément les moitiés conserve le nombre de couples de valeurs en inversion entre elles, car toute position du premier tableau reste placée avant celles du second. **La somme des trois comptes donne le total.**

## Bilan

Le sujet vérifie le passage d’un modèle à son exécution. Les clés guident les jointures, le sommet de pile détermine l’ordre des retraits et la métrique de routage détermine le chemin choisi. En algorithmique, la liste du chemin permet de revenir sur une décision et la séparation en moitiés ramène le décompte à trois catégories de couples.

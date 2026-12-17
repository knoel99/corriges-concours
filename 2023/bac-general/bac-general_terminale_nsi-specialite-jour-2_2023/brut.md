# Bac général Terminale — NSI (spécialité) — jour 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/680a1b7ba99b58789083563416734a8be1580454#diff-cd29a235e91fe4fce47bd8faeae6f71c89a62d53d630fcde19322c82e1837487) |

## Présentation du sujet

L’épreuve du 21 mars 2023 dure 3 h 30, sans calculatrice. Les trois exercices sont à traiter. Ils portent sur les protocoles de routage, le modèle relationnel et le langage SQL, puis sur les arbres binaires de recherche et les files en Python.

## Exercice 1 (3 points)

### Q1

#### Solution

Depuis B, on atteint A et G en un saut, puis D, E, F et H en deux sauts. C est atteint au troisième saut. Depuis F, on atteint A et E en un saut, puis B, D et G en deux sauts. C et H sont atteints au troisième saut.

**Tables de coûts RIP**

| Destination | Depuis B | Depuis F |
| --- | ---: | ---: |
| A | 1 | 1 |
| B | — | 2 |
| C | 3 | 3 |
| D | 2 | 2 |
| E | 2 | 1 |
| F | 2 | — |
| G | 1 | 2 |
| H | 2 | 3 |

### Q2

#### Solution

Le coût minimal est **3 sauts**. H est relié à G et à C. Depuis F, G est à deux sauts, via A ou via E, tandis que C est à trois sauts. Les deux chemins de coût minimal sont **F → A → G → H** et **F → E → G → H**.

### Q3

#### Solution

Les seules destinations de coût 1 depuis Z sont **C et H**. On conserve les liaisons de la figure 2 et on ajoute **Z–C et Z–H**.

```text
      B
     / \
    A---G---------------H
    | \  \              |\
    |  F--E             | Z
    |                   |/
    D-------------------C
```

Pour un nœud X du graphe initial, on note $d_0$ la distance en sauts dans ce graphe. Après le premier saut vers C ou H, la distance restante est mesurée dans le graphe initial.

$$
d(Z,X) = 1 + \min\{d_0(C,X), d_0(H,X)\}
$$

| Destination | A | B | C | D | E | F | G | H |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Coût depuis Z | 3 | 3 | 1 | 2 | 3 | 4 | 2 | 1 |

### Q4

#### Solution

Sur la figure 3, H est relié à G et à C. La liaison G–H coûte à elle seule 100. Comme les coûts sont positifs, un chemin minimal passe au plus une fois par chaque nœud. En arrivant par C, on doit donc emprunter A–D, D–C et C–H, qui totalisent 30. Les chemins de B à A qui peuvent précéder cette fin sont B → A (10), B → G → A (11) et B → G → E → F → A (4).

Le chemin OSPF est donc **B → G → E → F → A → D → C → H**, de coût **34**.

## Exercice 2 (3 points)

### Q1

#### Solution

**a.** Une **clé primaire** est un attribut ou un ensemble d’attributs qui identifie chaque ligne de façon unique. Chaque ligne possède une valeur de clé renseignée, distincte de celles des autres lignes.

**b.** La valeur **`id_astronaute = 3`** est déjà attribuée à Mathias Maurer. Son insertion pour Claudie Haigneré viole l’unicité de la clé primaire.

**c.** `Fusee (id_fusee : INT, modele : TEXT, constructeur : TEXT, nb_places : INT)`, avec **`id_fusee` pour clé primaire**.

### Q2

#### Solution

**a.** La requête renvoie **2**, pour les fusées Falcon 9 et Starship.

**b.**

```sql
SELECT modele, constructeur
FROM Fusee
WHERE nb_places >= 4;
```

**c.**

```sql
SELECT nom, prenom
FROM Astronaute
ORDER BY nom;
```

### Q3

#### Solution

**a.** La fusée Soyouz porte l’identifiant 3. Les identifiants de Thomas Pesquet et Megan McArthur sont 1 et 4.

```sql
INSERT INTO Vol VALUES (5, 3, '12/04/2023');
INSERT INTO Equipe VALUES (5, 1);
INSERT INTO Equipe VALUES (5, 4);
```

Ces insertions suivent les données fournies, où `Equipe` contient plusieurs lignes par vol. La clé primaire composée **`(id_vol, id_astronaute)`** permet ces lignes, tandis que le soulignement de `id_vol` seul dans l’énoncé contredit leur présence.

**b.**

```sql
SELECT Astronaute.nom, Astronaute.prenom
FROM Vol
JOIN Equipe ON Vol.id_vol = Equipe.id_vol
JOIN Astronaute ON Equipe.id_astronaute = Astronaute.id_astronaute
WHERE Vol.Date = '25/10/2022';
```

Pour le vol 2, on obtient **PESQUET Thomas** et **MAURER Mathias**.

## Exercice 3 (6 points) — Partie 1

### Q1

#### Solution

L’arbre contient cinq nœuds. Un plus long chemin est `dfifi` → `annieji` → `aalice`, qui contient trois nœuds. La **taille est 5** et la **hauteur est 3**.

### Q2

#### Solution

`davidbg` se place à droite de `celine`, après être descendu à gauche de `dfifi` puis à droite de `annieji`. `papicoeur` se place à droite de `helene`, dans le sous-arbre droit de `dfifi`.

```text
dfifi
├── gauche : annieji
│   ├── gauche : aalice
│   └── droite : celine
│       └── droite : davidbg
└── droite : helene
    └── droite : papicoeur
```

### Q3

#### Solution

**C — Parcours en profondeur dans l’ordre infixe.** Il visite le sous-arbre gauche, la racine, puis le sous-arbre droit. Cet ordre place les identifiants plus petits avant la racine et les plus grands après, dans chaque sous-arbre.

### Q4

#### Solution

La ligne 5 renvoie `True`. Les lignes 7 et 9 cherchent dans le sous-arbre droit ou gauche selon la comparaison. Un sous-arbre absent est représenté par `None` et la recherche s’y termine avec `False`.

```python
def present(self, identifiant):
    if self.est_vide():
        return False
    elif self.racine() == identifiant:
        return True
    elif self.racine() < identifiant:
        return self.sd().present(identifiant) if self.sd() is not None else False
    else:
        return self.sg().present(identifiant) if self.sg() is not None else False
```

## Exercice 3 — Partie 2

### Q5

#### Solution

**a.** `est_vide(f1)` renvoie **`False`**, car `f1` contient quatre éléments.

**b.** `defiler(f1)` retire `'file'`, qui se trouvait en tête à droite.

```text
'bac' 'nsi' '2023'
```

**c.** Les trois insertions successives se font à gauche, à la queue de la file.

```text
'poule' 'python' 'castor'
```

### Q6

#### Solution

La première boucle compte les éléments en les transférant de `f` vers `g`. La deuxième transfère les éléments de `g` vers `f` dans le même ordre de défilement, ce qui rétablit `f`.

```python
def longueur(f):
    resultat = 0
    g = creer_file()
    while not est_vide(f):
        elt = defiler(f)
        resultat = resultat + 1
        enfiler(g, elt)
    while not est_vide(g):
        enfiler(f, defiler(g))
    return resultat
```

### Q7

#### Solution

**C — `'2!@59fgds'`** est accepté, car il a neuf caractères et contient `!` et `@`. `'best@'` compte cinq caractères. `'paptap23'` compte huit caractères, tous alphanumériques.

### Q8

#### Solution

Si la file est pleine, on retire l’élément en tête, qui est le plus ancien. On ajoute ensuite `mdp` à la queue.

```python
def ajouter_mot(f, mdp):
    if longueur(f) == 3:
        defiler(f)
    enfiler(f, mdp)
```

### Q9

#### Solution

À chaque égalité entre l’élément défilé et `mdp`, on mémorise `True`. On transfère tous les éléments avant de restaurer `f` et de renvoyer le résultat.

```python
def mot_file(f, mdp):
    g = creer_file()
    present = False
    while not est_vide(f):
        elt = defiler(f)
        enfiler(g, elt)
        if elt == mdp:
            present = True
    while not est_vide(g):
        enfiler(f, defiler(g))
    return present
```

### Q10

#### Solution

On ajoute `nv_mdp` si la chaîne est valide et absente de l’historique. Dans les autres cas, la fonction renvoie `False` avec l’état initial de la file.

```python
def modification(f, nv_mdp):
    if est_valide(nv_mdp) and not mot_file(f, nv_mdp):
        ajouter_mot(f, nv_mdp)
        return True
    return False
```

## Bilan

RIP minimise le nombre de sauts et OSPF la somme des coûts des liaisons. Les jointures relient les vols aux astronautes par la table `Equipe`. Dans un arbre binaire de recherche, l’ordre des clés détermine la branche à suivre. Dans une file, deux transferts complets préservent l’ordre initial, tandis que défiler avant une insertion dans une file pleine écarte l’entrée la plus ancienne.

# Bac général Terminale — NSI (spécialité) — jour 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fae5d4e0eda7094b521d37a3eb6a58a14f4d5ae2#diff-64048505e7d268e69ffe0471a17ace9163afcfdcd0edee8638fe20e420fe7e70) |

## Présentation du sujet

L’épreuve du jeudi 12 mai 2022 dure **3 h 30**, sans calculatrice. Le candidat choisit **trois exercices parmi les cinq proposés**, chacun sur 4 points. Les cinq sont corrigés ici. Ils portent sur les arbres binaires de recherche, les piles, le routage IPv4, les bases de données relationnelles et la construction récursive d’un labyrinthe. Les figures et la formule de coût absentes de l’extraction texte sont lues dans le PDF du sujet.

## Exercice 1 — Arbres binaires de recherche

### Q1

#### Solution

**a.** L’arbre contient **8 nœuds**.

**b.** Un plus long chemin de la racine à une feuille est 15 → 21 → 18 → 20. Il contient quatre nœuds, donc la **hauteur vaut 4**.

**c.** Le sous-arbre droit de 15 a pour racine 21.

```text
     21
    /  \
   18   27
     \
      20
```

**d.** À la racine 15, les valeurs à gauche sont 11, 13 et 14, et celles à droite sont 18, 20, 21 et 27. Elles sont respectivement strictement inférieures et supérieures à 15. Sous 13, les feuilles 11 et 14 respectent le même ordre. Sous 21, 18 et 20 sont à gauche et 27 est à droite. Enfin, 20 est à droite de 18 et lui est supérieur. **L’arbre est un arbre binaire de recherche.**

**e.** Comme 17 est supérieur à 15, puis inférieur à 21 et à 18, **17 devient le fils gauche de 18**.

```text
        15
       /  \
     13    21
    / \    / \
   11 14  18 27
          / \
         17 20
```

### Q2

#### Solution

**a.** L’instruction **(C)** construit la racine 15, son fils gauche 13 et son fils droit 21.

**b.** Pour une valeur inférieure à la racine, la ligne 7 reconstruit le nœud en insérant `v` dans le sous-arbre gauche.

```python
return Noeud(ins(v, abr.gauche), abr.valeur, abr.droit)
```

### Q3

#### Solution

**a.** Chaque appel sur un nœud déclenche deux appels, y compris quand un sous-arbre est vide. Les huit nœuds déclenchent 16 appels. Avec l’appel initial, **on compte 17 appels**, dont 9 sur `None`.

**b.** Lorsque la racine est inférieure ou égale à `v`, aucune valeur du sous-arbre gauche n’atteint `v`. À l’égalité, on compte la racine.

```python
def nb_sup(v, abr):
    if abr is None:
        return 0
    if abr.valeur < v:
        return nb_sup(v, abr.droit)
    if abr.valeur == v:
        return 1 + nb_sup(v, abr.droit)
    return 1 + nb_sup(v, abr.gauche) + nb_sup(v, abr.droit)
```

## Exercice 2 — Piles et jeu de la poussette

### Q1

#### Solution

**a.** La pile initiale est `[4, 9, 8, 7, 4, 2]`, sommet à gauche. Après chaque examen, le parcours continue à l’élément suivant de la pile obtenue.

| Parcours | Triplet réduit | Pile après suppression de l’élément central |
| --- | --- | --- |
| 1 | `(4, 9, 8)` | `[4, 8, 7, 4, 2]` |
| 1 | `(8, 7, 4)` | `[4, 8, 4, 2]` |
| 2 | `(4, 8, 4)` | `[4, 4, 2]` |
| 3 | `(4, 4, 2)` | `[4, 2]` |

**La pile finale est `[4, 2]`.**

**b.** Les parcours successifs aboutissent aux piles suivantes, écrites du sommet vers la base.

| Pile | Départ | État après le dernier parcours avec suppression | Taille finale |
| --- | --- | --- | --- |
| A | `[5, 4, 5, 4, 2, 1]` | `[5, 5, 4, 2, 1]` | 5 |
| B | `[4, 5, 4, 9, 2, 0]` | `[4, 0]` | 2 |
| C | `[3, 4, 8, 7, 6, 1]` | `[3, 4, 6, 1]` | 4 |

Dans les piles finales A et C, les extrémités de chaque triplet consécutif sont de parités opposées. **Seule la pile B est gagnante.**

### Q2

#### Solution

Le troisième élément reste dans la pile. On réempile le deuxième si les extrémités ont des parités différentes, puis le premier dans tous les cas.

```python
def reduire_triplet_au_sommet(p):
    a = depiler(p)
    b = depiler(p)
    c = sommet(p)
    if a % 2 != c % 2:
        empiler(p, b)
    empiler(p, a)
```

### Q3

#### Solution

**a.** Il faut au moins **3 éléments** pour former un triplet.

**b.** La pile auxiliaire `q` recueille les sommets déjà examinés. La dépiler vers `p` restitue l’ordre des éléments conservés.

```python
def parcourir_pile_en_reduisant(p):
    q = creer_pile_vide()
    while taille(p) >= 3:
        reduire_triplet_au_sommet(p)
        e = depiler(p)
        empiler(q, e)
    while not est_vide(q):
        e = depiler(q)
        empiler(p, e)
    return p
```

### Q4

#### Solution

La taille de départ se mémorise **avant** le parcours, qui modifie `p` en place. Un appel récursif a lieu seulement si la taille a strictement diminué.

```python
def jouer(p):
    taille_initiale = taille(p)
    q = parcourir_pile_en_reduisant(p)
    if taille(q) == taille_initiale:
        return p
    else:
        return jouer(q)
```

## Exercice 3 — Réseaux et protocoles de routage

### Q1

#### Solution

**a.** Avec le préfixe `/24`, le dernier octet est la partie machine. En le mettant à zéro, on obtient le **réseau `192.168.1.0/24`**.

**b.** En mettant les huit bits de la partie machine à 1, on obtient l’**adresse de diffusion `192.168.1.255`**.

**c.** On retire l’adresse du réseau et l’adresse de diffusion des $2^8$ adresses du bloc. La capacité est de **254 machines adressables**.

$$
2^8-2=254
$$

**d.** On peut proposer **`192.168.1.4/24`**, sous réserve que l’adresse soit libre. Elle fait partie des adresses utilisables et elle n’est attribuée à aucun poste dans le schéma.

### Q2

#### Solution

**a.** D’après la figure 1, la source est reliée à A et le réseau destinataire à D. Avec un passage au plus par routeur, les **six routes** sont les suivantes.

| Premier saut depuis A | Routes jusqu’à D |
| --- | --- |
| Vers B | A → B → C → E → D et A → B → C → F → D |
| Vers C | A → C → E → D et A → C → F → D |
| Vers E | A → E → D et A → E → C → F → D |

**b.** Plusieurs routes assurent une **solution de repli** si une liaison ou un routeur intermédiaire devient indisponible et qu’un autre chemin reste opérationnel.

### Q3

#### Solution

**a.** A atteint B, C et E en un seul saut. La table de A est donc la suivante.

| Destination | Passe par |
| --- | --- |
| B | B |
| C | C |
| D | E |
| E | E |
| F | C |

**b.** Pour la destination D, la table de B indique C, celle de C indique E et celle de E indique D. Le parcours est **B → C → E → D**.

**c.** Après la suppression de B–C et A–E, B a pour seul voisin A. A atteint E, F et D en passant par C. Voici les prochains sauts des trois routeurs.

| Destination | Routeur A | Routeur B | Routeur C |
| --- | --- | --- | --- |
| A | — | A | A |
| B | B | — | A |
| C | C | A | — |
| D | C | A | E |
| E | C | A | E |
| F | C | A | F |

Depuis C, E et F donnent tous deux un trajet de deux sauts vers D. Le tableau conserve E, le choix de la table initiale.

**d.** Avec ce choix, le nouveau parcours est **B → A → C → E → D**. L’autre parcours minimal est **B → A → C → F → D**. Chacun compte quatre sauts.

### Q4

#### Solution

**a.** La relation donnée dans le PDF utilise le débit $d$ en bit/s. Les coûts sont sans unité.

$$
c(d)=\frac{10^8}{d}
$$

| Liaison | Application numérique | Coût |
| --- | --- | --- |
| Ethernet | $10^8/10^7$ | **10** |
| Fast-Ethernet | $10^8/10^8$ | **1** |
| Fibre | $10^8/10^9$ | **0,1** |

**b.** Sur le réseau initial, le graphe pondéré des routeurs est le suivant.

```text
             A -------- 1 -------- E
           /   \                 /   \
         1      0,1           0,1      0,1
       /            \       /              \
      B ----- 10 ----- C                     D
                         \                 /
                           1            0,1
                             \        /
                                  F
```

**c.** La source passe par B et le réseau destinataire est relié à D. Le coût de chaque route est la somme des coûts des liaisons entre ses routeurs.

| Route | Somme des coûts | Coût total |
| --- | --- | --- |
| B → A → C → E → D | 1 + 0,1 + 0,1 + 0,1 | **1,3** |
| B → A → C → F → D | 1 + 0,1 + 1 + 0,1 | 2,2 |
| B → A → E → D | 1 + 1 + 0,1 | 2,1 |
| B → A → E → C → F → D | 1 + 1 + 0,1 + 1 + 0,1 | 3,2 |
| B → C → A → E → D | 10 + 0,1 + 1 + 0,1 | 11,2 |
| B → C → E → D | 10 + 0,1 + 0,1 | 10,2 |
| B → C → F → D | 10 + 1 + 0,1 | 11,1 |

**d.** OSPF choisit **B → A → C → E → D**, dont le coût **1,3** est le plus faible.

## Exercice 4 — Bases de données relationnelles et SQL

### Q1

#### Solution

**a.** La requête renvoie ces deux lignes. Leur ordre peut varier en l’absence de clause `ORDER BY`.

| titre |
| --- |
| Hey Jude |
| I Want To hold Your Hand |

**b.** On filtre la table `interpretes` sur le pays.

```sql
SELECT nom
FROM interpretes
WHERE pays = 'Angleterre';
```

**c.** Le résultat est trié par année croissante sur les données initiales.

| titre | annee |
| --- | ---: |
| I Want To hold Your Hand | 1963 |
| Like a Rolling Stone | 1965 |
| Respect | 1967 |
| Hey Jude | 1968 |
| Imagine | 1970 |
| Smells Like Teen Spirit | 1991 |

**d.** La requête suivante renvoie **6** sur la table initiale.

```sql
SELECT COUNT(*)
FROM morceaux;
```

**e.** On trie sur la colonne `titre`.

```sql
SELECT titre
FROM morceaux
ORDER BY titre;
```

### Q2

#### Solution

**a.** **`morceaux.id_interprete`** est une clé étrangère. Elle référence la clé primaire `interpretes.id_interprete` pour associer chaque morceau à son interprète.

**b.** Le schéma relationnel est le suivant.

| Relation et attributs | Clé primaire | Clé étrangère |
| --- | --- | --- |
| `interpretes(id_interprete, nom, pays)` | `id_interprete` | — |
| `morceaux(id_morceau, titre, annee, id_interprete)` | `id_morceau` | `id_interprete` → `interpretes.id_interprete` |

**c.** L’identifiant `1` est déjà celui de Bob Dylan. Son insertion une deuxième fois viole **l’unicité de la clé primaire** de la table `interpretes`.

### Q3

#### Solution

**a.** La clé primaire du morceau « Imagine » vaut 3.

```sql
UPDATE morceaux
SET annee = 1971
WHERE id_morceau = 3;
```

**b.** On crée la ligne de The Who avec l’identifiant 6.

```sql
INSERT INTO interpretes (id_interprete, nom, pays)
VALUES (6, 'The Who', 'Angleterre');
```

**c.** Le morceau porte l’identifiant 7 et référence l’interprète 6.

```sql
INSERT INTO morceaux (id_morceau, titre, annee, id_interprete)
VALUES (7, 'My Generation', 1965, 6);
```

### Q4

#### Solution

On joint chaque morceau à son interprète et on filtre sur le pays.

```sql
SELECT morceaux.titre
FROM morceaux
JOIN interpretes ON morceaux.id_interprete = interpretes.id_interprete
WHERE interpretes.pays = 'États-Unis';
```

Les titres renvoyés sont **Like a Rolling Stone**, **Respect** et **Smells Like Teen Spirit**.

## Exercice 5 — Labyrinthe et méthode diviser pour régner

### Q1

#### Solution

Les arguments suivent l’ordre Nord, Est, Sud, Ouest.

```python
cellule = Cellule(True, False, True, True)
```

### Q2

#### Solution

La boucle extérieure crée une liste par ligne. La boucle intérieure crée une cellule distincte, avec quatre murs, à chaque colonne.

```python
def construire_grille(self, hauteur, longueur):
    grille = []
    for i in range(hauteur):
        ligne = []
        for j in range(longueur):
            cellule = Cellule(True, True, True, True)
            ligne.append(cellule)
        grille.append(ligne)
    return grille
```

### Q3

#### Solution

Le mur Sud de `cellule2` fait face au mur Nord de `cellule1`. La ligne 19 est la suivante.

```python
cellule2.murs['S'] = False
```

### Q4

#### Solution

Le voisin ouest est sur la même ligne, une colonne avant `cellule1`. On retire les murs Ouest et Est qui se font face. Les lignes 21 à 23 forment la seconde branche ci-dessous.

```python
def creer_passage(self, c1_lig, c1_col, c2_lig, c2_col):
    cellule1 = self.grille[c1_lig][c1_col]
    cellule2 = self.grille[c2_lig][c2_col]
    if c1_lig - c2_lig == 1 and c1_col == c2_col:
        cellule1.murs['N'] = False
        cellule2.murs['S'] = False
    elif c1_lig == c2_lig and c1_col - c2_col == 1:
        cellule1.murs['O'] = False
        cellule2.murs['E'] = False
```

### Q5

#### Solution

Les boucles parcourent les paires de cellules voisines à partir de `colonne` ou `ligne`. La ligne 27 du sujet place la seconde cellule à l’est de la première. Il faut **inverser les deux cellules** pour utiliser le cas ouest de `creer_passage` complété en Q4.

```python
if haut == 1:
    for k in range(colonne, colonne + long - 1):
        self.creer_passage(ligne, k + 1, ligne, k)
elif long == 1:
    for k in range(ligne, ligne + haut - 1):
        self.creer_passage(k + 1, colonne, k, colonne)
```

### Q6

#### Solution

La première coupe est verticale et s’ouvre sur la ligne 0. Les deux carrés de côté 4 sont ensuite coupés horizontalement, puis les rectangles de taille $2\times 4$ verticalement et les carrés de côté 2 horizontalement. Dans chaque bande finale de taille $1\times 2$, on ouvre le seul mur intérieur. Les murs restants sont représentés ci-dessous.

```text
+---+---+---+---+---+---+---+---+
|                               |
+   +---+   +---+   +---+   +---+
|       |       |       |       |
+   +---+---+---+   +---+---+---+
|               |               |
+   +---+   +---+   +---+   +---+
|       |       |       |       |
+---+---+---+---+---+---+---+---+
```

## Bilan

La propriété d’ordre de l’arbre permet d’écarter un sous-arbre du comptage. La taille d’une pile permet de détecter l’arrêt des réductions. RIP minimise les sauts et OSPF additionne les coûts. En SQL, la jointure utilise la clé étrangère des morceaux. Dans le labyrinthe, chaque coupe ajoute un passage entre deux sous-grilles.

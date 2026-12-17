# CCINP TSI — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5d551094a83ac92d8e8c096e1b6341e4f70bf9d2#diff-57a97b133e2d00cee0ce56550cf246bc476c194c49cfed84f5ba6eb694839b60) |

## Présentation du sujet

Épreuve d'informatique de la filière TSI, durée 3 heures, calculatrices interdites. Cinq parties indépendantes, 22 questions au total, à rédiger directement sur le Document Réponse : des fonctions Python (parties I à III), un tableau à compléter et un chemin à justifier (partie IV), puis des requêtes SQL (partie V). On peut utiliser les fonctions des questions précédentes même si on ne les a pas toutes implémentées : ne pas bloquer sur une question ratée.

- **Partie I (Q1–Q4)** : clé de contrôle du numéro de sécurité sociale (modulo 97) — manipulation de chaînes de caractères et conversions `str`/`int`.
- **Partie II (Q5–Q9)** : algorithme de Luhn pour les numéros de carte de crédit — listes, slicing, tuples, dictionnaires.
- **Partie III (Q10–Q17)** : QR code version 1, matrice $21 \times 21$ — listes de listes, bloc de positionnement 7×7, rotation de 90°.
- **Partie IV (Q18–Q19)** : algorithme de Dijkstra sur un graphe de serveurs, tableau M+ sur le Document Réponse.
- **Partie V (Q20–Q22)** : requêtes SQL sur la base Gestion_Entreprise (tables clients, produits, ventes de l'annexe 2).

Notions du programme mobilisées : division euclidienne (`//`, `%`), chaînes (`len`, concaténation), listes en compréhension et slicing (`[::-1]`, `[0::2]`), tuples et dictionnaires, matrices en listes de listes, graphes pondérés (algorithme de Dijkstra fourni dans l'énoncé), bases de données relationnelles et SQL (jointures, `DISTINCT`, comparaisons numériques et comparaison de dates textuelles).

Questions abordables à ne pas laisser passer : Q1, Q2, Q5, Q10, Q12, Q14, Q20, Q21, Q22. Questions plus techniques : Q6 (parité des positions depuis la droite), Q8 (réduction des chiffres doublés), Q11 (réduction d'image), Q15–Q16 (cycles de rotation), Q18–Q19 (Dijkstra). Gestion du temps : environ 30–35 minutes par partie, en gardant du temps pour la partie V (SQL rapide) et la partie IV (tableau M+ à compléter soigneusement sur le DR).

## Partie I — Tests de code de sécurité sociale

Pour des entiers $a$ et $b$ avec $b > 0$, `a // b` et `a % b` donnent le quotient et le reste de la division euclidienne de $a$ par $b$. Le reste vérifie $0 \le a \bmod b < b$. `str(n)` convertit un entier naturel en chaîne de chiffres et `int(s)` convertit une chaîne de chiffres en entier. Un espace entre deux chiffres provoque une erreur dans `int("12 3")`. On concatène des chaînes avec `+`.

### Q1

> [!INDICATION]
> L'énoncé impose de parcourir la chaîne caractère par caractère en supprimant les caractères d'espacement, puis de convertir le résultat en entier.

> [!INDICATION]
> Construire une nouvelle chaîne vide, y accumuler chaque caractère qui n'est pas un espace, puis appliquer la conversion en entier.

#### Solution

```python
def num_secu(chaine):
    sans_espaces = ""
    for caractere in chaine:
        if caractere != " ":
            sans_espaces = sans_espaces + caractere
    return int(sans_espaces)
```

Vérification : `num_secu("2 91 01 75 018 002")` renvoie `2910175018002`.

> [!METHODE]
> `int` accepte les espaces en début et en fin de chaîne. Il faut supprimer ceux qui séparent les groupes de chiffres.

> [!PIEGE]
> Ne pas oublier de ne garder que les chiffres : parcourir la chaîne et tester chaque caractère, plutôt que de supposer un format figé.

### Q2

> [!INDICATION]
> Relire la définition de la clé dans l'énoncé : on calcule d'abord le reste de la division du numéro par 97, puis on retranche ce reste d'une certaine valeur.

> [!INDICATION]
> En Python, le reste de la division euclidienne s'obtient avec l'opérateur `%`.

#### Solution

```python
def clef(num):
    return 97 - (num % 97)
```

Vérification : $2910175018002 \bmod 97 = 29$, donc `clef(2910175018002)` renvoie $97 - 29 = 68$. Si le reste est nul, la clé vaut 97, ce qui est permis (clé entre 01 et 97).

> [!METHODE]
> Une clé de contrôle « modulo m » se calcule toujours par un reste de division euclidienne, obtenu avec `%`.

### Q3

> [!INDICATION]
> Le numéro complet s'obtient en ajoutant la clé (2 chiffres) à droite du numéro de 13 chiffres.

> [!INDICATION]
> Ajouter deux chiffres à droite d'un entier, c'est multiplier par 100 et ajouter. La clé se calcule avec la fonction de la question précédente.

#### Solution

```python
def num_secu_complet(num):
    return 100 * num + clef(num)
```

Vérification : `num_secu_complet(2910175018002)` renvoie $291017501800200 + 68 = 291017501800268$.

> [!METHODE]
> « Ajouter k chiffres à droite » = multiplier par $10^k$ et ajouter. Ici $k = 2$.

### Q4

> [!INDICATION]
> Un numéro complet de 15 chiffres se décompose en ses 13 premiers chiffres et ses 2 derniers : penser au quotient et au reste de la division par 100.

> [!INDICATION]
> Le test consiste à recalculer la clé à partir des 13 premiers chiffres et à la comparer aux 2 derniers.

#### Solution

```python
def test_num_secu(chaine):
    num = num_secu(chaine)       # entier de 15 chiffres
    nir = num // 100             # les 13 premiers chiffres
    cle_fournie = num % 100      # les 2 derniers chiffres
    return clef(nir) == cle_fournie
```

Vérification : `test_num_secu("2 91 01 75 018 002 68")` renvoie `True` (la clé recalculée de 2910175018002 vaut 68) et `test_num_secu("2 91 01 75 018 002 93")` renvoie `False`.

> [!METHODE]
> Pour extraire les derniers chiffres d'un entier : `num % 10**k` ; pour le reste à gauche : `num // 10**k`.

## Partie II — Test de numéro de carte de crédit (algorithme de Luhn)

Rappel de cours : l'algorithme de Luhn lit le numéro de droite à gauche. Le chiffre le plus à droite est de position 1 (« indice impair »), le suivant de position 2 (« indice pair »), et ainsi de suite en prenant un chiffre sur deux. Les chiffres d'indice pair sont doublés ; si le double dépasse 9, on le remplace par la somme de ses deux chiffres. Le numéro est valide si la somme de tous les chiffres obtenus est un multiple de 10. En Python : `L[::-1]` inverse une liste, `L[0::2]` et `L[1::2]` prennent un élément sur deux, et la somme des chiffres d'un entier à deux chiffres `v` s'obtient par `v // 10 + v % 10`.

### Q5

> [!INDICATION]
> Convertir l'entier en chaîne de chiffres, puis chaque caractère en entier.

> [!INDICATION]
> Une liste en compréhension sur `str(num)` fait les deux conversions d'un coup.

#### Solution

```python
def num_en_liste(num):
    return [int(c) for c in str(num)]
```

Vérification : `num_en_liste(4532015112830465)` renvoie `[4, 5, 3, 2, 0, 1, 5, 1, 1, 2, 8, 3, 0, 4, 6, 5]`.

> [!METHODE]
> `str` puis parcours des caractères est le moyen standard de décomposer un entier en liste de chiffres.

### Q6

> [!INDICATION]
> L'énoncé numérote les positions en partant de la droite : commencer par inverser la liste des chiffres.

> [!INDICATION]
> Sur la liste inversée, les positions 1, 3, 5, … (indice impair) sont les éléments d'indices 0, 2, 4, … et les positions 2, 4, 6, … sont les éléments d'indices 1, 3, 5, … : deux slicings avec un pas de 2.

> [!INDICATION]
> Dans le tuple, placer d'abord les chiffres de rang pair, puis les chiffres de rang impair.

#### Solution

```python
def tuple_pairs_impairs(num):
    chiffres = num_en_liste(num)[::-1]   # chiffre le plus à droite en premier
    impairs = chiffres[0::2]             # positions 1, 3, 5, ... depuis la droite
    pairs = chiffres[1::2]               # positions 2, 4, 6, ... depuis la droite
    return (pairs, impairs)
```

Vérification : `tuple_pairs_impairs(4532015112830465)` renvoie `([6, 0, 8, 1, 5, 0, 3, 4], [5, 4, 3, 2, 1, 1, 2, 5])`.

> [!PIEGE]
> En parcourant le numéro de droite à gauche, on place l'avant-dernier chiffre en tête de la liste des rangs pairs et le dernier en tête de celle des rangs impairs.

### Q7

> [!INDICATION]
> Réutiliser la fonction précédente et ranger ses deux listes dans un dictionnaire aux clés nommées `"pair"` et `"impair"`.

#### Solution

```python
def cree_dico(num):
    pairs, impairs = tuple_pairs_impairs(num)
    return {"pair": pairs, "impair": impairs}
```

Vérification : `cree_dico(4532015112830465)` renvoie `{"pair": [6, 0, 8, 1, 5, 0, 3, 4], "impair": [5, 4, 3, 2, 1, 1, 2, 5]}`.

> [!METHODE]
> Dès qu'une question réutilise le résultat d'une question précédente, appeler la fonction plutôt que de réécrire le traitement.

### Q8

> [!INDICATION]
> Parcourir la liste associée à la clé `"pair"`, doubler chaque élément, et si le double dépasse 9, le remplacer par la somme de ses deux chiffres.

> [!INDICATION]
> Pour un entier `v` à deux chiffres, la somme des chiffres est `v // 10 + v % 10`. Penser que le double d'un chiffre vaut au plus 18.

> [!INDICATION]
> Laisser la liste associée à `"impair"` inchangée et renvoyer le dictionnaire.

#### Solution

```python
def traitement_nb_pairs(dico):
    for k in range(len(dico["pair"])):
        valeur = 2 * dico["pair"][k]
        if valeur > 9:
            valeur = valeur // 10 + valeur % 10   # somme des deux chiffres
        dico["pair"][k] = valeur
    return dico
```

Vérification : sur `cree_dico(4532015112830465)`, la liste associée à `"pair"` devient `[3, 0, 7, 2, 1, 0, 6, 8]` ($12 \to 3$, $16 \to 7$, $10 \to 1$) et celle associée à `"impair"` est inchangée.

> [!METHODE]
> Si le double $v = 2c$ dépasse 9, il vérifie $10 \le v \le 18$. Son chiffre des dizaines vaut 1 et celui des unités vaut $v - 10$. Leur somme vaut donc $v - 9$, y compris pour $c = 5$, qui donne 10 puis 1.

### Q9

> [!INDICATION]
> Assembler les fonctions précédentes : dictionnaire, traitement des pairs, puis somme de toutes les valeurs des deux listes.

> [!INDICATION]
> Le numéro est valide si cette somme totale est un multiple de 10.

#### Solution

On utilise `traitement_nb_pairs`, nom donné en Q8 et sur le document réponse, malgré le singulier `traitement_nb_pair` en Q9.

```python
def test_num_carte_credit(num):
    dico = traitement_nb_pairs(cree_dico(num))
    total = 0
    for chiffre in dico["pair"] + dico["impair"]:
        total = total + chiffre
    return total % 10 == 0
```

Vérification pour `4532015112830465` avec les listes de la Q8. Les chiffres traités de rang pair ont pour somme 27 et les autres 23. Le total vaut 50, multiple de 10, donc la fonction renvoie `True`. Sur l'exemple à 4 chiffres de l'énoncé, 4762 donne $2 + 7 + 3 + 8 = 20$, multiple de 10 : valide également.

> [!METHODE]
> « Multiple de 10 » se teste par `total % 10 == 0`.

## Partie III — Tests de QR code

Rappel de cours : une matrice est représentée par une liste de listes, où `mat[i][j]` désigne l'élément de ligne $i$ et de colonne $j$. Piège classique : `[[0] * n] * n` crée $n$ lignes qui sont le même objet (alias) — il faut créer une liste distincte pour chaque ligne.

Le module `Gestion_QRCode` (annexe 1) fournit `img.size` (tuple `(largeur, hauteur)`) et `img.getpixel(x, y)` qui renvoie le triplet RVB `(r, v, b)` du pixel de coordonnées $(x, y)$ ($x$ = colonne, $y$ = ligne) : `(0, 0, 0)` pour noir, `(255, 255, 255)` pour blanc.

Un QR code version 1 est une matrice $21 \times 21$ de modules ; dans l'image, chaque module est un bloc de $20 \times 20$ pixels (420 = 21 × 20). Convention de l'énoncé : 1 = blanc, 0 = noir.

### Q10

> [!INDICATION]
> Construire une liste de $n$ listes de $n$ zéros.

> [!INDICATION]
> Créer une liste indépendante pour chaque ligne, par exemple avec une compréhension.

#### Solution

```python
def init(n):
    return [[0 for j in range(n)] for i in range(n)]
```

Vérification : `init(4)` renvoie `[[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]`.

> [!PIEGE]
> `[[0] * n] * n` répond au test d'affichage mais piège ensuite : `mat[0][0] = 1` modifierait aussi `mat[1][0]`, `mat[2][0]`, etc.

### Q11

> [!INDICATION]
> L'image fait 420×420 pixels et chaque module 20×20 pixels : il y a 21 modules par ligne et par colonne. Réduire l'image, c'est échantillonner un pixel par bloc de 20×20.

> [!INDICATION]
> Tous les pixels d'un bloc sont identiques : un seul `getpixel` par bloc suffit, par exemple au coin en haut à gauche du bloc. Le pixel du module (ligne $i$, colonne $j$) a pour coordonnées $(20j, 20i)$.

> [!INDICATION]
> Vérifier le type de chaque case demandé en Q11 en relisant la description de `getpixel` dans l'annexe 1.

#### Solution

```python
def charge_valeur(img):
    largeur, hauteur = img.size        # (420, 420)
    n = largeur // 20                  # 21 modules par ligne
    mat = []
    for i in range(n):
        ligne = []
        for j in range(n):
            ligne.append(img.getpixel(20 * j, 20 * i))
        mat.append(ligne)
    return mat
```

La matrice `mat1 = charge_valeur(img)` contient $21 \times 21$ triplets RVB. On fera la correspondance avec les valeurs binaires du motif lors du test en Q13.

> [!METHODE]
> Pour réduire une image d'un facteur $k$, échantillonner le pixel $(k \cdot j, k \cdot i)$ du bloc $(i, j)$ — valable parce que tous les pixels du bloc sont identiques.

> [!PIEGE]
> `getpixel(x, y)` prend d'abord la coordonnée horizontale $x$ (colonne), puis verticale $y$ (ligne) : ne pas confondre avec l'indexation `mat[i][j]`.

### Q12

> [!INDICATION]
> Le bloc de positionnement est un carré 7×7 : bord noir (0), couronne blanche (1), centre noir 3×3 (0) — c'est exactement la matrice donnée dans l'exemple de l'énoncé.

#### Solution

```python
def cree_bloc():
    return [[0, 0, 0, 0, 0, 0, 0],
            [0, 1, 1, 1, 1, 1, 0],
            [0, 1, 0, 0, 0, 1, 0],
            [0, 1, 0, 0, 0, 1, 0],
            [0, 1, 0, 0, 0, 1, 0],
            [0, 1, 1, 1, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0]]
```

Sous forme de matrice (1 = blanc, 0 = noir) :

$$
\begin{pmatrix}
0&0&0&0&0&0&0\\
0&1&1&1&1&1&0\\
0&1&0&0&0&1&0\\
0&1&0&0&0&1&0\\
0&1&0&0&0&1&0\\
0&1&1&1&1&1&0\\
0&0&0&0&0&0&0
\end{pmatrix}
$$

### Q13

> [!INDICATION]
> Extraire le bloc 7×7 de la matrice dont le coin en haut à gauche est le pixel de coordonnées $(x, y)$ et le comparer élément par élément avec `cree_bloc()`.

> [!INDICATION]
> Dans l'appel `test_bloc(x, y, mat)`, $x$ est l'indice de ligne et $y$ l'indice de colonne. Comment traduire un 0 ou un 1 du motif en triplet RVB pour le comparer à une case de `mat` ?

> [!INDICATION]
> Dès qu'un pixel diffère, renvoyer `False` ; sinon, après les 49 comparaisons, renvoyer `True`.

#### Solution

Pour le QR code noir et blanc du sujet, on associe à chaque bit du motif de Q12 son triplet RVB. Le test accepte ainsi la matrice de triplets `mat1 = charge_valeur(img)` et sa représentation binaire.

```python
def test_bloc(x, y, mat):
    bloc = cree_bloc()
    couleurs = [(0, 0, 0), (255, 255, 255)]
    for i in range(7):
        for j in range(7):
            pixel = mat[x + i][y + j]
            bit = bloc[i][j]
            if pixel != bit and pixel != couleurs[bit]:
                return False
    return True
```

Vérification sur la figure 1. `test_bloc(0, 0, mat1)` renvoie `True`. Pour `test_bloc(1, 3, mat1)`, le premier module examiné est blanc alors que le coin du motif est noir. Le test renvoie donc `False`.

> [!METHODE]
> Comparer deux matrices de même taille : double boucle et test d'égalité terme à terme, avec sortie anticipée dès la première différence.

### Q14

> [!INDICATION]
> Un QR code bien positionné a ses trois blocs aux trois coins (0, 0), (0, 14) et (14, 0) : il suffit de tester ces trois positions.

#### Solution

```python
def test_QRcode(mat):
    return test_bloc(0, 0, mat) and test_bloc(0, 14, mat) and test_bloc(14, 0, mat)
```

Vérification : `test_QRcode(mat1)` renvoie `True`.

> [!METHODE]
> `and` évalue de gauche à droite et s'arrête dès qu'un test est faux : les trois blocs ne sont testés que si nécessaire.

### Q15

> [!INDICATION]
> Suivre le déplacement des quatre lettres en gras sur la figure 5. À quelle colonne de la matrice tournée correspond la première ligne de la matrice initiale ?

> [!INDICATION]
> Appliquer plusieurs fois la même transformation aux indices de ligne et de colonne. Sauvegarder les valeurs nécessaires avant toute écriture.

#### Solution

Pour une matrice de côté $n$, un quart de tour horaire envoie la ligne $x$ sur la colonne $n-1-x$ et la colonne $y$ sur la ligne de même indice. En répétant cette transformation, on obtient le cycle de la figure 5.

$$
\begin{aligned}
(x,y) &\to (y,n-1-x) \\
      &\to (n-1-x,n-1-y) \\
      &\to (n-1-y,x) \\
      &\to (x,y).
\end{aligned}
$$

Pour $n=4$ et un départ en $(0,1)$, on retrouve $b \to h \to o \to i \to b$.

```python
def tourHoraire(x, y, mat):
    n = len(mat)
    haut_gauche = mat[x][y]
    haut_droit = mat[y][n - 1 - x]
    bas_droit = mat[n - 1 - x][n - 1 - y]
    bas_gauche = mat[n - 1 - y][x]
    mat[y][n - 1 - x] = haut_gauche
    mat[n - 1 - x][n - 1 - y] = haut_droit
    mat[n - 1 - y][x] = bas_droit
    mat[x][y] = bas_gauche
```

Sur une matrice 4×4, l'appel `tourHoraire(0, 0, mat)` échange ainsi les quatre coins : l'élément de (0, 0) part en (0, 3), celui de (0, 3) en (3, 3), celui de (3, 3) en (3, 0) et celui de (3, 0) en (0, 0).

> [!PIEGE]
> Écrire directement `mat[x][y] = mat[n-1-y][x]` ferait perdre la valeur initiale de `mat[x][y]`. Ici, les quatre valeurs sont mémorisées avant la première affectation.

### Q16

> [!INDICATION]
> Décomposer la rotation en cycles disjoints de quatre éléments autour du centre fixe. Appliquer `tourHoraire` une seule fois par cycle.

> [!INDICATION]
> Parcourir la matrice par carrés concentriques. Sur le bord supérieur de chaque carré, que se passe-t-il si l'on traite ses deux coins ?

#### Solution

À chaque rang `x`, on parcourt le bord supérieur du carré restant, de la colonne `x` à la colonne `n - 2 - x`. On exclut le coin droit, déjà atteint en faisant tourner le coin gauche. Les trois images de ce bord couvrent les trois autres côtés, chacun privé d'un coin, sans répétition. On traite ainsi chaque case une seule fois, sauf le centre qui reste fixe pour $n$ impair.

```python
def rotationHoraire(mat):
    n = len(mat)
    for x in range(n // 2):
        for y in range(x, n - 1 - x):
            tourHoraire(x, y, mat)
```

> [!METHODE]
> Pour tourner une matrice de 90° en place, penser « cycles de 4 éléments » plutôt que d'échanger ligne par ligne ; l'élément central d'une matrice de taille impaire reste en place.

### Q17

> [!INDICATION]
> Utiliser les deux fonctions précédentes : tourner la matrice par quarts de tour et tester à chaque fois si les trois blocs de positionnement sont présents.

> [!INDICATION]
> Quatre positions sont possibles : si le QR code n'est toujours pas bien positionné après trois rotations, une quatrième le ramène à sa position initiale — on peut donc s'arrêter.

#### Solution

```python
def QRcode_posi(mat):
    for k in range(4):
        if test_QRcode(mat):
            return
        rotationHoraire(mat)
```

> [!METHODE]
> « Faire tourner jusqu'à ce qu'une condition soit satisfaite, avec un nombre maximal d'essais » : une boucle `for` bornée, avec test de la condition en tête de boucle.

## Partie IV — Gestion réseau (algorithme de Dijkstra)

L'algorithme de Dijkstra, donné dans l'énoncé, maintient une distance provisoire $M[s]$ pour chaque sommet. Elle vaut initialement 0 pour A et $+\infty$ ailleurs. L'ensemble $P$ des sommets déjà traités est initialement vide.

À chaque étape, on ajoute à $P$ le sommet $s$ de plus petite distance hors de cet ensemble. Pour chaque voisin $u$ encore hors de $P$, on teste si $M[s]+\mathrm{poids}(s,u) < M[u]$. Si oui, on remplace $M[u]$ par cette somme et on pose `Parent[u] = s`.

Dans le tableau M+, la première colonne indique le sommet choisi, sa distance et, en indice, son prédécesseur. Les autres colonnes donnent les distances des sommets restant à traiter après la mise à jour.

### Q18

> [!INDICATION]
> Appliquer la boucle de Dijkstra étape par étape : à chaque ligne, choisir le sommet hors de P de plus petite distance courante et mettre à jour ses voisins.

> [!INDICATION]
> Deux éléments sont lus directement dans l'énoncé : B(2A) (B choisi avec la distance 2 et le prédécesseur A) et, sur la ligne de B, la valeur 3 choisie dans la colonne E à l'étape suivante.

> [!INDICATION]
> Comparer le coût des trajets passant par E aux valeurs déjà inscrites pour C et F. Que prévoit le test de mise à jour en cas d'égalité ?

#### Solution

Après le traitement de B, il reste C à distance 5 par B, E à distance 3 par D et F à distance 7 par B. La distance de E a été obtenue en passant par D, car $1+2=3$. La figure 6 ne comporte aucune arête entre B et E.

- On choisit E. Le trajet jusqu'à C par E coûte $3+2=5$, autant que par B. Comme seule une diminution stricte entraîne une mise à jour, B reste le prédécesseur de C. Pour F, la distance passe de 7 à $3+1=4$. E devient son prédécesseur.
- On choisit F. Passer par F pour aller à C coûterait $4+2=6$, donc C conserve la distance 5.
- On choisit enfin C. Tous les sommets sont alors traités.

Les trois lignes manquantes du tableau M+ figurent ci-dessous. Un tiret marque un sommet déjà traité. Les valeurs encadrées sont à entourer sur le document réponse pour désigner le prochain sommet.

$$
\begin{array}{c|cccccc}
\text{Étape} & A & B & C & D & E & F \\ \hline
E(3_D) & - & - & 5 & - & - & \boxed{4} \\
F(4_E) & - & - & \boxed{5} & - & - & - \\
C(5_B) & - & - & - & - & - & -
\end{array}
$$

> [!METHODE]
> Dijkstra se déroule toujours ainsi : le sommet choisi à chaque étape est celui de plus petite distance provisoire parmi ceux qui ne sont pas encore dans P ; on ne met à jour un voisin que si le détour par le sommet courant raccourcit son chemin.

### Q19

> [!INDICATION]
> Repérer la valeur entourée dans la colonne F, puis lire le début de la ligne suivante.

> [!INDICATION]
> Le chemin s'obtient en remontant la chaîne des prédécesseurs de F jusqu'à A, puis en inversant la liste obtenue.

#### Solution

La valeur 4 entourée dans la colonne F sur la ligne de E est la plus petite distance provisoire restante. Elle devient définitive quand F est choisi à l'étape suivante, car les poids sont positifs. On lit alors $F(4_E)$ dans la première colonne.

En remontant les prédécesseurs indiqués par $F(4_E)$, $E(3_D)$ et $D(1_A)$, on retrouve **le plus court chemin A → D → E → F**, de poids $\boxed{1+2+1=4}$.

> [!PIEGE]
> Ne pas confondre distance provisoire (qui peut encore diminuer) et distance définitive (celle de l'étape où le sommet est choisi) : c'est cette dernière qui est la longueur du plus court chemin.

## Partie V — Requêtes SQL

La clause `WHERE` filtre les lignes, `JOIN ... ON` relie deux tables et `DISTINCT` élimine les doublons. Les dates au format ISO `AAAA-MM-JJ` se comparent correctement par l'ordre lexicographique des chaînes. Dans la base Gestion_Entreprise, `ventes.num_client` référence `clients.id` et `ventes.ref_produit` référence `produits.id`.

### Q20

> [!INDICATION]
> Le champ `num_secu` contient des entiers de 15 chiffres. Chercher le plus petit de ces entiers commençant par 2.

> [!INDICATION]
> Pour la borne supérieure, considérer le premier entier à 15 chiffres commençant par 3. Faut-il l'inclure ?

#### Solution

Un numéro de sécurité sociale à 15 chiffres commence par 2 si et seulement s'il est compris entre $2 \times 10^{14}$ inclus et $3 \times 10^{14}$ exclu.

```sql
SELECT num_CB
FROM clients
WHERE num_secu >= 200_000_000_000_000
  AND num_secu < 300_000_000_000_000;
```

On écrit les bornes et les résultats avec le séparateur `_` demandé. La requête renvoie les numéros de carte sous forme d'entiers.

Sur l'annexe 2, les clients 1, 2 et 3 ont un numéro de sécurité sociale commençant par 2 :

```text
num_CB
6_767_342_589_219_928
2_324_563_490_665_454
9_889_454_573_204_522
```

> [!PIEGE]
> Le souligné sépare les milliers dans les constantes numériques du sujet. Si le moteur SQL ne reconnaît pas cette notation, retirer les `_` des deux bornes en conservant tous les zéros.

### Q21

> [!INDICATION]
> Croiser clients et ventes pour ne garder que les clients ayant au moins un achat, puis ôter les doublons.

> [!INDICATION]
> Un client ayant acheté plusieurs fois apparaît plusieurs fois dans la jointure : penser à `DISTINCT`.

#### Solution

```sql
SELECT DISTINCT clients.nom, clients.prenom
FROM clients
JOIN ventes ON ventes.num_client = clients.id;
```

Sur l'annexe 2, les clients ayant au moins une vente sont les clients 1, 2, 5, 6 et 7, soit cinq lignes : Eldyn Sophie, Gomez Maria, Mottreff Erwan, Settin Michel, Valérie Georges.

> [!METHODE]
> « Avoir effectué au moins un achat » se traduit par une jointure interne (JOIN) avec la table des ventes, pas par un filtre sur clients seul.

### Q22

> [!INDICATION]
> Trois tables sont nécessaires : clients (num_CB), ventes (dates) et produits (noms des produits) — deux jointures.

> [!INDICATION]
> Filtrer les dates entre le 1er juin 2020 et le 30 juillet 2020, bornes incluses ; les dates ISO se comparent comme du texte.

> [!INDICATION]
> Dans ventes, `ref_produit` pointe vers `produits.id` (et non vers la colonne `ref_produit` de la table produits).

#### Solution

```sql
SELECT clients.num_CB, produits.ref_produit, produits.nom_produit
FROM clients
JOIN ventes ON ventes.num_client = clients.id
JOIN produits ON produits.id = ventes.ref_produit
WHERE ventes.date >= '2020-06-01' AND ventes.date <= '2020-07-30';
```

Sur l'annexe 2, les ventes concernées sont 2020-06-17 (client 1, produit 3), 2020-06-21 (client 7, produit 3) et 2020-07-19 (client 5, produit 4) :

```text
num_CB            ref_produit  nom_produit
6767342589219928  453          Table ronde
8787564521392354  453          Table ronde
4745342178563217  756          Table ovale
```

> [!PIEGE]
> Ne pas écrire `JOIN produits ON produits.ref_produit = ventes.ref_produit` : l'énoncé dit que `ventes.ref_produit` est une clé étrangère vers la clé primaire `id` de produits.

> [!PIEGE]
> Les bornes s'écrivent entre apostrophes. Les comparaisons `>=` et `<=` incluent les deux dates demandées.

## Bilan

- **Clé de contrôle modulo 97** (Q1–Q4) : supprimer les espaces avant `int` ; clé $= 97 - (\mathrm{NIR} \bmod 97)$ ; test par comparaison avec les deux derniers chiffres. Extraire les $k$ derniers chiffres d'un entier avec `num % 10**k` et le reste à gauche avec `num // 10**k`.
- **Algorithme de Luhn** (Q5–Q9) : inverser la liste des chiffres (`[::-1]`), séparer positions paires/impaires par slicing (`[1::2]`, `[0::2]`), doubler les chiffres de rang pair et réduire tout double $> 9$ à la somme de ses chiffres (`v // 10 + v % 10`) ; validité = somme totale multiple de 10 (`total % 10 == 0`).
- **Matrices en listes de listes** (Q10–Q17) : initialiser par compréhension (`[[0]*n]*n` est un piège d'alias) ; `getpixel(x, y)` prend (colonne, ligne) ; réduire une image 420×420 en 21×21 en échantillonnant un pixel par bloc de 20×20 ; rotation de 90° = échange de cycles de 4 éléments parcourus exhaustivement ; orientation retrouvée en testant les blocs (0,0), (0,14), (14,0).
- **Dijkstra** (Q18–Q19) — On choisit à chaque étape le sommet de plus petite distance parmi ceux qui restent à traiter. On ne change la distance et le prédécesseur d'un voisin que si le chemin proposé est strictement plus court. En remontant les prédécesseurs depuis F, on retrouve le chemin A → D → E → F de poids 4.
- **SQL** (Q20–Q22) — Encadrer un entier de longueur connue pour tester son premier chiffre. Relier les tables par leurs clés étrangères (`ventes.ref_produit` référence `produits.id`), éliminer les doublons avec `DISTINCT` et comparer les dates ISO en incluant les deux bornes.

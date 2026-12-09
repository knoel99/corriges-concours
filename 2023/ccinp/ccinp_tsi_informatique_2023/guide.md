# CCINP TSI — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique de la filière TSI, durée 3 heures, calculatrices interdites. Cinq parties indépendantes, 22 questions au total, à rédiger directement sur le Document Réponse : des fonctions Python (parties I à IV) et des requêtes SQL (partie V). On peut utiliser les fonctions des questions précédentes même si on ne les a pas toutes implémentées : ne pas bloquer sur une question ratée.

- **Partie I (Q1–Q4)** : clé de contrôle du numéro de sécurité sociale (modulo 97) — manipulation de chaînes de caractères et conversions `str`/`int`.
- **Partie II (Q5–Q9)** : algorithme de Luhn pour les numéros de carte de crédit — listes, slicing, tuples, dictionnaires.
- **Partie III (Q10–Q17)** : QR code version 1, matrice $21 \times 21$ — listes de listes, bloc de positionnement 7×7, rotation de 90°.
- **Partie IV (Q18–Q19)** : algorithme de Dijkstra sur un graphe de serveurs, tableau M+ sur le Document Réponse.
- **Partie V (Q20–Q22)** : requêtes SQL sur la base Gestion_Entreprise (tables clients, produits, ventes de l'annexe 2).

Notions du programme mobilisées : division euclidienne (`//`, `%`), chaînes (`len`, concaténation, `replace`), listes en compréhension et slicing (`[::-1]`, `[0::2]`), tuples et dictionnaires, matrices en listes de listes, parcours de graphe pondéré (Dijkstra), bases de données relationnelles et SQL (jointures, `DISTINCT`, `LIKE`, `BETWEEN`, comparaison de dates textuelles, `printf`).

Questions abordables à ne pas laisser passer : Q1, Q2, Q5, Q10, Q12, Q14, Q20, Q21, Q22. Questions plus techniques : Q6 (parité des positions depuis la droite), Q8 (réduction des chiffres doublés), Q11 (réduction d'image), Q15–Q16 (cycles de rotation), Q18–Q19 (Dijkstra). Gestion du temps : environ 30–35 minutes par partie, en gardant du temps pour la partie V (SQL rapide) et la partie IV (tableau M+ à compléter soigneusement sur le DR).

## Partie I — Tests de code de sécurité sociale

Rappel de cours : en Python, `a // b` et `a % b` sont le quotient et le reste de la division euclidienne de `a` par `b` ($0 \le a \bmod b < b$). `str(n)` convertit un entier en chaîne de chiffres et `int(s)` convertit une chaîne de chiffres en entier — mais `int("12 3")` provoque une erreur si la chaîne contient un espace : c'est pourquoi il faut d'abord supprimer les espaces. On concatène des chaînes avec `+`.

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

Vérification : `num_secu("2 91 01 75 018 002")` renvoie `2910175018002`. On peut écrire plus directement `return int(chaine.replace(" ", ""))`.

> [!METHODE]
> Dès qu'une chaîne contient des séparateurs d'espacement, penser à les supprimer avant toute conversion `int(...)` : `int` refuse les espaces.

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
> Le tuple retourné est (liste des indices pairs, liste des indices impairs), dans cet ordre.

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
> L'ordre compte : les listes sont construites de la droite vers la gauche (le premier élément de chaque liste est le plus à droite du numéro), et le tuple est (pairs, impairs).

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
> La clé `"impair"` n'est pas modifiée ; la fonction retourne le dictionnaire.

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

Vérification : sur `cree_dico(4532015112830465)`, la clé `"pair"` devient `[3, 0, 7, 2, 1, 0, 6, 8]` ($12 \to 3$, $16 \to 7$, $10 \to 1$) et la clé `"impair"` est inchangée.

> [!METHODE]
> Comme $12 \le 2c \le 18$ pour un chiffre $c$ doublé, « somme des chiffres si $> 9$ » équivaut ici à retrancher 9 — mais la formule `v // 10 + v % 10` reste vraie en général.

### Q9

> [!INDICATION]
> Assembler les fonctions précédentes : dictionnaire, traitement des pairs, puis somme de toutes les valeurs des deux listes.

> [!INDICATION]
> Le numéro est valide si cette somme totale est un multiple de 10.

#### Solution

```python
def test_num_carte_credit(num):
    dico = traitement_nb_pairs(cree_dico(num))
    total = sum(dico["pair"]) + sum(dico["impair"])
    return total % 10 == 0
```

Vérification : pour `4532015112830465`, `sum([3, 0, 7, 2, 1, 0, 6, 8]) = 27` et `sum([5, 4, 3, 2, 1, 1, 2, 5]) = 23` ; le total vaut 50, multiple de 10 : la fonction renvoie `True`. Sur l'exemple à 4 chiffres de l'énoncé, 4762 donne $2 + 7 + 3 + 8 = 20$, multiple de 10 : valide également.

> [!METHODE]
> « Multiple de 10 » se teste par `total % 10 == 0`.

## Partie III — Tests de QR code

Rappel de cours : une matrice est représentée par une liste de listes, l'élément de ligne $i$ et de colonne $j$ s'accédant par `mat[i][j]`. Piège classique : `[[0] * n] * n` crée $n$ lignes qui sont le même objet (alias) — il faut une liste en compréhension par ligne. Le module `Gestion_QRCode` (annexe 1) fournit `img.size` (tuple `(largeur, hauteur)`) et `img.getpixel(x, y)` qui renvoie le triplet RVB `(r, v, b)` du pixel de coordonnées $(x, y)$ ($x$ = colonne, $y$ = ligne) : `(0, 0, 0)` pour noir, `(255, 255, 255)` pour blanc. Un QR code version 1 est une matrice $21 \times 21$ de modules ; dans l'image, chaque module est un bloc de $20 \times 20$ pixels (420 = 21 × 20). Convention de l'énoncé : 1 = blanc, 0 = noir.

### Q10

> [!INDICATION]
> Construire une liste de $n$ listes de $n$ zéros.

> [!INDICATION]
> Attention à l'alias : chaque ligne doit être une liste indépendante, créée par une compréhension.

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
> Convertir le triplet RVB en valeur binaire selon la convention de l'énoncé : 1 pour le blanc $(255, 255, 255)$, 0 pour le noir.

#### Solution

```python
def charge_valeur(img):
    largeur, hauteur = img.size        # (420, 420)
    n = largeur // 20                  # 21 modules par ligne
    mat = []
    for i in range(n):
        ligne = []
        for j in range(n):
            r, v, b = img.getpixel(20 * j, 20 * i)
            if (r, v, b) == (255, 255, 255):
                ligne.append(1)        # module blanc
            else:
                ligne.append(0)        # module noir
        mat.append(ligne)
    return mat
```

La matrice retournée est de dimension $21 \times 21$ ; c'est la matrice notée `mat1` dans les exemples des questions suivantes. (Si l'on conserve le triplet RVB plutôt que 0/1, il faut comparer les triplets à $(0,0,0)$ et $(255,255,255)$ dans `test_bloc`.)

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
> Dans l'appel `test_bloc(x, y, mat)`, $x$ est l'indice de ligne et $y$ l'indice de colonne : l'élément de coordonnées $(x, y)$ s'accède par `mat[x][y]`. C'est cohérent avec les positions (0, 0), (0, 14) et (14, 0) données dans l'énoncé.

> [!INDICATION]
> Dès qu'un pixel diffère, renvoyer `False` ; sinon, après les 49 comparaisons, renvoyer `True`.

#### Solution

```python
def test_bloc(x, y, mat):
    bloc = cree_bloc()
    for i in range(7):
        for j in range(7):
            if mat[x + i][y + j] != bloc[i][j]:
                return False
    return True
```

Vérification : `test_bloc(0, 0, mat1)` renvoie `True` ; `test_bloc(1, 3, mat1)` renvoie `False` (bloc décalé d'un pixel, donc différent du motif).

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
> Une rotation de 90° dans le sens horaire déplace chaque élément vers la droite du « carré » dont il fait partie : dans la figure 5, b part à la place de h, h à la place de o, o à la place de i, i à la place de b.

> [!INDICATION]
> Les quatre positions du cycle, pour une matrice $n \times n$ et un départ $(x, y)$, sont $(x, y)$, $(y, n-1-x)$, $(n-1-x, n-1-y)$ et $(n-1-y, x)$. Stocker les quatre valeurs dans des variables avant d'écrire, pour ne rien écraser.

#### Solution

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
> Écrire directement `mat[x][y] = mat[n-1-y][x]` sans variables intermédiaires écraserait une valeur encore utile : toujours sauvegarder les quatre valeurs avant d'affecter.

### Q16

> [!INDICATION]
> La rotation globale de la matrice se décompose en cycles de quatre éléments disjoint : appliquer `tourHoraire` à chacun d'eux.

> [!INDICATION]
> Les cycles sont engendrés par les couples $(x, y)$ avec $0 \le x < n//2$ et $x \le y < n-1-x$ ; chaque élément est alors déplacé exactement une fois.

#### Solution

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

Rappel de cours (algorithme de Dijkstra, donné dans l'énoncé) : on maintient une distance provisoire $M[s]$ pour chaque sommet, initialisée à 0 pour le départ $d$ (ici A) et à $+\infty$ ailleurs, et un ensemble $P$ des sommets déjà traités. Tant qu'il reste un sommet hors de $P$ : choisir le sommet $s$ hors de $P$ de plus petite distance $M[s]$, l'ajouter à $P$, puis pour chaque voisin $u$ de $s$ hors de $P$, si $M[u] > M[s] + \mathrm{poids}(s, u)$, poser $M[u] = M[s] + \mathrm{poids}(s,u)$ et `Parent[u] = s`. Le tableau M+ du Document Réponse matérialise ces étapes : une ligne par étape, une colonne par sommet, et dans la colonne du sommet choisi l'élément noté $s(\text{valeur}, \text{prédécesseur})$.

### Q18

> [!INDICATION]
> Appliquer la boucle de Dijkstra étape par étape : à chaque ligne, choisir le sommet hors de P de plus petite distance courante et mettre à jour ses voisins.

> [!INDICATION]
> Deux éléments sont lus directement dans l'énoncé : B(2A) (B choisi avec la distance 2 et le prédécesseur A) et, sur la ligne de B, la valeur 3 choisie dans la colonne E à l'étape suivante.

> [!INDICATION]
> Attention : le graphe (sommets, arêtes, poids) est la figure 6 du sujet, image non lisible dans la version texte de l'énoncé — seules les conséquences de B(2A) et de E(3B) sont déductibles du texte.

#### Solution

**Méthode de remplissage du tableau M+.** Initialisation : $M[A] = 0$, $M[s] = +\infty$ pour les autres sommets. À chaque étape : choisir le sommet $s$ hors de $P$ de plus petite distance $M[s]$, l'ajouter à $P$ (sa colonne porte l'élément $s(\text{valeur}, \text{prédécesseur})$), puis relaxer ses voisins $u$ hors de $P$ : si $M[u] > M[s] + \mathrm{poids}(s,u)$, alors $M[u] = M[s] + \mathrm{poids}(s,u)$ et `Parent[u] = s$. La ligne suivante reprend les distances courantes.

**Éléments déductibles du texte.** B(2A) : à l'étape où B est choisi, $M[B] = 2$ avec le prédécesseur A, donc $\mathrm{poids}(A, B) = 2$. Sur cette ligne, E est choisi ensuite avec la valeur 3 : $M[E] = 3$ avec le prédécesseur B, donc $\mathrm{poids}(B, E) = 3 - 2 = 1$. D'où le fragment :

| Étape | Sommet choisi | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| init | — | 0 | $+\infty$ | $+\infty$ | $+\infty$ | $+\infty$ | $+\infty$ |
| … | A | 0 | 2 (A) | … | … | … | … |
| … | B | | 2 (A) | … | … | 3 (B) | … |

**Limite.** Les trois lignes manquantes du tableau M+ dépendent des poids des arêtes de la figure 6, image non lisible dans la version texte de l'énoncé : elles ne peuvent pas être produites ici sans inventer de données.

> [!METHODE]
> Dijkstra se déroule toujours ainsi : le sommet choisi à chaque étape est celui de plus petite distance provisoire parmi ceux qui ne sont pas encore dans P ; on ne met à jour un voisin que si le détour par le sommet courant raccourcit son chemin.

### Q19

> [!INDICATION]
> La valeur du plus court chemin A → F se lit dans la colonne F, à la ligne de l'étape où F est choisi.

> [!INDICATION]
> Le chemin s'obtient en remontant la chaîne des prédécesseurs de F jusqu'à A, puis en inversant la liste obtenue.

#### Solution

**Méthode.** Une fois le tableau M+ complété, la distance du plus court chemin entre A et F est la valeur inscrite dans la colonne F sur la ligne où F est l'élément choisi (F(valeur, prédécesseur)). Le chemin est la suite des prédécesseurs : Parent[F], Parent[Parent[F]], … jusqu'à A, qu'on remet dans l'ordre A → … → F.

**Limite.** La valeur numérique et le chemin dépendent des poids de la figure 6, image non lisible dans la version texte de l'énoncé : ils ne sont pas déductibles du seul texte et ne sont pas donnés ici (aucune valeur n'est inventée).

> [!PIEGE]
> Ne pas confondre distance provisoire (qui peut encore diminuer) et distance définitive (celle de l'étape où le sommet est choisi) : c'est cette dernière qui est la longueur du plus court chemin.

## Partie V — Requêtes SQL

Rappel de cours : `SELECT ... FROM ... WHERE ...` filtre des lignes ; `JOIN t ON condition` croise deux tables ; `DISTINCT` élimine les doublons ; `LIKE '2%'` teste le début d'une chaîne (`%` = n'importe quelle suite, `_` = un seul caractère) ; `BETWEEN a AND b` est inclusif. Les dates au format ISO `AAAA-MM-JJ` se comparent correctement par l'ordre lexicographique des chaînes. En SQLite, `printf('%,d', n)` formate un entier avec des virgules comme séparateurs de milliers, et `REPLACE(texte, ancien, nouveau)` remplace un caractère. Dans la base Gestion_Entreprise : `ventes.num_client` → `clients.id`, `ventes.ref_produit` → `produits.id`.

### Q20

> [!INDICATION]
> Filtrer les clients dont le numéro de sécurité sociale commence par 2 : comparer la version textuelle du numéro avec un motif commençant par 2.

> [!INDICATION]
> Le numéro de carte doit être affiché avec « _ » comme séparateur de milliers : formater l'entier avec des séparateurs de milliers, puis remplacer le séparateur par « _ ».

#### Solution

```sql
SELECT REPLACE(printf('%,d', num_CB), ',', '_') AS num_CB
FROM clients
WHERE CAST(num_secu AS TEXT) LIKE '2%';
```

`CAST(num_secu AS TEXT)` convertit l'entier en chaîne pour le `LIKE` (on peut aussi écrire `WHERE num_secu BETWEEN 200000000000000 AND 299999999999999`). `printf('%,d', num_CB)` produit par exemple `6,767,342,589,219,928`, et `REPLACE(..., ',', '_')` donne `6_767_342_589_219_928`.

Sur l'annexe 2, les clients 1, 2 et 3 ont un numéro de sécurité sociale commençant par 2 :

| num_CB |
|---|
| 6_767_342_589_219_928 |
| 2_324_563_490_665_454 |
| 9_889_454_573_204_522 |

> [!PIEGE]
> `LIKE` s'applique à du texte : sur un INTEGER, penser au `CAST(... AS TEXT)` (ou utiliser `BETWEEN` sur les entiers).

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

| num_CB | ref_produit | nom_produit |
|---|---|---|
| 6767342589219928 | 453 | Table ronde |
| 8787564521392354 | 453 | Table ronde |
| 4745342178563217 | 756 | Table ovale |

> [!PIEGE]
> Ne pas écrire `JOIN produits ON produits.ref_produit = ventes.ref_produit` : l'énoncé dit que `ventes.ref_produit` est une clé étrangère vers la clé primaire `id` de produits.

> [!PIEGE]
> Les bornes d'un intervalle de dates au format ISO s'écrivent entre apostrophes et se comparent lexicographiquement ; avec `BETWEEN '2020-06-01' AND '2020-07-30'`, les deux bornes sont incluses.

## Bilan

- **Clé de contrôle modulo 97** (Q1–Q4) : supprimer les espaces avant `int` ; clé $= 97 - (\mathrm{NIR} \bmod 97)$ ; test par comparaison avec les deux derniers chiffres. Extraire les $k$ derniers chiffres d'un entier avec `% 10^k` et le reste à gauche avec `// 10^k`.
- **Algorithme de Luhn** (Q5–Q9) : inverser la liste des chiffres (`[::-1]`), séparer positions paires/impaires par slicing (`[1::2]`, `[0::2]`), doubler les pairs et réduire tout double $> 9$ à la somme de ses chiffres (`v // 10 + v % 10`) ; validité = somme totale multiple de 10 (`total % 10 == 0`).
- **Matrices en listes de listes** (Q10–Q17) : initialiser par compréhension (`[[0]*n]*n` est un piège d'alias) ; `getpixel(x, y)` prend (colonne, ligne) ; réduire une image 420×420 en 21×21 en échantillonnant un pixel par bloc de 20×20 ; rotation de 90° = échange de cycles de 4 éléments parcourus exhaustivement ; orientation retrouvée en testant les blocs (0,0), (0,14), (14,0).
- **Dijkstra** (Q18–Q19) : choisir à chaque étape le sommet hors de P de plus petite distance, relaxer ses voisins, mémoriser les prédécesseurs ; le plus court chemin se lit dans la colonne du but à l'étape où il est choisi, et se reconstruit en remontant les Parent. Ici, méthode et éléments déductibles du texte seulement (B(2A), E(3B), donc poids(A,B) = 2 et poids(B,E) = 1) : la figure 6 du graphe est une image illisible dans la version texte du sujet, les lignes complètes du tableau M+ et la valeur A→F n'ont pas été inventées.
- **SQL** (Q20–Q22) : `CAST(... AS TEXT) LIKE '2%'` ou `BETWEEN` pour filtrer sur le premier chiffre ; `printf('%,d', …)` + `REPLACE` pour les séparateurs de milliers ; jointures en chaîne pour croiser trois tables en faisant attention aux clés étrangères (`ventes.ref_produit` → `produits.id`) ; `DISTINCT` contre les doublons ; comparaison lexicographique des dates ISO avec bornes incluses.

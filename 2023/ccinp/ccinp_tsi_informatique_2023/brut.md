# CCINP TSI — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique de la filière TSI, durée 3 heures, calculatrices interdites. Le sujet comporte cinq parties indépendantes et 22 questions ; les réponses (fonctions Python et requêtes SQL) sont à écrire directement sur le Document Réponse. Les fonctions des questions précédentes peuvent être utilisées même si elles n'ont pas toutes été implémentées.

- **Partie I (Q1 à Q4)** : numéro de sécurité sociale — chaînes de caractères et clé de contrôle modulo 97.
- **Partie II (Q5 à Q9)** : validité d'un numéro de carte de crédit par l'algorithme de Luhn — listes, tuples, dictionnaires.
- **Partie III (Q10 à Q17)** : QR code version 1 (matrice $21 \times 21$) — listes de listes, bloc de positionnement, rotation de 90°.
- **Partie IV (Q18, Q19)** : plus courts chemins dans un graphe pondéré par l'algorithme de Dijkstra (tableau M+).
- **Partie V (Q20 à Q22)** : requêtes SQL sur la base Gestion_Entreprise (tables clients, produits, ventes).

Notions mobilisées : division euclidienne et conversions `str`/`int`, parcours de chaînes, listes en compréhension et slicing, tuples et dictionnaires, matrices en listes de listes, algorithme de Dijkstra, SQL (jointures, `DISTINCT`, filtres sur dates textuelles).

## Partie I — Tests de code de sécurité sociale

### Q1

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

### Q2

#### Solution

La clé est 97 retranché du reste de la division euclidienne du numéro de 13 chiffres par 97 :

```python
def clef(num):
    return 97 - (num % 97)
```

Vérification : $2910175018002 \bmod 97 = 29$, donc `clef(2910175018002)` renvoie $97 - 29 = 68$.

### Q3

#### Solution

Ajouter les deux chiffres de la clé à droite du numéro de 13 chiffres revient à multiplier par 100 et à ajouter la clé :

```python
def num_secu_complet(num):
    return 100 * num + clef(num)
```

Vérification : `num_secu_complet(2910175018002)` renvoie $291017501800200 + 68 = 291017501800268$.

### Q4

#### Solution

```python
def test_num_secu(chaine):
    num = num_secu(chaine)       # entier de 15 chiffres
    nir = num // 100             # les 13 premiers chiffres
    cle_fournie = num % 100      # les 2 derniers chiffres
    return clef(nir) == cle_fournie
```

Vérification : `test_num_secu("2 91 01 75 018 002 68")` renvoie `True` et `test_num_secu("2 91 01 75 018 002 93")` renvoie `False`.

## Partie II — Test de numéro de carte de crédit (algorithme de Luhn)

### Q5

#### Solution

```python
def num_en_liste(num):
    return [int(c) for c in str(num)]
```

Vérification : `num_en_liste(4532015112830465)` renvoie `[4, 5, 3, 2, 0, 1, 5, 1, 1, 2, 8, 3, 0, 4, 6, 5]`.

### Q6

#### Solution

Lu de droite à gauche, le chiffre le plus à droite est de position 1 (indice impair), le suivant de position 2 (indice pair), etc. On inverse donc la liste des chiffres et on extrait un élément sur deux :

```python
def tuple_pairs_impairs(num):
    chiffres = num_en_liste(num)[::-1]   # chiffre le plus à droite en premier
    impairs = chiffres[0::2]             # positions 1, 3, 5, ... depuis la droite
    pairs = chiffres[1::2]               # positions 2, 4, 6, ... depuis la droite
    return (pairs, impairs)
```

Vérification : `tuple_pairs_impairs(4532015112830465)` renvoie `([6, 0, 8, 1, 5, 0, 3, 4], [5, 4, 3, 2, 1, 1, 2, 5])`.

### Q7

#### Solution

```python
def cree_dico(num):
    pairs, impairs = tuple_pairs_impairs(num)
    return {"pair": pairs, "impair": impairs}
```

Vérification : `cree_dico(4532015112830465)` renvoie `{"pair": [6, 0, 8, 1, 5, 0, 3, 4], "impair": [5, 4, 3, 2, 1, 1, 2, 5]}`.

### Q8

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

Un chiffre doublé vaut au plus $2 \times 9 = 18$ : la « somme des deux chiffres » vaut aussi `valeur - 9` dès que `valeur > 9`. La clé `"impair"` n'est pas modifiée.

Vérification : sur `cree_dico(4532015112830465)`, la clé `"pair"` devient `[3, 0, 7, 2, 1, 0, 6, 8]` ($12 \to 3$, $16 \to 7$, $10 \to 1$).

### Q9

#### Solution

```python
def test_num_carte_credit(num):
    dico = traitement_nb_pairs(cree_dico(num))
    total = sum(dico["pair"]) + sum(dico["impair"])
    return total % 10 == 0
```

Vérification : pour `4532015112830465`, `sum([3, 0, 7, 2, 1, 0, 6, 8]) = 27` et `sum([5, 4, 3, 2, 1, 1, 2, 5]) = 23` ; le total vaut 50, multiple de 10, donc la fonction renvoie `True`.

## Partie III — Tests de QR code

### Q10

#### Solution

```python
def init(n):
    return [[0 for j in range(n)] for i in range(n)]
```

Il ne faut surtout pas écrire `[[0] * n] * n` : les $n$ lignes seraient alors le même objet (alias), et modifier une ligne modifierait toutes les autres.

Vérification : `init(4)` renvoie `[[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]`.

### Q11

#### Solution

Un module du QR code est un bloc de $20 \times 20$ pixels tous identiques : il suffit d'échantillonner un seul pixel par bloc, par exemple le pixel en haut à gauche du bloc, de coordonnées $(20j, 20i)$ pour le module de ligne $i$ et de colonne $j$. On applique la convention binaire de l'énoncé (1 = blanc, 0 = noir), ce que requièrent les exemples des Q13 et Q14 (`mat1` est comparée à des 0/1) :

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

La matrice retournée est de dimension $21 \times 21$. (Si l'on conserve le triplet RVB plutôt que 0/1, il faut alors comparer les triplets à $(0,0,0)$ et $(255,255,255)$ dans `test_bloc`.)

### Q12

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

### Q13

#### Solution

Convention de l'énoncé : dans `test_bloc(x, y, mat)`, le paramètre $x$ est l'indice de ligne et $y$ l'indice de colonne du pixel de départ (c'est pourquoi le bloc en haut à droite commence en $(0, 14)$ et celui en bas à gauche en $(14, 0)$). On compare le bloc $7 \times 7$ extrait de la matrice, pixel par pixel, avec celui de `cree_bloc()` :

```python
def test_bloc(x, y, mat):
    bloc = cree_bloc()
    for i in range(7):
        for j in range(7):
            if mat[x + i][y + j] != bloc[i][j]:
                return False
    return True
```

Vérification : `test_bloc(0, 0, mat1)` renvoie `True` ; `test_bloc(1, 3, mat1)` renvoie `False` (bloc décalé, donc différent du motif).

### Q14

#### Solution

Un QR code version 1 bien positionné a ses trois blocs de positionnement en haut à gauche, en haut à droite et en bas à gauche, c'est-à-dire aux positions de départ $(0,0)$, $(0,14)$ et $(14,0)$ :

```python
def test_QRcode(mat):
    return test_bloc(0, 0, mat) and test_bloc(0, 14, mat) and test_bloc(14, 0, mat)
```

### Q15

#### Solution

Une rotation de $90°$ dans le sens des aiguilles d'une montre déplace l'élément de coordonnées $(x, y)$ en $(y, n-1-x)$, celui de $(y, n-1-x)$ en $(n-1-x, n-1-y)$, celui de $(n-1-x, n-1-y)$ en $(n-1-y, x)$, et celui de $(n-1-y, x)$ en $(x, y)$ : c'est le cycle de quatre éléments (b, h, o, i) de la figure 5, parcouru dans l'ordre $b \to h \to o \to i \to b$. D'où la procédure, qui échange ces quatre éléments :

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

### Q16

#### Solution

La rotation globale se décompose en tous les cycles de quatre éléments ; il suffit d'appliquer `tourHoraire` à chacun d'eux, chaque élément de la matrice étant alors déplacé exactement une fois (l'élément central d'une matrice de taille impaire reste en place) :

```python
def rotationHoraire(mat):
    n = len(mat)
    for x in range(n // 2):
        for y in range(x, n - 1 - x):
            tourHoraire(x, y, mat)
```

### Q17

#### Solution

On fait tourner la matrice par quarts de tour jusqu'à retrouver les trois blocs de positionnement (trois rotations au plus suffisent, la quatrième ramenant à la position initiale) :

```python
def QRcode_posi(mat):
    for k in range(4):
        if test_QRcode(mat):
            return
        rotationHoraire(mat)
```

## Partie IV — Gestion réseau (algorithme de Dijkstra)

### Q18

#### Solution

**Méthode de remplissage du tableau M+.** Le tableau a une colonne par sommet et une ligne par étape de l'algorithme. Initialisation : $M[A] = 0$ et $M[s] = +\infty$ pour tout autre sommet. À chaque étape : on choisit le sommet $s$ hors de $P$ de plus petite distance $M[s]$, on l'ajoute à $P$ (sa colonne porte alors l'élément noté $s(\text{valeur}, \text{prédécesseur})$, par exemple B(2A)), puis, pour chaque voisin $u$ de $s$ hors de $P$, si $M[u] > M[s] + \mathrm{poids}(s, u)$, on met à jour $M[u] = M[s] + \mathrm{poids}(s,u)$ et `Parent[u] = s`. La ligne suivante reprend les distances courantes.

**Éléments déductibles du texte de l'énoncé.** L'élément B(2A) signifie qu'à l'étape où B est choisi, sa distance vaut 2 avec le prédécesseur A : l'arête (A, B) a donc pour poids 2. Sur la ligne de B(2A), c'est ensuite la colonne E qui est choisie avec la valeur 3 : on a $M[E] = 3$ avec le prédécesseur B, donc l'arête (B, E) a pour poids $3 - 2 = 1$. On obtient ainsi le fragment suivant (les « … » sont des poids inconnus) :

| Étape | Sommet choisi | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| init | — | 0 | $+\infty$ | $+\infty$ | $+\infty$ | $+\infty$ | $+\infty$ |
| … | A | 0 | 2 (A) | … | … | … | … |
| … | B | | 2 (A) | … | … | 3 (B) | … |

**Limite.** Le graphe complet (sommets, arêtes et poids) est donné par la figure 6 du sujet, image non lisible dans la version texte de l'énoncé : les trois lignes manquantes du tableau M+ sur le Document Réponse dépendent de ces poids et ne peuvent pas être produites ici sans inventer de données.

### Q19

#### Solution

**Méthode.** Une fois le tableau M+ complété, la valeur du plus court chemin entre A et F se lit dans la colonne F, sur la ligne de l'étape où F est choisi (élément F(valeur, prédécesseur)). Le chemin lui-même s'obtient en remontant la chaîne des prédécesseurs de F jusqu'à A (Parent[F], puis Parent[Parent[F]], etc.), puis en remettant la liste dans l'ordre A → … → F.

**Limite.** La valeur numérique de ce plus court chemin et le chemin A → F dépendent des poids des arêtes de la figure 6, image non lisible dans la version texte de l'énoncé ; ils ne sont pas déductibles du seul texte et ne sont pas donnés ici (aucune valeur n'est inventée).

## Partie V — Requêtes SQL

Base Gestion_Entreprise (dialecte SQLite), tables clients, produits et ventes (annexe 2). On rappelle que `ventes.ref_produit` pointe vers la clé primaire `id` de la table produits, et `ventes.num_client` vers `id` de clients.

### Q20

#### Solution

`printf('%,d', ...)` insère des virgules comme séparateurs de milliers ; `REPLACE` les remplace par des underscores. La condition `LIKE '2%'` teste le premier chiffre du numéro de sécurité sociale (on peut aussi écrire `WHERE num_secu BETWEEN 200000000000000 AND 299999999999999`) :

```sql
SELECT REPLACE(printf('%,d', num_CB), ',', '_') AS num_CB
FROM clients
WHERE CAST(num_secu AS TEXT) LIKE '2%';
```

Sur les données de l'annexe 2, les clients dont le numéro de sécurité sociale commence par 2 sont les clients 1, 2 et 3, d'où le résultat :

| num_CB |
|---|
| 6_767_342_589_219_928 |
| 2_324_563_490_665_454 |
| 9_889_454_573_204_522 |

### Q21

#### Solution

```sql
SELECT DISTINCT clients.nom, clients.prenom
FROM clients
JOIN ventes ON ventes.num_client = clients.id;
```

`DISTINCT` élimine les doublons : un client ayant effectué plusieurs achats n'apparaît qu'une fois. Sur l'annexe 2, les clients ayant au moins une vente sont les clients 1, 2, 5, 6 et 7, soit cinq lignes : Eldyn Sophie, Gomez Maria, Mottreff Erwan, Settin Michel, Valérie Georges.

### Q22

#### Solution

Les dates étant au format ISO `AAAA-MM-JJ` (10 caractères), la comparaison lexicographique des chaînes équivaut à la comparaison chronologique ; les bornes sont incluses :

```sql
SELECT clients.num_CB, produits.ref_produit, produits.nom_produit
FROM clients
JOIN ventes ON ventes.num_client = clients.id
JOIN produits ON produits.id = ventes.ref_produit
WHERE ventes.date >= '2020-06-01' AND ventes.date <= '2020-07-30';
```

Sur l'annexe 2, les ventes entre le 1er juin 2020 et le 30 juillet 2020 sont 2020-06-17 (client 1, produit 3), 2020-06-21 (client 7, produit 3) et 2020-07-19 (client 5, produit 4) :

| num_CB | ref_produit | nom_produit |
|---|---|---|
| 6767342589219928 | 453 | Table ronde |
| 8787564521392354 | 453 | Table ronde |
| 4745342178563217 | 756 | Table ovale |

## Bilan

- **Clé de contrôle d'un numéro de sécurité sociale** : clé $= 97 - (\mathrm{NIR} \bmod 97)$ ; le test compare la clé recalculée aux deux derniers chiffres du numéro complet (Q2–Q4). Toujours supprimer les espaces avant `int(...)` (Q1).
- **Algorithme de Luhn** : lire le numéro de droite à gauche, séparer les chiffres selon la parité de leur position, doubler ceux d'indice pair et réduire tout résultat supérieur à 9 à la somme de ses chiffres ; le numéro est valide si la somme totale est un multiple de 10 (Q5–Q9).
- **Matrices en listes de listes** : initialisation propre par listes en compréhension (jamais `[[0]*n]*n`, à cause de l'alias), accès par `mat[i][j]`, réduction d'une image 420×420 en 21×21 par échantillonnage d'un pixel par bloc de 20×20 (Q10, Q11).
- **Rotation de 90°** : décomposition en cycles de quatre éléments, échangés par `tourHoraire`, parcourus exhaustivement par `rotationHoraire` ; repérage de l'orientation correcte par les trois blocs de positionnement (Q12–Q17).
- **Dijkstra** : à chaque étape, choisir le sommet hors de P de plus petite distance et relaxer ses voisins (M[u] = min(M[u], M[s] + poids(s,u)), Parent[u] = s) ; le plus court chemin se lit en remontant les prédécesseurs (Q18, Q19 — méthode donnée, la figure 6 du graphe étant illisible dans la version texte du sujet).
- **SQL** : jointures pour croiser clients, ventes et produits, `DISTINCT` contre les doublons, comparaison lexicographique des dates ISO avec bornes incluses, `printf('%,d', …)` + `REPLACE` pour les séparateurs de milliers (Q20–Q22).

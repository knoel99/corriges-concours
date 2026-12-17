# CCINP TSI — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5d551094a83ac92d8e8c096e1b6341e4f70bf9d2#diff-da18c80dbb6f6149248292a325a1dc5450c53cce1d350a3f884282d150a1d933) |

## Présentation du sujet

Épreuve d'informatique de la filière TSI, durée 3 heures, calculatrices interdites. Le sujet comporte cinq parties indépendantes et 22 questions ; les réponses (fonctions Python, tableau de Dijkstra, chemin et requêtes SQL) sont à écrire directement sur le Document Réponse. Les fonctions des questions précédentes peuvent être utilisées même si elles n'ont pas toutes été implémentées.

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

Vérification : `num_secu("2 91 01 75 018 002")` renvoie `2910175018002`.

### Q2

#### Solution

Pour obtenir la clé, on retranche de 97 le reste de la division euclidienne du numéro à 13 chiffres par 97.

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

Vérification : sur `cree_dico(4532015112830465)`, la liste associée à `"pair"` devient `[3, 0, 7, 2, 1, 0, 6, 8]` ($12 \to 3$, $16 \to 7$, $10 \to 1$).

### Q9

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

Vérification pour `4532015112830465` avec les listes de la Q8. Les chiffres traités de rang pair ont pour somme 27 et les autres 23. Le total vaut 50, multiple de 10, donc la fonction renvoie `True`.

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

Un module du QR code est un bloc de $20 \times 20$ pixels tous identiques : il suffit d'échantillonner un seul pixel par bloc, par exemple le pixel en haut à gauche du bloc, de coordonnées $(20j, 20i)$ pour le module de ligne $i$ et de colonne $j$.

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

La matrice retournée contient $21 \times 21$ triplets RVB.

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

Convention de l'énoncé : dans `test_bloc(x, y, mat)`, le paramètre $x$ est l'indice de ligne et $y$ l'indice de colonne du pixel de départ (c'est pourquoi le bloc en haut à droite commence en $(0, 14)$ et celui en bas à gauche en $(14, 0)$).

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

### Q14

#### Solution

Un QR code version 1 bien positionné a ses trois blocs de positionnement en haut à gauche, en haut à droite et en bas à gauche, c'est-à-dire aux positions de départ $(0,0)$, $(0,14)$ et $(14,0)$ :

```python
def test_QRcode(mat):
    return test_bloc(0, 0, mat) and test_bloc(0, 14, mat) and test_bloc(14, 0, mat)
```

### Q15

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

### Q16

#### Solution

À chaque rang `x`, on parcourt le bord supérieur du carré restant, de la colonne `x` à la colonne `n - 2 - x`. On exclut le coin droit, déjà atteint en faisant tourner le coin gauche. Les trois images de ce bord couvrent les trois autres côtés, chacun privé d'un coin, sans répétition. On traite ainsi chaque case une seule fois, sauf le centre qui reste fixe pour $n$ impair.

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

### Q19

#### Solution

La valeur 4 entourée dans la colonne F sur la ligne de E est la plus petite distance provisoire restante. Elle devient définitive quand F est choisi à l'étape suivante, car les poids sont positifs. On lit alors $F(4_E)$ dans la première colonne.

En remontant les prédécesseurs indiqués par $F(4_E)$, $E(3_D)$ et $D(1_A)$, on retrouve **le plus court chemin A → D → E → F**, de poids $\boxed{1+2+1=4}$.

## Partie V — Requêtes SQL

Base Gestion_Entreprise, tables clients, produits et ventes (annexe 2). On rappelle que `ventes.ref_produit` pointe vers la clé primaire `id` de la table produits, et `ventes.num_client` vers `id` de clients.

### Q20

#### Solution

Un numéro de sécurité sociale à 15 chiffres commence par 2 si et seulement s'il est compris entre $2 \times 10^{14}$ inclus et $3 \times 10^{14}$ exclu.

```sql
SELECT num_CB
FROM clients
WHERE num_secu >= 200_000_000_000_000
  AND num_secu < 300_000_000_000_000;
```

On écrit les bornes et les résultats avec le séparateur `_` demandé. La requête renvoie les numéros de carte sous forme d'entiers. Sur l'annexe 2, les clients concernés sont les clients 1, 2 et 3.

```text
num_CB
6_767_342_589_219_928
2_324_563_490_665_454
9_889_454_573_204_522
```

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

```text
num_CB            ref_produit  nom_produit
6767342589219928  453          Table ronde
8787564521392354  453          Table ronde
4745342178563217  756          Table ovale
```

## Bilan

- **Clé de contrôle d'un numéro de sécurité sociale** : clé $= 97 - (\mathrm{NIR} \bmod 97)$ ; le test compare la clé recalculée aux deux derniers chiffres du numéro complet (Q2–Q4). Toujours supprimer les espaces avant `int(...)` (Q1).
- **Algorithme de Luhn** : lire le numéro de droite à gauche, séparer les chiffres selon la parité de leur position, doubler ceux d'indice pair et réduire tout résultat supérieur à 9 à la somme de ses chiffres ; le numéro est valide si la somme totale est un multiple de 10 (Q5–Q9).
- **Matrices en listes de listes** : initialisation propre par listes en compréhension (jamais `[[0]*n]*n`, à cause de l'alias), accès par `mat[i][j]`, réduction d'une image 420×420 en 21×21 par échantillonnage d'un pixel par bloc de 20×20 (Q10, Q11).
- **Rotation de 90°** : décomposition en cycles de quatre éléments, échangés par `tourHoraire`, parcourus exhaustivement par `rotationHoraire` ; repérage de l'orientation correcte par les trois blocs de positionnement (Q12–Q17).
- **Dijkstra** (Q18, Q19) — On choisit à chaque étape le sommet de plus petite distance parmi ceux qui restent à traiter. On ne change la distance et le prédécesseur d'un voisin que si le chemin proposé est strictement plus court. En remontant les prédécesseurs depuis F, on retrouve le chemin A → D → E → F de poids 4.
- **SQL** (Q20–Q22) — Encadrer un entier de longueur connue pour tester son premier chiffre. Relier les tables par leurs clés étrangères (`ventes.ref_produit` référence `produits.id`), éliminer les doublons avec `DISTINCT` et comparer les dates ISO en incluant les deux bornes.

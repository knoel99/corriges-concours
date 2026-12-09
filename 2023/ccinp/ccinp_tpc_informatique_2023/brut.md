# CCINP TPC — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière TPC, session 2023 (TPC5IN, durée 3 h, calculatrices interdites). On répond directement sur le Document Réponse, en complétant des programmes en langage Python et en écrivant des requêtes SQL ; les fonctions des questions précédentes peuvent être utilisées même si elles n'ont pas toutes été implémentées.

Le sujet comporte **cinq parties indépendantes** et **22 questions** :

- **Partie I — Tests de code de sécurité sociale (Q1 à Q4)** : le numéro de sécurité sociale est un NIR à 13 chiffres suivi d'une clé de contrôle à 2 chiffres ; la clé vaut 97 moins le reste de la division euclidienne du NIR par 97. Manipulations chaîne/entier (`str`, `int`, suppression des espaces) ;
- **Partie II — Test de numéro de carte de crédit (Q5 à Q9)** : algorithme de Luhn (modulo 10) sur un entier de 16 chiffres — listes des chiffres d'indices pairs/impairs comptés depuis la droite, doublement des chiffres pairs, somme des chiffres si le double dépasse 9, test de divisibilité par 10 de la somme totale ;
- **Partie III — Tests de QR code (Q10 à Q17)** : un QR code version 1 est une matrice 21×21 (l'image fait 420×420 pixels, un module vaut 20×20 pixels) ; lecture de l'image par blocs, test des trois blocs de positionnement 7×7, rotation de 90° en place par cycles de 4 éléments ;
- **Partie IV — Gestion réseau (Q18–Q19)** : algorithme de Dijkstra sur le graphe pondéré des serveurs (figure 6), exécuté pas à pas dans le tableau M+ du Document Réponse ; plus court chemin de A à F ;
- **Partie V — Requêtes SQL (Q20 à Q22)** : base `Gestion_Entreprise` à trois tables (`clients`, `produits`, `ventes`, annexe 2) — filtre sur le premier chiffre du numéro de sécurité sociale avec séparateur de milliers, acheteurs sans doublon, produits vendus sur une période avec jointures.

**Limite de la source** : la figure 6 (graphe des serveurs et poids des arêtes) et le tableau M+ du Document Réponse sont des images sans texte extrait. Pour Q18–Q19, la méthode est donnée et seules les valeurs déductibles du texte de l'énoncé sont indiquées ; la limite est signalée dans la revue.

## Partie I — Tests de code de sécurité sociale

### Q1
#### Solution
```python
def num_secu(s):
    ch = ""
    for c in s:
        if c != " ":
            ch = ch + c
    return int(ch)
```
La fonction parcourt la chaîne en supprimant les caractères d'espacement, puis la convertit en entier (annexe 3 : `int` provoque une erreur si la chaîne contient un espace, d'où la suppression préalable). On peut aussi écrire directement `int(s.replace(" ", ""))`.

Vérification : `num_secu("2 91 01 75 018 002")` renvoie `2910175018002`.

### Q2
#### Solution
```python
def clef(n):
    return 97 - (n % 97)
```
Le reste de la division euclidienne de `n` par 97 s'obtient avec l'opérateur `%` ; la clé est le résultat retranché de 97 :

$$\boxed{\mathrm{clef}(n) = 97 - (n \bmod 97)}$$

Vérification : $2910175018002 \bmod 97 = 29$, donc $\mathrm{clef}(2910175018002) = 97 - 29 = 68$.

### Q3
#### Solution
```python
def num_secu_complet(n):
    return n * 100 + clef(n)
```
Le numéro complet s'obtient en ajoutant la clé (2 chiffres) à droite du NIR à 13 chiffres, c'est-à-dire en calculant $100n + \mathrm{clef}(n)$ :

$$\boxed{\mathrm{num\_secu\_complet}(n) = 100\,n + \mathrm{clef}(n)}$$

Vérification : $100 \times 2910175018002 + 68 = 291017501800268$.

### Q4
#### Solution
```python
def test_num_secu(s):
    ch = s.replace(" ", "")
    n = int(ch[:13])
    cle = int(ch[13:])
    return clef(n) == cle
```
Sans les espaces, la chaîne fait 15 chiffres : les 13 premiers forment le NIR, les 2 derniers la clé. Le numéro est correct si la clé lue est égale à la clé calculée par `clef`.

Vérifications : `test_num_secu("2 91 01 75 018 002 68")` renvoie `True` ; `test_num_secu("2 91 01 75 018 002 93")` renvoie `False`.

## Partie II — Test de numéro de carte de crédit

### Q5
#### Solution
```python
def num_en_liste(n):
    return [int(c) for c in str(n)]
```
`str(n)` donne la chaîne des chiffres du nombre, du chiffre le plus significatif au moins significatif ; la compréhension en fait la liste des chiffres (conversion en $O(\log n)$).

Vérification : `num_en_liste(4532015112830465)` renvoie `[4, 5, 3, 2, 0, 1, 5, 1, 1, 2, 8, 3, 0, 4, 6, 5]`.

### Q6
#### Solution
```python
def tuple_pairs_impairs(n):
    L = num_en_liste(n)
    L.reverse()
    impairs = L[0::2]
    pairs = L[1::2]
    return (pairs, impairs)
```
Après `reverse`, `L[0]` est le chiffre le plus à droite, qui est le premier chiffre « d'indice impair » : les tranches `L[0::2]` et `L[1::2]` donnent respectivement les chiffres d'indices impairs et pairs comptés depuis la droite. La fonction retourne le tuple (pairs, impairs).

Vérification : pour 4532015112830465, la liste inversée est `[5, 6, 4, 0, 3, 8, 2, 1, 1, 5, 1, 0, 2, 3, 5, 4]`, d'où le tuple `([6, 0, 8, 1, 5, 0, 3, 4], [5, 4, 3, 2, 1, 1, 2, 5])`.

### Q7
#### Solution
```python
def cree_dico(n):
    pairs, impairs = tuple_pairs_impairs(n)
    return {"pair": pairs, "impair": impairs}
```
Vérification : `cree_dico(4532015112830465)` renvoie `{'pair': [6, 0, 8, 1, 5, 0, 3, 4], 'impair': [5, 4, 3, 2, 1, 1, 2, 5]}`.

### Q8
#### Solution
```python
def traitement_nb_pairs(d):
    nouveaux = []
    for c in d["pair"]:
        v = 2 * c
        if v > 9:
            v = v // 10 + v % 10
        nouveaux.append(v)
    return {"pair": nouveaux, "impair": d["impair"]}
```
Chaque chiffre de la liste associée à la clé `'pair'` est doublé ; comme $2c \le 18$, si le double dépasse 9, la somme de ses deux chiffres vaut `v // 10 + v % 10` (12 → 3, 16 → 7, 10 → 1). La partie `'impair'` n'est pas modifiée.

Vérification : `{'pair': [6, 0, 8, 1, 5, 0, 3, 4], 'impair': [5, 4, 3, 2, 1, 1, 2, 5]}` devient `{'pair': [3, 0, 7, 2, 1, 0, 6, 8], 'impair': [5, 4, 3, 2, 1, 1, 2, 5]}`.

### Q9
#### Solution
```python
def test_num_carte_credit(n):
    d = traitement_nb_pairs(cree_dico(n))
    total = sum(d["pair"]) + sum(d["impair"])
    return total % 10 == 0
```
On applique l'algorithme de Luhn en chaînant `cree_dico` et `traitement_nb_pairs` (comme l'exige l'énoncé), puis on teste si la somme totale des chiffres des deux listes est un multiple de 10.

Vérifications : pour 4532015112830465, `sum(d["pair"]) = 27` et `sum(d["impair"]) = 23`, le total vaut 50, donc `True` ; pour 4762, impairs `[2, 7]`, pairs `[6, 4]` réduits en `[3, 8]`, total 20, donc `True`.

## Partie III — Tests de QR code

### Q10
#### Solution
```python
def init(n):
    return [[0] * n for _ in range(n)]
```
La compréhension crée $n$ lignes distinctes, chacune de $n$ zéros : la matrice est bien de dimension $n \times n$. Vérification : `init(4)` renvoie `[[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]`. (Ne pas écrire `[[0] * n] * n` : toutes les lignes seraient alors le même objet, et modifier l'une modifierait toutes les autres.)

### Q11
#### Solution
```python
def charge_valeur(img):
    largeur, hauteur = img.size
    mat = []
    for y in range(0, hauteur, 20):
        ligne = []
        for x in range(0, largeur, 20):
            ligne.append(img.getpixel(x, y))
        mat.append(ligne)
    return mat
```
L'image du QR code fait 420×420 pixels et chaque module est un bloc uniforme de 20×20 pixels : on lit un seul pixel par bloc, par exemple le pixel le plus haut et à gauche du bloc, de coordonnées `(x, y)` avec `x` et `y` parcourus de 0 à 400 par pas de 20 (`getpixel(x, y)` : `x` = colonne, `y` = ligne). On obtient une liste de 21 listes de 21 triplets (r, v, b) : `(0, 0, 0)` pour un pixel noir, `(255, 255, 255)` pour un pixel blanc.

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
Le bloc de positionnement est un carré 7×7 : bord extérieur noir (0), anneau blanc (1), centre 3×3 noir (0), avec la convention 1 = blanc et 0 = noir. La valeur retournée est exactement celle de l'exemple de l'énoncé.

### Q13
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
`x` et `y` sont les coordonnées (ligne, colonne) du pixel le plus haut et à gauche du bloc à tester ; on compare pixel par pixel les 49 éléments du sous-bloc 7×7 au bloc de référence `cree_bloc()`. Vérifications : `test_bloc(0, 0, mat1)` renvoie `True` ; `test_bloc(1, 3, mat1)` renvoie `False`. (Si `mat` provient de `charge_valeur`, ses éléments sont des triplets RVB : les convertir d'abord en 0/1, par exemple `(0, 0, 0)` → 0 et `(255, 255, 255)` → 1.)

### Q14
#### Solution
```python
def test_QRcode(mat):
    return test_bloc(0, 0, mat) and test_bloc(0, 14, mat) and test_bloc(14, 0, mat)
```
Un QR code est bien positionné lorsque ses trois blocs de positionnement sont présents en haut à gauche (0, 0), en haut à droite (0, 14) et en bas à gauche (14, 0), comme sur la figure 1.

### Q15
#### Solution
```python
def tourHoraire(x, y, mat):
    n = len(mat)
    b = mat[x][y]
    h = mat[y][n - 1 - x]
    o = mat[n - 1 - x][n - 1 - y]
    i = mat[n - 1 - y][x]
    mat[x][y] = i
    mat[y][n - 1 - x] = b
    mat[n - 1 - x][n - 1 - y] = h
    mat[n - 1 - y][x] = o
```
Une rotation de 90° dans le sens des aiguilles d'une montre envoie l'élément de coordonnées $(x, y)$ en $(y, n-1-x)$, puis en $(n-1-x, n-1-y)$, puis en $(n-1-y, x)$, puis retour en $(x, y)$. Les quatre éléments de ce cycle sont donc permutés circulairement : b prend la place de h, h celle de o, o celle de i, i celle de b (figure 5, avec par exemple `tourHoraire(0, 1, mat1)` sur une matrice 4×4). La procédure modifie la matrice en place et ne retourne rien (`None`).

### Q16
#### Solution
```python
def rotationHoraire(mat):
    n = len(mat)
    for x in range(n // 2):
        for y in range(x, n - 1 - x):
            tourHoraire(x, y, mat)
```
Chaque élément de la matrice appartient à un unique cycle de 4 éléments sous la rotation de 90°. En parcourant les couples $(x, y)$ avec $x \in [0, \lfloor n/2 \rfloor[$ et $y \in [x, n-1-x[$, on applique `tourHoraire` à chaque cycle exactement une fois : toute la matrice est tournée de 90°. Pour $n = 21$, l'élément central (10, 10) reste fixe et les 440 autres éléments sont permutés par cycles de 4.

### Q17
#### Solution
```python
def QRcode_posi(mat):
    for k in range(4):
        if test_QRcode(mat):
            return
        rotationHoraire(mat)
```
Lors de la lecture, un QR code peut se trouver dans l'une des quatre positions de la figure 4 : on teste la position courante avec `test_QRcode`, et si elle est fausse on tourne de 90° avec `rotationHoraire`, au plus trois fois (quatre positions au total).

## Partie IV — Gestion réseau

### Q18
#### Solution
Règle de construction d'une ligne de M+ : à chaque étape, on choisit hors de P le sommet $s$ de plus petite distance courante $M[s]$, on le marque sous la forme $s(M[s], \mathrm{Parent}[s])$, puis pour chaque voisin $u$ hors de P on met à jour $M[u]$ et $\mathrm{Parent}[u]$ si $M[u] > M[s] + \mathrm{poids}(s, u)$.

Les seules valeurs déductibles du texte de l'énoncé sont : l'élément $B(2A)$, c'est-à-dire $M[B] = 2$ avec $\mathrm{Parent}[B] = A$ (l'arête A–B porte donc le poids 2), et, sur la ligne de B, c'est la colonne E qui est choisie à l'étape suivante avec la valeur 3. Les trois lignes manquantes de M+ se lisent sur le graphe de la figure 6 et sur le tableau du Document Réponse, qui sont des images sans texte extrait : elles ne sont pas déductibles de `sujet.txt` seul et ne sont pas inventées ici.

Pour exécuter l'algorithme pas à pas (les poids étant lus sur la figure 6) :

```python
def dijkstra(n, poids, d):
    # poids : dictionnaire {(s, u): poids de l'arête (s, u)}, lu sur la figure 6
    M = [float("inf")] * n
    Parent = [-1] * n
    P = [False] * n
    M[d] = 0
    for etape in range(n):
        s = min((u for u in range(n) if not P[u]), key=lambda u: M[u])
        P[s] = True                    # on marque s : s(M[s], Parent[s])
        for u in range(n):
            if not P[u] and (s, u) in poids:
                if M[u] > M[s] + poids[(s, u)]:
                    M[u] = M[s] + poids[(s, u)]
                    Parent[u] = s
    return M, Parent
```

Chaque itération correspond à une ligne de M+ : le sommet marqué est celui qui est choisi, et les colonnes mises à jour sur la ligne sont celles de ses voisins hors de P.

### Q19
#### Solution
Une fois le tableau M+ complété, la valeur du plus court chemin entre A et F est la dernière valeur marquée de la colonne F :

$$\boxed{d(A, F) = M[F] \text{ (valeur finale marquée dans la colonne F de M+)}}$$

Le chemin se lit à rebours grâce aux prédécesseurs : si la dernière ligne marque $F(v, p)$, le dernier arc du chemin est $p \to F$ et $p = \mathrm{Parent}[F]$ ; on remonte ainsi de F à A de proche en proche (chaque prédécesseur étant lu sur la ligne où il a été marqué), puis on retourne la liste obtenue. Autrement dit, le chemin est $A \to \cdots \to p \to F$.

La valeur numérique de $M[F]$ et le chemin dépendent des poids des arêtes de la figure 6 (image non lisible dans le texte extrait) : ils ne sont pas déductibles de `sujet.txt` seul et ne sont pas inventés ici. La méthode ci-dessus est celle attendue sur le Document Réponse.

## Partie V — Requêtes SQL

### Q20
#### Solution
```sql
SELECT REPLACE(printf('%,d', num_CB), ',', '_') AS num_CB
FROM clients
WHERE CAST(num_secu AS TEXT) LIKE '2%';
```
- `CAST(num_secu AS TEXT) LIKE '2%'` sélectionne les numéros de sécurité sociale dont le premier chiffre est 2 (équivalent : `num_secu BETWEEN 200000000000000 AND 299999999999999`) ;
- `printf('%,d', num_CB)` formate le numéro de carte avec un séparateur de milliers (virgule), que `REPLACE(..., ',', '_')` transforme en « _ » : 10000000 est réécrit `10_000_000`.

D'après l'annexe 2, les clients dont le `num_secu` commence par 2 sont les id 1, 2 et 3 ; le résultat attendu est donc :

| num_CB |
|---|
| 6_767_342_589_219_928 |
| 2_324_563_490_665_454 |
| 9_889_454_573_204_522 |

### Q21
#### Solution
```sql
SELECT DISTINCT nom, prenom
FROM clients
WHERE id IN (SELECT num_client FROM ventes);
```
(ou, de façon équivalente, avec une jointure `JOIN ventes ON ventes.num_client = clients.id`). `DISTINCT` élimine les doublons : un client ayant effectué plusieurs achats n'apparaît qu'une fois.

D'après l'annexe 2, les clients ayant effectué au moins un achat sont les id 1, 2, 5, 6 et 7 ; le résultat attendu est : Eldyn Sophie, Gomez Maria, Motreff Erwan, Settin Michel, Valérie Georges.

### Q22
#### Solution
```sql
SELECT DISTINCT c.num_CB, p.nom_produit
FROM clients c
JOIN ventes v ON v.num_client = c.id
JOIN produits p ON p.id = v.ref_produit
WHERE v.date >= '2020-06-01' AND v.date <= '2020-07-30';
```
Les dates de la table `ventes` sont des chaînes de 10 caractères au format 'AAAA-MM-JJ' : la comparaison lexicographique convient, une vente a lieu entre le 1er juin 2020 et le 30 juillet 2020 (inclus) si `'2020-06-01' <= date <= '2020-07-30'`. La clé étrangère `ventes.ref_produit` pointe vers `produits.id` (énoncé de la Partie V). `DISTINCT` évite les doublons si un même produit a été acheté plusieurs fois par le même client sur la période.

D'après l'annexe 2, les ventes de la période sont 2020-06-17 (client 1, produit 3), 2020-06-21 (client 7, produit 3) et 2020-07-19 (client 5, produit 4) ; le résultat attendu est donc :

| num_CB | nom_produit |
|---|---|
| 6767342589219928 | Table ronde |
| 8787564521392354 | Table ronde |
| 4745342178563217 | Table ovale |

## Bilan

- **Partie I (clé de sécurité sociale)** : la clé vaut $97 - (n \bmod 97)$ ; pour passer de la chaîne avec espaces à l'entier, supprimer d'abord les espaces (`int` échoue sur une chaîne contenant un espace) ; le test compare la clé lue (2 derniers chiffres) à la clé calculée (Q1–Q4).
- **Partie II (algorithme de Luhn)** : les indices sont comptés depuis la droite, le chiffre le plus à droite étant le premier « indice impair » ; on double les chiffres d'indice pair en remplaçant un double > 9 par la somme de ses chiffres ; le numéro est valide si la somme totale est un multiple de 10 (Q5–Q9).
- **Partie III (QR code)** : matrice 21×21 initialisée par compréhension `[[0] * n for _ in range(n)]` (jamais `[[0] * n] * n`, qui aliase les lignes) ; lecture d'une image 420×420 par blocs uniformes de 20×20 (`getpixel` au coin haut gauche de chaque bloc) ; test des trois blocs de positionnement 7×7 aux positions (0, 0), (0, 14), (14, 0) ; rotation de 90° en place par cycles de 4 : $(x, y) \to (y, n-1-x) \to (n-1-x, n-1-y) \to (n-1-y, x)$ (Q10–Q17).
- **Partie IV (Dijkstra)** : à chaque étape, marquer le sommet hors de P de plus petite distance courante sous la forme $s(M[s], \mathrm{Parent}[s])$, puis relaxer ses voisins ; le plus court chemin A → F se lit à rebours via les prédécesseurs à partir de la colonne F de M+ (Q18–Q19 ; valeurs numériques liées à la figure 6, image non lisible dans le texte extrait).
- **Partie V (SQL)** : premier chiffre d'un entier par `CAST(... AS TEXT) LIKE '2%'` ; séparateur de milliers « _ » par `printf('%,d', ...)` puis `REPLACE` ; `DISTINCT` pour les résultats sans doublon ; jointures sur les clés étrangères (`ventes.num_client` → `clients.id`, `ventes.ref_produit` → `produits.id`) ; comparaison lexicographique des dates au format ISO (Q20–Q22).
- **Limites** : la figure 6 (graphe des serveurs) et le tableau M+ du Document Réponse sont des images non OCRisées → Q18–Q19 sont traitées en méthode, avec les seules valeurs déductibles du texte ; la limite est détaillée dans la revue.

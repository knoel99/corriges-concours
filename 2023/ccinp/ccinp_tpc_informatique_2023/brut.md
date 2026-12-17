# CCINP TPC — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7332a4c81b1e3a4d90928f2a8211dd79c8905c5f#diff-64af9205edb4d0aa31ee6298a3bc017baab5ef2dac3b525fb4f51e64d5a29c5d) |

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière TPC, session 2023 (TPC5IN, durée 3 h, calculatrices interdites). On répond directement sur le Document Réponse, en complétant des programmes en langage Python et en écrivant des requêtes SQL ; les fonctions des questions précédentes peuvent être utilisées même si elles n'ont pas toutes été implémentées.

Le sujet comporte **cinq parties indépendantes** et **22 questions** :

- **Partie I — Tests de code de sécurité sociale (Q1 à Q4)** : le numéro de sécurité sociale est un NIR à 13 chiffres suivi d'une clé de contrôle à 2 chiffres ; la clé vaut 97 moins le reste de la division euclidienne du NIR par 97. Manipulations chaîne/entier (`str`, `int`, suppression des espaces) ;
- **Partie II — Test de numéro de carte de crédit (Q5 à Q9)** : algorithme de Luhn (modulo 10) sur un entier de 16 chiffres — listes des chiffres d'indices pairs/impairs comptés depuis la droite, doublement des chiffres d'indice pair, somme des chiffres si le double dépasse 9, test de divisibilité par 10 de la somme totale ;
- **Partie III — Tests de QR code (Q10 à Q17)** : un QR code version 1 est une matrice 21×21 (l'image fait 420×420 pixels, un module vaut 20×20 pixels) ; lecture de l'image par blocs, test des trois blocs de positionnement 7×7, rotation de 90° en place par cycles de 4 éléments ;
- **Partie IV — Gestion réseau (Q18–Q19)** : algorithme de Dijkstra sur le graphe pondéré des serveurs (figure 6), exécuté pas à pas dans le tableau M+ du Document Réponse ; plus court chemin de A à F ;
- **Partie V — Requêtes SQL (Q20 à Q22)** : base `Gestion_Entreprise` à trois tables (`clients`, `produits`, `ventes`, annexe 2) — filtre sur le premier chiffre du numéro de sécurité sociale avec séparateur de milliers, acheteurs sans doublon, produits vendus sur une période avec jointures.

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
La fonction parcourt la chaîne en supprimant les espaces entre les chiffres, qui empêcheraient la conversion par `int` (annexe 3). Dans la variante `int(s.replace(" ", ""))`, `replace` renvoie une nouvelle chaîne en remplaçant chaque espace par la chaîne vide.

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
    if len(ch) != 15:
        return False
    n = int(ch[:13])
    cle = int(ch[13:])
    return clef(n) == cle
```
Sans les espaces, la chaîne doit compter 15 chiffres : les 13 premiers forment le NIR, les 2 derniers la clé. Le numéro est correct si la clé lue est égale à la clé calculée par `clef`.

Vérifications : `test_num_secu("2 91 01 75 018 002 68")` renvoie `True` ; `test_num_secu("2 91 01 75 018 002 93")` renvoie `False`.

## Partie II — Test de numéro de carte de crédit

### Q5
#### Solution
```python
def num_en_liste(n):
    return [int(c) for c in str(n)]
```
`str(n)` donne la chaîne des chiffres du nombre, du chiffre le plus significatif au moins significatif. Une fois la chaîne obtenue, la compréhension parcourt ses caractères en temps linéaire en leur nombre.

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
`L.reverse()` inverse la liste en place. Ensuite, `L[0]` est le chiffre le plus à droite, qui est le premier chiffre « d'indice impair » : les tranches `L[0::2]` et `L[1::2]` donnent respectivement les chiffres d'indices impairs et pairs comptés depuis la droite. La fonction retourne le tuple (pairs, impairs).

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
On applique l'algorithme de Luhn en chaînant `cree_dico` et `traitement_nb_pairs`, puis on teste si la somme totale des chiffres des deux listes est un multiple de 10. On utilise `traitement_nb_pairs` de la Q8, dont le nom est écrit au singulier en Q9. La fonction `sum` additionne les éléments d'une liste.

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
    couleurs = [(0, 0, 0), (255, 255, 255)]
    for i in range(7):
        for j in range(7):
            pixel = mat[x + i][y + j]
            attendu = bloc[i][j]
            if pixel != attendu and pixel != couleurs[attendu]:
                return False
    return True
```
`x` et `y` sont les coordonnées (ligne, colonne) du pixel le plus haut et à gauche du bloc à tester ; on compare pixel par pixel les 49 éléments du sous-bloc 7×7 au bloc de référence `cree_bloc()`. Chaque pixel lu est comparé au code binaire de la Q12 ou à son équivalent RVB de la Q11, donné par `couleurs[attendu]`. Vérifications : `test_bloc(0, 0, mat1)` renvoie `True` ; `test_bloc(1, 3, mat1)` renvoie `False`.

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
Dans le code, `n` désigne la taille de la matrice. Le dernier indice vaut donc `n - 1`, noté $n$ sur la figure 5.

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
Chaque couronne carrée est repérée par l'indice `x` de sa ligne supérieure. On parcourt son bord supérieur, du coin gauche inclus au coin droit exclu, donc de `y = x` à `y = n - 2 - x`. Les trois rotations de ce bord couvrent les trois autres côtés, chacun privé de son dernier coin. Chaque case de la couronne est ainsi traitée une seule fois.

Pour $n = 21$, le centre $(10,10)$ reste fixe. Les 440 autres cases forment 110 cycles de quatre cases.

### Q17
#### Solution
```python
def QRcode_posi(mat):
    for k in range(4):
        if test_QRcode(mat):
            return
        rotationHoraire(mat)
```
Lors de la lecture, un QR code peut se trouver dans l'une des quatre positions de la figure 4 : on teste la position courante avec `test_QRcode`, et si elle est fausse on tourne de 90° avec `rotationHoraire`, au plus trois fois si les trois blocs sont intacts.

## Partie IV — Gestion réseau

### Q18
#### Solution
Les trois lignes à compléter dans le tableau M+ sont les suivantes. Les tirets désignent les sommets déjà fixés et les valeurs encadrées sont à entourer sur le Document Réponse.

$$
\begin{array}{c|cccccc}
\text{Sommet choisi} & A & B & C & D & E & F \\ \hline
E(3_D) & - & - & 5 & - & - & \boxed{4} \\
F(4_E) & - & - & \boxed{5} & - & - & - \\
C(5_B) & - & - & - & - & - & -
\end{array}
$$

Après le choix de B, les distances provisoires de C, E et F valent respectivement 5, 3 et 7. On choisit donc E, atteint par D. D'après la figure 6, passer par E donne $3+2=5$ pour C. Le test d'amélioration est strict, donc C garde B pour prédécesseur. Pour F, on obtient $3+1=4$ au lieu de 7.

On choisit alors F. Le trajet par F coûterait $4+2=6$ pour atteindre C, qui conserve sa distance 5. On choisit C en dernier.

### Q19
#### Solution
Sur la ligne de E, la valeur 4 dans la colonne F est le minimum des distances encore provisoires. Les poids étant positifs, Dijkstra fixe cette distance au choix de F, indiqué par $F(4_E)$.

En remontant les prédécesseurs, on lit F, puis E, D et A. Le **plus court chemin** est donc $A \to D \to E \to F$. Ses arêtes ont pour poids 1, 2 et 1, ce qui confirme la distance obtenue.

$$\boxed{d(A,F)=4}$$

## Partie V — Requêtes SQL

### Q20
#### Solution
```sql
SELECT num_CB
FROM clients
WHERE num_secu >= 200_000_000_000_000
  AND num_secu <  300_000_000_000_000;
```
Un entier de 15 chiffres commence par 2 exactement lorsqu'il appartient à l'intervalle $[2\times 10^{14},3\times 10^{14}[$. Le séparateur `_` demandé par l'énoncé facilite la lecture des constantes. Si le moteur SQL ne l'accepte pas, on le retire des deux bornes.

Dans l'extrait de l'annexe 2, les clients concernés ont pour identifiants 1, 2 et 3. La requête renvoie les entiers `num_CB`, écrits ici avec les séparateurs de milliers demandés.

- `6_767_342_589_219_928`
- `2_324_563_490_665_454`
- `9_889_454_573_204_522`

### Q21
#### Solution
```sql
SELECT DISTINCT nom, prenom
FROM clients
JOIN ventes ON ventes.num_client = clients.id;
```
La jointure retient les clients qui ont effectué au moins un achat. `DISTINCT` ne conserve qu'une occurrence de chaque couple (nom, prénom).

Pour les ventes visibles dans l'annexe 2, les clients 1, 2, 5, 6 et 7 donnent respectivement Eldyn Sophie, Gomez Maria, Mottreff Erwan, Settin Michel et Valérie Georges.

### Q22
#### Solution
```sql
SELECT c.num_CB, p.nom_produit
FROM clients c
JOIN ventes v ON v.num_client = c.id
JOIN produits p ON p.id = v.ref_produit
WHERE v.date >= '2020-06-01' AND v.date <= '2020-07-30';
```
Les dates au format `AAAA-MM-JJ` se classent dans l'ordre chronologique par comparaison lexicographique. Les deux bornes sont incluses. La clé étrangère `ventes.ref_produit` pointe vers `produits.id` (énoncé de la partie V). On conserve une ligne par vente. Un `DISTINCT` sur le numéro de carte et le seul nom du produit pourrait confondre deux produits différents portant le même nom.

Dans l'extrait de l'annexe 2, les trois ventes de la période donnent les couples suivants.

- 17 juin 2020 (client 1, produit 3) — `6767342589219928`, Table ronde
- 21 juin 2020 (client 7, produit 3) — `8787564521392354`, Table ronde
- 19 juillet 2020 (client 5, produit 4) — `4745342178563217`, Table ovale

## Bilan

- **Partie I (clé de sécurité sociale)** : la clé vaut $97 - (n \bmod 97)$ ; pour passer de la chaîne avec espaces à l'entier, supprimer d'abord les espaces (`int` échoue sur un espace entre deux chiffres) ; le test compare la clé lue (2 derniers chiffres) à la clé calculée (Q1–Q4).
- **Partie II (algorithme de Luhn)** : les indices sont comptés depuis la droite, le chiffre le plus à droite étant le premier « indice impair » ; on double les chiffres d'indice pair en remplaçant un double > 9 par la somme de ses chiffres ; le numéro est valide si la somme totale est un multiple de 10 (Q5–Q9).
- **Partie III (QR code)** : matrice 21×21 initialisée par compréhension `[[0] * n for _ in range(n)]` (jamais `[[0] * n] * n`, qui aliase les lignes) ; lecture d'une image 420×420 par blocs uniformes de 20×20 (`getpixel` au coin haut gauche de chaque bloc) ; test des trois blocs de positionnement 7×7 aux positions (0, 0), (0, 14), (14, 0) ; rotation de 90° en place par cycles de 4 : $(x, y) \to (y, n-1-x) \to (n-1-x, n-1-y) \to (n-1-y, x)$ (Q10–Q17).
- **Partie IV (Dijkstra)** — Le marquage de F fixe sa distance à 4. La remontée des prédécesseurs donne le chemin $A \to D \to E \to F$ (Q18–Q19).
- **Partie V (SQL)** : filtre par encadrement d'un entier à 15 chiffres, `DISTINCT` pour les résultats sans doublon ; jointures sur les clés étrangères (`ventes.num_client` → `clients.id`, `ventes.ref_produit` → `produits.id`) ; comparaison lexicographique des dates au format ISO (Q20–Q22).

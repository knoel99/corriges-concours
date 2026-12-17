# CCINP TPC — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7332a4c81b1e3a4d90928f2a8211dd79c8905c5f#diff-d72218edf43d16b59ca188d71b31696a05d5f455625fd0873963272f42466055) |

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière TPC, session 2023 (TPC5IN, **durée 3 h**, **calculatrices interdites**). Particularité : on répond **directement sur le Document Réponse**, en complétant des programmes Python et en écrivant des requêtes SQL — presque rien à rédiger en français, mais chaque programme doit être exact. L'énoncé autorise à utiliser les fonctions des questions précédentes même si on ne les a pas toutes implémentées : ne pas bloquer sur une question de code.

**Découpage et notions mobilisées** — cinq parties indépendantes, **22 questions** :

- **Partie I — Tests de code de sécurité sociale (Q1–Q4)** : structure du numéro (NIR à 13 chiffres + clé à 2 chiffres), clé = 97 − reste de la division par 97 ; conversions chaîne ↔ entier (`str`, `int`), suppression des espaces, slicing de chaînes (Q1–Q4) ;
- **Partie II — Test de carte de crédit, algorithme de Luhn (Q5–Q9)** : liste des chiffres d'un entier, indices pairs/impairs comptés depuis la droite, slicing à pas 2, dictionnaires, doublement et réduction des chiffres, test de divisibilité par 10 (Q5–Q9) ;
- **Partie III — Tests de QR code (Q10–Q17)** : matrices comme listes de listes, image 420×420 lue par blocs de 20×20 via `getpixel`, bloc de positionnement 7×7, test pixel par pixel, rotation de 90° en place par cycles de 4 éléments (Q10–Q17) ;
- **Partie IV — Gestion réseau, Dijkstra (Q18–Q19)** : graphe pondéré des serveurs (figure 6), exécution pas à pas dans le tableau M+ du DR, tableau des prédécesseurs, lecture du plus court chemin de A à F (Q18–Q19) ;
- **Partie V — Requêtes SQL (Q20–Q22)** : tables `clients`, `produits`, `ventes` (annexe 2) ; filtre par encadrement d'un entier à 15 chiffres, `DISTINCT`, jointures, comparaison lexicographique de dates ISO (Q20–Q22).

**Difficulté et gestion du temps** : 3 h pour 22 questions, soit environ 8 minutes par question. Les parties I, II et V sont très guidées et rapportent vite (Q1–Q9 sont des fonctions courtes, Q20–Q22 des requêtes directes) ; la partie III demande du soin sur les indices et les rotations (Q13–Q17). **Questions abordables à ne pas manquer** : Q1–Q4, Q5, Q10, Q12, Q14, Q20–Q22. **Questions qui demandent du soin** : Q6 (ordre des indices), Q8 (réduction des doubles), Q11 (parcours par blocs), Q15–Q16 (cycles de la rotation).

## Partie I — Tests de code de sécurité sociale

Cette partie enchaîne quatre fonctions très courtes autour d'un même objet, le numéro de sécurité sociale : chaîne avec espaces → entier (Q1), clé de contrôle (Q2), numéro complet (Q3), test de validité (Q4). **Rappel de cours** : en Python, `int("12345")` convertit une chaîne de chiffres en entier, mais `int` échoue si un espace sépare deux chiffres (annexe 3) ; `str(12345)` fait l'inverse ; `a % b` est le reste de la division euclidienne de `a` par `b` ; le slicing `ch[:13]` / `ch[13:]` découpe une chaîne.

### Q1
> [!INDICATION]
> Que se passe-t-il si l'on applique `int` à une chaîne contenant des espaces entre les chiffres (annexe 3) ?

> [!INDICATION]
> Parcourir la chaîne caractère par caractère, ne garder que ceux qui ne sont pas des espaces, puis convertir le résultat avec `int`.

#### Solution
```python
def num_secu(s):
    ch = ""
    for c in s:
        if c != " ":
            ch = ch + c
    return int(ch)
```
Dans la variante `int(s.replace(" ", ""))`, `replace` renvoie une nouvelle chaîne en remplaçant chaque espace par la chaîne vide. Vérification : `num_secu("2 91 01 75 018 002")` renvoie `2910175018002`.

> [!METHODE]
> Quand le format prévoit des séparateurs entre les chiffres, les retirer avant la conversion avec `int`.

### Q2
> [!INDICATION]
> Repérer dans l'annexe 3 l'opérateur qui donne le reste d'une division euclidienne. Vérifier le sens de la soustraction sur l'exemple du sujet.

#### Solution
```python
def clef(n):
    return 97 - (n % 97)
```
La clé vaut 97 moins le reste de la division euclidienne du NIR par 97 :

$$\boxed{\mathrm{clef}(n) = 97 - (n \bmod 97)}$$

Vérification : $2910175018002 \bmod 97 = 29$, donc $\mathrm{clef}(2910175018002) = 68$.

### Q3
> [!INDICATION]
> De combien de rangs faut-il décaler les chiffres du NIR pour réserver les deux dernières places, même si la clé commence par zéro ?

#### Solution
```python
def num_secu_complet(n):
    return n * 100 + clef(n)
```
Multiplier le NIR par 100 décale ses chiffres de deux rangs. On peut alors ajouter la clé de la Q2, même si elle est inférieure à 10.

$$\boxed{\mathrm{num\_secu\_complet}(n) = 100\,n + \mathrm{clef}(n)}$$

Vérification : $100 \times 2910175018002 + 68 = 291017501800268$.

### Q4
> [!INDICATION]
> Après suppression des espaces, le numéro complet doit compter 15 chiffres : les 13 premiers sont le NIR, les 2 derniers la clé. Le slicing `ch[:13]` et `ch[13:]` découpe la chaîne.

> [!INDICATION]
> Convertir les deux morceaux en entiers et comparer la clé lue à `clef(n)` ; renvoyer le booléen de cette comparaison.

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
Vérifications : `test_num_secu("2 91 01 75 018 002 68")` → `True` ; `test_num_secu("2 91 01 75 018 002 93")` → `False`.

> [!PIEGE]
> Une clé de valeur 5 doit occuper deux places. Vérifier la longueur avant la conversion, car `int("05")` et `int("5")` donnent tous deux 5. On peut aussi comparer le numéro complet converti en entier à `num_secu_complet(n)`, où `n` désigne le NIR seul.

## Partie II — Test de numéro de carte de crédit

Cette partie met en œuvre l'algorithme de Luhn sur un entier de 16 chiffres : chiffres dans une liste (Q5), répartition en indices pairs/impairs comptés depuis la droite (Q6), puis dictionnaire (Q7), doublement des chiffres d'indice pair (Q8) et test final (Q9). **Rappel de cours** : `str(n)` donne les chiffres du plus significatif au moins significatif ; `L.reverse()` renverse la liste en place ; `L[0::2]` prend un élément sur deux à partir de l'indice 0 ; pour un double `v` compris entre 0 et 18, `v // 10` et `v % 10` donnent le chiffre des dizaines et celui des unités ; un dictionnaire se construit avec `{"cle": valeur}`.

### Q5
> [!INDICATION]
> `str(n)` donne la chaîne des chiffres du nombre, du plus significatif au moins significatif ; il reste à convertir chaque caractère en chiffre.

> [!INDICATION]
> Une compréhension de liste permet d'appliquer la même conversion à chaque caractère.

#### Solution
```python
def num_en_liste(n):
    return [int(c) for c in str(n)]
```
Vérification : `num_en_liste(4532015112830465)` renvoie `[4, 5, 3, 2, 0, 1, 5, 1, 1, 2, 8, 3, 0, 4, 6, 5]`.

> [!METHODE]
> Sans `str`, traiter d'abord le cas de zéro en renvoyant `[0]`. Pour un entier positif, partir de `L = []`. Tant que `n > 0`, placer le chiffre des unités en tête avec `L.insert(0, n % 10)`, puis passer au quotient `n = n // 10`.

### Q6
> [!INDICATION]
> Le chiffre le plus à droite est le premier « indice impair » : commencer par inverser la liste des chiffres pour que ce chiffre soit en position 0.

> [!INDICATION]
> Sur la liste inversée, le slicing à pas 2 (`[0::2]` et `[1::2]`) sépare les deux listes ; la fonction retourne le tuple (pairs, impairs).

#### Solution
```python
def tuple_pairs_impairs(n):
    L = num_en_liste(n)
    L.reverse()
    impairs = L[0::2]
    pairs = L[1::2]
    return (pairs, impairs)
```
Vérification : la liste inversée de 4532015112830465 est `[5, 6, 4, 0, 3, 8, 2, 1, 1, 5, 1, 0, 2, 3, 5, 4]`, d'où `([6, 0, 8, 1, 5, 0, 3, 4], [5, 4, 3, 2, 1, 1, 2, 5])`.

> [!PIEGE]
> L'ordre compte : les indices sont comptés depuis la droite. Sans `reverse`, on obtient les listes dans le mauvais ordre (et décalées d'un indice).

### Q7
> [!INDICATION]
> Réutiliser `tuple_pairs_impairs` (l'énoncé autorise les fonctions précédentes) et placer les deux listes dans un dictionnaire aux clés `'pair'` et `'impair'`.

#### Solution
```python
def cree_dico(n):
    pairs, impairs = tuple_pairs_impairs(n)
    return {"pair": pairs, "impair": impairs}
```
Vérification : `cree_dico(4532015112830465)` renvoie `{'pair': [6, 0, 8, 1, 5, 0, 3, 4], 'impair': [5, 4, 3, 2, 1, 1, 2, 5]}`.

### Q8
> [!INDICATION]
> Parcourir `d["pair"]`, doubler chaque chiffre ; si le double dépasse 9, remplacer par la somme de ses deux chiffres.

> [!INDICATION]
> Comment retrouver les dizaines et les unités d'un double à deux chiffres avec les opérateurs de division euclidienne ?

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
Vérification : `{'pair': [6, 0, 8, 1, 5, 0, 3, 4], 'impair': [5, 4, 3, 2, 1, 1, 2, 5]}` devient `{'pair': [3, 0, 7, 2, 1, 0, 6, 8], 'impair': [5, 4, 3, 2, 1, 1, 2, 5]}`.

> [!METHODE]
> Si le double `v` est inférieur à 10, on le garde tel quel. Sinon, il est compris entre 10 et 18. Sa dizaine vaut 1 et son chiffre des unités vaut `v - 10`, donc leur somme vaut `v - 9`.

### Q9
> [!INDICATION]
> Repérer les fonctions des Q7 et Q8 qui permettent de préparer les deux listes à sommer.

> [!INDICATION]
> Quel reste doit donner la division du total par 10 pour que le numéro soit valide ?

#### Solution
```python
def test_num_carte_credit(n):
    d = traitement_nb_pairs(cree_dico(n))
    total = sum(d["pair"]) + sum(d["impair"])
    return total % 10 == 0
```
On utilise `traitement_nb_pairs` de la Q8, dont le nom est écrit au singulier en Q9. La fonction `sum` additionne les éléments d'une liste.

Vérifications : pour 4532015112830465, total = 27 + 23 = 50 → `True` ; pour 4762 (exemple de l'énoncé), impairs `[2, 7]`, pairs `[6, 4]` → `[3, 8]`, total 20 → `True`.

> [!PIEGE]
> Ne pas oublier de réduire les doubles > 9 avant de sommer : sommer 12 au lieu de 3 fausse le test de divisibilité par 10.

## Partie III — Tests de QR code

Cette partie manipule une matrice 21×21 représentant un QR code version 1 : initialisation (Q10), réduction de l'image 420×420 par blocs de 20×20 (Q11), bloc de positionnement 7×7 (Q12), test pixel par pixel (Q13), test des trois blocs (Q14), puis rotation de 90° en place (Q15–Q16) et repositionnement (Q17). **Rappel de cours** : une matrice est ici une liste de listes ; chaque ligne doit être construite séparément pour que la modification d'une case ne se répercute pas sur les autres lignes. Le module `Gestion_QRCode` (annexe 1) fournit `open`, `show`, `size` (tuple (largeur, hauteur)) et `getpixel(x, y)` qui renvoie le triplet (r, v, b) du pixel de coordonnées x (colonne) et y (ligne). Convention du sujet : 1 = blanc, 0 = noir.

### Q10
> [!INDICATION]
> Il faut n lignes, chacune étant une liste de n zéros. Comment construire n listes distinctes en une expression ?

#### Solution
```python
def init(n):
    return [[0] * n for _ in range(n)]
```
Vérification : `init(4)` renvoie `[[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]`.

> [!PIEGE]
> `[[0] * n] * n` est un piège classique : les n « lignes » sont le même objet, donc `mat[0][0] = 1` modifierait toutes les lignes.

### Q11
> [!INDICATION]
> L'image fait 420×420 pixels et un module vaut 20×20 pixels : il y a 21 blocs par ligne et par colonne. Parcourir les coordonnées de début de bloc de 0 à 400 par pas de 20.

> [!INDICATION]
> Tous les pixels d'un bloc sont identiques : un seul `getpixel` par bloc suffit, par exemple au coin haut gauche `(x, y)`. `img.size` donne (largeur, hauteur).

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
On obtient une liste de 21 listes de 21 triplets (r, v, b) : `(0, 0, 0)` pour noir, `(255, 255, 255)` pour blanc. (N'importe quel pixel du bloc convient, par exemple le centre `getpixel(x + 10, y + 10)`.)

> [!METHODE]
> Dans `range(0, taille, taille_du_bloc)`, le troisième argument donne le pas. On prélève ainsi un seul échantillon par bloc uniforme.

### Q12
> [!INDICATION]
> Le bloc de positionnement (figure 3) est un carré 7×7 : bord noir, anneau blanc, centre 3×3 noir. Avec la convention 1 = blanc, 0 = noir, écrire la liste de listes à la main, ou la construire par deux boucles emboîtées.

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
Sous forme de matrice, le bloc vaut :

$$\begin{pmatrix}
0&0&0&0&0&0&0\\
0&1&1&1&1&1&0\\
0&1&0&0&0&1&0\\
0&1&0&0&0&1&0\\
0&1&0&0&0&1&0\\
0&1&1&1&1&1&0\\
0&0&0&0&0&0&0
\end{pmatrix}$$

Construction équivalente : `bloc = [[0]*7 for _ in range(7)]`, puis mettre des 1 pour `1 <= i <= 5` et `1 <= j <= 5`, et remettre des 0 pour `2 <= i <= 4` et `2 <= j <= 4`.

### Q13
> [!INDICATION]
> `x` et `y` sont les coordonnées (ligne, colonne) du pixel le plus haut et à gauche du bloc ; comparer les 49 éléments `mat[x + i][y + j]` (pour i, j de 0 à 6) à ceux du bloc de référence de la Q12.

> [!INDICATION]
> Dès qu'un élément diffère, renvoyer `False` ; si les 49 comparaisons passent, renvoyer `True`.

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
Vérifications : `test_bloc(0, 0, mat1)` → `True` ; `test_bloc(1, 3, mat1)` → `False`.

> [!PIEGE]
> Une comparaison directe entre un triplet RVB et un entier échoue toujours. Ici, `couleurs[attendu]` donne le triplet de la Q11 correspondant au bit de la Q12. Le même test accepte donc la matrice binaire et celle que renvoie `charge_valeur`.

### Q14
> [!INDICATION]
> Un QR code bien positionné a ses trois blocs en haut à gauche, en haut à droite et en bas à gauche. Quelles sont les coordonnées du pixel haut-gauche de chacun dans une matrice 21×21 ?

#### Solution
```python
def test_QRcode(mat):
    return test_bloc(0, 0, mat) and test_bloc(0, 14, mat) and test_bloc(14, 0, mat)
```
Les trois positions sont (0, 0), (0, 14) et (14, 0) : un bloc 7×7 en haut à droite d'une matrice 21×21 commence à la colonne 21 − 7 = 14. `test_QRcode(mat1)` renvoie `True`.

### Q15
> [!INDICATION]
> Pour une matrice de taille $n$, le dernier indice est $n-1$. Où se retrouve la case de ligne $x$ et de colonne $y$ après un quart de tour horaire ? Répéter la transformation pour trouver le cycle complet.

> [!INDICATION]
> Mémoriser les quatre valeurs dans des variables avant d'écrire (sinon on écraserait des valeurs encore utiles), puis écrire chaque ancienne valeur à la place suivante du cycle : b → place de h, h → place de o, o → place de i, i → place de b.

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

Le cycle des quatre positions est $(x, y) \to (y, n-1-x) \to (n-1-x, n-1-y) \to (n-1-y, x) \to (x, y)$ : sur la figure 5 (matrice 4×4, exemple `tourHoraire(0, 1, mat1)`), cela correspond au cycle b → h → o → i → b. La procédure modifie la matrice en place et ne retourne rien (`None`).

> [!METHODE]
> Rotation en place d'une matrice : décomposer en cycles de 4 éléments et permuter chaque cycle circulairement, en sauvegardant d'abord les valeurs dans des temporaires.

> [!PIEGE]
> Écrire les quatre affectations sans temporaires fait perdre des valeurs (par exemple `mat[x][y] = mat[n-1-y][x]` puis utiliser `mat[x][y]` à nouveau). Toujours lire d'abord, écrire ensuite.

### Q16
> [!INDICATION]
> Pour une matrice de taille impaire, quelle case reste fixe ? Comment choisir un seul représentant de chaque cycle de quatre cases ?

> [!INDICATION]
> Décomposer la matrice en couronnes carrées concentriques. Sur le bord supérieur d'une couronne, que se passerait-il si l'on traitait les deux coins ?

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
> [!INDICATION]
> Il y a quatre positions possibles (figure 4). Tester la position courante avec `test_QRcode` ; si elle est fausse, tourner de 90° avec `rotationHoraire` et retester.

> [!INDICATION]
> Combien de rotations au maximum faut-il ? Une boucle de 4 itérations avec un test en début de boucle suffit.

#### Solution
```python
def QRcode_posi(mat):
    for k in range(4):
        if test_QRcode(mat):
            return
        rotationHoraire(mat)
```
Si les trois blocs sont intacts, l'une des quatre orientations convient. Comme la position initiale est testée avant toute rotation, trois quarts de tour suffisent au plus.

## Partie IV — Gestion réseau

Cette partie applique l'algorithme de Dijkstra au graphe pondéré des serveurs (figure 6) : le tableau M+ du Document Réponse déroule l'algorithme étape par étape, avec la notation $s(v_p)$ pour un sommet de distance $v$ atteint par son prédécesseur $p$. **Rappel de cours** : pour des poids positifs, Dijkstra calcule les plus courts chemins depuis un sommet d : à chaque étape, on choisit hors de P le sommet s de plus petite distance courante M[s], on l'ajoute à P, puis on « relâche » ses voisins u hors de P : si $M[u] > M[s] + \mathrm{poids}(s, u)$, alors $M[u] = M[s] + \mathrm{poids}(s, u)$ et $\mathrm{Parent}[u] = s$. À la fin, M[F] est la distance du plus court chemin d → F, et le chemin se reconstruit à rebours via Parent.

### Q18
> [!INDICATION]
> Relire la règle de construction d'une ligne de M+ : choisir le sommet non marqué de plus petite distance courante, inscrire sa distance et son prédécesseur, puis mettre à jour ses voisins non marqués.

> [!INDICATION]
> Partir de la ligne de B et examiner les deux voisins de E encore hors de P. Que prévoit le test de mise à jour en cas d'égalité ?

#### Solution
Après le choix de B, les distances provisoires de C, E et F valent respectivement 5, 3 et 7. On choisit donc E, atteint par D. D'après la figure 6, passer par E donne $3+2=5$ pour C. Le test d'amélioration est strict, donc C garde B pour prédécesseur. Pour F, on obtient $3+1=4$ au lieu de 7.

On choisit alors F. Le trajet par F coûterait $4+2=6$ pour atteindre C, qui conserve sa distance 5. On choisit C en dernier.

Les trois lignes à compléter dans le tableau M+ sont les suivantes. Les tirets désignent les sommets déjà fixés et les valeurs encadrées sont à entourer sur le Document Réponse.

$$
\begin{array}{c|cccccc}
\text{Sommet choisi} & A & B & C & D & E & F \\ \hline
E(3_D) & - & - & 5 & - & - & \boxed{4} \\
F(4_E) & - & - & \boxed{5} & - & - & - \\
C(5_B) & - & - & - & - & - & -
\end{array}
$$

> [!METHODE]
> Dijkstra pas à pas : (1) marquer le minimum non marqué, (2) relaxer ses voisins. Ne jamais remettre à jour un sommet déjà dans P.

### Q19
> [!INDICATION]
> Repérer la ligne où F est choisi. À quel endroit de la ligne précédente sa distance est-elle entourée ?

> [!INDICATION]
> L'indice placé après la distance dans la première colonne donne le prédécesseur du sommet choisi. Remonter de proche en proche jusqu'à A.

#### Solution
Sur la ligne de E, la valeur 4 dans la colonne F est le minimum des distances encore provisoires. Les poids étant positifs, Dijkstra fixe cette distance au choix de F, indiqué par $F(4_E)$.

En remontant les prédécesseurs, on lit F, puis E, D et A. Le **plus court chemin** est donc $A \to D \to E \to F$. Ses arêtes ont pour poids 1, 2 et 1, ce qui confirme la distance obtenue.

$$\boxed{d(A,F)=4}$$

> [!PIEGE]
> Ne pas lire le chemin « en avant » dans M+ : les prédécesseurs se lisent à rebours, de F vers A.

## Partie V — Requêtes SQL

Cette partie interroge la base `Gestion_Entreprise` (annexe 2) : tables `clients` (id, num_secu, nom, prenom, num_CB), `produits` (id, ref_produit, nom_produit, qrcode, prix) et `ventes` (date au format 'AAAA-MM-JJ', ref_produit → `produits.id`, num_client → `clients.id`). **Rappel de cours** : `SELECT ... FROM ... WHERE ...` projette et filtre ; `DISTINCT` élimine les doublons ; `JOIN ... ON` joint deux tables sur leurs clés ; les chaînes se comparent lexicographiquement, ce qui convient aux dates ISO ('2020-06-17' est entre '2020-06-01' et '2020-07-30').

### Q20
> [!INDICATION]
> Le champ `num_secu` contient toujours 15 chiffres. Quel est le plus petit entier de cette longueur commençant par 2 ?

> [!INDICATION]
> Déterminer de même le premier entier de 15 chiffres commençant par 3. Faut-il l'inclure dans l'intervalle ?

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

> [!PIEGE]
> La condition porte sur `num_secu`, tandis que la colonne à renvoyer est `num_CB`. Les séparateurs des constantes ne modifient pas l'affichage des valeurs renvoyées.

### Q21
> [!INDICATION]
> Quel champ de la table `ventes` permet de retrouver dans `clients` la personne qui a effectué l'achat ?

> [!INDICATION]
> « Sans doublon » : penser à `DISTINCT` (un client avec plusieurs achats ne doit apparaître qu'une fois).

#### Solution
```sql
SELECT DISTINCT nom, prenom
FROM clients
JOIN ventes ON ventes.num_client = clients.id;
```
La jointure retient les clients qui ont effectué au moins un achat. `DISTINCT` ne conserve qu'une occurrence de chaque couple (nom, prénom).

Pour les ventes visibles dans l'annexe 2, les clients 1, 2, 5, 6 et 7 donnent respectivement Eldyn Sophie, Gomez Maria, Mottreff Erwan, Settin Michel et Valérie Georges.

### Q22
> [!INDICATION]
> Partir de la table `ventes`. Quelles clés étrangères permettent de retrouver la carte du client et le produit vendu ?

> [!INDICATION]
> Les dates sont des chaînes au format `AAAA-MM-JJ`. Utiliser leur ordre lexicographique en veillant à inclure les deux dates limites.

#### Solution
```sql
SELECT c.num_CB, p.nom_produit
FROM clients c
JOIN ventes v ON v.num_client = c.id
JOIN produits p ON p.id = v.ref_produit
WHERE v.date >= '2020-06-01' AND v.date <= '2020-07-30';
```
On conserve une ligne par vente. Un `DISTINCT` sur le numéro de carte et le seul nom du produit pourrait confondre deux produits différents portant le même nom.

Dans l'extrait de l'annexe 2, les trois ventes de la période donnent les couples suivants.

- 17 juin 2020 (client 1, produit 3) — `6767342589219928`, Table ronde
- 21 juin 2020 (client 7, produit 3) — `8787564521392354`, Table ronde
- 19 juillet 2020 (client 5, produit 4) — `4745342178563217`, Table ovale

> [!PIEGE]
> Ne pas joindre `ventes.ref_produit` à `produits.ref_produit` : l'énoncé dit que la clé étrangère pointe vers la clé primaire `id` de `produits`.

## Bilan

**Méthodes à retenir** :

- **Clé modulo 97** (Q1–Q4) : chaîne → entier après suppression des espaces ; clé = 97 − (NIR mod 97) ; test par comparaison de la clé lue et de la clé calculée.
- **Algorithme de Luhn** (Q5–Q9) : indices comptés depuis la droite (premier chiffre = indice impair) ; slicing à pas 2 après `reverse` ; doublement des chiffres d'indice pair avec somme des chiffres si > 9 ; validité = somme totale multiple de 10.
- **Matrices en listes de listes** (Q10–Q14) : initialisation par compréhension (`[[0]*n for _ in range(n)]`, jamais l'aliasing `[[0]*n]*n`) ; réduction d'image par blocs uniformes (`range(0, taille, bloc)` + un `getpixel` par bloc) ; test de motif par double boucle sur le sous-bloc 7×7 aux positions (0, 0), (0, 14), (14, 0).
- **Rotation 90° en place** (Q15–Q17) : cycles de 4 éléments $(x, y) \to (y, n-1-x) \to (n-1-x, n-1-y) \to (n-1-y, x)$ ; parcourir le bord supérieur de chaque couronne sans son dernier coin pour couvrir chaque cycle une fois ; repositionnement par tests successifs et rotations (au plus 3).
- **Dijkstra pas à pas** (Q18–Q19) — Choisir le sommet de distance minimale hors de P et mettre à jour ses voisins en cas d'amélioration stricte. Lire la distance de F à l'étape où il est choisi et remonter les prédécesseurs jusqu'à A.
- **SQL** (Q20–Q22) : filtre par encadrement d'un entier à 15 chiffres, `DISTINCT` ; jointures sur clés étrangères (`ventes.num_client` → `clients.id`, `ventes.ref_produit` → `produits.id`) ; dates ISO comparées lexicographiquement.

**Pré-requis à revoir** : conversions `str`/`int` et piège de l'espace (annexe 3), slicing de listes et chaînes à pas 2, dictionnaires, listes de listes (aliasing), lecture d'image par `getpixel`, boucles `range` à pas, SQL (filtre, `DISTINCT`, `JOIN`, comparaison de dates).

**Questions classiques transposables à d'autres sujets** : Q2/Q4 (clé de contrôle modulo), Q6/Q9 (Luhn), Q10 (matrice sans aliasing), Q11 (réduction par blocs), Q13–Q14 (test de motif dans une matrice), Q15–Q17 (rotation en place par cycles), Q18–Q19 (Dijkstra déroulé dans un tableau), Q20–Q22 (SQL : encadrement numérique, jointures, dates).

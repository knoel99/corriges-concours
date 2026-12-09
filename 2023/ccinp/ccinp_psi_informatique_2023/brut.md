# CCINP PSI — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'Informatique mutualisée avec E3A-PolychTech, filière PSI, session 2023 (durée 3 h, calculatrices interdites ; langage Python imposé, sauf pour les bases de données en SQL). Le sujet, intitulé « Reconnaissance optique de caractères » (OCR), comporte 16 pages d'énoncé, une annexe de rappels de syntaxe Python et un document réponse de 12 pages ; il est composé de trois parties et de 27 questions :

- **Partie I — Acquisition d'un document** (Q1 à Q3) : taille d'un mot binaire, dimensions et taille mémoire d'une image A4 couleur à 300 ppp, conversion en niveaux de gris et sa complexité, binarisation par seuil ;
- **Partie II — Reconnaissance du document** (Q4 à Q15) : rotation d'image par interpolation bilinéaire, piège de l'arithmétique non signée sur 8 bits, segmentation en lignes par histogramme de pixels noirs, détection automatique de l'orientation (trichotomie), restauration d'image par coupe de graphe (flot maximal, algorithme d'Edmonds-Karp) ;
- **Partie III — Détermination des caractères** (Q16 à Q27) : requêtes SQL sur une base de fontes/caractères/symboles, puis classification d'un caractère inconnu par la méthode des K plus proches voisins (K-NN).

**Limite de la source** : le sujet a été extrait en texte brut, sans OCR des figures : les figures 1 à 14 sont des images. Les quatre propositions de la Q4 figurent dans le texte du document réponse ; les valeurs des pixels de la figure 10 et les étiquettes des graphes des Q11 à Q13 figurent dans le texte de l'énoncé ; pour la figure 14 (Q15), la réponse attendue est conceptuelle. Pour chaque question appuyée sur une figure illisible, la méthode est donnée et la réponse déductible du texte ; aucune valeur non fournie par l'énoncé n'est inventée.

## Partie I — Acquisition d'un document

### Q1
#### Solution

Les entiers de 0 à 255 sont au nombre de 256 = 2^8 : il faut un mot de **8 bits** (un octet) pour coder chaque composante couleur.

$$\\boxed{\\text{taille du mot} = 8\\ \\text{bits}}$$

Une résolution de 300 ppp (pixels par pouce), avec 1 pouce ≈ 2,5 cm, donne 300 / 2,5 = 120 pixels par centimètre. Le format A4 (21 cm × 29,7 cm) donne donc en pixels :

$$\\boxed{21 \\times 120 = 2520\\ \\text{px en largeur}, \\qquad 29{,}7 \\times 120 = 3564\\ \\text{px en hauteur}}$$

soit une image de $p \\times q = 3564 \\times 2520$ pixels. Chaque pixel couleur comporte 3 composantes (R, G, B) codées sur 8 bits chacune, d'où la taille du fichier image :

$$\\boxed{3564 \\times 2520 \\times 3 \\times 8 = 215\\,550\\,720\\ \\text{bits} \\approx 2{,}16 \\times 10^{8}\\ \\text{bits} \\approx 26{,}9\\ \\text{Mo}}$$

### Q2
#### Solution

La fonction `conversion_gris` parcourt une fois chaque pixel de l'image (double boucle sur les $n_0 \\times n_1$ pixels) et effectue un nombre constant d'opérations par pixel (lecture du triplet, moyenne pondérée, écriture) ; l'appel à `initialise` est également en $\\Theta(n_0 n_1)$. D'où :

$$\\boxed{\\text{complexité} = \\Theta(n_0\\, n_1) = \\Theta(n)\\ \\text{avec}\\ n = n_0 n_1\\ \\text{pixels}}$$

### Q3
#### Solution

```python
def binarisation(imgG: array, seuil: int) -> array:
    n0, n1, _ = dimension(imgG)
    img = initialise(n0, n1, 0)
    for i in range(n0):
        for j in range(n1):
            if imgG[i][j] > seuil:      # strictement supérieur au seuil -> blanc
                img[i][j] = 255
            else:
                img[i][j] = 0           # noir
    return img
```

## Partie II — Reconnaissance du document

**II.1 — Rotation de l'image.** On corrige une rotation parasite de l'image scannée en parcourant l'image d'arrivée : pour chaque pixel $(n_i, n_j)$, on retrouve par rotation d'angle $-\\alpha$ le pixel virtuel $(x, y)$ de l'image initiale, dont on calcule la valeur par interpolation bilinéaire entre ses 4 voisins.

### Q4
#### Solution

C'est la **deuxième proposition** (en haut à droite dans le DR) :

```python
def bilineaire(im: array, x: float, y: float) -> int:
    x0 = int(x)
    x1 = x0 + 1
    y0 = int(y)
    y1 = y0 + 1
    a = lineaire(y, y0, y1, im[x0][y0], im[x0][y1])   # 1re ligne (x0), interpolation selon y
    b = lineaire(y, y0, y1, im[x1][y0], im[x1][y1])   # 2e ligne (x1), interpolation selon y
    c = lineaire(x, x0, x1, a, b)                     # interpolation selon x entre a et b
    return int(c)
```

Justification : on interpole d'abord selon $y$ sur chacune des deux lignes $x_0$ et $x_1$ (évolution linéaire entre le pixel de gauche et le pixel de droite de chaque ligne), puis selon $x$ entre les deux valeurs obtenues, exactement comme le décrit l'énoncé. Les trois autres propositions mélangent les indices (par exemple `im[x1][y1]` dans l'interpolation de la première ligne) ou effectuent la dernière interpolation selon la mauvaise coordonnée.

### Q5
#### Solution

```python
from math import pi, cos, sin

def rotation(im: array, angle: float) -> array:
    p, q, _ = dimension(im)
    imr = initialise(p, q, 255)                  # image blanche : hors image -> 255
    angr = angle * pi / 180                      # conversion degrés -> radians
    matR = [[cos(angr), -sin(angr)],             # rotation d'angle -angle (inverse de R(alpha))
            [sin(angr),  cos(angr)]]
    for ni in range(p):
        for nj in range(q):
            x, y = prod_matrice_vecteur(matR, [ni - p//2, nj - q//2])
            x = x + p//2
            y = y + q//2
            if 0 <= x < p and 0 <= y < q:        # point virtuel dans l'image
                imr[ni][nj] = bilineaire(im, x, y)
    return imr
```

Pour chaque pixel $(n_i, n_j)$ de l'image tournée, on applique la rotation d'angle $-\\alpha$ (matrice inverse de celle de l'énoncé) au vecteur centré sur O, ce qui donne les coordonnées $(x, y)$ du pixel virtuel de l'image initiale ; s'il appartient à l'image, on lui affecte sa valeur bilinéaire, sinon le pixel reste blanc (255). (Au bord, si $\\mathrm{int}(x) = p - 1$ ou $\\mathrm{int}(y) = q - 1$, on peut restreindre le test à $x < p-1$, $y < q-1$, ou clamper les indices, pour éviter un dépassement d'indice dans `bilineaire`.)

### Q6
#### Solution

**Intérêt de se contraindre à 8 bits** : chaque pixel (ou composante) tient sur 1 octet, soit un gain mémoire d'un facteur 4 à 8 par rapport à des entiers 32 ou 64 bits (et a fortiori par rapport aux entiers Python de taille arbitraire) ; les images tiennent mieux en cache, les boucles de traitement sont plus rapides, et c'est le format des fichiers image usuels (`uint8`).

**Problème du non signé** : en `uint8`, toute arithmétique est calculée modulo 256. Pour 18 − 23 :

$$\\boxed{18 - 23 \\equiv -5 \\equiv 251 \\pmod{256}}$$

le résultat « déborde » vers le haut : on obtient 251 (quasi blanc) au lieu d'une valeur négative — ou de 0 après écrêtage — là où l'on attendait du noir. C'est ce débordement qui produit la pixellisation de la figure 5. Il faut donc convertir en entier signé (ou en flottant) avant de soustraire, par exemple `int(a) - int(b)` ou un tableau en `int16`/`int32`.

**II.2 — Segmentation.** On découpe l'image binarisée en lignes de texte en construisant l'histogramme du nombre de pixels noirs par ligne, puis en détectant les blocs de valeurs non nulles.

### Q7
#### Solution

```python
def histo_lignes(im: array) -> list:
    n0, n1, _ = dimension(im)
    histo = []
    for i in range(n0):
        cpt = 0
        for j in range(n1):
            if im[i][j] == 0:               # pixel noir
                cpt = cpt + 1
        histo.append(cpt)
    return histo
```

La liste renvoyée contient, pour chaque ligne $i$, le nombre de pixels noirs de cette ligne (sans utiliser `count`).

### Q8
#### Solution

```python
def detecter_lignes(liste: list) -> list:
    lignes = []
    i = 0
    deb = -1                     # -1 tant qu'on parcourt des lignes sans pixel noir
    while i < len(liste):
        if liste[i] != 0 and deb == -1:      # début d'un bloc : premier élément non nul
            deb = i
        elif liste[i] == 0 and deb != -1:    # fin d'un bloc : premier 0 après le bloc
            lignes.append([deb, i - 1])
            deb = -1
        i = i + 1
    if deb != -1:                # bloc non refermé en fin de liste
        lignes.append([deb, len(liste) - 1])
    return lignes
```

La fonction renvoie la liste des couples `[début, fin]` des suites de lignes contenant des pixels noirs, par exemple `[[8, 36], [38, 64], …]` comme annoncé dans l'énoncé. (Avec la variante où la fin d'un bloc est l'indice du 0 séparateur, deux blocs accolés partagent cet indice, comme `[73, 102]` et `[102, 132]` dans l'exemple de l'énoncé.)

### Q9
#### Solution

**Nom de la méthode** : c'est la **trichotomie** — recherche du maximum d'une fonction unimodale (un seul maximum, pas d'extremum local) sur un intervalle, variante de la dichotomie pour l'optimisation sans dérivée.

**Terminaison** : à chaque itération, le nouvel intervalle de recherche — $[a, c]$, $[c, b]$ ou $[ac, cb]$ selon que le maximum est en $ac$, $c$ ou $cb$ — a pour longueur la moitié de celle de $[a, b]$. Après $k$ itérations, la longueur de l'intervalle vaut $(b-a)/2^k$. La boucle s'arrête dès que $(b-a)/2^k \\le \\varepsilon$, ce qui arrive toujours puisque $2^k \\to +\\infty$ ; le nombre d'itérations est donc fini :

$$\\boxed{k = \\left\\lceil \\log_2 \\frac{b-a}{\\varepsilon} \\right\\rceil \\ \\text{au plus}}$$

Le nombre d'évaluations de `nb_zeros` est ainsi $O(\\log((b-a)/\\varepsilon))$ : **l'algorithme termine**.

### Q10
#### Solution

```python
def rotation_auto(im: array, a: float, b: float) -> array:
    c = (a + b) / 2
    fc = nb_zeros(im, c)
    while b - a > 0.1:                        # epsilon = 0,1 degré
        ac = (a + c) / 2
        fac = nb_zeros(im, ac)
        cb = (c + b) / 2
        fcb = nb_zeros(im, cb)
        maxi = max(fac, fc, fcb)
        if fac == maxi:                       # maximum en ac : nouvel intervalle [a, c]
            b = c
            c = ac
            fc = fac
        elif fc == maxi:                      # maximum en c : nouvel intervalle [ac, cb]
            a = ac
            b = cb                            # (le milieu de [ac, cb] est c : c et fc inchangés)
        else:                                 # maximum en cb : nouvel intervalle [c, b]
            a = c
            c = cb
            fc = fcb
    return rotation(im, (b + a) / 2)
```

(La fonction auxiliaire `nb_zeros` du DR appelle `histo_ligne` ; il s'agit de `histo_lignes`, définie en Q7.)

**II.3 — Restauration d'image.** La méthode du flot maximal (coupe minimale) sur un graphe de l'image permet de binariser proprement une image bruitée, en remplacement d'un seuillage global mal réglé.

### Q11
#### Solution

Le graphe comporte 11 sommets : la source $S$, le puits $P$, et les 9 pixels de l'image 3×3 numérotés et valués :

```text
1(0)     2(210)   3(190)
4(20)    5(100)   6(200)
7(10)    8(5)     9(255)
```

- **arêtes de voisinage** : entre pixels 4-adjacents de la grille, capacité 5 dans chaque sens : 1-2, 2-3, 4-5, 5-6, 7-8, 8-9 (horizontalement) et 1-4, 4-7, 2-5, 5-8, 3-6, 6-9 (verticalement) ;
- **arêtes terminales** : $S \\to i$ de capacité $v_i$ (valeur du pixel $i$) et $i \\to P$ de capacité $255 - v_i$.

| arc | S→1 | S→2 | S→3 | S→4 | S→5 | S→6 | S→7 | S→8 | S→9 |
|---|---|---|---|---|---|---|---|---|---|
| capacité | 0 | 210 | 190 | 20 | 100 | 200 | 10 | 5 | 255 |

| arc | 1→P | 2→P | 3→P | 4→P | 5→P | 6→P | 7→P | 8→P | 9→P |
|---|---|---|---|---|---|---|---|---|---|
| capacité | 255 | 45 | 65 | 235 | 155 | 55 | 245 | 250 | 0 |

### Q12
#### Solution

Partie supérieure de la matrice des capacités, lignes et colonnes ordonnées S, 1, …, 9, P (0 = pas d'arête ; la diagonale et la partie inférieure sont nulles) :

$$
\\begin{pmatrix}
0 & 0 & 210 & 190 & 20 & 100 & 200 & 10 & 5 & 255 & 0\\\\
0 & 0 & 5 & 0 & 5 & 0 & 0 & 0 & 0 & 0 & 255\\\\
0 & 0 & 0 & 5 & 0 & 5 & 0 & 0 & 0 & 0 & 45\\\\
0 & 0 & 0 & 0 & 0 & 0 & 5 & 0 & 0 & 0 & 65\\\\
0 & 0 & 0 & 0 & 0 & 5 & 0 & 5 & 0 & 0 & 235\\\\
0 & 0 & 0 & 0 & 0 & 0 & 5 & 0 & 5 & 0 & 155\\\\
0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 5 & 55\\\\
0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 5 & 0 & 245\\\\
0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 5 & 250\\\\
0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0\\\\
0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0
\\end{pmatrix}
$$

La ligne S contient les valeurs des pixels (capacités des arcs S→i), la colonne P contient les compléments à 255 (capacités des arcs i→P), et les arêtes de voisinage entre pixels 4-adjacents valent 5 (symétriques : 5 aussi en partie inférieure).

### Q13
#### Solution

Graphe de l'extrait du DR : arcs S→1 (cap. 0), S→2 (210), S→4 (20), 1→2 (5), 2→1 (5), 1→P (255), 2→P (45), 4→P (235). Algorithme d'Edmonds-Karp, à partir du flot nul : à chaque étape, on choisit un plus court chemin de S à P dans le graphe résiduel (moins d'arcs possible) et on augmente le flot du minimum des capacités résiduelles du chemin.

| étape | chemin choisi | augmentation $a$ | flot total |
|---|---|---|---|
| 1 | S → 2 → P | $\\min(210, 45) = 45$ | 45 |
| 2 | S → 4 → P | $\\min(20, 235) = 20$ | 65 |
| 3 | S → 2 → 1 → P | $\\min(165, 5, 255) = 5$ | 70 |

Mises à jour du graphe résiduel : après l'étape 1, S→2 = 165 et 2→P = 0 ; après l'étape 2, S→4 = 0 et 4→P = 215 ; après l'étape 3, S→2 = 160, 2→1 = 0 et 1→P = 250 (les arcs inverses apparaissent : 2→S, P→2, 4→S, P→4, 1→2, P→1).

Étape 4 : plus de chemin de S à P dans le graphe résiduel (S→1 et S→4 sont saturés ; depuis 2, les arcs 2→P et 2→1 sont saturés) : l'algorithme termine.

$$\\boxed{\\text{flot maximal} = 45 + 20 + 5 = 70}$$

### Q14
#### Solution

Dans le graphe résiduel final, les sommets accessibles depuis S par des arcs non saturés sont S et 2 (S→2 = 160 > 0) :

$$\\boxed{A = \\{S, 2\\}, \\qquad B = \\{1, 4, P\\}}$$

La capacité de la coupe, somme des capacités des arcs orientés de A vers B, vaut :

$$\\boxed{c(S\\to 1) + c(S\\to 4) + c(2\\to 1) + c(2\\to P) = 0 + 20 + 5 + 45 = 70}$$

On retrouve bien la valeur du flot maximal de la Q13 : c'est le **théorème flot maximal = coupe minimale**.

### Q15
#### Solution

$A$ est l'ensemble constitué de la source $S$ et de tous les sommets atteints depuis S par des arcs non saturés du graphe résiduel (côté source de la coupe minimale) ; $B$ contient le puits $P$ et tous les autres sommets. D'après la dernière ligne de `graph_cut` (`img2 = int_(logical_not(sgm))`), les pixels du segment de la source reçoivent la valeur 0 et les autres la valeur 255 : l'image restituée est binaire.

Comme les arcs terminaux ont pour capacités $S \\to i = v_i$ et $i \\to P = 255 - v_i$, la coupe minimale regroupe du côté de la source les pixels clairs (fortement liés à S) et du côté du puits les pixels sombres (fortement liés à P) : **A correspond au fond clair, B au trait du caractère**. Les arcs de voisinage, de capacité fixe 5, lissent la frontière de la coupe et reclassent les pixels de bruit isolés (un point sombre au milieu du fond, ou un point clair au milieu du trait, coûte moins cher à réaffecter qu'à conserver). Résultat (figure 14) : une image binaire nette, où le caractère est nettement séparé du fond — le bruit de scan a été absorbé par la coupe.

## Partie III — Détermination des caractères

**III.1 — Analyse de la base de données de caractères.** Trois tables : SYMBOLES(id, label, catégorie), FONTES(id, nom, famille, taille, graisse, style), CARACTERES(id, id_symbole, id_fonte, fichier).

### Q16
#### Solution

```sql
SELECT id
FROM FONTES
WHERE nom = 'Zurich'
  AND style = 'romain'
  AND taille BETWEEN 10 AND 16;
```

### Q17
#### Solution

```sql
SELECT c.fichier
FROM CARACTERES c
JOIN SYMBOLES s ON c.id_symbole = s.id
WHERE s.label = 'A';
```

(On peut aussi écrire la jointure en produit cartésien avec `WHERE c.id_symbole = s.id AND s.label = 'A'`, ou une sous-requête `WHERE id_symbole = (SELECT id FROM SYMBOLES WHERE label = 'A')`.)

### Q18
#### Solution

```sql
SELECT s.label, COUNT(*) AS nb
FROM CARACTERES c
JOIN SYMBOLES s ON c.id_symbole = s.id
JOIN FONTES f ON c.id_fonte = f.id
WHERE f.nom = 'Zurich'
  AND f.style = 'romain'
  AND f.taille BETWEEN 10 AND 16
GROUP BY s.label;
```

**III.2 — Classification automatique des caractères (K plus proches voisins).** Un caractère à identifier est comparé à toutes les images de référence ; on retient les K plus petites distances et le symbole majoritaire parmi ces voisins.

### Q19
#### Solution

Pour `nomFichier = "Zurich Light BT_majuscules18_10.png"` :

- `car = nomFichier.split('_')` → `['Zurich Light BT', 'majuscules18', '10.png']`
- `num = car[2].split('.')[0]` → `'10'`
- `var = car[1][:len(car[1]) - 2]` → `'majuscules'` (on retire les 2 derniers caractères, c'est-à-dire la taille '18')
- `ind = categories.index('majuscules')` → `0`
- retour : `symboles[0][int('10')]`, soit la 11ᵉ lettre (indice 10) de `"ABCDEFGHIJKLMNOPQRSTUVWXYZ"` :

$$\\boxed{\\text{la fonction renvoie } \\texttt{'K'}}$$

### Q20
#### Solution

```python
def lire_donnees_ref(fichiers_car_ref: list) -> dict:
    carac_ref = {}
    for nomFichier in fichiers_car_ref:
        symbole = lire_symbole_fichier(nomFichier)
        img = imread(nomFichier)
        if symbole not in carac_ref:
            carac_ref[symbole] = []
        carac_ref[symbole].append(img)
    return carac_ref
```

Le dictionnaire renvoyé associe à chaque symbole (clé) la liste des tableaux `array` de ses images de référence.

### Q21
#### Solution

```python
from math import sqrt

def distance(im1: array, im2: array) -> float:
    n0, n1, _ = dimension(im1)
    d = 0.0
    for i in range(n0):
        for j in range(n1):
            d = d + (im1[i][j] - im2[i][j]) ** 2
    return sqrt(d)
```

C'est la distance euclidienne pixel à pixel entre les deux images (supposées de mêmes dimensions).

### Q22
#### Solution

```python
def calcul_distances(carac_ref: dict, carac_test: array) -> dict:
    distances = {}
    for symbole in carac_ref:
        distances[symbole] = []
        for img in carac_ref[symbole]:
            distances[symbole].append(distance(img, carac_test))
    return distances
```

### Q23
#### Solution

En se plaçant dans le pire des cas, on peut trier les $n$ distances avec le **tri fusion** (*merge sort*), dont la complexité est garantie dans tous les cas :

$$\\boxed{\\Theta(n \\log n)}$$

(Le tri par tas convient également ; le tri rapide a un pire cas en $O(n^2)$.)

### Q24
#### Solution

Les trois zones complétées :

```python
def Kvoisins(distances: dict, K: int) -> list:
    voisins = [(float("inf"), "") for k in range(K)]
    for lettre in distances:
        d = distances[lettre]
        for j in range(len(d)):                           # zone 1
            if d[j] < voisins[-1][0]:                     # zone 2
                k = len(voisins) - 1
                while k > 0 and voisins[k-1][0] > d[j]:   # zone 3
                    voisins[k] = voisins[k-1]
                    k = k - 1
                voisins[k] = [d[j], lettre]
    return voisins
```

La liste `voisins` est maintenue triée par distance croissante et contient, à la fin, les K plus petites distances accompagnées de leur symbole.

### Q25
#### Solution

Pour chacune des $n$ distances parcourues, l'insertion dans la liste de taille K coûte au pire K décalages (cas où la nouvelle distance est la plus petite des K+1) :

$$\\boxed{\\text{complexité pire cas} = \\Theta(n\\, K)}$$

Comparaison avec un tri classique en $\\Theta(n \\log n)$ : avec $n$ grand (par exemple $n = 320 \\times 79 = 25\,280$ images de référence) et $K \\le 5$, on obtient $nK \\approx 1{,}3 \\times 10^5$ opérations contre $n \\log_2 n \\approx 3{,}7 \\times 10^5$ pour un tri complet : **la liste de taille K construite par insertion est nettement plus efficace**, d'autant que $K \\ll \\log n$.

### Q26
#### Solution

```python
def symbole_majoritaire(voisins: list) -> str:
    compte = {}
    for d, lettre in voisins:
        compte[lettre] = compte.get(lettre, 0) + 1
    return max(compte, key=compte.get)
```

On compte les occurrences de chaque symbole parmi les K voisins et l'on renvoie le symbole majoritaire (le vote majoritaire du K-NN).

### Q27
#### Solution

- Base de 79 images (une seule fonte, une image par symbole) : le texte « Beauté, » est lu « Bssi!-, » — la reconnaissance échoue presque complètement : une base aussi pauvre (une seule fonte) ne représente pas la variabilité des caractères.
- Base de 40 × 79 images (40 fontes proches de celle du texte) : « Bsauté, » — nette amélioration, mais il reste des confusions (le « e » est pris pour un « s »).
- Base de 320 × 79 images (40 fontes × 8 tailles) : « Beauté, » — le mot est reconnu exactement.
- K = 1 ou K = 4 : résultats identiques dans ce tableau ; le paramètre K influe peu lorsque la base est riche.

**Conclusion** : la performance du K-NN dépend d'abord de la richesse et de la représentativité de la base d'apprentissage (diversité des fontes et des tailles) ; avec une base suffisante, un petit K (1 à 4) suffit.

## Bilan

- **Partie I (acquisition)** : une composante couleur se code sur 8 bits ; une image A4 à 300 ppp fait 2520 × 3564 pixels, soit ≈ 2,16 × 10^8 bits en couleur (3 composantes × 8 bits) ; conversion en niveaux de gris en Θ(p q) ; binarisation par seuil (255 si strictement supérieur au seuil).
- **Partie II (reconnaissance du document)** : rotation par interpolation bilinéaire (on parcourt l'image d'arrivée, on applique la rotation inverse au vecteur centré, on teste l'appartenance à l'image, pixel hors image = 255) ; `uint8` = gain mémoire (1 octet/pixel) mais débordement modulo 256 (18 − 23 → 251), d'où la pixellisation ; segmentation par histogramme des pixels noirs par ligne et détection des blocs [début, fin] ; orientation automatique par trichotomie, en O(log((b−a)/ε)) évaluations, l'intervalle étant divisé par 2 à chaque itération ; restauration par coupe de graphe : n+2 sommets, arcs de voisinage de capacité 5, arcs terminaux v(i) et 255 − v(i), flot maximal par Edmonds-Karp (exemple du DR : flot 70 = coupe {S, 2} | {1, 4, P}), théorème flot maximal = coupe minimale.
- **Partie III (détermination des caractères)** : SQL (SELECT / WHERE / BETWEEN, jointures, GROUP BY + COUNT) ; K-NN : distance euclidienne pixel à pixel, dictionnaire symbole → liste de distances, extraction des K plus petites par liste triée de taille K en Θ(n K) — nettement mieux qu'un tri complet en Θ(n log n) quand n est grand et K ≤ 5 — puis vote majoritaire ; la richesse de la base (fontes × tailles) est décisive pour la qualité de la reconnaissance.
- **Limites** : les figures 1 à 14 du sujet sont des images non OCRisées ; les questions qui s'y appuient (Q4, Q11 à Q13, Q15) ont été traitées à partir des étiquettes textuelles du document réponse et de la méthode ; la revue détaille ces limites.

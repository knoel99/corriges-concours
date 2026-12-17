# CCINP PSI — Informatique 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de la filière PSI du concours CCINP, session 2015 (PSIIN07, durée 3 h, calculatrices et documentation extérieure interdites ; 12 pages dont 3 pages d'annexes). Le sujet, « Robot Evolap — Suivi d'instrument chirurgical », porte sur le programme de suivi d'un instrument chirurgical par le robot laparoscopique EVOLAP (UCL) : définition d'une fenêtre (motif) dans l'image, recherche de ce motif dans l'image suivante par la méthode de Lucas-Kanade, vérifications des points obtenus, puis calcul de la nouvelle fenêtre (translation + homothétie) pour le pilotage des moteurs.

Le sujet peut être traité en **Python** ou en **Scilab** ; ce corrigé est rédigé en **Python** (avec `from numpy import *`, indices de tableaux commençant à 0), conformément à l'annexe V.1. Convention d'indexation retenue (celle de l'énoncé) : pour une image en niveaux de gris `image`, `image[x, y]` désigne le pixel de colonne `x` et de ligne `y`, avec `x` dans `[0, 799]` et `y` dans `[0, 599]` (origine en haut à gauche).

**Découpage** — 21 questions : partie II « Définition du motif » (Q1–Q3 : saisie et vérification de la fenêtre, requête SQL) ; partie III « Pilotage des moteurs » (Q4 : centre de la fenêtre) ; partie IV « Recherche d'un motif dans une image » (Q5–Q21 : mémoire et conversion en niveaux de gris, extraction des pixels d'intérêt, méthode de Lucas-Kanade et moindres carrés, algorithme complet, vérifications aller-retour et médiane, corrélation croisée `matchTemplate`, adaptation de `determine_fenetre` et lecture de commentaires). L'annexe V rappelle les syntaxes (V.1), documente `matchTemplate` (V.2) et fournit la fonction `determine_fenetre` (V.3).

**Limite de la source** : les figures 1 et 2 sont des images non OCRisées ; le texte de l'énoncé décrit cependant entièrement la méthode (fenêtre, pixels d'intérêt, patch), aucune valeur chiffrée n'est lue sur ces figures.

## Partie II — Définition du motif à suivre dans l'image

### Q1
#### Solution
La fonction `demande_fenetre()` interroge l'utilisateur quatre fois via `demande_valeur(text)` (qui renvoie déjà un entier) et renvoie la liste des quatre valeurs :

```python
def demande_fenetre():
    Px = demande_valeur("Abscisse x du coin superieur gauche (pixel) :")
    Py = demande_valeur("Ordonnee y du coin superieur gauche (pixel) :")
    L  = demande_valeur("Largeur L de la fenetre (pixels) :")
    H  = demande_valeur("Hauteur H de la fenetre (pixels) :")
    return [Px, Py, L, H]
```

Dans le programme principal, le retour est nommé `fenetre` :

```python
fenetre = demande_fenetre()
```

### Q2
#### Solution
En Python, les pixels vont de `[0,0]` à `[image_width-1, image_height-1]` (ici `[799,599]`). La fenêtre `[Px, Py, L, H]` est entièrement dans l'image si et seulement si `Px >= 0`, `Py >= 0`, `Px + L <= image_width` et `Py + H <= image_height` (le pixel le plus à droite de la fenêtre est `Px + L - 1`, qui doit valoir au plus `image_width - 1`, d'où `Px + L <= image_width`) :

```python
def verification_fenetre(image_width, image_height, fenetre):
    Px, Py, L, H = fenetre
    return (Px >= 0) and (Py >= 0) and (Px + L <= image_width) and (Py + H <= image_height)
```

La fonction renvoie `True` si la fenêtre est définie correctement (entièrement dans l'image), `False` sinon.

### Q3
#### Solution
La jointure relie chaque définition à son instrument (`D.mid = I.id`) ; le filtre sélectionne l'instrument « pince » et la projection renvoie les noms de toutes ses images :

```sql
SELECT D.filename
FROM INSTRUMENTS AS I
JOIN DEFINITIONS AS D ON D.mid = I.id
WHERE I.name = "pince";
```

Forme équivalente avec produit cartésien : `SELECT DEFINITIONS.filename FROM INSTRUMENTS, DEFINITIONS WHERE INSTRUMENTS.name = "pince" AND DEFINITIONS.mid = INSTRUMENTS.id;`

## Partie III — Pilotage des moteurs pour déplacer la caméra

### Q4
#### Solution
Le centre de la fenêtre `fenetre = [Px, Py, L, H]` est le milieu de sa diagonale :

$$C_x = P_x + \frac{L}{2}$$

$$C_y = P_y + \frac{H}{2}$$

```python
def centre(fenetre):
    Px, Py, L, H = fenetre
    return [Px + L/2, Py + H/2]
```

## Partie IV — Recherche d'un motif dans une image

### Q5
#### Solution
Chaque pixel d'une couche prend ses valeurs dans $\{0, \dots, 255\}$, soit 256 valeurs : il se code sur **8 bits = 1 octet** ($2^8 = 256$). Le tableau `imagecolor` a pour dimensions $3 \times m \times n$ avec $m = 800$ et $n = 600$, d'où :

$$N = 3 \times 800 \times 600 \times 1\ \text{octet} = 1\,440\,000\ \text{octets}$$

$$\boxed{N = 1{,}44\ \text{Mo} \;\approx\; 1{,}37\ \text{Mio}}$$

### Q6
#### Solution
Pour chaque pixel $(x, y)$, on calcule le minimum et le maximum des trois couches, puis la moyenne de ces deux valeurs, arrondie à l'entier inférieur pour rester un entier de $[0, 255]$ :

```python
def grayscale(imagecolor):
    image = zeros((image_width, image_height), dtype=int)   # image[x, y]
    for x in range(image_width):
        for y in range(image_height):
            mini = min(imagecolor[0, x, y], imagecolor[1, x, y], imagecolor[2, x, y])
            maxi = max(imagecolor[0, x, y], imagecolor[1, x, y], imagecolor[2, x, y])
            image[x, y] = (mini + maxi)//2
    return image
```

L'image renvoyée `image` est un tableau à deux dimensions de taille $800 \times 600$ (premier indice $x$, second indice $y$), à valeurs entières comprises entre 0 et 255.

### Q7
#### Solution
Les `numM` × `numN` points sont équirépartis sur la fenêtre, bords inclus : le point d'indices $(i, j)$ a pour coordonnées :

$$x_i = P_x + i\,\frac{L-1}{\text{numM}-1}$$

$$y_j = P_y + j\,\frac{H-1}{\text{numN}-1}$$

La division par `numM - 1` (resp. `numN - 1`) explique pourquoi les cas `numM = 1` ou `numN = 1` sont exclus. Le parcours se fait de haut en bas puis de gauche à droite (boucle externe sur $j$, interne sur $i$), et le tableau renvoyé est plat :

```python
def construction_coordonnees_pts(fenetre, numM, numN):
    Px, Py, L, H = fenetre
    pts = []
    for j in range(numN):            # de haut en bas
        for i in range(numM):        # de gauche a droite
            x = Px + i*(L - 1)/(numM - 1)
            y = Py + j*(H - 1)/(numN - 1)
            pts.append(int(round(x)))
            pts.append(int(round(y)))
    return pts
```

`pts = [P1x, P1y, P2x, P2y, ...]` contient $2 \times \text{numM} \times \text{numN}$ entiers.

### Q8
#### Solution
En notant `imgI[x, y]` la valeur du pixel de colonne `x` et de ligne `y`, et en excluant les bords de l'image (pour pouvoir faire des variations de ±1 pixel des deux côtés), on approche les dérivées spatiales par **différences finies centrées** et la dérivée temporelle par la différence entre les deux images :

$$I_x \approx \frac{\texttt{imgI}[u_x+1, u_y] - \texttt{imgI}[u_x-1, u_y]}{2}$$

$$I_y \approx \frac{\texttt{imgI}[u_x, u_y+1] - \texttt{imgI}[u_x, u_y-1]}{2}$$

$$I_t \approx \frac{\texttt{imgJ}[u_x, u_y] - \texttt{imgI}[u_x, u_y]}{dt}$$

Le produit $I_t\,dt$ vaut donc directement :

$$I_t\,dt \approx \texttt{imgJ}[u_x, u_y] - \texttt{imgI}[u_x, u_y]$$

### Q9
#### Solution
Le patch de taille `patch_size` (impaire) centré sur `P = [Px, Py]` est l'ensemble des `patch_size`² points de coordonnées $(P_x + i,\, P_y + j)$ avec $i, j \in \{-d, \dots, d\}$ et $d = \text{patch\_size}//2$, parcourus de haut en bas puis de gauche à droite :

```python
def creation_patch(P, patch_size):
    Px, Py = P
    d = patch_size//2               # patch_size impair
    patch = []
    for j in range(-d, d + 1):      # de haut en bas
        for i in range(-d, d + 1):  # de gauche a droite
            patch.append(Px + i)
            patch.append(Py + j)
    return patch
```

Pour `patch_size = 5`, `patch` contient 50 entiers (25 points), le point central étant `P`.

### Q10
#### Solution
Pour chaque pixel du patch, `calc_LK_terms(pixP, imgI, imgJ)` fournit $(I_x, I_y, I_t\,dt)$ ; l'équation de stationnarité $I_x\,dx + I_y\,dy = -I_t\,dt$ donne une ligne de `A` et une entrée de `b` :

```python
def calc_Ab(imgI, imgJ, patch):
    n = len(patch)//2                          # = patch_size^2
    A = zeros((n, 2))
    b = zeros((n, 1))
    for k in range(n):
        pixP = [patch[2*k], patch[2*k + 1]]
        Ix, Iy, Itdt = calc_LK_terms(pixP, imgI, imgJ)
        A[k, 0] = Ix
        A[k, 1] = Iy
        b[k, 0] = -Itdt
    return A, b
```

`A` est de taille $(\text{patch\_size}^2) \times 2$ et `b` de taille $(\text{patch\_size}^2) \times 1$ ; le système s'écrit $A \cdot d = b$ avec $d = [dx, dy]$.

### Q11
#### Solution
Le système $A\,d = b$ (25 équations à 2 inconnues) n'a généralement pas de solution exacte ; on résout au sens des moindres carrés le système normal $A^T A\, d = A^T b$ (système 2×2), en détaillant chaque étape sans solveur interne :

```python
def resoud_LK(A, b):
    n = len(A)
    # etape 1 : M = A^T A, matrice 2x2 (m00, m01, m10, m11)
    m00 = m01 = m10 = m11 = 0.0
    for k in range(n):
        m00 += A[k, 0]*A[k, 0]
        m01 += A[k, 0]*A[k, 1]
        m10 += A[k, 1]*A[k, 0]
        m11 += A[k, 1]*A[k, 1]
    # etape 2 : v = A^T b, vecteur 2x1
    v0 = v1 = 0.0
    for k in range(n):
        v0 += A[k, 0]*b[k, 0]
        v1 += A[k, 1]*b[k, 0]
    # etape 3 : determinant de M (inversibilite supposee, non verifiee)
    det = m00*m11 - m01*m10
    # etape 4 : inversion manuelle de M, puis d = M^{-1} v
    dx = ( m11*v0 - m01*v1)/det
    dy = (-m10*v0 + m00*v1)/det
    return dx, dy
```

Avec $M = A^T A$ et $v = A^T b$ :

$$M = \begin{pmatrix} \sum_k I_{x,k}^2 & \sum_k I_{x,k} I_{y,k} \\ \sum_k I_{x,k} I_{y,k} & \sum_k I_{y,k}^2 \end{pmatrix}$$

$$v = \begin{pmatrix} -\sum_k I_{x,k}\, I_{t,k}\,dt \\ -\sum_k I_{y,k}\, I_{t,k}\,dt \end{pmatrix}$$

$$\det M = m_{00} m_{11} - m_{01} m_{10}$$

$$dx = \frac{m_{11} v_0 - m_{01} v_1}{\det M}$$

$$dy = \frac{-m_{10} v_0 + m_{00} v_1}{\det M}$$

### Q12
#### Solution
Pour chaque point de `pts`, on construit le patch, on calcule `A` et `b`, on résout par moindres carrés, et on ajoute le déplacement arrondi à la partie entière :

```python
def recherche_points(imgI, imgJ, pts):
    patch_size = 5
    n = len(pts)//2
    fpts = []
    for k in range(n):
        P = [pts[2*k], pts[2*k + 1]]
        patch = creation_patch(P, patch_size)
        A, b = calc_Ab(imgI, imgJ, patch)
        dx, dy = resoud_LK(A, b)
        fpts.append(int(P[0] + dx))   # partie entiere
        fpts.append(int(P[1] + dy))
    return fpts
```

`fpts` a le même format plat que `pts` : $[P'_{1x}, P'_{1y}, P'_{2x}, P'_{2y}, \dots]$.

### Q13
#### Solution
Limites de l'algorithme proposé :

- **petit déplacement** : la linéarisation suppose un déplacement de quelques pixels entre deux images consécutives ; au-delà, les dérivées évaluées uniquement en $u$ ne suffisent plus ;
- **stationnarité de la fonctionnelle** : tout changement d'éclairage, reflet ou ombre invalide l'hypothèse $I(t)[u] = I(t+dt)[v]$ ;
- **vitesse constante** entre $t$ et $t+dt$ ;
- **texture de la scène** : sur une zone uniforme (gradients spatiaux nuls), la matrice $A^T A$ est singulière (problème d'ouverture) et la résolution échoue ou est arbitraire ;
- **bords de l'image** : le patch 5×5 doit être complet autour du point (cas exclus par hypothèse) ;
- **rotation et changement d'échelle du motif** non pris en compte : seule la translation est estimée par point ;
- **points aberrants** (occlusions, objets mobiles) : d'où les vérifications de la partie IV.4.

### Q14
#### Solution
Aller-retour : on calcule les points trouvés dans `imgJ`, puis on réapplique la même recherche en repartant de `imgJ` vers `imgI` ; le point est conservé si l'on retombe exactement sur lui :

```python
pts  = construction_coordonnees_pts(fenetre, numM, numN)
fpts = recherche_points(imgI, imgJ, pts)     # aller  : imgI -> imgJ
bpts = recherche_points(imgJ, imgI, fpts)    # retour : imgJ -> imgI
n = len(pts)//2
statut = []
for k in range(n):
    if (bpts[2*k] == pts[2*k]) and (bpts[2*k + 1] == pts[2*k + 1]):
        statut.append(True)
    else:
        statut.append(False)
```

`statut` est un tableau de `n` booléens : `statut[k] = True` si le point $P_k$ de `imgI` donne $P'_k$ dans `imgJ`, qui redonne exactement $P_k$ dans `imgI`.

### Q15
#### Solution
`calcul1(points1, points2)` calcule, pour chaque paire de points correspondants, la **distance euclidienne** entre le point de `points1` et le point de `points2` de même rang :

$$d_k = \sqrt{\left(x_k^{(1)} - x_k^{(2)}\right)^2 + \left(y_k^{(1)} - y_k^{(2)}\right)^2}$$

Les tranches `points1[0::2]` et `points1[1::2]` sont respectivement les abscisses et les ordonnées. La fonction renvoie un **tableau (array numpy) unidimensionnel de flottants, de taille `len(points1)//2`** : une distance par point.

### Q16
#### Solution
On trie une copie du tableau par **tri par insertion**, puis on renvoie l'élément central (la longueur `n` est supposée impaire) :

```python
def mediane(a):
    n = len(a)
    t = list(a)
    for i in range(1, n):                  # tri par insertion
        cle = t[i]
        j = i - 1
        while (j >= 0) and (t[j] > cle):
            t[j + 1] = t[j]
            j = j - 1
        t[j + 1] = cle
    return t[n//2]                         # n impair : element central
```

### Q17
#### Solution
Algorithme utilisé : **tri par insertion**. Nombre de comparaisons :

- meilleur cas (tableau déjà trié) : $n-1$ comparaisons, soit $C_{\min} = O(n)$ ;
- pire cas (tableau trié en sens inverse) : $\sum_{i=1}^{n-1} i = \frac{n(n-1)}{2}$ comparaisons, soit

$$C_{\max} = O(n^2)$$

### Q18
#### Solution
On conserve les points de `pts` qui passent le premier critère (`statut[k] == True`) et dont la distance de déplacement `calcul1(pts, fpts)[k]` est inférieure ou égale à la médiane de ces distances :

```python
def verification_pts(pts, fpts, statut):
    n = len(pts)//2
    dist = calcul1(pts, fpts)              # distances de deplacement
    med = mediane(list(dist))              # n impair, valeurs strictement positives
    nouveaux_pts = []
    for k in range(n):
        if statut[k] and (dist[k] <= med):
            nouveaux_pts.append(pts[2*k])
            nouveaux_pts.append(pts[2*k + 1])
    return nouveaux_pts
```

### Q19
#### Solution
Pour chaque point retenu, on extrait le **template** (patch de `imgI` autour du point initial) et une **zone de recherche** élargie autour du point trouvé dans `imgJ`, puis on calcule la corrélation croisée normée avec `matchTemplate` :

```python
import cv2
d = patch_size//2
marge = 10
for k in range(len(nouveaux_pts)//2):
    Pi = [pts[2*k], pts[2*k + 1]]                     # point dans imgI
    Pj = [nouveaux_pts[2*k], nouveaux_pts[2*k + 1]]   # point trouve dans imgJ
    patch = creation_patch(Pi, patch_size)            # coordonnees du patch
    templ = imgI[Pi[0]-d:Pi[0]+d+1, Pi[1]-d:Pi[1]+d+1]
    zone  = imgJ[Pj[0]-d-marge:Pj[0]+d+1+marge, Pj[1]-d-marge:Pj[1]+d+1+marge]
    result = cv2.matchTemplate(zone, templ, cv2.CV_TM_CCORR_NORMED)
    (min_val, max_val, min_loc, max_loc) = cv2.minMaxLoc(result)
```

`matchTemplate` renvoie `result`, une **carte de résultats en flottants 32 bits, à un seul canal, de taille $(W-w+1) \times (H-h+1)$** si `zone` est de taille $W \times H$ et `templ` de taille $w \times h$ : la valeur en chaque position est la corrélation croisée normée entre le template et la portion de l'image qu'il recouvre. Pour `CV_TM_CCORR_NORMED`, la meilleure correspondance est le **maximum global** de `result`, lu par `minMaxLoc` (`max_val`, à la position `max_loc`) ; `max_val` vaut au plus 1 (1 = superposition parfaite). La position affinée du point dans `imgJ` s'obtient en translatant l'origine de `zone` de `max_loc`.

### Q20
#### Solution
Dans `determine_fenetre(bb0, pt0, pt1)`, la fenêtre `bb0` suit la **même** convention `[x, y, w, h]` que `fenetre` (et la fenêtre renvoyée `bb1` aussi), mais les points sont stockés **différemment** : `pt0` et `pt1` sont des **listes de paires** (`pt0[i][0]`, `pt0[i][1]`), alors que le programme principal manipule des **tableaux plats** `pts = [x1, y1, x2, y2, ...]`. Il faut donc convertir les points avant l'appel, sans réécrire la fonction :

```python
n = len(pts)//2
pt0 = [[pts[2*k], pts[2*k + 1]] for k in range(n)]
pt1 = [[fpts[2*k], fpts[2*k + 1]] for k in range(n)]
[fenetre, shift] = determine_fenetre(fenetre, pt0, pt1)
```

La fonction renvoie `[bb1, shift]` : `bb1 = [x1, y1, w, h]` est directement réutilisable comme nouvelle `fenetre`, et `shift` est le facteur de grossissement. (Remarque : `mediane` exige un nombre impair de points ; dans la version Scilab de l'annexe V.3, `dist0` devrait être dimensionné à `nPts*(nPts-1)/2` et non `nPts`, la double boucle produisant une valeur par paire $i < j$.)

### Q21
#### Solution
- **com1** : boucle calculant le déplacement élémentaire $(ofx, ofy)$ de chaque point entre l'image précédente (`pt0`) et l'image courante (`pt1`) ;
- **com2** : `dx`, `dy` = médianes des déplacements = **translation globale** du motif entre les deux images ;
- **com3** : double boucle sur les paires de points calculant les rapports de distances `temp1/temp0` ; `shift` = médiane de ces rapports = **facteur de grossissement** (homothétie) ;
- **com4** : `s0`, `s1` = demi-élargissements de la fenêtre (en largeur et en hauteur) dus à l'homothétie de facteur `shift` ;
- **com5** : nouvelles coordonnées de la fenêtre : translation de $(dx, dy)$ et élargissement de $(s0, s1)$ ; `w`, `h` = nouvelles largeur et hauteur ;
- **com6** : arrondi à l'entier des coordonnées et construction de la nouvelle fenêtre `bb1 = [x1, y1, w, h]`, renvoyée avec le facteur `shift`.

## Bilan

- **Fenêtre et SQL** : saisie via `demande_valeur`, vérification des bornes (`Px >= 0`, `Py >= 0`, `Px + L <= image_width`, `Py + H <= image_height`), jointure SQL `DEFINITIONS.mid = INSTRUMENTS.id` (Q1–Q3) ; centre $[P_x + L/2, P_y + H/2]$ (Q4).
- **Image** : une image couleur 800×600 occupe $3 \times 800 \times 600$ octets = 1,44 Mo (1 octet par pixel et par couche, valeurs 0–255) ; conversion en niveaux de gris par moyenne du min et du max des trois couches (Q5–Q6).
- **Lucas-Kanade** : points équirépartis bords inclus ($x_i = P_x + i(L-1)/(\text{numM}-1)$, d'où numM, numN > 1) ; différences finies centrées (±1 pixel) pour $I_x, I_y$, différence temporelle pour $I_t\,dt$ ; patch 5×5 ; système surdéterminé $A\,d = b$ résolu par moindres carrés via $A^T A\, d = A^T b$, avec inversion manuelle du 2×2 (Q7–Q12).
- **Robustesse** : vérification aller-retour `imgI → imgJ → imgI` (Q14), distance euclidienne `calcul1` et médiane (tri par insertion, $O(n)$ à $O(n^2)$) (Q15–Q18), corrélation croisée normée `matchTemplate(..., CV_TM_CCORR_NORMED)` puis `minMaxLoc` (Q19).
- **Nouvelle fenêtre** : `determine_fenetre` estime la translation (médiane des déplacements) et l'homothétie (médiane des rapports de distances entre paires de points) ; seules les listes de points doivent être converties du format plat au format « liste de paires » avant l'appel (Q20–Q21).
- **Limites** : les figures 1–2 et les formules de l'annexe V.2 sont dégradées dans l'extraction texte ; les méthodes sont déduites du texte de l'énoncé et aucune valeur n'est inventée (voir la revue).

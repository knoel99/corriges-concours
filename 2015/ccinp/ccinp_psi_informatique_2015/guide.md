# CCINP PSI — Informatique 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de la filière PSI du concours CCINP, session 2015 (PSIIN07, durée 3 h, **calculatrices interdites**, documentation extérieure interdite ; 12 pages dont 3 pages d'annexes). Le sujet, « Robot Evolap — Suivi d'instrument chirurgical », étudie le programme de suivi d'un instrument chirurgical par le robot laparoscopique EVOLAP (Université Catholique de Louvain) : le laparoscope est orienté par deux moteurs autour du point de trocart, et le programme doit retrouver dans chaque image vidéo la fenêtre (motif) contenant l'instrument pour recentrer la caméra dessus.

**Langage** : au choix Python ou Scilab ; tout le corrigé est rédigé en **Python** (avec `from numpy import *`, indices à partir de 0, annexe V.1). Convention d'indexation de l'énoncé : `image[x, y]` = pixel de colonne `x`, ligne `y`, origine `[0,0]` en haut à gauche, image de 800 × 600 pixels.

**Découpage et notions mobilisées** — 21 questions en trois parties actives :

- **Partie II — Définition du motif (Q1–Q3)** : saisie utilisateur, contrôle de validité d'une fenêtre, bases de données et **requête SQL avec jointure** ;
- **Partie III — Pilotage des moteurs (Q4)** : centre d'une fenêtre, loi de mouvement ;
- **Partie IV — Recherche du motif (Q5–Q21)**, cœur de l'épreuve : **traitement d'image** (codage mémoire, niveaux de gris), **échantillonnage équiréparti** d'une fenêtre, **méthode de Lucas-Kanade** (différences finies, patch, système surdéterminé, **moindres carrés** $A^T A\, d = A^T b$ avec inversion manuelle 2×2), robustesse (aller-retour, **médiane** et tri, **corrélation croisée normée** `matchTemplate`), puis reconstruction de la nouvelle fenêtre (`determine_fenetre` : translation médiane + homothétie).

**Difficulté et gestion du temps** : 3 h pour 21 questions, soit environ 8 minutes par question. Les questions de code direct et courtes (Q1, Q2, Q4, Q5, Q9, Q16) rapportent vite des points et ne doivent pas être manquées ; le gros morceau est la chaîne Lucas-Kanade Q8–Q12, qu'il faut aborder dans l'ordre car chaque fonction réutilise les précédentes. Q13, Q15, Q20 et Q21 sont des questions de réflexion/commentaire, rapides si le code précédent est compris.

**Questions abordables à ne pas laisser passer** : Q1–Q2 (saisie/vérification simples), Q3 (jointure SQL standard), Q4–Q5 (calcul immédiat), Q9 et Q16 (fonctions courtes), Q17 (cours sur le tri), Q21 (lecture de code). **Piège fréquent** : confondre les conventions d'indexation (Python : `[x, y]` avec origine 0 ; Scilab : `(x, y)` avec origine 1).

**Limite de la source** : les figures 1 et 2 sont des images non OCRisées ; le texte décrit entièrement la méthode (fenêtre, pixels d'intérêt, patch de 5×5), aucune valeur chiffrée n'y est lue.

## Partie II — Définition du motif à suivre dans l'image

Cette partie met en place la fenêtre de suivi : saisie des 4 paramètres `[Px, Py, L, H]`, contrôle qu'elle tient dans l'image 800 × 600, et interrogation SQL de la base (tables `INSTRUMENTS` et `DEFINITIONS`). **Rappel de cours** : en SQL, une jointure s'écrit `FROM A JOIN B ON A.cle = B.cle` (ou par produit cartésien avec filtre `WHERE`) ; `SELECT ... FROM ... WHERE ...` projette, filtre, relie. En Python, un tableau/liste se teste élément par élément ; `and` renvoie un booléen.

### Q1
> [!INDICATION]
> `demande_valeur(text)` affiche le message et renvoie un entier : il suffit de l'appeler quatre fois, une par paramètre de la fenêtre.

> [!INDICATION]
> La fonction ne prend aucun argument et renvoie les 4 valeurs dans une liste `[Px, Py, L, H]` ; dans le programme principal, stocker le retour dans une variable nommée `fenetre`.

#### Solution
```python
def demande_fenetre():
    Px = demande_valeur("Abscisse x du coin superieur gauche (pixel) :")
    Py = demande_valeur("Ordonnee y du coin superieur gauche (pixel) :")
    L  = demande_valeur("Largeur L de la fenetre (pixels) :")
    H  = demande_valeur("Hauteur H de la fenetre (pixels) :")
    return [Px, Py, L, H]
```

Programme principal : `fenetre = demande_fenetre()`. La vérification du type est déjà faite dans `demande_valeur`, donc aucun test supplémentaire n'est attendu ici.

### Q2
> [!INDICATION]
> En Python, les indices vont de 0 à `image_width - 1` (et `image_height - 1`) : traduire « la fenêtre est dans l'image » par quatre inégalités sur `Px`, `Py`, `Px + L`, `Py + H`.

> [!INDICATION]
> Le pixel le plus à droite de la fenêtre a pour abscisse `Px + L - 1` ; exiger `Px + L - 1 <= image_width - 1`.

#### Solution
La fenêtre `[Px, Py, L, H]` est entièrement dans l'image si et seulement si :

- `Px >= 0` et `Py >= 0` (coin supérieur gauche dans l'image) ;
- `Px + L <= image_width` et `Py + H <= image_height` (coin inférieur droit `Px + L - 1`, `Py + H - 1` dans l'image).

```python
def verification_fenetre(image_width, image_height, fenetre):
    Px, Py, L, H = fenetre
    return (Px >= 0) and (Py >= 0) and (Px + L <= image_width) and (Py + H <= image_height)
```

La fonction renvoie le booléen `True` si la fenêtre est correcte, `False` sinon.

> [!PIEGE]
> Ne pas écrire `Px + L < image_width` : avec `image_width = 800`, la fenêtre `Px = 0, L = 800` est valide (dernier pixel 799 = 800 − 1), et `Px + L <= image_width` accepte justement ce cas.

### Q3
> [!INDICATION]
> On cherche les `filename` de la table `DEFINITIONS`, mais filtrés sur le nom de l'instrument : il faut donc relier `DEFINITIONS` à `INSTRUMENTS`.

> [!INDICATION]
> La clé de liaison est `DEFINITIONS.mid = INSTRUMENTS.id` (clé primaire de `INSTRUMENTS`) ; le filtre est `INSTRUMENTS.name = "pince"`.

#### Solution
```sql
SELECT D.filename
FROM INSTRUMENTS AS I
JOIN DEFINITIONS AS D ON D.mid = I.id
WHERE I.name = "pince";
```

Un instrument pouvant avoir plusieurs définitions, la requête renvoie **toutes** les images (une ligne par définition) de l'instrument « pince ». Forme équivalente : `SELECT DEFINITIONS.filename FROM INSTRUMENTS, DEFINITIONS WHERE INSTRUMENTS.name = "pince" AND DEFINITIONS.mid = INSTRUMENTS.id;`

> [!METHODE]
> Requête SQL « projection + filtre sur une autre table » = toujours penser jointure (ou produit cartésien + `WHERE`), jamais une seule table si l'attribut filtrant est ailleurs.

## Partie III — Pilotage des moteurs pour déplacer la caméra

Cette partie donne la loi de mouvement : pour recentrer la caméra, la fenêtre doit finir au centre de l'image. **Rappel de cours** : le centre d'un rectangle de coin supérieur gauche $(P_x, P_y)$ et de dimensions $L \times H$ est le milieu de sa diagonale.

### Q4
> [!INDICATION]
> Le centre d'une fenêtre `[Px, Py, L, H]` s'obtient en ajoutant la moitié de la largeur et la moitié de la hauteur aux coordonnées du coin supérieur gauche.

#### Solution
$$C_x = P_x + \frac{L}{2}$$

$$C_y = P_y + \frac{H}{2}$$

```python
def centre(fenetre):
    Px, Py, L, H = fenetre
    return [Px + L/2, Py + H/2]
```

Ce centre servira de consigne pour le pilotage des moteurs (la fenêtre doit finir centrée dans l'image).

## Partie IV — Recherche d'un motif dans une image

C'est le cœur du sujet : convertir l'image en niveaux de gris, choisir des pixels d'intérêt dans la fenêtre, estimer leur déplacement par la **méthode de Lucas-Kanade** (moindres carrés sur un patch 5×5), vérifier les points obtenus, puis reconstruire la nouvelle fenêtre. **Rappel de cours** : méthode de Lucas-Kanade — on suppose la valeur du pixel conservée entre deux instants ($I(t)[u] = I(t+dt)[v]$) et le déplacement petit et uniforme sur un voisinage (patch) ; en développant au premier ordre, chaque pixel du patch fournit une équation $I_x\,dx + I_y\,dy = -I_t\,dt$ ; le système surdéterminé $A\,d = b$ est résolu au sens des moindres carrés par le système normal $A^T A\, d = A^T b$. En Python avec numpy, `zeros((n, p))` crée un tableau de zéros, `A[k, 0]` désigne la ligne `k`, colonne 0 ; l'inversion d'une matrice 2×2 se fait à la main : $\det M = m_{00}m_{11} - m_{01}m_{10}$.

### Q5
> [!INDICATION]
> Compter les valeurs du tableau 3 × m × n (m = 800, n = 600) et justifier le codage d'un pixel d'une couche : combien de bits pour représenter un entier de 0 à 255 ?

#### Solution
Un pixel d'une couche vaut un entier entre 0 et 255 : il faut 8 bits ($2^8 = 256$ valeurs), soit **1 octet**. Le tableau complet occupe donc :

$$N = 3 \times 800 \times 600 \times 1\ \text{octet} = 1\,440\,000\ \text{octets}$$

$$\boxed{N = 1{,}44\ \text{Mo} \;\approx\; 1{,}37\ \text{Mio}}$$

### Q6
> [!INDICATION]
> Parcourir tous les pixels (deux boucles sur `x` et `y`), et pour chacun appliquer la définition de l'énoncé : moyenne du minimum et du maximum des trois couches.

> [!INDICATION]
> `imagecolor[c, x, y]` est la valeur de la couche `c` (0 = rouge, 1 = vert, 2 = bleu) au pixel `(x, y)` ; `min` et `max` de Python fonctionnent sur trois arguments. Penser à arrondir pour rester un entier de [0, 255].

#### Solution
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

`image` est un tableau 2D de taille $800 \times 600$ (premier indice $x$, second $y$), à valeurs entières dans $[0, 255]$. La division `//2` arrondit à l'entier inférieur, ce qui garantit de rester dans $[0, 255]$.

> [!PIEGE]
> Ne pas confondre les dimensions : le tableau couleur est `3 × m × n` avec la **couleur en premier** (`imagecolor[c, x, y]`), alors que l'image grise est `m × n` avec `x` en premier (`image[x, y]`).

### Q7
> [!INDICATION]
> « Équirépartis sur la zone » avec `numM` points horizontalement et `numN` verticalement, bords inclus : le point d'indice `i` (resp. `j`) est à la fraction `i/(numM-1)` (resp. `j/(numN-1)`) de la largeur (resp. hauteur).

> [!INDICATION]
> La division par `numM - 1` explique l'exclusion de `numM = 1`. Le parcours demandé (haut en bas puis gauche à droite) fixe l'ordre des boucles : boucle externe sur `j` (y), interne sur `i` (x). Le résultat est plat : `[x, y, x, y, ...]`.

#### Solution
Le point d'indices $(i, j)$ a pour coordonnées :

$$x_i = P_x + i\,\frac{L-1}{\text{numM}-1}$$

$$y_j = P_y + j\,\frac{H-1}{\text{numN}-1}$$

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

`pts = [P1x, P1y, P2x, P2y, ...]` contient $2 \times \text{numM} \times \text{numN}$ entiers, les points étant équirépartis sur la fenêtre, coins compris.

> [!METHODE]
> Équirépartition de `n` points sur un segment de longueur `L`, bords inclus : les positions sont `i*(L-1)/(n-1)` pour `i = 0..n-1` (d'où l'exclusion de `n = 1`).

### Q8
> [!INDICATION]
> Dérivée spatiale avec des variations de ±1 pixel : penser différence centrée entre le pixel `u + 1` et le pixel `u - 1`, divisée par 2. Dérivée temporelle : différence entre `imgJ` et `imgI` au même pixel, divisée par `dt`.

> [!INDICATION]
> Attention à la convention d'indexation : `imgI[x, y]`, abscisse en premier.

#### Solution
Hors des bords de l'image, on approche par différences finies centrées (spatial) et par différence directe (temporel) :

$$I_x \approx \frac{\texttt{imgI}[u_x+1, u_y] - \texttt{imgI}[u_x-1, u_y]}{2}$$

$$I_y \approx \frac{\texttt{imgI}[u_x, u_y+1] - \texttt{imgI}[u_x, u_y-1]}{2}$$

$$I_t \approx \frac{\texttt{imgJ}[u_x, u_y] - \texttt{imgI}[u_x, u_y]}{dt}$$

et donc :

$$I_t\,dt \approx \texttt{imgJ}[u_x, u_y] - \texttt{imgI}[u_x, u_y]$$

### Q9
> [!INDICATION]
> Un patch de taille impaire `patch_size` centré sur `P` contient les points `(Px + i, Py + j)` pour `i` et `j` allant de `-d` à `d`, avec `d = patch_size//2`.

> [!INDICATION]
> Même ordre de parcours qu'en Q7 (haut en bas, puis gauche à droite) et même format plat `[x, y, x, y, ...]`.

#### Solution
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

Pour `patch_size = 5` (`d = 2`), `patch` contient 50 entiers décrivant les 25 points du voisinage 5×5, le point central étant `P`.

### Q10
> [!INDICATION]
> Chaque pixel du patch fournit une équation de stationnarité `Ix*dx + Iy*dy = -Itdt` : la ligne `k` de `A` est `[Ix, Iy]` et l'entrée `k` de `b` est `-Itdt`, où `(Ix, Iy, Itdt) = calc_LK_terms(pixP, imgI, imgJ)`.

#### Solution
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

`A` est de taille $(\text{patch\_size}^2) \times 2$ et `b` de taille $(\text{patch\_size}^2) \times 1$ ; le système s'écrit $A \cdot d = b$ avec $d = [dx, dy]$, soit 25 équations à 2 inconnues pour `patch_size = 5`.

### Q11
> [!INDICATION]
> Système surdéterminé sans solution exacte : résoudre au sens des moindres carrés le système normal $A^T A\, d = A^T b$, qui est 2×2. Interdit d'utiliser un solveur : calculer `M = A^T A` et `v = A^T b` par des boucles, puis inverser `M` à la main.

> [!INDICATION]
> Pour une matrice 2×2 `M = [[m00, m01], [m10, m11]]` : `det = m00*m11 - m01*m10` et `M^{-1} = (1/det) * [[m11, -m01], [-m10, m00]]`. Détailler et commenter chaque étape.

#### Solution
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

Formellement, avec $M = A^T A$ et $v = A^T b$ :

$$M = \begin{pmatrix} \sum_k I_{x,k}^2 & \sum_k I_{x,k} I_{y,k} \\ \sum_k I_{x,k} I_{y,k} & \sum_k I_{y,k}^2 \end{pmatrix}$$

$$v = \begin{pmatrix} -\sum_k I_{x,k}\, I_{t,k}\,dt \\ -\sum_k I_{y,k}\, I_{t,k}\,dt \end{pmatrix}$$

$$\det M = m_{00} m_{11} - m_{01} m_{10}$$

$$dx = \frac{m_{11} v_0 - m_{01} v_1}{\det M}$$

$$dy = \frac{-m_{10} v_0 + m_{00} v_1}{\det M}$$

> [!METHODE]
> Moindres carrés pour $A\,d \approx b$ : résoudre le **système normal** $A^T A\, d = A^T b$ (toujours résoluble si $A^T A$ est inversible) ; pour un 2×2, l'inversion manuelle par le déterminant est immédiate.

> [!PIEGE]
> Ne pas oublier le signe de `b` : l'équation est $I_x dx + I_y dy = -I_t dt$, donc `b[k] = -Itdt`.

### Q12
> [!INDICATION]
> Chaîner les fonctions précédentes : pour chaque point de `pts`, `creation_patch` → `calc_Ab` → `resoud_LK`, puis ajouter le déplacement au point initial. Le résultat a le même format plat que `pts`.

> [!INDICATION]
> Les solutions pouvant être non entières, appliquer `int(...)` (partie entière) aux nouvelles coordonnées.

#### Solution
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

`fpts = [P'_{1x}, P'_{1y}, P'_{2x}, P'_{2y}, ...]` : les pixels d'intérêt de `imgI` retrouvés dans `imgJ`.

### Q13
> [!INDICATION]
> Relire les hypothèses de l'énoncé : déplacement « petit », « vitesse constante », stationnarité de la fonctionnelle `I`, patch complet, inversibilité supposée de `A^T A`. Quels cas concrets violent chacune ?

#### Solution
Limites de l'algorithme :

- **petit déplacement** : la linéarisation suppose un déplacement de quelques pixels ; au-delà, les dérivées évaluées seulement en $u$ ne suffisent plus ;
- **stationnarité de la fonctionnelle** : changement d'éclairage, reflet, ombre → $I(t)[u] \neq I(t+dt)[v]$ ;
- **vitesse non constante** entre $t$ et $t+dt$ ;
- **zone sans texture** : gradients nuls → $A^T A$ singulière (problème d'ouverture), pas de solution fiable ;
- **bords de l'image** : patch incomplet (cas exclus par hypothèse) ;
- **rotation / changement d'échelle du motif** : seule la translation est estimée ;
- **points aberrants** (occlusion, objet mobile) : d'où les vérifications suivantes.

### Q14
> [!INDICATION]
> Premier critère : aller-retour. Calculer `fpts = recherche_points(imgI, imgJ, pts)`, puis repartir de `imgJ` : `bpts = recherche_points(imgJ, imgI, fpts)`, et comparer `bpts` à `pts` point à point.

> [!INDICATION]
> Construire un tableau de booléens `statut` de taille `len(pts)//2` : `True` si le point aller-retour retombe exactement sur le point initial.

#### Solution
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

`statut[k] = True` signifie que $P_k$ dans `imgI` donne $P'_k$ dans `imgJ`, qui redonne exactement $P_k$ dans `imgI` : le point est jugé retrouvé.

### Q15
> [!INDICATION]
> Lire la définition Python : `points1[0::2]` et `points1[1::2]` sont les abscisses et ordonnées de tous les points ; l'expression calcule une racine carrée de somme de deux carrés.

> [!INDICATION]
> C'est la distance euclidienne entre points correspondants. Type du retour : un array numpy (les tranches sont des arrays) ; dimension : une valeur par point, donc `len(points1)//2`.

#### Solution
`calcul1(points1, points2)` calcule, pour chaque rang $k$, la **distance euclidienne** entre le point $k$ de `points1` et le point $k$ de `points2` :

$$d_k = \sqrt{\left(x_k^{(1)} - x_k^{(2)}\right)^2 + \left(y_k^{(1)} - y_k^{(2)}\right)^2}$$

Elle renvoie un **tableau (array numpy) unidimensionnel de flottants, de taille `len(points1)//2`** : une distance par point. C'est la norme du déplacement de chaque point entre les deux images.

### Q16
> [!INDICATION]
> « Basée sur un algorithme de tri de votre choix » : trier d'abord une copie du tableau, puis renvoyer l'élément central (longueur impaire `n` → indice `n//2`).

> [!INDICATION]
> Le tri par insertion est le plus simple à écrire à la main : insérer chaque élément à sa place dans la partie déjà triée.

#### Solution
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

La médiane est l'élément d'indice `n//2` du tableau trié (les valeurs sont supposées strictement positives et `n` impair, donc pas de moyenne de deux valeurs centrales).

### Q17
> [!INDICATION]
> Nommer l'algorithme écrit en Q16, puis compter les comparaisons dans le meilleur cas (tableau déjà trié) et le pire cas (tableau trié en sens inverse).

#### Solution
Algorithme : **tri par insertion**.

- Meilleur cas (tableau déjà trié) : chaque élément n'est comparé qu'une fois → $n - 1$ comparaisons :

$$C_{\min} = O(n)$$

- Pire cas (tableau trié en sens inverse) : l'élément d'indice $i$ est comparé $i$ fois → $\sum_{i=1}^{n-1} i = \frac{n(n-1)}{2}$ comparaisons :

$$C_{\max} = O(n^2)$$

### Q18
> [!INDICATION]
> Deux critères à croiser : `statut[k] == True` (aller-retour OK) et `calcul1(pts, fpts)[k] <= mediane(...)` (distance de déplacement pas trop grande). Construire `nouveaux_pts` au format plat en recopiant les points de `pts` (et non de `fpts`) qui passent les deux critères.

#### Solution
```python
def verification_pts(pts, fpts, statut):
    n = len(pts)//2
    dist = calcul1(pts, fpts)              # distances de deplacement
    med = mediane(list(dist))              # n impair, valeurs > 0
    nouveaux_pts = []
    for k in range(n):
        if statut[k] and (dist[k] <= med):
            nouveaux_pts.append(pts[2*k])
            nouveaux_pts.append(pts[2*k + 1])
    return nouveaux_pts
```

On conserve les points de l'image précédente dont le retour est cohérent et dont le déplacement est inférieur ou égal à la médiane des déplacements : les points aberrants (trop déplacés) sont éliminés.

> [!PIEGE]
> `mediane` exige un nombre **impair** de valeurs strictement positives : c'est pourquoi le nombre de points `numM*numN` doit être choisi impair.

### Q19
> [!INDICATION]
> Troisième critère : corrélation croisée normée entre le patch de `imgI` autour du point initial et une zone de `imgJ` autour du point trouvé. Annexe V.2 : `result = cv2.matchTemplate(image, templ, method)` avec `method = CV_TM_CCORR_NORMED` ; utiliser `creation_patch` pour délimiter le patch, et `minMaxLoc` pour lire le meilleur résultat.

> [!INDICATION]
> `templ` (template) = patch extrait de `imgI` ; `image` (zone de recherche) = fenêtre élargie extraite de `imgJ` autour de la position estimée. Le résultat est une carte de taille `(W-w+1) x (H-h+1)` ; pour `CCORR_NORMED` le meilleur match est le **maximum**.

#### Solution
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

`matchTemplate` fait glisser le template sur la zone et renvoie `result`, une **carte de résultats en flottants 32 bits, à un seul canal, de taille $(W-w+1) \times (H-h+1)$** (si `zone` est $W \times H$ et `templ` $w \times h$) : chaque valeur est la corrélation croisée normée entre le template et la portion recouvrante. Pour `CV_TM_CCORR_NORMED`, la meilleure correspondance est le **maximum global**, lu par `minMaxLoc` (`max_val` à la position `max_loc`, `max_val` ≤ 1, égal à 1 pour une superposition parfaite). La position affinée du point dans `imgJ` = origine de `zone` + `max_loc`.

> [!METHODE]
> `matchTemplate` + `minMaxLoc` est le réflexe standard pour « retrouver un petit motif dans une image » : `SQDIFF` → minimum, `CCORR`/`CCOEFF` → maximum.

### Q20
> [!INDICATION]
> Comparer la signature de `determine_fenetre(bb0, pt0, pt1)` avec les variables du programme principal : `bb0` a la même structure `[x, y, w, h]` que `fenetre` ; quelles sont les structures de `pt0` et `pt1` dans le code de l'annexe (lire `pt1[i][0]`, `pt1[i][1]`) ?

> [!INDICATION]
> Dans le programme principal, `pts` et `fpts` sont plats (`[x1, y1, x2, y2, ...]`) ; dans `determine_fenetre`, ce sont des listes de paires. Il suffit de convertir avant l'appel, sans réécrire la fonction. Vérifier aussi le format de sortie `bb1`.

#### Solution
Seules les **listes de points** ont une spécification différente : `pt0`/`pt1` sont des **listes de paires** (`pt0[i][0]`, `pt0[i][1]`), alors que `pts`/`fpts` sont des **tableaux plats**. `bb0` et `bb1` suivent au contraire la même convention `[x, y, w, h]` que `fenetre`. Conversion avant l'appel :

```python
n = len(pts)//2
pt0 = [[pts[2*k], pts[2*k + 1]] for k in range(n)]
pt1 = [[fpts[2*k], fpts[2*k + 1]] for k in range(n)]
[fenetre, shift] = determine_fenetre(fenetre, pt0, pt1)
```

La fonction renvoie `[bb1, shift]` : `bb1 = [x1, y1, w, h]` remplace directement `fenetre`, et `shift` est le facteur de grossissement. (Remarque : dans la version Scilab de l'annexe V.3, `dist0 = zeros(nPts)` devrait être `zeros(1, nPts*(nPts-1)/2)` car la double boucle produit une valeur par paire $i < j$ ; `mediane` exige de plus un nombre impair de points.)

### Q21
> [!INDICATION]
> Lire le code de `determine_fenetre` bloc par bloc : que calcule chaque zone « A COMPLETER » ? (déplacements, médianes, rapports de distances, élargissements, nouvelles coordonnées, arrondi final)

#### Solution
- **com1** : boucle calculant le déplacement élémentaire $(ofx, ofy)$ de chaque point entre `pt0` (image précédente) et `pt1` (image courante) ;
- **com2** : `dx`, `dy` = médianes des déplacements = **translation globale** du motif ;
- **com3** : double boucle sur les paires $i < j$ calculant les rapports de distances `temp1/temp0` entre points ; `shift` = médiane = **facteur de grossissement** (homothétie) ;
- **com4** : `s0`, `s1` = demi-élargissements de la fenêtre (largeur, hauteur) dus à l'homothétie de facteur `shift` ;
- **com5** : nouvelles coordonnées de la fenêtre = translation $(dx, dy)$ + élargissement $(s0, s1)$ ; `w`, `h` = nouvelles dimensions ;
- **com6** : arrondi à l'entier et construction de `bb1 = [x1, y1, w, h]`, renvoyée avec `shift`.

#### Compléments de cours — Suivi d'image par Lucas-Kanade

**Principe.** Entre deux images consécutives `imgI` (instant $t$) et `imgJ` (instant $t+dt$), on suppose que la valeur d'un pixel est conservée (stationnarité de $I$) et que le déplacement $d = [dx, dy]$ est petit et identique sur un voisinage (patch) autour du point étudié. Le développement limité au premier ordre $I(t+dt)[u+d] \approx I(t)[u] + I_x dx + I_y dy$ conduit, avec la stationnarité, à l'équation de contrainte par pixel :

$$I_x\,dx + I_y\,dy = -I_t\,dt$$

**Dérivées numériques.** Hors des bords : différences centrées à ±1 pixel pour $I_x$ et $I_y$ (Q8), différence entre les deux images pour $I_t\,dt$. **Système surdéterminé.** Sur un patch de $n = \text{patch\_size}^2$ pixels, on obtient $n$ équations à 2 inconnues : $A\,d = b$ avec $A_k = [I_{x,k}, I_{y,k}]$ et $b_k = -I_{t,k}dt$ (Q10). **Moindres carrés.** On minimise $\|A d - b\|^2$, ce qui donne le système normal $A^T A\, d = A^T b$ (2×2), résolu par inversion manuelle (Q11). Le déplacement du point central du patch est appliqué à tout le patch.

**Robustesse.** (1) Aller-retour `imgI → imgJ → imgI` : un point fiable retombe sur lui-même (Q14). (2) Distance de déplacement `calcul1` (norme euclidienne, Q15) comparée à la **médiane** (Q16–Q17, tri par insertion $O(n)$ à $O(n^2)$) : on élimine les déplacements trop grands (Q18). (3) Corrélation croisée normée `matchTemplate(..., CV_TM_CCORR_NORMED)` + `minMaxLoc` pour affiner chaque point (Q19).

**Nouvelle fenêtre.** `determine_fenetre` (Q20–Q21) combine la translation médiane $(dx, dy)$ et l'homothétie de facteur `shift` (médiane des rapports de distances entre paires de points) pour produire la nouvelle fenêtre `bb1` centrée sur le motif déplacé.

## Bilan

**Méthodes à retenir** :

- Fenêtre : saisie (`demande_valeur`), vérification des bornes avec la convention d'indices du langage (Python : 0..799, donc `Px + L <= image_width`), centre $[P_x + L/2, P_y + H/2]$ (Q1–Q4) ; jointure SQL `ON D.mid = I.id` (Q3).
- Image : 1 octet par pixel et par couche (valeurs 0–255) → 1,44 Mo pour 800×600×3 (Q5) ; niveaux de gris = moyenne du min et du max des couches RGB (Q6).
- Lucas-Kanade : équirépartition bords inclus $x_i = P_x + i(L-1)/(\text{numM}-1)$ (Q7) ; différences finies centrées ±1 pixel (Q8) ; patch 5×5 (Q9) ; $A\,d = b$ puis système normal $A^T A\, d = A^T b$ avec inversion 2×2 manuelle (Q10–Q11) ; chaînage dans `recherche_points` avec arrondi à la partie entière (Q12).
- Robustesse : aller-retour (Q14), `calcul1` = distance euclidienne par point (Q15), médiane par tri par insertion — $O(n)$ meilleur cas, $O(n^2)$ pire cas (Q16–Q17) — et filtrage « ≤ médiane » (Q18) ; corrélation croisée normée `matchTemplate`/`minMaxLoc` (Q19).
- Reconstruction : `determine_fenetre` = translation médiane + homothétie (médiane des rapports de distances) ; conversion du format plat au format « liste de paires » (Q20), lecture des commentaires com1–com6 (Q21).

**Pré-requis à revoir** : tableaux numpy et indexation `[x, y]`, boucles `for` et `range`, SQL (jointure, `SELECT`/`WHERE`), différences finies, moindres carrés et système normal $A^T A\, d = A^T b$, inversion d'une matrice 2×2, tri par insertion et complexité, médiane, template matching (`matchTemplate`, `minMaxLoc`, `CV_TM_CCORR_NORMED`).

**Questions classiques transposables à d'autres sujets** : Q2 (validité d'indices), Q3 (jointure SQL), Q5 (codage mémoire d'une image), Q6 (conversion niveaux de gris), Q7 (équirépartition), Q11 (moindres carrés 2×2 à la main), Q16–Q17 (tri et complexité), Q19 (template matching).

**Limites** : figures 1–2 et formules de l'annexe V.2 dégradées dans l'extraction texte ; méthodes déduites du texte de l'énoncé, aucune valeur inventée — la revue détaille ces points.

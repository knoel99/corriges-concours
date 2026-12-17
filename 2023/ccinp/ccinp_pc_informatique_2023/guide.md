# CCINP PC — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ce01229942c143a6aaf77acbe77e484641d00554#diff-bb14ad4e76cb2418965814981046b1f609fa13a2c33b28423eb7d185c00b5162) |

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière PC, session 2023 (épreuve mutualisée avec e3a-Polytech, **durée 3 h**, calculatrices interdites). Langage imposé : **Python**, sauf pour les bases de données (**SQL**). Les algorithmes doivent être rendus sous forme définitive et **commentés** : la réponse ne se limite pas au code. Le sujet porte sur la **reconnaissance optique de caractères (OCR)** : acquisition et prétraitement d'une image scannée (Partie I), reconnaissance du document — rotation, segmentation, restauration par coupe de graphe (Partie II), puis identification des caractères par **K plus proches voisins** sur une base de fontes (Partie III).

**Découpage et notions mobilisées** — trois parties, **27 questions** :

- **Partie I — Acquisition d'un document (Q1–Q3)** : codage binaire, résolution (ppp), taille mémoire d'une image, conversion niveaux de gris, complexité, binarisation ;
- **Partie II — Reconnaissance du document (Q4–Q15)** : II.1 rotation par interpolation bilinéaire et piège du `uint8` (Q4–Q6), II.2 segmentation par histogramme et recherche de l'orientation par dichotomie (Q7–Q10), II.3 restauration par **flot maximal / coupe minimale** (Edmonds-Karp, librairie `maxflow`) (Q11–Q15) ;
- **Partie III — Détermination des caractères (Q16–Q27)** : III.1 requêtes SQL (jointures, `GROUP BY`) (Q16–Q18), III.2 décodage des noms de fichiers, distance euclidienne entre images, KNN, complexité (Q19–Q27).

**Difficulté et gestion du temps** : 3 h pour 27 questions, soit environ 6–7 minutes par question. Les questions rapides et sûres : Q1–Q3 (calculs directs), Q6, Q7, Q9, Q16–Q19, Q21–Q22, Q26. Les questions qui demandent du soin : Q5, Q8, Q10 (compléter du code), Q12–Q14 (graphe de flot), Q24–Q25 (complexité). En Q13, relever le sens des flèches sur le graphe du document réponse (DR).

## Partie I — Acquisition d'un document

Cette partie est une mise en bouche sur la représentation numérique des images : codage des couleurs, taille mémoire, conversion en niveaux de gris, binarisation. **Rappel de cours** : une image couleur est une matrice de triplets (R, G, B) d'entiers sur 8 bits ; un niveau de gris est un entier de 0 (noir) à 255 (blanc) ; la complexité d'un parcours complet à coût constant par pixel est $\Theta(pq)$.

### Q1
> [!INDICATION]
> Combien de valeurs distinctes faut-il coder (0 à 255 inclus) ? Quelle puissance de 2 les atteint toutes ?

> [!INDICATION]
> 1 pouce ≈ 2,5 cm et la résolution est en pixels par pouce : exprimer la largeur et la hauteur en pouces, puis en pixels.

> [!INDICATION]
> Taille du fichier = nombre de pixels × nombre de composantes × nombre de bits par composante.

#### Solution
Il faut représenter les 256 entiers de 0 à 255, et :

$$2^8 = 256$$

donc un mot de **8 bits (1 octet)** convient.

Un pouce vaut environ 2,5 cm, donc à 300 ppp il y a 300/2,5 = 120 pixels par cm. Le format A4 (21 cm × 29,7 cm) donne :

$$q = 21 \times 120 = 2\,520 \text{ pixels (largeur)}$$

$$p = 29{,}7 \times 120 = 3\,564 \text{ pixels (hauteur)}$$

Chaque pixel couleur est un triplet (R, G, B) de 3 octets, soit 24 bits ; la taille du fichier est :

$$\boxed{N = 2\,520 \times 3\,564 \times 24 = 215\,550\,720 \text{ bits}}$$

soit 26 943 840 octets, c'est-à-dire environ **26,9 Mo** (≈ 25,7 Mio).

> [!METHODE]
> Taille d'une image non compressée : $N = p \times q \times \text{(bits par pixel)}$ ; ne pas oublier les 3 composantes d'un pixel couleur.

### Q2
> [!INDICATION]
> Deux boucles imbriquées parcourent toutes les cases de la matrice : combien d'itérations au total, et combien d'opérations par itération ?

> [!INDICATION]
> L'énoncé invite à signaler une erreur : relire attentivement l'initialisation de l'image et l'affectation du niveau de gris (`p, q` sont-ils définis ? `img[i, j]` est-il valide pour une liste de listes ?).

#### Solution
La fonction parcourt chaque pixel une et une seule fois (deux boucles imbriquées sur les p lignes et q colonnes) avec un nombre constant d'opérations par pixel :

$$\boxed{\text{complexité} = \Theta(p\,q)}$$

en opérations élémentaires. Hors image résultat, les indices et les variables temporaires occupent une mémoire auxiliaire constante.

Remarque signalée comme le demande l'énoncé : le code donné contient deux coquilles — `initialise(p, q, 0)` devrait être `initialise(n0, n1, 0)` (les variables `p` et `q` n'y sont pas définies), et `img[i, j] = int(val)` n'est pas valide pour une liste de listes : il faut écrire `img[i][j] = int(val)`. La complexité n'en est pas modifiée.

> [!PIEGE]
> En Python, une liste de listes s'indice par `img[i][j]`, pas `img[i, j]` (qui créerait un tuple). Et une variable non définie fait planter le code : ici `p` et `q` n'existent pas, ce sont `n0` et `n1`.

### Q3
> [!INDICATION]
> Parcourir tous les pixels de l'image d'entrée, tester la valeur contre le seuil, et écrire 255 ou 0 dans l'image de sortie. Quelle valeur pour « strictement supérieure au seuil » ?

#### Solution
```python
def binarisation(imgG: array, seuil: int) -> array:
    p, q, _ = dimension(imgG)
    img = initialise(p, q, 0)
    for i in range(p):
        for j in range(q):
            # Seuls les pixels strictement au-dessus du seuil deviennent blancs.
            if imgG[i][j] > seuil:
                img[i][j] = 255
            else:
                img[i][j] = 0
    return img
```

Complexité : $\Theta(p\,q)$.

> [!METHODE]
> Binarisation = seuillage : 255 si la valeur dépasse strictement le seuil, 0 sinon. Le choix du seuil est le point délicat (éclairage) évoqué par l'énoncé.

#### Compléments de cours — Partie I (représentation des images)

**Codage des couleurs.** Un entier sur 8 bits code $2^8 = 256$ valeurs (0–255), ce qui suffit pour chaque composante R, G, B : un pixel couleur = 3 octets = 24 bits. **Résolution.** 1 pouce ≈ 2,5 cm ; à r ppp, il y a $r/2{,}5$ pixels par cm, donc une image de L cm × H cm fait $(rL/2{,}5) \times (rH/2{,}5)$ pixels. **Niveaux de gris.** Conversion usuelle : $0{,}299R + 0{,}587G + 0{,}114B$ (pondération de la sensibilité de l'œil). **Complexité.** Un traitement à coût constant par pixel parcourant toute l'image est en $\Theta(pq)$ ; c'est le coût incompressible de toute lecture complète de l'image.

## Partie II — Reconnaissance du document

Cette partie enchaîne trois prétraitements classiques de l'OCR : la **rotation** (avec interpolation bilinéaire), la **segmentation** en lignes (histogramme + recherche de l'orientation), et la **restauration** par coupe de graphe (flot maximal). **Notions utilisées dans le sujet** : rotation d'angle α inverse = rotation d'angle −α, de matrice $\begin{pmatrix}\cos\alpha & -\sin\alpha\\ \sin\alpha & \cos\alpha\end{pmatrix}$ ; interpolation bilinéaire = deux interpolations selon y, puis une selon x ; théorème **flot maximal = coupe minimale** ; algorithme d'**Edmonds-Karp** (plus court chemin augmentant en nombre d'arêtes dans le graphe résiduel).

### Q4
> [!INDICATION]
> L'approximation bilinéaire en (x, y) s'obtient en interpolant d'abord selon une coordonnée sur les deux « lignes » de voisins, puis selon l'autre coordonnée entre les deux valeurs trouvées.

> [!INDICATION]
> Les 4 voisins du point virtuel (x, y) sont (x0, y0), (x0, y1), (x1, y0), (x1, y1) avec x0 = int(x), x1 = x0+1, etc. : vérifier, dans chaque proposition, que chaque appel à `lineaire` utilise les deux pixels situés sur la même ligne (même x) pour l'interpolation selon y, puis que le troisième appel interpole selon x entre les deux résultats.

#### Solution
C'est la **deuxième proposition** (colonne de droite, en haut) :

```python
def bilineaire(im: array, x: float, y: float) -> int:
    x0 = int(x)
    x1 = x0 + 1
    y0 = int(y)
    y1 = y0 + 1
    a = lineaire(y, y0, y1, im[x0][y0], im[x0][y1])
    b = lineaire(y, y0, y1, im[x1][y0], im[x1][y1])
    c = lineaire(x, x0, x1, a, b)
    return int(c)
```

Elle interpole d'abord selon y sur chacune des deux lignes x0 et x1 (valeurs intermédiaires a et b), puis selon x entre a et b : c'est exactement l'approximation bilinéaire décrite dans l'énoncé. Les trois autres propositions mélangent les indices des quatre voisins (par exemple `im[x0][y1]` à la place de `im[x1][y1]`, ou `y1` au lieu de `x1` en troisième argument du dernier appel à `lineaire`).

> [!PIEGE]
> Ne pas confondre les axes : `lineaire(y, y0, y1, ...)` interpole selon y et doit prendre deux pixels de même x (même « ligne » de la matrice) ; le dernier appel doit être `lineaire(x, x0, x1, a, b)`.

### Q5
> [!INDICATION]
> On ne parcourt pas l'image de départ en lui appliquant la rotation (cela laisserait des trous, figure 3) : on parcourt l'image d'arrivée, et pour chaque pixel (ni, nj) on calcule son antécédent (x, y) par la rotation d'angle −α.

> [!INDICATION]
> La matrice de rotation d'angle −α est l'inverse de celle de l'énoncé ; l'angle reçu en degré doit être converti en radians. Initialiser l'image résultat en blanc (255) et ne remplir que les pixels dont l'antécédent tombe dans l'image.

> [!INDICATION]
> `bilineaire` lit `im[int(x)+1][int(y)+1]`. Comment rendre cette lecture possible quand l'antécédent est sur la dernière ligne ou la dernière colonne ?

#### Solution
Pour chaque pixel (ni, nj) de l'image tournée, on cherche ses coordonnées (x, y) dans l'image initiale par la rotation d'angle −α (matrice inverse de celle de l'énoncé), puis on lit la valeur par interpolation bilinéaire ; l'image résultat est initialisée en blanc et les pixels hors de l'image restent à 255 :

$$
\begin{pmatrix} x - p//2 \\ y - q//2 \end{pmatrix}
=
\begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix}
\begin{pmatrix} n_i - p//2 \\ n_j - q//2 \end{pmatrix}
$$

```python
from math import cos, sin, pi

def rotation(im: array, angle: float) -> array:
    p, q, _ = dimension(im)
    imr = initialise(p, q, 255)
    # Dupliquer les bords pour que les quatre lectures restent possibles.
    im = [[int(v) for v in ligne] + [int(ligne[q - 1])] for ligne in im]
    im.append(im[p - 1])
    angr = angle * pi / 180          # conversion degrés -> radians
    c, s = cos(angr), sin(angr)
    if angle % 90 == 0:  # Pour un nombre entier de quarts de tour
        c, s = round(c), round(s)
    matR = [[c, -s], [s, c]]
    for ni in range(p):
        for nj in range(q):
            x, y = prod_matrice_vecteur(matR, [ni - p//2, nj - q//2])
            x = x + p//2
            y = y + q//2
            if 0 <= x <= p - 1 and 0 <= y <= q - 1:
                imr[ni][nj] = bilineaire(im, x, y)
    return imr
```

Le test inclut la dernière ligne et la dernière colonne. Pour y appliquer `bilineaire` sans dépasser les indices, on les duplique dans une copie de l'image avant la double boucle du DR. La conversion en `int` évite le débordement étudié en Q6. Sur le bord, le voisin ajouté a un poids nul. Ainsi, une rotation de 0° conserve toute l'image.

Les fonctions `cos` et `sin` du module `math` prennent un angle en radians. Lorsque le reste de la division de l'angle par 90 est nul, `round` arrondit le cosinus et le sinus à l'entier le plus proche. Cela évite qu'une erreur d'arrondi place un point juste hors de l'image. La complexité reste $\Theta(p\,q)$.

> [!METHODE]
> Rotation d'image : toujours parcourir l'image d'arrivée et calculer l'antécédent par la transformation inverse — jamais l'inverse, qui laisse des pixels non calculés.

> [!PIEGE]
> `math.cos`/`math.sin` travaillent en **radians** : d'où la conversion `angle * pi / 180`.

### Q6
> [!INDICATION]
> Combien d'octets par pixel pour un uint8, contre combien pour un entier 32 bits ? 256 niveaux de gris suffisent-ils pour une image ?

> [!INDICATION]
> Quel est le résultat de 18 − 23 dans l'arithmétique des entiers non signés sur 8 bits (modulo 256) ? Que devient alors le terme (pix1 − pix0) de `lineaire` quand pix1 < pix0 ?

#### Solution
Les 256 niveaux de gris tiennent sur **8 bits (`uint8`, 1 octet par pixel)**. Par rapport à des entiers sur 32 bits, on divise par 4 la place occupée par les données. La réduction du volume à lire et à écrire peut accélérer le traitement.

Le problème est l'**arithmétique non signée modulo 256** : la soustraction 18 − 23 vaut −5, mais stockée dans un entier non signé sur 8 bits elle devient :

$$18 - 23 \equiv -5 \equiv 251 \pmod{256}$$

Dans `lineaire`, le terme `(pix1 - pix0)` avec des `uint8` « déborde » dès que pix1 < pix0 et produit un entier positif (251 au lieu de −5), d'où des interpolations absurdes et l'image pixellisée de la figure 5. On peut écrire `float(pix1) - float(pix0)` pour éviter ce débordement tout en conservant les valeurs intermédiaires non entières.

> [!METHODE]
> Dès qu'on manipule des uint8 (images NumPy), convertir en int/float **avant** toute soustraction ou multiplication, jamais après.

### Q7
> [!INDICATION]
> Pour chaque ligne i, compter les pixels égaux à 0 (pixel noir) en parcourant les q colonnes ; stocker ce compte dans une liste. Ne pas utiliser `count`.

#### Solution
```python
def histo_lignes(im: array) -> list:
    p, q, _ = dimension(im)
    histo = []
    for i in range(p):
        n = 0  # On recommence le décompte des pixels noirs à chaque ligne.
        for j in range(q):
            if im[i][j] == 0:
                n = n + 1
        histo.append(n)
    return histo
```

Complexité : $\Theta(p\,q)$ (une seule passe, sans utiliser `count`).

### Q8
> [!INDICATION]
> Observer les passages de zéro à une valeur non nulle et inversement. Quel indice faut-il mémoriser pour retrouver le zéro qui précède le bloc ?

> [!INDICATION]
> Si deux blocs ne sont séparés que par une ligne blanche, quel rôle joue cette ligne pour chacun d'eux ?

#### Solution
```python
def detecter_lignes(liste: list) -> list:
    lignes = []
    i = 0
    deb = -1  # contient -1 tant qu'on parcourt des lignes de pixels blancs
    while i <= len(liste):
        # Mémoriser la première ligne contenant du noir.
        if i < len(liste) and liste[i] != 0 and deb == -1:
            deb = i
        # Fermer le bloc au premier zéro ou à la fin de la liste.
        elif deb != -1 and (i == len(liste) or liste[i] == 0):
            lignes.append([deb - 1, i])
            deb = -1
        i = i + 1
    return lignes
```

Les bornes demandées sont les indices des deux **lignes blanches** qui encadrent le bloc. Un seul zéro peut donc clore un bloc et ouvrir le suivant, comme aux indices 102 et 322 de l'exemple. Si le texte touche le bord, on convient d'une ligne blanche fictive d'indice `-1` ou `len(liste)`. Le test de fin évite de lire `liste[len(liste)]`.

> [!METHODE]
> Détection de blocs dans une liste : automate à deux états (dans un bloc / hors d'un bloc), transitions sur les valeurs nulle et non nulle — ici 0 = ligne blanche, non nul = ligne contenant du noir.

### Q9
> [!INDICATION]
> Montrer qu'à chaque itération la longueur de l'intervalle de recherche est divisée par 2 : quels sont les trois nouveaux intervalles possibles ?

> [!INDICATION]
> Exprimer la longueur après n itérations, puis chercher le premier entier naturel pour lequel elle ne dépasse plus ε.

#### Solution
À chaque itération, le nouvel intervalle est l'un des trois [a, c], [c, b] ou [ac, cb] : sa longueur est exactement la moitié de celle de [a, b]. Après n itérations la longueur vaut $(b-a)/2^n$, donc la boucle s'arrête dès que $(b-a)/2^n \le \varepsilon$ : **l'algorithme termine toujours**.

Il s'agit d'une **recherche de maximum par dichotomie** (division par deux de la longueur de l'intervalle). Pour $\varepsilon>0$, si la largeur initiale $b-a$ ne dépasse pas $\varepsilon$, il faut **zéro itération**. Sinon, le plus petit entier satisfaisant la condition d'arrêt est

$$\boxed{n = \left\lceil \log_2\!\left(\frac{b-a}{\varepsilon}\right) \right\rceil}$$

### Q10
> [!INDICATION]
> Trois cas selon l'emplacement du maximum parmi fac, fc, fcb : dans chaque cas, quel est le nouvel intervalle [a, b] et quel en est le nouveau milieu c ?

> [!INDICATION]
> Si le maximum est en ac → nouvel intervalle [a, c] de milieu ac ; s'il est en c → [ac, cb] ; s'il est en cb → [c, b] de milieu cb. Traduire chaque cas par les affectations de a, b, c, fc.

#### Solution
```python
def nb_zeros(im: array, angle: float) -> int:
    # Compter les lignes sans pixel noir après rotation.
    return histo_lignes(rotation(im, angle)).count(0)

def rotation_auto(im: array, a: float, b: float) -> array:
    c = (a + b) / 2
    fc = nb_zeros(im, c)
    while b - a > 0.1:  # plus grand que 0.1 degré
        ac = (a + c) / 2
        fac = nb_zeros(im, ac)
        cb = (c + b) / 2
        fcb = nb_zeros(im, cb)
        maxi = max(fac, fc, fcb)
        if fac == maxi:
            b = c
            c = ac
            fc = fac
        elif fc == maxi:
            a = ac
            b = cb
        else:
            a = c
            c = cb
            fc = fcb
    return rotation(im, (b + a) / 2)
```

Dans `nb_zeros`, on rectifie `histo_ligne` du DR en `histo_lignes`, nom défini en Q7. Si le maximum est en ac, le nouvel intervalle est [a, c] (milieu ac) ; s'il est en c, c'est [ac, cb] (milieu c, inchangé) ; s'il est en cb, c'est [c, b] (milieu cb).

Sous l'hypothèse d'un score strictement croissant puis strictement décroissant, si `fac >= fc`, le maximum ne peut pas être à droite de c. Le cas de droite se traite de même. Si c l'emporte, le maximum est entre ac et cb. En pratique, le nombre de lignes blanches peut présenter des paliers. Le code tranche alors les égalités par l'ordre des tests, sans garantie de conserver le meilleur angle.

> [!PIEGE]
> Ne pas oublier de mettre à jour `fc` (valeur au nouveau milieu) dans les cas où c change, sinon la comparaison `max(fac, fc, fcb)` de l'itération suivante est fausse.

### Q11
> [!INDICATION]
> Reprendre la numérotation de la figure 10 et ne relier que les pixels ayant un côté commun.

> [!INDICATION]
> Compter séparément les arêtes horizontales et les arêtes verticales. Chaque arête doit porter sa capacité.

#### Solution
Le graphe de la figure 10 comporte **9 sommets** et **12 arêtes** de capacité 5, six horizontales et six verticales. Les nombres entre crochets désignent les pixels.

```text
[1]──5──[2]──5──[3]
 │       │       │
 5       5       5
 │       │       │
[4]──5──[5]──5──[6]
 │       │       │
 5       5       5
 │       │       │
[7]──5──[8]──5──[9]
```

> [!METHODE]
> La source et le puits ne sont ajoutés qu'en Q12. Les arêtes de voisinage pénalisent ensuite les séparations entre pixels adjacents.

### Q12
> [!INDICATION]
> Construire la matrice ligne par ligne : ligne S = capacités S→i ; ligne i = 5 vers chaque voisin de i (symétrique) et 255 − val(i) vers P ; 0 ailleurs. Ordre des colonnes : S, 1, …, 9, P.

> [!INDICATION]
> Contrôler les voisins des pixels situés en fin de ligne. Quel écart d'indice correspond à un déplacement vertical ?

#### Solution
Dans l'ordre des sommets du DR, la partie triangulaire supérieure de la matrice des capacités est la suivante. Les tirets marquent les cases à laisser vides.

$$
\begin{array}{c|rrrrrrrrrrr}
 & S & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & P\\
\hline
S & 0 & 0 & 210 & 190 & 20 & 100 & 200 & 10 & 5 & 255 & 0\\
1 & - & 0 & 5 & 0 & 5 & 0 & 0 & 0 & 0 & 0 & 255\\
2 & - & - & 0 & 5 & 0 & 5 & 0 & 0 & 0 & 0 & 45\\
3 & - & - & - & 0 & 0 & 0 & 5 & 0 & 0 & 0 & 65\\
4 & - & - & - & - & 0 & 5 & 0 & 5 & 0 & 0 & 235\\
5 & - & - & - & - & - & 0 & 5 & 0 & 5 & 0 & 155\\
6 & - & - & - & - & - & - & 0 & 0 & 0 & 5 & 55\\
7 & - & - & - & - & - & - & - & 0 & 5 & 0 & 245\\
8 & - & - & - & - & - & - & - & - & 0 & 5 & 250\\
9 & - & - & - & - & - & - & - & - & - & 0 & 0\\
P & - & - & - & - & - & - & - & - & - & - & 0
\end{array}
$$

La ligne S donne la valeur de chaque pixel et la colonne P son complément à 255. Pour un pixel i, les seuls voisins d'indice supérieur sont celui de droite (i + 1, sauf en fin de ligne) et celui du dessous (i + 3, sauf en dernière ligne). On inscrit 5 pour chacun et 0 dans les autres cases à remplir.

Sur le seul sous-graphe de la figure 13, avec A = {S, 1, 2} et B = {P, 4}, les arcs de A vers B sont S→4 (20), 1→4 (5), 1→P (255), 2→P (45), de somme 325.

### Q13
> [!INDICATION]
> Lister les arcs du graphe du DR et leurs capacités. Edmonds-Karp : à partir du flot nul, prendre à chaque étape un plus court chemin (en nombre d'arêtes) de S à P dans le graphe résiduel, et augmenter le flot de la capacité résiduelle minimale de ce chemin.

> [!INDICATION]
> Quelles sont les branches qui permettent d'aller de S à P en deux arcs de capacité résiduelle strictement positive ?

> [!INDICATION]
> Quand ces chemins sont épuisés, repérer le pixel encore accessible depuis S. Suivre les flèches qui en partent pour trouver un éventuel détour.

#### Solution
Le DR ne garde que S, les pixels 1, 2 et 4 et P. Les liaisons entre pixels sont **1 ↔ 2 et 1 ↔ 4**, de capacité 5 dans chaque sens.

À chaque étape d'Edmonds-Karp, on choisit un chemin de S à P de longueur minimale en nombre d'arcs parmi ceux dont toutes les capacités résiduelles sont strictement positives. Le critère supplémentaire de somme minimale des étiquettes mentionné p. 11 est incompatible avec ce choix. Au départ, les deux chemins admissibles en deux arcs ont chacun une somme de 255, tandis que S→4→1→2→P donne 75 en quatre arcs.

On part du flot nul et on augmente le flot du minimum des capacités résiduelles du chemin choisi.

- Étape 1. Sur $S \to 2 \to P$, on ajoute $\min(210,45)=45$.
- Étape 2. Sur $S \to 4 \to P$, on ajoute $\min(20,235)=20$.
- Étape 3. Sur $S \to 2 \to 1 \to P$, on ajoute $\min(165,5,255)=5$.

Voici les étiquettes à reporter après chaque étape. Comme aux figures 11 et 12, on indique pour chaque flèche le flot sur sa capacité, puis la capacité encore disponible sur cette flèche.

| Arc | Flot 1 | Reste 1 | Flot 2 | Reste 2 | Flot 3 | Reste 3 |
|---|---:|---:|---:|---:|---:|---:|
| S→1 | 0/0 | 0 | 0/0 | 0 | 0/0 | 0 |
| S→2 | 45/210 | 165 | 45/210 | 165 | 50/210 | 160 |
| S→4 | 0/20 | 20 | 20/20 | 0 | 20/20 | 0 |
| 1→2 | 0/5 | 5 | 0/5 | 5 | 0/5 | 5 |
| 2→1 | 0/5 | 5 | 0/5 | 5 | 5/5 | 0 |
| 1→4 | 0/5 | 5 | 0/5 | 5 | 0/5 | 5 |
| 4→1 | 0/5 | 5 | 0/5 | 5 | 0/5 | 5 |
| 1→P | 0/255 | 255 | 0/255 | 255 | 5/255 | 250 |
| 2→P | 45/45 | 0 | 45/45 | 0 | 45/45 | 0 |
| 4→P | 0/235 | 235 | 20/235 | 215 | 20/235 | 215 |

Avec le flot net antisymétrique de la p. 10, le résiduel total de 1 vers 2 à l'étape 3 vaut $5-(-5)=10$. Aux 5 unités propres à la flèche 1→2 s'ajoute la possibilité d'annuler les 5 unités envoyées de 2 vers 1.

Depuis S, on ne peut plus atteindre que 2. Les arcs 2→P et 2→1 sont saturés, donc il n'existe plus de chemin vers P. Le flot maximal vaut

$$\boxed{f_{\max} = 45 + 20 + 5 = 70}$$

> [!METHODE]
> Un parcours en largeur trouve un chemin augmentant de longueur minimale en nombre d'arcs. Si l'on envoie un flot sur un arc, on peut ensuite l'annuler en sens inverse, même si ce sens ne figure pas sur le dessin.

### Q14
> [!INDICATION]
> Dans le graphe résiduel final, A = S + tous les sommets accessibles depuis S par des arcs de résiduel strictement positif. Quels sommets restent atteignables ?

> [!INDICATION]
> La capacité de la coupe = somme des capacités des arcs (originaux) allant de A vers B. Vérifier qu'elle égale le flot maximal (théorème flot max / coupe min).

#### Solution
Dans le graphe résiduel final, S→2 a encore une capacité de 160. Les arcs S→1, S→4, 2→P et 2→1 ont une capacité résiduelle nulle. Les sommets accessibles depuis S forment donc le premier des deux ensembles suivants.

$$A = \{S,\, 2\}$$

$$B = \{1,\, 4,\, P\}$$

La capacité de la coupe est la somme des capacités des arcs orientés de A vers B :

$$
\begin{aligned}
c(A,B) &= c(S,1) + c(S,4) + c(2,1) + c(2,P) \\
       &= 0 + 20 + 5 + 45 \\
       &= \boxed{70}.
\end{aligned}
$$

Cette capacité est égale à la valeur du flot maximal. Le théorème du flot maximal et de la coupe minimale confirme que la coupe réalisée est minimale.

### Q15
> [!INDICATION]
> Quelles capacités relient un pixel clair à S, et un pixel sombre à P ? En déduire de quel côté (A ou B) se range le fond, et de quel côté le caractère.

> [!INDICATION]
> Quel rôle jouent les arêtes de capacité 5 entre voisins dans le résultat (figure 14) ?

#### Solution
L'arête S→i a pour capacité la valeur du pixel i (grande pour un pixel clair) et l'arête i→P a pour capacité 255 − val(i) (grande pour un pixel sombre) : la coupe range donc **du côté de S (ensemble A) les pixels clairs, c'est-à-dire le fond**, et **du côté de P (ensemble B) les pixels sombres, c'est-à-dire le caractère**. Sur la figure 14, les pixels du « t » restauré appartiennent à B (valeur 0, noir) et le fond à A (valeur 255, blanc).

Chaque paire de voisins séparés par la coupe coûte 5. Cette pénalité peut faire basculer un pixel de gris intermédiaire du côté de ses voisins. Elle ne suffit pas à éliminer tout bruit. Par exemple, un pixel noir isolé parmi quatre blancs coûte 20 à conserver et 255 à blanchir. Sur la figure 14, le contour du « t » est net, avec des marches d'escalier dues à la faible résolution.

L'expression `numpy.int_(numpy.logical_not(sgm))` produit des valeurs 0 et 1. Pour retrouver le codage 0 et 255 de la Q3, il suffit de les multiplier par 255.

> [!METHODE]
> Coupe de graphe pour la segmentation d'image : attache source/puits = vraisemblance d'appartenir au fond/à l'objet, arêtes de voisinage = coût de la frontière ; la coupe minimale (via le flot maximal) donne la segmentation optimale au sens de cette énergie.

#### Compléments de cours — Partie II (rotation, segmentation, flot maximal)

**Rotation et interpolation bilinéaire.** Pour tourner une image sans trous, on parcourt l'image d'arrivée : à chaque pixel (ni, nj), l'antécédent (x, y) est obtenu par la rotation inverse (angle −α) centrée en $(p//2,\, q//2)$. La valeur du pixel virtuel (x, y) est l'interpolation bilinéaire des 4 voisins entiers : interpolation selon y sur les deux lignes x0 = int(x) et x1 = x0+1, puis selon x entre les deux résultats. Hors de l'image, on met du blanc (255). **Piège du uint8** : l'arithmétique non signée est modulo 256 (18 − 23 = 251), d'où l'obligation de convertir en int/float avant les calculs.

**Segmentation par histogramme.** Sur une image binarisée, l'histogramme du nombre de pixels noirs par ligne fait apparaître les blocs de texte (zones à compte non nul) séparés par des zéros ; la détection de blocs est un automate à deux états. L'orientation correcte maximise le nombre de zéros de cet histogramme ; la recherche par **dichotomie** compare les valeurs en ac, c et cb. Chaque itération divise par deux la largeur de l'intervalle. Seule la valeur au milieu c doit être calculée avant la boucle du DR.

**Flot maximal et coupe minimale.** Un flot f vérifie : antisymétrie f(p,q) = −f(q,p), conservation aux nœuds intermédiaires (loi de Kirchhoff), et f(e) ≤ w(e). Le graphe résiduel porte les capacités résiduelles r(e) = w(e) − f(e). **Edmonds-Karp** : répéter — prendre un plus court chemin (en nombre d'arêtes) de S à P dans le résiduel, augmenter de min r(e) sur ce chemin, mettre à jour le résiduel — jusqu'à inexistence de chemin. **Théorème** : valeur du flot maximal = capacité de la coupe minimale ; la coupe s'obtient en prenant A = sommets accessibles depuis S dans le résiduel final. **Application image** (`maxflow`) : S→i = val(i), i→P = 255−val(i), arêtes de voisinage = 5 ; `get_grid_segments` donne le côté de chaque pixel, et `logical_not` échange les deux classes pour obtenir l'image binaire restaurée.

## Partie III — Détermination des caractères

Dernière partie : une base de données relationnelle de fontes/caractères (SQL), puis la classification par **K plus proches voisins**. **Rappel de cours** : SQL — `SELECT ... FROM ... WHERE ...` (avec `AND`), jointure `JOIN ... ON`, agrégation `GROUP BY ... COUNT(*)` ; en Python, `str.split('_')` découpe une chaîne, `list.index(val)` renvoie la position ; distance euclidienne entre images $d = \sqrt{\sum (p_{ij}-q_{ij})^2}$ ; tri fusion en $\Theta(n\log n)$ ; extraction des K plus petits éléments par insertion dans une liste triée de taille K en $\Theta(nK)$.

### Q16
> [!INDICATION]
> Une seule table suffit (FONTES). Trois conditions dans le WHERE : égalité sur nom, égalité sur style, et un encadrement de taille — comment inclure les deux bornes dans les comparaisons ?

#### Solution
```sql
SELECT id
FROM FONTES
WHERE nom = 'Zurich'
  AND style = 'romain'
  AND taille >= 10 AND taille <= 16;
```

### Q17
> [!INDICATION]
> Il faut joindre CARACTERES et SYMBOLES (clé étrangère id_symbole = clé primaire id) pour filtrer sur le label, puis sélectionner le nom de fichier.

#### Solution
```sql
SELECT c.fichier
FROM CARACTERES c
JOIN SYMBOLES s ON c.id_symbole = s.id
WHERE s.label = 'A';
```

### Q18
> [!INDICATION]
> Trois tables à joindre (CARACTERES, SYMBOLES, FONTES). Même filtre que Q16 sur la fonte, puis compter par label de symbole : quelle clause groupe les résultats, et quelle fonction d'agrégation compte ?

#### Solution
```sql
SELECT s.label, COUNT(*) AS nb
FROM CARACTERES c
JOIN SYMBOLES s ON c.id_symbole = s.id
JOIN FONTES f ON c.id_fonte = f.id
WHERE f.nom = 'Zurich'
  AND f.style = 'romain'
  AND f.taille >= 10 AND f.taille <= 16
GROUP BY s.label;
```

> [!METHODE]
> Pour compter les caractères par symbole, `WHERE` filtre les lignes avant le regroupement par `s.label`. `COUNT(*)` compte ensuite les lignes de chaque groupe.

### Q19
> [!INDICATION]
> Exécuter la fonction pas à pas sur "Zurich Light BT_majuscules18_10.png" : que vaut chaque `split` ? Combien de caractères faut-il retirer à car[1] (lesquels ?) pour retrouver une catégorie de la liste `categories` ?

> [!INDICATION]
> `symboles[ind][int(num)]` : ind est la position de la catégorie dans `categories`, num est l'identifiant du symbole dans la chaîne de cette catégorie. Quelle lettre obtient-on ?

#### Solution
Avec `nomFichier = "Zurich Light BT_majuscules18_10.png"` :

- `car = ["Zurich Light BT", "majuscules18", "10.png"]` ;
- `num = "10"` ;
- `var = "majuscules"` (on retire les deux derniers caractères de `"majuscules18"`, c'est-à-dire les chiffres de la taille) ;
- `ind = categories.index("majuscules") = 0` ;
- la fonction renvoie `symboles[0][int("10")]`, c'est-à-dire la 11ᵉ lettre de `"ABCDEFGHIJKLMNOPQRSTUVWXYZ"` :

$$\boxed{\text{retour} = \texttt{"K"}}$$

ce qui est cohérent avec l'énoncé (majuscule K de la police Zurich Light BT, taille 18).

> [!PIEGE]
> Le nom de fichier encode fonte + catégorie + taille + id du symbole : `car[1][:-2]` enlève les **deux derniers caractères** (la taille, ex. "18"), pas seulement le dernier.

### Q20
> [!INDICATION]
> Les clés du dictionnaire sont tous les symboles individuels : ce sont les caractères des 4 chaînes de la liste `symboles` (79 symboles au total). Initialiser chaque clé avec une liste vide.

> [!INDICATION]
> Pour chaque fichier : lire le symbole avec `lire_symbole_fichier`, lire l'image avec `imread`, et ajouter le tableau à la liste de ce symbole.

#### Solution
```python
def lire_donnees_ref(fichiers_car_ref: list) -> dict:
    carac_ref = {}
    for chaine in symboles:        # symboles : liste de 4 chaînes
        for sym in chaine:         # chaque caractère est une clé du dict
            carac_ref[sym] = []
    for nomFichier in fichiers_car_ref:
        sym = lire_symbole_fichier(nomFichier)
        img = imread(nomFichier)
        carac_ref[sym].append(img)
    return carac_ref
```

### Q21
> [!INDICATION]
> Double boucle sur les pixels des deux images (supposées de mêmes dimensions) : accumuler (p_ij − q_ij)², puis prendre la racine carrée.

#### Solution
```python
def distance(im1: array, im2: array) -> float:
    p, q, _ = dimension(im1)
    d = 0.0
    for i in range(p):
        for j in range(q):
            # Convertir avant la soustraction pour éviter le débordement en uint8.
            ecart = float(im1[i][j]) - float(im2[i][j])
            d = d + ecart ** 2
    return d ** 0.5
```

C'est la distance euclidienne entre les deux images : $d = \sqrt{\sum_{i,j} (p_{ij} - q_{ij})^2}$. Complexité : $\Theta(p\,q)$ par image de référence.

### Q22
> [!INDICATION]
> Pour chaque clé (symbole) du dictionnaire, construire une liste contenant la distance entre carac_test et chaque image de référence de ce symbole.

#### Solution
```python
def calcul_distances(carac_ref: dict, carac_test: array) -> dict:
    distances = {}
    for sym in carac_ref:
        # Conserver une liste par symbole, même sans image de référence.
        distances[sym] = []
        for img in carac_ref[sym]:
            distances[sym].append(distance(img, carac_test))
    return distances
```

### Q23
> [!INDICATION]
> Comparer le coût du tri rapide et celui du tri par partition-fusion quand les partitions du tri rapide sont très déséquilibrées.

#### Solution
On peut utiliser le **tri fusion**, dont la complexité temporelle dans le pire des cas est :

$$\boxed{\Theta(n \log n)}$$

où n est le nombre total d'images de référence (tous symboles confondus). Chaque niveau de fusion traite au total un nombre linéaire d'éléments et la division en deux à chaque étape donne un nombre logarithmique de niveaux.

> [!PIEGE]
> Le tri rapide (quicksort) a un pire cas en $\Theta(n^2)$ ; pour une garantie dans le pire cas, préférer le tri fusion.

### Q24
> [!INDICATION]
> Pour la première zone, repérer la liste que doit parcourir l'indice `j`. Sa taille est-elle nécessairement K ?

> [!INDICATION]
> Pour la deuxième zone, comparer le candidat au dernier voisin. Pour la troisième, à quelle condition doit-on décaler le voisin d'indice `k - 1` vers la droite ?

#### Solution
Les trois zones manquantes :

```python
def Kvoisins(distances: dict, K: int) -> list:
    voisins = [(float("inf"), "") for k in range(K)]
    for lettre in distances:
        d = distances[lettre]
        for j in range(len(d)):                             # zone 1
            if d[j] < voisins[K - 1][0]:                    # zone 2
                k = len(voisins) - 1
                while k > 0 and voisins[k - 1][0] > d[j]:   # zone 3
                    voisins[k] = voisins[k - 1]
                    k = k - 1
                voisins[k] = [d[j], lettre]
    return voisins
```

- La zone 1, `len(d)`, permet de parcourir toutes les distances du symbole courant.
- La zone 2, `d[j] < voisins[K - 1][0]`, retient un candidat s'il améliore la dernière distance de la liste triée.
- La zone 3, `k > 0 and voisins[k - 1][0] > d[j]`, décale les voisins plus éloignés tant qu'il en reste à gauche. L'affectation fournie insère alors le candidat à sa place.

> [!METHODE]
> Extraire les K plus petits éléments d'un flux de n valeurs : maintenir une liste triée de taille K et y insérer chaque candidat (décalage vers la droite) — c'est un **tri par insertion de taille bornée**.

### Q25
> [!INDICATION]
> Compter : pour chaque distance (n au total), combien de décalages au pire dans la liste de taille K ?

> [!INDICATION]
> Lorsque K est borné par 5, comment le coût de cette sélection évolue-t-il avec n ? Comparer avec la Q23.

#### Solution
Pour chacune des n distances, le test coûte un temps constant et l'insertion décale au plus $K-1$ éléments. Si les distances arrivent dans l'ordre strictement décroissant, chaque candidat se place en tête et ces $K-1$ décalages ont toujours lieu, y compris lorsque des cases contiennent encore l'infini. Le coût initial de $\Theta(K)$ pour créer la liste est absorbé. La complexité dans le pire des cas vaut donc

$$\boxed{\Theta(n\,K)}$$

Avec $1 \le K \le 5$, le coût est linéaire en n, ce qui est asymptotiquement préférable à un tri complet en $\Theta(n\log n)$ (pour n = 320 × 79 ≈ 25 000, log₂ n ≈ 15 > 5).

### Q26
> [!INDICATION]
> Parcourir la liste des K voisins, compter les occurrences de chaque symbole (dictionnaire compteur), et renvoyer la clé de valeur maximale.

#### Solution
```python
def symbole_majoritaire(voisins: list) -> str:
    compte = {}
    for d, sym in voisins:
        if sym not in compte:
            compte[sym] = 0
        compte[sym] = compte[sym] + 1
    # À égalité d'effectifs, garder le premier symbole dans l'ordre des distances.
    meilleur = voisins[0][1]
    for d, sym in voisins:
        if compte[sym] > compte[meilleur]:
            meilleur = sym
    return meilleur
```

Pour $1 \le K \le n$, la liste contient K voisins. On compte les occurrences, puis on retient le symbole le plus fréquent en $\Theta(K)$. En cas d'égalité, le sujet ne fixe pas de règle. La comparaison stricte donne ici priorité au symbole dont la première occurrence est la plus proche.

> [!METHODE]
> Compter toutes les voix avant de départager les ex æquo permet d'utiliser l'ordre des voisins pour trancher.

### Q27
> [!INDICATION]
> Comparer les lignes 1 et 2 à base fixée, puis les lignes 1, 3 et 5 à K fixé. Que devient le vote quand chaque symbole n'a qu'une image de référence ?

> [!INDICATION]
> Quels paramètres de la base changent en même temps ? Peut-on isoler l'effet de chacun à partir de ce tableau ?

#### Solution
Avec 79 images, seuls le « B » et la virgule sont corrects dans « Bssi!-, » (2 sur 7). Il n'y a qu'une référence par symbole. Pour K = 4, les quatre voisins ont donc une voix chacun et la règle de Q26 retient le plus proche, comme pour K = 1.

Avec 40 fontes proches de celle du texte (3 160 images), le résultat « Bsauté, » ne comporte qu'une erreur, un « s » à la place du « e ». Avec 40 fontes pour 8 polices (25 280 images), les sept caractères de « Beauté, » sont reconnus. **K = 1 et K = 4 donnent les mêmes résultats** pour chaque base. Sur cet exemple, la reconnaissance s'améliore quand la base s'enrichit. Sa taille et sa diversité variant ensemble, le tableau ne permet pas de séparer leurs effets.

> [!PIEGE]
> Un seul mot a été testé. L'égalité des résultats observés ne garantit pas que K soit sans effet sur d'autres textes.

#### Compléments de cours — Partie III (SQL et KNN)

**SQL.** `SELECT id FROM FONTES WHERE taille >= 10 AND taille <= 16` inclut les deux bornes. La jointure `JOIN SYMBOLES s ON c.id_symbole = s.id` relie `CARACTERES c` aux symboles. On peut grouper par `GROUP BY s.label` avec `COUNT(*)`, `SUM(...)`, etc. dans le SELECT. Schéma ici : SYMBOLES(id, label, catégorie) — 1 symbole, plusieurs caractères ; FONTES(id, nom, famille, taille, graisse, style) — 1 fonte, plusieurs caractères ; CARACTERES(id, id_symbole, id_fonte, fichier) fait le lien.

**Nommage des fichiers.** `nomFonte + "_" + nomCatégorie + taillePolice + "_" + idSymbole + ".png"` : le décodage par `split('_')` donne [fonte, catégorie+taille, id+extension] ; `car[1][:-2]` enlève la taille, `car[2].split('.')[0]` isole l'id, et `categories.index(var)` + `symboles[ind][int(num)]` retrouvent le symbole.

**K plus proches voisins (KNN) sur des images.** Distance = norme euclidienne des différences pixel à pixel, $d = \sqrt{\sum_{i,j}(p_{ij}-q_{ij})^2}$, en $\Theta(pq)$ par paire. Les distances sont regroupées par symbole dans un dictionnaire ; on extrait les K plus petites (par tri complet en $\Theta(n\log n)$, ou, pour K petit, par insertion dans une liste triée de taille K en $\Theta(nK)$) ; le symbole majoritaire parmi ces K voisins est la classe retenue. **Leçon du tableau de résultats**. Pour le mot testé, les deux valeurs de K donnent les mêmes résultats et les bases plus riches réduisent le nombre d'erreurs.

## Bilan

**Méthodes à retenir** :

- **Images et complexité** : 8 bits par composante ; taille = pixels × composantes × bits ; un traitement en temps constant par pixel est en $\Theta(pq)$ ; binarisation par seuillage (Q1–Q3).
- **Rotation** : parcourir l'image d'arrivée, antécédent par rotation inverse, interpolation bilinéaire des 4 voisins, blanc hors image ; convertir les uint8 en int avant les calculs (modulo 256) (Q4–Q6).
- **Segmentation** : histogramme des pixels noirs par ligne, détection de blocs par automate à deux états, orientation optimale par dichotomie ($\lceil\log_2((b-a)/\varepsilon)\rceil$ itérations si $b-a>\varepsilon$, aucune sinon) (Q7–Q10).
- **Flot maximal / coupe minimale** : Edmonds-Karp (plus court chemin augmentant), A regroupe les sommets accessibles depuis S dans le résiduel final. Sur le graphe réduit du DR, flot max = 70, coupe A = {S, 2}, B = {1, 4, P} de capacité 70 ; application à la restauration d'image via les arêtes S→i = val(i), i→P = 255−val(i), voisinage = 5 (Q11–Q15).
- **SQL** : filtres (`WHERE`, `AND`), jointures (`JOIN ON`), agrégation (`GROUP BY` + `COUNT(*)`) (Q16–Q18).
- **KNN** : distance euclidienne entre images $\Theta(pq)$ ; extraction des K minima en $\Theta(nK)$ plutôt que tri complet $\Theta(n\log n)$ quand K est petit ; la base de référence doit couvrir la variabilité des fontes (Q19–Q27).

**Prérequis à revoir** : représentation binaire et taille mémoire, complexité des boucles imbriquées, rotation de matrices et interpolation, dichotomie, parcours de graphes, SQL (jointures, agrégats), tris et complexité, classification par K plus proches voisins.

**Questions classiques transposables** : Q1 (taille d'image), Q2 (complexité Θ(pq)), Q5 (rotation avec interpolation), Q6 (piège uint8), Q8 (détection de blocs), Q9 (dichotomie), Q13–Q14 (Edmonds-Karp et coupe), Q16–Q18 (SQL jointure + GROUP BY), Q21 (distance euclidienne), Q24–Q25 (K minima en Θ(nK)), Q27 (influence de la base en KNN).

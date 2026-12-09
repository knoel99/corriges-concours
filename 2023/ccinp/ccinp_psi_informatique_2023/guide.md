# CCINP PSI — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'Informatique mutualisée avec E3A-PolychTech, filière PSI, session 2023 : **durée 3 h, calculatrices interdites**, langage **Python imposé** (sauf bases de données en SQL), programmes à rendre sous forme définitive et commentés sur le document réponse. Le sujet, « Reconnaissance optique de caractères » (OCR), enchaîne les étapes de la numérisation d'un document : acquisition (Partie I), prétraitement et segmentation (Partie II), reconnaissance des caractères (Partie III).

**Découpage et notions mobilisées** — 3 parties, **27 questions** :

- **Partie I — Acquisition d'un document (Q1–Q3)** : codage binaire (taille d'un mot), résolution d'image (ppp, pouce ≈ 2,5 cm), taille mémoire, conversion en niveaux de gris (`array` = liste de listes), complexité, binarisation par seuil ;
- **Partie II — Reconnaissance du document (Q4–Q15)** : rotation 2D et interpolation bilinéaire, arithmétique `uint8` et débordement, histogramme de pixels noirs et détection de blocs, trichotomie (recherche du maximum unimodal), graphes de flot : capacités, graphe résiduel, Edmonds-Karp, coupe minimale, théorème flot maximal = coupe minimale ;
- **Partie III — Détermination des caractères (Q16–Q27)** : modèle relationnel et SQL (SELECT, WHERE, BETWEEN, JOIN, GROUP BY, COUNT), puis classification K-NN : distance euclidienne entre images, dictionnaire de distances, sélection des K plus petits éléments par insertion (Θ(nK) contre Θ(n log n)), vote majoritaire.

**Difficulté et gestion du temps** : 3 h pour 27 questions, soit environ 6–7 minutes par question en moyenne. Les questions rapides à ne pas manquer : Q1–Q3 (calculs directs), Q6 (question de cours), Q16–Q18 (SQL classique), Q19–Q22 (fonctions courtes), Q26 (vote majoritaire). Les questions les plus lourdes sont Q5 et Q10 (fonctions à compléter sur le DR), Q12–Q14 (graphe de flot) : les préparer au brouillon. La Partie II concentre la difficulté (interpolation, trichotomie, flot max) ; la Partie III est plus régulière.

**Limite de la source** : extraction texte sans OCR des figures ; les figures 1 à 14 sont des images. Les propositions de la Q4 et les étiquettes des graphes des Q11–Q13 figurent dans le texte du document réponse ; pour la figure 14 (Q15), la réponse est conceptuelle. Method + réponse déductible du texte partout ; rien d'inventé.

## Partie I — Acquisition d'un document

**Rappel de cours.** Une image couleur est une matrice de $p \\times q$ pixels, chaque pixel étant un triplet (R, G, B) d'entiers de 0 à 255. Le type `array` du sujet est une liste de listes. La résolution en ppp (pixels par pouce) se convertit en pixels par cm sachant que 1 pouce ≈ 2,5 cm. La conversion en niveaux de gris utilise la pondération perceptive `0,299 R + 0,587 G + 0,114 B`. La **complexité** d'un algorithme qui parcourt chaque pixel une fois avec un travail constant par pixel est $\\Theta(p q)$. La **binarisation** remplace chaque niveau de gris par 0 (noir) ou 255 (blanc) selon une comparaison à un seuil.

### Q1
> [!INDICATION]
> Une composante couleur prend 256 valeurs distinctes (0 à 255) : quelle puissance de 2 faut-il pour les coder ?

> [!INDICATION]
> Convertir 300 ppp en pixels par cm (1 pouce ≈ 2,5 cm), appliquer aux deux dimensions du A4 ; pour la taille du fichier, compter les 3 composantes et les bits par composante.

#### Solution
Les entiers de 0 à 255 sont au nombre de 256 = 2^8 : il faut un mot de **8 bits** (un octet) par composante couleur.

$$\\boxed{\\text{taille du mot} = 8\\ \\text{bits}}$$

300 ppp = 300 pixels / 2,5 cm = 120 pixels/cm. Le format A4 (21 cm × 29,7 cm) donne :

$$\\boxed{21 \\times 120 = 2520\\ \\text{px en largeur}, \\qquad 29{,}7 \\times 120 = 3564\\ \\text{px en hauteur}}$$

soit $p \\times q = 3564 \\times 2520$ pixels. Taille du fichier (3 composantes × 8 bits par pixel) :

$$\\boxed{3564 \\times 2520 \\times 3 \\times 8 = 215\\,550\\,720\\ \\text{bits} \\approx 2{,}16 \\times 10^{8}\\ \\text{bits} \\approx 26{,}9\\ \\text{Mo}}$$

> [!PIEGE]
> Ne pas oublier les 3 composantes couleur ni la conversion pouce → cm ; le pouce vaut environ 2,5 cm, pas 2,54 cm (valeur arrondie de l'énoncé).

### Q2
> [!INDICATION]
> La fonction comporte une double boucle sur tous les pixels ; quel est le travail effectué à l'intérieur, par pixel ?

#### Solution
Un parcours complet des $n_0 \\times n_1$ pixels avec un nombre constant d'opérations par pixel (et `initialise` en $\\Theta(n_0 n_1)$ également) :

$$\\boxed{\\text{complexité} = \\Theta(n_0\\, n_1) = \\Theta(n)\\ \\text{avec}\\ n = n_0 n_1\\ \\text{pixels}}$$

### Q3
> [!INDICATION]
> Parcourir l'image en niveaux de gris, comparer chaque pixel au seuil, écrire 255 ou 0 dans une image résultat construite avec `initialise`.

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

> [!PIEGE]
> Le test est **strictement supérieur** (`>`) : un pixel exactement égal au seuil devient noir (0).

## Partie II — Reconnaissance du document

**Rappel de cours — rotation et interpolation.** Pour tourner un point $(i, j)$ d'angle $\\alpha$ autour du centre O de l'image, on applique la matrice de rotation à son vecteur centré. Pour remplir l'image d'arrivée sans trou, on parcourt chaque pixel $(n_i, n_j)$ de l'image d'arrivée et l'on cherche son antécédent $(x, y)$ par la rotation d'angle $-\\alpha$ (matrice inverse) : c'est un couple de réels. L'**interpolation bilinéaire** approche la valeur en $(x, y)$ par trois interpolations linéaires successives : selon $y$ sur la ligne $\\mathrm{int}(x)$, selon $y$ sur la ligne $\\mathrm{int}(x)+1$, puis selon $x$ entre les deux résultats. La fonction `lineaire(x, x0, x1, pix0, pix1)` réalise l'interpolation linéaire de `pix0` (pris en `x0`) et `pix1` (pris en `x1`) au point `x`.

**Rappel de cours — arithmétique non signée.** `uint8` code un entier sur 8 bits, de 0 à 255 ; toute opération arithmétique y est calculée **modulo 256** : une soustraction qui rendrait négatif « boucle » vers le haut.

### Q4
> [!INDICATION]
> L'interpolation bilinéaire enchaîne trois appels à `lineaire` : selon $y$ sur la ligne $x_0$, selon $y$ sur la ligne $x_1$, puis selon $x$ entre les deux valeurs obtenues. Parmi les 4 propositions, repérer celle qui suit cet ordre avec les bons indices.

> [!INDICATION]
> Test de contrôle : si $(x, y) = (x_0, y_0)$ (coin inférieur gauche), la fonction doit redonner exactement `im[x0][y0]` ; éliminer les propositions qui échouent à ce test (ou aux 3 autres coins).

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

Les trois autres propositions mélangent les indices (par exemple `im[x1][y1]` dans l'interpolation de la première ligne) ou effectuent la dernière interpolation selon la mauvaise coordonnée (`y` au lieu de `x`).

> [!METHODE]
> Pour choisir une formule d'interpolation, tester les cas limites (les 4 coins du carré) : la valeur doit coïncider avec le pixel du coin.

### Q5
> [!INDICATION]
> On parcourt l'image d'arrivée : pour chaque pixel $(n_i, n_j)$, appliquer au vecteur centré la rotation d'angle $-\\alpha$ (matrice inverse de celle de l'énoncé) pour obtenir le point virtuel $(x, y)$, puis reporter le centre (ajouter p//2, q//2).

> [!INDICATION]
> L'angle est en degrés : le convertir en radians. Initialiser l'image résultat à 255 (blanc) ; n'affecter `bilineaire` que si le point virtuel est dans l'image (test sur x et y).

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

> [!PIEGE]
> `math.cos`/`math.sin` travaillent en **radians** : d'où le `* pi / 180`. Oublier la conversion est l'erreur classique.

> [!PIEGE]
> Au bord de l'image, si $\\mathrm{int}(x) = p-1$ (ou $\\mathrm{int}(y) = q-1$), `bilineaire` accéderait à l'indice p (hors limites) : on peut restreindre le test à $x < p-1$, $y < q-1$, ou clamper les indices ; les pixels concernés restent de toute façon au bord.

### Q6
> [!INDICATION]
> Mémoire : combien d'octets par valeur selon le type (8 bits, 32 bits, 64 bits, entier Python) ? Et dans quel format sont stockées les images usuelles ?

> [!INDICATION]
> En `uint8`, la soustraction est modulo 256 : que vaut −5 modulo 256 ? Penser au résultat de 18 − 23 comme entier non signé sur 8 bits.

#### Solution
**Intérêt des 8 bits** : 1 octet par pixel (et par composante), soit un gain mémoire d'un facteur 4 à 8 par rapport à des entiers 32 ou 64 bits, des images qui tiennent en cache, des boucles plus rapides, et le format natif des fichiers image (`uint8`).

**Problème** : en `uint8`, 18 − 23 est calculé modulo 256 :

$$\\boxed{18 - 23 \\equiv -5 \\equiv 251 \\pmod{256}}$$

On obtient 251 (quasi blanc) au lieu d'une valeur négative — ou de 0 après écrêtage — là où l'on attendait du noir : c'est le débordement qui produit la pixellisation de la figure 5. Remède : convertir en entier signé (ou flottant) avant l'opération, par exemple `int(a) - int(b)` ou un tableau en `int16`/`int32`.

**Rappel de cours — segmentation.** Sur une image binarisée (pixels 0 ou 255), on construit la liste du nombre de pixels noirs par ligne ; les lignes de texte apparaissent comme des blocs de valeurs non nulles séparés de zéros (zones blanches). Un **bloc** commence au premier élément non nul après des zéros et se termine au dernier élément non nul avant le prochain zéro.

### Q7
> [!INDICATION]
> Deux boucles : pour chaque ligne, compter les pixels noirs (valeur 0) sans utiliser `count`, puis stocker le compteur dans une liste.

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

### Q8
> [!INDICATION]
> Repérer les transitions : début d'un bloc = premier élément non nul alors qu'on était hors bloc ; fin = premier zéro alors qu'on était dans un bloc. Maintenir une variable `deb` (-1 hors bloc).

> [!INDICATION]
> Ne pas oublier le bloc éventuel qui court jusqu'à la fin de la liste (après la boucle).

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

La fonction renvoie la liste des couples `[début, fin]` des blocs, par exemple `[[8, 36], [38, 64], …]` comme dans l'énoncé.

> [!PIEGE]
> Sans le `if deb != -1` final, un bloc se terminant à la dernière ligne de l'image serait perdu.

**Rappel de cours — trichotomie.** Pour maximiser une fonction unimodale (un seul maximum) sur $[a, b]$, on évalue en $ac = (a+c)/2$, $c = (a+b)/2$ et $cb = (c+b)/2$, et l'on remplace l'intervalle par celui qui entoure le plus grand des trois. À chaque tour, la longueur de l'intervalle est divisée par 2.

### Q9
> [!INDICATION]
> À chaque itération, le nouvel intervalle ([a, c], [c, b] ou [ac, cb]) a quelle longueur par rapport à [a, b] ? Au bout de k itérations, que vaut la longueur ? En déduire k pour atteindre la précision ε.

> [!INDICATION]
> Nom de la méthode : recherche du maximum d'une fonction unimodale sur un intervalle (variante de quelle méthode classique ?).

#### Solution
**Trichotomie.** À chaque itération, le nouvel intervalle — $[a, c]$, $[c, b]$ ou $[ac, cb]$ — a pour longueur $(b-a)/2$. Après $k$ itérations, la longueur vaut $(b-a)/2^k$, et la boucle s'arrête dès qu'elle est $\\le \\varepsilon$, ce qui arrive toujours :

$$\\boxed{k = \\left\\lceil \\log_2 \\frac{b-a}{\\varepsilon} \\right\\rceil \\ \\text{itérations au plus}}$$

Le nombre d'évaluations de `nb_zeros` est $O(\\log((b-a)/\\varepsilon))$ : **l'algorithme termine**.

> [!METHODE]
> Dichotomie = on coupe l'intervalle en deux (signe de f). Trichotomie = on coupe en trois (comparaison de f en deux points intérieurs) pour un extremum ; ici, variante à trois points ac, c, cb.

### Q10
> [!INDICATION]
> Trois cas selon que le maximum des trois valeurs est en ac, en c ou en cb. Dans chaque cas, quel est le « nouvel intervalle entourant le maximum » ? (Indice : le milieu de [ac, cb] est c.)

> [!INDICATION]
> Compléter le squelette du DR : branche 1 (max en ac) -> [a, c] ; branche 2 (max en c) -> [ac, cb] ; branche 3 (max en cb) -> [c, b]. La boucle s'arrête quand b − a ≤ 0,1 ; on renvoie l'image tournée de l'angle milieu final.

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

> [!PIEGE]
> Dans `nb_zeros` (donné dans le DR), l'appel `histo_ligne(imr)` désigne la fonction `histo_lignes` de la Q7 (coquille de nom dans l'énoncé).

**Rappel de cours — flots et coupes.** Un graphe pondéré orienté a une source S et un puits P. Un flot f vérifie : antisymétrie f(p,q) = −f(q,p), conservation en tout sommet hors S, P (loi des nœuds), et f(e) ≤ capacité w(e). Le **graphe résiduel** porte la capacité résiduelle r(e) = w(e) − f(e) dans chaque sens. **Edmonds-Karp** : tant qu'il existe un chemin de S à P à arcs non saturés, prendre un plus court (en nombre d'arcs), augmenter le flot du min des r(e) sur le chemin, mettre à jour le résiduel (arcs inverses compris). **Coupe** : partition (A, B) avec S ∈ A, P ∈ B ; capacité = somme des capacités des arcs de A vers B. Théorème : **flot maximal = coupe minimale** ; après Edmonds-Karp, A = sommets atteints depuis S par des arcs non saturés.

### Q11
> [!INDICATION]
> 9 sommets-pixels disposés en grille 3×3, plus S et P. Arêtes de voisinage entre pixels 4-adjacents (horizontalement et verticalement), capacité 5. Arêtes terminales : S→i de capacité = valeur du pixel i ; i→P de capacité = 255 − valeur du pixel i.

> [!INDICATION]
> Les valeurs des pixels sont données dans l'énoncé : [[0, 210, 190], [20, 100, 200], [10, 5, 255]] ; dresser la liste des 12 arêtes de voisinage et le tableau des capacités terminales.

#### Solution
Sommets-pixels valués :

```text
1(0)     2(210)   3(190)
4(20)    5(100)   6(200)
7(10)    8(5)     9(255)
```

- **arêtes de voisinage** (capacité 5 dans chaque sens) : 1-2, 2-3, 4-5, 5-6, 7-8, 8-9, 1-4, 4-7, 2-5, 5-8, 3-6, 6-9 ;
- **arêtes terminales** : S→i de capacité $v_i$, i→P de capacité $255 - v_i$ :

| arc | S→1 | S→2 | S→3 | S→4 | S→5 | S→6 | S→7 | S→8 | S→9 |
|---|---|---|---|---|---|---|---|---|---|
| capacité | 0 | 210 | 190 | 20 | 100 | 200 | 10 | 5 | 255 |

| arc | 1→P | 2→P | 3→P | 4→P | 5→P | 6→P | 7→P | 8→P | 9→P |
|---|---|---|---|---|---|---|---|---|---|
| capacité | 255 | 45 | 65 | 235 | 155 | 55 | 245 | 250 | 0 |

### Q12
> [!INDICATION]
> Matrice 11×11, ordre S, 1, …, 9, P. Ligne S = capacités des arcs S→i (valeurs des pixels) ; colonne P = capacités des arcs i→P (255 − v_i) ; arêtes de voisinage = 5 dans la partie supérieure (i < j).

#### Solution
Partie supérieure de la matrice des capacités (0 = pas d'arête) :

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

(Les arêtes de voisinage étant non orientées de capacité 5, la matrice complète est symétrique pour ces arêtes : 5 aussi en partie inférieure.)

### Q13
> [!INDICATION]
> Edmonds-Karp : à partir du flot nul (résiduel = capacités), chercher à chaque étape un plus court chemin de S à P dans le résiduel (BFS, moins d'arcs possible), augmenter du min des capacités résiduelles, mettre à jour le résiduel. S'arrêter quand P n'est plus atteignable.

> [!INDICATION]
> Sur l'extrait du DR (arcs S→1 = 0, S→2 = 210, S→4 = 20, 1↔2 = 5, 1→P = 255, 2→P = 45, 4→P = 235), les plus courts chemins sont d'abord de longueur 2 (S→2→P, S→4→P), puis de longueur 3. Noter le chemin, la valeur a, et les arcs qui se saturent.

#### Solution
| étape | chemin choisi | augmentation $a$ | flot total |
|---|---|---|---|
| 1 | S → 2 → P | $\\min(210, 45) = 45$ | 45 |
| 2 | S → 4 → P | $\\min(20, 235) = 20$ | 65 |
| 3 | S → 2 → 1 → P | $\\min(165, 5, 255) = 5$ | 70 |

Résiduels : après étape 1, S→2 = 165, 2→P = 0 ; après étape 2, S→4 = 0, 4→P = 215 ; après étape 3, S→2 = 160, 2→1 = 0, 1→P = 250. Étape 4 : plus de chemin de S à P (S→1 et S→4 saturés ; depuis 2, arcs 2→P et 2→1 saturés) : terminaison.

$$\\boxed{\\text{flot maximal} = 45 + 20 + 5 = 70}$$

> [!METHODE]
> Toujours mettre à jour les arcs inverses du résiduel (r(q,p) augmente de a) : c'est ce qui permet à Edmonds-Karp de « défaire » du flot et de terminer avec un flot maximal.

### Q14
> [!INDICATION]
> Après le flot maximal, A = {S} ∪ sommets atteints depuis S par des arcs non saturés du résiduel ; B = le reste (P inclus). Capacité de coupe = somme des capacités (initiales) des arcs de A vers B.

> [!INDICATION]
> Vérifier que cette capacité est égale au flot maximal (théorème flot max = coupe min).

#### Solution
S→2 = 160 > 0 donc 2 est atteint ; depuis 2, arcs 2→P et 2→1 sont saturés : A = {S, 2}, B = {1, 4, P}.

$$\\boxed{A = \\{S, 2\\}, \\qquad B = \\{1, 4, P\\}}$$

$$\\boxed{\\text{coupe} = c(S\\to1) + c(S\\to4) + c(2\\to1) + c(2\\to P) = 0 + 20 + 5 + 45 = 70 = \\text{flot maximal}}$$

### Q15
> [!INDICATION]
> Quels pixels la coupe regroupe-t-elle avec S, lesquels avec P, vu les capacités terminales S→i = v(i) et i→P = 255 − v(i) ? Que fait la dernière ligne de `graph_cut` (`img2 = int_(logical_not(sgm))`) ? Quel rôle jouent les arcs de voisinage de capacité 5 ?

#### Solution
A = {S} ∪ sommets du côté source (atteints par arcs non saturés), B = {P} ∪ les autres ; les pixels du segment source reçoivent 0, les autres 255 : image binaire. La coupe minimale place avec la source les pixels clairs (fort lien S→i = v(i) élevé) et avec le puits les pixels sombres (fort lien i→P = 255 − v(i) élevé) : **A ≈ fond clair, B ≈ trait du caractère**. Les arcs de voisinage (capacité 5) lissent la frontière et reclassent les pixels de bruit isolés. Résultat (figure 14) : image binaire nette, caractère bien séparé du fond, bruit absorbé par la coupe.

## Partie III — Détermination des caractères

**Rappel de cours — SQL.** `SELECT ... FROM ... WHERE ...` filtre et projette ; `BETWEEN a AND b` est inclusif ; `JOIN t ON clef` réalise une jointure ; `GROUP BY attribut` + `COUNT(*)` compte par groupe. Schéma : SYMBOLES(id, label, catégorie), FONTES(id, nom, famille, taille, graisse, style), CARACTERES(id, id_symbole, id_fonte, fichier).

### Q16
> [!INDICATION]
> Tout se passe dans la table FONTES : filtrer sur nom, style, et taille dans l'intervalle [10, 16] (BETWEEN inclusif). Projeter l'identifiant.

#### Solution
```sql
SELECT id
FROM FONTES
WHERE nom = 'Zurich'
  AND style = 'romain'
  AND taille BETWEEN 10 AND 16;
```

### Q17
> [!INDICATION]
> On veut les fichiers des caractères dont le symbole a le label 'A' : joindre CARACTERES et SYMBOLES sur id_symbole, filtrer sur le label, projeter `fichier`.

#### Solution
```sql
SELECT c.fichier
FROM CARACTERES c
JOIN SYMBOLES s ON c.id_symbole = s.id
WHERE s.label = 'A';
```

### Q18
> [!INDICATION]
> Mêmes filtres que Q16 sur la fonte, mais il faut compter par label de symbole : deux jointures (CARACTERES–SYMBOLES et CARACTERES–FONTES), puis GROUP BY s.label avec COUNT(*).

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

**Rappel de cours — K plus proches voisins (K-NN).** Pour classer un objet inconnu, on calcule sa distance à tous les exemples d'apprentissage étiquetés, on retient les K plus petites distances et l'on vote pour la classe majoritaire. Ici, les « objets » sont des images de caractères ; la distance est la distance euclidienne pixel à pixel. Le nom des fichiers de référence encode fonte, catégorie+taille et indice du symbole : `nomFonte + '_' + nomCatégorie + taille + '_' + idSymbole + '.png'`.

### Q19
> [!INDICATION]
> Découper le nom de fichier : `split('_')` donne 3 morceaux ; le 3ᵉ, débarrassé de '.png' (`split('.')[0]`), donne l'indice du symbole. Dans le 2ᵉ morceau, retirer les 2 derniers caractères (la taille) pour retrouver la catégorie.

> [!INDICATION]
> `categories.index(categorie)` donne l'indice dans `symboles` ; indexer la chaîne des symboles de cette catégorie avec l'indice entier.

#### Solution
Pour `nomFichier = "Zurich Light BT_majuscules18_10.png"` :

- `car = ['Zurich Light BT', 'majuscules18', '10.png']`
- `num = '10'`
- `var = 'majuscules'` (len('majuscules18') = 12, [:10] retire '18')
- `ind = categories.index('majuscules') = 0`
- retour : `symboles[0][10]` = 11ᵉ lettre de `"ABCDEFGHIJKLMNOPQRSTUVWXYZ"` :

$$\\boxed{\\texttt{'K'}}$$

> [!PIEGE]
> `car[1][:len(car[1]) - 2]` retire **les deux derniers caractères** (la taille '18'), pas l'extension : la catégorie retrouvée est 'majuscules', pas 'majuscule'.

### Q20
> [!INDICATION]
> Pour chaque nom de fichier : déterminer le symbole avec `lire_symbole_fichier`, lire l'image avec `imread`, et l'ajouter à la liste du dictionnaire associée à ce symbole (créer la liste si la clé est absente).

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

### Q21
> [!INDICATION]
> Double boucle sur les pixels des deux images de mêmes dimensions ; sommer les (p − q)² ; renvoyer la racine carrée (distance euclidienne).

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

### Q22
> [!INDICATION]
> Pour chaque symbole du dictionnaire, construire la liste des distances de chacune de ses images de référence au caractère test (appeler `distance`).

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
> [!INDICATION]
> On demande une méthode de tri **performante en pire des cas** : penser à un tri en Θ(n log n) garanti (lequel ?), et donner sa complexité.

#### Solution
Le **tri fusion** (*merge sort*) convient : complexité garantie en $\\Theta(n \\log n)$ dans le pire des cas.

$$\\boxed{\\Theta(n \\log n)}$$

(Le tri par tas aussi ; le tri rapide a un pire cas en $O(n^2)$.)

### Q24
> [!INDICATION]
> Zone 1 : boucle sur toutes les distances de la lettre courante (`len(d)`). Zone 2 : la distance améliore-t-elle la plus grande des K retenues, c'est-à-dire `voisins[-1][0]` (la liste est triée) ? Zone 3 : décaler les éléments plus grands d'un cran vers la droite, tant que l'élément précédent dépasse la nouvelle distance.

#### Solution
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

> [!METHODE]
> C'est un **tri par insertion dans une liste de taille K** : on ne trie pas les n distances, on maintient seulement les K meilleures rencontrées.

### Q25
> [!INDICATION]
> Chaque insertion dans la liste de taille K coûte au pire K décalages ; il y a n distances au total. Comparer nK à n log n avec n grand et K ≤ 5.

#### Solution
$$\\boxed{\\text{complexité pire cas} = \\Theta(n\\, K)}$$

Avec $n = 320 \\times 79 = 25\,280$ et $K \\le 5$ : $nK \\approx 1{,}3 \\times 10^5$ contre $n \\log_2 n \\approx 3{,}7 \\times 10^5$ pour un tri complet — **la méthode par insertion est nettement meilleure** quand $K \\ll \\log n$.

### Q26
> [!INDICATION]
> Compter les occurrences de chaque symbole parmi les K voisins (dictionnaire lettre → effectif), puis renvoyer la clé d'effectif maximal.

#### Solution
```python
def symbole_majoritaire(voisins: list) -> str:
    compte = {}
    for d, lettre in voisins:
        compte[lettre] = compte.get(lettre, 0) + 1
    return max(compte, key=compte.get)
```

### Q27
> [!INDICATION]
> Lire le tableau par paliers : que change le passage de 79 à 40×79 puis à 320×79 images ? Que change le passage de K = 1 à K = 4 ? Interpréter la qualité de la reconnaissance.

#### Solution
- 79 images (une seule fonte) : « Bssi!-, » — échec, la base ne couvre pas la variabilité des caractères ;
- 40 × 79 images (40 fontes proches) : « Bsauté, » — net progrès, confusion résiduelle (e → s) ;
- 320 × 79 images (40 fontes × 8 tailles) : « Beauté, » — reconnaissance exacte ;
- K = 1 ou K = 4 : résultats identiques ici.

**Conclusion** : la richesse de la base d'apprentissage (diversité des fontes et des tailles) est le facteur décisif ; avec une base suffisante, un petit K (1 à 4) suffit.

## Bilan

**Méthodes à retenir** :

- **Partie I** : 256 valeurs → 8 bits ; 300 ppp ≈ 120 px/cm → A4 = 2520 × 3564 px → 2,16 × 10^8 bits en couleur ; complexité d'un parcours complet d'image = Θ(pq) ; binarisation par seuil strict.
- **Partie II** : rotation = parcours de l'image d'arrivée + rotation inverse + interpolation bilinéaire (Q4–Q5) ; `uint8` = 1 octet/pixel mais arithmétique modulo 256 (18 − 23 → 251, Q6) ; segmentation = histogramme des pixels noirs par ligne + détection des blocs (Q7–Q8) ; orientation automatique = **trichotomie**, intervalle divisé par 2 par itération, k = ⌈log2((b−a)/ε)⌉ évaluations (Q9–Q10) ; restauration = graphe à n+2 sommets, flot max par **Edmonds-Karp**, coupe min, théorème flot max = coupe min (exemple : flot 70, A = {S, 2}) (Q11–Q15).
- **Partie III** : SQL — filtres (BETWEEN), jointures, GROUP BY + COUNT (Q16–Q18) ; K-NN — distance euclidienne image à image, dictionnaire de distances, K plus petites par insertion en Θ(nK) ≪ Θ(n log n) quand K petit, vote majoritaire (Q19–Q26) ; la qualité dépend de la richesse de la base (Q27).

**Pré-requis à revoir** : codage binaire et unités de stockage ; complexité des parcours de matrices ; interpolation linéaire/bilinéaire et rotation 2D ; arithmétique des entiers non signés ; graphes de flot (résiduel, Edmonds-Karp, coupe) ; SQL (jointures, agrégation) ; tris et complexité ; classification K-NN.

**Questions classiques transposables à d'autres sujets** : Q1 (taille mémoire d'une image), Q5 (rotation par interpolation bilinéaire), Q6 (débordement uint8), Q9 (trichotomie et nombre d'itérations), Q13–Q14 (Edmonds-Karp et coupe min sur un petit graphe), Q16–Q18 (SQL avec jointures et GROUP BY), Q24–Q25 (sélection des K plus petits en Θ(nK)), Q27 (influence de la base d'apprentissage en K-NN).

**Limites** : figures 1 à 14 non OCRisées (images) ; les questions appuyées sur le DR (Q4, Q11–Q13) ont été traitées à partir des étiquettes textuelles, et Q15 de façon conceptuelle ; aucune valeur non fournie par l'énoncé n'a été inventée — la revue détaille ces points.

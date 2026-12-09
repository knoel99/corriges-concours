# CCINP PC — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière PC, session 2023 (épreuve mutualisée avec E3A-Polytetch, **durée 3 h**, calculatrices interdites). Langage imposé : **Python**, sauf pour les bases de données (**SQL**). Les algorithmes doivent être rendus sous forme définitive et **commentés** : la réponse ne se limite pas au code. Le sujet porte sur la **reconnaissance optique de caractères (OCR)** : acquisition et prétraitement d'une image scannée (Partie I), reconnaissance du document — rotation, segmentation, restauration par coupe de graphe (Partie II), puis identification des caractères par **K plus proches voisins** sur une base de fontes (Partie III).

**Découpage et notions mobilisées** — trois parties, **27 questions** :

- **Partie I — Acquisition d'un document (Q1–Q3)** : codage binaire, résolution (ppp), taille mémoire d'une image, conversion niveaux de gris, complexité, binarisation ;
- **Partie II — Reconnaissance du document (Q4–Q15)** : II.1 rotation par interpolation bilinéaire et piège du `uint8` (Q4–Q6), II.2 segmentation par histogramme et recherche ternaire de l'orientation (Q7–Q10), II.3 restauration par **flot maximal / coupe minimale** (Edmonds-Karp, librairie `maxflow`) (Q11–Q15) ;
- **Partie III — Détermination des caractères (Q16–Q27)** : III.1 requêtes SQL (jointures, `GROUP BY`) (Q16–Q18), III.2 décodage des noms de fichiers, distance euclidienne entre images, KNN, complexité (Q19–Q27).

**Difficulté et gestion du temps** : 3 h pour 27 questions, soit environ 6–7 minutes par question. Les questions rapides et sûres : Q1–Q3 (calculs directs), Q6, Q7, Q9, Q16–Q19, Q21–Q22, Q26. Les questions qui demandent du soin : Q5, Q8, Q10 (compléter du code), Q12–Q14 (graphe de flot), Q24–Q25 (complexité). Ne pas bloquer sur une figure : toutes les données utiles sont dans le texte.

**Limite de la source** : extraction texte sans OCR des figures 1 à 14. Toutes les questions restent traitables : les valeurs des pixels (figure 10), les étiquettes des graphes (figures 11–13) et l'exemple de coupe (325) sont donnés en texte ; les figures 5, 6, 14 ne servent que qualitativement.

## Partie I — Acquisition d'un document

Cette partie est une mise en bouche sur la représentation numérique des images : codage des couleurs, taille mémoire, conversion en niveaux de gris, binarisation. **Rappel de cours** : une image couleur est une matrice de triplets (R, G, B) d'entiers sur 8 bits ; un niveau de gris est un entier de 0 (noir) à 255 (blanc) ; la complexité d'un traitement « pixel par pixel » à deux boucles imbriquées est $\Theta(pq)$.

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
> L'énoncé invite à signaler une erreur : relire attentivement les deux premières lignes du corps de la fonction (`p, q` sont-ils définis ? `img[i, j]` est-il valide pour une liste de listes ?).

#### Solution
La fonction parcourt chaque pixel une et une seule fois (deux boucles imbriquées sur les p lignes et q colonnes) avec un nombre constant d'opérations par pixel :

$$\boxed{\text{complexité} = \Theta(p\,q)}$$

en opérations élémentaires (mémoire auxiliaire nulle hors l'image résultat).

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

**Codage des couleurs.** Un entier sur 8 bits code $2^8 = 256$ valeurs (0–255), ce qui suffit pour chaque composante R, G, B : un pixel couleur = 3 octets = 24 bits. **Résolution.** 1 pouce ≈ 2,5 cm ; à r ppp, il y a $r/2{,}5$ pixels par cm, donc une image de L cm × H cm fait $(rL/2{,}5) \times (rH/2{,}5)$ pixels. **Niveaux de gris.** Conversion usuelle : $0{,}299R + 0{,}587G + 0{,}114B$ (pondération de la sensibilité de l'œil). **Complexité.** Un traitement « pixel par pixel » à deux boucles imbriquées est en $\Theta(pq)$ ; c'est le coût incompressible de toute lecture complète de l'image.

## Partie II — Reconnaissance du document

Cette partie enchaîne trois prétraitements classiques de l'OCR : la **rotation** (avec interpolation bilinéaire), la **segmentation** en lignes (histogramme + recherche de l'orientation), et la **restauration** par coupe de graphe (flot maximal). **Rappel de cours** : rotation d'angle α inverse = rotation d'angle −α, de matrice $\begin{pmatrix}\cos\alpha & -\sin\alpha\\ \sin\alpha & \cos\alpha\end{pmatrix}$ ; interpolation bilinéaire = deux interpolations linéaires successives selon chaque axe ; théorème **flot maximal = coupe minimale** ; algorithme d'**Edmonds-Karp** (plus court chemin augmentant en nombre d'arêtes dans le graphe résiduel).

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

Elle interpole d'abord selon y sur chacune des deux lignes x0 et x1 (valeurs intermédiaires a et b), puis selon x entre a et b : c'est exactement l'approximation bilinéaire décrite dans l'énoncé. Les trois autres propositions mélangent les indices des quatre voisins (par exemple `im[x0][y1]` à la place de `im[x1][y1]`, ou `y1` au lieu de `x1` comme dernier argument de `lineaire`).

> [!PIEGE]
> Ne pas confondre les axes : `lineaire(y, y0, y1, ...)` interpole selon y et doit prendre deux pixels de même x (même « ligne » de la matrice) ; le dernier appel doit être `lineaire(x, x0, x1, a, b)`.

### Q5
> [!INDICATION]
> On ne parcourt pas l'image de départ en lui appliquant la rotation (cela laisserait des trous, figure 3) : on parcourt l'image d'arrivée, et pour chaque pixel (ni, nj) on calcule son antécédent (x, y) par la rotation d'angle −α.

> [!INDICATION]
> La matrice de rotation d'angle −α est l'inverse de celle de l'énoncé ; l'angle reçu en degré doit être converti en radians. Initialiser l'image résultat en blanc (255) et ne remplir que les pixels dont l'antécédent tombe dans l'image.

> [!INDICATION]
> Attention aux bornes : `bilineaire` lit `im[int(x)+1][int(y)+1]`, donc le test doit garantir int(x)+1 ≤ p−1 et int(y)+1 ≤ q−1.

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
    angr = angle * pi / 180          # conversion degrés -> radians
    matR = [[cos(angr), -sin(angr)],
            [sin(angr),  cos(angr)]]
    for ni in range(p):
        for nj in range(q):
            x, y = prod_matrice_vecteur(matR, [ni - p//2, nj - q//2])
            x = x + p//2
            y = y + q//2
            if 0 <= x < p - 1 and 0 <= y < q - 1:
                imr[ni][nj] = bilineaire(im, x, y)
    return imr
```

La condition `0 <= x < p-1 and 0 <= y < q-1` garantit que `bilineaire`, qui lit `im[int(x)+1][int(y)+1]`, ne sorte pas du tableau ; les pixels du bord et ceux dont l'antécédent est hors image restent blancs (255). Complexité : $\Theta(p\,q)$.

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
Un niveau de gris ne requiert que 256 valeurs : se contraindre à **8 bits (uint8, 1 octet par pixel)** divise par 4 (ou plus, selon le type natif) la mémoire occupée par l'image et accélère les traitements (meilleur remplissage du cache, traitements vectorisés).

Le problème est l'**arithmétique non signée modulo 256** : la sous-traction 18 − 23 vaut −5, mais stockée dans un entier non signé sur 8 bits elle devient :

$$18 - 23 \equiv -5 \equiv 251 \pmod{256}$$

Dans `lineaire`, le terme `(pix1 - pix0)` avec des `uint8` « déborde » dès que pix1 < pix0 et produit un grand entier positif (251 au lieu de −5), d'où des interpolations absurdes et l'image pixellisée de la figure 5. Il faut convertir en `int` (ou `float`) avant tout calcul, par exemple `int(pix1) - int(pix0)`.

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
        n = 0
        for j in range(q):
            if im[i][j] == 0:
                n = n + 1
        histo.append(n)
    return histo
```

Complexité : $\Theta(p\,q)$ (une seule passe, sans utiliser `count`).

### Q8
> [!INDICATION]
> Parcourir la liste avec un drapeau `deb` : le passer à i quand on passe de 0 à non nul (début de bloc), et enregistrer le couple quand on retombe sur 0 (fin de bloc).

> [!INDICATION]
> À la fin d'un bloc commençant en deb et à la première valeur nulle rencontrée en i, quelles sont la première et la dernière ligne du bloc ?

#### Solution
```python
def detecter_lignes(liste: list) -> list:
    lignes = []
    i = 0
    deb = -1  # contient -1 tant qu'on parcourt des lignes de pixels blancs
    while i < len(liste):
        # début d'une suite de lignes contenant des pixels noirs
        if liste[i] != 0 and deb == -1:
            deb = i
        # fin d'une suite de lignes contenant des pixels noirs
        elif liste[i] == 0 and deb != -1:
            lignes.append([deb, i - 1])
            deb = -1
        i = i + 1
    return lignes
```

Chaque bloc renvoyé [début, fin] va de la première à la dernière ligne comptant au moins un pixel noir. (La liste exemple de l'énoncé comporte un chevauchement en 102 — [73, 102] puis [102, 132] — qui est une coquille d'extraction : les blocs détectés par cet algorithme sont disjoints.)

> [!METHODE]
> Détection de blocs dans une liste : automate à deux états (dans un bloc / hors d'un bloc), transitions sur les valeurs nulle et non nulle — ici 0 = ligne blanche, non nul = ligne contenant du noir.

### Q9
> [!INDICATION]
> Montrer qu'à chaque itération la longueur de l'intervalle de recherche est divisée par 2 : quels sont les trois nouveaux intervalles possibles ?

> [!INDICATION]
> Au bout de n itérations, la longueur vaut (b−a)/2ⁿ ; en déduire la condition d'arrêt et le nombre d'itérations pour une précision ε. Nommer la méthode (maximisation d'une fonction unimodale sur un intervalle, par découpage en trois points).

#### Solution
À chaque itération, le nouvel intervalle est l'un des trois [a, c], [c, b] ou [ac, cb] : sa longueur est exactement la moitié de celle de [a, b]. Après n itérations la longueur vaut $(b-a)/2^n$, donc la boucle s'arrête dès que $(b-a)/2^n \le \varepsilon$ : **l'algorithme termine toujours**.

C'est la **recherche ternaire** (maximisation d'une fonction supposée unimodale sur l'intervalle). Le nombre d'itérations nécessaires pour une précision ε est :

$$\boxed{n = \left\lceil \log_2\!\left(\frac{b-a}{\varepsilon}\right) \right\rceil}$$

### Q10
> [!INDICATION]
> Trois cas selon l'emplacement du maximum parmi fac, fc, fcb : dans chaque cas, quel est le nouvel intervalle [a, b] et quel en est le nouveau milieu c ?

> [!INDICATION]
> Si le maximum est en ac → nouvel intervalle [a, c] de milieu ac ; s'il est en c → [ac, cb] ; s'il est en cb → [c, b] de milieu cb. Traduire chaque cas par les affectations de a, b, c, fc.

#### Solution
```python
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

Si le maximum est en ac, le nouvel intervalle est [a, c] (milieu ac) ; s'il est en c, c'est [ac, cb] (milieu c, inchangé) ; s'il est en cb, c'est [c, b] (milieu cb).

> [!PIEGE]
> Ne pas oublier de mettre à jour `fc` (valeur au nouveau milieu) dans les cas où c change, sinon la comparaison `max(fac, fc, fcb)` de l'itération suivante est fausse.

### Q11
> [!INDICATION]
> Un sommet par pixel (numérotation ligne par ligne 1…9), plus S et P. Arêtes : S→i de capacité val(i), i→P de capacité 255 − val(i), et arêtes de capacité 5 entre pixels voisins (haut/bas/gauche/droite).

> [!INDICATION]
> Quels sont les voisins de chaque sommet dans une grille 3×3 numérotée ligne par ligne (1-2-3 / 4-5-6 / 7-8-9) ?

#### Solution
Le graphe comporte 11 sommets : la source S, le puits P et les 9 pixels. Les arêtes sont :

- S → i, de capacité égale à la valeur du pixel i (0, 210, 190, 20, 100, 200, 10, 5, 255 pour i = 1…9) ;
- i → P, de capacité 255 − valeur du pixel i (soit 255, 45, 65, 235, 155, 55, 245, 250, 0) ;
- entre deux pixels voisins horizontalement ou verticalement, une arête de capacité 5.

Avec la numérotation ligne par ligne de la figure 10 :

```text
        S
        |  arêtes S->i de capacité val(i)
  1 -- 2 -- 3
  |    |    |
  4 -- 5 -- 6      (chaque arête de la grille : capacité 5)
  |    |    |
  7 -- 8 -- 9
        |
        P  arêtes i->P de capacité 255 - val(i)
```

> [!METHODE]
> Graphe de flot associé à une image : arêtes terminales S→i = « attache à la source » (ici la valeur du pixel), i→P = attache au puits (255 − valeur), arêtes de voisinage = pénalité de lisière (capacité 5) favorisant des régions cohérentes.

### Q12
> [!INDICATION]
> Construire la matrice ligne par ligne : ligne S = capacités S→i ; ligne i = 5 vers chaque voisin de i (symétrique) et 255 − val(i) vers P ; 0 ailleurs. Ordre des colonnes : S, 1, …, 9, P.

> [!INDICATION]
> Vérifier la cohérence avec l'exemple de coupe de l'énoncé (figure 13) : A = {S, 1, 2}, B = {P, 4} doit donner une capacité de coupe de 20 + 5 + 255 + 45 = 325.

#### Solution
Dans l'ordre des sommets S, 1, 2, …, 9, P (ligne = origine, colonne = extrémité), la partie supérieure de la matrice des capacités (lignes S à 9) est :

$$
\begin{pmatrix}
0 & 0 & 210 & 190 & 20 & 100 & 200 & 10 & 5 & 255 & 0\\
0 & 0 & 5 & 0 & 5 & 0 & 0 & 0 & 0 & 0 & 255\\
0 & 5 & 0 & 5 & 0 & 5 & 0 & 0 & 0 & 0 & 45\\
0 & 0 & 5 & 0 & 0 & 5 & 0 & 0 & 0 & 0 & 65\\
0 & 5 & 0 & 0 & 0 & 5 & 0 & 5 & 0 & 0 & 235\\
0 & 0 & 5 & 0 & 5 & 0 & 5 & 0 & 5 & 0 & 155\\
0 & 0 & 0 & 5 & 0 & 5 & 0 & 0 & 5 & 0 & 55\\
0 & 0 & 0 & 0 & 5 & 0 & 0 & 0 & 5 & 0 & 245\\
0 & 0 & 0 & 0 & 0 & 5 & 0 & 5 & 0 & 5 & 250\\
0 & 0 & 0 & 0 & 0 & 0 & 5 & 0 & 5 & 0 & 0
\end{pmatrix}
$$

Ligne S : capacités des arêtes S → i (valeur du pixel i) et S → P (0). Ligne i : arêtes de grille symétriques de capacité 5 vers les voisins de i, et arête i → P de capacité 255 − val(i). Les autres coefficients sont nuls. Vérification : avec A = {S, 1, 2} et B = {P, 4}, les arcs de A vers B sont S→4 (20), 1→4 (5), 1→P (255), 2→P (45), de somme 325, conforme à l'exemple de l'énoncé.

### Q13
> [!INDICATION]
> Lister les arcs du graphe du DR et leurs capacités. Edmonds-Karp : à partir du flot nul, prendre à chaque étape un plus court chemin (en nombre d'arêtes) de S à P dans le graphe résiduel, et augmenter le flot de la capacité résiduelle minimale de ce chemin.

> [!INDICATION]
> Premier chemin possible : S→2→P (S→1 est de capacité 0). Capacité résiduelle minimale = min(210, 45). Continuer en mettant à jour les résiduels (arcs inverses compris).

> [!INDICATION]
> Après avoir saturé 2→P, chercher un autre chemin : S→2→4→P, puis S→4→P. S'arrêter quand plus aucun chemin S→P n'existe dans le graphe résiduel ; le flot total est la somme des augmentations.

#### Solution
Graphe du DR : sommets S, 1, 2, 4, P ; arcs S→1 (cap. 0), S→2 (210), S→4 (20), 1→2 (5), 2→4 (5), 1→P (255), 2→P (45), 4→P (235).

Algorithme d'Edmonds-Karp (à chaque étape, plus court chemin de S à P en nombre d'arêtes dans le graphe résiduel, augmentation égale à la capacité résiduelle minimale du chemin) :

- Étape 1 : chemin $C_1 = S \to 2 \to P$, augmentation $a_1 = \min(210,\,45) = 45$. Résiduels : S→2 : 165, 2→P : 0.
- Étape 2 : chemin $C_2 = S \to 2 \to 4 \to P$, augmentation $a_2 = \min(165,\,5,\,235) = 5$. Résiduels : S→2 : 160, 2→4 : 0, 4→P : 230.
- Étape 3 : chemin $C_3 = S \to 4 \to P$, augmentation $a_3 = \min(20,\,230) = 20$. Résiduels : S→4 : 0, 4→P : 210.

Il n'existe alors plus de chemin de S à P dans le graphe résiduel (S→1 et S→4 sont à 0, 2→P et 2→4 sont saturés) : le flot maximal vaut

$$\boxed{f_{\max} = 45 + 5 + 20 = 70}$$

> [!METHODE]
> Edmonds-Karp = Ford-Fulkerson où le chemin augmentant est choisi **le plus court en nombre d'arêtes** (parcours en largeur) ; la capacité résiduelle d'un arc est w(e) − f(e), et l'arc inverse a pour résiduel f(e).

### Q14
> [!INDICATION]
> Dans le graphe résiduel final, A = S + tous les sommets accessibles depuis S par des arcs de résiduel strictement positif. Quels sommets restent atteignables ?

> [!INDICATION]
> La capacité de la coupe = somme des capacités des arcs (originaux) allant de A vers B. Vérifier qu'elle égale le flot maximal (théorème flot max / coupe min).

#### Solution
Dans le graphe résiduel final, les sommets accessibles depuis S par des arcs de capacité résiduelle strictement positive sont S (arc S→2 : 160) et 2 (car 2→P et 2→4 sont saturés). Donc :

$$A = \{S,\, 2\}$$

$$B = \{1,\, 4,\, P\}$$

La capacité de la coupe est la somme des capacités des arcs orientés de A vers B :

$$\boxed{c(A,B) = c(S,1) + c(S,4) + c(2,4) + c(2,P) = 0 + 20 + 5 + 45 = 70}$$

qui est bien égale à la valeur du flot maximal : d'après le théorème flot maximal / coupe minimale, la coupe réalisée est minimale.

### Q15
> [!INDICATION]
> Quelles capacités relient un pixel clair à S, et un pixel sombre à P ? En déduire de quel côté (A ou B) se range le fond, et de quel côté le caractère.

> [!INDICATION]
> Quel rôle jouent les arêtes de capacité 5 entre voisins dans le résultat (figure 14) ?

#### Solution
L'arête S→i a pour capacité la valeur du pixel i (grande pour un pixel clair) et l'arête i→P a pour capacité 255 − val(i) (grande pour un pixel sombre) : la coupe range donc **du côté de S (ensemble A) les pixels clairs, c'est-à-dire le fond**, et **du côté de P (ensemble B) les pixels sombres, c'est-à-dire le caractère**. Sur la figure 14, les pixels de la lettre restaurée appartiennent à B (valeur 0, noir) et le fond à A (valeur 255, blanc).

Analyse : les arêtes de capacité 5 entre pixels voisins favorisent des régions spatialement cohérentes ; la coupe minimale (dont la capacité vaut le flot maximal) reclasse les pixels de bruit isolés dans la région dominante, ce qui supprime le bruit et restaure le caractère net de la figure 14. (Remarque : `numpy.int_(numpy.logical_not(sgm))` produit en toute rigueur des valeurs 0/1 ; c'est en les multipliant par 255 qu'on obtient l'image binaire 0/255 affichée.)

> [!METHODE]
> Coupe de graphe pour la segmentation d'image : attache source/puits = vraisemblance d'appartenir au fond/à l'objet, arêtes de voisinage = coût de la frontière ; la coupe minimale (via le flot maximal) donne la segmentation optimale au sens de cette énergie.

#### Compléments de cours — Partie II (rotation, segmentation, flot maximal)

**Rotation et interpolation bilinéaire.** Pour tourner une image sans trous, on parcourt l'image d'arrivée : à chaque pixel (ni, nj), l'antécédent (x, y) est obtenu par la rotation inverse (angle −α) centrée en $(p//2,\, q//2)$. La valeur du pixel virtuel (x, y) est l'interpolation bilinéaire des 4 voisins entiers : interpolation selon y sur les deux lignes x0 = int(x) et x1 = x0+1, puis selon x entre les deux résultats. Hors de l'image, on met du blanc (255). **Piège du uint8** : l'arithmétique non signée est modulo 256 (18 − 23 = 251), d'où l'obligation de convertir en int/float avant les calculs.

**Segmentation par histogramme.** Sur une image binarisée, l'histogramme du nombre de pixels noirs par ligne fait apparaître les blocs de texte (zones à compte non nul) séparés par des zéros ; la détection de blocs est un automate à deux états. L'orientation correcte maximise le nombre de zéros de cet histogramme ; la recherche de ce maximum sur [a, b] se fait par **recherche ternaire** (évaluation en a, c, b puis ac, c, cb), qui divise la longueur de l'intervalle par 2 à chaque itération : $n = \lceil \log_2((b-a)/\varepsilon) \rceil$ itérations.

**Flot maximal et coupe minimale.** Un flot f vérifie : antisymétrie f(p,q) = −f(q,p), conservation aux nœuds intermédiaires (loi de Kirchhoff), et f(e) ≤ w(e). Le graphe résiduel porte les capacités résiduelles r(e) = w(e) − f(e). **Edmonds-Karp** : répéter — prendre un plus court chemin (en nombre d'arêtes) de S à P dans le résiduel, augmenter de min r(e) sur ce chemin, mettre à jour le résiduel — jusqu'à inexistence de chemin. **Théorème** : valeur du flot maximal = capacité de la coupe minimale ; la coupe s'obtient en prenant A = sommets accessibles depuis S dans le résiduel final. **Application image** (`maxflow`) : S→i = val(i), i→P = 255−val(i), arêtes de voisinage = 5 ; `get_grid_segments` donne le côté de chaque pixel, et `logical_not` échange les deux classes pour obtenir l'image binaire restaurée.

## Partie III — Détermination des caractères

Dernière partie : une base de données relationnelle de fontes/caractères (SQL), puis la classification par **K plus proches voisins**. **Rappel de cours** : SQL — `SELECT ... FROM ... WHERE ...` (avec `BETWEEN`), jointure `JOIN ... ON`, agrégation `GROUP BY ... COUNT(*)` ; en Python, `str.split('_')` découpe une chaîne, `list.index(val)` renvoie la position ; distance euclidienne entre images $d = \sqrt{\sum (p_{ij}-q_{ij})^2}$ ; tris en $\Theta(n\log n)$ (tri fusion, tri par tas) ; extraction des K plus petits éléments par insertion dans une liste triée de taille K en $\Theta(nK)$.

### Q16
> [!INDICATION]
> Une seule table suffit (FONTES). Trois conditions dans le WHERE : égalité sur nom, égalité sur style, et un encadrement de taille — quelle clause SQL exprime « compris entre 10 et 16 » ?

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
  AND f.taille BETWEEN 10 AND 16
GROUP BY s.label;
```

> [!METHODE]
> « Compter par catégorie » = `GROUP BY <catégorie>` + `COUNT(*)` dans le SELECT ; toujours poser le filtre (WHERE) avant de grouper.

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
            d = d + (im1[i][j] - im2[i][j]) ** 2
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
        distances[sym] = []
        for img in carac_ref[sym]:
            distances[sym].append(distance(img, carac_test))
    return distances
```

### Q23
> [!INDICATION]
> Citer un tri dont la complexité dans le pire des cas est garantie en O(n log n) — lequel est au programme et lequel a un pire cas en O(n²) ?

#### Solution
On peut utiliser le **tri fusion** (ou le tri par tas), dont la complexité temporelle dans le pire des cas est :

$$\boxed{\Theta(n \log n)}$$

où n est le nombre total d'images de référence (tous symboles confondus).

> [!PIEGE]
> Le tri rapide (quicksort) a un pire cas en $\Theta(n^2)$ ; pour une garantie dans le pire cas, préférer tri fusion ou tri par tas.

### Q24
> [!INDICATION]
> Zone 1 : condition pour que le candidat d[j] entre dans la liste `voisins` de taille K (comparaison avec le plus grand élément, en dernière position) ?

> [!INDICATION]
> Zone 2 : tant qu'on décale vers la droite, quelle condition sur k et sur l'élément précédent ? Zone 3 : placer le couple [distance, lettre] à la position k.

#### Solution
Les trois zones manquantes :

```python
def Kvoisins(distances: dict, K: int) -> list:
    voisins = [(float("inf"), "") for k in range(K)]
    for lettre in distances:
        d = distances[lettre]
        for j in range(len(d)):
            if d[j] < voisins[K - 1][0]:                    # zone 1
                k = len(voisins) - 1
                while k > 0 and voisins[k - 1][0] > d[j]:   # zone 2
                    voisins[k] = voisins[k - 1]
                    k = k - 1
                voisins[k] = [d[j], lettre]                  # zone 3
    return voisins
```

- zone 1 : `d[j] < voisins[K - 1][0]` (le candidat entre dans le top K, trié par ordre croissant) ;
- zone 2 : `k > 0 and voisins[k - 1][0] > d[j]` (décalage des éléments plus grands, insertion dans la liste de taille K) ;
- zone 3 : `voisins[k] = [d[j], lettre]`.

> [!METHODE]
> Extraire les K plus petits éléments d'un flux de n valeurs : maintenir une liste triée de taille K et y insérer chaque candidat (décalage vers la droite) — c'est un **tri par insertion de taille bornée**.

### Q25
> [!INDICATION]
> Compter : pour chaque distance (n au total), combien de décalages au pire dans la liste de taille K ?

> [!INDICATION]
> Comparer Θ(nK) et Θ(n log n) quand n est grand et K ne dépasse pas 5 : que vaut approximativement log₂ n pour n = 320 × 79 ?

#### Solution
Pour chacune des n distances, l'insertion dans la liste triée de taille K décale au plus K éléments : la complexité dans le pire des cas est :

$$\boxed{\Theta(n\,K)}$$

Avec n grand et K ≤ 5, on a $nK \ll n\log n$ : extraire directement les K plus petits éléments par insertion est nettement plus efficace qu'un tri complet de complexité $\Theta(n\log n)$ (pour n = 320 × 79 ≈ 25 000, log₂ n ≈ 15 > K = 5).

### Q26
> [!INDICATION]
> Parcourir la liste des K voisins, compter les occurrences de chaque symbole (dictionnaire compteur), et renvoyer la clé de valeur maximale.

#### Solution
```python
def symbole_majoritaire(voisins: list) -> str:
    compte = {}
    for d, sym in voisins:
        compte[sym] = compte.get(sym, 0) + 1
    return max(compte, key=compte.get)
```

On compte les occurrences de chaque symbole parmi les K voisins, et l'on renvoie le symbole le plus fréquent (en $\Theta(K)$).

> [!METHODE]
> Vote majoritaire sur K voisins : `max(dictionnaire, key=dictionnaire.get)` renvoie la clé la plus fréquente.

### Q27
> [!INDICATION]
> Lire le tableau de résultats ligne par ligne : quelle colonne change entre la 1ʳᵉ et la 3ᵉ ligne (base, K) et quelle colonne reste identique (résultat) ? Que se passe-t-il quand la base ne contient qu'une fonte par symbole ?

> [!INDICATION]
> Quelle leçon sur la méthode des KNN appliquée aux images de caractères : qu'est-ce qui domine la distance quand les fontes diffèrent, et que faut-il donc constituer ?

#### Solution
La base réduite à une seule fonte par symbole (79 images) ne suffit pas : la distance entre images est dominée par la différence de fonte entre le texte scanné et la référence, et le résultat est faux (« Bssi!-,"). Avec 40 fontes proches de celle du texte (40 × 79 images), le résultat devient presque correct (« Bsauté, ») pour K = 1 comme pour K = 4 : **la base doit couvrir la variabilité des fontes**. Ce n'est qu'avec 320 × 79 images (40 fontes × 8 polices) que la reconnaissance est exacte (« Beauté, »). **Le choix de K a peu d'influence ici** (K = 1 et K = 4 donnent les mêmes résultats) : c'est la richesse de la base de référence, bien plus que K, qui conditionne la qualité de la classification.

> [!PIEGE]
> Ne pas conclure que « K = 1 est meilleur que K = 4 » (ou l'inverse) : sur ce tableau les deux donnent le même résultat à chaque ligne ; c'est la taille de la base qui fait la différence.

#### Compléments de cours — Partie III (SQL et KNN)

**SQL.** `SELECT <colonnes> FROM <table> WHERE <conditions>` ; `BETWEEN a AND b` pour un encadrement inclus ; jointure `JOIN t2 ON t1.id = t2.id` ; agrégation `GROUP BY <colonne>` avec `COUNT(*)`, `SUM(...)`, etc. dans le SELECT. Schéma ici : SYMBOLES(id, label, catégorie) — 1 symbole, plusieurs caractères ; FONTES(id, nom, famille, taille, graisse, style) — 1 fonte, plusieurs caractères ; CARACTERES(id, id_symbole, id_fonte, fichier) fait le lien.

**Nommage des fichiers.** `nomFonte + "_" + nomCatégorie + taillePolice + "_" + idSymbole + ".png"` : le décodage par `split('_')` donne [fonte, catégorie+taille, id+extension] ; `car[1][:-2]` enlève la taille, `car[2].split('.')[0]` isole l'id, et `categories.index(var)` + `symboles[ind][int(num)]` retrouvent le symbole.

**K plus proches voisins (KNN) sur des images.** Distance = norme euclidienne des différences pixel à pixel, $d = \sqrt{\sum_{i,j}(p_{ij}-q_{ij})^2}$, en $\Theta(pq)$ par paire. Les distances sont regroupées par symbole dans un dictionnaire ; on extrait les K plus petites (par tri complet en $\Theta(n\log n)$, ou mieux par insertion dans une liste triée de taille K en $\Theta(nK)$) ; le symbole majoritaire parmi ces K voisins est la classe retenue. **Leçon du tableau de résultats** : la distance entre images est très sensible à la fonte, donc la base de référence doit contenir des fontes proches de celle du document scanné — la taille de la base importe plus que le choix de K (ici K = 1 et K = 4 donnent les mêmes résultats).

## Bilan

**Méthodes à retenir** :

- **Images et complexité** : 8 bits par composante ; taille = pixels × composantes × bits ; tout traitement pixel par pixel est en $\Theta(pq)$ ; binarisation par seuillage (Q1–Q3).
- **Rotation** : parcourir l'image d'arrivée, antécédent par rotation inverse, interpolation bilinéaire des 4 voisins, blanc hors image ; convertir les uint8 en int avant les calculs (modulo 256) (Q4–Q6).
- **Segmentation** : histogramme des pixels noirs par ligne, détection de blocs par automate à deux états, orientation optimale par recherche ternaire ($\lceil\log_2((b-a)/\varepsilon)\rceil$ itérations) (Q7–Q10).
- **Flot maximal / coupe minimale** : Edmonds-Karp (plus court chemin augmentant), coupe = sommets accessibles depuis S dans le résiduel ; sur l'exemple 3×3 : flot max = 70, coupe A = {S, 2}, B = {1, 4, P} de capacité 70 ; application à la restauration d'image via les arêtes S→i = val(i), i→P = 255−val(i), voisinage = 5 (Q11–Q15).
- **SQL** : filtres (`WHERE`, `BETWEEN`), jointures (`JOIN ON`), agrégation (`GROUP BY` + `COUNT(*)`) (Q16–Q18).
- **KNN** : distance euclidienne entre images $\Theta(pq)$ ; extraction des K minima en $\Theta(nK)$ plutôt que tri complet $\Theta(n\log n)$ quand K est petit ; la base de référence doit couvrir la variabilité des fontes (Q19–Q27).

**Pré-requis à revoir** : représentation binaire et taille mémoire, complexité des boucles imbriquées, rotation de matrices et interpolation, recherche ternaire, graphes de flots (Edmonds-Karp, théorème flot max/coupe min), SQL (jointures, agrégats), tris et complexité, classification par K plus proches voisins.

**Questions classiques transposables** : Q1 (taille d'image), Q2 (complexité Θ(pq)), Q5 (rotation avec interpolation), Q6 (piège uint8), Q8 (détection de blocs), Q9 (recherche ternaire), Q13–Q14 (Edmonds-Karp et coupe), Q16–Q18 (SQL jointure + GROUP BY), Q21 (distance euclidienne), Q24–Q25 (K minima en Θ(nK)), Q27 (influence de la base en KNN).

**Limites** : les figures 1 à 14 sont des images non OCRisées ; toutes les réponses numériques demandées (Q1, Q11–Q14, Q19) sont déduites des données textuelles du sujet (valeurs des pixels, étiquettes des graphes, exemple de coupe 325) ; les figures 5, 6, 14 n'interviennent que qualitativement. Les coquilles de la source signalées (Q2 : `initialise(p, q, 0)` et `img[i, j]` ; Q8 : chevauchement en 102 de la liste exemple ; Q15 : valeurs 0/1 vs 0/255) sont discutées dans les solutions et détaillées dans la revue.

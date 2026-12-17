# CCINP PSI — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/077e965d7e3df0bc1d9910eb7162ea596d4d32b6#diff-622d7cf8048ac662808e5fd1637c176fae6616eb09dd4ef9bd4b63bd0f9d2240) |

## Présentation du sujet

Épreuve d'Informatique mutualisée avec e3a-Polytech, filière PSI, session 2023 : **durée 3 h, calculatrices interdites**, langage **Python imposé** (sauf bases de données en SQL), programmes à rendre sous forme définitive et commentés sur le document réponse. Le sujet, « Reconnaissance optique de caractères » (OCR), enchaîne les étapes de la numérisation d'un document : acquisition (Partie I), prétraitement et segmentation (Partie II), reconnaissance des caractères (Partie III).

**Découpage et notions mobilisées** — 3 parties, **27 questions** :

- **Partie I — Acquisition d'un document (Q1–Q3)** : codage binaire (taille d'un mot), résolution d'image (ppp, pouce ≈ 2,5 cm), taille mémoire, conversion en niveaux de gris (`array` = liste de listes), complexité, binarisation par seuil ;
- **Partie II — Reconnaissance du document (Q4–Q15)** : rotation 2D et interpolation bilinéaire, arithmétique `uint8` et débordement, histogramme de pixels noirs et détection de blocs, recherche dichotomique d'un maximum, graphes de flot : capacités, graphe résiduel, Edmonds-Karp, coupe minimale, théorème flot maximal = coupe minimale ;
- **Partie III — Détermination des caractères (Q16–Q27)** : modèle relationnel et SQL (SELECT, WHERE, JOIN, GROUP BY, COUNT), puis classification K-NN : distance euclidienne entre images, dictionnaire de distances, sélection des K plus petits éléments par insertion (Θ(nK) contre Θ(n log n)), vote majoritaire.

**Difficulté et gestion du temps** : 3 h pour 27 questions, soit environ 6–7 minutes par question en moyenne. Les questions rapides à ne pas manquer : Q1–Q3 (calculs directs), Q6 (question de cours), Q16–Q18 (SQL classique), Q19–Q22 (fonctions courtes), Q26 (vote majoritaire). Les questions les plus lourdes sont Q5 et Q10 (fonctions à compléter sur le DR), Q12–Q14 (graphe de flot) : les préparer au brouillon. La Partie II concentre la difficulté (interpolation, dichotomie, flot max) ; la Partie III est plus régulière.

## Partie I — Acquisition d'un document

**Rappel de cours.** Une image couleur est une matrice de $p \times q$ pixels, chaque pixel étant un triplet (R, G, B) d'entiers de 0 à 255. Le type `array` du sujet est une liste de listes. La résolution en ppp (pixels par pouce) se convertit en pixels par cm sachant que 1 pouce ≈ 2,5 cm. La conversion en niveaux de gris utilise la pondération perceptive `0,299 R + 0,587 G + 0,114 B`. La **complexité** d'un algorithme qui parcourt chaque pixel une fois avec un travail constant par pixel est $\Theta(p q)$. La **binarisation** remplace chaque niveau de gris par 0 (noir) ou 255 (blanc) selon une comparaison à un seuil.

### Q1
> [!INDICATION]
> Une composante couleur prend 256 valeurs distinctes (0 à 255) : quelle puissance de 2 faut-il pour les coder ?

> [!INDICATION]
> Convertir 300 ppp en pixels par cm (1 pouce ≈ 2,5 cm), appliquer aux deux dimensions du A4 ; pour la taille du fichier, compter les 3 composantes et les bits par composante.

#### Solution
Les entiers de 0 à 255 sont au nombre de $256 = 2^8$. Il faut un mot de **8 bits** (un octet) par composante couleur.

$$\boxed{\text{taille du mot} = 8\ \text{bits}}$$

300 ppp = 300 pixels / 2,5 cm = 120 pixels/cm. Le format A4 (21 cm × 29,7 cm) donne :

$$
\boxed{\begin{aligned}
21 \times 120 &= 2520\ \text{px en largeur}\\
29{,}7 \times 120 &= 3564\ \text{px en hauteur}
\end{aligned}}
$$

soit $p \times q = 3564 \times 2520$ pixels. Taille du fichier (3 composantes × 8 bits par pixel) :

$$
\begin{aligned}
3564 \times 2520 \times 3 \times 8 &= \boxed{215\,550\,720\ \text{bits}}\\
&\approx 2{,}16 \times 10^{8}\ \text{bits}\\
&\approx 26{,}9\ \text{Mo}.
\end{aligned}
$$

> [!PIEGE]
> Compter les trois composantes par pixel et utiliser l'arrondi du sujet pour le pouce, soit 2,5 cm. Sa valeur exacte est 2,54 cm.

### Q2
> [!INDICATION]
> La fonction comporte une double boucle sur tous les pixels ; quel est le travail effectué à l'intérieur, par pixel ?

#### Solution
Pour les listes de listes du sujet, on corrige deux coquilles dans `conversion_gris`. On initialise l'image par `initialise(n0, n1, 0)` et on écrit le résultat dans `img[i][j]`.

Un parcours complet des $n_0 \times n_1$ pixels avec un nombre constant d'opérations par pixel (et `initialise` en $\Theta(n_0 n_1)$ également) :

$$\boxed{\Theta(n_0\,n_1) = \Theta(n)}$$

Ici, $n = n_0 n_1$ est le nombre de pixels.

### Q3
> [!INDICATION]
> Parcourir l'image en niveaux de gris, comparer chaque pixel au seuil, écrire 255 ou 0 dans une image résultat construite avec `initialise`.

#### Solution
```python
def binarisation(imgG: array, seuil: int) -> array:
    # On compare chaque pixel au seuil sans modifier l'image d'origine.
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

**Rappel de cours — rotation et interpolation.** Pour tourner un point $(i, j)$ d'angle $\alpha$ autour du centre O de l'image, on applique la matrice de rotation à son vecteur centré. Pour remplir l'image d'arrivée sans trou, on parcourt chaque pixel $(n_i, n_j)$ de l'image d'arrivée et l'on cherche son antécédent $(x, y)$ par la rotation d'angle $-\alpha$ (matrice inverse) : c'est un couple de réels.

L'**interpolation bilinéaire** approche la valeur en $(x, y)$ par trois interpolations linéaires successives : selon $y$ sur la ligne $\mathrm{int}(x)$, selon $y$ sur la ligne $\mathrm{int}(x)+1$, puis selon $x$ entre les deux résultats. La fonction `lineaire(x, x0, x1, pix0, pix1)` réalise l'interpolation linéaire de `pix0` (pris en `x0`) et `pix1` (pris en `x1`) au point `x`.

**Rappel de cours — arithmétique non signée.** Un entier `uint8` prend ses valeurs de 0 à 255. Si le résultat d'une soustraction est lui aussi stocké sur 8 bits non signés, il est réduit modulo 256.

### Q4
> [!INDICATION]
> L'interpolation bilinéaire enchaîne trois appels à `lineaire` : selon $y$ sur la ligne $x_0$, selon $y$ sur la ligne $x_1$, puis selon $x$ entre les deux valeurs obtenues. Parmi les 4 propositions, repérer celle qui suit cet ordre avec les bons indices.

> [!INDICATION]
> Fixer les quatre indices d'une même cellule. Quand le point se rapproche du coin supérieur gauche $(x_0, y_0)$, vers quelle valeur doit tendre l'interpolation avant conversion en entier ?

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
> Tester la formule aux quatre coins d'une cellule en gardant ses indices fixes. Un nouvel appel avec $x=x_1$ ou $y=y_1$ changerait la cellule utilisée.

### Q5
> [!INDICATION]
> On parcourt l'image d'arrivée : pour chaque pixel $(n_i, n_j)$, appliquer au vecteur centré la rotation d'angle $-\alpha$ (matrice inverse de celle de l'énoncé) pour obtenir le point virtuel $(x, y)$, puis reporter le centre (ajouter p//2, q//2).

> [!INDICATION]
> L'angle est en degrés : le convertir en radians. Initialiser l'image résultat à 255 (blanc) ; n'affecter `bilineaire` que si le point virtuel est dans l'image (test sur x et y).

#### Solution
```python
from math import pi, cos, sin

def rotation(im: array, angle: float) -> array:
    p, q, _ = dimension(im)
    imr = initialise(p, q, 255)                  # image blanche : hors image -> 255
    # Dupliquer le bord inférieur et le bord droit pour l'interpolation.
    bord = [[int(v) for v in ligne] + [int(ligne[q-1])] for ligne in im]
    bord.append(bord[p-1])
    angr = angle * pi / 180                      # conversion degrés -> radians
    c, s = cos(angr), sin(angr)
    tours = angle / 90                          # nombre de quarts de tour
    if tours == int(tours):                     # coefficients exacts aux angles droits
        c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][int(tours) % 4]
    matR = [[c, -s], [s, c]]                     # inverse de la rotation de l'énoncé
    for ni in range(p):
        for nj in range(q):
            x, y = prod_matrice_vecteur(matR, [ni - p//2, nj - q//2])
            x = x + p//2
            y = y + q//2
            if 0 <= x <= p - 1 and 0 <= y <= q - 1:
                imr[ni][nj] = bilineaire(bord, x, y)
    return imr
```

> [!PIEGE]
> `math.cos`/`math.sin` travaillent en **radians** : d'où le `* pi / 180`. Oublier la conversion est l'erreur classique.

> [!PIEGE]
> Sur la dernière ligne ou la dernière colonne, `bilineaire` lit encore un voisin d'indice supérieur. Dupliquer ces bords permet de conserver leur valeur, y compris pour une rotation de 0°. Le test porte sur les dimensions d'origine afin de laisser blancs les points extérieurs.

### Q6
> [!INDICATION]
> Combien d'octets faut-il pour stocker un niveau de gris sur 8, 32 ou 64 bits ? Quel gain peut-on en attendre sur une image entière ?

> [!INDICATION]
> En `uint8`, la soustraction est modulo 256 : que vaut −5 modulo 256 ? Penser au résultat de 18 − 23 comme entier non signé sur 8 bits.

#### Solution
**Intérêt des 8 bits.** Un pixel en niveaux de gris occupe un octet en `uint8`. Pour les données d'un tableau de même taille, on divise donc la place mémoire par 4 par rapport à des entiers sur 32 bits et par 8 par rapport à des entiers sur 64 bits. Cela peut aussi réduire le temps de transfert des données.

**Problème** : en `uint8`, 18 − 23 est calculé modulo 256 :

$$\boxed{18 - 23 \equiv -5 \equiv 251 \pmod{256}}$$

Dans `lineaire`, 251 remplace la **différence** $-5$ entre les deux valeurs. À mi-chemin de 23 à 18, le calcul donne alors $23 + 251/2 = 148{,}5$ au lieu de $23 - 5/2 = 20{,}5$. Ces erreurs expliquent la pixellisation de la figure 5. Il faut convertir les valeurs avant la soustraction, par exemple par `int(pix1) - int(pix0)`.

**Rappel de cours — segmentation.** Sur une image binarisée (pixels 0 ou 255), on construit la liste du nombre de pixels noirs par ligne ; les lignes de texte apparaissent comme des blocs de valeurs non nulles séparés de zéros (zones blanches). Le sujet repère chaque bloc par les deux zéros qui l'encadrent.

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
> Lors du passage de zéro à une valeur non nulle, quel indice faut-il mémoriser ? Repérer ensuite le premier zéro qui suit le bloc. Un même zéro peut servir deux fois.

> [!INDICATION]
> Ne pas oublier le bloc éventuel qui court jusqu'à la fin de la liste (après la boucle).

#### Solution
```python
def detecter_lignes(liste: list) -> list:
    lignes = []
    i = 0
    deb = -1                     # -1 tant qu'on parcourt des lignes sans pixel noir
    while i < len(liste):
        if liste[i] != 0 and deb == -1:
            deb = max(0, i - 1)              # zéro précédent ou bord supérieur
        elif liste[i] == 0 and deb != -1:
            lignes.append([deb, i])          # i est le zéro qui suit le bloc
            deb = -1
        i = i + 1
    if deb != -1:                # bloc non refermé en fin de liste
        lignes.append([deb, len(liste) - 1])
    return lignes
```

Les bornes sont les indices des **zéros qui encadrent le bloc**. Ainsi, dans `[73, 102]` et `[102, 132]`, la ligne blanche 102 sépare deux blocs. Si une ligne de texte touche un bord, on prend pour borne de ce côté l'indice du bord.

> [!PIEGE]
> Sans le `if deb != -1` final, un bloc se terminant à la dernière ligne de l'image serait perdu.

**Recherche de l'orientation.** On compare le nombre de lignes blanches au centre de l'intervalle et aux milieux de ses deux moitiés. On cherche à encadrer le maximum de ce nombre.

### Q9
> [!INDICATION]
> À chaque itération, le nouvel intervalle ([a, c], [c, b] ou [ac, cb]) a quelle longueur par rapport à [a, b] ? Au bout de k itérations, que vaut la longueur ? En déduire k pour atteindre la précision ε.

> [!INDICATION]
> Nom de la méthode : recherche du maximum d'une fonction unimodale sur un intervalle (variante de quelle méthode classique ?).

#### Solution
**Dichotomie pour la recherche d'un maximum.** On note `c` le milieu de l'intervalle, `ac` et `cb` les milieux de ses deux moitiés. Selon que la plus grande valeur est obtenue en `ac`, en `c` ou en `cb`, on conserve respectivement $[a,c]$, $[\mathrm{ac},\mathrm{cb}]$ ou $[c,b]$. Dans les trois cas, la longueur est divisée par deux.

Pour une longueur initiale $L=b-a$, il reste $L/2^k$ après $k$ itérations. Cette longueur tend vers zéro, donc la boucle termine pour tout $\varepsilon>0$.

Si $L>\varepsilon$, l'arrêt exige $2^k\ge L/\varepsilon$. Le premier entier admissible est donc

$$
\boxed{k =
\begin{cases}
0 & \text{si } b-a \le \varepsilon,\\
\displaystyle\left\lceil \log_2\!\left(\frac{b-a}{\varepsilon}\right)\right\rceil
& \text{si } b-a > \varepsilon.
\end{cases}}
$$

Dans le document réponse, `nb_zeros` est appelée une fois au départ puis deux fois par tour, soit $1+2k$ évaluations.

> [!METHODE]
> Distinguer le nombre de points comparés du facteur de réduction de la longueur. Ici les trois points découpent l'intervalle en quatre quarts, dont on conserve deux.

### Q10
> [!INDICATION]
> Trois cas selon que le maximum des trois valeurs est en ac, en c ou en cb. Dans chaque cas, quel est le « nouvel intervalle entourant le maximum » ? (Indice : le milieu de [ac, cb] est c.)

> [!INDICATION]
> Le milieu et sa valeur sont déjà connus avant la boucle. Pour chacune des trois branches, déterminer quelle valeur réutiliser sans rappeler `nb_zeros`.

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

**Rappel de cours — flots et coupes.** Le réseau de cette question a une source S et un puits P. Un flot f vérifie : antisymétrie f(p,q) = −f(q,p), conservation en tout sommet hors S, P (loi des nœuds), et f(e) ≤ capacité w(e). Le **graphe résiduel** porte la capacité résiduelle r(e) = w(e) − f(e) dans chaque sens. **Edmonds-Karp** : tant qu'il existe un chemin de S à P à arcs non saturés, prendre un plus court (en nombre d'arcs), augmenter le flot du min des r(e) sur le chemin, mettre à jour le résiduel (arcs inverses compris). **Coupe** : partition (A, B) avec S ∈ A, P ∈ B ; capacité = somme des capacités des arcs de A vers B. Théorème : **flot maximal = coupe minimale** ; après Edmonds-Karp, A = sommets atteints depuis S par des arcs non saturés.

### Q11
> [!INDICATION]
> Disposer les pixels comme sur la figure 10. Quels sont les voisins d'un coin, d'un pixel du bord et du pixel central ?

> [!INDICATION]
> Ne relier que des pixels consécutifs sur une ligne ou une colonne. La source et le puits seront ajoutés à la question suivante.

#### Solution
Le graphe non orienté compte **9 sommets et 12 arêtes**. Les numéros des pixels sont entre parenthèses. Chaque arête horizontale ou verticale porte la capacité 5.

```text
(1)---5---(2)---5---(3)
 |         |         |
 5         5         5
 |         |         |
(4)---5---(5)---5---(6)
 |         |         |
 5         5         5
 |         |         |
(7)---5---(8)---5---(9)
```

### Q12
> [!INDICATION]
> Ajouter S et P aux neuf sommets. Pour chaque pixel, quelle valeur de la figure 10 faut-il placer sur la ligne de S et quel complément sur la colonne de P ?

#### Solution
On ajoute la source $S$ et le puits $P$. La ligne de $S$ donne les valeurs des pixels et la colonne de $P$ leurs compléments à 255. Les lignes et les colonnes suivent l'ordre $S,1,\ldots,9,P$.

$$
\left(\begin{array}{rrrrrrrrrrr}
0 & 0 & 210 & 190 & 20 & 100 & 200 & 10 & 5 & 255 & 0\\
- & 0 & 5 & 0 & 5 & 0 & 0 & 0 & 0 & 0 & 255\\
- & - & 0 & 5 & 0 & 5 & 0 & 0 & 0 & 0 & 45\\
- & - & - & 0 & 0 & 0 & 5 & 0 & 0 & 0 & 65\\
- & - & - & - & 0 & 5 & 0 & 5 & 0 & 0 & 235\\
- & - & - & - & - & 0 & 5 & 0 & 5 & 0 & 155\\
- & - & - & - & - & - & 0 & 0 & 0 & 5 & 55\\
- & - & - & - & - & - & - & 0 & 5 & 0 & 245\\
- & - & - & - & - & - & - & - & 0 & 5 & 250\\
- & - & - & - & - & - & - & - & - & 0 & 0\\
- & - & - & - & - & - & - & - & - & - & 0
\end{array}\right)
$$

Les tirets désignent la partie inférieure, déduite par symétrie. La diagonale et les cases sans arête valent zéro. Les liaisons de $S$ à 1 et de 9 à $P$ ont aussi une capacité nulle.

### Q13
> [!INDICATION]
> Partir du flot nul et parcourir le graphe résiduel en largeur. Chercher à chaque étape un chemin de S à P utilisant le moins d'arcs possible, tous de capacité résiduelle strictement positive.

> [!INDICATION]
> Relever les deux paires d'arcs opposés du dessin, entre 1 et 2 et entre 1 et 4. Pour chaque chemin choisi, quel arc limite l'augmentation ?

#### Solution
L'extrait du document réponse relie 1 à 2 et 1 à 4 dans les deux sens. Il n'y a pas d'arc entre 2 et 4.

Pour Edmonds-Karp, on minimise le **nombre d'arcs** de capacité résiduelle positive. La mention d'une somme minimale dans l'énoncé est incompatible avec ce critère. Au départ, le chemin S → 4 → 1 → 2 → P a pour somme $20+5+5+45=75$, contre 255 pour chacun des deux chemins à deux arcs.

$$
\begin{array}{c|l|l|r}
\text{Étape} & \text{Chemin choisi} & \text{Augmentation} & \text{Flot total}\\ \hline
1 & S \to 2 \to P & \min(210,45)=45 & 45\\
2 & S \to 4 \to P & \min(20,235)=20 & 65\\
3 & S \to 2 \to 1 \to P & \min(165,5,255)=5 & 70
\end{array}
$$

Comme sur les figures 11 et 12, on distingue les deux arcs de chaque paire. Pour chaque étape, le couple indique le flot porté par l'arc dessiné et la capacité restante sur cet arc. Sur le graphe de gauche, on inscrit le flot suivi de la capacité initiale, sur celui de droite la capacité restante.

$$
\begin{array}{c|r|ccc}
\text{Arc} & \text{Capacité} & \text{Étape 1} & \text{Étape 2} & \text{Étape 3}\\ \hline
S\to 1 & 0 & (0,0) & (0,0) & (0,0)\\
S\to 2 & 210 & (45,165) & (45,165) & (50,160)\\
S\to 4 & 20 & (0,20) & (20,0) & (20,0)\\
1\to 2 & 5 & (0,5) & (0,5) & (0,5)\\
2\to 1 & 5 & (0,5) & (0,5) & (5,0)\\
1\to 4 & 5 & (0,5) & (0,5) & (0,5)\\
4\to 1 & 5 & (0,5) & (0,5) & (0,5)\\
1\to P & 255 & (0,255) & (0,255) & (5,250)\\
2\to P & 45 & (45,0) & (45,0) & (45,0)\\
4\to P & 235 & (0,235) & (20,215) & (20,215)
\end{array}
$$

Dans la convention du flot net antisymétrique du texte, on peut aussi annuler le flot opposé. À l'étape 3, de 1 vers 2, les 5 unités de l'arc initial s'ajoutent aux 5 unités annulables de 2 vers 1, soit une capacité résiduelle totale de 10.

Il ne reste plus de chemin de S à P. Depuis S, seul 2 est accessible, et les arcs 2 → 1 et 2 → P sont saturés.

$$\boxed{\text{flot maximal} = 45 + 20 + 5 = 70}$$

> [!METHODE]
> Toujours mettre à jour les arcs inverses du résiduel (r(q,p) augmente de a) : c'est ce qui permet à Edmonds-Karp de « défaire » du flot et de terminer avec un flot maximal.

### Q14
> [!INDICATION]
> Après le flot maximal, A = {S} ∪ sommets atteints depuis S par des arcs non saturés du résiduel ; B = le reste (P inclus). Capacité de coupe = somme des capacités (initiales) des arcs de A vers B.

> [!INDICATION]
> Vérifier que cette capacité est égale au flot maximal (théorème flot max = coupe min).

#### Solution
La capacité résiduelle de S vers 2 vaut 160. Aucun autre sommet n'est accessible depuis S, car les arcs de 2 vers P et vers 1 sont saturés.

$$
\boxed{\begin{aligned}
A &= \{S, 2\}\\
B &= \{1, 4, P\}
\end{aligned}}
$$

$$
\begin{aligned}
c(A,B) &= c(S\to 1) + c(S\to 4) + c(2\to 1) + c(2\to P)\\
       &= 0 + 20 + 5 + 45\\
       &= \boxed{70}.
\end{aligned}
$$

La capacité de la coupe est bien égale à la valeur du flot maximal obtenu en Q13.

### Q15
> [!INDICATION]
> Quels pixels la coupe regroupe-t-elle avec S, lesquels avec P, vu les capacités terminales S→i = v(i) et i→P = 255 − v(i) ? Que fait la dernière ligne de `graph_cut` (`img2 = int_(logical_not(sgm))`) ? Quel rôle jouent les arcs de voisinage de capacité 5 ?

#### Solution
Sur la figure 14, **$A$ réunit la source et le fond blanc, $B$ le puits et le « t » noir**.

Placer le pixel $i$ dans $A$ fait couper son arc vers le puits, de coût $255-v_i$. Le placer dans $B$ fait couper l'arc venant de la source, de coût $v_i$. Un pixel clair est donc favorisé du côté de la source et un pixel sombre du côté du puits.

Dans `sgm`, le côté source est codé par `False` et le côté puits par `True`. Après `logical_not` et conversion en entiers, `img2` vaut **1 sur le fond et 0 sur la lettre**. Pour un codage en 0 et 255, il faut multiplier ce résultat par 255.

Le contour du « t » est plus net, même si les marches d'escalier restent visibles. Chaque paire de voisins séparés par la coupe ajoute 5 au coût. Ce terme peut faire basculer un pixel de gris intermédiaire. Il ne supprime pas tout bruit isolé. Par exemple, garder un pixel noir entouré de quatre pixels blancs coûte $4\times 5=20$, alors que le rendre blanc coûte 255.

## Partie III — Détermination des caractères

**Rappel de cours — SQL.** `SELECT ... FROM ... WHERE ...` filtre et projette ; `JOIN t ON condition` réalise une jointure ; `GROUP BY attribut` + `COUNT(*)` compte par groupe. Schéma : SYMBOLES(id, label, catégorie), FONTES(id, nom, famille, taille, graisse, style), CARACTERES(id, id_symbole, id_fonte, fichier).

### Q16
> [!INDICATION]
> Tout se passe dans la table FONTES. Comment filtrer la taille en incluant les deux bornes de l'intervalle demandé ?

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
> Quelle clé étrangère de CARACTERES correspond à la clé primaire de SYMBOLES ? Repérer dans quelle table se trouve le label et dans laquelle se trouve le nom de fichier.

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
  AND f.taille >= 10 AND f.taille <= 16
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

$$\boxed{\texttt{'K'}}$$

> [!PIEGE]
> `car[1][:len(car[1]) - 2]` retire **les deux derniers caractères** (la taille '18'), pas l'extension : la catégorie retrouvée est 'majuscules', pas 'majuscule'.

### Q20
> [!INDICATION]
> Parcourir les chaînes de `symboles` pour préparer les listes. Pour chaque fichier, quelle fonction du sujet fournit la clé où classer l'image lue par `imread` ?

#### Solution
```python
def lire_donnees_ref(fichiers_car_ref: list) -> dict:
    carac_ref = {}
    # Une liste distincte par symbole, même s'il n'a pas encore d'image.
    for categorie in symboles:
        for symbole in categorie:
            carac_ref[symbole] = []
    for nomFichier in fichiers_car_ref:
        symbole = lire_symbole_fichier(nomFichier)
        img = imread(nomFichier)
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
            # Convertir en flottants avant de soustraire pour éviter le débordement.
            ecart = float(im1[i][j]) - float(im2[i][j])
            d = d + ecart ** 2
    return sqrt(d)  # racine carrée de la somme des carrés des écarts
```

### Q22
> [!INDICATION]
> Pour chaque symbole du dictionnaire, construire la liste des distances de chacune de ses images de référence au caractère test (appeler `distance`).

#### Solution
```python
def calcul_distances(carac_ref: dict, carac_test: array) -> dict:
    distances = {}
    # Conserver les clés et l'ordre des images dans chaque liste.
    for symbole in carac_ref:
        distances[symbole] = []
        for img in carac_ref[symbole]:
            distances[symbole].append(distance(img, carac_test))
    return distances
```

### Q23
> [!INDICATION]
> Quel tri du programme divise systématiquement la liste en deux moitiés avant de réunir les résultats ?

#### Solution
Le **tri fusion** convient. À chaque niveau, les fusions des sous-listes demandent au total un travail linéaire en $n$. Il y a de l'ordre de $\log_2 n$ niveaux, d'où la complexité dans le pire cas

$$\boxed{\Theta(n \log n)}$$

Le tri rapide a un pire cas en $O(n^2)$.

### Q24
> [!INDICATION]
> Parcourir les distances de la lettre courante. À quelle valeur comparer la nouvelle distance pour savoir si elle entre dans la liste ? Avant de décaler un voisin, vérifier que l'indice précédent existe.

#### Solution
```python
def Kvoisins(distances: dict, K: int) -> list:
    voisins = [(float("inf"), "") for k in range(K)]
    for lettre in distances:
        d = distances[lettre]
        for j in range(len(d)):                      # zone 1, parcourir les distances
            if d[j] < voisins[K-1][0]:               # zone 2, tester la dernière place
                k = len(voisins) - 1
                while k > 0 and voisins[k-1][0] > d[j]:  # zone 3, décaler à droite
                    voisins[k] = voisins[k-1]
                    k = k - 1
                voisins[k] = [d[j], lettre]
    return voisins
```

> [!METHODE]
> On suppose $1\le K\le n$. Les valeurs infinies occupent les places encore libres. Si la nouvelle distance est inférieure à la dernière, on décale les distances plus grandes pour insérer la nouvelle à son rang. Seule l'ancienne dernière valeur est éliminée.

### Q25
> [!INDICATION]
> Combien de cases peut-on décaler quand une distance s'insère en tête ? Chercher un ordre d'arrivée qui impose ce travail à chaque insertion.

#### Solution
La liste est initialisée en $\Theta(K)$. Chaque distance entraîne un test, puis, si elle est retenue, au plus $K-1$ décalages et une écriture. Pour des distances strictement décroissantes, chaque insertion se fait en tête et atteint ce maximum. Pour $1\le K\le n$, on obtient donc

$$\boxed{\text{complexité pire cas} = \Theta(n\, K)}$$

Pour $K\le 5$, le coût est **linéaire en $n$**, contre $\Theta(n\log n)$ pour le tri fusion. La sélection est donc asymptotiquement plus efficace pour $n$ grand.

Pour $n=320\times79=25\,280$ et $K=5$, on compare $nK=126\,400$ à $n\log_2 n\approx 3{,}7\times10^5$. Ces expressions donnent des ordres de grandeur.

### Q26
> [!INDICATION]
> Compter les occurrences de chaque symbole parmi les K voisins (dictionnaire lettre → effectif), puis renvoyer la clé d'effectif maximal.

#### Solution
```python
def symbole_majoritaire(voisins: list) -> str:
    compte = {}
    for d, lettre in voisins:
        if lettre not in compte:
            compte[lettre] = 0
        compte[lettre] = compte[lettre] + 1

    # En cas d'égalité, garder le premier symbole rencontré par distance croissante.
    choix = voisins[0][1]
    for d, lettre in voisins:
        if compte[lettre] > compte[choix]:
            choix = lettre
    return choix
```

Pour $K\ge 1$, on retient le symbole le plus fréquent. En cas d'égalité, le sujet ne fixe pas de règle. Le test strict conserve celui qui apparaît en premier dans la liste triée des voisins.

### Q27
> [!INDICATION]
> Lire le tableau par paliers : que change le passage de 79 à 40×79 puis à 320×79 images ? Que change le passage de K = 1 à K = 4 ? Interpréter la qualité de la reconnaissance.

#### Solution
- 79 images (une seule fonte) : « Bssi!-, » — échec, la base ne couvre pas la variabilité des caractères ;
- 40 × 79 images (40 fontes proches) : « Bsauté, » — net progrès, confusion résiduelle (e → s) ;
- 320 × 79 images (40 fontes pour 8 polices différentes) : « Beauté, » — reconnaissance exacte.
- Les résultats sont identiques pour $K=1$ et $K=4$ sur cet exemple. Avec une seule image par symbole, les quatre voisins portent quatre symboles distincts. La règle de départage de Q26 redonne alors le choix du plus proche voisin.

Le tiret de `Bssi!-,` est reproduit tel qu'il figure dans le tableau. Il manque dans la liste `symboles` de l'énoncé et ne pourrait donc pas être renvoyé avec cette liste.

**Conclusion.** Sur les sept caractères testés, le nombre de reconnaissances correctes passe de 2 à 6 puis à 7 lorsque la base s'enrichit. Ce seul essai ne permet pas de conclure sur le meilleur choix de $K$ en général.

## Bilan

**Méthodes à retenir** :

- **Partie I** : 256 valeurs → 8 bits ; 300 ppp ≈ 120 px/cm → A4 = 2520 × 3564 px → $2{,}16 \times 10^8$ bits en couleur ; complexité d'un parcours complet d'image = Θ(pq) ; binarisation par seuil strict.
- **Partie II** : rotation = parcours de l'image d'arrivée + rotation inverse + interpolation bilinéaire (Q4–Q5) ; `uint8` = 1 octet/pixel mais soustraction modulo 256 (18 − 23 → 251, Q6) ; segmentation = histogramme des pixels noirs par ligne + détection des blocs (Q7–Q8) ; orientation automatique = **dichotomie**, intervalle divisé par 2 par itération, $1+2k$ évaluations pour $k$ itérations dans le DR (Q9–Q10) ; restauration = graphe à n+2 sommets, flot max par **Edmonds-Karp**, coupe min, théorème flot max = coupe min (exemple : flot 70, A = {S, 2}) (Q11–Q15).
- **Partie III** : SQL — filtres sur les bornes incluses, jointures, GROUP BY + COUNT (Q16–Q18) ; K-NN — distance euclidienne image à image, dictionnaire de distances, K plus petites par insertion en Θ(nK) ≪ Θ(n log n) quand K petit, vote majoritaire (Q19–Q26) ; la qualité dépend de la richesse de la base (Q27).

**Pré-requis à revoir** : codage binaire et unités de stockage ; complexité des parcours de matrices ; interpolation linéaire/bilinéaire et rotation 2D ; arithmétique des entiers non signés ; graphes de flot (résiduel, Edmonds-Karp, coupe) ; SQL (jointures, agrégation) ; tris et complexité ; classification K-NN.

**Questions classiques transposables à d'autres sujets** : Q1 (taille mémoire d'une image), Q5 (rotation par interpolation bilinéaire), Q6 (débordement uint8), Q9 (dichotomie et nombre d'itérations), Q13–Q14 (Edmonds-Karp et coupe min sur un petit graphe), Q16–Q18 (SQL avec jointures et GROUP BY), Q24–Q25 (sélection des K plus petits en Θ(nK)), Q27 (influence de la base d'apprentissage en K-NN).

# CCINP PSI — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/077e965d7e3df0bc1d9910eb7162ea596d4d32b6#diff-ba60d34a882db449fa4a471392860f545b5cbe7ab521b0a981709c380622da8b) |

## Présentation du sujet

Épreuve d'Informatique mutualisée avec e3a-Polytech, filière PSI, session 2023 (durée 3 h, calculatrices interdites ; langage Python imposé, sauf pour les bases de données en SQL). Le sujet, intitulé « Reconnaissance optique de caractères » (OCR), comporte 16 pages d'énoncé, annexe comprise, et un document réponse de 12 pages ; il est composé de trois parties et de 27 questions :

- **Partie I — Acquisition d'un document** (Q1 à Q3) : taille d'un mot binaire, dimensions et taille mémoire d'une image A4 couleur à 300 ppp, conversion en niveaux de gris et sa complexité, binarisation par seuil ;
- **Partie II — Reconnaissance du document** (Q4 à Q15) : rotation d'image par interpolation bilinéaire, piège de l'arithmétique non signée sur 8 bits, segmentation en lignes par histogramme de pixels noirs, détection automatique de l'orientation (dichotomie), restauration d'image par coupe de graphe (flot maximal, algorithme d'Edmonds-Karp) ;
- **Partie III — Détermination des caractères** (Q16 à Q27) : requêtes SQL sur une base de fontes/caractères/symboles, puis classification d'un caractère inconnu par la méthode des K plus proches voisins (K-NN).

## Partie I — Acquisition d'un document

### Q1
#### Solution

Les entiers de 0 à 255 sont au nombre de $256 = 2^8$. Il faut un mot de **8 bits** (un octet) pour coder chaque composante couleur.

$$\boxed{\text{taille du mot} = 8\ \text{bits}}$$

Une résolution de 300 ppp (pixels par pouce), avec 1 pouce ≈ 2,5 cm, donne 300 / 2,5 = 120 pixels par centimètre. Le format A4 (21 cm × 29,7 cm) donne donc en pixels :

$$
\boxed{\begin{aligned}
21 \times 120 &= 2520\ \text{px en largeur}\\
29{,}7 \times 120 &= 3564\ \text{px en hauteur}
\end{aligned}}
$$

soit une image de $p \times q = 3564 \times 2520$ pixels. Chaque pixel couleur comporte 3 composantes (R, G, B) codées sur 8 bits chacune, d'où la taille du fichier image :

$$
\begin{aligned}
3564 \times 2520 \times 3 \times 8 &= \boxed{215\,550\,720\ \text{bits}}\\
&\approx 2{,}16 \times 10^{8}\ \text{bits}\\
&\approx 26{,}9\ \text{Mo}.
\end{aligned}
$$

### Q2
#### Solution

Pour les listes de listes du sujet, on corrige deux coquilles dans `conversion_gris`. On initialise l'image par `initialise(n0, n1, 0)` et on écrit le résultat dans `img[i][j]`.

La fonction `conversion_gris` parcourt une fois chaque pixel de l'image (double boucle sur les $n_0 \times n_1$ pixels) et effectue un nombre constant d'opérations par pixel (lecture du triplet, moyenne pondérée, écriture) ; l'appel à `initialise` est également en $\Theta(n_0 n_1)$. D'où :

$$\boxed{\Theta(n_0\,n_1) = \Theta(n)}$$

Ici, $n = n_0 n_1$ est le nombre de pixels.

### Q3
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

## Partie II — Reconnaissance du document

**II.1 — Rotation de l'image.** On corrige une rotation parasite de l'image scannée en parcourant l'image d'arrivée : pour chaque pixel $(n_i, n_j)$, on retrouve par rotation d'angle $-\alpha$ le pixel virtuel $(x, y)$ de l'image initiale, dont on calcule la valeur par interpolation bilinéaire entre ses 4 voisins.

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

Pour chaque pixel $(n_i, n_j)$ de l'image tournée, on applique la rotation d'angle $-\alpha$ (matrice inverse de celle de l'énoncé) au vecteur centré sur O, ce qui donne les coordonnées $(x, y)$ du pixel virtuel de l'image initiale ; s'il appartient à l'image, on lui affecte sa valeur bilinéaire, sinon le pixel reste blanc (255).

Sur la dernière ligne ou la dernière colonne, `bilineaire` lit encore un voisin d'indice supérieur. Dupliquer ces bords permet de conserver leur valeur, y compris pour une rotation de 0°. Le test porte sur les dimensions d'origine afin de laisser blancs les points extérieurs.

### Q6
#### Solution

**Intérêt des 8 bits.** Un pixel en niveaux de gris occupe un octet en `uint8`. Pour les données d'un tableau de même taille, on divise donc la place mémoire par 4 par rapport à des entiers sur 32 bits et par 8 par rapport à des entiers sur 64 bits. Cela peut aussi réduire le temps de transfert des données.

**Problème du non signé.** Lorsque la différence doit tenir en `uint8`, elle est réduite modulo 256.

$$\boxed{18 - 23 \equiv -5 \equiv 251 \pmod{256}}$$

Dans `lineaire`, 251 remplace la **différence** $-5$ entre les deux valeurs. À mi-chemin de 23 à 18, le calcul donne alors $23 + 251/2 = 148{,}5$ au lieu de $23 - 5/2 = 20{,}5$. Ces erreurs expliquent la pixellisation de la figure 5. Il faut convertir les valeurs avant la soustraction, par exemple par `int(pix1) - int(pix0)`.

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

### Q9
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

### Q14
#### Solution

Dans le graphe résiduel final, les sommets accessibles depuis S par des arcs non saturés sont S et 2 (S→2 = 160 > 0) :

$$
\boxed{\begin{aligned}
A &= \{S, 2\}\\
B &= \{1, 4, P\}
\end{aligned}}
$$

La capacité de la coupe, somme des capacités des arcs orientés de A vers B, vaut :

$$
\begin{aligned}
c(A,B) &= c(S\to 1) + c(S\to 4) + c(2\to 1) + c(2\to P)\\
       &= 0 + 20 + 5 + 45\\
       &= \boxed{70}.
\end{aligned}
$$

On retrouve bien la valeur du flot maximal de la Q13 : c'est le **théorème flot maximal = coupe minimale**.

### Q15
#### Solution

Sur la figure 14, **$A$ réunit la source et le fond blanc, $B$ le puits et le « t » noir**.

Placer le pixel $i$ dans $A$ fait couper son arc vers le puits, de coût $255-v_i$. Le placer dans $B$ fait couper l'arc venant de la source, de coût $v_i$. Un pixel clair est donc favorisé du côté de la source et un pixel sombre du côté du puits.

Dans `sgm`, le côté source est codé par `False` et le côté puits par `True`. Après `logical_not` et conversion en entiers, `img2` vaut **1 sur le fond et 0 sur la lettre**. Pour un codage en 0 et 255, il faut multiplier ce résultat par 255.

Le contour du « t » est plus net, même si les marches d'escalier restent visibles. Chaque paire de voisins séparés par la coupe ajoute 5 au coût. Ce terme peut faire basculer un pixel de gris intermédiaire. Il ne supprime pas tout bruit isolé. Par exemple, garder un pixel noir entouré de quatre pixels blancs coûte $4\times 5=20$, alors que le rendre blanc coûte 255.

## Partie III — Détermination des caractères

**III.1 — Analyse de la base de données de caractères.** Trois tables : SYMBOLES(id, label, catégorie), FONTES(id, nom, famille, taille, graisse, style), CARACTERES(id, id_symbole, id_fonte, fichier).

### Q16
#### Solution

```sql
SELECT id
FROM FONTES
WHERE nom = 'Zurich'
  AND style = 'romain'
  AND taille >= 10 AND taille <= 16;
```

### Q17
#### Solution

```sql
SELECT c.fichier
FROM CARACTERES c
JOIN SYMBOLES s ON c.id_symbole = s.id
WHERE s.label = 'A';
```

On peut aussi écrire la jointure en produit cartésien avec `WHERE c.id_symbole = s.id AND s.label = 'A'`.

### Q18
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

**III.2 — Classification automatique des caractères (K plus proches voisins).** Un caractère à identifier est comparé à toutes les images de référence ; on retient les K plus petites distances et le symbole majoritaire parmi ces voisins.

### Q19
#### Solution

Pour `nomFichier = "Zurich Light BT_majuscules18_10.png"` :

- `car = nomFichier.split('_')` → `['Zurich Light BT', 'majuscules18', '10.png']`
- `num = car[2].split('.')[0]` → `'10'`
- `var = car[1][:len(car[1]) - 2]` → `'majuscules'` (on retire les 2 derniers caractères, c'est-à-dire la taille '18')
- `ind = categories.index('majuscules')` → `0`
- retour : `symboles[0][int('10')]`, soit la 11ᵉ lettre (indice 10) de `"ABCDEFGHIJKLMNOPQRSTUVWXYZ"` :

$$\boxed{\text{la fonction renvoie } \texttt{'K'}}$$

### Q20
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
            # Convertir en flottants avant de soustraire pour éviter le débordement.
            ecart = float(im1[i][j]) - float(im2[i][j])
            d = d + ecart ** 2
    return sqrt(d)  # racine carrée de la somme des carrés des écarts
```

C'est la distance euclidienne pixel à pixel entre les deux images (supposées de mêmes dimensions).

### Q22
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
#### Solution

En se plaçant dans le pire des cas, on peut trier les $n$ distances avec le **tri fusion**. La fusion coûte au total un temps linéaire par niveau et le nombre de niveaux est de l'ordre de $\log_2 n$. La complexité est donc

$$\boxed{\Theta(n \log n)}$$

Le tri rapide a un pire cas en $O(n^2)$.

### Q24
#### Solution

Les trois zones complétées :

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

On suppose $1\le K\le n$. Les valeurs infinies occupent les places encore libres. Si la nouvelle distance est inférieure à la dernière, on décale les distances plus grandes pour insérer la nouvelle à son rang. Seule l'ancienne dernière valeur est éliminée. La liste `voisins` est maintenue triée par distance croissante et contient, à la fin, les K plus petites distances accompagnées de leur symbole.

### Q25
#### Solution

La liste est initialisée en $\Theta(K)$. Chaque distance entraîne un test, puis, si elle est retenue, au plus $K-1$ décalages et une écriture. Pour des distances strictement décroissantes, chaque insertion se fait en tête et atteint ce maximum. Pour $1\le K\le n$, on obtient donc

$$\boxed{\text{complexité pire cas} = \Theta(n\, K)}$$

Pour $K\le 5$, le coût est **linéaire en $n$**, contre $\Theta(n\log n)$ pour le tri fusion. La sélection est donc asymptotiquement plus efficace pour $n$ grand.

Pour $n=320\times79=25\,280$ et $K=5$, on compare $nK=126\,400$ à $n\log_2 n\approx 3{,}7\times10^5$. Ces expressions donnent des ordres de grandeur.

### Q26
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
#### Solution

- Base de 79 images (une seule fonte, une image par symbole) : le texte « Beauté, » est lu « Bssi!-, » — la reconnaissance échoue presque complètement : une base aussi pauvre (une seule fonte) ne représente pas la variabilité des caractères.
- Base de 40 × 79 images (40 fontes proches de celle du texte) : « Bsauté, » — nette amélioration, mais il reste des confusions (le « e » est pris pour un « s »).
- Base de 320 × 79 images (40 fontes pour 8 polices différentes) : « Beauté, » — le mot est reconnu exactement.
- Les résultats sont identiques pour $K=1$ et $K=4$ sur cet exemple. Avec une seule image par symbole, les quatre voisins portent quatre symboles distincts. La règle de départage de Q26 redonne alors le choix du plus proche voisin.

Le tiret de `Bssi!-,` est reproduit tel qu'il figure dans le tableau. Il manque dans la liste `symboles` de l'énoncé et ne pourrait donc pas être renvoyé avec cette liste.

**Conclusion.** Sur les sept caractères testés, le nombre de reconnaissances correctes passe de 2 à 6 puis à 7 lorsque la base s'enrichit. Ce seul essai ne permet pas de conclure sur le meilleur choix de $K$ en général.

## Bilan

- **Partie I (acquisition)** : une composante couleur se code sur 8 bits ; une image A4 à 300 ppp fait 2520 × 3564 pixels, soit ≈ $2{,}16 \times 10^8$ bits en couleur (3 composantes × 8 bits) ; conversion en niveaux de gris en Θ(p q) ; binarisation par seuil (255 si strictement supérieur au seuil).
- **Partie II (reconnaissance du document)** : rotation par interpolation bilinéaire (on parcourt l'image d'arrivée, on applique la rotation inverse au vecteur centré, on teste l'appartenance à l'image, pixel hors image = 255) ; `uint8` = gain mémoire (1 octet/pixel) mais débordement modulo 256 (18 − 23 → 251), d'où la pixellisation ; segmentation par histogramme des pixels noirs par ligne et détection des blocs [début, fin] ; orientation automatique par dichotomie, en O(log((b−a)/ε)) évaluations, l'intervalle étant divisé par 2 à chaque itération ; restauration par coupe de graphe : n+2 sommets, arcs de voisinage de capacité 5, arcs terminaux v(i) et 255 − v(i), flot maximal par Edmonds-Karp (exemple du DR : flot 70 = coupe {S, 2} | {1, 4, P}), théorème flot maximal = coupe minimale.
- **Partie III (détermination des caractères)** : SQL (SELECT / WHERE, jointures, GROUP BY + COUNT) ; K-NN : distance euclidienne pixel à pixel, dictionnaire symbole → liste de distances, extraction des K plus petites par liste triée de taille K en Θ(n K) — nettement mieux qu'un tri complet en Θ(n log n) quand n est grand et K ≤ 5 — puis vote majoritaire ; la reconnaissance s'améliore ici avec la diversité des fontes et polices de la base.

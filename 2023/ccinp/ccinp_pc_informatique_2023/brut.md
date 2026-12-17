# CCINP PC — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ce01229942c143a6aaf77acbe77e484641d00554#diff-65427500e8b98fc3f5eb7cd63209d49e3599b38c46b8dda95b98ffcde6cbd159) |

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière PC, session 2023 (épreuve mutualisée avec e3a-Polytech, durée 3 h, calculatrices interdites). À traiter en Python, sauf pour les bases de données (SQL). Le sujet porte sur la **reconnaissance optique de caractères (OCR)** et comporte **27 questions** en trois parties :

- **Partie I — Acquisition d'un document** (Q1 à Q3) : codage des couleurs, taille d'une image A4 scannée, conversion en niveaux de gris, complexité, binarisation ;
- **Partie II — Reconnaissance du document** (Q4 à Q15) : rotation de l'image par interpolation bilinéaire (II.1), segmentation en lignes par histogramme et recherche de l'orientation par dichotomie (II.2), restauration d'image par flot maximal / coupe minimale avec la librairie `maxflow` (II.3) ;
- **Partie III — Détermination des caractères** (Q16 à Q27) : requêtes SQL sur la base de fontes (III.1), puis classification par les K plus proches voisins (III.2).

## Partie I — Acquisition d'un document

### Q1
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

### Q2
#### Solution
La fonction parcourt chaque pixel une et une seule fois (deux boucles imbriquées sur les p lignes et q colonnes) avec un nombre constant d'opérations par pixel :

$$\boxed{\text{complexité} = \Theta(p\,q)}$$

en opérations élémentaires. Hors image résultat, les indices et les variables temporaires occupent une mémoire auxiliaire constante.

Remarque signalée comme le demande l'énoncé : le code donné contient deux coquilles — `initialise(p, q, 0)` devrait être `initialise(n0, n1, 0)` (les variables `p` et `q` n'y sont pas définies), et `img[i, j] = int(val)` n'est pas valide pour une liste de listes : il faut écrire `img[i][j] = int(val)`. La complexité n'en est pas modifiée.

### Q3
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

## Partie II — Reconnaissance du document

II.1 (rotation, Q4–Q6), II.2 (segmentation, Q7–Q10), II.3 (restauration par coupe de graphe, Q11–Q15).

### Q4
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

### Q5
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

### Q6
#### Solution
Les 256 niveaux de gris tiennent sur **8 bits (`uint8`, 1 octet par pixel)**. Par rapport à des entiers sur 32 bits, on divise par 4 la place occupée par les données. La réduction du volume à lire et à écrire peut accélérer le traitement.

Le problème est l'**arithmétique non signée modulo 256** : la soustraction 18 − 23 vaut −5, mais stockée dans un entier non signé sur 8 bits elle devient :

$$18 - 23 \equiv -5 \equiv 251 \pmod{256}$$

Dans `lineaire`, le terme `(pix1 - pix0)` avec des `uint8` « déborde » dès que pix1 < pix0 et produit un entier positif (251 au lieu de −5), d'où des interpolations absurdes et l'image pixellisée de la figure 5. On peut écrire `float(pix1) - float(pix0)` pour éviter ce débordement tout en conservant les valeurs intermédiaires non entières.

### Q7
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

### Q9
#### Solution
À chaque itération, le nouvel intervalle est l'un des trois [a, c], [c, b] ou [ac, cb] : sa longueur est exactement la moitié de celle de [a, b]. Après n itérations la longueur vaut $(b-a)/2^n$, donc la boucle s'arrête dès que $(b-a)/2^n \le \varepsilon$ : **l'algorithme termine toujours**.

Il s'agit d'une **recherche de maximum par dichotomie** (division par deux de la longueur de l'intervalle). Pour $\varepsilon>0$, si la largeur initiale $b-a$ ne dépasse pas $\varepsilon$, il faut **zéro itération**. Sinon, le plus petit entier satisfaisant la condition d'arrêt est

$$\boxed{n = \left\lceil \log_2\!\left(\frac{b-a}{\varepsilon}\right) \right\rceil}$$

### Q10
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

### Q11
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

### Q12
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

### Q13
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

### Q14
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
#### Solution
L'arête S→i a pour capacité la valeur du pixel i (grande pour un pixel clair) et l'arête i→P a pour capacité 255 − val(i) (grande pour un pixel sombre) : la coupe range donc **du côté de S (ensemble A) les pixels clairs, c'est-à-dire le fond**, et **du côté de P (ensemble B) les pixels sombres, c'est-à-dire le caractère**. Sur la figure 14, les pixels du « t » restauré appartiennent à B (valeur 0, noir) et le fond à A (valeur 255, blanc).

Chaque paire de voisins séparés par la coupe coûte 5. Cette pénalité peut faire basculer un pixel de gris intermédiaire du côté de ses voisins. Elle ne suffit pas à éliminer tout bruit. Par exemple, un pixel noir isolé parmi quatre blancs coûte 20 à conserver et 255 à blanchir. Sur la figure 14, le contour du « t » est net, avec des marches d'escalier dues à la faible résolution.

L'expression `numpy.int_(numpy.logical_not(sgm))` produit des valeurs 0 et 1. Pour retrouver le codage 0 et 255 de la Q3, il suffit de les multiplier par 255.

## Partie III — Détermination des caractères

III.1 (base de données, Q16–Q18), III.2 (classification KNN, Q19–Q27).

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

### Q19
#### Solution
Avec `nomFichier = "Zurich Light BT_majuscules18_10.png"` :

- `car = ["Zurich Light BT", "majuscules18", "10.png"]` ;
- `num = "10"` ;
- `var = "majuscules"` (on retire les deux derniers caractères de `"majuscules18"`) ;
- `ind = categories.index("majuscules") = 0` ;
- la fonction renvoie `symboles[0][int("10")]`, c'est-à-dire la 11ᵉ lettre de `"ABCDEFGHIJKLMNOPQRSTUVWXYZ"` :

$$\boxed{\text{retour} = \texttt{"K"}}$$

ce qui est cohérent avec l'énoncé (majuscule K de la police Zurich Light BT, taille 18).

### Q20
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
#### Solution
On peut utiliser le **tri fusion**, dont la complexité temporelle dans le pire des cas est :

$$\boxed{\Theta(n \log n)}$$

où n est le nombre total d'images de référence (tous symboles confondus). Chaque niveau de fusion traite au total un nombre linéaire d'éléments et la division en deux à chaque étape donne un nombre logarithmique de niveaux.

### Q24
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

### Q25
#### Solution
Pour chacune des n distances, le test coûte un temps constant et l'insertion décale au plus $K-1$ éléments. Si les distances arrivent dans l'ordre strictement décroissant, chaque candidat se place en tête et ces $K-1$ décalages ont toujours lieu, y compris lorsque des cases contiennent encore l'infini. Le coût initial de $\Theta(K)$ pour créer la liste est absorbé. La complexité dans le pire des cas vaut donc

$$\boxed{\Theta(n\,K)}$$

Avec $1 \le K \le 5$, le coût est linéaire en n, ce qui est asymptotiquement préférable à un tri complet en $\Theta(n\log n)$.

### Q26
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

### Q27
#### Solution
Avec 79 images, seuls le « B » et la virgule sont corrects dans « Bssi!-, » (2 sur 7). Il n'y a qu'une référence par symbole. Pour K = 4, les quatre voisins ont donc une voix chacun et la règle de Q26 retient le plus proche, comme pour K = 1.

Avec 40 fontes proches de celle du texte (3 160 images), le résultat « Bsauté, » ne comporte qu'une erreur, un « s » à la place du « e ». Avec 40 fontes pour 8 polices (25 280 images), les sept caractères de « Beauté, » sont reconnus. **K = 1 et K = 4 donnent les mêmes résultats** pour chaque base. Sur cet exemple, la reconnaissance s'améliore quand la base s'enrichit. Sa taille et sa diversité variant ensemble, le tableau ne permet pas de séparer leurs effets.

## Bilan

- **Partie I** : 8 bits par composante couleur ; A4 à 300 ppp = 2 520 × 3 564 px, soit 215 550 720 bits (≈ 26,9 Mo) ; complexité d'un traitement pixel par pixel : $\Theta(pq)$ ; binarisation par seuil (255 si > seuil, 0 sinon). Deux coquilles du code source signalées (Q2) : `initialise(p, q, 0)` → `initialise(n0, n1, 0)` et `img[i, j]` → `img[i][j]`.
- **Partie II** : rotation par interpolation bilinéaire en parcourant l'image d'arrivée et en appliquant la rotation inverse (−α) ; piège du uint8 (arithmétique modulo 256, 18 − 23 = 251) ; segmentation par histogramme des pixels noirs par ligne et détection des blocs ; recherche de l'orientation par dichotomie, $n = \lceil \log_2((b-a)/\varepsilon) \rceil$ itérations si $b-a>\varepsilon$, aucune sinon ; restauration par flot maximal (Edmonds-Karp : 3 chemins, flot 70 sur le graphe réduit du DR) et coupe minimale A = {S, 2}, B = {1, 4, P}, capacité 70 = flot max.
- **Partie III** : SQL (SELECT / WHERE / JOIN / GROUP BY + COUNT) ; nommage des fichiers décodé par `split('_')` ; distance euclidienne entre images $\Theta(pq)$ ; K plus proches voisins : extraction des K minima en $\Theta(nK)$ (meilleur que le tri en $\Theta(n\log n)$ pour K petit) ; la base de référence doit couvrir la variabilité des fontes, K = 1 et K = 4 donnent ici le même résultat.

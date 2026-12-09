# CCINP PC — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière PC, session 2023 (épreuve mutualisée avec E3A-Polytetch, durée 3 h, calculatrices interdites). À traiter en Python, sauf pour les bases de données (SQL). Le sujet porte sur la **reconnaissance optique de caractères (OCR)** et comporte **27 questions** en trois parties :

- **Partie I — Acquisition d'un document** (Q1 à Q3) : codage des couleurs, taille d'une image A4 scannée, conversion en niveaux de gris, complexité, binarisation ;
- **Partie II — Reconnaissance du document** (Q4 à Q15) : rotation de l'image par interpolation bilinéaire (II.1), segmentation en lignes par histogramme et recherche ternaire de l'orientation (II.2), restauration d'image par flot maximal / coupe minimale avec la librairie `maxflow` (II.3) ;
- **Partie III — Détermination des caractères** (Q16 à Q27) : requêtes SQL sur la base de fontes (III.1), puis classification par les K plus proches voisins (III.2).

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les figures 1 à 14 sont des images. Toutes les questions restent traitables par la méthode et les données textuelles (valeurs des pixels de la figure 10, étiquettes des figures 11 à 13, exemple de coupe de la figure 13, résultats de détection de Q8) ; les points purement qualitatifs (figures 5, 6, 14) sont analysés sans valeur inventée.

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

en opérations élémentaires (mémoire auxiliaire nulle hors l'image résultat).

Remarque signalée comme le demande l'énoncé : le code donné contient deux coquilles — `initialise(p, q, 0)` devrait être `initialise(n0, n1, 0)` (les variables `p` et `q` n'y sont pas définies), et `img[i, j] = int(val)` n'est pas valide pour une liste de listes : il faut écrire `img[i][j] = int(val)`. La complexité n'en est pas modifiée.

### Q3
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

Elle interpole d'abord selon y sur chacune des deux lignes x0 et x1 (valeurs intermédiaires a et b), puis selon x entre a et b : c'est exactement l'approximation bilinéaire décrite dans l'énoncé. Les trois autres propositions mélangent les indices des quatre voisins (par exemple `im[x0][y1]` à la place de `im[x1][y1]`, ou `y1` au lieu de `x1` comme dernier argument de `lineaire`).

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

### Q6
#### Solution
Un niveau de gris ne requiert que 256 valeurs : se contraindre à **8 bits (uint8, 1 octet par pixel)** divise par 4 (ou plus, selon le type natif) la mémoire occupée par l'image et accélère les traitements (meilleur remplissage du cache, traitements vectorisés).

Le problème est l'**arithmétique non signée modulo 256** : la sous-traction 18 − 23 vaut −5, mais stockée dans un entier non signé sur 8 bits elle devient :

$$18 - 23 \equiv -5 \equiv 251 \pmod{256}$$

Dans `lineaire`, le terme `(pix1 - pix0)` avec des `uint8` « déborde » dès que pix1 < pix0 et produit un grand entier positif (251 au lieu de −5), d'où des interpolations absurdes et l'image pixellisée de la figure 5. Il faut convertir en `int` (ou `float`) avant tout calcul, par exemple `int(pix1) - int(pix0)`.

### Q7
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

### Q9
#### Solution
À chaque itération, le nouvel intervalle est l'un des trois [a, c], [c, b] ou [ac, cb] : sa longueur est exactement la moitié de celle de [a, b]. Après n itérations la longueur vaut $(b-a)/2^n$, donc la boucle s'arrête dès que $(b-a)/2^n \le \varepsilon$ : **l'algorithme termine toujours**.

C'est la **recherche ternaire** (maximisation d'une fonction supposée unimodale sur l'intervalle). Le nombre d'itérations nécessaires pour une précision ε est :

$$\boxed{n = \left\lceil \log_2\!\left(\frac{b-a}{\varepsilon}\right) \right\rceil}$$

### Q10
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

### Q11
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

### Q12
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

Ligne S : capacités des arêtes S → i (valeur du pixel i) et S → P (0). Ligne i : arêtes de grille symétriques de capacité 5 vers les voisins de i, et arête i → P de capacité 255 − val(i). Les autres coefficients sont nuls.

### Q13
#### Solution
Graphe du DR : sommets S, 1, 2, 4, P ; arcs S→1 (cap. 0), S→2 (210), S→4 (20), 1→2 (5), 2→4 (5), 1→P (255), 2→P (45), 4→P (235).

Algorithme d'Edmonds-Karp (à chaque étape, plus court chemin de S à P en nombre d'arêtes dans le graphe résiduel, augmentation égale à la capacité résiduelle minimale du chemin) :

- Étape 1 : chemin $C_1 = S \to 2 \to P$, augmentation $a_1 = \min(210,\,45) = 45$. Résiduels : S→2 : 165, 2→P : 0.
- Étape 2 : chemin $C_2 = S \to 2 \to 4 \to P$, augmentation $a_2 = \min(165,\,5,\,235) = 5$. Résiduels : S→2 : 160, 2→4 : 0, 4→P : 230.
- Étape 3 : chemin $C_3 = S \to 4 \to P$, augmentation $a_3 = \min(20,\,230) = 20$. Résiduels : S→4 : 0, 4→P : 210.

Il n'existe alors plus de chemin de S à P dans le graphe résiduel (S→1 et S→4 sont à 0, 2→P et 2→4 sont saturés) : le flot maximal vaut

$$\boxed{f_{\max} = 45 + 5 + 20 = 70}$$

### Q14
#### Solution
Dans le graphe résiduel final, les sommets accessibles depuis S par des arcs de capacité résiduelle strictement positive sont S (arc S→2 : 160) et 2 (car 2→P et 2→4 sont saturés). Donc :

$$A = \{S,\, 2\}$$

$$B = \{1,\, 4,\, P\}$$

La capacité de la coupe est la somme des capacités des arcs orientés de A vers B :

$$\boxed{c(A,B) = c(S,1) + c(S,4) + c(2,4) + c(2,P) = 0 + 20 + 5 + 45 = 70}$$

qui est bien égale à la valeur du flot maximal : d'après le théorème flot maximal / coupe minimale, la coupe réalisée est minimale.

### Q15
#### Solution
L'arête S→i a pour capacité la valeur du pixel i (grande pour un pixel clair) et l'arête i→P a pour capacité 255 − val(i) (grande pour un pixel sombre) : la coupe range donc **du côté de S (ensemble A) les pixels clairs, c'est-à-dire le fond**, et **du côté de P (ensemble B) les pixels sombres, c'est-à-dire le caractère**. Sur la figure 14, les pixels de la lettre restaurée appartiennent à B (valeur 0, noir) et le fond à A (valeur 255, blanc).

Analyse : les arêtes de capacité 5 entre pixels voisins favorisent des régions spatialement cohérentes ; la coupe minimale (dont la capacité vaut le flot maximal) reclasse les pixels de bruit isolés dans la région dominante, ce qui supprime le bruit et restaure le caractère net de la figure 14. (Remarque : `numpy.int_(numpy.logical_not(sgm))` produit en toute rigueur des valeurs 0/1 ; c'est en les multipliant par 255 qu'on obtient l'image binaire 0/255 affichée.)

## Partie III — Détermination des caractères

III.1 (base de données, Q16–Q18), III.2 (classification KNN, Q19–Q27).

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
            d = d + (im1[i][j] - im2[i][j]) ** 2
    return d ** 0.5
```

C'est la distance euclidienne entre les deux images : $d = \sqrt{\sum_{i,j} (p_{ij} - q_{ij})^2}$. Complexité : $\Theta(p\,q)$ par image de référence.

### Q22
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
#### Solution
On peut utiliser le **tri fusion** (ou le tri par tas), dont la complexité temporelle dans le pire des cas est :

$$\boxed{\Theta(n \log n)}$$

où n est le nombre total d'images de référence (tous symboles confondus).

### Q24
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

### Q25
#### Solution
Pour chacune des n distances, l'insertion dans la liste triée de taille K décale au plus K éléments : la complexité dans le pire des cas est :

$$\boxed{\Theta(n\,K)}$$

Avec n grand et K ≤ 5, on a $nK \ll n\log n$ : extraire directement les K plus petits éléments par insertion est nettement plus efficace qu'un tri complet de complexité $\Theta(n\log n)$.

### Q26
#### Solution
```python
def symbole_majoritaire(voisins: list) -> str:
    compte = {}
    for d, sym in voisins:
        compte[sym] = compte.get(sym, 0) + 1
    return max(compte, key=compte.get)
```

On compte les occurrences de chaque symbole parmi les K voisins, et l'on renvoie le symbole le plus fréquent (en $\Theta(K)$).

### Q27
#### Solution
La base réduite à une seule fonte par symbole (79 images) ne suffit pas : la distance entre images est dominée par la différence de fonte entre le texte scanné et la référence, et le résultat est faux (« Bssi!-,"). Avec 40 fontes proches de celle du texte (40 × 79 images), le résultat devient presque correct (« Bsauté, ») pour K = 1 comme pour K = 4 : **la base doit couvrir la variabilité des fontes**. Ce n'est qu'avec 320 × 79 images (40 fontes × 8 polices) que la reconnaissance est exacte (« Beauté, »). **Le choix de K a peu d'influence ici** (K = 1 et K = 4 donnent les mêmes résultats) : c'est la richesse de la base de référence, bien plus que K, qui conditionne la qualité de la classification.

## Bilan

- **Partie I** : 8 bits par composante couleur ; A4 à 300 ppp = 2 520 × 3 564 px, soit 215 550 720 bits (≈ 26,9 Mo) ; complexité d'un traitement pixel par pixel : $\Theta(pq)$ ; binarisation par seuil (255 si > seuil, 0 sinon). Deux coquilles du code source signalées (Q2) : `initialise(p, q, 0)` → `initialise(n0, n1, 0)` et `img[i, j]` → `img[i][j]`.
- **Partie II** : rotation par interpolation bilinéaire en parcourant l'image d'arrivée et en appliquant la rotation inverse (−α) ; piège du uint8 (arithmétique modulo 256, 18 − 23 = 251) ; segmentation par histogramme des pixels noirs par ligne et détection des blocs ; recherche ternaire de l'orientation, $n = \lceil \log_2((b-a)/\varepsilon) \rceil$ itérations ; restauration par flot maximal (Edmonds-Karp : 3 chemins, flot 70 sur l'exemple) et coupe minimale A = {S, 2}, B = {1, 4, P}, capacité 70 = flot max.
- **Partie III** : SQL (SELECT / WHERE / BETWEEN / JOIN / GROUP BY + COUNT) ; nommage des fichiers décodé par `split('_')` ; distance euclidienne entre images $\Theta(pq)$ ; K plus proches voisins : extraction des K minima en $\Theta(nK)$ (meilleur que le tri en $\Theta(n\log n)$ pour K petit) ; la base de référence doit couvrir la variabilité des fontes, K influe peu.
- **Limites** : figures 1 à 14 non OCRisées ; toutes les réponses numériques demandées sont déduites du texte (valeurs des pixels, capacités, exemple de coupe 325, résultats de Q8) ; aucun résultat graphique n'a été inventé.

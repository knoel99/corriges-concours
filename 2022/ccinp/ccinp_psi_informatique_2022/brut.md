# CCINP PSI — Informatique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8b1c92a0c14329bed17bca5d39fc869a8a78bc11#diff-698c301e4c15fa18ec1eee94a089025f1900d786474a0a7bad288527945eda40) |

## Présentation du sujet

Épreuve spécifique filière PSI du concours CCINP, session 2022 (épreuve mutualisée avec E3A-Polytech, code PSI5IN, durée 3 heures, calculatrices interdites). Le sujet est à traiter en **Python** (numpy et matplotlib.pyplot supposés déjà importés ; seules les méthodes de liste `append` et `remove` sont acceptées, `min` et `max` sont proscrits). Il comporte **quatre parties et 25 questions** sur l'assemblage et la déformation de pièces automobiles par la méthode des éléments finis :

- **Partie I — Posage des pièces** (Q1 à Q6) : deux pièces discrétisées en 2D (listes d'altitudes), retournement de la pièce supérieure, droite passant par les deux points de contact, distances algébriques et posage optimal ;
- **Partie II — Maillage de la surface** (Q7 à Q12) : triangulation de Delaunay par insertion de nœuds et basculements d'arêtes (flips), test d'appartenance d'un point à un triangle par produits vectoriels ;
- **Partie III — Détermination de la matrice de rigidité d'une pièce** (Q13 à Q22) : poutre en traction 1D, solution analytique, fonctions de forme, matrice M tridiagonale, système linéaire résolu par pivot de Gauss partiel ;
- **Partie IV — Analyse et comparaison des résultats** (Q23 à Q25) : choix du posage d'une portière de véhicule, influence de la finesse du maillage (tableau de convergence).

## Partie I — Posage des pièces

### Q1
#### Solution
Sur la figure 2, les deux premiers points de la pièce 2 sont à l'altitude 3 et les deux suivants à l'altitude 2. On obtient **`P2 = [3., 3., 2., 2.]`**.

### Q2
#### Solution
```python
def retourne(Ls):
    n = len(Ls)
    Lr = []
    # Lire la liste de droite à gauche et changer chaque signe.
    for k in range(n - 1, -1, -1):
        Lr.append(-Ls[k])
    return Lr
```
Exemple : `retourne([1., 2., 3.])` renvoie `[-3., -2., -1.]`. La liste d'entrée n'est pas modifiée ; complexité en O(n).

### Q3
#### Solution
Méthode générale pour un posage aux points de contact d'indices n et p :

1. retourner la pièce 2 (fonction `retourne`, Q2) ;
2. calculer la droite de chaque pièce passant par ses points d'indices n et p (fonction `droite`, Q4) ;
3. en posage, les deux droites sont coïncidentes ; pour chaque abscisse $x_k = k\Delta x$, la distance algébrique entre les deux points en vis-à-vis est la différence de leurs altitudes par rapport à leur droite :

$$d_k = \bigl(z_k^{(2)} - (a_2 x_k + b_2)\bigr) - \bigl(z_k^{(1)} - (a_1 x_k + b_1)\bigr)$$

4. il y a collision dès que $\min_k d_k < 0$ ; aux points de contact, $d_n = d_p = 0$.

Après retournement, les altitudes de la pièce 2 sont `[-2., -2., -3., -3.]`. Dans le modèle de faible inclinaison, on leur ajoute une fonction affine de $k$ qui compense les écarts aux deux contacts choisis. Pour les contacts 0 et 1, il faut ajouter 4 puis 5, soit $k+4$. Pour 2 et 3, il faut ajouter 5 puis 6, soit $k+3$.

$$
\begin{array}{l|rrrr}
\text{Indice } k & 0 & 1 & 2 & 3\\
\hline
\text{Pièce 1} & 2 & 3 & 2 & 3\\
\text{Pièce 2 posée en 0 et 1} & 2 & 3 & 3 & 4\\
\text{Écart } d_k & 0 & 0 & 1 & 1\\
\hline
\text{Pièce 2 posée en 2 et 3} & 1 & 2 & 2 & 3\\
\text{Écart } d_k & -1 & -1 & 0 & 0
\end{array}
$$

Les profils se représentent ainsi, avec A pour la pièce 1, B pour la pièce 2 et X pour un contact.

```text
z    Contacts 0 et 1     Contacts 2 et 3
4 |  .   .   .   B       .   .   .   .
3 |  .   X   B   A       .   A   .   X
2 |  X   .   A   .       A   B   X   .
1 |  .   .   .   .       B   .   .   .
k    0   1   2   3       0   1   2   3
```

Il n'y a **aucune collision pour le posage en 0 et 1**. Pour le posage en 2 et 3, il y a **collision aux indices 0 et 1**.

### Q4
#### Solution
La droite $z = ax + b$ passe par $(n\Delta x, Ls[n])$ et $(p\Delta x, Ls[p])$ :

$$
\begin{aligned}
a &= \frac{Ls[n] - Ls[p]}{(n-p)\,\Delta x},\\
b &= Ls[n] - \frac{n\,(Ls[n] - Ls[p])}{n-p}.
\end{aligned}
$$

```python
def droite(Ls, n, p):
    a = (Ls[n] - Ls[p]) / ((n - p) * Delta_x)
    b = Ls[n] - n * (Ls[n] - Ls[p]) / (n - p)
    return [a, b]
```

### Q5
#### Solution
```python
def posage(Ls1, Ls2, n, p):
    a1, b1 = droite(Ls1, n, p)
    a2, b2 = droite(Ls2, n, p)
    N = len(Ls1)
    # Les deux contacts ont un écart exactement nul.
    dmax = 0.
    dmin = 0.
    for k in range(N):
        if k == n or k == p:
            continue
        xk = k * Delta_x
        h1 = Ls1[k] - (a1 * xk + b1)
        h2 = Ls2[k] - (a2 * xk + b2)
        d = h2 - h1
        if d > dmax:
            dmax = d
        if d < dmin:
            dmin = d
    return [dmax, dmin]
```
`min` et `max` étant proscrits, les extremums sont cherchés par comparaisons explicites. La pièce 2 (retournée) étant au-dessus de la pièce 1, $d_k > 0$ signifie un écart entre les pièces (pas de collision) ; aux points de contact, $d_n = d_p = 0$. La fonction renvoie `[dmax, dmin]`. On évite de recalculer les deux écarts nuls pour qu’un arrondi négatif ne fasse pas rejeter le posage en Q6.

### Q6
#### Solution
```python
def posage_opt(Ls1, Ls2):
    N = len(Ls1)
    best_dmax = None
    bn = 0
    bp = 0
    for n in range(N):
        for p in range(n + 1, N):
            dmax, dmin = posage(Ls1, Ls2, n, p)
            # Parmi les posages sans collision, minimiser le plus grand écart.
            if dmin >= 0:
                if best_dmax is None or dmax < best_dmax:
                    best_dmax = dmax
                    bn = n
                    bp = p
    return [bn * Delta_x, bp * Delta_x]
```
On balaie toutes les paires (n, p) de points de contact ; on écarte celles qui collisionnent ($d_{min} < 0$) et l'on garde, parmi celles sans collision, celle dont la distance maximale est la plus petite. La fonction renvoie les **abscisses** des deux points de contact du posage optimal (les indices retenus sont `bn` et `bp`).

On essaie $\binom{N}{2} = \frac{N(N-1)}{2}$ paires. Chaque appel à `posage` parcourt les $N$ indices et effectue deux comparaisons d'écarts pour chacun des $N-2$ indices hors contact. Le choix du meilleur couple n'ajoute qu'un nombre borné de comparaisons par paire. La complexité est donc

$$\Theta(N^3)\ \text{comparaisons}$$

## Partie II — Maillage de la surface

### Q7
#### Solution
Maillage initial : `T = [[0,1,2],[2,3,0]]`, le nœud P4 étant strictement à l'intérieur du triangle [0,1,2].

- **Insertion de P4** (addT) : suppression de [0,1,2], ajout des trois triangles [4,0,1], [4,1,2], [4,2,0] ;
- **Vérification de Delaunay**. Le cercle circonscrit à $P_0P_2P_3$ a pour centre l'intersection des médiatrices de $P_0P_3$ et $P_0P_2$. Sur la figure 7, $P_4$ est strictement à l'intérieur de ce cercle. Il faut donc basculer l'arête commune à [4,2,0] et [2,3,0]. On obtient [0,3,4] et [2,3,4]. Les arêtes opposées à $P_4$ sont désormais toutes sur le bord.

Triangulation finale (à l'ordre des indices près) : `T = [[0,1,4],[1,2,4],[0,3,4],[2,3,4]]`.

À gauche sur le document réponse, on garde la diagonale 0–2 et on relie 4 aux sommets 0, 1 et 2. À droite, on conserve le contour 0–1–2–3–0 et les trois segments issus de 4, puis on remplace 0–2 par 4–3.

```text
    Après insertion              Après basculement
1-----------------2             1-----------------2
|\            / /  \            |\            /    \
| \       /   /    |            | \       /        |
|  \  /     /      |            |  \  /            |
|   4     /        |            |   4              |
|  /    /          |            |  /   \           |
| /   /            |            | /        \       |
|/  /              |            |/             \   |
0------------------3            0------------------3
```

### Q8
#### Solution
```python
def addT(indN, indT):
    T1 = T[indT]
    # Chaque arête de l'ancien triangle délimite un triangle avec indN.
    T.append([indN, T1[0], T1[1]])
    T.append([indN, T1[1], T1[2]])
    T.append([indN, T1[2], T1[0]])
    T.remove(T1)
```

### Q9
#### Solution
C'est la **proposition 2**. La proposition 1 ajoute `Ls[k]` une fois par indice j dans la branche `else` : `Lflip` contient alors des doublons et peut contenir des sommets de l'arête commune. La proposition 3 compare les sommets deux à deux **par position** (`T2[k] == T1[k]`), ce qui est faux car l'ordre des indices dans un triangle est quelconque. La proposition 2 repère l'arête commune par test d'appartenance (`T2[k] in T1`) et les deux sommets restants par complément, ce qui donne exactement les deux extrémités de l'arête commune dans `Ledge`. Dans `Lflip` viennent le sommet propre à `T2`, puis celui propre à `T1`.

### Q10
#### Solution
```python
def insideT(indN, T1):
    # Formule de cross en dimension 2 donnée en annexe.
    def cross(u, v):
        return u[0] * v[1] - u[1] * v[0]

    A = noeud[T1[0]]
    B = noeud[T1[1]]
    C = noeud[T1[2]]
    M = noeud[indN]
    AB = B - A
    AC = C - A
    AM = M - A
    BC = C - B
    BA = A - B
    BM = M - B
    CA = A - C
    CB = B - C
    CM = M - C
    if cross(AB, AM) * cross(AB, AC) > 0:
        if cross(BC, BM) * cross(BC, BA) > 0:
            if cross(CA, CM) * cross(CA, CB) > 0:
                return True
    return False
```
Pour chaque arête orientée, le produit des deux déterminants est strictement positif si M et le sommet opposé sont du même côté de la droite. Les trois tests simultanés caractérisent l'intérieur du triangle. L'énoncé exclut les points sur les arêtes.

### Q11
#### Solution
**Intérêt de la ligne 3** : `edge(indN, indT)` renvoie `None` lorsque l'arête opposée au nœud inséré est une arête de bord du maillage (aucun triangle voisin) ; il n'y a alors rien à vérifier ni à basculer, ce qui évite une erreur d'indice et arrête la récursion sur l'enveloppe convexe.

Le squelette écrit `cercle` à la ligne 4. On utilise le nom `circle` donné dans la liste des fonctions page 7.

```python
def checkedge(indN, indT):
    indA = edge(indN, indT)
    if indA != None:
        C, R = circle(T[indA])
        if insideC(C, R, noeud[indN]):
            flip(indT, indA)
            # Le nœud inséré appartient aux deux triangles modifiés.
            checkedge(indN, indT)
            checkedge(indN, indA)
```

### Q12
#### Solution
```python
def delaunay(points):
    global T, noeud
    noeud = points  # Tableau consulté par insideT et checkedge.
    N = len(noeud)
    T = [[0, 1, 2], [2, 3, 0]]
    for k in range(4, N):
        for indT in range(len(T)):
            if insideT(k, T[indT]):
                addT(k, indT)
                for t in range(len(T) - 3, len(T)):
                    checkedge(k, t)
                break
    return T
```
Dans l'appel `delaunay(noeud)`, le paramètre est nommé `points` pour que l'on puisse affecter le tableau reçu à la variable globale `noeud` utilisée par les autres fonctions. Après `addT`, les trois derniers triangles de T sont les trois triangles issus de l'insertion du nœud k ; on leur applique `checkedge` (les basculements préservent le fait que ces triangles contiennent k).

## Partie III — Détermination de la matrice de rigidité d'une pièce

### Q13
#### Solution
```python
# Évaluer la formule analytique sur les n abscisses, bornes comprises.
x = linspace(0, L, n)
uth = -p0 * x**2 / (2 * E * S) + (Fx + L * p0) * x / (E * S)
plot(x, uth)
```

### Q14
#### Solution
Avec $dx = L/n$ et $x_k = k\,dx$, la fonction de forme chapeau vaut :

$$
\Phi_k(x) =
\begin{cases}
\dfrac{x - x_{k-1}}{dx} & \text{si } k>0 \text{ et } x \in [x_{k-1}, x_k]\\[2mm]
\dfrac{x_{k+1} - x}{dx} & \text{si } k < n \text{ et } x \in [x_k, x_{k+1}]\\[2mm]
0 & \text{sinon}
\end{cases}
$$

```python
def phi(k, x):
    dx = L / n
    xk = k * dx
    # Hors du support, la fonction est nulle. Sinon, interpoler sur le côté voulu.
    if x < xk - dx or x > xk + dx:
        return 0.
    if x <= xk:
        return (x - (xk - dx)) / dx
    return (xk + dx - x) / dx
```

### Q15
#### Solution
Sur $I_m=]x_m,x_{m+1}[$, la fonction $\Phi_m$ décroît de 1 à 0 et $\Phi_{m+1}$ croît de 0 à 1. Leurs dérivées valent donc respectivement $-n/L$ et $+n/L$. Toutes les autres dérivées sont nulles. Comme le permet l'énoncé, on choisit la valeur zéro aux nœuds pour les produits à intégrer.

$$
\Phi_i'(x)\Phi_j'(x)=
\begin{cases}
(n/L)^2 & \text{si } 0 < i = j < n,\ x\in I_{i-1}\cup I_i,\\
(n/L)^2 & \text{si } i=j=0,\ x\in I_0,\\
(n/L)^2 & \text{si } i=j=n,\ x\in I_{n-1},\\
-(n/L)^2 & \text{si } |i-j|=1,\ x\in I_{\min(i,j)},\\
0 & \text{sinon}.
\end{cases}
$$

Chaque intervalle de longueur $dx=L/n$ contribue donc pour $n/L$ ou $-n/L$ lorsque le produit y est non nul. On obtient

$$
\int_0^L \frac{d\Phi_i}{dx}\frac{d\Phi_j}{dx}\,dx =
\begin{cases}
\dfrac{2}{dx} = \dfrac{2n}{L} & \text{si } i = j,\ 0 < i < n\\[2mm]
\dfrac{1}{dx} = \dfrac{n}{L} & \text{si } i = j = 0 \text{ ou } i = j = n\\[2mm]
-\dfrac{1}{dx} = -\dfrac{n}{L} & \text{si } |i-j| = 1\\[2mm]
0 & \text{sinon}
\end{cases}
$$

### Q16
#### Solution
Avec $\beta=-1$, l'identification des termes voisins de la diagonale donne $-C=-n/L$. Sur la diagonale intérieure, $C\alpha=2n/L$. On retrouve bien $C\alpha/2=n/L$ aux deux extrémités.

$$
\boxed{\begin{aligned}
C &= \frac{n}{L},\\
\alpha &= 2.
\end{aligned}}
$$

Par exemple, pour $n=4$, la matrice complète est d'ordre 5.

$$
M = \frac{n}{L}
\begin{pmatrix}
1 & -1 & 0 & 0 & 0\\
-1 & 2 & -1 & 0 & 0\\
0 & -1 & 2 & -1 & 0\\
0 & 0 & -1 & 2 & -1\\
0 & 0 & 0 & -1 & 1
\end{pmatrix}
$$

### Q17
#### Solution
La matrice $M$ de (8) est d'ordre $n+1$ et la somme des coefficients de chaque ligne est nulle. Elle est donc singulière. L'encastrement impose $u_0=0$, et $\Phi_0$ n'est pas une fonction test admissible puisque $\Phi_0(0)=1$. On écarte la ligne d'indice 0 et la colonne du déplacement imposé.

Pour $I=\{1,\ldots,n\}$, on note $U_I=(u_1,\ldots,u_n)^T$ et $e_n$ le dernier vecteur de la base canonique de $\mathbb{R}^n$. Le système (9) s'écrit $A U_I=B$ avec

$$
\boxed{\begin{aligned}
A &= ES\,M_{I,I},\\
B &= P_I + F_x e_n.
\end{aligned}}
$$

On suppose que `P` est un tableau à une dimension de longueur $n+1$.

```python
A = E * S * M[1:, 1:]
e = zeros(n)
e[n - 1] = 1.
B = P[1:] + Fx * e
```

La matrice réduite est inversible. En effet, en posant $v_0=0$, on obtient par développement de la forme tridiagonale

$$
v^T A v = \frac{ESn}{L}\sum_{k=1}^n (v_k-v_{k-1})^2.
$$

Si $Av=0$, toutes ces différences sont nulles et $v=0$.

### Q18
#### Solution
Après correction de la ligne 3, les lignes 2 à 9 construisent le **système augmenté** Syst = [R | Y] : une liste de nb lignes, chaque ligne étant la liste des nb coefficients de la ligne k de R suivie de Y[k] (longueur nb+1). Les opérations de lignes suivantes (`echanger_lignes`, `combinaison`) agissent alors simultanément sur la matrice et sur le second membre.

**Correction de la ligne 3.** Il faut écrire `nb = len(R)`. Avec `R = A`, on a `len(R) = n`, tandis que `len(M) = n + 1`. La ligne imprimée dans le sujet ferait sortir des limites de `R` dès la première ligne du système.

### Q19
#### Solution
**Structure de `Syst`**. Le tableau contient `nb` listes de `nb + 1` flottants. À l'initialisation, `Syst[i][j] = R[i,j]` pour `j < nb` et `Syst[i][nb] = Y[i]`. Aux appels suivants de `pivot`, les lignes de `Syst` ont subi les échanges et les transvections des étapes précédentes.

**Intérêt du pivot partiel.** Pour un système inversible, la colonne courante possède encore au moins un coefficient non nul à partir de la ligne du pivot. Choisir celui de plus grande valeur absolue évite un pivot nul et assure $|\mu|\leq 1$ pour chaque élimination sous ce pivot. Cela limite l'amplification des erreurs d'arrondi lors des transvections, sans garantir à lui seul la stabilité du calcul entier.

```python
def pivot(Syst, k):
    nb = len(Syst)
    jmax = k
    for j in range(k + 1, nb):
        if abs(Syst[j][k]) > abs(Syst[jmax][k]):
            jmax = j
    return jmax
```

### Q20
#### Solution
La transvection Ligne k ← Ligne k + mu × Ligne i doit annuler le coefficient (k, i) : $\mu = -Syst[k][i] / Syst[i][i]$.

```python
# Ligne 16 de resolution, avant l’appel à combinaison.
mu = -Syst[k][i] / Syst[i][i]

def combinaison(Syst, k, i, mu):
    for j in range(len(Syst[k])):
        Syst[k][j] = Syst[k][j] + mu * Syst[i][j]
```

### Q21
#### Solution
Remontée (substitution arrière) sur le système triangulaire supérieur :

```python
# Retrancher les contributions des inconnues déjà calculées.
for i in range(nb - 1, -1, -1):
    s = Syst[i][nb]
    for k in range(i + 1, nb):
        s = s - Syst[i][k] * X[k]
    X[i] = s / Syst[i][i]
```

### Q22
#### Solution
```python
U = [0.] + resolution(A, B)  # Rétablir le déplacement imposé en O.

def uEF(x):
    u = 0.
    for k in range(len(U)):
        u = u + U[k] * phi(k, x)
    return u
```
Avec la ligne 3 corrigée en Q18, `resolution` renvoie la liste des $n$ déplacements libres. En plaçant $u_0=0$ en tête, on associe `U[k]` au nœud $k$ dans la somme $u(x)=\sum_{k=0}^{n}u_k\Phi_k(x)$ de (5).

## Partie IV — Analyse et comparaison des résultats

### Q23
#### Solution
La figure 12 donne un déplacement résultant maximal de **0,129 mm pour le scénario 1** (points 1, 2 et 5) contre **0,166 mm pour le scénario 2** (points 3, 4 et 5). Si les deux posages sont sans collision, le **scénario 1** semble donc préférable en prenant ce maximum comme indicateur de l'écart à rattraper.

La carte URES donne une norme de déplacement. Elle ne fournit pas les distances algébriques entre pièces et ne permet donc pas de conclure à une collision dans l'un ou l'autre scénario.

### Q24
#### Solution
En prenant le maillage le plus fin (83 336 nœuds, déplacement maximal 12,154 mm) comme référence :

$$13{,}120 - 12{,}154 = 0{,}966\ \text{mm} < 1\ \text{mm} \quad (4\,957\ \text{nœuds},\ 2\,266\ \text{triangles})$$

$$12{,}664 - 12{,}154 = 0{,}510\ \text{mm} \quad (16\,163\ \text{nœuds})$$

La figure 13 montre un saut d'environ 0,7 mm à plus de 12 mm vers **5 000 nœuds**. Au-delà, le déplacement varie de moins de 1 mm. La courbe croît légèrement avec le raffinement, tandis que les valeurs du tableau 1 décroissent. On retient le seuil lu sur la courbe et les écarts calculés à partir du tableau.

Le maillage le plus grossier du tableau est déjà à moins de 1 mm de la référence. Il compte **4 957 nœuds, soit 2 266 triangles**. Il faut donc de l'ordre de **quelques milliers d'éléments triangulaires**. Cet écart au maillage fin estime la précision sans donner l'erreur exacte.

### Q25
#### Solution
Le seuil de « 5 000 éléments » se lit en **nombre de nœuds** sur l'axe de la figure 13. La figure 11 montre une grande baie vitrée bordée d'un **cadre très étroit**. Le chargement s'applique notamment sur ce cadre, le long du pourtour de la portière.

Si la taille des triangles dépasse la largeur du cadre, le maillage risque de mal représenter cette bande de matière et sa flexion. Dès que des éléments suffisamment petits décrivent le cadre et sa liaison avec le panneau, sa déformation peut contribuer au déplacement maximal. Cela peut expliquer le saut observé, dont la position précise est empirique.

## Bilan

- **Partie I (posage)** : stockage d'un profil par une liste d'altitudes ; retournement (ordre et signe inversés) ; droite passant par deux points ; distances algébriques mesurées par rapport à la droite de posage ; posage optimal = min des distances positif ou nul et max minimal ; recherche par balayage exhaustif des paires, complexité $\Theta(N^3)$ en comparaisons.
- **Partie II (maillage de Delaunay)** : insertion d'un nœud dans son triangle (trois nouveaux triangles), puis basculement récursif des arêtes pour lesquelles le nœud est strictement à l'intérieur du disque circonscrit au triangle voisin ; arrêt sur les arêtes de bord (`edge` → `None`) ; test d'appartenance par signes des produits vectoriels (`cross`) ; le flip échange l'arête commune contre la diagonale joignant les deux sommets opposés.
- **Partie III (éléments finis 1D)** : poutre en traction, solution analytique $u_{th}(x) = -\frac{p_0}{2ES}x^2 + \frac{F_x + Lp_0}{ES}x$ ; fonctions de forme chapeau. La matrice tridiagonale $M$ a pour paramètres $C=n/L$, $\alpha=2$ et $\beta=-1$. L'encastrement impose $u_0=0$. On résout le système réduit par élimination de Gauss avec pivot partiel, puis remontée.
- **Partie IV (analyse)**. Le scénario 1 minimise le déplacement maximal sous réserve de l'absence de collision. L'écart au maillage fin passe sous 1 mm vers 5 000 nœuds (2 266 triangles dans le tableau 1). La finesse du cadre de la vitre peut expliquer ce seuil.

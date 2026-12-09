# CCINP PSI — Informatique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique filière PSI du concours CCINP, session 2022 (épreuve mutualisée avec E3A-Polytech, code PSI5IN, durée 3 heures, calculatrices interdites). Le sujet est à traiter en **Python** (numpy et matplotlib.pyplot supposés déjà importés ; seules les méthodes de liste `append` et `remove` sont acceptées, `min` et `max` sont proscrits). Il comporte **quatre parties et 25 questions** sur l'assemblage et la déformation de pièces automobiles par la méthode des éléments finis :

- **Partie I — Posage des pièces** (Q1 à Q6) : deux pièces discrétisées en 2D (listes d'altitudes), retournement de la pièce supérieure, droite passant par les deux points de contact, distances algébriques et posage optimal ;
- **Partie II — Maillage de la surface** (Q7 à Q12) : triangulation de Delaunay par insertion de nœuds et basculements d'arêtes (flips), test d'appartenance d'un point à un triangle par produits vectoriels ;
- **Partie III — Détermination de la matrice de rigidité d'une pièce** (Q13 à Q22) : poutre en traction 1D, solution analytique, fonctions de forme, matrice M tridiagonale, système linéaire résolu par pivot de Gauss partiel ;
- **Partie IV — Analyse et comparaison des résultats** (Q23 à Q25) : choix du posage d'une portière de véhicule, influence de la finesse du maillage (tableau de convergence).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (profils des pièces, schémas de triangulation, portière) sont des images sans texte. Pour les questions qui s'y appuient (Q1, Q3, Q7, Q23), la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée dans la revue.

## Partie I — Posage des pièces

### Q1
#### Solution
Comme pour la pièce 1 (exemple de l'énoncé : P1 = [2., 3., 2., 3.]), la pièce 2 est stockée dans une liste P2 de N flottants : à chaque indice k correspond l'abscisse $x_k = k\Delta x$ et la valeur P2[k] est l'altitude $z_k$ du point, lue sur le profil de droite de la figure 2. La réponse est donc la liste des altitudes du profil de la pièce 2, rangées par indices croissants :

$$P2 = [z_0,\ z_1,\ \dots,\ z_{N-1}]$$

(les valeurs numériques se lisent directement sur la figure 2, image non OCRisée dans la source textuelle ; la forme attendue est une liste de flottants de même longueur que P1).

### Q2
#### Solution
```python
def retourne(Ls):
    n = len(Ls)
    Lr = []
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

D'après la légende de la figure 3 : le posage aux points 1 et 3 (schéma de gauche) ne génère **pas** de collision ; le posage aux points 1 et 2 (schéma de droite) génère une **collision au point 3**. (Les profils des deux pièces sont des images non OCRisées ; la méthode et ces conclusions sont déductibles du texte de la légende.)

### Q4
#### Solution
La droite $z = ax + b$ passe par $(n\Delta x, Ls[n])$ et $(p\Delta x, Ls[p])$ :

$$a = \frac{Ls[n] - Ls[p]}{(n-p)\,\Delta x}, \qquad b = Ls[n] - \frac{n\,(Ls[n] - Ls[p])}{n-p}$$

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
    dmax = None
    dmin = None
    for k in range(N):
        xk = k * Delta_x
        h1 = Ls1[k] - (a1 * xk + b1)
        h2 = Ls2[k] - (a2 * xk + b2)
        d = h2 - h1
        if dmax is None or d > dmax:
            dmax = d
        if dmin is None or d < dmin:
            dmin = d
    return [dmax, dmin]
```
`min` et `max` étant proscrits, les extremums sont cherchés par comparaisons explicites. La pièce 2 (retournée) étant au-dessus de la pièce 1, $d_k > 0$ signifie un écart entre les pièces (pas de collision) ; aux points de contact, $d_n = d_p = 0$. La fonction renvoie `[dmax, dmin]`.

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
            if dmin >= 0:
                if best_dmax is None or dmax < best_dmax:
                    best_dmax = dmax
                    bn = n
                    bp = p
    return [bn * Delta_x, bp * Delta_x]
```
On balaie toutes les paires (n, p) de points de contact ; on écarte celles qui collisionnent ($d_{min} < 0$) et l'on garde, parmi celles sans collision, celle dont la distance maximale est la plus petite. La fonction renvoie les **abscisses** des deux points de contact du posage optimal (les indices retenus sont n et p).

Complexité : $\binom{N}{2} = \frac{N(N-1)}{2}$ paires essayées, et chaque appel à `posage` coûte O(N) comparaisons, soit au total :

$$\Theta(N^3)\ \text{comparaisons}$$

## Partie II — Maillage de la surface

### Q7
#### Solution
Maillage initial : `T = [[0,1,2],[2,3,0]]`, le nœud P4 étant strictement à l'intérieur du triangle [0,1,2].

- **Insertion de P4** (addT) : suppression de [0,1,2], ajout des trois triangles [4,0,1], [4,1,2], [4,2,0] ;
- **Vérification de Delaunay** : l'arête P0P2, commune à [4,2,0] et au triangle voisin [2,3,0], ne convient pas car P4 appartient au cercle circonscrit de [2,3,0] (c'est l'exemple explicitement décrit dans l'énoncé pour la figure 7) : on bascule l'arête P0P2 en P3P4, ce qui produit les triangles [0,3,4] et [2,3,4].

Triangulation finale (à l'ordre des indices près) : `T = [[0,1,4],[1,2,4],[0,3,4],[2,3,4]]`.

Les schémas du DR représentent la succession : deux triangles initiaux → trois triangles autour de P4 après insertion → basculement de l'arête P0P2 en P3P4 → quatre triangles finaux.

### Q8
#### Solution
```python
def addT(indN, indT):
    T1 = T[indT]
    T.append([indN, T1[0], T1[1]])
    T.append([indN, T1[1], T1[2]])
    T.append([indN, T1[2], T1[0]])
    T.remove(T1)
```

### Q9
#### Solution
C'est la **proposition 2**. La proposition 1 ajoute `Ls[k]` une fois par indice j dans la branche `else` : `Lflip` contient alors des doublons et peut contenir des sommets de l'arête commune. La proposition 3 compare les sommets deux à deux **par position** (`T2[k] == T1[k]`), ce qui est faux car l'ordre des indices dans un triangle est quelconque. La proposition 2 repère l'arête commune par test d'appartenance (`T2[k] in T1`) et les deux sommets restants par complément, ce qui donne exactement `Ledge` = arête commune et `Lflip` = [nœud inséré, nœud opposé].

### Q10
#### Solution
```python
def insideT(indN, T1):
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
M appartient strictement au triangle ABC si et seulement si les trois produits vectoriels ont le même signe (les nœuds ne sont jamais situés sur une arête, d'après l'énoncé).

### Q11
#### Solution
**Intérêt de la ligne 3** : `edge(indN, indT)` renvoie `None` lorsque l'arête opposée au nœud inséré est une arête de bord du maillage (aucun triangle voisin) ; il n'y a alors rien à vérifier ni à basculer, ce qui évite une erreur d'indice et arrête la récursion sur l'enveloppe convexe.

```python
def checkedge(indN, indT):
    indA = edge(indN, indT)
    if indA != None:
        C, R = cercle(T[indA])
        if insideC(C, R, noeud[indN]):
            flip(indT, indA)
            checkedge(indN, indT)
            checkedge(indN, indA)
```

### Q12
#### Solution
```python
def delaunay(noeud):
    global T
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
Après `addT`, les trois derniers triangles de T sont les trois triangles issus de l'insertion du nœud k ; on leur applique `checkedge` (les basculements préservent le fait que ces triangles contiennent k).

## Partie III — Détermination de la matrice de rigidité d'une pièce

### Q13
#### Solution
```python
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
\dfrac{x - x_{k-1}}{dx} & \text{si } x \in [x_{k-1}, x_k]\\[2mm]
\dfrac{x_{k+1} - x}{dx} & \text{si } x \in [x_k, x_{k+1}]\\[2mm]
0 & \text{sinon}
\end{cases}
$$

```python
def phi(k, x):
    dx = L / n
    xk = k * dx
    if x < xk - dx or x > xk + dx:
        return 0.
    if x <= xk:
        return (x - (xk - dx)) / dx
    return (xk + dx - x) / dx
```

### Q15
#### Solution
Sur chaque intervalle $[x_m, x_{m+1}]$ de longueur $dx = L/n$, seules $\Phi_m$ et $\Phi_{m+1}$ sont non nulles, avec $\frac{d\Phi_m}{dx} = +\frac{1}{dx}$ et $\frac{d\Phi_{m+1}}{dx} = -\frac{1}{dx}$. Les produits de dérivées sont donc nuls sauf si $|i-j| \le 1$, et :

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
La matrice M s'écrit $M = C$ fois la matrice tridiagonale affichée. Avec $\beta = -1$ : $C\beta = -n/L$ donne $C = n/L$, puis $C\alpha = 2n/L$ donne $\alpha = 2$ (les coins valent bien $C\alpha/2 = n/L$) :

$$\boxed{C = \frac{n}{L}, \qquad \alpha = 2}$$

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
D'après (8) puis (9) : $A = ES\,M$ et $B = P + F_x\,e_n$, où $e_n = (0,\dots,0,1)^T$ est le dernier vecteur de la base canonique (l'effort $F_x$ est appliqué au nœud d'extrémité A) :

$$\boxed{A = E\,S\,M, \qquad B = P + F_x\,e_n}$$

```python
A = E * S * M
e = zeros(len(P))
e[len(P) - 1] = 1.
B = P + Fx * e
```

### Q18
#### Solution
Les lignes 2 à 9 construisent le **système augmenté** Syst = [R | Y] : une liste de nb lignes, chaque ligne étant la liste des nb coefficients de la ligne k de R suivie de Y[k] (longueur nb+1). Les opérations de lignes suivantes (`echanger_lignes`, `combinaison`) agissent alors simultanément sur la matrice et sur le second membre. (`nb = len(M)` utilise la matrice globale M ; R étant de dimension n×n, cela vaut bien len(R).)

### Q19
#### Solution
**Structure de Syst** : liste de nb listes de nb+1 flottants, avec Syst[i][j] = R[i,j] pour j < nb et Syst[i][nb] = Y[i]. **Intérêt du plus grand pivot en valeur absolue** (pivot partiel) : on divise toujours par le plus grand pivot disponible dans la colonne, ce qui minimise l'amplification des erreurs d'arrondi et évite les divisions par zéro — c'est la stabilité numérique de l'élimination de Gauss.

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
mu = -Syst[k][i] / Syst[i][i]

def combinaison(Syst, k, i, mu):
    for j in range(len(Syst[k])):
        Syst[k][j] = Syst[k][j] + mu * Syst[i][j]
```

### Q21
#### Solution
Remontée (substitution arrière) sur le système triangulaire supérieur :

```python
for i in range(nb - 1, -1, -1):
    s = Syst[i][nb]
    for k in range(i + 1, nb):
        s = s - Syst[i][k] * X[k]
    X[i] = s / Syst[i][i]
```

### Q22
#### Solution
```python
U = resolution(A, B)

def uEF(x):
    u = 0.
    for k in range(len(U)):
        u = u + U[k] * phi(k, x)
    return u
```
Le déplacement en tout point est $u(x) = \sum_k u_k \Phi_k(x)$ (équation (5)) ; l'encastrement en O impose $u_0 = 0$ (si U contient les inconnues $u_1,\dots,u_n$, on somme k de 1 à n avec U[k-1]).

## Partie IV — Analyse et comparaison des résultats

### Q23
#### Solution
C'est le **scénario 1** (pose de la portière sur les points 1, 2 et 5 — charnière haute et gâche — avant de déformer pour amener la charnière basse 3, 4) qui respecte les règles du posage optimal : les distances algébriques entre points en vis-à-vis restent positives (pas de collision) et la distance maximale à rattraper par déformation est la plus petite. Dans le scénario 2 (pose en 3, 4, 5 puis déformation pour la charnière haute 1, 2), la déformation nécessaire est plus importante et conduit à une interpénétration (distance algébrique négative) au niveau de la charnière haute. (La figure 12 est une image non OCRisée ; la conclusion s'appuie sur les deux critères du posage optimal définis en partie I.)

### Q24
#### Solution
En prenant le maillage le plus fin (83 336 nœuds, déplacement maximal 12,154 mm) comme référence :

$$13{,}120 - 12{,}154 = 0{,}966\ \text{mm} < 1\ \text{mm} \quad (4\,957\ \text{nœuds},\ 2\,266\ \text{triangles})$$

$$12{,}664 - 12{,}154 = 0{,}510\ \text{mm} \quad (16\,163\ \text{nœuds})$$

Dès 4 957 nœuds la précision est donc inférieure à 1 mm : le nombre minimal est de l'ordre de **5 000 nœuds, soit environ 2 500 éléments (triangles)**, c'est-à-dire de l'ordre de $10^3$ éléments. La figure 13 confirme la convergence par paliers au-delà d'environ 5 000 nœuds.

### Q25
#### Solution
La portière n'est pas une surface pleine : sa géométrie spécifique comporte un grand évidement (la baie de vitre) ainsi que cinq points de liaison (charnières 1–4, gâche 5). Tant que le maillage comporte moins d'environ 5 000 éléments, les triangles sont trop grands pour épouser correctement le contour de l'évidement et les zones de liaison : l'erreur est alors d'origine géométrique et dépasse 1 mm. Au-delà de ce seuil, le contour est correctement maillé et l'erreur, d'origine numérique, décroît avec le raffinement (convergence observée sur la figure 13). Le seuil d'environ 5 000 éléments correspond donc au maillage correct du contour de la baie vitrée.

## Bilan

- **Partie I (posage)** : stockage d'un profil par une liste d'altitudes ; retournement (ordre et signe inversés) ; droite passant par deux points ; distances algébriques mesurées par rapport à la droite de posage ; posage optimal = min des distances positif et max minimal ; recherche par balayage exhaustif des paires, complexité $\Theta(N^3)$ en comparaisons.
- **Partie II (maillage de Delaunay)** : insertion d'un nœud dans son triangle (trois nouveaux triangles), puis basculement récursif des arêtes dont le triangle voisin contient le nœud dans son cercle circonscrit ; arrêt sur les arêtes de bord (`edge` → `None`) ; test d'appartenance par signes des produits vectoriels (`cross`) ; le flip échange l'arête commune contre la diagonale joignant les deux sommets opposés.
- **Partie III (éléments finis 1D)** : poutre en traction, solution analytique $u_{th}(x) = -\frac{p_0}{2ES}x^2 + \frac{F_x + Lp_0}{ES}x$ ; fonctions de forme chapeau ; matrice M tridiagonale ($n/L$, $2n/L$, $-n/L$), soit $C = n/L$, $\alpha = 2$, $\beta = -1$ ; système $AU = B$ avec $A = ESM$ et $B = P + F_x e_n$ ; résolution par pivot de Gauss partiel (pivot de plus grande valeur absolue → stabilité numérique), transvection, remontée.
- **Partie IV (analyse)** : le posage retenu est celui qui évite toute collision et minimise l'écart maximal (scénario 1) ; la précision du calcul éléments finis est inférieure à 1 mm dès ≈ 5 000 nœuds (≈ 2 500 triangles), seuil imposé par la géométrie de la portière (évidement de la baie vitrée).
- **Limites** : questions appuyées sur des figures non OCRisées (Q1, Q3, Q7, Q23) traitées par la méthode et les éléments déductibles du texte ; limites détaillées dans la revue.

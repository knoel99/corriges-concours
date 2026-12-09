# CCINP PSI — Informatique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique filière PSI du concours CCINP, session 2022 (épreuve mutualisée avec E3A-Polytech, code PSI5IN, durée **3 heures**, calculatrices interdites). Le sujet est à traiter en **Python** : les modules numpy et matplotlib.pyplot sont supposés déjà importés, les fonctions autorisées sont rappelées en annexe, et deux contraintes fortes pèsent sur tout le sujet — seules les méthodes de liste `append` et `remove` sont acceptées, et les fonctions `min` / `max` sont **proscrites** (les extremums se cherchent donc par comparaisons explicites). Les programmes doivent être commentés, pas seulement écrits.

**Découpage et notions mobilisées** — quatre parties, **25 questions**, autour de l'assemblage et de la déformation de pièces automobiles par la méthode des éléments finis :

- **Partie I — Posage des pièces (Q1–Q6)** : algorithmique sur les listes (retournement), géométrie analytique 2D (droite passant par deux points), distances algébriques relatives à une droite de posage, définition et recherche du posage optimal, complexité d'un balayage exhaustif ;
- **Partie II — Maillage de la surface (Q7–Q12)** : triangulation de Delaunay, insertion d'un nœud, basculement d'arêtes (flip), cercle circonscrit, test d'appartenance d'un point à un triangle par produits vectoriels (`cross`), récursivité ;
- **Partie III — Matrice de rigidité (Q13–Q22)** : éléments finis 1D sur une poutre en traction — solution analytique, fonctions de forme chapeau, assemblage de la matrice tridiagonale M, système linéaire $AU = B$, résolution par **pivot de Gauss partiel** (pivot, transvection, remontée) ;
- **Partie IV — Analyse (Q23–Q25)** : choix raisonné du posage d'une portière de véhicule, étude de convergence du maillage (tableau 1, figure 13).

**Difficulté et gestion du temps** : 3 h pour 25 questions, soit environ 7 minutes par question — il faut avancer sans se bloquer. Les questions de cours presque immédiates (Q2, Q4, Q8, Q10, Q13, Q14, Q19, Q20, Q21) rapportent vite des points et donnent la structure réutilisée ensuite. Les questions plus délicates sont Q6 (complexité), Q9 (choix de la bonne proposition), Q11–Q12 (récursivité de Delaunay), Q15–Q16 (calcul des intégrales de dérivées de fonctions de forme), Q25 (justification géométrique). **Questions abordables à ne pas manquer** : Q2, Q4, Q8, Q13, Q14, Q19, Q20, Q21, Q24.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (profils des pièces des figures 2 et 3, schémas de la figure 7, portière des figures 11 et 12) sont des images sans texte. Pour les questions qui s'y appuient (Q1, Q3, Q7, Q23), la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée dans la revue.

## Partie I — Posage des pièces

Cette partie met en place le vocabulaire du posage : une pièce discrétisée est une **liste d'altitudes** indexée par l'abscisse, et un posage sur deux points se caractérise par la **droite passant par les deux points de contact**, rendue coïncidente pour les deux pièces. **Rappel de cours** : pour une liste Python, seules `append` (ajout en fin) et `remove` (suppression de la première occurrence) sont autorisées ici ; `len`, `range`, les indices et la construction de nouvelles listes restent libres. La droite passant par $(n\Delta x, z_n)$ et $(p\Delta x, z_p)$ a pour équation $z = ax + b$ avec $a = \frac{z_n - z_p}{(n-p)\Delta x}$ et $b = z_n - \frac{n(z_n - z_p)}{n-p}$.

### Q1
> [!INDICATION]
> Relire la définition donnée pour la pièce 1 : à chaque indice k correspond l'abscisse $x_k = k\Delta x$, et la valeur P[k] est l'altitude $z_k$ du point.

> [!INDICATION]
> Lire les altitudes du profil de droite de la figure 2 et construire la liste dans l'ordre des indices croissants, comme P1 = [2., 3., 2., 3.] pour la pièce de gauche.

#### Solution
La pièce 2 est stockée exactement comme la pièce 1 : une liste P2 de N flottants telle que, pour chaque indice k, $x_k = k\Delta x$ et $z_k = P2[k]$ est l'altitude du point lue sur le profil de droite de la figure 2 :

$$P2 = [z_0,\ z_1,\ \dots,\ z_{N-1}]$$

(les valeurs numériques se lisent directement sur la figure 2, image non OCRisée dans la source textuelle ; la forme attendue est une liste de flottants de même longueur que P1).

### Q2
> [!INDICATION]
> Il faut renvoyer une **nouvelle** liste (ne pas modifier Ls) ; seules `append` et `remove` agissent sur les listes.

> [!INDICATION]
> Parcourir les indices de `len(Ls)-1` down to 0 et ajouter l'opposé de chaque élément.

#### Solution
```python
def retourne(Ls):
    n = len(Ls)
    Lr = []
    for k in range(n - 1, -1, -1):
        Lr.append(-Ls[k])
    return Lr
```
Vérification : `retourne([1., 2., 3.])` renvoie `[-3., -2., -1.]` — ordre inversé et signe inversé. Complexité O(n).

> [!PIEGE]
> Ne pas écrire `Ls.reverse()` ni modifier Ls en place : l'énoncé demande une nouvelle liste, et `reverse` n'est pas dans les méthodes autorisées.

### Q3
> [!INDICATION]
> Un posage sur deux points se construit en rendant **coïncidentes** les droites passant par les points de contact de chaque pièce (la pièce 2 ayant été retournée).

> [!INDICATION]
> En chaque abscisse, comparer l'altitude de chaque point à sa propre droite de posage ; la différence des deux altitudes est la distance algébrique entre points en vis-à-vis. Y a-t-il collision si l'une de ces distances est négative ?

#### Solution
Méthode : (1) retourner la pièce 2 (`retourne`) ; (2) calculer la droite de chaque pièce passant par ses points n et p (`droite`, Q4) ; (3) en posage les deux droites coïncident, donc pour chaque abscisse $x_k = k\Delta x$ la distance algébrique entre les points en vis-à-vis est :

$$d_k = \bigl(z_k^{(2)} - (a_2 x_k + b_2)\bigr) - \bigl(z_k^{(1)} - (a_1 x_k + b_1)\bigr)$$

(4) il y a collision dès que $\min_k d_k < 0$ ; aux points de contact $d_n = d_p = 0$.

D'après la légende de la figure 3 : le posage aux points 1 et 3 (schéma de gauche) ne génère **pas** de collision ; le posage aux points 1 et 2 (schéma de droite) génère une **collision au point 3**. (Profils des pièces en images non OCRisées ; méthode et conclusions déductibles du texte.)

> [!METHODE]
> Pour représenter un posage sur le DR : tracer la pièce 2 retournée, positionnée de sorte que sa droite de contact coïncide avec celle de la pièce 1, puis repérer les points où la pièce 2 passerait « sous » la pièce 1 (distance négative = collision).

### Q4
> [!INDICATION]
> Écrire que la droite $z = ax + b$ passe par les deux points $(n\Delta x, Ls[n])$ et $(p\Delta x, Ls[p])$, puis isoler a et b.

#### Solution
Le système $\{a\,n\Delta x + b = Ls[n];\ a\,p\Delta x + b = Ls[p]\}$ donne :

$$a = \frac{Ls[n] - Ls[p]}{(n-p)\,\Delta x}, \qquad b = Ls[n] - \frac{n\,(Ls[n] - Ls[p])}{n-p}$$

```python
def droite(Ls, n, p):
    a = (Ls[n] - Ls[p]) / ((n - p) * Delta_x)
    b = Ls[n] - n * (Ls[n] - Ls[p]) / (n - p)
    return [a, b]
```
`Delta_x` est globale, donc non passée en argument.

### Q5
> [!INDICATION]
> Appeler `droite` pour chaque pièce ; pour chaque indice k, calculer l'altitude du point par rapport à sa droite : $h_i(k) = Ls_i[k] - (a_i k\Delta x + b_i)$. La distance entre points en vis-à-vis est $h_2(k) - h_1(k)$ (pièce 2 au-dessus).

> [!INDICATION]
> `min` et `max` sont proscrits : initialiser dmax et dmin, puis les mettre à jour par comparaisons dans la boucle. Renvoyer `[dmax, dmin]`.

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
Aux points de contact, $d_n = d_p = 0$ ; une distance positive signifie un écart entre les pièces (pas de collision).

> [!PIEGE]
> Le signe de d dépend de l'ordre des pièces : la pièce 2 (retournée) est au-dessus, donc d = h2 − h1. Une collision correspond à d < 0, pas à d > 0.

### Q6
> [!INDICATION]
> Balayer toutes les paires (n, p) avec n < p ; appeler `posage` pour chacune ; écarter les posages avec collision (dmin < 0) ; garder celui qui minimise dmax.

> [!INDICATION]
> Pour la complexité : compter le nombre de paires et multiplier par le coût O(N) d'un appel à posage (boucle sur les N points).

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
La fonction renvoie les **abscisses** des deux points de contact du posage optimal (les indices retenus sont n et p ; l'énoncé exclut le cas d'ex aequo).

Complexité : $\binom{N}{2} = \frac{N(N-1)}{2}$ paires, chaque posage coûtant O(N) comparaisons :

$$\Theta(N^3)\ \text{comparaisons au total}$$

> [!METHODE]
> Dès qu'une question demande la complexité « en nombre de comparaisons », compter les boucles emboîtées : ici une paire (n,p) par double boucle, et une boucle sur les N points dans posage.

#### Compléments de cours — Partie I (listes et posage)

**Manipulation de listes sous contrainte.** Avec seulement `append` et `remove`, toute construction de liste se fait par ajouts successifs ; `remove(x)` supprime la **première occurrence** de x (utile ici car les triangles sont uniques). `min`/`max` proscrits → extremum par comparaisons dans une boucle, en initialisant avec le premier élément (ou None).

**Posage de deux profils 2D.** L'état « posé sur les points n et p » se représente géométriquement par la coïncidence des deux droites de contact. Une fois les droites coïncidentes, la distance algébrique entre points en vis-à-vis se lit comme différence d'altitudes **relatives à la droite** — c'est cette quantité, invariante par le déplacement rigide qui superpose les droites, qui décide de la collision (négative) ou de l'écart (positive).

## Partie II — Maillage de la surface

Cette partie construit une **triangulation de Delaunay** par insertion successive de nœuds : à chaque nœud inséré dans un triangle, on crée trois triangles, puis on restaure la propriété de Delaunay (le cercle circonscrit de chaque triangle ne contient aucun autre nœud) par des **basculements d'arêtes** (flip). **Rappel de cours** : le produit vectoriel de deux vecteurs du plan, `cross([x1,y1],[x2,y2]) = x1*y2 - x2*y1`, est un scalaire dont le signe oriente le tour ; un point M est à l'intérieur du triangle ABC si et seulement si M est du même côté de chaque arête que le troisième sommet, c'est-à-dire si les signes de AB∧AM et AB∧AC (puis BC∧BM et BC∧BA, puis CA∧CM et CA∧CB) coincident. Les tableaux `noeud` (N×2) et `T` (liste de listes de 3 indices) sont **globaux**.

### Q7
> [!INDICATION]
> P4 est à l'intérieur du triangle [0,1,2] de T = [[0,1,2],[2,3,0]] : quels sont les trois triangles créés par l'insertion de P4 ?

> [!INDICATION]
> Ensuite, pour chaque nouveau triangle, regarder le voisin de l'autre côté de l'arête opposée à P4 (ici P0P2, voisin [2,3,0]) : P4 est-il dans son cercle circonscrit ? Si oui, basculer l'arête commune.

#### Solution
- Insertion de P4 : suppression de [0,1,2], ajout de [4,0,1], [4,1,2], [4,2,0] ;
- l'arête P0P2, commune à [4,2,0] et à [2,3,0], est à basculer (P4 appartient au cercle circonscrit de [2,3,0], exemple décrit dans l'énoncé pour la figure 7) : P0P2 est remplacée par P3P4, d'où les triangles [0,3,4] et [2,3,4].

Triangulation finale (à l'ordre des indices près) : `T = [[0,1,4],[1,2,4],[0,3,4],[2,3,4]]`. Les schémas du DR montrent : les deux triangles initiaux, les trois triangles autour de P4, puis le flip de P0P2 en P3P4.

### Q8
> [!INDICATION]
> `T1 = T[indT]` ; construire trois triangles formés de indN et de chaque arête de T1 (trois `append`), puis supprimer T1 de T (`remove`).

#### Solution
```python
def addT(indN, indT):
    T1 = T[indT]
    T.append([indN, T1[0], T1[1]])
    T.append([indN, T1[1], T1[2]])
    T.append([indN, T1[2], T1[0]])
    T.remove(T1)
```
Les nouveaux triangles contiennent bien indN, donc `T.remove(T1)` ne risque pas de supprimer un nouveau triangle.

### Q9
> [!INDICATION]
> `Ledge` doit contenir les deux sommets **communs** aux deux triangles, `Lflip` les deux sommets restants. Comment repérer les sommets communs sans supposer l'ordre des indices dans T1 et T2 ?

> [!INDICATION]
> Tester l'appartenance (`in`) plutôt que l'égalité position par position ; et attention, une double boucle avec `else` ajoute plusieurs fois le même élément.

#### Solution
C'est la **proposition 2** : `T2[k] in T1` repère les sommets communs quel que soit leur position, et la boucle complémentaire ajoute les sommets de T1 absents de Ledge. La proposition 1 ajoute `Ls[k]` une fois par indice j dans le `else` (doublons, et `Lflip` peut contenir des sommets de l'arête) ; la proposition 3 compare `T2[k] == T1[k]` par position, ce qui est faux puisque l'ordre des indices est quelconque.

> [!PIEGE]
> L'ordre des indices dans un triangle est sans importance (énoncé) : tout test positionnel (proposition 3) est à bannir.

### Q10
> [!INDICATION]
> M est dans ABC ssi M est du même côté de chaque arête que le troisième sommet ; traduire « même côté » par le signe du produit vectoriel `cross` (2D → scalaire).

> [!INDICATION]
> Trois comparaisons de signes : AB∧AM vs AB∧AC, BC∧BM vs BC∧BA, CA∧CM vs CA∧CB ; le test est strict (les nœuds ne sont jamais sur une arête).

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
Le produit de deux scalaires de même signe est strictement positif.

### Q11
> [!INDICATION]
> Que renvoie `edge(indN, indT)` quand l'arête opposée au nœud inséré est une arête de bord du maillage ? Pourquoi faut-il alors s'arrêter ?

> [!INDICATION]
> Si le nœud inséré appartient au cercle circonscrit du triangle voisin, on bascule l'arête commune, puis on **re-vérifie récursivement** les deux triangles modifiés par le basculement.

#### Solution
**Intérêt de la ligne 3** : `edge(indN, indT)` renvoie `None` quand l'arête opposée à indN est sur le bord (pas de voisin) ; la condition évite alors une erreur d'indice et stoppe la récursion sur l'enveloppe convexe, où la condition de Delaunay est trivialement satisfaite.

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
Après le flip, les deux triangles modifiés contiennent tous deux indN, d'où les deux appels récursifs.

### Q12
> [!INDICATION]
> Initialiser T avec les 4 premiers nœuds ; pour chaque nœud k suivant, trouver le triangle qui le contient (`insideT`), y insérer k (`addT`), puis appliquer `checkedge` aux triangles créés.

> [!INDICATION]
> Après `addT`, quels sont les indices des trois nouveaux triangles dans T ?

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
`T` est globale (`global T`) ; après `addT` (trois append puis un remove de l'ancien triangle), les trois nouveaux triangles sont les trois derniers éléments de T.

> [!PIEGE]
> Ne pas oublier `global T` : la fonction modifie la liste globale T. Et ne pas parcourir T pendant qu'on la modifie : on repère d'abord le triangle contenant k, on insère, puis on vérifie.

#### Compléments de cours — Partie II (triangulation de Delaunay)

**Principe.** Une triangulation est de Delaunay si le cercle circonscrit de chaque triangle ne contient aucun autre nœud du maillage. Partant d'un petit maillage initial de Delaunay (ici deux triangles couvrant tous les nœuds), on insère chaque nœud dans le triangle qui le contient (trois nouveaux triangles), puis on restaure Delaunay localement par des flips : si le nœud inséré appartient au cercle circonscrit du triangle voisin de l'autre côté d'une arête, on remplace cette arête par la diagonale joignant les deux sommets opposés.

**Le flip comme échange de diagonale.** Dans le quadrilatère formé par deux triangles adjacents, le flip échange l'arête commune contre l'autre diagonale ; les deux nouveaux triangles sont `Lflip + [Ledge[0]]` et `Lflip + [Ledge[1]]`. C'est exactement ce que réalise la proposition 2 de Q9.

**Test d'appartenance par produits vectoriels.** `cross(u, v) = u_x v_y - u_y v_x` (scalaire en 2D) ; M est strictement dans ABC ssi les trois paires de produits vectoriels ont des signes cohérents. C'est un test d'orientation, robuste et vectorisable sous numpy.

## Partie III — Détermination de la matrice de rigidité d'une pièce

Cette partie passe à la méthode des éléments finis en 1D sur une **poutre en traction** : encastrée en O, longueur L, section S, module d'Young E, soumise à un effort $F_x$ en A et à une densité linéique $p_0$. **Rappel de cours** : la RDM donne $ES\frac{d^2u}{dx^2} = -p(x)$ avec $u(0) = 0$ et $N(L) = ES\frac{du}{dx}(L) = F_x$, d'où la solution analytique $u_{th}(x) = -\frac{p_0}{2ES}x^2 + \frac{F_x + Lp_0}{ES}x$. La forme faible, obtenue en multipliant par une fonction test Φ nulle en 0 et en intégrant par parties, est $ES\int_0^L \frac{du}{dx}\frac{d\Phi}{dx}dx = \int_0^L p\Phi\,dx + N(L)\Phi(L)$. On cherche u comme combinaison linéaire des **fonctions de forme chapeau** $\Phi_k$ (affines par morceaux, $\Phi_k(x_k) = 1$, nulles ailleurs sauf sur les deux intervalles voisins).

### Q13
> [!INDICATION]
> `linspace(0, L, n)` crée n points équirépartis de 0 à L **inclus** ; évaluer uth(x) terme à terme (numpy vectorise les opérations sur x).

#### Solution
```python
x = linspace(0, L, n)
uth = -p0 * x**2 / (2 * E * S) + (Fx + L * p0) * x / (E * S)
plot(x, uth)
```

### Q14
> [!INDICATION]
> $\Phi_k$ vaut 1 en $x_k = k\,dx$ (avec $dx = L/n$), 0 en dehors de $[x_{k-1}, x_{k+1}]$, et est affine sur chaque moitié du support.

> [!INDICATION]
> À gauche de $x_k$ la pente est $+1/dx$, à droite $-1/dx$ ; écrire les deux branches, puis le cas « hors support ».

#### Solution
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

> [!PIEGE]
> Les bords k = 0 et k = n n'ont qu'un seul côté : la condition « hors support » gère cela automatiquement (pour k = 0, x < −dx est impossible ; pour k = n, x > L renvoie 0).

### Q15
> [!INDICATION]
> Sur un intervalle $[x_m, x_{m+1}]$, quelles fonctions de forme sont non nulles, et quelles sont leurs dérivées (constantes) ?

> [!INDICATION]
> Les dérivées valent ±1/dx ; distinguer le cas i = j intérieur (deux intervalles adjacents), i = j = 0 ou n (un seul intervalle), |i−j| = 1 (un intervalle commun, produit négatif), et le reste (produit nul).

#### Solution
Sur $[x_m, x_{m+1}]$ : $\frac{d\Phi_m}{dx} = +\frac{1}{dx}$ et $\frac{d\Phi_{m+1}}{dx} = -\frac{1}{dx}$, toutes les autres dérivées sont nulles. Donc :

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
> [!INDICATION]
> Identifier terme à terme : $C\beta = -n/L$ (les termes sur/sous-diagonaux) et $C\alpha = 2n/L$ (la diagonale intérieure), avec $\beta = -1$. Vérifier ensuite les coins $C\alpha/2$.

#### Solution
$C\beta = -n/L$ avec $\beta = -1$ donne $C = n/L$ ; $C\alpha = 2n/L$ donne alors $\alpha = 2$ ; les coins valent bien $C\alpha/2 = n/L$ :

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
> [!INDICATION]
> L'équation (8) se met directement sous la forme (9) $AU = B$ : que valent A et B ? Le vecteur $(0,\dots,0,1)$ traduit l'effort $F_x$ appliqué au dernier nœud (extrémité A).

#### Solution
$$\boxed{A = E\,S\,M, \qquad B = P + F_x\,e_n}$$

avec $e_n = (0,\dots,0,1)^T$. Instructions :

```python
A = E * S * M
e = zeros(len(P))
e[len(P) - 1] = 1.
B = P + Fx * e
```

### Q18
> [!INDICATION]
> À quoi sert de coller Y[k] à la suite de la ligne k de R ? Penser aux opérations de lignes utilisées ensuite (échange, combinaison).

#### Solution
Les lignes 2 à 9 construisent le **système augmenté** Syst = [R | Y] : une liste de nb lignes de nb+1 flottants, Syst[k] = [R[k,0], …, R[k,nb−1], Y[k]]. Ainsi `echanger_lignes` et `combinaison` modifient en une seule opération la ligne de la matrice **et** le second membre associé — c'est l'élimination de Gauss sur la matrice augmentée. (`nb = len(M)` : M est la matrice globale de dimension n, et R est n×n.)

### Q19
> [!INDICATION]
> Syst[i] est une liste de nb+1 flottants : nb coefficients puis le second membre. Pourquoi choisir comme pivot le plus grand élément en valeur absolue de la colonne ?

> [!INDICATION]
> Écrire la fonction : indice j ≥ k qui maximise |Syst[j][k]|, comparaisons avec `abs` (min/max proscrits).

#### Solution
**Structure** : liste de nb listes de nb+1 flottants, Syst[i][j] = R[i,j] pour j < nb, Syst[i][nb] = Y[i]. **Intérêt du pivot partiel** : diviser par le plus grand pivot disponible minimise l'amplification des erreurs d'arrondi à chaque transvection et évite les divisions par zéro — c'est la stabilité numérique de la méthode de Gauss.

```python
def pivot(Syst, k):
    nb = len(Syst)
    jmax = k
    for j in range(k + 1, nb):
        if abs(Syst[j][k]) > abs(Syst[jmax][k]):
            jmax = j
    return jmax
```

> [!METHODE]
> Dans toute élimination de Gauss, le pivot de plus grande valeur absolue est le réflexe de stabilité numérique ; il faut savoir justifier ce choix (amplification des erreurs d'arrondi, division par zéro).

### Q20
> [!INDICATION]
> Après Ligne k ← Ligne k + mu × Ligne i, le coefficient (k, i) doit devenir nul : écrire Syst[k][i] + mu·Syst[i][i] = 0 et isoler mu (Syst[i][i] est le pivot de la ligne i).

#### Solution
$$\mu = -\frac{Syst[k][i]}{Syst[i][i]}$$

```python
mu = -Syst[k][i] / Syst[i][i]

def combinaison(Syst, k, i, mu):
    for j in range(len(Syst[k])):
        Syst[k][j] = Syst[k][j] + mu * Syst[i][j]
```
La boucle peut ne parcourir que j ≥ i (les coefficients anteriores sont déjà nuls), mais parcourir toute la ligne (y compris le second membre) est correct et plus sûr.

> [!PIEGE]
> Le signe de mu : c'est **−**Syst[k][i]/Syst[i][i], pas l'inverse ; et la combinaison s'applique à toute la ligne, second membre compris.

### Q21
> [!INDICATION]
> Partir de la dernière ligne et remonter : à la ligne i, une fois X[i+1..nb−1] connus, X[i] = (Syst[i][nb] − Σ_{k>i} Syst[i][k]·X[k]) / Syst[i][i].

#### Solution
```python
for i in range(nb - 1, -1, -1):
    s = Syst[i][nb]
    for k in range(i + 1, nb):
        s = s - Syst[i][k] * X[k]
    X[i] = s / Syst[i][i]
```
(X a été initialisé à [0]*nb ; la boucle descendante garantit que X[k] pour k > i est déjà calculé.)

### Q22
> [!INDICATION]
> Résoudre (8) avec la fonction `resolution` : `U = resolution(A, B)`. Puis u(x) = Σ U[k]·phi(k, x) (équation (5)).

#### Solution
```python
U = resolution(A, B)

def uEF(x):
    u = 0.
    for k in range(len(U)):
        u = u + U[k] * phi(k, x)
    return u
```
L'encastrement impose $u_0 = 0$ (si U contient les inconnues $u_1,\dots,u_n$, sommer k de 1 à n avec U[k−1]). `uEF` permet ensuite d'évaluer le déplacement en tout point, et de comparer à la solution analytique de Q13.

#### Compléments de cours — Partie III (éléments finis 1D et pivot de Gauss)

**Fonctions de forme chapeau.** Avec $dx = L/n$, $\Phi_k$ est affine par morceaux, vaut 1 en $x_k$ et 0 sur tous les autres nœuds ; son support est $[x_{k-1}, x_{k+1}]$. Les dérivées sont constantes par morceaux : $+1/dx$ à gauche de $x_k$, $-1/dx$ à droite. C'est pourquoi la matrice M est **tridiagonale** : seules les fonctions de forme de supports voisins ont un produit de dérivées non nul.

**Assemblage.** $ES\int_0^L \frac{du}{dx}\frac{d\Phi_i}{dx}dx = \int_0^L p\Phi_i dx + N(L)\Phi_i(L)$ ; avec $u = \sum u_k\Phi_k$, le terme de gauche donne $(ES\,M\,U)_i$ et le bord $N(L) = F_x$ n'apparaît que pour $i = n$ ($\Phi_n(L) = 1$) : d'où $A = ESM$ et $B = P + F_x e_n$, avec la condition $u_0 = 0$ (encastrement).

**Pivot de Gauss partiel.** Sur le système augmenté [R|Y] : pour chaque colonne i, on échange la ligne i avec celle du plus grand pivot en valeur absolue (`pivot`), puis on annule les coefficients sous le pivot par transvections (`combinaison` avec mu = −Syst[k][i]/Syst[i][i]) ; enfin remontée. Le choix du plus grand pivot garantit la stabilité numérique.

## Partie IV — Analyse et comparaison des résultats

Dernière partie, plus courte : on applique la définition du **posage optimal** de la partie I à un cas industriel 3D (la portière), puis on lit un tableau de convergence pour quantifier l'influence de la finesse du maillage. **Rappel de cours** : posage optimal = min des distances algébriques positif (pas de collision) **et** max des distances le plus petit possible ; en éléments finis, plus le maillage est fin, plus le déplacement calculé converge vers la solution exacte (les maillages grossiers sous-estiment la rigidité).

### Q23
> [!INDICATION]
> Relire la définition du posage optimal (partie I) : min des distances positif (pas de collision) et max minimal. Quel scénario déforme le moins la portière, sans créer d'interpénétration ?

> [!INDICATION]
> Comparer les deux scénarios : poser d'abord la charnière haute + la gâche (points 1, 2, 5) et déformer pour la charnière basse, ou l'inverse.

#### Solution
C'est le **scénario 1** — pose sur les points 1, 2 et 5 (charnière haute et gâche), puis déformation pour amener la charnière basse 3, 4 — qui respecte les règles du posage optimal : les distances algébriques entre points en vis-à-vis restent positives (pas de collision) et la distance maximale à rattraper est la plus petite. Dans le scénario 2 (pose en 3, 4, 5, déformation pour la charnière haute 1, 2), la déformation nécessaire est plus grande et produit une interpénétration (distance négative) au niveau de la charnière haute. (La figure 12 est une image non OCRisée ; la conclusion s'appuie sur les deux critères de la partie I.)

### Q24
> [!INDICATION]
> Prendre le maillage le plus fin (83 336 nœuds, 12,154 mm) comme référence ; calculer les écarts des deux autres maillages et les comparer à 1 mm.

> [!INDICATION]
> Le tableau 1 donne aussi le nombre de triangles : convertir « nombre de nœuds » en « nombre d'éléments » pour conclure.

#### Solution
$$13{,}120 - 12{,}154 = 0{,}966\ \text{mm} < 1\ \text{mm} \quad (4\,957\ \text{nœuds},\ 2\,266\ \text{triangles})$$

$$12{,}664 - 12{,}154 = 0{,}510\ \text{mm} \quad (16\,163\ \text{nœuds},\ 7\,763\ \text{triangles})$$

Dès 4 957 nœuds, l'écart au résultat de référence est inférieur à 1 mm : le nombre minimal est de l'ordre de **5 000 nœuds, soit environ 2 500 éléments (triangles)** — ordre de grandeur $10^3$ éléments. La figure 13 (déplacement maximal en fonction du nombre de nœuds) confirme la convergence par paliers au-delà d'environ 5 000 nœuds.

### Q25
> [!INDICATION]
> Quelle est la forme spécifique de la portière (figure 11) ? Y a-t-il un « trou » dont le contour doive être maillé ?

> [!INDICATION]
> Tant que le contour de ce trou n'est pas assez finement maillé, l'erreur est géométrique (forme mal représentée) et dépasse 1 mm ; quel seuil de nombre d'éléments cela impose-t-il ?

#### Solution
La portière n'est pas une surface pleine : elle comporte un grand **évidement** (la baie de vitre) et cinq points de liaison avec la caisse (charnières 1–4, gâche 5). Tant que le maillage comporte moins d'environ 5 000 éléments, les triangles sont trop grands pour épouser le contour de l'évidement et les zones de liaison : l'erreur est alors d'origine **géométrique** et dépasse 1 mm. Au-delà, le contour est correctement maillé et l'erreur, d'origine numérique, décroît avec le raffinement (figure 13). Le seuil d'environ 5 000 éléments correspond donc au maillage correct du contour de la baie vitrée.

## Bilan

**Méthodes à retenir** :

- **Listes sous contrainte** : construire une nouvelle liste avec `append` seul ; extremums par comparaisons (`min`/`max` proscrits) ; `remove` supprime la première occurrence (Q2, Q5, Q6, Q8).
- **Posage 2D** : droite passant par deux points de contact ; en posage les droites coïncident ; distances algébriques = différences d'altitudes relatives à la droite ; collision si min < 0 ; posage optimal = min ≥ 0 et max minimal, cherché par balayage de toutes les paires en $\Theta(N^3)$ comparaisons (Q3–Q6).
- **Triangulation de Delaunay** : insertion d'un nœud → 3 triangles ; restauration par flips récursifs (`checkedge`) tant que le nœud est dans le cercle circonscrit du voisin ; arrêt sur les arêtes de bord (`edge` → None) ; test d'appartenance par signes de `cross` ; le flip échange l'arête commune contre la diagonale des sommets opposés (Q7–Q12).
- **Éléments finis 1D** : fonctions de forme chapeau (dérivées ±1/dx par morceaux) → matrice M tridiagonale $n/L$, $2n/L$, $-n/L$ (soit $C = n/L$, $\alpha = 2$, $\beta = -1$) ; système $AU = B$ avec $A = ESM$, $B = P + F_x e_n$ ; résolution par pivot de Gauss partiel sur le système augmenté : pivot max en valeur absolue (stabilité), transvection (mu = −Syst[k][i]/Syst[i][i]), remontée (Q13–Q22).
- **Analyse de convergence** : erreur < 1 mm dès ≈ 5 000 nœuds (≈ 2 500 triangles), seuil imposé par la géométrie de la portière (évidement de la baie) (Q24–Q25).

**Pièges fréquents** : modifier la liste d'entrée au lieu d'en créer une nouvelle (Q2) ; confondre le signe de la distance algébrique (Q5) ; supposer l'ordre des indices dans un triangle (Q9) ; oublier `global T` (Q12) ; confondre nœuds et éléments dans le tableau de convergence (Q24).

**Pré-requis à revoir** : listes Python et complexité (balayage de paires), géométrie analytique du plan, produit vectoriel 2D, cercle circonscrit, principe de la triangulation de Delaunay, forme faible et fonctions de forme en éléments finis 1D, pivot de Gauss et stabilité numérique.

**Questions classiques transposables** : Q2 (renverser/niier une liste), Q5–Q6 (extremums et optimisation par balayage, complexité), Q9–Q11 (flip et récursivité), Q15–Q16 (matrice de rigidité 1D), Q19–Q21 (pivot de Gauss), Q24 (lecture d'un tableau de convergence).

**Limites** : les questions appuyées sur des figures non OCRisées (Q1, Q3, Q7, Q23) ont été traitées par la méthode et les éléments déductibles du texte ; les lectures graphiques et les schémas de la figure 7 sont décrits en texte. La revue détaille ces limites.

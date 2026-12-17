# CCINP PSI — Informatique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8b1c92a0c14329bed17bca5d39fc869a8a78bc11#diff-9616d27098ac481cd04fd0f514bb842a08e932877dbfa3023b5697ef58985453) |

## Présentation du sujet

Épreuve spécifique filière PSI du concours CCINP, session 2022 (épreuve mutualisée avec E3A-Polytech, code PSI5IN, durée **3 heures**, calculatrices interdites). Le sujet est à traiter en **Python** : les modules numpy et matplotlib.pyplot sont supposés déjà importés, les fonctions autorisées sont rappelées en annexe, et deux contraintes fortes pèsent sur tout le sujet — seules les méthodes de liste `append` et `remove` sont acceptées, et les fonctions `min` / `max` sont **proscrites** (les extremums se cherchent donc par comparaisons explicites). Les programmes doivent être commentés, pas seulement écrits.

**Découpage et notions mobilisées** — quatre parties, **25 questions**, autour de l'assemblage et de la déformation de pièces automobiles par la méthode des éléments finis :

- **Partie I — Posage des pièces (Q1–Q6)** : algorithmique sur les listes (retournement), géométrie analytique 2D (droite passant par deux points), distances algébriques relatives à une droite de posage, définition et recherche du posage optimal, complexité d'un balayage exhaustif ;
- **Partie II — Maillage de la surface (Q7–Q12)** : triangulation de Delaunay, insertion d'un nœud, basculement d'arêtes (flip), cercle circonscrit, test d'appartenance d'un point à un triangle par produits vectoriels (`cross`), récursivité ;
- **Partie III — Matrice de rigidité (Q13–Q22)** : éléments finis 1D sur une poutre en traction — solution analytique, fonctions de forme chapeau, assemblage de la matrice tridiagonale M, système réduit $A U_I = B$ après encastrement, résolution par **pivot de Gauss partiel** (pivot, transvection, remontée) ;
- **Partie IV — Analyse (Q23–Q25)** : choix raisonné du posage d'une portière de véhicule, étude de convergence du maillage (tableau 1, figure 13).

**Difficulté et gestion du temps** : 3 h pour 25 questions, soit environ 7 minutes par question — il faut avancer sans se bloquer. Les questions de cours presque immédiates (Q2, Q4, Q8, Q10, Q13, Q14, Q19, Q20, Q21) rapportent vite des points et donnent la structure réutilisée ensuite. Les questions plus délicates sont Q6 (complexité), Q9 (choix de la bonne proposition), Q11–Q12 (récursivité de Delaunay), Q15–Q16 (calcul des intégrales de dérivées de fonctions de forme), Q25 (justification géométrique). **Questions abordables à ne pas manquer** : Q2, Q4, Q8, Q13, Q14, Q19, Q20, Q21, Q24.

## Partie I — Posage des pièces

Cette partie met en place le vocabulaire du posage : une pièce discrétisée est une **liste d'altitudes** indexée par l'abscisse, et un posage sur deux points se caractérise par la **droite passant par les deux points de contact**, rendue coïncidente pour les deux pièces. **Rappel de cours** : pour une liste Python, seules `append` (ajout en fin) et `remove` (suppression de la première occurrence) sont autorisées ici ; `len`, `range`, les indices et la construction de nouvelles listes restent libres. La droite passant par $(n\Delta x, z_n)$ et $(p\Delta x, z_p)$ a pour équation $z = ax + b$ avec $a = \frac{z_n - z_p}{(n-p)\Delta x}$ et $b = z_n - \frac{n(z_n - z_p)}{n-p}$.

### Q1
> [!INDICATION]
> Relire la définition donnée pour la pièce 1 : à chaque indice k correspond l'abscisse $x_k = k\Delta x$, et la valeur P[k] est l'altitude $z_k$ du point.

> [!INDICATION]
> Lire les altitudes du profil de droite de la figure 2 et construire la liste dans l'ordre des indices croissants, comme P1 = [2., 3., 2., 3.] pour la pièce de gauche.

#### Solution
Sur la figure 2, les deux premiers points de la pièce 2 sont à l'altitude 3 et les deux suivants à l'altitude 2. On obtient **`P2 = [3., 3., 2., 2.]`**.

### Q2
> [!INDICATION]
> Il faut renvoyer une **nouvelle** liste sans modifier `Ls`. Quelles méthodes de liste le sujet autorise-t-il ?

> [!INDICATION]
> Parcourir les indices de `len(Ls)-1` à 0 par pas de −1 et ajouter l'opposé de chaque élément.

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

> [!METHODE]
> Pour représenter un posage sur le DR : tracer la pièce 2 retournée, positionnée de sorte que sa droite de contact coïncide avec celle de la pièce 1, puis repérer les points où la pièce 2 passerait « sous » la pièce 1 (distance négative = collision).

### Q4
> [!INDICATION]
> Écrire que la droite $z = ax + b$ passe par les deux points $(n\Delta x, Ls[n])$ et $(p\Delta x, Ls[p])$, puis isoler a et b.

#### Solution
Le système $\{a\,n\Delta x + b = Ls[n];\ a\,p\Delta x + b = Ls[p]\}$ donne :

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
Aux points de contact, $d_n = d_p = 0$ ; une distance positive signifie un écart entre les pièces (pas de collision). On évite de recalculer les deux écarts nuls pour qu’un arrondi négatif ne fasse pas rejeter le posage en Q6.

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
            # Parmi les posages sans collision, minimiser le plus grand écart.
            if dmin >= 0:
                if best_dmax is None or dmax < best_dmax:
                    best_dmax = dmax
                    bn = n
                    bp = p
    return [bn * Delta_x, bp * Delta_x]
```
La fonction renvoie les **abscisses** des deux points de contact du posage optimal (les indices retenus sont `bn` et `bp` ; l'énoncé exclut le cas d'ex aequo).

On essaie $\binom{N}{2} = \frac{N(N-1)}{2}$ paires. Chaque appel à `posage` parcourt les $N$ indices et effectue deux comparaisons d'écarts pour chacun des $N-2$ indices hors contact. Le choix du meilleur couple n'ajoute qu'un nombre borné de comparaisons par paire. La complexité est donc

$$\Theta(N^3)\ \text{comparaisons au total}$$

> [!METHODE]
> Dès qu'une question demande la complexité « en nombre de comparaisons », compter les boucles emboîtées : ici une paire (n,p) par double boucle, et une boucle sur les N points dans posage.

#### Compléments de cours — Partie I (listes et posage)

**Manipulation de listes sous contrainte.** On peut construire une liste par ajouts successifs avec `append`. La méthode `remove(x)` supprime la **première occurrence** de x. Pour rechercher un extremum par comparaisons, on peut partir d'une valeur dont on connaît la présence, comme l'écart nul en Q5.

**Posage de deux profils 2D.** L'état « posé sur les points n et p » se représente géométriquement par la coïncidence des deux droites de contact. Une fois les droites coïncidentes, la distance algébrique entre points en vis-à-vis se lit comme différence d'altitudes **relatives à la droite** — c'est cette différence, dans l'approximation de faible inclinaison du sujet, qui décide de la collision (négative) ou de l'écart (positive).

## Partie II — Maillage de la surface

Cette partie construit une **triangulation de Delaunay** par insertion successive de nœuds : à chaque nœud inséré dans un triangle, on crée trois triangles, puis on restaure la propriété de Delaunay (aucun autre nœud ne se trouve à l'intérieur du disque circonscrit à un triangle) par des **basculements d'arêtes** (flip). **Rappel de cours** : le produit vectoriel de deux vecteurs du plan, `cross([x1,y1],[x2,y2]) = x1*y2 - x2*y1`, est un scalaire dont le signe oriente le tour ; un point M est à l'intérieur du triangle ABC si et seulement si M est du même côté de chaque arête que le troisième sommet, c'est-à-dire si les signes de AB∧AM et AB∧AC (puis BC∧BM et BC∧BA, puis CA∧CM et CA∧CB) coïncident. Les tableaux `noeud` (N×2) et `T` (liste de listes de 3 indices) sont **globaux**.

### Q7
> [!INDICATION]
> P4 est à l'intérieur du triangle [0,1,2] de T = [[0,1,2],[2,3,0]] : quels sont les trois triangles créés par l'insertion de P4 ?

> [!INDICATION]
> Ensuite, pour chaque nouveau triangle, regarder le voisin de l'autre côté de l'arête opposée à P4 (ici P0P2, voisin [2,3,0]) : P4 est-il strictement à l'intérieur de son disque circonscrit ? Si oui, basculer l'arête commune.

#### Solution
- Insertion de P4 : suppression de [0,1,2], ajout de [4,0,1], [4,1,2], [4,2,0] ;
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
> [!INDICATION]
> Combien d'arêtes possède le triangle à supprimer ? Associer le nouveau nœud à chacune d'elles avant de retirer le triangle initial de `T`.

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
Les nouveaux triangles contiennent bien indN, donc `T.remove(T1)` ne risque pas de supprimer un nouveau triangle.

### Q9
> [!INDICATION]
> `Ledge` doit contenir les deux sommets **communs** aux deux triangles, `Lflip` les deux sommets restants. Comment repérer les sommets communs sans supposer l'ordre des indices dans T1 et T2 ?

> [!INDICATION]
> Essayer chaque proposition avec `T1 = [4, 2, 0]` et `T2 = [2, 3, 0]`. Vérifier la longueur et le contenu de `Ledge` et de `Lflip`.

#### Solution
C'est la **proposition 2** : `T2[k] in T1` repère les sommets communs quelle que soit leur position, et la boucle complémentaire ajoute les sommets de T1 absents de Ledge. `Lflip` contient donc d'abord le sommet propre à `T2`, puis celui propre à `T1`. La proposition 1 ajoute `Ls[k]` une fois par indice j dans le `else` (doublons, et `Lflip` peut contenir des sommets de l'arête) ; la proposition 3 compare `T2[k] == T1[k]` par position, ce qui est faux puisque l'ordre des indices est quelconque.

> [!PIEGE]
> L'ordre des indices dans un triangle est sans importance (énoncé) : tout test positionnel (proposition 3) est à bannir.

### Q10
> [!INDICATION]
> M est dans ABC ssi M est du même côté de chaque arête que le troisième sommet ; traduire « même côté » par le signe du produit vectoriel `cross` (2D → scalaire).

> [!INDICATION]
> Trois comparaisons de signes : AB∧AM et AB∧AC, BC∧BM et BC∧BA, CA∧CM et CA∧CB ; le test est strict (les nœuds ne sont jamais sur une arête).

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
> [!INDICATION]
> Que renvoie `edge(indN, indT)` quand l'arête opposée au nœud inséré est une arête de bord du maillage ? Pourquoi faut-il alors s'arrêter ?

> [!INDICATION]
> Après le basculement, quels triangles ont changé ? Repérer les arêtes qui restent à vérifier dans chacun d'eux.

#### Solution
**Intérêt de la ligne 3** : `edge(indN, indT)` renvoie `None` quand l'arête opposée à indN est sur le bord (pas de voisin) ; la condition évite alors l'accès à `T[None]` et arrête cette branche de la récursion. Il n'y a aucune arête commune à basculer de ce côté.

Le squelette écrit `cercle` à la ligne 4. On utilise le nom `circle` donné dans la liste des fonctions page 7.

```python
def checkedge(indN, indT):
    indA = edge(indN, indT)
    if indA != None:
        C, R = circle(T[indA])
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
Dans l'appel `delaunay(noeud)`, le paramètre est nommé `points` pour que l'on puisse affecter le tableau reçu à la variable globale `noeud` utilisée par les autres fonctions. Après `addT` (trois ajouts puis suppression de l'ancien triangle), les trois nouveaux triangles occupent les trois dernières places de `T`. Les basculements changent les sommets sans déplacer les triangles dans la liste.

> [!PIEGE]
> `global T` est nécessaire ici parce qu'on réaffecte `T` à l'initialisation. Après l'insertion, `break` arrête la recherche du triangle contenant le nœud courant, car les indices de la liste ont changé.

#### Compléments de cours — Partie II (triangulation de Delaunay)

**Principe.** Une triangulation est de Delaunay si l'intérieur du disque circonscrit à chaque triangle ne contient aucun autre nœud du maillage. Partant d'un petit maillage initial de Delaunay (ici deux triangles couvrant tous les nœuds), on insère chaque nœud dans le triangle qui le contient (trois nouveaux triangles), puis on restaure Delaunay localement par des flips : si le nœud inséré est strictement à l'intérieur du disque circonscrit du triangle voisin de l'autre côté d'une arête, on remplace cette arête par la diagonale joignant les deux sommets opposés.

**Le flip comme échange de diagonale.** Dans le quadrilatère formé par deux triangles adjacents, le flip échange l'arête commune contre l'autre diagonale ; les deux nouveaux triangles sont `Lflip + [Ledge[0]]` et `Lflip + [Ledge[1]]`. C'est exactement ce que réalise la proposition 2 de Q9.

**Test d'appartenance par produits vectoriels.** `cross(u, v) = u_x v_y - u_y v_x` (scalaire en 2D) ; M est strictement dans ABC ssi les trois paires de produits vectoriels ont des signes cohérents. Il suffit de comparer les signes au sein de chaque paire, quel que soit l'ordre des sommets.

## Partie III — Détermination de la matrice de rigidité d'une pièce

Cette partie passe à la méthode des éléments finis en 1D sur une **poutre en traction** : encastrée en O, longueur L, section S, module d'Young E, soumise à un effort $F_x$ en A et à une densité linéique $p_0$. La résistance des matériaux donne $ES\frac{d^2u}{dx^2} = -p(x)$ avec $u(0) = 0$ et $N(L) = ES\frac{du}{dx}(L) = F_x$, d'où la solution analytique $u_{th}(x) = -\frac{p_0}{2ES}x^2 + \frac{F_x + Lp_0}{ES}x$.

La forme intégrale, obtenue en multipliant par une fonction test Φ nulle en 0 et en intégrant par parties, est $ES\int_0^L \frac{du}{dx}\frac{d\Phi}{dx}dx = \int_0^L p\Phi\,dx + N(L)\Phi(L)$. On cherche u comme combinaison linéaire des **fonctions de forme chapeau** $\Phi_k$ (affines par morceaux, $\Phi_k(x_k) = 1$, nulles ailleurs sauf sur les intervalles adjacents à ce nœud).

### Q13
> [!INDICATION]
> Chercher dans l'annexe la fonction qui fixe le nombre de points et inclut les deux bornes. Les opérations sur le vecteur des abscisses s'appliquent terme à terme.

#### Solution
```python
# Évaluer la formule analytique sur les n abscisses, bornes comprises.
x = linspace(0, L, n)
uth = -p0 * x**2 / (2 * E * S) + (Fx + L * p0) * x / (E * S)
plot(x, uth)
```

### Q14
> [!INDICATION]
> $\Phi_k$ vaut 1 en $x_k = k\,dx$ (avec $dx = L/n$) et s'annule aux autres nœuds. Sur quels intervalles faut-il interpoler ?

> [!INDICATION]
> Sur les intervalles adjacents à $x_k$, la pente vaut $+1/dx$ à gauche et $-1/dx$ à droite. Écrire les deux branches, puis traiter le cas hors support.

#### Solution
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

> [!PIEGE]
> On ne considère que $x\in[0,L]$. Pour $k=0$, seule la branche décroissante s'étend dans la poutre. Pour $k=n$, seule la branche croissante s'y étend. Le comportement du code hors de la poutre n'est pas spécifié.

### Q15
> [!INDICATION]
> Sur l'intervalle ouvert $]x_m, x_{m+1}[$, quelles fonctions de forme sont non nulles, et quelles sont leurs dérivées (constantes) ?

> [!INDICATION]
> Distinguer un nœud intérieur, un nœud d'extrémité et deux nœuds voisins. Sur combien d'intervalles les deux dérivées peuvent-elles être simultanément non nulles ?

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
> [!INDICATION]
> Identifier terme à terme : $C\beta = -n/L$ (les termes sur/sous-diagonaux) et $C\alpha = 2n/L$ (la diagonale intérieure), avec $\beta = -1$. Vérifier ensuite les coins $C\alpha/2$.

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
> [!INDICATION]
> Combien d'inconnues reste-t-il une fois prise en compte la condition en O ? Comparer la taille de la matrice de Q16 à celle du système (9), puis repérer le nœud où s'applique $F_x$.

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
> [!INDICATION]
> À quoi sert de coller Y[k] à la suite de la ligne k de R ? Penser aux opérations de lignes utilisées ensuite (échange, combinaison).

#### Solution
Après correction de la ligne 3, les lignes 2 à 9 construisent le **système augmenté** Syst = [R | Y] : une liste de nb lignes de nb+1 flottants, Syst[k] = [R[k,0], …, R[k,nb−1], Y[k]]. Ainsi `echanger_lignes` et `combinaison` modifient en une seule opération la ligne de la matrice **et** le second membre associé — c'est l'élimination de Gauss sur la matrice augmentée.

**Correction de la ligne 3.** Il faut écrire `nb = len(R)`. Avec `R = A`, on a `len(R) = n`, tandis que `len(M) = n + 1`. La ligne imprimée dans le sujet ferait sortir des limites de `R` dès la première ligne du système.

### Q19
> [!INDICATION]
> Que contient la dernière case de chaque ligne du système augmenté ? Quel risque ferait courir un pivot très petit en valeur absolue par rapport aux coefficients à éliminer ?

> [!INDICATION]
> Écrire la fonction : indice j ≥ k qui maximise |Syst[j][k]|, comparaisons avec `abs` (min/max proscrits).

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

> [!METHODE]
> Pour justifier le choix du pivot, comparer sa valeur absolue à celles des coefficients à éliminer dans la même colonne.

### Q20
> [!INDICATION]
> Après Ligne k ← Ligne k + mu × Ligne i, le coefficient (k, i) doit devenir nul : écrire Syst[k][i] + mu·Syst[i][i] = 0 et isoler mu (Syst[i][i] est le pivot de la ligne i).

#### Solution
$$\mu = -\frac{Syst[k][i]}{Syst[i][i]}$$

```python
# Ligne 16 de resolution, avant l’appel à combinaison.
mu = -Syst[k][i] / Syst[i][i]

def combinaison(Syst, k, i, mu):
    for j in range(len(Syst[k])):
        Syst[k][j] = Syst[k][j] + mu * Syst[i][j]
```
L'appel de la ligne 17 fixe l'ordre des arguments `k, i` malgré l'ordre inverse dans le titre du document réponse. La boucle peut commencer à `i` car les coefficients précédents sont déjà nuls en arithmétique exacte. Elle doit inclure le second membre.

> [!PIEGE]
> Vérifier le signe de $\mu$ en remplaçant sa valeur dans le nouveau coefficient de la colonne `i`. Celui-ci doit s'annuler.

### Q21
> [!INDICATION]
> Partir de la dernière ligne. Au moment de traiter la ligne `i`, quelles inconnues sont déjà calculées et que faut-il retrancher au second membre ?

#### Solution
```python
# Retrancher les contributions des inconnues déjà calculées.
for i in range(nb - 1, -1, -1):
    s = Syst[i][nb]
    for k in range(i + 1, nb):
        s = s - Syst[i][k] * X[k]
    X[i] = s / Syst[i][i]
```
`X` a été initialisé à `[0] * nb`. La boucle descendante garantit que `X[k]` est déjà calculé pour tout `k > i`.

### Q22
> [!INDICATION]
> Quels déplacements renvoie `resolution` pour le système réduit de Q17 ? Vérifier que l'indice de chaque coefficient coïncide avec celui de sa fonction de forme dans (5).

#### Solution
```python
U = [0.] + resolution(A, B)  # Rétablir le déplacement imposé en O.

def uEF(x):
    u = 0.
    for k in range(len(U)):
        u = u + U[k] * phi(k, x)
    return u
```
Avec la ligne 3 corrigée en Q18, `resolution` renvoie la liste des $n$ déplacements libres. En plaçant $u_0=0$ en tête, on associe `U[k]` au nœud $k$ dans la somme $u(x)=\sum_{k=0}^{n}u_k\Phi_k(x)$ de (5). On peut alors comparer `uEF` à la solution analytique de Q13.

#### Compléments de cours — Partie III (éléments finis 1D et pivot de Gauss)

**Fonctions de forme chapeau.** Avec $dx = L/n$, $\Phi_k$ est affine par morceaux, vaut 1 en $x_k$ et 0 sur tous les autres nœuds. Son support est $[x_k-dx,x_k+dx]\cap[0,L]$.

Entre les nœuds, $\Phi_k'$ vaut $+1/dx$ sur l'intervalle immédiatement à gauche de $x_k$ et $-1/dx$ sur celui immédiatement à droite, lorsque ces intervalles existent. Elle est nulle sur tous les autres intervalles. C'est pourquoi la matrice M est **tridiagonale** : il faut que les indices soient égaux ou voisins pour que le produit des dérivées soit non nul sur un intervalle.

**Assemblage.** Pour $1\le i\le n$, on utilise la relation

$$
ES\int_0^L \frac{du}{dx}\frac{d\Phi_i}{dx}\,dx = \int_0^L p\Phi_i\,dx + N(L)\Phi_i(L).
$$

Avec $u=\sum_{k=0}^n u_k\Phi_k$, le terme de gauche donne $(ES\,M\,U)_i$. La force $N(L)=F_x$ ne contribue que pour $i=n$, car seule $\Phi_n$ vaut 1 en $L$ et les autres fonctions de forme y sont nulles.

L'encastrement fixe $u_0=0$. On ne garde donc que les lignes et colonnes d'indices 1 à $n$ pour former le système réduit de Q17.

**Pivot de Gauss partiel.** Sur le système augmenté [R|Y] : pour chaque colonne i, on échange la ligne i avec celle du plus grand pivot en valeur absolue (`pivot`), puis on annule les coefficients sous le pivot par transvections (`combinaison` avec mu = −Syst[k][i]/Syst[i][i]) ; enfin remontée. À chaque étape, on cherche le pivot parmi les lignes d'indice supérieur ou égal à `i`. La valeur absolue de chaque multiplicateur est alors au plus égale à 1.

## Partie IV — Analyse et comparaison des résultats

Dernière partie, plus courte : on applique la définition du **posage optimal** de la partie I à un cas industriel 3D (la portière), puis on lit un tableau de convergence pour quantifier l'influence de la finesse du maillage. **Rappel de cours** : posage optimal = minimum des distances algébriques positif ou nul (pas de collision) **et** max des distances le plus petit possible. Pour évaluer la précision, on compare les résultats à celui du maillage le plus fin.

### Q23
> [!INDICATION]
> Quels sont les deux critères du posage optimal en partie I ? La grandeur URES de la figure 12 permet-elle de connaître le signe des jeux ?

> [!INDICATION]
> Comparer les maxima indiqués par les étiquettes des deux cartes de déplacement. La borne supérieure de l'échelle de gris est commune aux deux cartes.

#### Solution
La figure 12 donne un déplacement résultant maximal de **0,129 mm pour le scénario 1** (points 1, 2 et 5) contre **0,166 mm pour le scénario 2** (points 3, 4 et 5). Si les deux posages sont sans collision, le **scénario 1** semble donc préférable en prenant ce maximum comme indicateur de l'écart à rattraper.

La carte URES donne une norme de déplacement. Elle ne fournit pas les distances algébriques entre pièces et ne permet donc pas de conclure à une collision dans l'un ou l'autre scénario.

### Q24
> [!INDICATION]
> Prendre le maillage le plus fin (83 336 nœuds, 12,154 mm) comme référence ; calculer les écarts des deux autres maillages et les comparer à 1 mm.

> [!INDICATION]
> Repérer le saut de la courbe et lire l'unité de l'axe horizontal. Quel nombre de triangles le tableau 1 associe-t-il au premier maillage satisfaisant ?

#### Solution
On prend comme référence les 12,154 mm obtenus avec 83 336 nœuds dans le tableau 1.

$$13{,}120 - 12{,}154 = 0{,}966\ \text{mm} < 1\ \text{mm} \quad (4\,957\ \text{nœuds},\ 2\,266\ \text{triangles})$$

$$12{,}664 - 12{,}154 = 0{,}510\ \text{mm} \quad (16\,163\ \text{nœuds},\ 7\,763\ \text{triangles})$$

La figure 13 montre un saut d'environ 0,7 mm à plus de 12 mm vers **5 000 nœuds**. Au-delà, le déplacement varie de moins de 1 mm. La courbe croît légèrement avec le raffinement, tandis que les valeurs du tableau 1 décroissent. On retient le seuil lu sur la courbe et les écarts calculés à partir du tableau.

Le maillage le plus grossier du tableau est déjà à moins de 1 mm de la référence. Il compte **4 957 nœuds, soit 2 266 triangles**. Il faut donc de l'ordre de **quelques milliers d'éléments triangulaires**. Cet écart au maillage fin estime la précision sans donner l'erreur exacte.

### Q25
> [!INDICATION]
> Quelle est la forme spécifique de la portière (figure 11) ? Y a-t-il un « trou » dont le contour doive être maillé ?

> [!INDICATION]
> Comparer la taille des triangles à la largeur de l'encadrement de la vitre. Où le chargement de la figure 11(b) est-il appliqué ?

#### Solution
Le seuil de « 5 000 éléments » se lit en **nombre de nœuds** sur l'axe de la figure 13. La figure 11 montre une grande baie vitrée bordée d'un **cadre très étroit**. Le chargement s'applique notamment sur ce cadre, le long du pourtour de la portière.

Si la taille des triangles dépasse la largeur du cadre, le maillage risque de mal représenter cette bande de matière et sa flexion. Dès que des éléments suffisamment petits décrivent le cadre et sa liaison avec le panneau, sa déformation peut contribuer au déplacement maximal. Cela peut expliquer le saut observé, dont la position précise est empirique.

## Bilan

**Méthodes à retenir** :

- **Listes sous contrainte** : construire une nouvelle liste avec `append` seul ; extremums par comparaisons (`min`/`max` proscrits) ; `remove` supprime la première occurrence (Q2, Q5, Q6, Q8).
- **Posage 2D** : droite passant par deux points de contact ; en posage les droites coïncident ; distances algébriques = différences d'altitudes relatives à la droite ; collision si min < 0 ; posage optimal = min ≥ 0 et max minimal, cherché par balayage de toutes les paires en $\Theta(N^3)$ comparaisons (Q3–Q6).
- **Triangulation de Delaunay** : insertion d'un nœud → 3 triangles ; restauration par flips récursifs (`checkedge`) tant que le nœud est strictement à l'intérieur du disque circonscrit au triangle voisin ; arrêt sur les arêtes de bord (`edge` → None) ; test d'appartenance par signes de `cross` ; le flip échange l'arête commune contre la diagonale des sommets opposés (Q7–Q12).
- **Éléments finis 1D** : fonctions de forme chapeau (pentes de $\pm 1/dx$ sur les intervalles adjacents au nœud, nulles ailleurs). La matrice tridiagonale $M$ a pour paramètres $C=n/L$, $\alpha=2$ et $\beta=-1$. Après élimination de $u_0$, on résout le système réduit par pivot de Gauss partiel, transvections sur la matrice augmentée et remontée (Q13–Q22).
- **Analyse de convergence**. L'écart au maillage fin est inférieur à 1 mm pour 4 957 nœuds (2 266 triangles). Le cadre étroit de la baie vitrée peut expliquer le seuil observé (Q24–Q25).

**Pièges fréquents** : modifier la liste d'entrée au lieu d'en créer une nouvelle (Q2) ; confondre le signe de la distance algébrique (Q5) ; supposer l'ordre des indices dans un triangle (Q9) ; masquer le tableau global `noeud` (Q12) ; confondre nœuds et éléments dans le tableau de convergence (Q24).

**Prérequis à revoir** : listes Python et complexité (balayage de paires), géométrie analytique du plan, produit vectoriel 2D, cercle circonscrit, intégration par parties, pivot de Gauss et stabilité numérique. Le sujet introduit la triangulation de Delaunay et les fonctions de forme.

**Questions classiques transposables** : Q2 (inverser l'ordre et le signe des éléments d'une liste), Q5–Q6 (extremums et optimisation par balayage, complexité), Q9–Q11 (flip et récursivité), Q15–Q16 (matrice de rigidité 1D), Q19–Q21 (pivot de Gauss), Q24 (lecture d'un tableau de convergence).

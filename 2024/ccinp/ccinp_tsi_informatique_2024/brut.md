# CCINP TSI — Informatique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c66404bd41ae1afed9a7fd2176caf088e8e8ae7c#diff-4eaaa4908c546fe86a2fc938a1341ce9ee86d3c73e794386ad665e7fb2b23138) |

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI, session 2024 : durée 3 heures, sans calculatrice, réponses à rendre directement sur le Document Réponse. Le sujet comporte deux parties indépendantes et 31 questions.

- **Partie I (Q1 à Q27)** : coloration de graphes en Python — représentations d'un graphe (matrice d'adjacence, liste d'adjacence), test de validité d'une coloration, algorithmes gloutons de coloration (ordre croissant des sommets, ordre arbitraire, variante de Welsh-Powell, algorithme DSATUR) et minorant du nombre de couleurs via la plus grande clique.
- **Partie II (Q28 à Q31)** : requêtes SQL sur une base de données géographiques à quatre tables (Continents, Pays, Inclusion, Frontieres).

Notions mobilisées : listes Python et parcours, complexité temporelle dans le pire des cas, tri par répartition, graphes non orientés (degré, clique, degré de saturation), modèle relationnel et requêtes SQL (SELECT, WHERE, JOIN, UNION, SUM).

## Partie I — Des algorithmes pour colorer un graphe

**I.1 — Introduction sur un exemple**

### Q1

#### Solution

Principe : $M[i][j] = 1$ si et seulement si les sommets $i$ et $j$ sont reliés par une arête, et $M[i][j] = 0$ sinon. La matrice est symétrique ($M[i][j] = M[j][i]$) et sa diagonale est nulle (pas de boucle).

On initialise la matrice à zéro. Pour chaque arête $\{i,j\}$ lue sur la figure 2, on inscrit un 1 dans les cases $(i,j)$ et $(j,i)$.

Dans $G_{ex}$, le sommet 3 est relié à 0, 1, 2 et 4. On obtient donc la matrice suivante.

$$
M=\begin{pmatrix}
0&1&0&1&1&0&1&1\\
1&0&1&1&0&0&0&0\\
0&1&0&1&0&0&0&0\\
1&1&1&0&1&0&0&0\\
1&0&0&1&0&1&1&1\\
0&0&0&0&1&0&1&1\\
1&0&0&0&1&1&0&1\\
1&0&0&0&1&1&1&0
\end{pmatrix}
$$

### Q2

#### Solution

La liste d'adjacence de $G_{ex}$, les voisins étant listés dans l'ordre croissant :

```python
LA = [
    [1, 3, 4, 6, 7],   # voisins de 0
    [0, 2, 3],         # voisins de 1
    [1, 3],            # voisins de 2
    [0, 1, 2, 4],      # voisins de 3
    [0, 3, 5, 6, 7],   # voisins de 4
    [4, 6, 7],         # voisins de 5
    [0, 4, 5, 7],      # voisins de 6
    [0, 4, 5, 6]       # voisins de 7
]
```

### Q3

#### Solution

- **Matrice d'adjacence** — avantage : le test d'adjacence se fait en $O(1)$ par simple lecture de $M[i][j]$. Inconvénient : la mémoire occupée est $O(n^2)$ même pour un graphe creux, et parcourir tous les voisins d'un sommet coûte $O(n)$.
- **Liste d'adjacence** — avantage : la mémoire est $O(n + m)$ où $m$ est le nombre d'arêtes, et le parcours des voisins du sommet `i` coûte $O(\deg i)$. Inconvénient : le test `j in LA[i]` coûte $O(\deg i)$, soit $O(n)$ dans le pire des cas.

### Q4

#### Solution

Le degré de $s$ est $\deg s = \sum_{j} M[s][j] = \mathrm{len}(LA[s])$ :

$$
\begin{array}{c|cccccccc}
\text{Sommet} & 0 & 1 & 2 & 3 & 4 & 5 & 6 & 7\\
\hline
\text{Degré} & 5 & 3 & 2 & 4 & 5 & 3 & 4 & 4
\end{array}
$$

**I.2 — Tester si une coloration est valide**

### Q5

#### Solution

```python
def voisins(i, j, LA):
    return j in LA[i]
```

Le graphe étant non orienté, tester `j in LA[i]` équivaut à tester `i in LA[j]`.

### Q6

#### Solution

```python
def coloration_valide(LA, C):
    n = len(LA)
    for i in range(n):
        for j in LA[i]:
            if j > i and C[i] == C[j]:
                return False
    return True
```

Chaque arête figure dans deux listes de voisins. La condition `j > i` permet de comparer les couleurs de ses extrémités une seule fois.

### Q7

#### Solution

Pour une coloration valide, la fonction parcourt les $n$ listes, même vides, et leurs $2m$ entrées, où $m$ est le nombre d'arêtes. Le coût est donc en $O(n+m)$. Un conflit peut écourter le parcours.

Le maximum est atteint sur un graphe complet dont les sommets ont tous des couleurs distinctes. Il y a alors $m = n(n-1)/2$ arêtes, d'où une complexité **quadratique** dans le pire des cas.

$$\boxed{O(n^2)}$$

**I.3 — Un algorithme intuitif de coloration**

### Q8

#### Solution

```python
C = [-1] * n
```

### Q9

#### Solution

```python
def colore_sommet(C, s, LA):
    # liste des couleurs des voisins de s déjà colorés
    coul_vois = []
    for v in LA[s]:
        if C[v] != -1:
            coul_vois.append(C[v])
    # plus petite couleur, notée num_coul, absente de coul_vois :
    num_coul = 0
    while num_coul in coul_vois:
        num_coul = num_coul + 1
    # la valeur num_coul trouvée devient la couleur du sommet s :
    C[s] = num_coul
```

Vérification sur l'exemple de l'énoncé : avec $C = [0,1,-1,-1,-1,-1,-1,-1]$ et $s = 2$, le seul voisin coloré de 2 est le sommet 1, donc `coul_vois = [1]`, `num_coul = 0` et $C$ devient $[0,1,0,-1,-1,-1,-1,-1]$.

### Q10

#### Solution

```python
def colorer1(LA):
    n = len(LA)
    C = [-1] * n
    for s in range(n):
        colore_sommet(C, s, LA)
    return C
```

Sur $G_{ex}$, la fonction renvoie bien la liste $[0,1,0,2,1,0,2,3]$ annoncée par l'énoncé.

### Q11

#### Solution

```python
def colorer2(ordre, LA):
    n = len(LA)
    C = [-1] * n
    for s in ordre:
        colore_sommet(C, s, LA)
    return C
```

### Q12

#### Solution

On applique `colore_sommet` aux sommets 7, 6, 5, 4, 3, 2, 1, 0 dans cet ordre. Les quatre premiers forment une clique et reçoivent successivement 0, 1, 2 et 3. Le sommet 3 ne voit encore que la couleur 3, donc il reçoit 0. Le sommet 2, voisin de 3, reçoit 1, puis le sommet 1, voisin de 2 et de 3, reçoit 2.

Les voisins de 0 portent alors les quatre couleurs de 0 à 3. Il reçoit donc 4. En rangeant les couleurs par numéro de sommet, on obtient $C=[4,2,1,0,3,2,1,0]$, soit **5 couleurs**.

**I.4 — Variante de Welsh-Powell**

### Q13

#### Solution

```python
def degre(LA):
    n = len(LA)
    return [len(LA[i]) for i in range(n)]
```

### Q14

#### Solution

```python
def init(n):
    return [[] for i in range(n)]
```

Attention : `[[]] * n` créerait $n$ références vers la même liste vide — piège classique.

### Q15

#### Solution

```python
def ranger(LA):
    D = degre(LA)
    R = init(len(LA))
    for s in range(len(LA)):
        R[D[s]].append(s)
    return R
```

### Q16

#### Solution

```python
def renverse(L):
    n = len(L)
    R = [0] * n
    for i in range(n):
        R[n - 1 - i] = L[i]
    return R
```

Variante concise qui crée aussi une nouvelle liste : `return L[::-1]`.

### Q17

#### Solution

```python
def trier_sommets(LA):
    R = ranger(LA)
    L = []
    for seau in renverse(R):
        L.extend(seau)
    return L
```

Vérification sur l'exemple de l'énoncé : $R = [[], [4], [0], [1,2,3], []]$, donc $L = [1,2,3,0,4]$.

### Q18

#### Solution

`degre` coûte $O(n)$ car `len` lit chaque longueur en temps constant. `init` crée les $n$ seaux, puis `ranger` effectue $n$ ajouts. `renverse` copie les $n$ références aux seaux. La boucle finale visite chaque seau une fois et copie au total $n$ sommets avec `extend`. La complexité dans le pire des cas est donc **linéaire**.

$$\boxed{O(n)}$$

C'est l'intérêt du tri par répartition : aucune comparaison entre sommets n'est effectuée.

### Q19

#### Solution

```python
def colorer3(LA):
    n = len(LA)
    C = [-1] * n
    ordre = trier_sommets(LA)
    for s in ordre:
        colore_sommet(C, s, LA)
    return C
```

L'initialisation et `trier_sommets` coûtent $O(n)$. Pour un sommet de degré $d$, `colore_sommet` parcourt ses $d$ voisins.

La liste `coul_vois` contient au plus $d$ éléments, donc l'une des $d+1$ couleurs de 0 à $d$ est libre. La boucle `while` effectue au plus $d+1$ tests d'appartenance, chacun comparant au plus $d$ éléments.

Le coût par sommet est donc en $O(1+d^2)$, y compris pour un sommet isolé. Au total, il est en $O\bigl(n+\sum_s(\deg s)^2\bigr)$. Comme chaque degré est au plus $n-1$, ce coût est au plus cubique.

Dans le graphe complet, les sommets sont traités par numéro croissant. Au sommet $k$, les $k$ précédents ont reçu les couleurs de 0 à $k-1$, dans cet ordre. Les tests réussis demandent $1+2+\cdots+k=k(k+1)/2$ comparaisons.

Pour la seconde moitié des sommets, ce nombre est de l'ordre de $n^2$ par sommet. Le pire cas est donc **cubique**.

$$\boxed{O(n^3)}$$

### Q20

#### Solution

D'après Q4, les sommets de degré 5 sont 0 et 4, ceux de degré 4 sont 3, 6 et 7, ceux de degré 3 sont 1 et 5. Le sommet 2 est de degré 2. À degré égal, Q17 conserve l'ordre croissant des numéros.

Dans l'ordre `[0,4,3,6,7,1,5,2]`, Q9 attribue successivement les couleurs `[0,1,2,2,3,1,0,0]`. La liste renvoyée, indexée par numéro de sommet, est donc

$$\boxed{C=[0,1,0,2,1,0,2,3]}$$

Ces **4 couleurs** sont optimales puisque les quatre sommets de la clique $\{4,5,6,7\}$ doivent recevoir des couleurs distinctes.

**I.5 — Algorithme DSATUR**

### Q21

#### Solution

```python
def degre_satur(LA, s, C):
    couleurs = []
    for v in LA[s]:
        if C[v] != -1 and C[v] not in couleurs:
            couleurs.append(C[v])
    return len(couleurs)
```

### Q22

#### Solution

```python
def liste_satur(LA, C):
    n = len(LA)
    Ls = []
    dmax = -1
    for s in range(n):
        if C[s] == -1:
            d = degre_satur(LA, s, C)
            if d > dmax:
                dmax = d
                Ls = [s]
            elif d == dmax:
                Ls.append(s)
    return Ls
```

### Q23

#### Solution

```python
def pas_fini(C):
    return -1 in C
```

### Q24

#### Solution

```python
def colorer4(LA):
    n = len(LA)          # nombre de sommets du graphe
    D = degre(LA)        # liste des degrés des sommets du graphe
    C = [-1] * n         # initialisation de la liste des couleurs
    while pas_fini(C):
        # liste des sommets non colorés de degré de saturation maximal
        Ls = liste_satur(LA, C)
        # en cas d'égalité, recherche du sommet de degré maximal
        s = Ls[0]
        for v in Ls:
            if D[v] > D[s]:
                s = v
        # coloration du sommet prioritaire
        colore_sommet(C, s, LA)
    return C
```

**I.6 — Un minorant du nombre de couleurs nécessaires**

### Q25

#### Solution

Notons $\chi(G)$ le nombre minimum de couleurs nécessaires.

Soit $K$ une clique de cardinal $n_c$. Deux sommets quelconques de $K$ étant adjacents, les couleurs des sommets de la clique sont deux à deux distinctes. Il faut donc **au moins** $n_c$ couleurs, d'où $\chi(G) \geq n_c$.

Pour un graphe non vide, soit $s$ un sommet de $K$. Ses voisins comprennent les $n_c-1$ autres sommets de la clique. Ainsi $n_c-1 \leq \deg s \leq \Delta$, où $\Delta$ est le degré maximal. On obtient bien

$$\boxed{n_c \leq 1 + \max\{\deg s,\ s \in G\}}$$

De plus, à chaque étape de Q10, les voisins déjà colorés interdisent au plus $\Delta$ couleurs. Il reste donc toujours une couleur disponible parmi les $\Delta+1$ premières, d'où $\chi(G)\leq \Delta+1$.

### Q26

#### Solution

```python
def est_clique(LA, K):
    for i in range(len(K)):
        for j in range(i + 1, len(K)):
            if not voisins(K[i], K[j], LA):
                return False
    return True
```

### Q27

#### Solution

```python
from itertools import combinations

def minoration_nb_couleurs(LA):
    n = len(LA)                    # nombre de sommets du graphe
    S = [k for k in range(n)]      # liste des sommets du graphe
    i = n
    test = True
    while test:
        for K in combinations(S, i):
            if est_clique(LA, K):
                test = False
                break
        i = i - 1
    return i + 1
```

On essaie les tailles par ordre décroissant à partir de $n$. À la première clique trouvée, toutes les tailles supérieures ont été écartées. `break` quitte la boucle `for`, puis `i` diminue encore de 1 avant la sortie du `while`. Le cardinal cherché vaut donc `i + 1`. Un singleton est toujours une clique et, pour le graphe vide, `combinations([], 0)` fournit le tuple vide, accepté par Q26. La fonction renvoie alors 0.

Dans le pire des cas, la recherche est exponentielle. Sur un graphe sans arêtes, il faut tester tous les sous-ensembles d'au moins deux sommets, soit $2^n-n-1$ candidats.

## Partie II — Interrogation d'une base de données géographiques

Rappel du schéma : Continents(nom, surface) ; Pays(nom, code_pays, capitale, population) ; Inclusion(code_pays, continent) ; Frontieres(code_pays1, code_pays2, longueur), avec `code_pays1 < code_pays2` à l'ordre lexicographique, chaque frontière n'apparaissant qu'une seule fois.

### Q28

#### Solution

```sql
SELECT code_pays
FROM Pays
WHERE nom = 'France';
```

### Q29

#### Solution

```sql
SELECT DISTINCT Pays.nom
FROM Pays
JOIN Inclusion ON Pays.code_pays = Inclusion.code_pays
WHERE Inclusion.continent = 'Europe';
```

### Q30

#### Solution

Le pays 'France' (code 'F') peut apparaître dans l'une ou l'autre des deux colonnes de Frontieres :

```sql
SELECT SUM(longueur) AS longueur_totale
FROM Frontieres
WHERE code_pays1 = 'F' OR code_pays2 = 'F';
```

### Q31

#### Solution

```sql
SELECT Pays.nom
FROM Pays
JOIN Frontieres ON Pays.code_pays = Frontieres.code_pays2
WHERE Frontieres.code_pays1 = 'F'
UNION
SELECT Pays.nom
FROM Pays
JOIN Frontieres ON Pays.code_pays = Frontieres.code_pays1
WHERE Frontieres.code_pays2 = 'F';
```

## Bilan

- **Représentations d'un graphe** : matrice d'adjacence (test d'adjacence en $O(1)$, mémoire $O(n^2)$) ou liste d'adjacence (mémoire $O(n+m)$, voisins parcourus en $O(\deg)$) — le choix dépend de la densité du graphe.
- **Validité d'une coloration** — On parcourt les listes en $O(n+m)$ et on compare les couleurs au plus une fois par arête grâce à `j > i`. Le coût est en $O(n^2)$ dans le pire des cas.
- **Coloration gloutonne** : attribuer à chaque sommet la plus petite couleur absente chez ses voisins déjà colorés ; le résultat dépend beaucoup de l'ordre des sommets (comparer Q10 et Q12). Welsh-Powell : trier les sommets par degré décroissant par tri par répartition, en $O(n)$ ; DSATUR : recalculer les degrés de saturation après chaque coloration et choisir un sommet de saturation maximale, à degré maximal en cas d'égalité.
- **Minorant** : $n_c \leq \chi(G) \leq \Delta + 1$ ; la recherche de la plus grande clique par `itertools.combinations` est exponentielle dans le pire des cas.
- **SQL** — Les jointures relient les tables, `SUM` additionne les longueurs et `UNION` réunit les résultats des deux requêtes. Comme une frontière est stockée une seule fois avec `code_pays1 < code_pays2`, il faut tester les deux colonnes (Q30, Q31).

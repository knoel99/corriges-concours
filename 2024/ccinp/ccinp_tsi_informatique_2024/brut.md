# CCINP TSI — Informatique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI, session 2024 : durée 3 heures, sans calculatrice, réponses à rendre directement sur le Document Réponse. Le sujet comporte deux parties indépendantes et 31 questions.

- **Partie I (Q1 à Q27)** : coloration de graphes en Python — représentations d'un graphe (matrice d'adjacence, liste d'adjacence), test de validité d'une coloration, algorithmes gloutons de coloration (ordre croissant des sommets, ordre arbitraire, variante de Welsh-Powell, algorithme DSATUR) et minorant du nombre de couleurs via la plus grande clique.
- **Partie II (Q28 à Q31)** : requêtes SQL sur une base de données géographiques à quatre tables (Continents, Pays, Inclusion, Frontieres).

Notions mobilisées : listes Python et parcours, complexité temporelle dans le pire des cas, tri par répartition, graphes non orientés (degré, clique, degré de saturation), modèle relationnel et requêtes SQL (SELECT, WHERE, JOIN, IN, SUM).

**Précision sur les figures.** Les figures 1 (carte de pays) et 2 (graphe $G_{ex}$) sont des images du PDF, non reproduites dans le texte extrait du sujet. La matrice d'adjacence pré-remplie du Document Réponse (Q1) et les exemples numériques de l'énoncé (Q9, Q10, Q25) déterminent toutes les arêtes de $G_{ex}$ sauf deux : la présence des arêtes $\{0,3\}$ et $\{2,3\}$ ne se lit que sur la figure 2, et le texte impose seulement que l'une au moins des deux existe. Les questions de méthode sont traitées complètement ; pour Q1, Q2, Q4, Q12 et Q20, on donne la méthode, tout ce qui est déductible du texte, et l'on marque d'un point d'interrogation ce qui dépend de la figure — aucune valeur n'est inventée.

## Partie I — Des algorithmes pour colorer un graphe

**I.1 — Introduction sur un exemple**

### Q1

#### Solution

Principe : $M[i][j] = 1$ si et seulement si les sommets $i$ et $j$ sont reliés par une arête, et $M[i][j] = 0$ sinon. La matrice est symétrique ($M[i][j] = M[j][i]$) et sa diagonale est nulle (pas de boucle).

Processus de construction : on parcourt les sommets $i$ de $0$ à $n-1$ ; pour chaque sommet $i$, on lit sur le graphe la liste de ses voisins $j$ et l'on pose $M[i][j] = M[j][i] = 1$ ; toutes les autres cases valent $0$.

Application à $G_{ex}$ (les deux points d'interrogation sont les seules cases que le texte extrait ne permet pas de trancher ; elles se lisent sur la figure 2, et l'exemple de Q10 impose qu'au moins l'une des deux vaut 1) :

$$M=\begin{pmatrix}
0&1&0&?&1&0&1&1\\
1&0&1&1&0&0&0&0\\
0&1&0&?&0&0&0&0\\
?&1&?&0&1&0&0&0\\
1&0&0&1&0&1&1&1\\
0&0&0&0&1&0&1&1\\
1&0&0&0&1&1&0&1\\
1&0&0&0&1&1&1&0
\end{pmatrix}$$

### Q2

#### Solution

La liste d'adjacence de $G_{ex}$, les voisins étant listés dans l'ordre croissant :

```python
LA = [
    [1, 4, 6, 7],      # voisins de 0 (ajouter 3 si l'arête {0, 3} est sur la figure 2)
    [0, 2, 3],         # voisins de 1
    [1],               # voisins de 2 (ajouter 3 si l'arête {2, 3} est sur la figure 2)
    [1, 4],            # voisins de 3 (ajouter 0 et/ou 2 selon la figure 2)
    [0, 3, 5, 6, 7],   # voisins de 4
    [4, 6, 7],         # voisins de 5
    [0, 4, 5, 7],      # voisins de 6
    [0, 4, 5, 6]       # voisins de 7
]
```

### Q3

#### Solution

- **Matrice d'adjacence** — avantage : le test « $i$ et $j$ sont-ils voisins ? » se fait en $O(1)$ par simple lecture de $M[i][j]$ (de plus, les puissances $M^k$ dénombrent les chemins de longueur $k$). Inconvénient : la mémoire occupée est $O(n^2)$ même pour un graphe creux, et parcourir tous les voisins d'un sommet coûte $O(n)$.
- **Liste d'adjacence** — avantage : la mémoire est $O(n + m)$ où $m$ est le nombre d'arêtes, et le parcours des voisins du sommet $i$ coûte $O(\deg i)$. Inconvénient : le test d'adjacence entre $i$ et $j$ coûte $O(\deg i)$, soit $O(n)$ dans le pire des cas.

### Q4

#### Solution

Le degré de $s$ est $\deg s = \sum_{j} M[s][j] = \mathrm{len}(LA[s])$ :

| Sommet | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Degré | $4$ ou $5$ | $3$ | $1$ ou $2$ | $2$, $3$ ou $4$ | $5$ | $3$ | $4$ | $4$ |

Précisément : $\deg 0 = 4 + M[0][3]$, $\deg 2 = 1 + M[2][3]$, $\deg 3 = 2 + M[0][3] + M[2][3]$ ; les deux valeurs inconnues se lisent sur la figure 2.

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

Grâce à la condition `j > i`, chaque arête n'est examinée qu'une seule fois.

### Q7

#### Solution

La double boucle parcourt chaque arête une fois, soit un coût $O(m)$ où $m$ est le nombre d'arêtes. Dans le pire des cas (graphe complet, $m = \frac{n(n-1)}{2}$) :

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

Vérification sur l'exemple de l'énoncé : avec $C = [0,1,-1,-1,-1,-1,-1,-1]$ et $s = 2$, les voisins colorés de 2 sont {1}, donc `coul_vois = [1]`, `num_coul = 0` et $C$ devient $[0,1,0,-1,-1,-1,-1,-1]$.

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
def colorer2(LA, ordre):
    n = len(LA)
    C = [-1] * n
    for s in ordre:
        colore_sommet(C, s, LA)
    return C
```

### Q12

#### Solution

On applique `colore_sommet` aux sommets 7, 6, 5, 4, 3, 2, 1, 0 dans cet ordre. Les cinq premières couleurs sont déterminées par les seules arêtes connues : $C[7]=0$, $C[6]=1$, $C[5]=2$, $C[4]=3$, $C[3]=0$. La fin dépend de la seule arête $\{2,3\}$, lisible sur la figure 2 :

- si $\{2,3\}$ est une arête : $C[2]=1$, $C[1]=2$, $C[0]=4$, donc $C = [4,2,1,0,3,2,1,0]$ et **5 couleurs** sont utilisées ;
- si $\{2,3\}$ n'est pas une arête (auquel cas $\{0,3\}$ en est une, d'après Q10) : $C[2]=0$, $C[1]=1$, $C[0]=2$, donc $C = [2,1,0,0,3,2,1,0]$ et **4 couleurs** sont utilisées.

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
    for i in range(len(R) - 1, -1, -1):
        L.extend(R[i])
    return L
```

Vérification sur l'exemple de l'énoncé : $R = [[], [4], [0], [1,2,3], []]$, donc $L = [1,2,3,0,4]$.

### Q18

#### Solution

`degre`, `ranger` et la boucle finale parcourent chacun $O(n)$ éléments (les seaux contiennent au total $n$ sommets, et `len` est en $O(1)$) : la complexité dans le pire des cas est **linéaire** :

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

Complexité : `trier_sommets` coûte $O(n)$. Pour un sommet $s$, `colore_sommet` construit `coul_vois` en $O(\deg s)$, puis la boucle `while` itère au plus $\deg s + 1$ fois avec un test d'appartenance `in` en $O(\deg s)$ : $O((\deg s)^2)$ au pire. Au total $O\left(\sum_s (\deg s)^2\right) \leq O(n\Delta^2)$, où $\Delta$ est le degré maximal ; dans le pire des cas (graphe complet, $\Delta = n-1$) :

$$\boxed{O(n^3)}$$

(avec un ensemble `set` pour `coul_vois`, le coût par sommet tomberait à $O(\deg s)$ et le total à $O(m) = O(n^2)$).

### Q20

#### Solution

On colorie les sommets dans l'ordre décroissant de leur degré (Q17), en attribuant à chacun la plus petite couleur disponible (Q9). Les degrés étant ceux de Q4, l'ordre dépend des deux mêmes arêtes de la figure 2 ; dans tous les cas le déroulement donne une coloration en **4 couleurs** :

- si $\{0,3\}$ est une arête : $C = [0,1,0,2,1,0,2,3]$ ;
- sinon (donc si $\{2,3\}$ est une arête) : $C = [1,0,2,1,0,1,2,3]$.

Ces 4 couleurs sont optimales : la clique $\{4,5,6,7\}$ impose $n_c \geq 4$, et il n'existe pas de 5-clique (tout sommet hors de $\{4,5,6,7\}$ est non adjacent à l'un au moins de ces quatre sommets), donc $n_c = 4$.

**I.5 — Algorithme DSATUR**

### Q21

#### Solution

```python
def degre_satur(LA, s, C):
    return len(set(C[v] for v in LA[s] if C[v] != -1))
```

Ou, sans `set` : construire la liste des couleurs distinctes des voisins colorés de $s$ et renvoyer sa longueur.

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

Soit $K$ une clique de cardinal $n_c$. Deux sommets quelconques de $K$ étant adjacents, ils doivent recevoir des couleurs deux à deux distinctes : il faut donc **au moins** $n_c$ couleurs, d'où $\chi(G) \geq n_c$.

Pour la seconde inégalité : soit $s$ un sommet de $K$ ; les $n_c - 1$ autres sommets de $K$ sont des voisins de $s$, donc $n_c - 1 \leq \deg s \leq \max\{\deg u,\ u \in G\}$, d'où :

$$\boxed{n_c \leq 1 + \max\{\deg s,\ s \in G\}}$$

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
    while i >= 1:
        for K in combinations(S, i):
            if est_clique(LA, K):
                return i
        i = i - 1
    return 1
```

On essaie les tailles $i$ de $n$ à 1 ; dès qu'une combinaison de $i$ sommets forme une clique, on renvoie $i$ (c'est la plus grande, puisque les tailles sont essayées par ordre décroissant). Remarque : la recherche est exhaustive, donc exponentielle en $n$ — inutilisable sur de grands graphes.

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
SELECT Pays.nom
FROM Pays
JOIN Inclusion ON Pays.code_pays = Inclusion.code_pays
WHERE Inclusion.continent = 'Europe';
```

Ou, de façon équivalente avec une sous-requête :

```sql
SELECT nom
FROM Pays
WHERE code_pays IN (SELECT code_pays FROM Inclusion
                    WHERE continent = 'Europe');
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
SELECT nom
FROM Pays
WHERE code_pays IN (SELECT code_pays2 FROM Frontieres WHERE code_pays1 = 'F')
   OR code_pays IN (SELECT code_pays1 FROM Frontieres WHERE code_pays2 = 'F');
```

## Bilan

- **Représentations d'un graphe** : matrice d'adjacence (test d'adjacence en $O(1)$, mémoire $O(n^2)$) ou liste d'adjacence (mémoire $O(n+m)$, voisins parcourus en $O(\deg)$) — le choix dépend de la densité du graphe.
- **Validité d'une coloration** : parcourir chaque arête une seule fois, en $O(m)$, soit $O(n^2)$ dans le pire des cas (graphe complet).
- **Coloration gloutonne** : attribuer à chaque sommet la plus petite couleur absente chez ses voisins déjà colorés ; le résultat dépend beaucoup de l'ordre des sommets (comparer Q10 et Q12). Welsh-Powell : trier les sommets par degré décroissant par tri par répartition, en $O(n)$ ; DSATUR : recalculer les degrés de saturation après chaque coloration et choisir un sommet de saturation maximale, à degré maximal en cas d'égalité.
- **Minorant** : $n_c \leq \chi(G) \leq \Delta + 1$ ; la recherche de la plus grande clique par `itertools.combinations` est exhaustive (exponentielle).
- **SQL** : jointures et sous-requêtes `IN` pour relier les tables ; `SUM` pour un agrégat. Comme une frontière est stockée une seule fois avec `code_pays1 < code_pays2`, il faut tester les deux colonnes (Q30, Q31).

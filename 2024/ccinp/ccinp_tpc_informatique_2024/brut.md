# CCINP TPC — Informatique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière TPC, session 2024 (TPC5IN, durée 3 h, calculatrices interdites). Les réponses se rédigent directement sur le Document Réponse, en complétant des programmes Python et des requêtes SQL.

Le sujet comporte **deux parties indépendantes** et **31 questions** :

- **Partie I — Des algorithmes pour colorer un graphe (Q1 à Q27)** : représentations d'un graphe non orienté (matrice et liste d'adjacence), test de validité d'une coloration, algorithmes gloutons de coloration (sommets par ordre croissant, ordre arbitraire, variante de Welsh-Powell, algorithme DSATUR) et minorant du nombre de couleurs par les cliques ;
- **Partie II — Interrogation d'une base de données géographiques (Q28 à Q31)** : quatre tables (Continents, Pays, Inclusion, Frontieres) interrogées en SQL (sélection, jointure, agrégat, union).

**Notions mobilisées** : graphes non orientés, complexité temporelle, listes Python et module `itertools`, SQL (SELECT, WHERE, JOIN, SUM, IN, UNION).

**Limite de la source** : les figures 1 (carte des 8 pays) et 2 (graphe Gex) sont des images non OCRisées. Le graphe Gex utilisé ci-dessous est reconstruit à partir de la matrice d'adjacence pré-remplie du Document Réponse (présente dans le texte extrait) et des résultats annoncés dans l'énoncé (Q9 et Q10), qui contraignent les arêtes restantes ; la limite est détaillée dans la revue.

## Partie I — Des algorithmes pour colorer un graphe

### Q1
#### Solution
Pour un graphe non orienté à $n$ sommets numérotés de $0$ à $n-1$, la matrice d'adjacence $M$ est la matrice $n \times n$ définie par :

$$M[i][j] = 1 \text{ si les sommets } i \text{ et } j \text{ sont reliés par une arête, } 0 \text{ sinon}$$

Elle se construit en parcourant les arêtes du graphe : chaque arête $\{i, j\}$ fait placer un 1 en $M[i][j]$ et en $M[j][i]$. La matrice est donc **symétrique** et sa **diagonale est nulle** (pas de boucle). Pour Gex (8 sommets) :

$$M=\begin{pmatrix}
0&1&0&0&1&0&1&1\\
1&0&1&1&0&0&0&0\\
0&1&0&1&0&0&0&0\\
0&1&1&0&1&0&0&0\\
1&0&0&1&0&1&1&1\\
0&0&0&0&1&0&1&1\\
1&0&0&0&1&1&0&1\\
1&0&0&0&1&1&1&0
\end{pmatrix}$$

(les blocs pré-remplis du DR donnent les arêtes entre $\{0,1,2,3\}$ et $\{4,5,6,7\}$ et à l'intérieur de $\{4,5,6,7\}$ ; le bloc restant se lit sur la figure 2).

### Q2
#### Solution
La liste d'adjacence de Gex, voisins de chaque sommet par ordre croissant :

```python
LA = [[1, 4, 6, 7],
      [0, 2, 3],
      [1, 3],
      [1, 4],
      [0, 3, 5, 6, 7],
      [4, 6, 7],
      [0, 4, 5, 7],
      [0, 4, 5, 6]]
```

### Q3
#### Solution
- **Matrice d'adjacence** — avantage : le test « $i$ et $j$ sont-ils voisins ? » se fait en $O(1)$ par lecture de $M[i][j]$, et la symétrie du graphe se voit immédiatement ; inconvénient : la mémoire occupée est en $O(n^2)$, même pour un graphe creux (peu d'arêtes).
- **Liste d'adjacence** — avantage : la mémoire est en $O(n + m)$, proportionnelle au nombre $m$ d'arêtes, et les voisins d'un sommet sont parcourus directement ; inconvénient : le test d'adjacence « $j \in LA[i]$ » coûte $O(\deg(i))$, jusqu'à $O(n)$.

### Q4
#### Solution
Le degré de $i$ est le nombre de voisins de $i$, c'est-à-dire `len(LA[i])` :

| Sommet | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Degré | 4 | 3 | 2 | 3 | 5 | 3 | 4 | 4 |

### Q5
#### Solution
```python
def voisins(i, j, LA):
    return j in LA[i]
```

Le graphe étant non orienté, $j \in LA[i]$ équivaut à $i \in LA[j]$ ; le test `in` parcourt `LA[i]` et renvoie `True` si l'arête $\{i,j\}$ existe.

### Q6
#### Solution
```python
def coloration_valide(LA, C):
    for i in range(len(LA)):
        for j in LA[i]:
            if C[i] == C[j]:
                return False
    return True
```

On parcourt toutes les arêtes $(i, j)$ (chaque arête est examinée deux fois, une fois dans chaque sens) et l'on renvoie `False` dès qu'une arête relie deux sommets de même couleur.

### Q7
#### Solution
La boucle externe parcourt les $n$ sommets et la boucle interne parcourt les listes de voisins : chaque arête est vue deux fois, d'où un coût en $O(n + m)$, où $m$ est le nombre d'arêtes. Dans le pire des cas (graphe complet, $m = n(n-1)/2$) :

$$\boxed{\text{complexité en } O(n^2)}$$

### Q8
#### Solution
```python
C = [-1] * n
```

(ou `C = [-1 for k in range(n)]` ; `n` étant une constante déjà définie).

**I.3 — Un algorithme intuitif de coloration**

### Q9
#### Solution
```python
def colore_sommet(C, s, LA):
    # on détermine la liste des couleurs des voisins de s déjà colorés
    coul_vois = []
    for v in LA[s]:
        if C[v] != -1:
            coul_vois.append(C[v])
    # coul_vois est maintenant déterminée et on recherche la plus petite
    # couleur, notée num_coul, absente de coul_vois :
    num_coul = 0
    while num_coul in coul_vois:
        num_coul = num_coul + 1
    # la valeur num_coul trouvée devient la couleur du sommet s :
    C[s] = num_coul
```

Avec `C = [0, 1, -1, -1, -1, -1, -1, -1]`, l'appel `colore_sommet(C, 2, LA)` donne bien `C[2] = 0` (2 est voisin de 1, de couleur 1, et pas de 0).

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

Appliquée à Gex, elle renvoie bien la liste annoncée dans l'énoncé :

$$\boxed{C = [0, 1, 0, 2, 1, 0, 2, 3]}$$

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
En appliquant `colore_sommet` dans l'ordre `[7, 6, 5, 4, 3, 2, 1, 0]` :

| s coloré | C après l'étape |
|---|---|
| 7 | `[-1,-1,-1,-1,-1,-1,-1,0]` |
| 6 | `[-1,-1,-1,-1,-1,-1,1,0]` |
| 5 | `[-1,-1,-1,-1,-1,2,1,0]` |
| 4 | `[-1,-1,-1,-1,3,2,1,0]` |
| 3 | `[-1,-1,-1,0,3,2,1,0]` |
| 2 | `[-1,-1,1,0,3,2,1,0]` |
| 1 | `[-1,2,1,0,3,2,1,0]` |
| 0 | `[4,2,1,0,3,2,1,0]` |

$$\boxed{C = [4, 2, 1, 0, 3, 2, 1, 0]}$$

**5 couleurs** ont été utilisées (couleurs 0 à 4).

**I.4 — Variante de Welsh-Powell**

### Q13
#### Solution
```python
def degre(LA):
    return [len(LA[i]) for i in range(len(LA))]
```

Pour `LA = [[1,2],[0,2,3],[0,1,3],[1,2,4],[3]]`, elle renvoie bien `[2, 3, 3, 3, 1]`.

### Q14
#### Solution
```python
def init(n):
    R = []
    for i in range(n):
        R.append([])
    return R
```

`init(3)` renvoie bien `[[], [], []]`. (Ne pas écrire `R = [[]] * n`, qui créerait $n$ références vers la même liste.)

### Q15
#### Solution
```python
def ranger(LA):
    d = degre(LA)
    R = init(len(LA))
    for s in range(len(LA)):
        R[d[s]].append(s)
    return R
```

Pour l'exemple de Q13 : `ranger(LA)` renvoie bien `[[], [4], [0], [1, 2, 3], []]` (les sommets d'un même degré apparaissent par ordre croissant, puisqu'on les range par $s$ croissant).

### Q16
#### Solution
```python
def renverse(L):
    R = []
    for i in range(len(L) - 1, -1, -1):
        R.append(L[i])
    return R
```

`renverse([1, 2, 3, 4])` renvoie bien `[4, 3, 2, 1]` (on peut aussi écrire `return L[::-1]`).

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

`renverse` est appliquée à la **liste des seaux** (et non à la liste aplatie) : on lit les seaux du degré le plus grand au plus petit, en conservant l'ordre croissant des sommets à l'intérieur de chaque seau. Pour l'exemple de Q13 : `trier_sommets(LA)` renvoie bien `[1, 2, 3, 0, 4]`.

### Q18
#### Solution
`degre`, `init`, `ranger`, `renverse` et l'aplatissage parcourent chacun des listes de taille au plus $n$ (les degrés sont strictement inférieurs à $n$) : chaque étape est en $O(n)$.

$$\boxed{\text{complexité de } \texttt{trier_sommets} \text{ : } O(n) \text{ dans le pire des cas}}$$

C'est le tri par répartition (counting sort) : linéaire, contre $O(n \log n)$ pour un tri comparatif.

### Q19
#### Solution
```python
def colorer3(LA):
    n = len(LA)
    C = [-1] * n
    for s in trier_sommets(LA):
        colore_sommet(C, s, LA)
    return C
```

Complexité : le tri coûte $O(n)$ et les $n$ appels à `colore_sommet` parcourent chacun les voisins du sommet coloré, soit au total $O(m)$ ($m$ = nombre d'arêtes) :

$$\boxed{O(n + m), \text{ soit } O(n^2) \text{ dans le pire des cas (graphe complet)}}$$

### Q20
#### Solution
Degrés de Gex : `[4, 3, 2, 3, 5, 3, 4, 4]`. `trier_sommets(LA)` renvoie l'ordre `[4, 0, 6, 7, 1, 3, 5, 2]` (degré décroissant, ex-aequo par numéro croissant). Coloration pas à pas dans cet ordre :

$$\boxed{C = [1, 0, 2, 1, 0, 1, 2, 3]}$$

soit **4 couleurs** — égal au cardinal $n_c$ de la plus grande clique (Q25), donc optimal ici.

**I.5 — Algorithme DSATUR**

### Q21
#### Solution
```python
def degre_satur(LA, s, C):
    couleurs = set()
    for v in LA[s]:
        if C[v] != -1:
            couleurs.add(C[v])
    return len(couleurs)
```

Le degré de saturation de $s$ est le nombre de **couleurs différentes** déjà attribuées aux voisins de $s$ (d'où l'ensemble, pour ne pas compter deux fois la même couleur).

### Q22
#### Solution
```python
def liste_satur(LA, C):
    non_colores = [s for s in range(len(LA)) if C[s] == -1]
    dmax = max(degre_satur(LA, s, C) for s in non_colores)
    return [s for s in non_colores if degre_satur(LA, s, C) == dmax]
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
        s = max(Ls, key=lambda v: D[v])
        # coloration du sommet prioritaire
        colore_sommet(C, s, LA)
    return C
```

**I.6 — Un minorant du nombre de couleurs nécessaires**

### Q25
#### Solution
Soit $K$ une clique de taille $n_c$. Deux sommets quelconques de $K$ sont reliés par une arête, donc une coloration valide leur attribue des couleurs **deux à deux distinctes** : il faut au moins $n_c$ couleurs.

$$\boxed{\text{nombre minimum de couleurs} \geq n_c}$$

Soit maintenant $K$ une clique quelconque et $s$ un sommet de $K$. Tous les autres sommets de $K$ sont des voisins de $s$, donc $K \setminus \{s\} \subseteq \text{voisins}(s)$, d'où :

$$|K| - 1 \leq \deg(s) \leq \max\{\deg s,\ s \in G\}$$

Comme ceci vaut pour toute clique $K$ (on choisit n'importe quel $s \in K$) :

$$\boxed{n_c \leq 1 + \max\{\deg s,\ s \in G\}}$$

### Q26
#### Solution
```python
def est_clique(LA, K):
    for i in range(len(K)):
        for j in range(i + 1, len(K)):
            if K[j] not in LA[K[i]]:
                return False
    return True
```

### Q27
#### Solution
```python
from itertools import combinations

def minoration_nb_couleurs(LA):
    n = len(LA)                        # nombre de sommets du graphe
    S = [k for k in range(n)]          # liste des sommets du graphe
    i = n
    test = True
    while test:
        for K in combinations(S, i):
            if est_clique(LA, K):
                test = False
        i = i - 1
    return i + 1
```

On balaie les tailles $i$ de $n$ vers le bas ; dès qu'une combinaison de taille $i$ est une clique, `test` passe à `False`, on décrémente encore `i`, et l'on renvoie `i + 1`, c'est-à-dire la taille de la clique trouvée. Pour Gex, la fonction renvoie **4** (clique $(4, 5, 6, 7)$).

## Partie II — Interrogation d'une base de données géographiques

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

(Variante : `SELECT nom FROM Pays WHERE code_pays IN (SELECT code_pays FROM Inclusion WHERE continent = 'Europe');`.)

### Q30
#### Solution
Le pays 'France' a pour code 'F' ; une frontière de la France apparaît dans la table avec 'F' dans `code_pays1` **ou** dans `code_pays2` :

```sql
SELECT SUM(longueur) AS longueur_totale
FROM Frontieres
WHERE code_pays1 = 'F' OR code_pays2 = 'F';
```

### Q31
#### Solution
Les pays frontaliers de la France sont ceux dont le code figure de l'autre côté d'une frontière contenant 'F' :

```sql
SELECT nom
FROM Pays
WHERE code_pays IN (
    SELECT code_pays2 FROM Frontieres WHERE code_pays1 = 'F'
    UNION
    SELECT code_pays1 FROM Frontieres WHERE code_pays2 = 'F'
);
```

## Bilan

- **Représentations d'un graphe** (Q1–Q4) : matrice d'adjacence (test d'adjacence en $O(1)$, mémoire $O(n^2)$) ou liste d'adjacence (mémoire $O(n+m)$, test en $O(\deg)$). Degré = `len(LA[i])`.
- **Validité et complexité** (Q5–Q7) : on parcourt les arêtes via les listes de voisins ; `coloration_valide` coûte $O(n+m)$, soit $O(n^2)$ au pire.
- **Coloration gloutonne** (Q8–Q12) : `colore_sommet` attribue la plus petite couleur absente des voisins colorés ; `colorer1`/`colorer2` appliquent ce traitement dans un ordre donné. Le résultat dépend beaucoup de l'ordre (Q12 : 5 couleurs contre 4 pour l'ordre de Q10).
- **Welsh-Powell** (Q13–Q20) : tri par répartition des sommets par degré décroissant en $O(n)$ (`degre`, `init`, `ranger`, `renverse`, `trier_sommets`), puis coloration gloutonne ; `colorer3` coûte $O(n+m)$ au total ($O(n^2)$ au pire). Sur Gex : 4 couleurs.
- **DSATUR** (Q21–Q24) : degré de saturation = nombre de couleurs distinctes chez les voisins ; à chaque étape, on colorie un sommet non coloré de saturation maximale, ex-aequo de degré maximal (`liste_satur`, `pas_fini`, `colorer4`).
- **Minorant** (Q25–Q27) : toute clique de taille $n_c$ impose $n_c$ couleurs distinctes, d'où $\chi(G) \geq n_c$, et $n_c \leq 1 + \Delta$ ; `est_clique` teste les paires, `minoration_nb_couleurs` balaie les tailles avec `itertools.combinations`.
- **SQL** (Q28–Q31) : `SELECT ... WHERE` pour une ligne (Q28), jointure ou `IN` + sous-requête pour les pays d'un continent (Q29), agrégat `SUM` avec `OR` sur les deux colonnes de frontières (Q30), `IN` + `UNION` de deux sous-requêtes pour les voisins (Q31).
- **Limites** : figures 1 et 2 non OCRisées ; Gex reconstruit depuis la matrice pré-remplie du DR et les résultats annoncés (Q9, Q10) — voir la revue.

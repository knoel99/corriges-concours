# CCINP TSI — Informatique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c66404bd41ae1afed9a7fd2176caf088e8e8ae7c#diff-3df54c396cafc13e05c7e80a0c8eda66c258343ff1606d7418500941933e0920) |

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI, session 2024 : durée 3 heures, sans calculatrice, réponses à rendre directement sur le Document Réponse (programmes à compléter en Python, réponses SQL à rédiger). Le sujet comporte deux parties indépendantes et 31 questions.

- **Partie I (Q1 à Q27)** : coloration de graphes en Python. On représente un graphe non orienté (matrice d'adjacence, liste d'adjacence), on teste la validité d'une coloration, puis on construit plusieurs algorithmes gloutons de coloration — ordre croissant des sommets, ordre arbitraire, variante de Welsh-Powell (tri par degré décroissant), algorithme DSATUR (degré de saturation recalculé à chaque étape) — et on minore le nombre de couleurs nécessaires par la taille de la plus grande clique.
- **Partie II (Q28 à Q31)** : quatre requêtes SQL sur une base de données géographiques à quatre tables (Continents, Pays, Inclusion, Frontieres).

Notions et outils mobilisés : listes Python (construction, parcours, test d'appartenance `in`, `len`, `append`, `extend`), complexité temporelle dans le pire des cas, tri par répartition, graphes non orientés (sommet, arête, voisin, degré, clique, degré de saturation), `itertools.combinations`, modèle relationnel (clé primaire, clé étrangère) et requêtes SQL (SELECT, WHERE, JOIN, UNION, SUM).

Questions abordables à ne pas laisser passer : Q1 à Q11 (représentations et premier glouton), Q13 à Q17 (fonctions-outils du tri par répartition), Q23, Q25, Q28 à Q31. Questions plus techniques : Q7, Q18, Q19 (complexités), Q22, Q24 (DSATUR), Q27 (recherche exhaustive des cliques). Gestion du temps : la Partie I concentre la difficulté ; prévoir environ 2 h 15 pour elle et 45 min pour la Partie II.

## Partie I — Des algorithmes pour colorer un graphe

Rappel de cours : un graphe non orienté $G = (S, A)$ est défini par un ensemble de sommets $S$ et un ensemble $A$ d'arêtes. Chaque arête relie deux sommets sans distinction d'ordre. Le degré d'un sommet $s$ est le nombre de ses voisins.

Deux représentations en mémoire sont usuelles : la matrice d'adjacence $M$ ($M[i][j] = 1$ ssi $\{i,j\}$ est une arête) et la liste d'adjacence $LA$ ($LA[i]$ = liste des voisins de $i$). Une coloration attribue une couleur (un entier) à chaque sommet ; elle est valide si deux sommets adjacents n'ont jamais la même couleur.

**I.1 — Introduction sur un exemple**

### Q1

> [!INDICATION]
> Revenir à la définition d'une matrice d'adjacence : que vaut M[i][j] quand i et j ne sont pas voisins ? Que vaut la diagonale ?

> [!INDICATION]
> Pour construire la matrice, parcourir chaque sommet i et, pour chacun, la liste de ses voisins j lus sur le graphe ; la matrice obtenue doit être symétrique.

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

> [!METHODE]
> Toujours remplir une matrice d'adjacence par symétrie : poser M[i][j] et M[j][i] en même temps évite les erreurs de recopie.

### Q2

> [!INDICATION]
> Par définition, LA[i] est la liste des voisins du sommet i ; l'énoncé demande de les lister dans l'ordre croissant.

> [!INDICATION]
> Lire les voisins de chaque sommet sur le graphe, en commençant par le sommet 0.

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

> [!PIEGE]
> Ne pas oublier que le graphe est non orienté : si j est voisin de i, alors i est voisin de j (LA[i] contient j et LA[j] contient i).

### Q3

> [!INDICATION]
> Pour chaque représentation, se demander : combien coûte le test « i et j sont-ils voisins ? », combien coûte le parcours des voisins d'un sommet, et quelle mémoire est occupée en fonction du nombre n de sommets et du nombre m d'arêtes ?

#### Solution

- **Matrice d'adjacence** — avantage : le test d'adjacence se fait en $O(1)$ par simple lecture de $M[i][j]$. Inconvénient : la mémoire occupée est $O(n^2)$ même pour un graphe creux, et parcourir tous les voisins d'un sommet coûte $O(n)$.
- **Liste d'adjacence** — avantage : la mémoire est $O(n + m)$ où $m$ est le nombre d'arêtes, et le parcours des voisins du sommet `i` coûte $O(\deg i)$. Inconvénient : le test `j in LA[i]` coûte $O(\deg i)$, soit $O(n)$ dans le pire des cas.

> [!METHODE]
> Règle de choix à retenir : graphe dense → matrice d'adjacence ; graphe creux → liste d'adjacence.

### Q4

> [!INDICATION]
> Le degré d'un sommet s est le nombre de ses voisins : comment l'obtenir à partir de la matrice d'adjacence de Q1, ou directement à partir de LA ?

#### Solution

Le degré de $s$ est $\deg s = \sum_{j} M[s][j] = \mathrm{len}(LA[s])$ :

$$
\begin{array}{c|cccccccc}
\text{Sommet} & 0 & 1 & 2 & 3 & 4 & 5 & 6 & 7\\
\hline
\text{Degré} & 5 & 3 & 2 & 4 & 5 & 3 & 4 & 4
\end{array}
$$

> [!METHODE]
> La somme des degrés vaut $30$. On retrouve bien les $15$ arêtes de la figure 2, chacune comptée à ses deux extrémités.

**I.2 — Tester si une coloration est valide**

Rappel de cours : une coloration est une liste $C$ telle que $C[i]$ est la couleur du sommet $i$ ; elle est valide si deux sommets reliés par une arête n'ont jamais la même couleur. Pour la complexité, on compte les opérations élémentaires dans le pire des cas, en fonction du nombre $n$ de sommets (et éventuellement du nombre $m$ d'arêtes).

### Q5

> [!INDICATION]
> « Les sommets i et j sont reliés par une arête » se traduit comment dans une liste d'adjacence ?

#### Solution

```python
def voisins(i, j, LA):
    return j in LA[i]
```

Le graphe étant non orienté, tester `j in LA[i]` équivaut à tester `i in LA[j]`.

> [!METHODE]
> Le test `x in liste` parcourt la liste : il coûte $O(\mathrm{len}(liste))$, ici $O(\deg i)$.

### Q6

> [!INDICATION]
> Il suffit de parcourir toutes les arêtes du graphe et de vérifier la condition sur les couleurs de leurs deux extrémités. Comment énumérer chaque arête une seule fois à partir de LA ?

> [!INDICATION]
> Dès qu'une arête viole la condition, on peut conclure immédiatement (return False).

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

> [!PIEGE]
> Sans `j > i`, une coloration valide entraîne deux comparaisons de couleurs par arête. L'ordre de grandeur du coût reste le même.

### Q7

> [!INDICATION]
> Compter le nombre de tests effectués : combien d'arêtes le graphe possède-t-il au maximum quand il a n sommets ?

> [!INDICATION]
> Le pire des cas est le graphe complet : exprimer m en fonction de n, puis conclure.

#### Solution

Pour une coloration valide, la fonction parcourt les $n$ listes, même vides, et leurs $2m$ entrées, où $m$ est le nombre d'arêtes. Le coût est donc en $O(n+m)$. Un conflit peut écourter le parcours.

Le maximum est atteint sur un graphe complet dont les sommets ont tous des couleurs distinctes. Il y a alors $m = n(n-1)/2$ arêtes, d'où une complexité **quadratique** dans le pire des cas.

$$\boxed{O(n^2)}$$

> [!METHODE]
> Pour vérifier le terme en $n$, considérer un graphe sans arêtes. La boucle extérieure s'exécute encore $n$ fois.

**I.3 — Un algorithme intuitif de coloration**

L'algorithme glouton consiste à colorier les sommets un par un, en attribuant à chacun la plus petite couleur non utilisée par ses voisins déjà colorés.

### Q8

> [!INDICATION]
> Quel opérateur permet de répéter une liste à un élément ?

#### Solution

```python
C = [-1] * n
```

> [!METHODE]
> La répétition d'une liste duplique les références. Ici, l'entier partagé est immuable et l'affectation d'une couleur ne remplace que la référence de la case choisie.

### Q9

> [!INDICATION]
> Un voisin v de s est déjà coloré exactement quand C[v] vaut autre chose que -1 : commencer par constituer la liste coul_vois des couleurs de ces voisins.

> [!INDICATION]
> Pour trouver la plus petite couleur absente d'une liste, faire croître un compteur à partir de 0 tant qu'il appartient à la liste. Enfin, affecter cette couleur à C[s] (la fonction ne renvoie rien : elle modifie C en place).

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

> [!METHODE]
> Une fonction qui « ne renvoie rien mais modifie une liste » agit par effet de bord : ne pas écrire `return C`, mais bien `C[s] = num_coul`.

### Q10

> [!INDICATION]
> Réutiliser Q8 (initialisation de C) et Q9 (coloration d'un sommet) : colorer les sommets un par un, par ordre croissant de numéro.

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

> [!METHODE]
> L'énoncé autorise à utiliser les fonctions des questions précédentes même si on ne les a pas toutes implémentées : c'est le cas ici.

### Q11

> [!INDICATION]
> Même structure que Q10, mais la boucle parcourt la liste ordre donnée en argument au lieu de range(n).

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

> [!INDICATION]
> Dérouler colorer2 à la main sur Gex avec ordre = [7,6,5,4,3,2,1,0] : appliquer colore_sommet successivement à 7, 6, 5, 4, 3, 2, 1, 0 en ne regardant à chaque fois que les voisins déjà colorés.

> [!INDICATION]
> Au moment de colorer le sommet 0, relever les couleurs de ses voisins. Dans la liste renvoyée, où faut-il écrire la dernière couleur attribuée ?

#### Solution

On applique `colore_sommet` aux sommets 7, 6, 5, 4, 3, 2, 1, 0 dans cet ordre. Les quatre premiers forment une clique et reçoivent successivement 0, 1, 2 et 3. Le sommet 3 ne voit encore que la couleur 3, donc il reçoit 0. Le sommet 2, voisin de 3, reçoit 1, puis le sommet 1, voisin de 2 et de 3, reçoit 2.

Les voisins de 0 portent alors les quatre couleurs de 0 à 3. Il reçoit donc 4. En rangeant les couleurs par numéro de sommet, on obtient $C=[4,2,1,0,3,2,1,0]$, soit **5 couleurs**.

> [!METHODE]
> Morale de l'énoncé : le nombre de couleurs du glouton dépend beaucoup de l'ordre de coloration — c'est ce qui motive Welsh-Powell (I.4) puis DSATUR (I.5).

**I.4 — Variante de Welsh-Powell**

Rappel de cours : le tri par répartition (counting sort) trie des entiers compris entre 0 et $k$ en $O(n + k)$ sans comparaison : on répartit les éléments dans des seaux indicés par leur valeur, puis on relit les seaux. Ici, les « valeurs » sont les degrés des sommets.

### Q13

> [!INDICATION]
> Quelle opération sur `LA[i]` donne le nombre de voisins du sommet `i` sans parcourir leur liste ?

#### Solution

```python
def degre(LA):
    n = len(LA)
    return [len(LA[i]) for i in range(n)]
```

Vérification : pour LA = [[1,2],[0,2,3],[0,1,3],[1,2,4],[3]], on obtient [2,3,3,3,1].

### Q14

> [!INDICATION]
> Il faut n listes vides distinctes : attention à l'écueil de la liste partagée.

#### Solution

```python
def init(n):
    return [[] for i in range(n)]
```

> [!PIEGE]
> `[[]] * n` créerait $n$ références vers la même liste vide : deux « seaux » seraient alors le même objet, et tout append se répercuterait partout. Toujours utiliser une compréhension `[[] for i in range(n)]`.

### Q15

> [!INDICATION]
> Après avoir calculé `D = degre(LA)`, utiliser le degré `D[s]` pour choisir le seau où placer le sommet `s`.

#### Solution

```python
def ranger(LA):
    D = degre(LA)
    R = init(len(LA))
    for s in range(len(LA)):
        R[D[s]].append(s)
    return R
```

Vérification : pour l'exemple de Q13, R = [[], [4], [0], [1,2,3], []].

### Q16

> [!INDICATION]
> Construire une nouvelle liste R de même taille, et recopier L[i] à la position symétrique n-1-i.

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

> [!METHODE]
> `L[::-1]` (découpage avec pas -1) est la façon idiomatique de renverser une liste en Python ; l'écrire à la main n'est utile que pour l'exercice d'algorithmique.

### Q17

> [!INDICATION]
> Quel objet faut-il passer à `renverse` pour parcourir les degrés du plus grand au plus petit sans changer l'ordre des sommets de même degré ?

> [!INDICATION]
> Vérifier sur l'exemple de l'énoncé que l'ordre à l'intérieur d'un seau est conservé.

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

> [!METHODE]
> `L.extend(seau)` ajoute les sommets du seau à la fin de `L` dans leur ordre initial. Le seau reste intact.

### Q18

> [!INDICATION]
> Combien d'opérations faut-il pour calculer les degrés, puis pour remplir les seaux ?

> [!INDICATION]
> Additionner les tailles des seaux pour compter tous les éléments copiés par les appels à `extend`.

#### Solution

`degre` coûte $O(n)$ car `len` lit chaque longueur en temps constant. `init` crée les $n$ seaux, puis `ranger` effectue $n$ ajouts. `renverse` copie les $n$ références aux seaux. La boucle finale visite chaque seau une fois et copie au total $n$ sommets avec `extend`. La complexité dans le pire des cas est donc **linéaire**.

$$\boxed{O(n)}$$

C'est l'intérêt du tri par répartition : aucune comparaison entre sommets n'est effectuée.

### Q19

> [!INDICATION]
> colorer3 = initialisation de C + tri des sommets par degré décroissant (Q17) + coloration gloutonne dans cet ordre (Q9). Pour la complexité : reprendre le coût de colore_sommet pour un sommet de degré d (la boucle while et le test in sur une liste), sommer sur tous les sommets, puis conclure dans le pire des cas (graphe complet).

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

> [!PIEGE]
> Chaque test `num_coul in coul_vois` peut parcourir toute la liste. Il faut compter à la fois le nombre de tests et le coût de chacun.

### Q20

> [!INDICATION]
> Dérouler colorer3 sur Gex : calculer les degrés (Q4), les trier par ordre décroissant (Q17), puis appliquer colore_sommet dans cet ordre. Compter le nombre de couleurs utilisées.

> [!INDICATION]
> En cas d'égalité des degrés, dans quel ordre `ranger` place-t-elle les sommets dans un même seau ?

#### Solution

D'après Q4, les sommets de degré 5 sont 0 et 4, ceux de degré 4 sont 3, 6 et 7, ceux de degré 3 sont 1 et 5. Le sommet 2 est de degré 2. À degré égal, Q17 conserve l'ordre croissant des numéros.

Dans l'ordre `[0,4,3,6,7,1,5,2]`, Q9 attribue successivement les couleurs `[0,1,2,2,3,1,0,0]`. La liste renvoyée, indexée par numéro de sommet, est donc

$$\boxed{C=[0,1,0,2,1,0,2,3]}$$

Ces **4 couleurs** sont optimales puisque les quatre sommets de la clique $\{4,5,6,7\}$ doivent recevoir des couleurs distinctes.

> [!METHODE]
> Dès qu'une coloration valide utilise autant de couleurs qu'une clique compte de sommets, elle est optimale (Q25).

**I.5 — Algorithme DSATUR**

Rappel de cours : le degré de saturation d'un sommet non coloré est le nombre de couleurs différentes déjà attribuées à ses voisins. DSATUR (Brélaz, 1979) colorie à chaque tour un sommet non coloré de degré de saturation maximal — à degré maximal en cas d'égalité — en lui donnant la plus petite couleur disponible.

### Q21

> [!INDICATION]
> Quelles valeurs de `C[v]` faut-il ignorer pour ne compter que les couleurs déjà attribuées, chacune une seule fois ?

#### Solution

```python
def degre_satur(LA, s, C):
    couleurs = []
    for v in LA[s]:
        if C[v] != -1 and C[v] not in couleurs:
            couleurs.append(C[v])
    return len(couleurs)
```

> [!PIEGE]
> Ne pas compter deux fois la même couleur : c'est le nombre de couleurs distinctes qui compte, pas le nombre de voisins colorés.

### Q22

> [!INDICATION]
> Parcourir tous les sommets non colorés (C[s] == -1), calculer leur degré de saturation, et retenir ceux dont le degré de saturation est maximal. Gérer le cas d'égalité : il peut y en avoir plusieurs, d'où une liste.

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

> [!METHODE]
> Le schéma « parcours avec mise à jour d'un maximum et de la liste des égalités » est classique : initialiser dmax à -1 (aucun degré de saturation n'est négatif) et réinitialiser Ls quand un nouveau maximum est trouvé.

### Q23

> [!INDICATION]
> « La liste contient encore la valeur -1 » se teste directement avec l'opérateur d'appartenance.

#### Solution

```python
def pas_fini(C):
    return -1 in C
```

### Q24

> [!INDICATION]
> Quelles données sont fixées avant la boucle et lesquelles dépendent des couleurs déjà attribuées ? S'aider des Q8, Q13 et Q23.

> [!INDICATION]
> Partir des candidats de Q22. Parmi eux, comparer les degrés du graphe pour départager les ex æquo, puis utiliser Q9.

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

> [!METHODE]
> DSATUR raffine Welsh-Powell : au lieu de fixer l'ordre une fois pour toutes, on recalcule la priorité (degré de saturation) après chaque coloration, ce qui donne souvent la coloration optimale.

**I.6 — Un minorant du nombre de couleurs nécessaires**

Rappel de cours : une clique est un ensemble de sommets deux à deux adjacents ; $n_c$ est le cardinal de la plus grande clique. Le nombre chromatique $\chi(G)$ est le nombre minimal de couleurs d'une coloration valide. `itertools.combinations(S, i)` énumère tous les sous-ensembles de taille $i$ de la liste $S$, sous forme de tuples.

### Q25

> [!INDICATION]
> Pour la première inégalité : dans une clique de taille n_c, combien de couleurs distinctes faut-il au minimum, et pourquoi ?

> [!INDICATION]
> Pour la seconde : prendre un sommet s de la plus grande clique K et compter combien de voisins de s sont dans K.

#### Solution

Soit $K$ une clique de cardinal $n_c$. Deux sommets quelconques de $K$ étant adjacents, les couleurs des sommets de la clique sont deux à deux distinctes. Il faut donc **au moins** $n_c$ couleurs, d'où $\chi(G) \geq n_c$.

Pour un graphe non vide, soit $s$ un sommet de $K$. Ses voisins comprennent les $n_c-1$ autres sommets de la clique. Ainsi $n_c-1 \leq \deg s \leq \Delta$, où $\Delta$ est le degré maximal. On obtient bien

$$\boxed{n_c \leq 1 + \max\{\deg s,\ s \in G\}}$$

De plus, à chaque étape de Q10, les voisins déjà colorés interdisent au plus $\Delta$ couleurs. Il reste donc toujours une couleur disponible parmi les $\Delta+1$ premières, d'où $\chi(G)\leq \Delta+1$.

### Q26

> [!INDICATION]
> K est une clique si chaque paire de sommets de K est reliée par une arête : double boucle sur les indices de K et test d'adjacence avec la fonction voisins de Q5.

> [!INDICATION]
> Pour éviter de tester chaque paire deux fois, faire la seconde boucle sur les indices strictement supérieurs au premier.

#### Solution

```python
def est_clique(LA, K):
    for i in range(len(K)):
        for j in range(i + 1, len(K)):
            if not voisins(K[i], K[j], LA):
                return False
    return True
```

> [!PIEGE]
> `i` et `j` sont des positions dans le tuple. Les numéros des sommets à passer à `voisins` sont `K[i]` et `K[j]`.

### Q27

> [!INDICATION]
> Dans quel ordre essayer les tailles de cliques pour que le premier succès donne la plus grande taille possible ?

> [!INDICATION]
> Que doit valoir `test` dès qu'une clique est trouvée ? Tenir compte de la décrémentation de `i` déjà écrite dans le document réponse.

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

> [!PIEGE]
> Sur un graphe complet, le premier essai réussit. Sur un graphe sans arêtes, il faut tester tous les sous-ensembles d'au moins deux sommets, soit $2^n-n-1$ candidats. La recherche est donc exponentielle dans le pire des cas.

## Partie II — Interrogation d'une base de données géographiques

Dans `Pays`, la clé primaire `code_pays` identifie chaque pays. Les clés étrangères `Inclusion.code_pays`, `Frontieres.code_pays1` et `Frontieres.code_pays2` renvoient à cet identifiant. Dans `Frontieres`, chaque frontière n'est stockée qu'une fois, avec `code_pays1 < code_pays2`. Un pays donné peut donc apparaître dans l'une ou l'autre colonne.

### Q28

> [!INDICATION]
> Sélectionner le code_pays dans la table Pays, avec une condition WHERE sur le nom.

#### Solution

```sql
SELECT code_pays
FROM Pays
WHERE nom = 'France';
```

### Q29

> [!INDICATION]
> Les noms sont dans Pays, le continent dans Inclusion : il faut relier les deux tables par leur attribut commun code_pays (jointure), puis filtrer sur continent = 'Europe'.

#### Solution

```sql
SELECT DISTINCT Pays.nom
FROM Pays
JOIN Inclusion ON Pays.code_pays = Inclusion.code_pays
WHERE Inclusion.continent = 'Europe';
```

> [!METHODE]
> Le filtre porte sur `Inclusion.continent` et la colonne demandée est `Pays.nom`. La jointure les réunit sur une même ligne. `DISTINCT` évite de répéter un nom.

### Q30

> [!INDICATION]
> On veut la somme des longueurs : penser à l'agrégat SUM. Mais 'F' peut être dans code_pays1 ou dans code_pays2 (chaque frontière n'est stockée qu'une fois) : il faut donc une disjonction OR sur les deux colonnes.

#### Solution

Le pays 'France' (code 'F') peut apparaître dans l'une ou l'autre des deux colonnes de Frontieres :

```sql
SELECT SUM(longueur) AS longueur_totale
FROM Frontieres
WHERE code_pays1 = 'F' OR code_pays2 = 'F';
```

> [!PIEGE]
> `WHERE code_pays1 = 'F'` seul ne manquerait-il pas les frontières où la France est en deuxième position ? Toujours tester les deux colonnes à cause de la convention code_pays1 < code_pays2.

### Q31

> [!INDICATION]
> Pour chaque position possible du code 'F', identifier la colonne qui contient le code du voisin. Comment réunir les résultats des deux recherches ?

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

> [!METHODE]
> Chaque jointure associe à la frontière le nom du pays situé à l'autre extrémité. `UNION` réunit les deux listes de noms sans doublons.

## Bilan

- **Représentations d'un graphe** : matrice d'adjacence (test d'adjacence en $O(1)$, mémoire $O(n^2)$) ou liste d'adjacence (mémoire $O(n+m)$, voisins parcourus en $O(\deg)$) — le choix dépend de la densité du graphe ; la matrice est symétrique et à diagonale nulle.
- **Validité d'une coloration** — On parcourt les listes en $O(n+m)$ et on compare les couleurs au plus une fois par arête grâce à `j > i`. Le coût est en $O(n^2)$ dans le pire des cas.
- **Coloration gloutonne** : attribuer à chaque sommet la plus petite couleur absente chez ses voisins déjà colorés ; le résultat dépend beaucoup de l'ordre des sommets (comparer Q10 et Q12). Welsh-Powell : trier les sommets par degré décroissant par tri par répartition, en $O(n)$ ; DSATUR : recalculer les degrés de saturation après chaque coloration et choisir un sommet de saturation maximale, à degré maximal en cas d'égalité.
- **Pièges classiques de Python** : `[[]] * n` (liste partagée), fonction qui modifie une liste en place sans renvoyer, test `in` sur une liste en $O(\mathrm{len})$.
- **Minorant** : $n_c \leq \chi(G) \leq \Delta + 1$ ; la recherche de la plus grande clique par `itertools.combinations` est exponentielle dans le pire des cas. Une coloration en $n_c$ couleurs est optimale.
- **SQL** — Les jointures relient les tables, `SUM` additionne les longueurs et `UNION` réunit les résultats des deux requêtes. Comme une frontière est stockée une seule fois avec `code_pays1 < code_pays2`, il faut tester les deux colonnes (Q30, Q31).

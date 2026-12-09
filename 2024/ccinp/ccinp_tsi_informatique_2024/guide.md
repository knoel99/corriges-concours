# CCINP TSI — Informatique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI, session 2024 : durée 3 heures, sans calculatrice, réponses à rendre directement sur le Document Réponse (programmes à compléter en Python, réponses SQL à rédiger). Le sujet comporte deux parties indépendantes et 31 questions.

- **Partie I (Q1 à Q27)** : coloration de graphes en Python. On représente un graphe non orienté (matrice d'adjacence, liste d'adjacence), on teste la validité d'une coloration, puis on construit plusieurs algorithmes gloutons de coloration — ordre croissant des sommets, ordre arbitraire, variante de Welsh-Powell (tri par degré décroissant), algorithme DSATUR (degré de saturation recalculé à chaque étape) — et on minore le nombre de couleurs nécessaires par la taille de la plus grande clique.
- **Partie II (Q28 à Q31)** : quatre requêtes SQL sur une base de données géographiques à quatre tables (Continents, Pays, Inclusion, Frontieres).

Notions du programme mobilisées : listes Python (construction, parcours, test d'appartenance `in`, `len`, `append`, `extend`), complexité temporelle dans le pire des cas, tri par répartition, graphes non orientés (sommet, arête, voisin, degré, clique, degré de saturation), `itertools.combinations`, modèle relationnel (clé primaire, clé étrangère) et requêtes SQL (SELECT, WHERE, JOIN, IN, SUM).

Questions abordables à ne pas laisser passer : Q1 à Q11 (représentations et premier glouton), Q13 à Q17 (fonctions-outils du tri par répartition), Q23, Q25, Q28 à Q31. Questions plus techniques : Q7, Q18, Q19 (complexités), Q22, Q24 (DSATUR), Q27 (recherche exhaustive des cliques). Gestion du temps : la Partie I concentre la difficulté ; prévoir environ 2 h 15 pour elle et 45 min pour la Partie II.

**Précision sur les figures.** Les figures 1 (carte de pays) et 2 (graphe $G_{ex}$) sont des images du PDF, non reproduites dans le texte extrait du sujet. La matrice d'adjacence pré-remplie du Document Réponse (Q1) et les exemples numériques de l'énoncé (Q9, Q10, Q25) déterminent toutes les arêtes de $G_{ex}$ sauf deux : la présence des arêtes $\{0,3\}$ et $\{2,3\}$ ne se lit que sur la figure 2, et le texte impose seulement que l'une au moins des deux existe. Pour Q1, Q2, Q4, Q12 et Q20, les indications et solutions donnent la méthode et tout ce qui est déductible du texte ; les valeurs qui dépendent de la figure sont marquées d'un point d'interrogation — aucune valeur n'est inventée.

## Partie I — Des algorithmes pour colorer un graphe

Rappel de cours : un graphe non orienté $G = (S, A)$ est formé de sommets reliés deux à deux par des arêtes (non ordonnées). Le degré d'un sommet $s$ est le nombre de ses voisins. Deux représentations en mémoire sont usuelles : la matrice d'adjacence $M$ ($M[i][j] = 1$ ssi $\{i,j\}$ est une arête) et la liste d'adjacence $LA$ ($LA[i]$ = liste des voisins de $i$). Une coloration attribue une couleur (un entier) à chaque sommet ; elle est valide si deux sommets adjacents n'ont jamais la même couleur.

**I.1 — Introduction sur un exemple**

### Q1

> [!INDICATION]
> Revenir à la définition d'une matrice d'adjacence : que vaut M[i][j] quand i et j ne sont pas voisins ? Que vaut la diagonale ?

> [!INDICATION]
> Pour construire la matrice, parcourir chaque sommet i et, pour chacun, la liste de ses voisins j lus sur le graphe ; la matrice obtenue doit être symétrique.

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

> [!PIEGE]
> Ne pas oublier que le graphe est non orienté : si j est voisin de i, alors i est voisin de j (LA[i] contient j et LA[j] contient i).

### Q3

> [!INDICATION]
> Pour chaque représentation, se demander : combien coûte le test « i et j sont-ils voisins ? », combien coûte le parcours des voisins d'un sommet, et quelle mémoire est occupée en fonction du nombre n de sommets et du nombre m d'arêtes ?

#### Solution

- **Matrice d'adjacence** — avantage : le test « $i$ et $j$ sont-ils voisins ? » se fait en $O(1)$ par simple lecture de $M[i][j]$ (de plus, les puissances $M^k$ dénombrent les chemins de longueur $k$). Inconvénient : la mémoire occupée est $O(n^2)$ même pour un graphe creux, et parcourir tous les voisins d'un sommet coûte $O(n)$.
- **Liste d'adjacence** — avantage : la mémoire est $O(n + m)$ où $m$ est le nombre d'arêtes, et le parcours des voisins du sommet $i$ coûte $O(\deg i)$. Inconvénient : le test d'adjacence entre $i$ et $j$ coûte $O(\deg i)$, soit $O(n)$ dans le pire des cas.

> [!METHODE]
> Règle de choix à retenir : graphe dense → matrice d'adjacence ; graphe creux → liste d'adjacence.

### Q4

> [!INDICATION]
> Le degré d'un sommet s est le nombre de ses voisins : comment l'obtenir à partir de la matrice d'adjacence de Q1, ou directement à partir de LA ?

#### Solution

Le degré de $s$ est $\deg s = \sum_{j} M[s][j] = \mathrm{len}(LA[s])$ :

| Sommet | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Degré | $4$ ou $5$ | $3$ | $1$ ou $2$ | $2$, $3$ ou $4$ | $5$ | $3$ | $4$ | $4$ |

Précisément : $\deg 0 = 4 + M[0][3]$, $\deg 2 = 1 + M[2][3]$, $\deg 3 = 2 + M[0][3] + M[2][3]$ ; les deux valeurs inconnues se lisent sur la figure 2.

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

Grâce à la condition `j > i`, chaque arête n'est examinée qu'une seule fois (sinon, chaque arête serait vue deux fois, une fois depuis chaque extrémité).

> [!PIEGE]
> Ne pas oublier la condition `j > i` (ou une convention équivalente) : sinon le parcours reste correct mais double, ce qui fausse le compte de complexité de Q7.

### Q7

> [!INDICATION]
> Compter le nombre de tests effectués : combien d'arêtes le graphe possède-t-il au maximum quand il a n sommets ?

> [!INDICATION]
> Le pire des cas est le graphe complet : exprimer m en fonction de n, puis conclure.

#### Solution

La double boucle parcourt chaque arête une fois, soit un coût $O(m)$ où $m$ est le nombre d'arêtes. Dans le pire des cas (graphe complet, $m = \frac{n(n-1)}{2}$) :

$$\boxed{O(n^2)}$$

**I.3 — Un algorithme intuitif de coloration**

Rappel de cours : dans une liste Python, `[-1] * n` construit une liste de $n$ éléments égaux à $-1$ (la multiplication de liste duplique les références, ce qui est sans danger pour un entier, mais dangereux pour une liste). L'algorithme glouton consiste à colorier les sommets un par un, en attribuant à chacun la plus petite couleur non utilisée par ses voisins déjà colorés.

### Q8

> [!INDICATION]
> Comment construire en une instruction une liste de n éléments tous égaux à -1 ?

#### Solution

```python
C = [-1] * n
```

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

Vérification sur l'exemple de l'énoncé : avec $C = [0,1,-1,-1,-1,-1,-1,-1]$ et $s = 2$, les voisins colorés de 2 sont {1}, donc `coul_vois = [1]`, `num_coul = 0` et $C$ devient $[0,1,0,-1,-1,-1,-1,-1]$.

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
def colorer2(LA, ordre):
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
> Les cinq premiers sommets colorés (7, 6, 5, 4, 3) ne voient que des arêtes connues ; la suite dépend de la présence éventuelle de l'arête {2, 3} sur la figure 2.

#### Solution

On applique `colore_sommet` aux sommets 7, 6, 5, 4, 3, 2, 1, 0 dans cet ordre. Les cinq premières couleurs sont déterminées par les seules arêtes connues : $C[7]=0$, $C[6]=1$, $C[5]=2$, $C[4]=3$, $C[3]=0$. La fin dépend de la seule arête $\{2,3\}$, lisible sur la figure 2 :

- si $\{2,3\}$ est une arête : $C[2]=1$, $C[1]=2$, $C[0]=4$, donc $C = [4,2,1,0,3,2,1,0]$ et **5 couleurs** sont utilisées ;
- si $\{2,3\}$ n'est pas une arête (auquel cas $\{0,3\}$ en est une, d'après Q10) : $C[2]=0$, $C[1]=1$, $C[0]=2$, donc $C = [2,1,0,0,3,2,1,0]$ et **4 couleurs** sont utilisées.

> [!METHODE]
> Morale de l'énoncé : le nombre de couleurs du glouton dépend beaucoup de l'ordre de coloration — c'est ce qui motive Welsh-Powell (I.4) puis DSATUR (I.5).

**I.4 — Variante de Welsh-Powell**

Rappel de cours : le tri par répartition (counting sort) trie des entiers compris entre 0 et $k$ en $O(n + k)$ sans comparaison : on répartit les éléments dans des seaux indicés par leur valeur, puis on relit les seaux. Ici, les « valeurs » sont les degrés des sommets.

### Q13

> [!INDICATION]
> Le degré du sommet i dans une liste d'adjacence n'est autre que la longueur de LA[i] : construire la liste des len(LA[i]).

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
> R[i] doit contenir les sommets de degré i : calculer les degrés (Q13), puis répartir chaque sommet s dans le seau R[degre(s)].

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
> On veut les sommets par degré décroissant : après Q15, il suffit de relire les seaux R de l'indice le plus grand au plus petit, en vidant chacun dans une liste résultat.

> [!INDICATION]
> Vérifier sur l'exemple de l'énoncé que l'ordre à l'intérieur d'un seau est conservé.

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

> [!METHODE]
> `extend` ajoute tous les éléments d'une liste à la fin d'une autre : c'est le bon outil pour vider un seau dans le résultat.

### Q18

> [!INDICATION]
> Compter : combien d'opérations pour calculer les degrés ? pour remplir les seaux ? pour relire les seaux (au total, combien de sommets contient-on dans tous les seaux) ?

> [!INDICATION]
> Conclure que le tri par répartition est linéaire en n, quel que soit le graphe (pire cas compris).

#### Solution

`degre`, `ranger` et la boucle finale parcourent chacun $O(n)$ éléments (les seaux contiennent au total $n$ sommets, et `len` est en $O(1)$) : la complexité dans le pire des cas est **linéaire** :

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

Complexité : `trier_sommets` coûte $O(n)$. Pour un sommet $s$, `colore_sommet` construit `coul_vois` en $O(\deg s)$, puis la boucle `while` itère au plus $\deg s + 1$ fois avec un test d'appartenance `in` en $O(\deg s)$ : $O((\deg s)^2)$ au pire. Au total $O\left(\sum_s (\deg s)^2\right) \leq O(n\Delta^2)$, où $\Delta$ est le degré maximal ; dans le pire des cas (graphe complet, $\Delta = n-1$) :

$$\boxed{O(n^3)}$$

> [!PIEGE]
> Le test `num_coul in coul_vois` sur une liste n'est pas en O(1) : c'est lui qui fait passer le coût d'un sommet de O(deg) à O(deg²). Avec un ensemble (`set`), le coût par sommet tomberait à $O(\deg s)$ et le total à $O(m) = O(n^2)$.

### Q20

> [!INDICATION]
> Dérouler colorer3 sur Gex : calculer les degrés (Q4), les trier par ordre décroissant (Q17), puis appliquer colore_sommet dans cet ordre. Compter le nombre de couleurs utilisées.

> [!INDICATION]
> Pour savoir si ce nombre est optimal, penser à la clique {4,5,6,7} de Q25 et se demander si une 5-clique existe.

#### Solution

On colorie les sommets dans l'ordre décroissant de leur degré (Q17), en attribuant à chacun la plus petite couleur disponible (Q9). Les degrés étant ceux de Q4, l'ordre dépend des deux mêmes arêtes de la figure 2 ; dans tous les cas le déroulement donne une coloration en **4 couleurs** :

- si $\{0,3\}$ est une arête : $C = [0,1,0,2,1,0,2,3]$ ;
- sinon (donc si $\{2,3\}$ est une arête) : $C = [1,0,2,1,0,1,2,3]$.

Ces 4 couleurs sont optimales : la clique $\{4,5,6,7\}$ impose $n_c \geq 4$, et il n'existe pas de 5-clique (tout sommet hors de $\{4,5,6,7\}$ est non adjacent à l'un au moins de ces quatre sommets), donc $n_c = 4$.

> [!METHODE]
> Dès qu'une coloration utilise n_c couleurs, elle est optimale (Q25) : c'est le critère à retenir pour juger un résultat glouton.

**I.5 — Algorithme DSATUR**

Rappel de cours : le degré de saturation d'un sommet non coloré est le nombre de couleurs différentes déjà attribuées à ses voisins. DSATUR (Brélaz, 1979) colorie à chaque tour un sommet non coloré de degré de saturation maximal — à degré maximal en cas d'égalité — en lui donnant la plus petite couleur disponible.

### Q21

> [!INDICATION]
> Le degré de saturation de s est le nombre de couleurs distinctes parmi les C[v] pour v voisin de s et C[v] != -1. Penser à éliminer les doublons (set) avant de compter.

#### Solution

```python
def degre_satur(LA, s, C):
    return len(set(C[v] for v in LA[s] if C[v] != -1))
```

Ou, sans `set` : construire la liste des couleurs distinctes des voisins colorés de $s$ (en n'ajoutant une couleur que si elle n'y est pas déjà) et renvoyer sa longueur.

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
> Compléter le squelette du DR : n = len(LA), D = degre(LA), C = [-1]*n, et la boucle while porte sur pas_fini(C).

> [!INDICATION]
> Dans la boucle : Ls = liste_satur(LA, C) ; en cas d'égalité, choisir dans Ls le sommet de degré maximal (parcours de Ls en comparant D[v]) ; puis colorier ce sommet avec colore_sommet.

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

Rappel de cours : une clique est un ensemble de sommets deux à deux adjacents ; $n_c$ est le cardinal de la plus grande clique. Le nombre chromatique $\chi(G)$ est le nombre minimal de couleurs d'une coloration valide. On a toujours $n_c \leq \chi(G) \leq \Delta + 1$. `itertools.combinations(S, i)` énumère tous les sous-ensembles de taille $i$ de la liste $S$, sous forme de tuples.

### Q25

> [!INDICATION]
> Pour la première inégalité : dans une clique de taille n_c, combien de couleurs distinctes faut-il au minimum, et pourquoi ?

> [!INDICATION]
> Pour la seconde : prendre un sommet s de la plus grande clique K et compter combien de voisins de s sont dans K.

#### Solution

Soit $K$ une clique de cardinal $n_c$. Deux sommets quelconques de $K$ étant adjacents, ils doivent recevoir des couleurs deux à deux distinctes : il faut donc **au moins** $n_c$ couleurs, d'où $\chi(G) \geq n_c$.

Pour la seconde inégalité : soit $s$ un sommet de $K$ ; les $n_c - 1$ autres sommets de $K$ sont des voisins de $s$, donc $n_c - 1 \leq \deg s \leq \max\{\deg u,\ u \in G\}$, d'où :

$$\boxed{n_c \leq 1 + \max\{\deg s,\ s \in G\}}$$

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
> Ne pas oublier que K est un tuple (produit de combinations) : on y accède par indices, K[i], et non par parcours direct des paires.

### Q27

> [!INDICATION]
> Principe : essayer les tailles i de n à 1 ; pour chaque taille, énumérer les combinaisons de i sommets avec combinations(S, i) et tester est_clique ; renvoyer le premier i trouvé (le plus grand, puisque les tailles sont essayées par ordre décroissant).

> [!INDICATION]
> Compléter le squelette du DR : n = len(LA), S = [k for k in range(n)], i = n, puis décrémenter i tant qu'aucune clique de taille i n'a été trouvée.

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

On essaie les tailles $i$ de $n$ à 1 ; dès qu'une combinaison de $i$ sommets forme une clique, on renvoie $i$ (c'est la plus grande, puisque les tailles sont essayées par ordre décroissant).

> [!PIEGE]
> La recherche est exhaustive : elle énumère $\binom{n}{i}$ combinaisons, donc elle est exponentielle en $n$ — inutilisable sur de grands graphes. C'est un minorant théorique, pas un algorithme industriel.

## Partie II — Interrogation d'une base de données géographiques

Rappel de cours : dans le modèle relationnel, chaque table a une clé primaire (ici `code_pays` dans Pays) et des clés étrangères (dans Inclusion et Frontieres) qui référencent cette clé. Syntaxe SQL utile ici : `SELECT ... FROM ... WHERE ...` ; jointure `FROM A JOIN B ON A.cle = B.cle` ; sous-requête avec `IN (SELECT ...)` ; agrégat `SUM(colonne)`. Attention : dans Frontieres, chaque frontière n'est stockée qu'une fois, avec `code_pays1 < code_pays2` — un pays donné peut donc apparaître dans l'une ou l'autre colonne.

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

> [!METHODE]
> Jointure et sous-requête IN sont interchangeables ici ; la sous-requête est souvent plus lisible quand la condition porte sur une seule table.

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
> Les pays frontaliers de 'F' sont ceux dont le code apparaît dans l'autre colonne d'une ligne de Frontieres où 'F' figure : deux sous-requêtes IN, une par colonne, reliées par OR.

#### Solution

```sql
SELECT nom
FROM Pays
WHERE code_pays IN (SELECT code_pays2 FROM Frontieres WHERE code_pays1 = 'F')
   OR code_pays IN (SELECT code_pays1 FROM Frontieres WHERE code_pays2 = 'F');
```

> [!METHODE]
> On peut aussi écrire la requête avec deux jointures et DISTINCT ; la version par sous-requêtes IN évite les doublons et reflète bien la structure « l'autre extrémité de la frontière ».

## Bilan

- **Représentations d'un graphe** : matrice d'adjacence (test d'adjacence en $O(1)$, mémoire $O(n^2)$) ou liste d'adjacence (mémoire $O(n+m)$, voisins parcourus en $O(\deg)$) — le choix dépend de la densité du graphe ; la matrice est symétrique et à diagonale nulle.
- **Validité d'une coloration** : parcourir chaque arête une seule fois (condition `j > i`), en $O(m)$, soit $O(n^2)$ dans le pire des cas (graphe complet).
- **Coloration gloutonne** : attribuer à chaque sommet la plus petite couleur absente chez ses voisins déjà colorés ; le résultat dépend beaucoup de l'ordre des sommets (comparer Q10 et Q12). Welsh-Powell : trier les sommets par degré décroissant par tri par répartition, en $O(n)$ ; DSATUR : recalculer les degrés de saturation après chaque coloration et choisir un sommet de saturation maximale, à degré maximal en cas d'égalité.
- **Pièges classiques de Python** : `[[]] * n` (liste partagée), fonction qui modifie une liste en place sans renvoyer, test `in` sur une liste en $O(\mathrm{len})$.
- **Minorant** : $n_c \leq \chi(G) \leq \Delta + 1$ ; la recherche de la plus grande clique par `itertools.combinations` est exhaustive (exponentielle). Une coloration en $n_c$ couleurs est optimale.
- **SQL** : jointures et sous-requêtes `IN` pour relier les tables ; `SUM` pour un agrégat. Comme une frontière est stockée une seule fois avec `code_pays1 < code_pays2`, il faut tester les deux colonnes (Q30, Q31).

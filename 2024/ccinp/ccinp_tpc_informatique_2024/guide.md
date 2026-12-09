# CCINP TPC — Informatique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière TPC, session 2024 (TPC5IN, **durée 3 h**, **calculatrices interdites**). Particularité de cette épreuve : on répond **directement sur le Document Réponse**, en complétant des squelettes de fonctions Python et en écrivant des requêtes SQL — il n'y a presque rien à rédiger en français, mais chaque programme doit être exact et complet. L'énoncé autorise à utiliser les fonctions des questions précédentes même si on ne les a pas toutes implémentées : ne pas bloquer sur une question de code.

**Découpage et notions mobilisées** — deux parties indépendantes, 31 questions :

- **Partie I — Des algorithmes pour colorer un graphe (Q1–Q27)** : représentations d'un graphe non orienté (matrice d'adjacence Q1, liste d'adjacence Q2), complexité (Q3, Q7, Q18, Q19), validité d'une coloration (Q5–Q7), coloration gloutonne « plus petite couleur disponible » dans un ordre imposé (Q8–Q12), variante de Welsh-Powell avec tri par répartition (Q13–Q20), algorithme DSATUR (Q21–Q24), minorant par les cliques (Q25–Q27). Notions Python : listes, test d'appartenance `in`, compréhensions, `itertools.combinations` ; notions de graphes : degré, clique, degré de saturation.
- **Partie II — Base de données géographiques (Q28–Q31)** : schéma relationnel à quatre tables (Continents, Pays, Inclusion, Frontieres) et requêtes SQL : projection/filtre (Q28), jointure ou sous-requête avec `IN` (Q29), agrégat `SUM` (Q30), union de sous-requêtes (Q31).

**Difficulté et gestion du temps** : 3 h pour 31 questions, soit environ 6 minutes par question. La Partie I est très guidée (les fonctions intermédiaires sont réutilisées) ; les questions de « trace » (Q12, Q20) rapportent vite si on applique proprement la fonction de coloration. La Partie II est courte : quatre requêtes SQL directes. **Questions abordables à ne pas manquer** : Q5–Q6 (code immédiat), Q8, Q13–Q16 (fonctions d'une ligne), Q23, Q28–Q31 (SQL), Q25 (preuve de cours courte). **Questions qui demandent du soin** : Q9 (compléter `colore_sommet`), Q17 (`trier_sommets` avec `ranger` et `renverse`), Q24 et Q27 (compléter des squelettes à trous).

**Limite de la source** : les figures 1 (carte des 8 pays) et 2 (graphe Gex) sont des images non OCRisées dans le texte extrait. Le graphe Gex est reconstruit à partir de la matrice d'adjacence **pré-remplie du Document Réponse** (présente dans le texte) et des résultats annoncés dans l'énoncé (exemples des Q9 et Q10) ; la limite et le choix retenu sont signalés dans la revue.

## Partie I — Des algorithmes pour colorer un graphe

Cette partie fait manipuler un graphe non orienté Gex à 8 sommets sous deux représentations, puis construit plusieurs algorithmes gloutons de coloration et un minorant du nombre de couleurs. **Rappel de cours** : un graphe non orienté est un ensemble de sommets reliés deux à deux par des arêtes (non orientées) ; le degré d'un sommet est son nombre de voisins ; une coloration valide attribue une couleur à chaque sommet de sorte que deux sommets voisins aient des couleurs différentes. Côté Python : `j in L` teste l'appartenance à une liste en parcourant la liste ; `len(L)` donne sa taille ; une compréhension `[f(x) for x in L]` construit une liste.

### Q1
> [!INDICATION]
> Rappeler la définition : M[i][j] vaut 1 exactement quand i et j sont reliés par une arête. Quelles propriétés de M en découlent (symétrie, diagonale) ?

> [!INDICATION]
> Pour remplir M : partir des arêtes du graphe. Les blocs pré-remplis du DR donnent les arêtes entre {0,1,2,3} et {4,5,6,7} et à l'intérieur de {4,5,6,7} ; le bloc restant se lit sur la figure 2 (graphe Gex).

#### Solution
Pour un graphe non orienté à $n$ sommets numérotés de $0$ à $n-1$, la matrice d'adjacence $M$ est la matrice $n \times n$ définie par :

$$M[i][j] = 1 \text{ si les sommets } i \text{ et } j \text{ sont reliés par une arête, } 0 \text{ sinon}$$

Chaque arête $\{i, j\}$ fait placer un 1 en $M[i][j]$ **et** en $M[j][i]$ : la matrice est **symétrique**, et sa **diagonale est nulle** (pas de boucle). Pour Gex (8 sommets) :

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

> [!METHODE]
> Matrice d'adjacence d'un graphe non orienté : symétrique, diagonale nulle, un 1 par arête placée aux deux positions symétriques.

### Q2
> [!INDICATION]
> LA[i] est la liste des voisins de i. Comment la construire à partir de la matrice M de Q1 (ou directement du graphe) ? Dans quel ordre sont listés les voisins ?

#### Solution
En lisant les 1 de chaque ligne de $M$ (ou les arêtes du graphe), voisins par ordre croissant :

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

> [!PIEGE]
> Ne pas oublier la convention de l'énoncé : les voisins sont listés dans l'ordre croissant — ne pas recopier les arêtes dans l'ordre de lecture du graphe.

### Q3
> [!INDICATION]
> Pour chaque représentation, penser à deux critères : l'occupation mémoire (en fonction de n et du nombre d'arêtes m) et le coût du test « i et j sont-ils voisins ? ».

#### Solution
- **Matrice d'adjacence** — avantage : test d'adjacence en $O(1)$ (lecture de $M[i][j]$) ; inconvénient : mémoire en $O(n^2)$ même si le graphe est creux.
- **Liste d'adjacence** — avantage : mémoire en $O(n + m)$, et parcours direct des voisins de chaque sommet ; inconvénient : le test « $j \in LA[i]$ » coûte $O(\deg(i))$, jusqu'à $O(n)$.

### Q4
> [!INDICATION]
> Le degré de i est le nombre de voisins de i. Comment l'obtenir à partir de LA ?

#### Solution
`degre(i) = len(LA[i])` :

| Sommet | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Degré | 4 | 3 | 2 | 3 | 5 | 3 | 4 | 4 |

### Q5
> [!INDICATION]
> « i et j sont reliés par une arête » se teste directement avec l'appartenance à la liste d'adjacence. Le graphe est non orienté : dans quelle liste suffit-il de chercher ?

#### Solution
```python
def voisins(i, j, LA):
    return j in LA[i]
```

Le graphe étant non orienté, $j \in LA[i]$ équivaut à $i \in LA[j]$ ; `in` renvoie `True` si l'arête $\{i,j\}$ existe, `False` sinon.

### Q6
> [!INDICATION]
> Parcourir toutes les arêtes du graphe grâce aux listes d'adjacence (double boucle : i, puis j dans LA[i]) et comparer C[i] et C[j]. Dès qu'une arête relie deux sommets de même couleur, la coloration est invalide.

> [!INDICATION]
> Penser au return False immédiat (inutile de continuer) et au return True final si aucune arête conflictuelle.

#### Solution
```python
def coloration_valide(LA, C):
    for i in range(len(LA)):
        for j in LA[i]:
            if C[i] == C[j]:
                return False
    return True
```

> [!METHODE]
> Pour tester une propriété « pour toute arête… », itérer `for i ... for j in LA[i]` : chaque arête est parcourue (deux fois, une fois par extrémité, ce qui ne change pas la complexité).

### Q7
> [!INDICATION]
> Compter les itérations de la double boucle de Q6 : boucle sur les n sommets + parcours de toutes les listes de voisins. Chaque arête est vue combien de fois ? Quel est le pire cas (graphe complet) ?

#### Solution
La double boucle examine chaque arête deux fois (une fois dans chaque sens) : coût $O(n + m)$ avec $m$ = nombre d'arêtes. Dans le pire des cas, le graphe est complet ($m = n(n-1)/2$) :

$$\boxed{\text{complexité dans le pire des cas : } O(n^2)}$$

### Q8
> [!INDICATION]
> Créer une liste de n éléments tous égaux à −1 : penser à la multiplication d'une liste par un entier, ou à une compréhension. (n est une constante déjà définie.)

#### Solution
```python
C = [-1] * n
```

ou `C = [-1 for k in range(n)]`.

**I.3 — Un algorithme intuitif de coloration**

Rappel : dans cette partie, `C[i] = -1` signifie « sommet i pas encore coloré » ; `colore_sommet` modifie `C` en place (elle ne renvoie rien).

### Q9
> [!INDICATION]
> Première étape du squelette : remplir coul_vois avec les couleurs des voisins de s **qui sont déjà colorés** (C[v] différent de −1).

> [!INDICATION]
> Deuxième étape : trouver la plus petite couleur absente de coul_vois. Une boucle while qui incrémente un compteur convient (coul_vois peut contenir des doublons, ce n'est pas gênant).

> [!INDICATION]
> Dernière étape : affecter cette couleur à C[s]. Vérifier sur l'exemple de l'énoncé : colore_sommet(C, 2, LA) avec C = [0,1,-1,...] doit donner C[2] = 0.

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

Avec `C = [0, 1, -1, -1, -1, -1, -1, -1]`, les voisins de 2 sont 1 et 3 ; seul 1 est coloré (couleur 1), donc `coul_vois = [1]`, `num_coul = 0`, et `C` devient `[0, 1, 0, -1, -1, -1, -1, -1]`.

> [!PIEGE]
> Ne pas oublier le test `C[v] != -1` : un voisin non coloré n'apporte aucune couleur interdite. Et la fonction **modifie C en place** : pas de return.

### Q10
> [!INDICATION]
> colorer1 = initialiser C à n fois −1, puis appeler colore_sommet pour chaque sommet s = 0, 1, …, n−1 (ordre croissant), et renvoyer C.

#### Solution
```python
def colorer1(LA):
    n = len(LA)
    C = [-1] * n
    for s in range(n):
        colore_sommet(C, s, LA)
    return C
```

Sur Gex, elle renvoie la liste annoncée :

$$\boxed{C = [0, 1, 0, 2, 1, 0, 2, 3]}$$

> [!METHODE]
> Algorithme glouton (first-fit) : colorier chaque sommet, dans un certain ordre, avec la plus petite couleur non utilisée par ses voisins déjà colorés.

### Q11
> [!INDICATION]
> Même squelette que colorer1, mais la boucle parcourt la liste ordre passée en argument (et non range(n)).

#### Solution
```python
def colorer2(ordre, LA):
    n = len(LA)
    C = [-1] * n
    for s in ordre:
        colore_sommet(C, s, LA)
    return C
```

Ainsi `colorer2([0, 2, 4, 6, 1, 3, 5, 7], LA)` colorie d'abord 0, puis 2, 4, 6, etc.

### Q12
> [!INDICATION]
> Appliquer colore_sommet pas à pas dans l'ordre [7, 6, 5, 4, 3, 2, 1, 0], en notant C après chaque étape (les voisins déjà colorés de chaque sommet se lisent dans LA).

> [!INDICATION]
> Le nombre de couleurs utilisées est le nombre de valeurs distinctes de C, soit max(C) + 1.

#### Solution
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

$$\boxed{C = [4, 2, 1, 0, 3, 2, 1, 0] \quad \text{et} \quad 5 \text{ couleurs}}$$

> [!PIEGE]
> L'ordre de coloration change beaucoup le résultat : ici 5 couleurs, contre 4 avec l'ordre croissant de Q10. C'est l motivación de la suite (mieux choisir l'ordre).

**I.4 — Variante de Welsh-Powell**

Rappel : l'idée est de colorier les sommets par **ordre décroissant de degré**. Comme les degrés sont des entiers entre 0 et n−1, on peut les trier en temps linéaire par **tri par répartition** (counting sort) : un seau par degré, puis lecture des seaux du plus grand au plus petit.

### Q13
> [!INDICATION]
> Le degré de i est len(LA[i]). Construire la liste des degrés par compréhension.

#### Solution
```python
def degre(LA):
    return [len(LA[i]) for i in range(len(LA))]
```

Exemple : `LA = [[1,2],[0,2,3],[0,1,3],[1,2,4],[3]]` donne `[2, 3, 3, 3, 1]`.

### Q14
> [!INDICATION]
> Renvoyer une liste de n listes vides. Attention à ne pas créer n fois la même liste (piège de la multiplication [[]] * n).

#### Solution
```python
def init(n):
    R = []
    for i in range(n):
        R.append([])
    return R
```

`init(3)` renvoie `[[], [], []]`.

> [!PIEGE]
> `R = [[]] * n` fabriquerait n références vers **la même** liste vide : `R[0].append(1)` modifierait aussi `R[1]`. Utiliser une compréhension `[[] for i in range(n)]` ou la boucle ci-dessus.

### Q15
> [!INDICATION]
> R[i] doit contenir les sommets de degré i. En déduire : calculer les degrés, créer un seau par degré avec init, puis ranger chaque sommet s dans le seau R[degre(s)]. Dans quel ordre rangé-je les sommets d'un même degré ?

#### Solution
```python
def ranger(LA):
    d = degre(LA)
    R = init(len(LA))
    for s in range(len(LA)):
        R[d[s]].append(s)
    return R
```

En parcourant `s` par ordre croissant, les sommets d'un même seau sont rangés par ordre croissant : pour l'exemple de Q13, `ranger(LA)` renvoie `[[], [4], [0], [1, 2, 3], []]`.

### Q16
> [!INDICATION]
> Construire une nouvelle liste en lisant L de droite à gauche : boucle sur les indices décroissants, ou slicing.

#### Solution
```python
def renverse(L):
    R = []
    for i in range(len(L) - 1, -1, -1):
        R.append(L[i])
    return R
```

`renverse([1, 2, 3, 4])` renvoie `[4, 3, 2, 1]` (équivalent : `return L[::-1]`).

### Q17
> [!INDICATION]
> ranger(LA) renvoie les seaux triés par degré croissant. Pour obtenir les sommets par degré décroissant, lire les seaux à l'envers — appliquer renverse à la liste des seaux — puis aplatir.

> [!INDICATION]
> Vérifier sur l'exemple de Q13 : le résultat doit être [1, 2, 3, 0, 4] (degrés 3, 3, 3, 2, 1, ex-aequo par numéro croissant).

#### Solution
```python
def trier_sommets(LA):
    R = ranger(LA)
    L = []
    for seau in renverse(R):
        L.extend(seau)
    return L
```

> [!PIEGE]
> C'est `renverse(R)` (la liste des seaux) qu'il faut inverser, pas la liste aplatie : renverse([4, 0, 1, 2, 3]) donnerait [3, 2, 1, 0, 4], qui inverse aussi l'ordre à l'intérieur des ex-aequo. L'ordre attendu conserve les sommets d'un même degré par numéro croissant.

### Q18
> [!INDICATION]
> Évaluer le coût de chaque étape de trier_sommets (degre, ranger, renverse, aplatissage) : chacune parcourt des listes de taille au plus n. Quel tri obtient-on, et en quel temps ?

#### Solution
Toutes les étapes sont linéaires en $n$ (les degrés sont des entiers strictement inférieurs à $n$, donc les seaux tiennent dans une liste de taille $n$) :

$$\boxed{\texttt{trier_sommets} \text{ : } O(n) \text{ dans le pire des cas}}$$

C'est le **tri par répartition** : linéaire, meilleur que le $O(n \log n)$ d'un tri comparatif — c'est pourquoi l'énoncé le privilégie pour trier des degrés.

### Q19
> [!INDICATION]
> colorer3 reprend le squelette de colorer2, mais l'ordre de coloration est trier_sommets(LA).

> [!INDICATION]
> Complexité : coût du tri + somme des coûts des n appels à colore_sommet. Chacun parcourt les voisins du sommet traité : au total, que vaut la somme des degrés ?

#### Solution
```python
def colorer3(LA):
    n = len(LA)
    C = [-1] * n
    for s in trier_sommets(LA):
        colore_sommet(C, s, LA)
    return C
```

Le tri coûte $O(n)$ ; les $n$ colorations parcourent au total chaque arête un nombre borné de fois, soit $O(m)$ avec $m$ = nombre d'arêtes :

$$\boxed{O(n + m), \text{ soit } O(n^2) \text{ dans le pire des cas}}$$

### Q20
> [!INDICATION]
> Calculer les degrés de Gex (Q4), en déduire l'ordre de trier_sommets (degré décroissant, ex-aequo par numéro croissant), puis appliquer colore_sommet pas à pas dans cet ordre en suivant C.

#### Solution
Degrés `[4, 3, 2, 3, 5, 3, 4, 4]` ; ordre de coloration `[4, 0, 6, 7, 1, 3, 5, 2]`. Coloration pas à pas :

$$\boxed{C = [1, 0, 2, 1, 0, 1, 2, 3]}$$

soit **4 couleurs** — égal au cardinal de la plus grande clique de Gex (Q25), donc ici optimal.

> [!METHODE]
> Welsh-Powell = glouton + ordre de degré décroissant. Mieux que l'ordre arbitraire, mais pas toujours optimal : d'où DSATUR.

**I.5 — Algorithme DSATUR**

Rappel : le **degré de saturation** d'un sommet non coloré est le nombre de couleurs différentes déjà attribuées à ses voisins ; il évolue à chaque coloration. DSATUR (Brélaz, 1979) recalcule la priorité **après chaque sommet coloré** : à chaque étape, on colorie un sommet non coloré de saturation maximale, ex-aequo de degré maximal, avec la plus petite couleur disponible.

### Q21
> [!INDICATION]
> Parcourir les voisins v de s ; ne garder que ceux qui sont colorés (C[v] ≠ −1) ; compter les couleurs **différentes** (utiliser un set pour éliminer les doublons) et renvoyer le cardinal.

#### Solution
```python
def degre_satur(LA, s, C):
    couleurs = set()
    for v in LA[s]:
        if C[v] != -1:
            couleurs.add(C[v])
    return len(couleurs)
```

> [!PIEGE]
> Deux voisins de même couleur ne comptent qu'une fois : d'où l'ensemble. Compter `len([C[v] for v in LA[s] if C[v] != -1])` compterait les doublons.

### Q22
> [!INDICATION]
> Lister les sommets non colorés (C[s] == −1), calculer leur degré de saturation, trouver le max, et ne renvoyer que ceux qui l'atteignent.

> [!INDICATION]
> L'énoncé garantit qu'il reste au moins un sommet non coloré : le max existe. La réponse est une liste (plusieurs ex-aequo possibles).

#### Solution
```python
def liste_satur(LA, C):
    non_colores = [s for s in range(len(LA)) if C[s] == -1]
    dmax = max(degre_satur(LA, s, C) for s in non_colores)
    return [s for s in non_colores if degre_satur(LA, s, C) == dmax]
```

### Q23
> [!INDICATION]
> « La liste contient-elle encore un −1 ? » se teste avec l'opérateur d'appartenance.

#### Solution
```python
def pas_fini(C):
    return -1 in C
```

### Q24
> [!INDICATION]
> Compléter le squelette : n = nombre de sommets, D = liste des degrés, C = liste de −1. Tant que pas_fini(C) : Ls = liste_satur(LA, C) ; en cas d'égalité, choisir dans Ls le sommet de degré maximal ; puis le colorier avec colore_sommet.

> [!INDICATION]
> Pour « choisir dans Ls le sommet de degré maximal », utiliser max avec une key sur D.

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

> [!METHODE]
> DSATUR en trois briques réutilisées : `pas_fini` (boucle), `liste_satur` (priorité = saturation max), `max(..., key=degré)` (départage), `colore_sommet` (affectation de la couleur). C'est le schéma général d'un algorithme glouton avec priorité recalculée.

**I.6 — Un minorant du nombre de couleurs nécessaires**

Rappel : un sous-ensemble K de sommets est une **clique** si deux sommets quelconques de K sont reliés par une arête ; $n_c$ est le cardinal de la plus grande clique.

### Q25
> [!INDICATION]
> Pour la première inégalité : que vaut une coloration valide restreinte à une clique de taille nc (deux sommets quelconques de la clique sont voisins) ?

> [!INDICATION]
> Pour la seconde : prendre une clique K quelconque et un sommet s de K. Que peut-on dire de K \ {s} par rapport aux voisins de s ? Majorer |K| par deg(s) + 1, puis conclure.

#### Solution
Soit $K$ une clique de taille $n_c$ : deux sommets quelconques de $K$ étant adjacents, une coloration valide leur attribue des couleurs deux à deux distinctes, donc il faut au moins $n_c$ couleurs :

$$\boxed{\text{nombre minimum de couleurs} \geq n_c}$$

Soit $K$ une clique quelconque et $s \in K$ : tous les autres sommets de $K$ sont des voisins de $s$, donc $K \setminus \{s\} \subseteq \text{voisins}(s)$ et :

$$|K| - 1 \leq \deg(s) \leq \max\{\deg s,\ s \in G\}$$

Valable pour toute clique $K$, d'où en passant au maximum :

$$\boxed{n_c \leq 1 + \max\{\deg s,\ s \in G\}}$$

### Q26
> [!INDICATION]
> K est une clique si chaque paire (K[i], K[j]) avec j > i est une arête. Double boucle sur les paires, test d'adjacence avec l'appartenance à LA.

#### Solution
```python
def est_clique(LA, K):
    for i in range(len(K)):
        for j in range(i + 1, len(K)):
            if K[j] not in LA[K[i]]:
                return False
    return True
```

> [!METHODE]
> Tester « toute paire vérifie P » : double boucle avec j > i (chaque paire une seule fois) ; return False dès qu'un couple contredit, return True à la fin.

### Q27
> [!INDICATION]
> On balaie les tailles i de n vers le bas ; pour chaque taille, combinations(S, i) énumère toutes les combinaisons de i sommets ; dès qu'une combinaison est une clique (est_clique), on a trouvé nc. Remplir le squelette en conséquence (i = n au départ, test = True, i = i − 1 après chaque balayage).

> [!INDICATION]
> Attention au return final du squelette : après la boucle, i a été décrémenté une fois de plus que la taille trouvée — le return vaut donc i + 1.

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

Pour Gex, la plus grande clique est $(4, 5, 6, 7)$ : la fonction renvoie **4**. Si une coloration utilise exactement $n_c$ couleurs, elle est optimale.

> [!PIEGE]
> Le `i = i - 1` s'exécute aussi après la découverte d'une clique (il est hors du for, dans le while) : d'où le `return i + 1` et non `return i`.

#### Compléments de cours — Partie I (graphes, complexité, coloration)

**Représentations d'un graphe non orienté.** Matrice d'adjacence $M$ ($M[i][j] = 1$ ssi arête $\{i,j\}$, symétrique, diagonale nulle) : test d'adjacence en $O(1)$, mémoire $O(n^2)$. Liste d'adjacence $LA$ ($LA[i]$ = voisins de $i$) : mémoire $O(n+m)$, test d'adjacence en $O(\deg(i))$, parcours des voisins direct. Le degré de $i$ est `len(LA[i])` ; la somme des degrés vaut $2m$.

**Complexité.** Parcourir `for i in range(n): for j in LA[i]: …` coûte $O(n + m)$ (chaque arête vue deux fois) ; pire cas $O(n^2)$ (graphe complet). Le tri par répartition (counting sort) trie n entiers bornés par n en $O(n)$ : un seau par valeur, remplissage en parcourant les éléments, lecture des seaux par valeur croissante (ou décroissante en inversant la liste des seaux).

**Coloration gloutonne (first-fit).** `colore_sommet(C, s, LA)` donne à $s$ la plus petite couleur non utilisée par ses voisins déjà colorés. Appliqué dans un ordre fixé (`colorer1` : ordre croissant ; `colorer2` : ordre arbitraire ; `colorer3` : degré décroissant, Welsh-Powell), le nombre de couleurs dépend de l'ordre. DSATUR (`colorer4`) choisit à chaque étape un sommet non coloré de **degré de saturation** maximal (nombre de couleurs distinctes parmi ses voisins colorés), ex-aequo de degré maximal.

**Cliques et minorant.** Une clique de taille $n_c$ impose $n_c$ couleurs distinctes, donc $\chi(G) \geq n_c$ ; et $n_c \leq \Delta + 1$ où $\Delta$ est le degré maximal (tout sommet d'une clique a au moins $|K|-1$ voisins dans la clique). `minoration_nb_couleurs` énumère les combinaisons de sommets par taille décroissante (`itertools.combinations`) jusqu'à trouver une clique.

## Partie II — Interrogation d'une base de données géographiques

Quatre tables (annexe 1) : **Continents**(nom, surface), **Pays**(nom, code_pays, capitale, population), **Inclusion**(code_pays, continent), **Frontieres**(code_pays1, code_pays2, longueur) avec `code_pays1 < code_pays2` (ordre lexicographique), donc chaque frontière n'apparaît qu'une fois. **Rappel de cours SQL** : `SELECT ... FROM ... WHERE ...` (projection + filtre) ; jointure `FROM A JOIN B ON A.cle = B.cle` ; sous-requête avec `IN` ; agrégat `SUM(...)` ; `UNION` entre deux requêtes. Ici, le code de la France est admis égal à `'F'` pour Q30–Q31.

### Q28
> [!INDICATION]
> Sélectionner le code_pays dans la table Pays, avec un filtre sur le nom.

#### Solution
```sql
SELECT code_pays
FROM Pays
WHERE nom = 'France';
```

### Q29
> [!INDICATION]
> Les pays d'Europe sont ceux dont le code_pays figure dans Inclusion avec continent = 'Europe'. Deux approches : jointure Pays–Inclusion sur code_pays, ou sous-requête IN.

#### Solution
```sql
SELECT Pays.nom
FROM Pays
JOIN Inclusion ON Pays.code_pays = Inclusion.code_pays
WHERE Inclusion.continent = 'Europe';
```

Variante : `SELECT nom FROM Pays WHERE code_pays IN (SELECT code_pays FROM Inclusion WHERE continent = 'Europe');`

> [!METHODE]
> « Les X qui sont en relation avec les Y vérifiant P » : jointure sur la clé étrangère, ou `IN (SELECT …)` — les deux sont équivalentes ici.

### Q30
> [!INDICATION]
> Longueur **totale** = somme des longueurs : penser à l'agrégat SUM. Une frontière de la France apparaît avec 'F' dans code_pays1 ou dans code_pays2 : il faut les deux cas (attention à OR, pas AND).

#### Solution
```sql
SELECT SUM(longueur) AS longueur_totale
FROM Frontieres
WHERE code_pays1 = 'F' OR code_pays2 = 'F';
```

> [!PIEGE]
> `WHERE code_pays1 = 'F' AND code_pays2 = 'F'` serait toujours faux (on a code_pays1 < code_pays2, donc jamais égalité des deux côtés) : c'est bien un OR. Ne pas oublier que 'F' peut être à droite (code_pays2) puisque l'ordre lexicographique range les codes.

### Q31
> [!INDICATION]
> Les pays frontaliers de la France sont ceux dont le code apparaît de l'autre côté d'une frontière contenant 'F' : réunir (UNION) les code_pays2 des frontières où code_pays1 = 'F' et les code_pays1 des frontières où code_pays2 = 'F', puis filtrer Pays avec IN.

#### Solution
```sql
SELECT nom
FROM Pays
WHERE code_pays IN (
    SELECT code_pays2 FROM Frontieres WHERE code_pays1 = 'F'
    UNION
    SELECT code_pays1 FROM Frontieres WHERE code_pays2 = 'F'
);
```

(Variante avec deux `IN` reliés par `OR`.) La France elle-même n'apparaît pas dans le résultat : 'F' n'est jamais dans la sous-requête des codes « de l'autre côté ».

#### Compléments de cours — Partie II (SQL sur ce schéma)

**Schéma et clés.** Pays est la table centrale, identifiée par `code_pays` ; Inclusion fait le lien pays–continent (clé `code_pays`, attribut `continent`) ; Frontieres est une table d'association symétrique stockée une seule fois (`code_pays1 < code_pays2`). Conséquence pratique : pour « les frontières de X », il faut toujours envisager X dans **les deux colonnes** (`OR` ou `UNION`).

**Requêtes types.** Filtre sur une ligne : `SELECT … FROM T WHERE attribut = valeur` (Q28). Jointure : `SELECT … FROM A JOIN B ON A.k = B.k WHERE …` (Q29). Agrégat : `SUM(longueur)` avec `WHERE` (Q30). Union de deux sélections de codes, puis `IN` (Q31). `UNION` élimine les doublons (utile ici : un pays frontalier n'apparaît qu'une fois même s'il partage plusieurs frontières avec la France — impossible ici, mais le UNION reste propre).

## Bilan

**Méthodes à retenir** :

- **Représentations de graphe** (Q1–Q4) : matrice d'adjacence (symétrique, diagonale nulle, test en $O(1)$, mémoire $O(n^2)$) vs liste d'adjacence (mémoire $O(n+m)$, test en $O(\deg)$, voisins triés par ordre croissant par convention) ; degré = `len(LA[i])`.
- **Parcours et complexité** (Q5–Q7) : double boucle `for i … for j in LA[i]` = parcours de toutes les arêtes en $O(n+m)$ ($O(n^2)$ au pire) ; `coloration_valide` compare les couleurs aux extrémités de chaque arête.
- **Glouton first-fit** (Q8–Q12) : `C = [-1]*n`, puis `colore_sommet` attribue à chaque sommet la plus petite couleur absente des voisins colorés ; le résultat dépend de l'ordre (`colorer1`, `colorer2`).
- **Tri par répartition et Welsh-Powell** (Q13–Q20) : `degre` → `init` → `ranger` (seau par degré) → `renverse` des seaux → `trier_sommets` en $O(n)$ ; `colorer3` = glouton dans l'ordre des degrés décroissants, $O(n+m)$ au total. Sur Gex : `[1, 0, 2, 1, 0, 1, 2, 3]`, 4 couleurs.
- **DSATUR** (Q21–Q24) : degré de saturation = nombre de couleurs distinctes chez les voisins (set !) ; `liste_satur` renvoie les non-colorés de saturation max ; `colorer4` boucle `pas_fini` + départage au degré max + `colore_sommet`.
- **Cliques** (Q25–Q27) : $\chi(G) \geq n_c$ et $n_c \leq 1 + \Delta$ ; `est_clique` teste les paires ; `minoration_nb_couleurs` balaie les tailles décroissantes avec `combinations` (attention au `return i + 1`).
- **SQL** (Q28–Q31) : `WHERE` (Q28), jointure/`IN` (Q29), `SUM` + `OR` sur les deux colonnes de frontières (Q30), `IN` + `UNION` (Q31).

**Pré-requis à revoir** : listes Python (`in`, `len`, compréhensions, `max` avec `key`, slicing `[::-1]`), piège des listes aliasées (`[[]]*n`), `itertools.combinations`, complexité en $O(\cdot)$, bases du SQL (SELECT/WHERE/JOIN/IN/SUM/UNION).

**Questions classiques transposables à d'autres sujets** : Q5–Q6 (test d'adjacence et validité, à recopier telles quelles), Q9 (glouton first-fit, cœur de nombreux sujets de coloration), Q13–Q17 (tri par répartition d'entiers bornés, très classique), Q21–Q24 (algorithme glouton à priorité recalculée, schéma DSATUR), Q25 (minorant par clique, preuve en deux lignes), Q30–Q31 (table d'association symétrique : penser aux deux colonnes).

**Limites** : figures 1 et 2 (carte, graphe Gex) non OCRisées — Gex reconstruit depuis la matrice pré-remplie du DR et les résultats annoncés de l'énoncé (Q9, Q10) ; détail dans la revue.

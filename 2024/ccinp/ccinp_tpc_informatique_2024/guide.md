# CCINP TPC — Informatique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0c5c4d900fe29f870f7a70f70a5e7f3299867fcd#diff-bdcc0ad3102d8d7153a0bdcab2b0bcec36da7accb672c4db2af47d8e19ef7970) |

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière TPC, session 2024 (TPC5IN, **durée 3 h**, **calculatrices interdites**). Particularité de cette épreuve : on répond **directement sur le Document Réponse**, en complétant des squelettes de fonctions Python et en écrivant des requêtes SQL — il n'y a presque rien à rédiger en français, mais chaque programme doit être exact et complet. L'énoncé autorise à utiliser les fonctions des questions précédentes même si on ne les a pas toutes implémentées : ne pas bloquer sur une question de code.

**Découpage et notions mobilisées** — deux parties indépendantes, 31 questions :

- **Partie I — Des algorithmes pour colorer un graphe (Q1–Q27)** : représentations d'un graphe non orienté (matrice d'adjacence Q1, liste d'adjacence Q2), complexité (Q3, Q7, Q18, Q19), validité d'une coloration (Q5–Q7), coloration gloutonne « plus petite couleur disponible » dans un ordre imposé (Q8–Q12), variante de Welsh-Powell avec tri par répartition (Q13–Q20), algorithme DSATUR (Q21–Q24), minorant par les cliques (Q25–Q27). Notions Python : listes, test d'appartenance `in`, compréhensions, `itertools.combinations` ; notions de graphes : degré, clique, degré de saturation.
- **Partie II — Base de données géographiques (Q28–Q31)** : schéma relationnel à quatre tables (Continents, Pays, Inclusion, Frontieres) et requêtes SQL : projection/filtre (Q28), jointure (Q29), agrégat `SUM` (Q30), union des résultats de deux jointures (Q31).

**Difficulté et gestion du temps** : 3 h pour 31 questions, soit environ 6 minutes par question. La Partie I est très guidée (les fonctions intermédiaires sont réutilisées) ; les questions de « trace » (Q12, Q20) rapportent vite si on applique proprement la fonction de coloration. La Partie II est courte : quatre requêtes SQL directes. **Questions abordables à ne pas manquer** : Q5–Q6 (code immédiat), Q8, Q13–Q16 (fonctions courtes), Q23, Q28–Q31 (SQL), Q25 (preuve de cours courte). **Questions qui demandent du soin** : Q9 (compléter `colore_sommet`), Q17 (`trier_sommets` avec `ranger` et `renverse`), Q24 et Q27 (compléter des squelettes à trous).

## Partie I — Des algorithmes pour colorer un graphe

Cette partie fait manipuler un graphe non orienté Gex à 8 sommets sous deux représentations, puis construit plusieurs algorithmes gloutons de coloration et un minorant du nombre de couleurs. **Rappel de cours** : un graphe non orienté est donné par un ensemble de sommets et un ensemble d'arêtes, chacune reliant une paire non ordonnée de sommets ; le degré d'un sommet est son nombre de voisins ; une coloration valide attribue une couleur à chaque sommet de sorte que deux sommets voisins aient des couleurs différentes. Côté Python : `j in L` teste l'appartenance à une liste en parcourant la liste ; `len(L)` donne sa taille ; une compréhension `[f(x) for x in L]` construit une liste.

### I.1 — Introduction sur un exemple

### Q1
> [!INDICATION]
> Que représente chaque case de la matrice ? Quelles propriétés découlent de l'absence d'orientation et de boucles ?

> [!INDICATION]
> Pour remplir M : partir des arêtes du graphe. Les blocs pré-remplis du DR donnent les arêtes entre {0,1,2,3} et {4,5,6,7} et à l'intérieur de {4,5,6,7} ; le bloc restant se lit sur la figure 2 (graphe Gex).

#### Solution
Pour un graphe non orienté à $n$ sommets numérotés de $0$ à $n-1$, la matrice d'adjacence $M$ est la matrice $n \times n$ définie par :

$$M[i][j] = 1 \text{ si les sommets } i \text{ et } j \text{ sont reliés par une arête, } 0 \text{ sinon}$$

Chaque arête $\{i, j\}$ fait placer un 1 en $M[i][j]$ **et** en $M[j][i]$ : la matrice est **symétrique**, et sa **diagonale est nulle** (pas de boucle). Pour Gex (8 sommets) :

$$M=\begin{pmatrix}
0&1&0&1&1&0&1&1\\
1&0&1&1&0&0&0&0\\
0&1&0&1&0&0&0&0\\
1&1&1&0&1&0&0&0\\
1&0&0&1&0&1&1&1\\
0&0&0&0&1&0&1&1\\
1&0&0&0&1&1&0&1\\
1&0&0&0&1&1&1&0
\end{pmatrix}$$

> [!METHODE]
> Chaque arête du graphe non orienté donne deux 1 symétriques. La diagonale est nulle car le graphe est sans boucle.

### Q2
> [!INDICATION]
> LA[i] est la liste des voisins de i. Comment la construire à partir de la matrice M de Q1 (ou directement du graphe) ? Dans quel ordre sont listés les voisins ?

#### Solution
En lisant les 1 de chaque ligne de $M$ (ou les arêtes du graphe), voisins par ordre croissant :

```python
LA = [[1, 3, 4, 6, 7],
      [0, 2, 3],
      [1, 3],
      [0, 1, 2, 4],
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
Le degré du sommet $i$ vaut `len(LA[i])`.

$$
\begin{array}{c|cccccccc}
\text{Sommet} & 0 & 1 & 2 & 3 & 4 & 5 & 6 & 7\\ \hline
\text{Degré} & 5 & 3 & 2 & 4 & 5 & 3 & 4 & 4
\end{array}
$$

### I.2 — Tester si une coloration est valide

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
> Quelle comparaison faire entre les couleurs des deux extrémités d'une arête ? Comment atteindre toutes les arêtes à partir de `LA` ?

> [!INDICATION]
> Dans quel cas peut-on conclure dès la première comparaison ? Dans quel cas faut-il attendre la fin du parcours ?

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
> Pour tester une propriété sur toutes les arêtes, on peut s'arrêter au premier contre-exemple. Si le parcours est complet, chaque arête est examinée deux fois, une fois par extrémité.

### Q7
> [!INDICATION]
> Compter les itérations de la double boucle de Q6 : boucle sur les n sommets + parcours de toutes les listes de voisins. Chaque arête est vue combien de fois ? Quels choix de graphe et de coloration imposent le plus de comparaisons ?

#### Solution
La double boucle examine chaque arête au plus deux fois (une fois dans chaque sens), pour un coût en $O(n + m)$ avec $m$ arêtes. Sur le graphe complet, une couleur distincte par sommet impose de parcourir les $2m = n(n-1)$ entrées sans arrêt anticipé.

$$\boxed{\text{complexité dans le pire des cas : } O(n^2)}$$

### I.3 — Un algorithme intuitif de coloration

Rappel : dans cette partie, `C[i] = -1` signifie « sommet i pas encore coloré » ; `colore_sommet` modifie `C` en place (elle ne renvoie rien).

### Q8
> [!INDICATION]
> Créer une liste de n éléments tous égaux à −1 : penser à la multiplication d'une liste par un entier, ou à une compréhension. (n est une constante déjà définie.)

#### Solution
```python
C = [-1] * n
```

ou `C = [-1 for k in range(n)]`.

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
> Réutiliser les deux questions précédentes. Où placer l'initialisation de `C` pour conserver les couleurs déjà attribuées ?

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
> Pour finir, compter les valeurs distinctes de `C`.

#### Solution
```text
s coloré    C après l'étape
   7        [-1,-1,-1,-1,-1,-1,-1,0]
   6        [-1,-1,-1,-1,-1,-1, 1,0]
   5        [-1,-1,-1,-1,-1, 2, 1,0]
   4        [-1,-1,-1,-1, 3, 2, 1,0]
   3        [-1,-1,-1, 0, 3, 2, 1,0]
   2        [-1,-1, 1, 0, 3, 2, 1,0]
   1        [-1, 2, 1, 0, 3, 2, 1,0]
   0        [ 4, 2, 1, 0, 3, 2, 1,0]
```

$$\boxed{C = [4, 2, 1, 0, 3, 2, 1, 0] \quad \text{et} \quad 5 \text{ couleurs}}$$

> [!PIEGE]
> L'ordre de coloration change beaucoup le résultat : ici 5 couleurs, contre 4 avec l'ordre croissant de Q10. La suite étudie comment choisir cet ordre.

### I.4 — Variante de Welsh-Powell

Rappel : l'idée est de colorier les sommets par **ordre décroissant de degré**. Comme les degrés sont des entiers entre 0 et n−1, on peut les trier en temps linéaire par **tri par répartition** (counting sort) : un seau par degré, puis lecture des seaux du plus grand au plus petit.

### Q13
> [!INDICATION]
> Reprendre le calcul de Q4 pour tous les sommets. Une liste en compréhension convient.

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
> Après avoir calculé `d = degre(LA)` et créé les seaux avec `init`, comment déduire de `d[s]` le seau du sommet `s` ? Dans quel ordre parcourir les sommets pour retrouver l'exemple ?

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
> Si la liste a pour longueur $n$, quel indice correspond au premier élément lu depuis la droite ? Et au suivant ?

#### Solution
```python
def renverse(L):
    R = []
    n = len(L)
    for i in range(n):
        R.append(L[n - 1 - i])
    return R
```

`renverse([1, 2, 3, 4])` renvoie `[4, 3, 2, 1]` (équivalent : `return L[::-1]`).

### Q17
> [!INDICATION]
> `ranger(LA)` classe les sommets par degré. À quel moment faut-il inverser l'ordre de lecture pour préserver celui des sommets d'un même seau ?

> [!INDICATION]
> Quelle méthode de l'annexe 2 permet d'ajouter tous les éléments d'un seau à une liste en une fois ?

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
> On inverse la liste des seaux `R` avec `renverse(R)`. Inverser la liste déjà aplatie `[4, 0, 1, 2, 3]` donnerait `[3, 2, 1, 0, 4]`. L'exemple du sujet conserve l'ordre croissant des numéros à degré égal et donne `[1, 2, 3, 0, 4]`.

### Q18
> [!INDICATION]
> Combien coûte l'accès à la longueur d'une liste Python ? Pour évaluer le coût total des appels à `extend`, compter les sommets de tous les seaux réunis.

#### Solution
`degre` lit $n$ longueurs en temps constant chacune. `init` crée $n$ seaux et `ranger` y répartit les sommets en un passage. `renverse` copie les $n$ références aux seaux. Enfin, les $n$ appels à `extend` ajoutent au total exactement $n$ sommets, car chaque sommet appartient à un seul seau.

$$\boxed{\texttt{trier\_sommets} \text{ : } O(n) \text{ dans le pire des cas}}$$

Ce tri par répartition exploite le fait que les degrés sont entiers et compris entre $0$ et $n-1$.

### Q19
> [!INDICATION]
> colorer3 reprend le squelette de colorer2, mais l'ordre de coloration est trier_sommets(LA).

> [!INDICATION]
> Après le tri, combien de fois la boucle `while` de Q9 peut-elle tester l'appartenance à `coul_vois` ? Combien coûte chaque test sur une liste ? Examiner le cas du graphe complet.

#### Solution
```python
def colorer3(LA):
    n = len(LA)
    C = [-1] * n
    for s in trier_sommets(LA):
        colore_sommet(C, s, LA)
    return C
```

L'initialisation et le tri coûtent $O(n)$. Pour un sommet de degré $d$, la fonction de Q9 construit `coul_vois` en $O(1+d)$. Elle effectue ensuite au plus $d+1$ tests d'appartenance, chacun pouvant parcourir la liste entière.

Un appel coûte donc $O((d+1)^2)$. Comme $d < n$, les $n$ appels coûtent au total $O(n^3)$ au plus.

Sur le graphe complet, après $k$ colorations, `coul_vois` contient une fois chacune des couleurs de $0$ à $k-1$. Les recherches réussies examinent donc au total $1+2+\cdots+k$ entrées, quel que soit l'ordre de ces couleurs. La recherche infructueuse de $k$ en examine encore $k$.

Le nombre total d'entrées examinées par les tests est alors

$$\sum_{k=0}^{n-1}\left(\frac{k(k+1)}{2}+k\right)=\frac{n(n-1)(n+4)}{6}.$$

Ce nombre est de l'ordre de $n^3$, ce qui confirme que la borne est atteinte en ordre de grandeur.

$$\boxed{\text{Complexité de } \texttt{colorer3} \text{ dans le pire des cas en } \Theta(n^3)}$$

### Q20
> [!INDICATION]
> Calculer les degrés de Gex (Q4), en déduire l'ordre de trier_sommets (degré décroissant, ex-aequo par numéro croissant), puis appliquer colore_sommet pas à pas dans cet ordre en suivant C.

#### Solution
Les degrés de Gex sont `[5, 3, 2, 4, 5, 3, 4, 4]`. À degré égal, `trier_sommets` conserve l'ordre croissant des numéros. Dans l'ordre `[0, 4, 3, 6, 7, 1, 5, 2]`, Q9 attribue successivement les couleurs `[0, 1, 2, 2, 3, 1, 0, 0]`. En les rangeant par numéro de sommet, on obtient

$$\boxed{C = [0, 1, 0, 2, 1, 0, 2, 3]}$$

Les **4 couleurs** sont nécessaires puisque les sommets 4, 5, 6 et 7 forment une clique (Q25). Cette coloration est donc optimale.

> [!METHODE]
> La variante de Welsh-Powell utilise ici une couleur de moins qu'en Q12 et autant qu'en Q10. L'ordre des degrés décroissants ne garantit pas une coloration optimale.

### I.5 — Algorithme DSATUR

Rappel : le **degré de saturation** d'un sommet non coloré est le nombre de couleurs différentes déjà attribuées à ses voisins ; il peut augmenter après la coloration d'un voisin. DSATUR (Brélaz, 1979) recalcule la priorité **après chaque sommet coloré** : à chaque étape, on colorie un sommet non coloré de saturation maximale, ex-aequo de degré maximal, avec la plus petite couleur disponible.

### Q21
> [!INDICATION]
> Quelles couleurs des voisins de `s` faut-il retenir ? Comment éviter de compter deux fois la même couleur dans une liste ?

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
> Deux voisins de même couleur ne comptent qu'une fois. On vérifie donc que la couleur est absente de la liste avant de l'ajouter. Par exemple, trois voisins de couleurs 1, 1 et 2 donnent une saturation de 2.

### Q22
> [!INDICATION]
> Que doit devenir la liste des candidats lorsqu'on rencontre une saturation strictement supérieure au maximum courant ? Et en cas d'égalité ?

> [!INDICATION]
> L'énoncé garantit qu'il reste au moins un sommet non coloré : le max existe. La réponse est une liste (plusieurs ex-aequo possibles).

#### Solution
```python
def liste_satur(LA, C):
    dmax = -1
    Ls = []
    for s in range(len(LA)):
        if C[s] == -1:
            d = degre_satur(LA, s, C)
            if d > dmax:
                dmax = d
                Ls = [s]
            elif d == dmax:
                Ls.append(s)
    return Ls
```

Une saturation vaut au moins zéro. Avec `dmax = -1`, le premier sommet non coloré initialise donc la liste, même lorsque personne n'a encore de voisin coloré.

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
> Quelles fonctions des questions précédentes permettent de tester la fin de la coloration et de trouver les candidats prioritaires ? Quelle liste peut-on calculer une seule fois avant la boucle ?

> [!INDICATION]
> Partir du premier candidat de `Ls`. Quelle comparaison dans `D` permet de décider si un autre candidat est prioritaire ?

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
> Tant que `pas_fini(C)` est vrai, `liste_satur` renvoie au moins un candidat. On départage les candidats par leur degré, puis `colore_sommet` colorie exactement un nouveau sommet sans créer de conflit. La boucle se termine après $n$ tours.

### I.6 — Un minorant du nombre de couleurs nécessaires

Rappel : un sous-ensemble K de sommets est une **clique** si deux sommets quelconques de K sont reliés par une arête ; $n_c$ est le cardinal de la plus grande clique.

### Q25
> [!INDICATION]
> Pour la première inégalité : que vaut une coloration valide restreinte à une clique de taille nc (deux sommets quelconques de la clique sont voisins) ?

> [!INDICATION]
> Pour la seconde, choisir un sommet $s$ d'une clique de taille $n_c$. Combien de voisins de $s$ connaît-on déjà dans cette clique ?

#### Solution
Soit $K$ une clique de taille $n_c$ : deux sommets quelconques de $K$ étant adjacents, une coloration valide leur attribue des couleurs deux à deux distinctes, donc il faut au moins $n_c$ couleurs :

$$\boxed{\text{nombre minimum de couleurs} \geq n_c}$$

Pour un graphe non vide, on peut choisir $s$ dans cette clique de taille $n_c$. Les $n_c-1$ autres sommets de $K$ sont voisins de $s$.

$$n_c - 1 \leq \deg(s) \leq \max\{\deg s,\ s \in G\}$$

On en déduit la majoration demandée.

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
> Dans quel ordre essayer les tailles pour que la première clique trouvée soit de taille maximale ? Quel test permet d'arrêter la boucle externe ?

> [!INDICATION]
> Repérer l'emplacement de `i = i - 1` dans le canevas. Au moment du `return`, que vaut `i` par rapport à la dernière taille testée ?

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

Les tailles sont testées dans l'ordre décroissant. Dès qu'une clique est trouvée, `test` reste faux jusqu'à la fin du parcours de cette taille. La recherche aboutit au plus tard aux singletons pour un graphe non vide, et au tuple vide pour un graphe vide.

Pour Gex, $(0,4,6,7)$ et $(4,5,6,7)$ sont deux cliques de taille 4. La coloration de Q20 exclut toute clique plus grande d'après Q25. La fonction renvoie donc **4**. Si une coloration utilise exactement $n_c$ couleurs, elle est optimale.

> [!PIEGE]
> Le `i = i - 1` s'exécute aussi après la découverte d'une clique (il est hors du for, dans le while) : d'où le `return i + 1` et non `return i`.

#### Compléments de cours — Partie I (graphes, complexité, coloration)

**Représentations d'un graphe non orienté.** Matrice d'adjacence $M$ ($M[i][j] = 1$ ssi arête $\{i,j\}$, symétrique, diagonale nulle en l'absence de boucles) : test d'adjacence en $O(1)$, mémoire $O(n^2)$.

La liste d'adjacence `LA` occupe $O(n+m)$ en mémoire. On parcourt directement les voisins de $i$ dans `LA[i]`. Le test d'adjacence coûte $O(\deg(i))$ au pire. Le degré de $i$ est `len(LA[i])` et la somme des degrés vaut $2m$.

**Complexité.** Parcourir toutes les listes de voisins avec un travail constant par entrée coûte $O(n + m)$ (chaque arête vue deux fois) ; pire cas $O(n^2)$ (graphe complet). Le tri par répartition (counting sort) trie n entiers bornés par n en $O(n)$ : un seau par valeur, remplissage en parcourant les éléments, lecture des seaux par valeur croissante (ou décroissante en inversant la liste des seaux).

**Coloration gloutonne (first-fit).** `colore_sommet(C, s, LA)` donne à $s$ la plus petite couleur non utilisée par ses voisins déjà colorés. Appliqué dans un ordre fixé (`colorer1` : ordre croissant ; `colorer2` : ordre arbitraire ; `colorer3` : degré décroissant, Welsh-Powell), le nombre de couleurs dépend de l'ordre. DSATUR (`colorer4`) choisit à chaque étape un sommet non coloré de **degré de saturation** maximal (nombre de couleurs distinctes parmi ses voisins colorés), ex-aequo de degré maximal.

**Cliques et minorant.** Le nombre minimal de couleurs $\chi(G)$ vérifie $\chi(G) \geq n_c$. Pour un graphe non vide de degré maximal $\Delta$, on a aussi $n_c \leq \Delta + 1$, car tout sommet d'une clique de taille maximale y a $n_c-1$ voisins. `minoration_nb_couleurs` énumère les combinaisons de sommets par taille décroissante (`itertools.combinations`) jusqu'à trouver une clique.

## Partie II — Interrogation d'une base de données géographiques

Quatre tables (annexe 1) : **Continents**(nom, surface), **Pays**(nom, code_pays, capitale, population), **Inclusion**(code_pays, continent), **Frontieres**(code_pays1, code_pays2, longueur) avec `code_pays1 < code_pays2` (ordre lexicographique), donc chaque frontière n'apparaît qu'une fois. **Rappel de cours SQL** : `SELECT ... FROM ... WHERE ...` (projection + filtre) ; jointure `FROM A JOIN B ON A.cle = B.cle` ; agrégat `SUM(...)` ; `UNION` entre deux requêtes. Ici, le code de la France est admis égal à `'F'` pour Q30–Q31.

### Q28
> [!INDICATION]
> Distinguer la colonne à afficher de celle qui permet d'identifier la ligne recherchée.

#### Solution
```sql
SELECT code_pays
FROM Pays
WHERE nom = 'France';
```

### Q29
> [!INDICATION]
> Quelle table contient le nom du pays ? Laquelle indique son continent ? Repérer la colonne commune aux deux tables.

#### Solution
```sql
SELECT Pays.nom
FROM Pays
JOIN Inclusion ON Pays.code_pays = Inclusion.code_pays
WHERE Inclusion.continent = 'Europe';
```

> [!METHODE]
> La jointure rapproche les lignes de `Pays` et d'`Inclusion` par leur code commun. Le filtre porte sur le continent, la projection sur le nom du pays.

### Q30
> [!INDICATION]
> Quel agrégat donne une longueur totale ? L'ordre lexicographique garantit-il que le code de la France occupe toujours la même colonne ?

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
> Si le code `'F'` figure dans la première colonne, sur quelle colonne faut-il joindre `Pays` pour obtenir le nom du voisin ? Traiter aussi le cas symétrique, puis réunir les résultats.

#### Solution
```sql
SELECT P.nom
FROM Pays AS P
JOIN Frontieres AS B ON P.code_pays = B.code_pays2
WHERE B.code_pays1 = 'F'
UNION
SELECT P.nom
FROM Pays AS P
JOIN Frontieres AS B ON P.code_pays = B.code_pays1
WHERE B.code_pays2 = 'F';
```

Dans chaque jointure, on associe le nom au code situé de l'autre côté de la frontière. La condition `code_pays1 < code_pays2` garantit que ce code est différent de `'F'`.

#### Compléments de cours — Partie II (SQL sur ce schéma)

**Schéma et clés.** Dans `Pays`, `code_pays` identifie un pays. Dans `Inclusion`, `code_pays` est une clé étrangère vers `Pays`. Le sujet ne garantit pas que ce code seul identifie une ligne d'`Inclusion`. La table `Frontieres` enregistre chaque frontière une seule fois (`code_pays1 < code_pays2`). Conséquence pratique : pour « les frontières de X », il faut toujours envisager X dans **les deux colonnes** (`OR` ou `UNION`).

**Requêtes types.** Filtre sur une ligne : `SELECT … FROM T WHERE attribut = valeur` (Q28). Jointure : `SELECT … FROM A JOIN B ON A.k = B.k WHERE …` (Q29). Agrégat : `SUM(longueur)` avec `WHERE` (Q30). En Q31, `UNION` réunit les noms renvoyés par les deux jointures et élimine les doublons.

## Bilan

**Méthodes à retenir** :

- **Représentations de graphe** (Q1–Q4) : matrice d'adjacence (symétrique, diagonale nulle, test en $O(1)$, mémoire $O(n^2)$) vs liste d'adjacence (mémoire $O(n+m)$, test en $O(\deg)$, voisins triés par ordre croissant par convention) ; degré = `len(LA[i])`.
- **Parcours et complexité** (Q5–Q7) : double boucle `for i … for j in LA[i]` = parcours de toutes les arêtes en $O(n+m)$ ($O(n^2)$ au pire) ; `coloration_valide` compare les couleurs aux extrémités de chaque arête.
- **Glouton first-fit** (Q8–Q12) : `C = [-1]*n`, puis `colore_sommet` attribue à chaque sommet la plus petite couleur absente des voisins colorés ; le résultat dépend de l'ordre (`colorer1`, `colorer2`).
- **Tri par répartition et Welsh-Powell** (Q13–Q20) : `degre` → `init` → `ranger` (seau par degré) → `renverse` des seaux → `trier_sommets` en $O(n)$ ; `colorer3` coûte $\Theta(n^3)$ au pire avec les tests d'appartenance de Q9. Sur Gex, on obtient `[0, 1, 0, 2, 1, 0, 2, 3]`, soit 4 couleurs.
- **DSATUR** (Q21–Q24) : degré de saturation = nombre de couleurs distinctes chez les voisins déjà colorés ; `liste_satur` renvoie les non-colorés de saturation max ; `colorer4` boucle `pas_fini` + départage au degré max + `colore_sommet`.
- **Cliques** (Q25–Q27) : $\chi(G) \geq n_c$ et $n_c \leq 1 + \Delta$ ; `est_clique` teste les paires ; `minoration_nb_couleurs` balaie les tailles décroissantes avec `combinations` (attention au `return i + 1`).
- **SQL** (Q28–Q31) : `WHERE` (Q28), jointure (Q29), `SUM` + `OR` sur les deux colonnes de frontières (Q30), deux jointures réunies par `UNION` (Q31).

**Pré-requis à revoir** : listes Python (`in`, `len`, compréhensions, recherche d'un maximum, tranches comme `[::-1]`), piège des listes aliasées (`[[]]*n`), `itertools.combinations`, complexité en $O(\cdot)$, bases du SQL (SELECT/WHERE/JOIN/SUM/UNION).

**Questions classiques transposables à d'autres sujets** : Q5–Q6 (test d'adjacence et validité, à recopier telles quelles), Q9 (glouton first-fit, cœur de nombreux sujets de coloration), Q13–Q17 (tri par répartition d'entiers bornés, très classique), Q21–Q24 (algorithme glouton à priorité recalculée, schéma DSATUR), Q25 (minorant par clique, preuve en deux lignes), Q30–Q31 (table d'association symétrique : penser aux deux colonnes).

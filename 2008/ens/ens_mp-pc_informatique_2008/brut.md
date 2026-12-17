# ENS MP-PC — Informatique 2008 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie les cycles d'un graphe connexe non orienté donné par ses listes d'adjacence. La partie 1 construit un arbre couvrant et énumère ses cycles fondamentaux. La partie 2 traite de l'espace des cycles sur le corps à deux éléments, puis de ses bases de poids minimal dans un graphe pondéré. Les tableaux du pseudo-code sont indexés à partir de 1 et les coûts sont donnés dans le pire cas.

## Partie 1 — Arbres couvrants et cycles fondamentaux

### Q1.1

#### Solution

**1. (a)** Un cycle élémentaire de longueur $\ell$ est représenté par une liste de $\ell$ sommets distincts, suivis du sommet de départ. Il y a au plus $n^\ell$ telles listes pour une longueur fixée et les seules longueurs possibles vont de 3 à $n$. Le nombre de cycles élémentaires est donc fini.

**1. (b)** Tant qu'un cycle élémentaire existe, on supprime l'une de ses arêtes. Toute chaîne utilisant cette arête peut emprunter les autres arêtes du cycle pour relier ses extrémités, si bien que la suppression conserve la connexité. Le nombre d'arêtes décroît à chaque étape. À l'arrêt, le graphe est connexe, sans cycle élémentaire et possède tous les sommets de $G$. C'est un arbre couvrant.

**2.** Dans un arbre couvrant $T$, partons d'un sommet et ajoutons, à chaque étape, une arête de $T$ reliant un sommet déjà atteint à un nouveau sommet. La connexité de $T$ permet d'atteindre les $n$ sommets. Le sous-graphe obtenu est connexe et possède $n-1$ arêtes. Toute arête supplémentaire de $T$ fermerait une chaîne élémentaire de ce sous-graphe en un cycle. Ainsi **$T$ possède exactement $n-1$ arêtes**.

**3.** Un arbre couvrant existe et possède $n-1$ arêtes. Si $G$ a exactement ce nombre d'arêtes, il se confond avec un tel arbre. Si $G$ n'a aucun cycle élémentaire, c'est lui-même un arbre couvrant.

```text
SansCycleElem(Adj)
    total ← 0
    pour s de 1 à n faire
        pour chaque t dans Adj[s] faire
            total ← total + 1
    renvoyer (total = 2 × (n − 1))
```

Chaque arête figure deux fois dans les listes. L'algorithme parcourt toutes les listes en **$\Theta(n+m)$**.

### Q1.2

#### Solution

**1.** On peut choisir les arêtes $(1,2)$, $(1,3)$, $(1,4)$ et $(3,5)$. Leur structure d'adjacence est la suivante.

| Sommet | Voisins dans l'arbre |
| --- | --- |
| 1 | 2, 3, 4 |
| 2 | 1 |
| 3 | 1, 5 |
| 4 | 1 |
| 5 | 3 |

**2.** On construit l'arbre de découverte d'un parcours à pile.

```text
ArbreCouvrant(Adj)
    Arb ← tableau de n listes vides
    vu ← tableau de n faux
    vu[1] ← vrai
    empiler 1 dans une pile vide
    tant que la pile est non vide faire
        s ← dépiler
        pour chaque t dans Adj[s] faire
            si non vu[t] alors
                vu[t] ← vrai
                ajouter t en tête de Arb[s]
                ajouter s en tête de Arb[t]
                empiler t
    renvoyer Arb
```

Chaque sommet découvert est relié à 1 par les arêtes retenues. S'il restait un sommet non découvert, une chaîne depuis 1 contiendrait une première arête d'un sommet découvert vers un sommet non découvert. L'examen de cette arête aurait découvert son autre extrémité. Chaque arête retenue rattache un nouveau sommet, ce qui préserve l'absence de cycle. **Le résultat est un arbre couvrant, calculé en $\Theta(n+m)$** par un seul examen de chacune des $2m$ entrées d'adjacence.

### Q1.3

#### Solution

**1.** Dans $T$, une chaîne de longueur minimale entre $s$ et $t$ est élémentaire, car tout passage répété en un sommet permet d'enlever un détour. Si deux chaînes élémentaires étaient distinctes, on pourrait suivre leur préfixe commun jusqu'à leur séparation, puis prendre sur la seconde chaîne le premier retour sur la première. Les deux tronçons ainsi délimités formeraient un cycle élémentaire dans $T$. La chaîne est donc unique. Ses extrémités sont distinctes et elle a au moins deux arêtes, puisque leur arête $a$ est hors de $T$. L'arête $a$ la ferme en un cycle élémentaire dont elle est la seule arête hors de $T$.

**2. (a)** Chacun des $m-n+1$ cycles fondamentaux a une longueur au plus $n$. Comme $m\le n(n-1)/2$, on obtient

$$\boxed{L_T\le \frac{n(n-1)(n-2)}{2}}$$

**2. (b)** L'hypothèse sur $m$ fait de $G$ le graphe complet. Si $T$ est une étoile, chaque arête hors de $T$ relie deux feuilles et ferme un cycle de longueur 3. Ainsi

$$L_{\text{étoile}}=3\binom{n-1}{2}$$

Si $T$ est la chaîne $1,2,\ldots,n$, il y a $n-d$ paires de sommets à distance $d$. Pour $d\ge 2$, chacune donne un cycle de longueur $d+1$. Par les sommes des entiers et de leurs carrés,

$$L_{\text{chaîne}}=\sum_{d=2}^{n-1}(n-d)(d+1)$$

$$L_{\text{chaîne}}=\frac{(n-1)(n-2)(n+6)}{6}$$

Les deux valeurs sont respectivement **d'ordres $\Theta(n^2)$ et $\Theta(n^3)$**.

**3. (a)** On enracine l'arbre à 1. Un parcours fixe pour la racine un père fictif 0 et une profondeur 0, puis explore $T$ comme en Q1.2. Si $t$ est découvert depuis $s$, on affecte $\text{père}[t]=s$ et $\text{prof}[t]=\text{prof}[s]+1$. On lit chaque arête non orientée de la plus petite à la plus grande de ses extrémités pour fixer un sens de parcours de son cycle.

```text
Phi(Adj)
    Arb ← ArbreCouvrant(Adj)
    (père, prof) ← tableaux obtenus par un parcours de Arb depuis 1
    cycles ← liste vide
    pour s de 1 à n faire
        pour chaque t dans Adj[s] faire
            si s < t et père[s] ≠ t et père[t] ≠ s alors
                u ← s
                v ← t
                gauche, droite ← deux listes vides
                tant que u ≠ v faire
                    si prof[u] ≥ prof[v] alors
                        ajouter u en tête de gauche
                        u ← père[u]
                    sinon
                        ajouter v en tête de droite
                        v ← père[v]
                cycle ← concaténer(renverser(gauche), [u], droite, [s])
                ajouter cycle en tête de cycles
    renvoyer cycles
```

Le test retient chaque arête hors de l'arbre une fois. La remontée du sommet le plus profond amène les deux sommets à leur premier ancêtre commun. Aucun des deux ne remonte au-dessus de cet ancêtre, car dès que l'un y est arrivé, l'autre est soit plus profond, soit déjà au même sommet. Les deux tronçons reconstituent la chaîne de $s$ à $t$. Le dernier sommet $s$ ferme le cycle par l'arête $(t,s)$.

**3. (b)** La construction de l'arbre, son enracinement et l'examen des listes coûtent $\Theta(n+m)$. Les remontées et la construction des listes coûtent un temps proportionnel à la longueur de chaque cycle. Comme $n\le m+1$, le **coût total est $\Theta(1+m+L_T)$**, soit $\Theta(m+L_T)$ si $m\ge 1$.

## Partie 2 — Bases minimales de l'espace des cycles

### Q2.1

#### Solution

**1. (a)** Pour $\alpha=0$, le sous-ensemble $\alpha e$ est vide. Pour $\alpha=1$, c'est $e$. Comme le corps est de caractéristique 2, $-e$ représente $e$. La somme $e+f$ représente la **différence symétrique** $e\mathbin{\triangle}f$.

**1. (b)** La somme des produits des coordonnées compte, modulo 2, les arêtes présentes dans les deux ensembles. Donc **$\langle e,f\rangle=1$ si et seulement si $|e\cap f|$ est impair**.

**2.** Pour une arête $a$ d'un support $S$, le cycle fondamental $\varphi_a$ a $a$ pour seule arête hors de l'arbre. Comme $S$ est porté par les arêtes hors de l'arbre, son intersection avec $\varphi_a$ est le singleton $\{a\}$. **Le cycle $\varphi_a$ convient.**

**3.** Dans la famille des cycles fondamentaux, les coordonnées sur les $N$ arêtes hors de l'arbre forment la matrice identité. La famille est libre. Soit $D\in\mathcal C(G)$. Chaque cycle de l'énoncé est la somme de ses composantes élémentaires. La parité du degré en chaque sommet est nulle sur les cycles élémentaires et se conserve par addition, donc $D$ a tous ses degrés pairs. En lui ajoutant les cycles fondamentaux associés aux arêtes hors de l'arbre présentes dans $D$, on obtient un sous-graphe de $T$ à degrés pairs. S'il avait une arête, une composante non triviale de cette forêt aurait un sommet de degré 1, par exemple l'extrémité d'une chaîne élémentaire maximale. Ce sous-graphe est donc vide. **Les cycles fondamentaux forment une base de $\mathcal C(G)$, de dimension $N$.**

On utilisera aussi la réciproque. Tout ensemble d'arêtes à degrés pairs se décompose en cycles élémentaires disjoints en arêtes. En effet, si l'ensemble est non vide, l'extrémité d'une chaîne élémentaire maximale dans une composante non triviale possède un voisin autre que son prédécesseur. Ce voisin est déjà sur la chaîne, ce qui fournit un cycle élémentaire. On en retire les arêtes, ce qui préserve la parité, et on recommence. Les poids des composantes de cette décomposition s'additionnent.

### Q2.2

#### Solution

**1.** Toute combinaison des $C_k$ pour $k<i$ a un produit scalaire nul avec $S_i$. Or $\langle C_i,S_i\rangle=1$. Donc $C_i$ est indépendant des cycles précédents. De plus, $C_1$ est non nul pour la même raison. Les $N$ cycles obtenus forment ainsi une base.

**2.** Il existe une base de poids minimal par finitude. Montrons par récurrence qu'une telle base peut contenir $C_1,\ldots,C_i$. Soit $B$ une base minimale contenant $C_1,\ldots,C_{i-1}$. Dans l'expression de $C_i$ dans $B$, il existe un terme $D\in B$ de coefficient 1 vérifiant $\langle D,S_i\rangle=1$, puisque le produit scalaire de la somme vaut 1. Il est distinct des cycles du préfixe.

La décomposition de $D$ en cycles élémentaires contient un cycle de produit scalaire 1 avec $S_i$ et de poids au plus $w(D)$, car les poids sont non négatifs. Le choix de $C_i$ implique $w(C_i)\le w(D)$. En remplaçant $D$ par $C_i$ dans $B$, on garde une base, car le coefficient de $D$ dans $C_i$ est 1. Son poids est au plus celui de $B$ et elle contient le préfixe prolongé. Au rang $N$, **la base calculée par `BaseMinimale1` est minimale**.

### Q2.3

#### Solution

**1. (a)** On cherche un vecteur non nul à $N$ coordonnées sur les arêtes hors de l'arbre. La matrice $H$ est formée des $i-1$ vecteurs d'incidence donnés, restreints à ces arêtes. On résout le système homogène $Hx=0$ par pivot de Gauss sur $\mathbb F_2$. Il reste une colonne libre puisque $i-1<N$.

```text
Support(C[1], ..., C[i − 1])
    H ← matrice des i − 1 lignes C[k] restreintes aux colonnes 1 à N
    r ← 0
    pour j de 1 à N faire
        chercher une ligne h > r telle que H[h, j] = 1
        si une telle ligne existe alors
            r ← r + 1
            échanger les lignes r et h
            pivot[r] ← j
            pour h de r + 1 à i − 1 faire
                si H[h, j] = 1 alors
                    H[h] ← H[h] + H[r] sur F₂
    x ← vecteur de m zéros
    f ← une colonne de 1 à N absente de pivot[1..r]
    x[f] ← 1
    pour k de r à 1 en ordre décroissant faire
        j ← pivot[k]
        x[j] ← somme des H[k, l] × x[l] pour j < l ≤ N, sur F₂
    renvoyer x
```

Les opérations de ligne préservent le noyau, et la remontée satisfait les équations échelonnées, puisque l'opposé d'une somme est la somme elle-même dans $\mathbb F_2$. La coordonnée libre choisie assure que le support est non vide.

**1. (b)** La recherche des pivots et la remontée coûtent chacune $O((i-1)N)$. Il y a au plus $(i-1)^2$ additions de lignes de longueur $N$. L'initialisation de la sortie coûte $O(m)$. Le coût d'un appel est donc $O(m+(i-1)^2N)$. Pour $S_1$, on prend $\{a_1\}$. La somme sur les itérations est $O(Nm+N^4)$, donc **$O(m^4)$**.

**2. (a)** On part de $R_j^{(1)}=\{a_j\}$ et on pose $S_i=R_i^{(i)}$. À l'étape $i$, pour $j>i$, on définit

$$R_j^{(i+1)}=R_j^{(i)}+\langle C_i,R_j^{(i)}\rangle R_i^{(i)}$$

Les produits avec les cycles d'indice inférieur à $i$ restent nuls. Le produit avec $C_i$ s'annule par la relation $\langle C_i,R_i^{(i)}\rangle=1$. Une combinaison nulle des nouveaux supports a sur chaque ancien $R_j^{(i)}$ avec $j>i$ le même coefficient que sur le nouveau $R_j^{(i+1)}$. La liberté des anciens supports impose que ces coefficients soient nuls. Les nouveaux vecteurs sont donc libres, en particulier non nuls.

**2. (b)** Cette mise à jour s'intègre à l'algorithme comme suit.

```text
BaseMinimale1(G, T)
    pour j de 1 à N faire
        R[j] ← vecteur d'incidence de {a_j}
    pour i de 1 à N faire
        S[i] ← R[i]
        C[i] ← cycle de coût minimal de produit 1 avec S[i]
        pour j de i + 1 à N faire
            si produit(C[i], R[j]) = 1 alors
                R[j] ← R[j] + S[i] sur F₂
    renvoyer C
```

L'invariant précédent garantit la validité de chaque $S_i$. La Q2.1.2 et la finitude garantissent l'existence du cycle demandé. L'initialisation coûte $O(mN)$ et chaque mise à jour $O(m)$. Il y a $N(N-1)/2$ mises à jour à examiner. Le **coût des supports est $O(mN^2)$, donc $O(m^3)$**.

### Q2.4

#### Solution

**1.** Le dessin de $G$ est l'union de deux triangles ayant le sommet 1 en commun.

```text
    2 --- 3
     \   /
       1
     /   \
    4 --- 5
```

Le dessin de $G_i$ s'obtient en identifiant entre les quatre lignes ci-dessous les occurrences de $1^+$ et celles de $1^-$. Chaque trait est une arête de poids nul.

```text
1+ --- 2+ --- 3- --- 1-
1+ --- 3+ --- 2- --- 1-
1+ --- 4+ --- 5- --- 1-
1+ --- 5+ --- 4- --- 1-
```

**2. (a)** Projetons $\sigma$ sur $G$ en oubliant les signes. On obtient une chaîne fermée. Soit $C$ l'ensemble des arêtes parcourues un nombre impair de fois. Chaque arrivée à un sommet est compensée par un départ, donc chaque degré est pair dans $C$. La décomposition de Q2.1.3 en fait une union de cycles élémentaires disjoints en arêtes. Puisque la chaîne change de signe exactement lors du franchissement d'une arête de $S_i$, le passage de $+$ à $-$ donne $\langle C,S_i\rangle=1$. En particulier $C$ est non vide. Chaque arête de $C$ a été comptée au moins une fois dans $w(\sigma)$ et les poids sont non négatifs. Ainsi **$w(C)\le w(\sigma)$**.

**2. (b)** Le tableau des parités se calcule directement à partir des indices de la chaîne.

```text
CycleProjete(chaine, m)
    C ← tableau de m zéros
    pour j de 1 à longueur(chaine) faire
        k ← chaine[j]
        C[k] ← 1 − C[k]
    renvoyer C
```

Le **coût est $\Theta(m+\lambda)$**, avec $\lambda$ entrées dans `chaine`.

**2. (c)** Posons $\Delta=\min_{t\in S}\delta(t^+,t^-)$. Pour tout $D\in\mathcal C(G)$ de produit 1 avec $S_i$, un de ses cycles élémentaires dans la décomposition en a aussi le produit 1. Ce cycle est de poids au plus $w(D)$. En le relevant depuis $t^+$ pour un de ses sommets $t$, on arrive à $t^-$ après un nombre impair de changements de signe. Le poids est conservé, d'où $\Delta\le w(D)$. D'après (a), la chaîne $\sigma$ de poids $\Delta$ fournit un $C$ admissible avec $w(C)\le\Delta$. **Ce $C$ est donc de poids minimal parmi les éléments de $\mathcal C(G)$ de produit 1 avec $S_i$.**

**3. (a)** Les arêtes de $T$ donnent dans $G_i$ un arbre dans chaque couche et toute arête du support relie les deux couches. Les distances considérées sont donc finies.

```text
CycleMinimal(G, S_i)
    meilleure_distance ← +∞
    pour s de 1 à n faire
        (d, chaine) ← PlusCourteChaine(G, S_i, s)
        si d < meilleure_distance alors
            meilleure_distance ← d
            meilleure_chaine ← chaine
    renvoyer CycleProjete(meilleure_chaine, m)
```

La Q2.4.2(c) garantit la minimalité de la sortie. Le coût de la projection est absorbé par celui des appels, puisque la chaîne est fournie sous forme de tableau et que sa longueur est bornée par le coût de sa production. On obtient **$O(nm+n^2\log n)$** par cycle.

**3. (b)** Avec les mises à jour de Q2.3.2, le coût total vérifie

$$T_1=O(mN^2+Nnm+Nn^2\log n)$$

Dans cette partie $N\le m$ et $n\le m$, car $G$ est connexe et contient un cycle. Par conséquent

$$\boxed{T_1=O(m^3+mn^2\log n)}$$

### Q2.5

#### Solution

**1. (a)** On découpe les colonnes de $P$ et les lignes de $Q$ suivant les mêmes blocs de taille $p$. On complète le dernier bloc par des zéros si nécessaire. Le produit $PQ$ est la somme des $\lceil q/p\rceil$ produits carrés correspondants. Chaque produit coûte $O(p^\omega)$ et son addition au total coûte $O(p^2)$. Puisque $q\ge p$ et $\omega\ge 2$, le **coût est $O(qp^{\omega-1})$**.

**1. (b)** On complète au besoin $P$ par un bloc identité diagonal pour atteindre la puissance de deux supérieure. La taille est alors inférieure à $2p$ si un complément est nécessaire. Pour une matrice triangulaire inférieure, l'identité suivante donne le calcul récursif de l'inverse, avec l'inversion scalaire en taille 1.

$$
\begin{pmatrix}
A & 0\\
B & D
\end{pmatrix}^{-1}
=
\begin{pmatrix}
A^{-1} & 0\\
-D^{-1}BA^{-1} & D^{-1}
\end{pmatrix}
$$

L'identité se vérifie par multiplication de blocs. Les blocs $A$ et $D$ sont triangulaires et héritent d'une diagonale sans zéros, donc sont inversibles. Dans le cas triangulaire supérieur, on transpose avant l'inversion puis on transpose le résultat. Pour une taille $h$ puissance de deux, l'inversion est de coût $I(h)\le 2I(h/2)+O(h^\omega)$. La somme par niveau est géométrique de raison $2^{1-\omega}<1$. On extrait l'inverse de la matrice de taille initiale et on le multiplie par $Q$. Le **coût total est $O(p^\omega)$**.

**2. (a)** Pour $q=0$, il n'y a aucun support à transformer. Pour $q\ge 1$, définissons les deux matrices par

$$P_{r\ell}=\langle C_{p+r},U_\ell\rangle$$

$$Q_{rj}=\langle C_{p+r},V_j\rangle$$

Les indices $r,\ell,j$ vont de 1 à $q$. La matrice $P$ est triangulaire inférieure à diagonale 1, par les hypothèses sur les $U_\ell$. Soit $X$ la solution de $PX=Q$. On pose

$$W_j=V_j+\sum_{\ell=1}^{q}X_{\ell j}U_\ell$$

Les produits avec $C_1,\ldots,C_p$ sont nuls pour chaque terme. Pour $C_{p+r}$, le produit vaut $Q_{rj}+(PX)_{rj}$, donc zéro. La coordonnée $p+q+j$ de $V_j$ vaut 1 et aucun $U_\ell$ n'a de coordonnée non nulle au-delà de $p+q$. Ainsi $W_j$ est un support dont la dernière coordonnée non nulle est encore $p+q+j$.

**2. (b)** Notons $\mathbf U$ et $\mathbf V$ les matrices $m\times q$ des colonnes de supports, et $D$ la matrice $q\times m$ des lignes $C_{p+1},\ldots,C_{p+q}$. L'algorithme `MiseAJour` calcule $P=D\mathbf U$ et $Q=D\mathbf V$ par 1(a), puis résout $PX=Q$ par 1(b). Il renvoie les colonnes de

$$\mathbf W=\mathbf V+\mathbf U X$$

Pour le dernier produit, on découpe les lignes de $\mathbf U$ en blocs de $q$ lignes, avec un complément par zéros au besoin. On effectue ainsi $\lceil m/q\rceil$ produits carrés de taille $q$. Les trois produits coûtent $O(mq^{\omega-1})$, la résolution coûte $O(q^\omega)$ et l'addition $O(mq)$. Pour $q\ge 1$, puisque $q\le m$ et $\omega\ge 2$, le **coût total est $O(mq^{\omega-1})$**.

**3. (a)** On utilise un tableau de supports $R$ initialisé par les singletons $\{a_j\}$. `Traiter(p, r)` traite les indices $p+1,\ldots,p+r$, dans l'ordre, et ne modifie dans $R$ que les cases de ce bloc. Les tableaux $C$ et $S$ consignent les cycles et les supports choisis.

```text
BaseMinimale2(G, T)
    pour j de 1 à N faire
        R[j] ← vecteur d'incidence de {a_j}
    Traiter(0, N)
    renvoyer C

Traiter(p, r)
    si r = 1 alors
        i ← p + 1
        S[i] ← R[i]
        C[i] ← CycleMinimal(G, S[i])
    sinon
        q ← r / 2
        Traiter(p, q)
        U ← S[p + 1 .. p + q]
        V ← R[p + q + 1 .. p + 2q]
        W ← MiseAJour(p, q, C[p + 1 .. p + q], U, V)
        R[p + q + 1 .. p + 2q] ← W
        Traiter(p + q, q)
```

**3. (b)** À l'entrée de `Traiter(p, r)`, le support $R[j]$ a sa dernière coordonnée non nulle en $j$ et annule les $p$ cycles déjà choisis. Cette propriété est vraie à la racine, puis à l'entrée du fils gauche. Après cet appel, les supports $U$ effectivement choisis annulent chacun les cycles précédant leur indice et ont un produit 1 avec leur propre cycle. La moitié droite $V$ n'a pas encore changé et annule les $p$ premiers cycles. Les conditions de Q2.5.2 sont réunies, et `MiseAJour` rétablit l'invariant pour le fils droit. À chaque feuille, le support est non nul et le cycle est de poids minimal pour ce support. Les feuilles réalisent donc une exécution de `BaseMinimale1` dans l'ordre des indices. **La correction résulte de Q2.2.**

Pour sommer les mises à jour, on utilise $q^{\omega-1}\le q^{3/2}$ pour $q\ge1$, puisque $\omega<2{,}39<5/2$. À la profondeur $d$, il y a $2^d$ mises à jour avec $q=N/2^{d+1}$. Leur coût cumulé à ce niveau est $O(mN^{3/2}2^{-d/2})$. La somme est $O(mN^{3/2})$. Comme $N\le m$ et $\sqrt m\le n$, elle est $O(m^2n)$. L'initialisation en $O(mN)$ est absorbée dans cette borne. Les $N$ appels à `CycleMinimal` coûtent au total $O(Nnm+Nn^2\log n)$. En réunissant les deux contributions,

$$\boxed{T_2=O(m^2n+mn^2\log n)}$$

## Bilan

La projection sur les arêtes hors de l'arbre identifie les coordonnées dans la base fondamentale. L'appariement avec des supports orthogonaux aux cycles déjà choisis permet ensuite de construire une base de poids minimal. Le graphe signé ramène le choix de chaque cycle à des calculs de plus courts chemins. La mise à jour par blocs réduit le coût total à $O(m^2n+mn^2\log n)$.

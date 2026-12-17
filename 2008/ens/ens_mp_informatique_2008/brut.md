# ENS MP — Informatique 2008 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures porte sur les cycles d’un graphe simple non orienté connexe. La première partie construit un arbre couvrant et énumère ses cycles fondamentaux. La seconde cherche une base de poids minimal de l’espace des cycles, en combinant des calculs sur le corps à deux éléments et des recherches de plus courtes chaînes.

On note $n$ le nombre de sommets et $m$ le nombre d’arêtes. Les listes `Adj` sont celles de l’énoncé. Les tableaux sont indexés à partir de 1 et les coûts sont donnés dans le pire cas.

## Partie 1. Arbres couvrants et cycles fondamentaux

### Q1.1

#### Solution

**1. (a)** Un cycle élémentaire de longueur $\lambda$ est représenté, avant répétition du premier sommet, par une suite de $\lambda$ sommets distincts. Il a donc au plus $n$ sommets. Le nombre de cycles est **fini**, majoré même avant identification des décalages circulaires par

$$\sum_{\lambda=3}^{n}\frac{n!}{(n-\lambda)!}.$$

**1. (b)** Choisissons un sommet et ne retenons d’abord que ce sommet, sans arête. Tant que les sommets retenus ne couvrent pas le graphe, la connexité fournit une arête reliant un sommet retenu à un sommet extérieur. Ajoutons cette arête et ce dernier sommet. La connexité est conservée et le nouveau sommet, de degré un, ne peut appartenir à un cycle. Après $n-1$ ajouts, **on a un arbre couvrant**.

**2.** Appliquons cette construction à un arbre couvrant $T$ lui-même. Elle sélectionne $n-1$ arêtes. Toute arête de $T$ laissée de côté fermerait une chaîne élémentaire du sous-graphe construit entre ses extrémités. En effet, une chaîne de longueur minimale ne peut répéter un sommet, sous peine de pouvoir être raccourcie. Sa longueur vaut au moins deux puisque le graphe est simple et que l’arête directe n’a pas été retenue. Il y aurait donc un cycle dans $T$. Ainsi **tout arbre couvrant a exactement $n-1$ arêtes**.

**3.** Le graphe contient un arbre couvrant. Il est lui-même un arbre si et seulement si aucune arête ne s’ajoute à cet arbre, donc si et seulement si $m=n-1$.

```text
SansCycleElem(Adj)
    compteur ← 0
    pour s de 1 à n
        pour t dans Adj[s]
            compteur ← compteur + 1
            si compteur > 2(n - 1)
                renvoyer faux
    renvoyer compteur = 2(n - 1)
```

Chaque arête figure deux fois dans les listes. Le dépassement du seuil est définitif. On visite au plus $n$ têtes de listes et $2(n-1)+1$ entrées. Le coût est **$O(n)$** avec cet arrêt anticipé, y compris pour un graphe dense.

### Q1.2

#### Solution

**1.** Les quatre arêtes incidentes à 3 forment une étoile couvrante. Sa structure d’adjacence est

```text
B[1] = [3]
B[2] = [3]
B[3] = [1, 2, 4, 5]
B[4] = [3]
B[5] = [3]
```

**2.** On retient les arêtes de découverte d’un parcours en largeur.

```text
ArbreCouvrant(Adj)
    pour s de 1 à n
        vu[s] ← faux
        B[s] ← liste vide
    F ← file vide
    vu[1] ← vrai
    enfiler(F, 1)
    tant que F est non vide
        s ← défiler(F)
        pour t dans Adj[s]
            si non vu[t]
                vu[t] ← vrai
                ajouter t en tête de B[s]
                ajouter s en tête de B[t]
                enfiler(F, t)
    renvoyer B
```

À chaque découverte, le graphe retenu s’agrandit d’un sommet et d’une seule arête le reliant à l’arbre courant. Il reste un arbre. Chaque sommet marqué finit par sortir de la file et tous ses voisins sont alors marqués ou le deviennent. Par connexité, tous les sommets sont donc atteints. Les deux insertions assurent la symétrie des listes.

Chaque sommet entre une fois dans la file. L’examen des listes porte sur $2m$ entrées et les insertions en tête prennent un temps constant. Le coût est **$\Theta(n+m)$**.

### Q1.3

#### Solution

**1.** La connexité de $T$ fournit une chaîne entre les extrémités $s,t$ d’une arête hors de l’arbre. Une chaîne de longueur minimale est élémentaire, car toute portion entre deux occurrences d’un sommet pourrait être supprimée. Deux chaînes élémentaires distinctes formeraient un cycle entre leur première divergence et la première rencontre ultérieure de l’une avec l’autre. Il y a donc **une unique chaîne élémentaire de $s$ à $t$ dans $T$**. L’arête extérieure la ferme en un cycle de longueur au moins trois.

**2. (a)** Appelons *corde* toute arête extérieure à $T$. Il y en a $N=m-n+1$. Chaque cycle fondamental contient sa propre corde et aucune autre. Ces $N$ cycles sont distincts et de longueur au plus $n$. Comme $m\leq n(n-1)/2$, on obtient

$$\boxed{L_T\leq \frac{n(n-1)(n-2)}{2}}.$$

**2. (b)** Le graphe est complet. Pour une étoile, chaque paire de feuilles donne un triangle, donc

$$\boxed{L_{\text{étoile}}=\frac{3(n-1)(n-2)}{2}}.$$

Pour l’arbre chemin $(1,2,\ldots,n)$, il y a $n-d$ paires de sommets à distance $d$. Elles donnent des cordes dès que $d\geq 2$. Chacune fournit un cycle de longueur $d+1$. La somme des longueurs pour cet arbre vaut donc

$$\sum_{d=2}^{n-1}(n-d)(d+1).$$

Le terme général se développe en $-d^2+(n-1)d+n$. En sommant depuis 1 et en retranchant le terme $2(n-1)$, on trouve

$$L_{\text{chemin}}=-\frac{(n-1)n(2n-1)}{6}+\frac{n(n-1)^2}{2}+n(n-1)-2(n-1).$$

La factorisation donne donc

$$\boxed{L_{\text{chemin}}=\frac{(n-1)(n-2)(n+6)}{6}}.$$

Les ordres sont respectivement **$\Theta(n^2)$ et $\Theta(n^3)$**.

**3. (a)** Construisons implicitement $T$ par un parcours en profondeur récursif. Le paramètre `p` est le père et `h` la profondeur. Le numéro 0 désigne l’absence de père.

```text
Phi(Adj)
    vu[1..n] ← faux
    résultat ← liste vide

    procédure Visiter(x, p, h)
        vu[x] ← vrai
        père[x] ← p
        prof[x] ← h
        pour y dans Adj[x]
            si non vu[y]
                Visiter(y, x, h + 1)
            sinon si y ≠ p et prof[y] < h
                cycle ← [y]
                z ← x
                tant que z ≠ y
                    ajouter z en tête de cycle
                    z ← père[z]
                ajouter y en tête de cycle
                ajouter cycle en tête de résultat

    Visiter(1, 0, 0)
    renvoyer résultat
```

Les arêtes de découverte forment un arbre couvrant comme en Q1.2. Pour toute arête, le premier de ses deux sommets à être découvert ne termine pas son appel avant la découverte du second, puisqu’il examine cette arête. Le second est donc son descendant. Le test sélectionne chaque corde exactement une fois, du descendant $x$ vers l’ancêtre $y$, en excluant l’arête du père. La liste construite suit la branche de $y$ à $x$ et se ferme par la corde. On renvoie bien **$\varphi(G,T)$**.

**3. (b)** Hors construction des listes de cycles, le parcours coûte $\Theta(n+m)$. Chaque remontée et les insertions associées coûtent un temps proportionnel à la longueur du cycle produit. Le coût total est $\Theta(n+m+L_T)$. Par connexité, pour $n\geq 2$, il vaut **$\Theta(m+L_T)$**. Il est constant pour le sommet isolé.

## Partie 2. Bases minimales de l’espace des cycles

Le graphe contient au moins un cycle et les poids des arêtes sont positifs ou nuls. On fixe un arbre couvrant $T=(S,A')$ et on numérote d’abord les $N=m-n+1$ cordes. Les opérations sur les vecteurs d’incidence se font dans $\mathbb K=\mathbb F_2$. Un support est un ensemble non vide de cordes.

### Q2.1

#### Solution

**1. (a)** On a $0e=\varnothing$ et $1e=e$. En caractéristique deux, **$-e=e$**. Une arête commune a pour coefficient $1+1=0$ dans la somme. Ainsi

$$\boxed{e+f=(e\setminus f)\cup(f\setminus e)}.$$

**1. (b)** Seules les arêtes communes contribuent au produit scalaire, chacune pour un. Ainsi $\langle e,f\rangle=1$ exactement lorsque **le nombre d’arêtes communes est impair**.

**2.** Soit $a$ une corde du support $S$. Le seul élément de $S$ figurant dans $\varphi_a$ est $a$. Le cycle **$C=\varphi_a$** convient.

**3.** Les restrictions des cycles fondamentaux aux $N$ premières coordonnées sont les vecteurs canoniques de $\mathbb K^N$. La famille est donc libre.

Tout élément de $\mathcal C(G)$ a ses degrés pairs, car chaque cycle élémentaire a cette propriété et les parités des degrés s’ajoutent. Réciproquement, un ensemble non vide d’arêtes à degrés pairs contient un cycle élémentaire. En effet, dans une composante contenant une arête, considérons une chaîne élémentaire de longueur maximale. Son extrémité a un degré pair non nul. Elle possède donc, outre son prédécesseur, un autre voisin. Celui-ci est déjà sur la chaîne par maximalité, ce qui ferme un cycle. En retirant ses arêtes puis en recommençant, on décompose l’ensemble en cycles élémentaires disjoints en arêtes.

Pour $D\in\mathcal C(G)$, ajoutons à $D$ le cycle fondamental de chacune de ses cordes. Le résultat est à degrés pairs et inclus dans l’arbre. Il est donc vide, faute de pouvoir contenir un cycle. On a ainsi

$$D=\sum_{a\in D\setminus A'}\varphi_a.$$

Par conséquent, **$\varphi(G,T)$ est une base de $\mathcal C(G)$** et

$$\boxed{\dim\mathcal C(G)=m-n+1}.$$

### Q2.2

#### Solution

**1.** La forme linéaire $D\mapsto\langle D,S_i\rangle$ s’annule sur les cycles précédents, donc sur leur espace engendré. Elle vaut 1 sur $C_i$. Ainsi

$$\boxed{C_i\notin\operatorname{Vect}(C_1,\ldots,C_{i-1})}.$$

De plus $C_1$ est non nul pour la même raison. Les $N$ cycles constituent donc une base.

**2.** Montrons par récurrence qu’une base de poids minimal peut contenir les $i$ premiers cycles choisis. Pour $i=0$, une telle base existe par finitude et par Q2.1. Soit $B$ une base minimale contenant les $i-1$ premiers cycles. Décomposons

$$C_i=\sum_{D\in B}\alpha_D D.$$

Appliquons la forme linéaire associée au support courant.

$$1=\sum_{D\in B}\alpha_D\langle D,S_i\rangle.$$

Il existe donc un même $D$ de coefficient $\alpha_D=1$ et de produit $\langle D,S_i\rangle=1$. Il ne fait pas partie des cycles déjà imposés. Son coefficient permet d’exprimer $D$ à l’aide de $C_i$ et des autres éléments de $B$. Le remplacement de $D$ par $C_i$ conserve donc une base.

Le choix minimal de $C_i$ assure $w(C_i)\leq w(D)$. En effet, même si $D$ se décompose en plusieurs cycles élémentaires, l’un d’eux a un produit impair avec $S_i$ et son poids ne dépasse pas celui de $D$. Le remplacement conserve la minimalité et établit l’hérédité. Au rang $N$, **$\{C_1,\ldots,C_N\}$ est une base minimale**.

### Q2.3

#### Solution

**1. (a)** Il suffit de chercher un support parmi les $i$ premières cordes. On a $i-1$ équations homogènes pour $i$ inconnues. On échelonne la matrice de ces équations sur $\mathbb K$.

```text
Support(C, i)
    H ← copie des lignes C[1], ..., C[i-1] limitées aux colonnes 1..i
    r ← 0
    pour j de 1 à i
        chercher k entre r + 1 et i - 1 tel que H[k,j] = 1
        si un tel k existe
            r ← r + 1
            échanger les lignes k et r de H
            pivot[r] ← j
            pour t de r + 1 à i - 1
                si H[t,j] = 1
                    H[t] ← H[t] + H[r]
    x[1..m] ← 0
    choisir f dans 1..i absent de pivot[1..r]
    x[f] ← 1
    pour t de r à 1 par pas de -1
        j ← pivot[t]
        pour k de j + 1 à i
            x[j] ← x[j] + H[t,k] × x[k]
    renvoyer x
```

Les opérations de lignes préservent le noyau. Comme $r<i$, la coordonnée libre choisie existe. La remontée résout chaque équation pivot, la soustraction étant l’addition. Le vecteur est non nul, nul sur l’arbre et orthogonal à chaque cycle précédent.

**1. (b)** Il y a au plus $i$ pivots, chacun demandant au plus $i$ additions de lignes de taille $i$. La remontée coûte $O(i^2)$ et le vecteur résultat demande $O(m)$ opérations. Le coût d’un appel est **$O(i^3+m)$**. En prenant $S_1=\{a_1\}$ et en sommant, on obtient $O(N^4+mN)$, soit **$O(m^4)$**.

**2. (a)** Initialisons $R_j^{(1)}=\{a_j\}$ pour chaque corde. À l’itération $i$, prenons $S_i=R_i^{(i)}$ et déterminons $C_i$ comme dans `BaseMinimale1`. Pour $j>i$, posons

$$\boxed{R_j^{(i+1)}=R_j^{(i)}+\langle C_i,R_j^{(i)}\rangle S_i}.$$

Le produit avec $C_i$ devient nul puisque $\langle C_i,S_i\rangle=1$. Les orthogonalités antérieures sont préservées par linéarité. Avec $S_i$ conservé, ces additions sont des opérations de colonnes inversibles. La suppression de $S_i$ laisse ensuite une famille libre. Ses vecteurs sont donc non nuls et n’utilisent toujours que les cordes.

**2. (b)** La mise à jour peut se faire en place. `CycleMinimum` désigne la recherche d’un cycle de poids minimal de produit 1 avec le support indiqué.

```text
BaseMinimale1(G, T)
    pour j de 1 à N
        R[j] ← vecteur d’incidence de {a_j}
    pour i de 1 à N
        S[i] ← R[i]
        C[i] ← CycleMinimum(G, S[i])
        pour j de i + 1 à N
            si produit(C[i], R[j]) = 1
                R[j] ← R[j] + S[i]
    renvoyer C
```

Chaque paire d’indices $i<j$ occasionne un produit scalaire et au plus une addition de vecteurs de taille $m$. Avec l’initialisation, le coût des seuls supports est **$O(mN^2)$, donc $O(m^3)$**.

### Q2.4

#### Solution

**1.** Toutes les arêtes des deux dessins ont un poids nul. Le graphe $G$ est formé de deux triangles de sommet commun 1.

```text
2       4
| \   / |
|   1   |
| /   \ |
3       5
```

Les seules arêtes changeant de signe sont les copies de $(2,3)$ et de $(4,5)$. On obtient le graphe $G_i$ suivant.

```text
          2+ -------- 3-
         /              \
        / 3+ -------- 2- \
       / /              \ \
      1+                  1-
       \ \              / /
        \ 4+ -------- 5- /
         \              /
          5+ -------- 4-
```

Il comporte dix sommets et douze arêtes. Les quatre chaînes dessinées ont les mêmes extrémités $1^+$ et $1^-$.

**2. (a)** En oubliant les signes, on projette $\sigma$ sur une chaîne fermée de $G$. Notons $C$ l’ensemble des arêtes traversées un nombre impair de fois. À chaque sommet le nombre total d’incidences de la chaîne est pair, donc le degré dans $C$ est pair. Le passage de $s^+$ à $s^-$ impose un nombre impair de traversées d’arêtes du support. Ainsi

$$\boxed{\langle C,S_i\rangle=1}.$$

En particulier $C$ est non vide. Par Q2.1, il est une union de cycles élémentaires disjoints en arêtes. Comme on conserve au plus un exemplaire de chaque arête parcourue et que les poids sont positifs ou nuls,

$$\boxed{w(C)\leq w(\sigma)}.$$

**2. (b)** Il suffit de basculer la coordonnée de chaque arête à chaque passage.

```text
Projection(chaine, m)
    x[1..m] ← 0
    pour j de 1 à longueur(chaine)
        k ← chaine[j]
        x[k] ← 1 - x[k]
    renvoyer x
```

Après chaque itération, chaque bit donne la parité du nombre de passages déjà lus sur l’arête correspondante. Le coût est **$\Theta(m+\lambda)$**.

**2. (c)** Calculons les distances dans $G_i$ et posons

$$\mu=\min_{t\in S}\delta(t^+,t^-).$$

Soit $D\in\mathcal C(G)$ tel que $\langle D,S_i\rangle=1$. Sa décomposition en cycles élémentaires disjoints en arêtes contient un cycle $F$ de produit 1 avec $S_i$. Choisissons un sommet $t$ de $F$. Le tour de ce cycle se relève en une chaîne de $t^+$ à $t^-$ de même poids, car le nombre de changements de signe est impair. Par définition des distances,

$$\delta(t^+,t^-)\leq w(F).$$

On a donc

$$\mu\leq w(F).$$

Comme $w(F)\leq w(D)$, on obtient une borne inférieure pour tout $D$ admissible. Un tel cycle existe par Q2.1. Depuis un sommet quelconque, on peut rejoindre ce cycle, en faire le tour puis revenir par la chaîne de l’aller en sens inverse. Les changements de signe de l’aller et du retour se compensent. Toutes les distances considérées sont donc finies.

Pour $\sigma$ de poids $\mu$, le cycle projeté est admissible et son poids est au plus $\mu$. Ainsi

$$\boxed{w(C)=\mu}.$$

C’est bien **le poids minimal parmi les éléments de $\mathcal C(G)$ de produit 1 avec $S_i$**.

**3. (a)** On compare les distances pour les $n$ sommets avant de projeter la meilleure chaîne.

```text
CycleMinimum(G, support)
    meilleur ← +∞
    pour s de 1 à n
        (d, chaine) ← PlusCourteChaine(G, support, s)
        si d < meilleur
            meilleur ← d
            témoin ← chaine
    renvoyer Projection(témoin, m)
```

On conserve le tableau témoin par référence. D’après 2. (c), l’algorithme est correct. L’écriture du tableau explicite est comprise dans le coût de `PlusCourteChaine`, donc la projection finale coûte $O(m+n\log n)$ au plus. Les $n$ appels donnent un coût total de **$O(n(m+n\log n))$**.

**3. (b)** Les supports coûtent $O(mN^2)$ et les $N$ cycles coûtent $O(Nn(m+n\log n))$. En utilisant $N\leq m$ et $n\leq m$ puisque $G$ possède un cycle, le coût de `BaseMinimale1` est

$$\boxed{O(m^3+mn^2\log n)}.$$

### Q2.5

#### Solution

**1. (a)** Posons $b=\lceil q/p\rceil$. Découpons $P$ en blocs de $p$ colonnes. Découpons de même $Q$ en blocs de $p$ lignes. En complétant les derniers blocs par des zéros, on a

$$PQ=P_1Q_1+\cdots+P_bQ_b.$$

Les $b$ appels à `MulMat` coûtent $O(bp^\omega)$. Les copies et additions coûtent $O(bp^2)$. Comme $\omega\geq 2$ et $q\geq p$, le total est **$O(qp^{\omega-1})$**.

**1. (b)** Calculons l’inverse triangulaire par blocs, quitte à compléter $P$ par un bloc diagonal identité jusqu’à la puissance de deux suivante. Pour une matrice triangulaire inférieure, la multiplication par blocs donne sur $\mathbb K$

$$\begin{pmatrix}A&0\\ B&D\end{pmatrix}^{-1}=\begin{pmatrix}A^{-1}&0\\ D^{-1}BA^{-1}&D^{-1}\end{pmatrix}.$$

Le signe du bloc inférieur gauche vient de $-1=1$ dans $\mathbb K$. Les deux blocs diagonaux, de même taille, sont triangulaires inversibles. On calcule leurs inverses récursivement, avec le cas scalaire immédiat. Le cas supérieur se traite en transposant avant et après l’inversion.

Le coût vérifie $I(p)=2I(p/2)+O(p^\omega)$ pour les puissances de deux. Les majorants par niveau sont géométriques de raison $2^{1-\omega}<1$. Le complément éventuel multiplie l’ordre de la matrice par moins de deux. On extrait l’inverse utile puis on forme **$X=P^{-1}Q$ en $O(p^\omega)$** au total.

**2. (a)** Notons $U$ et $V$ les matrices à $q$ colonnes des supports correspondants. Soit $H$ la matrice de taille $q\times m$. Sa ligne de rang $r$ est le transposé du vecteur d’incidence de $C_{p+r}$. Posons $P=HU$ et $Q=HV$, soit

$$P_{r\ell}=\langle C_{p+r},U_\ell\rangle.$$

$$Q_{r\ell}=\langle C_{p+r},V_\ell\rangle.$$

Pour $r<\ell$, le premier produit est nul. Pour $r=\ell$, il vaut 1. Ainsi $P$ est triangulaire inférieure à diagonale unité. Résolvons $PX=Q$ et posons

$$\boxed{W=V+UX}.$$

Alors $HW=Q+PX$ est nul en caractéristique deux. Les $p$ premières orthogonalités sont aussi conservées, puisqu’elles valent pour toutes les colonnes de $U$ et de $V$.

Chaque colonne de $UX$ est nulle au-delà de la ligne $p+q$. Le dernier 1 de $V_\ell$, à la ligne $p+q+\ell$, est donc toujours le dernier 1 de $W_\ell$. Cette ligne est au plus $N$. Les colonnes obtenues sont bien **des supports** et gardent la structure requise.

**2. (b)** Si $q=0$, l’ensemble à renvoyer est vide. Sinon, on utilise les calculs précédents.

```text
MiseAJour(C, p, U, V, q)
    former H avec les transposés de C[p+1], ..., C[p+q]
    P ← ProduitRectangulaire(H, U)
    Q ← ProduitRectangulaire(H, V)
    X ← RésolutionTriangulaire(P, Q)
    pour début de 1 à m par pas de q
        J ← début..min(début + q - 1, m)
        W[J] ← V[J] + MulMat(U[J], X)
    renvoyer W
```

Les tranches se suivent sans recouvrement. Le dernier bloc est complété par des lignes nulles si nécessaire, puis tronqué. Par 1. (a), chacun des deux premiers produits coûte $O(mq^{\omega-1})$. Il en est de même pour les $\lceil m/q\rceil$ produits du dernier calcul pris ensemble. La résolution coûte $O(q^\omega)$, les copies et additions $O(mq)$. Comme $q\leq m$, le coût de `MiseAJour` est **$O(mq^{\omega-1})$**.

**3. (a)** Les colonnes `R` et les cycles `C` sont partagés entre les appels. Un intervalle `R[u..v]` désigne les colonnes d’indices $u$ à $v$ inclus. On initialise les supports par les singletons des cordes.

```text
BaseMinimale2(G, T)
    pour j de 1 à N
        R[j] ← vecteur d’incidence de {a_j}

    procédure Traiter(p, r)
        si r = 1
            C[p+1] ← CycleMinimum(G, R[p+1])
        sinon
            q ← r / 2
            Traiter(p, q)
            U ← R[p+1..p+q]
            V ← R[p+q+1..p+2q]
            R[p+q+1..p+2q] ← MiseAJour(C, p, U, V, q)
            Traiter(p+q, q)

    Traiter(0, N)
    renvoyer C
```

**3. (b) Correction.** À l’entrée de `Traiter(p, r)`, chaque colonne d’indice $j$ du bloc a son dernier 1 en ligne $j$ et est orthogonale aux $p$ cycles précédents. À la sortie, elle garde ce dernier 1, est orthogonale à tous les cycles d’indices strictement inférieurs à $j$ et a servi à choisir $C_j$ de poids minimal parmi ceux de produit 1 avec elle.

L’entrée initiale vérifie l’invariant. Le cas $r=1$ découle de Q2.4. Pour $r=2q$, le premier appel donne les colonnes définitives $U$ et leurs cycles. Les colonnes $V$ sont encore inchangées. Les hypothèses de 2. (a) sont donc satisfaites. `MiseAJour` établit l’invariant d’entrée du second appel, qui achève le traitement sans modifier les colonnes de gauche. La récurrence est justifiée car $N$ est une puissance de deux. Les choix sont ceux permis par `BaseMinimale1`, donc **la base est minimale** d’après Q2.2.

**Coût.** Les $N$ feuilles coûtent $O(Nn(m+n\log n))$. À profondeur $d$ avant les feuilles, il y a $2^d$ mises à jour de demi-taille $N/2^{d+1}$. Le coût cumulé de ce niveau est

$$O\left(mN^{\omega-1}2^{-d(\omega-2)}\right).$$

Pour $\omega>2$, la somme est $O(mN^{\omega-1})$, donc $O(m^\omega)$. Comme $m\leq n^2$ et $2(\omega-2)<1$, on a $m^{\omega-2}\leq n$. Cette somme est donc $O(m^2n)$.

Pour $\omega=2$, les niveaux coûtent ensemble $O(mN\log N)$. Comme $\log N=O(\log n)$, on obtient encore $O(m^2n)$. Si $N=1$, il n’y a aucune mise à jour. En incluant l’initialisation en $O(mN)$ et les feuilles, on obtient pour `BaseMinimale2`

$$\boxed{O(m^2n+mn^2\log n)}.$$

## Bilan

Les $m-n+1$ cycles fondamentaux forment une base dont la longueur totale dépend de l’arbre choisi. Pour minimiser le poids, on impose à chaque nouveau cycle une intersection impaire avec un support orthogonal aux cycles précédents. Le graphe signé permet de choisir ce cycle par des recherches de plus courtes chaînes. La mise à jour des supports par blocs ramène le coût total à **$O(m^2n+mn^2\log n)$** sous les hypothèses de Q2.5.

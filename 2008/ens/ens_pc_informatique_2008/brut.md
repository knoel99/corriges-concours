# ENS PC — Informatique 2008 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve de quatre heures des ENS de Paris et Lyon (PC, groupe I) porte sur les cycles d'un graphe simple non orienté connexe $G=(S,A)$ à $n$ sommets et $m$ arêtes. La première partie construit un arbre couvrant et ses cycles fondamentaux. La seconde cherche une base de poids minimal de l'espace des cycles, à l'aide de plus courts chemins et de calculs matriciels sur le corps à deux éléments.

On utilise un pseudo-code à tableaux indexés à partir de 1. Les coûts sont évalués dans le pire cas. Les procédures locales ont accès aux tableaux de la procédure principale.

## Partie 1 — Arbres couvrants et cycles fondamentaux

### Q1.1

#### Solution

**1. (a)** Un cycle élémentaire de longueur $\ell$ se décrit par $\ell$ sommets distincts suivis du premier. Il y a au plus $n^\ell$ descriptions pour chaque longueur, et les longueurs possibles vont de 3 à $n$. **Le nombre de cycles élémentaires est fini.**

**1. (b)** Tant qu'il reste un cycle élémentaire, supprimons une de ses arêtes. Les autres arêtes du cycle permettent encore de joindre ses extrémités, donc de remplacer tout passage par l'arête supprimée. La connexité est préservée. Le nombre d'arêtes décroît strictement, donc le procédé s'arrête. Le graphe final, connexe et sans cycle élémentaire sur les mêmes sommets, est **un arbre couvrant de $G$**.

**2.** Raisonnons par récurrence sur le nombre de sommets d'un arbre. Un arbre à un sommet n'a aucune arête. Dans un arbre à au moins deux sommets, prenons une chaîne élémentaire de longueur maximale. Si une extrémité avait un voisin hors de la chaîne, on pourrait prolonger celle-ci. Un voisin sur la chaîne autre que son voisin immédiat créerait un cycle. Cette extrémité est donc de degré 1.

Sa suppression avec son unique arête laisse un arbre. En effet, une chaîne de longueur minimale entre deux sommets restants ne passe pas par cette feuille, et la suppression ne crée aucun cycle. Par récurrence il reste $n-2$ arêtes. **Tout arbre couvrant a donc exactement $n-1$ arêtes.**

**3.** Comme $G$ est connexe, il contient un arbre couvrant. Si $m=n-1$, cet arbre utilise toutes les arêtes de $G$. Réciproquement, si $G$ est sans cycle élémentaire, c'est lui-même un arbre. Il suffit de compter les entrées des listes d'adjacence, chaque arête y figurant deux fois.

```text
SansCycleElem(Adj)
    total ← 0
    pour s de 1 à n faire
        pour chaque t dans Adj[s] faire
            total ← total + 1
            si total > 2 × (n − 1) alors
                renvoyer faux
    renvoyer vrai
```

Si le seuil n'est pas dépassé, il est nécessairement atteint puisque $m\ge n-1$. Le programme examine au plus $2n-1$ entrées et parcourt au plus $n$ listes. Sur un arbre il parcourt toutes les listes. **Le coût dans le pire cas est $\Theta(n)$.**

### Q1.2

#### Solution

**1.** Les quatre arêtes successives de la chaîne $(1,2,3,4,5)$ appartiennent à $A$. Cette chaîne couvre les cinq sommets et n'a aucun cycle. Elle donne l'arbre suivant.

| Sommet | Liste d'adjacence dans l'arbre |
| --- | --- |
| 1 | 2 |
| 2 | 1, 3 |
| 3 | 2, 4 |
| 4 | 3, 5 |
| 5 | 4 |

**2.** On retient les arêtes de découverte d'un parcours en profondeur.

```text
ArbreCouvrant(Adj)
    T ← tableau de n listes vides distinctes
    vu ← tableau de n valeurs faux

    procédure Visiter(s)
        vu[s] ← vrai
        pour chaque t dans Adj[s] faire
            si non vu[t] alors
                ajouter t en tête de T[s]
                ajouter s en tête de T[t]
                Visiter(t)

    Visiter(1)
    renvoyer T
```

Chaque appel marque un nouveau sommet. Une arête retenue rattache un sommet neuf à l'arbre déjà construit, ce qui conserve la connexité et l'absence de cycle. Si un sommet restait non visité, la première arête menant à un sommet non visité sur une chaîne issue de 1 aurait déclenché sa visite. Les listes obtenues décrivent chaque arête dans les deux sens. Elles forment donc **la structure d'adjacence d'un arbre couvrant**.

L'initialisation et les $n$ appels coûtent $\Theta(n)$ hors parcours des listes. Chaque entrée est examinée une fois et les insertions en tête sont de coût constant. **Le coût total est $\Theta(n+m)$.**

### Q1.3

#### Solution

**1.** L'arbre $T$ est connexe, donc il existe une chaîne entre les extrémités de $a=(s,t)$. Une chaîne de longueur minimale est élémentaire puisqu'on peut retrancher tout détour entre deux passages par un même sommet. Si deux chaînes élémentaires différaient, suivons l'une depuis leur première divergence jusqu'à sa première rencontre ultérieure avec l'autre. Les deux tronçons entre ces sommets formeraient un cycle élémentaire de $T$. **La chaîne élémentaire est unique.**

Comme $a$ n'est pas dans $T$, cette chaîne a au moins deux arêtes. La fermeture donne bien un cycle élémentaire $\varphi_a$, dont $a$ est l'unique arête hors de $T$.

**2. (a)** Les $m-n+1$ arêtes hors de $T$ donnent autant de cycles distincts, de longueur au plus $n$. Ainsi $L_T\le n(m-n+1)$. Le graphe simple a au plus $\binom n2$ arêtes, d'où

$$\boxed{L_T\le \frac{n(n-1)(n-2)}{2}}$$

**2. (b)** Le graphe est complet. Dans l'étoile de centre 1, chaque paire de feuilles donne un triangle. Ainsi

$$\boxed{L_{\text{étoile}}=3\binom{n-1}{2}}$$

Dans la chaîne $(1,2,\ldots,n)$, il y a $n-d$ paires à distance $d$. Pour $d\ge 2$, chacune fournit un cycle de longueur $d+1$.

Comptons d'abord les distances de toutes les paires. La coupure après le sommet $k$ sépare $k(n-k)$ paires. En sommant sur les coupures, on compte chaque paire autant de fois que sa distance. Les sommes des entiers et de leurs carrés donnent une distance cumulée de $\binom{n+1}{3}$.

On retranche les $n-1$ distances égales à 1 et on ajoute une unité pour la fermeture de chaque cycle. Il vient

$$L_{\text{chaîne}}=\binom{n-1}{2}+\binom{n+1}{3}-(n-1)$$

$$\boxed{L_{\text{chaîne}}=\frac{(n-1)(n-2)(n+6)}{6}}$$

Les ordres de grandeur sont donc **$\Theta(n^2)$ pour l'étoile et $\Theta(n^3)$ pour la chaîne**.

**3. (a)** On construit implicitement l'arbre de Q1.2. Un sommet est actif entre le début et la fin de son appel récursif. Pour une arête hors de l'arbre, on parcourt la chaîne de l'ancêtre au descendant, puis on referme vers l'ancêtre.

```text
Phi(Adj)
    état ← tableau de n valeurs neuf
    père ← tableau de n zéros
    cycles ← liste vide

    procédure Explorer(s)
        état[s] ← actif
        pour chaque t dans Adj[s] faire
            si état[t] = neuf alors
                père[t] ← s
                Explorer(t)
            sinon si état[t] = actif et t ≠ père[s] alors
                L ← [t]
                x ← s
                tant que x ≠ t faire
                    ajouter x en tête de L
                    x ← père[x]
                ajouter t en tête de L
                ajouter L en tête de cycles
        état[s] ← fini

    Explorer(1)
    renvoyer cycles
```

Si $s$ est découvert avant son voisin $t$, ce dernier est découvert avant la fin de l'appel en $s$, au plus tard lors de l'examen de cette arête. Ainsi $t$ est un descendant de $s$. Pour une arête hors de l'arbre, le descendant trouve donc l'ancêtre actif et distinct de son père. Dans l'autre sens, l'ancêtre trouve le descendant déjà fini. Les arêtes de l'arbre conduisent à un appel ou au test d'exclusion du père.

Les ajouts en tête rétablissent l'ordre de la chaîne de l'ancêtre au descendant. Le sommet placé initialement dans `L` assure la fermeture. **Chaque cycle fondamental est produit exactement une fois.**

**3. (b)** Le parcours coûte $\Theta(n+m)$. Pour chaque arête hors de l'arbre, les remontées et les insertions coûtent un temps proportionnel à la longueur du cycle produit. Comme $n\le m+1$, le coût est **$\Theta(1+m+L_T)$**, soit $\Theta(m+L_T)$ dès qu'il y a une arête.

## Partie 2 — Bases minimales de l'espace des cycles

Les poids sont non négatifs. On fixe l'arbre couvrant $T=(S,A')$ et l'on appelle **cordes** les arêtes hors de $T$, numérotées de 1 à $N=m-n+1$. Il existe au moins une corde. On travaille sur $\mathbb K=\mathbb F_2$, en identifiant les ensembles d'arêtes et leurs vecteurs d'incidence. Un support est un ensemble non vide de cordes.

### Q2.1

#### Solution

**1. (a)** Le multiple $\alpha e$ représente l'ensemble vide si $\alpha=0$ et redonne la partie initiale si $\alpha=1$. L'opposé de $e$ est **$e$ lui-même**. L'addition coordonnée par coordonnée conserve les arêtes présentes dans un seul des deux ensembles. Elle donne **la différence symétrique**.

$$e+f=(e\setminus f)\cup(f\setminus e)$$

**1. (b)** Chaque arête commune contribue pour 1 au produit scalaire, les autres pour 0. Le produit scalaire vaut donc 1 **si et seulement si le nombre d'arêtes communes est impair**.

**2.** Soit $a$ une arête du support considéré, noté ici $H$. La seule corde du cycle fondamental $\varphi_a$ est $a$. Ainsi son intersection avec $H$ est le singleton $\{a\}$, d'où

$$\boxed{\langle\varphi_a,H\rangle=1}$$

**3.** Restreints aux $N$ coordonnées des cordes, les cycles fondamentaux forment la base canonique de $\mathbb K^N$. Ils sont donc libres.

Tout élément $D$ de $\mathcal C(G)$ a des degrés pairs en chaque sommet. C'est vrai des cycles élémentaires et la parité des degrés se conserve par somme modulo 2. Ajoutons à $D$ le cycle fondamental de chacune de ses cordes. Le reste a encore des degrés pairs et ne contient que des arêtes de $T$. Or une forêt ayant une arête possède une composante non triviale avec une feuille, de degré 1. Le reste est donc vide. On a prouvé

$$\boxed{D=\sum_{a\in D\setminus A'}\varphi_a}$$

Par conséquent **$\varphi(G,T)$ est une base de $\mathcal C(G)$, de dimension $N$.**

Réciproquement, tout ensemble non vide d'arêtes à degrés pairs est une union de cycles élémentaires disjoints en arêtes. En effet, dans une composante ayant une arête, l'extrémité d'une chaîne élémentaire maximale a au moins deux voisins. Un voisin autre que le précédent est déjà sur la chaîne par maximalité, ce qui donne un cycle élémentaire. Retirons ses arêtes. Les degrés restent pairs et le nombre d'arêtes décroît. L'itération donne la décomposition annoncée.

### Q2.2

#### Solution

**1.** À l'étape $i$, le produit scalaire avec $S_i$ est nul sur tout l'espace engendré par les cycles précédents. Il vaut 1 sur $C_i$. Ainsi **$C_i$ est indépendant des cycles précédents**. Le premier cycle est non nul, donc les $N$ cycles forment une base par Q2.1.

**2.** Une base de poids minimal existe par finitude. Montrons par récurrence qu'il en existe une contenant les $i$ premiers choix de `BaseMinimale1`. C'est vrai pour le préfixe vide.

Supposons que la base minimale $B$ contienne les $i-1$ premiers choix. Tout coefficient non nul vaut 1. Le développement de $C_i$ est donc la somme des éléments d'une partie $F$ de $B$. Par bilinéarité,

$$\sum_{D\in F}\langle D,S_i\rangle=1$$

Il existe donc $D$ dans $F$ de produit 1 avec $S_i$. Il n'appartient pas au préfixe déjà fixé. D'après Q2.1, ce vecteur non nul est un cycle au sens de l'énoncé. Il était admissible à l'étape $i$, donc $w(C_i)\le w(D)$.

Remplaçons $D$ par $C_i$. Comme le coefficient de $D$ dans le développement vaut 1, on retrouve ce vecteur en ajoutant à $C_i$ les autres termes de $F$.

La nouvelle famille engendre encore l'espace et compte $N$ vecteurs. C'est une base de poids au plus égal à celui de $B$, donc minimale, qui contient le préfixe prolongé. Au rang $N$, **la base produite par `BaseMinimale1` est minimale**.

### Q2.3

#### Solution

**1. (a)** Les $i$ premières cordes suffisent. En imposant que les autres coordonnées soient nulles, on obtient un système homogène de $i-1$ équations à $i$ inconnues. Le programme suivant élimine chaque pivot dans toutes les autres lignes. Les sommes de vecteurs sont prises sur $\mathbb F_2$.

```text
Support(C[1], …, C[i − 1])
    H ← copie des i premières coordonnées de chaque C[k] en ligne k
    r ← 0
    pour j de 1 à i faire
        chercher h entre r + 1 et i − 1 tel que H[h,j] = 1
        si un tel h existe alors
            r ← r + 1
            échanger les lignes r et h de H
            pivot[r] ← j
            pour k de 1 à i − 1 faire
                si k ≠ r et H[k,j] = 1 alors
                    H[k] ← H[k] + H[r]
    x ← tableau de m zéros
    f ← un indice de 1 à i absent de pivot[1..r]
    x[f] ← 1
    pour k de 1 à r faire
        x[pivot[k]] ← H[k,f]
    renvoyer x
```

Les opérations sur les lignes préservent les solutions. Les colonnes pivots forment l'identité sur les $r$ premières lignes et les lignes restantes sont nulles. Il reste au moins une colonne libre. Avec $x_f$ fixée à 1 et toutes les autres variables libres à 0, chaque équation impose la valeur affectée au pivot, car l'opposé est identique au scalaire. **Le vecteur renvoyé est un support orthogonal aux cycles donnés.**

**1. (b)** On effectue au plus $i^2$ additions de lignes de longueur $i$. La recherche des pivots, la copie et la recherche d'une colonne libre coûtent au plus $O(i^2)$, la sortie $O(m)$. Le coût d'un appel est **$O(m+i^3)$**.

On prend $S_1=\{a_1\}$. En sommant jusqu'à $N$, on obtient $O(mN+N^4)$, donc **$O(m^4)$** pour les seuls supports.

**2. (a)** Initialisons $R_j^{(1)}=\{a_j\}$. Ces supports sont libres. À l'étape $i$, choisissons $S_i=R_i^{(i)}$ et calculons le cycle $C_i$ prescrit. Pour chaque $j>i$, posons

$$\boxed{R_j^{(i+1)}=R_j^{(i)}+\langle C_i,R_j^{(i)}\rangle S_i}$$

Les deux termes annulent les cycles précédents. Le produit avec $C_i$ devient nul car $\langle C_i,S_i\rangle=1$ et les deux contributions identiques s'annulent. Si l'on conserve provisoirement $S_i$, on inverse ces additions en les répétant avec les mêmes coefficients, calculés avant la mise à jour. La famille reste donc libre, y compris après retrait de $S_i$. Ses vecteurs, non nuls et portés par les cordes, sont encore des supports. Les deux invariants sont établis par récurrence.

**2. (b)** On conserve la famille courante dans le tableau `R`. La fonction `CycleMinimal`, explicitée en Q2.4, choisit un cycle de poids minimal de produit 1 avec le support fourni. L'existence d'un tel choix résulte de Q2.1 et de la finitude.

```text
BaseMinimale1(G, T)
    pour j de 1 à N faire
        R[j] ← vecteur d'incidence de {a_j}
    pour i de 1 à N faire
        S[i] ← R[i]
        C[i] ← CycleMinimal(G, S[i])
        pour j de i + 1 à N faire
            si produit(C[i], R[j]) = 1 alors
                R[j] ← R[j] + S[i]
    renvoyer C
```

L'initialisation coûte $O(mN)$. Chacun des $\binom N2$ couples d'indices entraîne un produit scalaire et au plus une addition de vecteurs de taille $m$. **Le coût des supports seuls devient $O(mN^2)$, donc $O(m^3)$.**

### Q2.4

#### Solution

**1.** Le graphe $G$ est formé de deux triangles partageant le sommet 1.

```text
  2 ----- 3
   \     /
    \   /
      1
    /   \
   /     \
  4 ----- 5
```

Dans $G_i$, les arêtes issues de 1 conservent le signe. Seules les traversées de $(2,3)$ et de $(4,5)$ changent le signe. Voici le dessin par chaînes, avec les mêmes sommets `1+` et `1-` aux extrémités des quatre lignes.

```text
1+ ---- 2+ ---- 3- ---- 1-
1+ ---- 3+ ---- 2- ---- 1-
1+ ---- 4+ ---- 5- ---- 1-
1+ ---- 5+ ---- 4- ---- 1-
```

On a bien **10 sommets et 12 arêtes dans $G_i$**. Toutes les arêtes des deux graphes ont un poids nul.

**2. (a)** En effaçant les signes dans $\sigma$, on obtient une chaîne fermée de $G$. Notons $\nu_a$ le nombre de traversées de l'arête $a$, dans les deux sens confondus. On retient

$$C=\{a\in A\mid \nu_a\text{ est impair}\}$$

Chaque arrivée est compensée par un départ, donc les degrés comptés avec multiplicité sont pairs. En réduisant les multiplicités modulo 2, ils restent pairs. Le signe a changé un nombre impair de fois, précisément lors des traversées des arêtes de $S_i$. On en déduit

$$\boxed{\langle C,S_i\rangle=1}$$

Ainsi $C$ est non vide et c'est un cycle par la décomposition de Q2.1. Les poids étant non négatifs, supprimer les paires de passages donne

$$\boxed{w(C)\le w(\sigma)}$$

**2. (b)** On inverse le bit de l'arête à chaque passage.

```text
CycleProjete(chaine, m)
    C ← tableau de m zéros
    pour chaque k dans chaine faire
        C[k] ← 1 − C[k]
    renvoyer C
```

Après chaque préfixe, chaque bit indique la parité du nombre de passages déjà lus. L'initialisation et les $\lambda$ inversions coûtent **$\Theta(m+\lambda)$**.

**2. (c)** Notons $\Delta$ le minimum des distances entre les deux copies d'un même sommet. Soit $D$ un élément de $\mathcal C(G)$ de produit 1 avec $S_i$. Décomposons-le en cycles élémentaires disjoints en arêtes. Par bilinéarité, l'un de ces cycles, noté $F$, a aussi un produit 1 avec ce support. Les poids étant non négatifs, $w(F)\le w(D)$.

Choisissons un sommet $t$ de $F$. Partons de $t^+$ et suivons pour chaque arête du cycle son unique copie incidente au sommet signé courant. On arrive en $t^-$ après un nombre impair de changements de signe, sans modifier le poids. Ainsi $\Delta\le w(F)$, donc $\Delta\le w(D)$.

Inversement, la chaîne de poids $\Delta$ considérée dans la question fournit par (a) un cycle admissible $C$ de poids au plus $\Delta$. En prenant aussi $D=C$ dans la première inégalité, on obtient $w(C)=\Delta$. Par conséquent,

$$\boxed{w(C)=\min_{D\in\mathcal D_i}w(D)}$$

où $\mathcal D_i$ désigne l'ensemble des éléments de $\mathcal C(G)$ de produit 1 avec $S_i$.

**3. (a)** Les deux copies de $T$ relient chacune tous les sommets d'un même signe. Comme le support est non vide, au moins une arête relie les deux couches. Toutes les distances cherchées sont donc finies.

```text
CycleMinimal(G, H)
    minimum ← +∞
    pour s de 1 à n faire
        (d, chaine) ← PlusCourteChaine(G, H, s)
        si d < minimum alors
            minimum ← d
            témoin ← copie de chaine
    renvoyer CycleProjete(témoin, m)
```

Pour $H=S_i$, la chaîne retenue réalise $\Delta$. La question 2. (c) assure donc que le vecteur renvoyé convient pour $C_i$. La copie d'un tableau coûte au plus l'ordre de grandeur de sa production. La projection finale est également absorbée par le coût des $n$ appels. **Le coût par cycle est $O(nm+n^2\log n)$.**

**3. (b)** Avec la mise à jour de Q2.3, les supports et les $N$ cycles coûtent ensemble

$$T_1=O\bigl(mN^2+Nn(m+n\log n)\bigr)$$

Comme $N\le m$ et que la présence d'un cycle impose $n\le m$, on en déduit

$$\boxed{T_1=O(m^3+mn^2\log n)}$$

### Q2.5

#### Solution

**1. (a)** Par groupes de $p$ indices consécutifs, découpons les colonnes de $P$ et les lignes de $Q$. Complétons par des zéros le dernier bloc de chaque matrice si nécessaire. Avec $b=\lceil q/p\rceil$, le produit s'écrit

$$PQ=\sum_{h=1}^{b}P_hQ_h$$

On utilise `MulMat` pour chaque produit carré, puis on additionne les résultats. Le découpage et les additions coûtent $O(bp^2)$, les produits $O(bp^\omega)$. Puisque $p\le q$ et $\omega\ge 2$, **le coût est $O(qp^{\omega-1})$.**

**1. (b)** Calculons l'inverse de $P$ puis multiplions-le par $Q$. Pour l'inversion, on complète au besoin $P$ par un bloc diagonal identité jusqu'à la puissance de deux immédiatement supérieure, de taille inférieure à $2p$. L'inverse cherché est le bloc supérieur gauche de l'inverse obtenu.

Pour une matrice triangulaire inférieure, la multiplication par blocs vérifie l'identité

$$\begin{pmatrix}A&0\\ B&D\end{pmatrix}^{-1}=\begin{pmatrix}A^{-1}&0\\ -D^{-1}BA^{-1}&D^{-1}\end{pmatrix}$$

Les deux blocs diagonaux, de même taille, sont triangulaires à diagonale non nulle. On les inverse récursivement jusqu'à la taille 1 et l'on calcule le bloc inférieur gauche par deux produits. Pour une matrice triangulaire supérieure, on inverse sa transposée puis on transpose l'inverse.

Le coût d'inversion en taille $h$ vérifie

$$I(h)\le 2I(h/2)+O(h^\omega)$$

Les coûts par niveau sont majorés par une suite géométrique de raison $2^{1-\omega}$ strictement inférieure à 1. En incluant le dernier produit, on obtient **$X=P^{-1}Q$ en $O(p^\omega)$**.

**2. (a)** Si $q=0$, il n'y a rien à transformer. Sinon, pour les indices $r,\ell$ de 1 à $q$, posons

$$P_{r\ell}=\langle C_{p+r},U_\ell\rangle$$

$$Q_{r\ell}=\langle C_{p+r},V_\ell\rangle$$

La première quantité est nulle si $r<\ell$ et vaut 1 sur la diagonale. Donc $P$ est triangulaire inférieure inversible. Résolvons $PX=Q$ et posons

$$\boxed{W_j=V_j+\sum_{\ell=1}^{q}X_{\ell j}U_\ell}$$

Chaque terme est orthogonal aux $p$ premiers cycles. Pour les $q$ cycles suivants,

$$\langle C_{p+r},W_j\rangle=Q_{rj}+(PX)_{rj}$$

Cette somme est nulle en caractéristique 2. De plus, les $U_\ell$ sont nuls au-delà de la ligne $p+q$. La dernière coordonnée non nulle de $V_j$, en position $p+q+j$, est préservée. **Les $W_j$ sont donc des supports non vides vérifiant toutes les orthogonalités demandées.**

**2. (b)** Dans `MiseAJour`, formons une matrice $D$ de taille $q\times m$. Sa ligne $r$ est le vecteur d'incidence de $C_{p+r}$. Seuls les derniers cycles du préfixe sont utiles.

Rangeons les deux familles de supports en colonnes des matrices $U$ et $V$ de taille $m\times q$.

1. Calculer $P=DU$ et $Q=DV$ par la méthode de 1. (a).
2. Résoudre $PX=Q$ par la méthode de 1. (b).
3. Renvoyer les colonnes de $W=V+UX$, en découpant $U$ par blocs de $q$ lignes complétés au besoin par des zéros.

Chaque produit rectangulaire coûte $O(mq^{\omega-1})$, la résolution $O(q^\omega)$, les copies et l'addition $O(mq)$. Comme $q\le m$ et $\omega\ge 2$, **`MiseAJour` coûte $O(mq^{\omega-1})$ pour une famille non vide.**

**3. (a)** Comme $N=2^\nu$, le découpage en deux moitiés égales est possible jusqu'aux singletons. On traite récursivement un bloc de $r$ supports après les $p$ premiers cycles. Le tableau `R` conserve à chaque indice traité le support effectivement utilisé. Les tranches sont des vues sur les tableaux.

```text
BaseMinimale2(G, T)
    pour j de 1 à N faire
        R[j] ← vecteur d'incidence de {a_j}

    procédure Traiter(p, r)
        si r = 1 alors
            C[p + 1] ← CycleMinimal(G, R[p + 1])
        sinon
            q ← r / 2
            Traiter(p, q)
            U ← R[p + 1 .. p + q]
            V ← R[p + q + 1 .. p + 2q]
            D ← C[p + 1 .. p + q]
            R[p + q + 1 .. p + 2q] ← MiseAJour(D, U, V)
            Traiter(p + q, q)

    Traiter(0, N)
    renvoyer C
```

**3. (b) Correction.** À l'entrée de `Traiter(p, r)`, chaque support d'indice $j$ du bloc a sa dernière coordonnée non nulle en $j$ et annule les $p$ premiers cycles. C'est vrai à la racine. Une feuille choisit donc un cycle de poids minimal de produit 1 avec un support autorisé.

Dans un bloc de taille $2q$, la moitié gauche hérite de l'invariant. Après son traitement, chaque $U_\ell$ annule tous les cycles précédant son choix et a un produit 1 avec $C_{p+\ell}$. Les $V_j$ sont restés inchangés. Les dernières coordonnées non nulles ont les positions requises en 2. (a). Ainsi `MiseAJour` établit l'invariant pour la moitié droite, sans toucher à la gauche. Par récurrence, les feuilles réalisent dans l'ordre les choix de `BaseMinimale1`. **La base est minimale par Q2.2.**

**Coût.** Les $N$ feuilles coûtent $O(Nn(m+n\log n))$. Regroupons les mises à jour par taille de bloc $2q$. Pour chaque puissance de deux $q$ allant de 1 à $N/2$, il y a $N/(2q)$ blocs de cette taille.

Comme $\omega<2{,}39$, leur coût cumulé pour cette valeur de $q$ est majoré par $O(mN\sqrt q)$. La somme des racines carrées de ces puissances de deux est $O(\sqrt N)$ par sommation géométrique, y compris pour $\omega=2$.

Le coût des supports, initialisation comprise, est donc $O(mN^{3/2})$. Or $N\le m$ et $\sqrt m\le n$ puisque $G$ est simple. Ce coût est donc $O(m^2n)$. Avec les feuilles, on trouve

$$\boxed{T_2=O(m^2n+mn^2\log n)}$$

## Bilan

Les cordes donnent les coordonnées d'un cycle dans la base fondamentale. Un support orthogonal aux choix antérieurs permet de sélectionner un nouveau cycle par plus courts chemins dans le graphe signé. L'échange dans une base optimale garantit la minimalité. Le traitement des supports par blocs ramène le coût total de $O(m^3+mn^2\log n)$ à $O(m^2n+mn^2\log n)$.

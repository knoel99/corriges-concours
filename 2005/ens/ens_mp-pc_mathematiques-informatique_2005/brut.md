# ENS MP-PC — Mathématiques-informatique 2005 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie la majoration des vecteurs à travers 26 questions. Les deux premières parties relient la majoration aux matrices doublement stochastiques et aux combinaisons convexes de permutations. La partie 3 applique ces résultats aux colorations d’arêtes et aux scores de tournois. La partie 4 traite de l’aire et du moment de rotation de polygones inscrits ou circonscrits au cercle unité.

On conserve la convention des vecteurs lignes de l’énoncé. On note $x^\downarrow$ le réarrangement décroissant de $x$ et $S_k(x)=\sum_{i=1}^k x_i^\downarrow$. La somme $S_k(x)$ est la plus grande somme de $k$ coordonnées distinctes de $x$.

## 1 — Préliminaires

### Q1.1

#### Solution

La réflexivité et la transitivité découlent des comparaisons des sommes partielles, avec égalité pour la somme totale. Sur $\mathbb R^n$, les vecteurs distincts $e_1$ et $e_2$ ont même réarrangement décroissant. Ils se majorent donc mutuellement, ce qui contredit l’antisymétrie. Sur $\mathbb D^n$, deux vecteurs qui se majorent mutuellement ont les mêmes sommes partielles dans leur ordre initial. En prenant les différences successives, on obtient l’égalité de toutes leurs coordonnées. **La majoration est un ordre sur $\mathbb D^n$.**

### Q1.2

#### Solution

Pour $0\le k\le n-2$, notons $L_k(z)=\sum_{i=0}^{k}z^\downarrow_{n-i}$ la somme des $k+1$ dernières coordonnées de $z^\downarrow$.

$$L_k(z)=S_n(z)-S_{n-k-1}(z)$$

À somme totale égale, comparer les sommes des plus grandes coordonnées revient à comparer les sommes des plus petites coordonnées complémentaires dans le sens opposé. Les longueurs $n-k-1$ parcourent exactement $1,\ldots,n-1$. Ainsi $y\preccurlyeq x$ équivaut à $S_n(y)=S_n(x)$ et aux inégalités suivantes, pour chacun des indices $k$ permis.

$$\boxed{L_k(y)\ge L_k(x)}$$

### Q1.3

#### Solution

Pour $1\le k<n$, la moyenne des $k$ plus grandes coordonnées de $x$ est au moins celle des $n-k$ autres. Elle est donc au moins égale à la moyenne de toutes les coordonnées, soit $1$.

Ainsi $S_k(x)\ge k$ et $S_k(e)=k$. Les sommes totales valent $n$.

$$\boxed{e\preccurlyeq x}$$

## 2 — Matrices doublement stochastiques

### Q2.1

#### Solution

Les sommes des lignes donnent $Pe^\mathsf T=e^\mathsf T$. Le vecteur colonne $e^\mathsf T$ est non nul, donc **$1$ est valeur propre de $P$**. Les sommes des colonnes donnent $eP=e$. Les deux identités sont conservées par le produit de deux matrices qui les vérifient. Le produit est aussi à coefficients positifs ou nuls. **Il est donc doublement stochastique.**

### Q2.2

#### Solution

De $eP\preccurlyeq e$ on tire que $eP$ a pour somme $n$ et que chaque coordonnée de $eP$ est au plus $1$. Elles valent donc toutes $1$, ce qui donne les sommes des colonnes.

La $i$-ième ligne $e_iP$ a pour somme $1$ par hypothèse. D’après Q1.2, sa plus petite coordonnée est au moins celle de $e_i$, qui vaut $0$. On obtient la positivité au sens large des coefficients et les sommes des lignes. **$P$ est doublement stochastique.**

### Q2.3

#### Solution

Choisissons des matrices de permutation $A$ et $B$ telles que $xA=x^\downarrow$ et $yB=y^\downarrow$. La matrice $P'=A^{-1}PB$ est doublement stochastique par Q2.1 et vérifie

$$y^\downarrow=x^\downarrow P'$$

Pour $1\le k<n$, posons $a_i=\sum_{j=1}^k P'_{ij}$. Chaque $a_i$ est dans $[0,1]$ et leur somme vaut $k$.

Soit $b_i$ égal à $1$ pour $i\le k$ et à $0$ sinon. Les $a_i$ et les $b_i$ ont la même somme.

On peut donc retrancher $x_k^\downarrow$ à chacune des coordonnées dans la différence suivante.

$$S_k(y)-S_k(x)=\sum_{i=1}^n (x_i^\downarrow-x_k^\downarrow)\bigl(a_i-b_i\bigr)$$

Pour $i\le k$, le premier facteur est positif ou nul et le second négatif ou nul. Pour $i>k$, leurs signes sont inversés. Toute la somme est donc négative ou nulle. Enfin $P'e^\mathsf T=e^\mathsf T$ assure l’égalité des sommes totales.

$$\boxed{y\preccurlyeq x}$$

### Q2.4

#### Solution

Si $Q$ échange les indices $i$ et $j$, le vecteur $x'=xT$ coïncide avec $x$ aux autres indices. Aux deux indices échangés,

$$\boxed{x'_i=\lambda x_i+(1-\lambda)x_j}$$

$$\boxed{x'_j=\lambda x_j+(1-\lambda)x_i}$$

### Q2.5

#### Solution

On suppose que $y$ est décroissant, que $x$ et $y$ ont même somme et que, dans l’ordre courant, tous les écarts de préfixes définis ci-dessous sont positifs ou nuls.

$$D_k=\sum_{\ell=1}^k(x_\ell-y_\ell)$$

Ces conditions sont satisfaites sous les hypothèses de la question. Soit $i$ le premier indice où $x_i\ne y_i$. Alors $x_i>y_i$. L’égalité des sommes donne un premier indice $j>i$ où $x_j<y_j$.

Comme $y$ est décroissant, $x_i>y_i\ge y_j>x_j$. Posons

$$\delta=\min(x_i-y_i,y_j-x_j)$$

$$\lambda=1-\frac{\delta}{x_i-x_j}$$

On a $0<\delta<x_i-x_j$, donc la transformation de Q2.4 pour la transposition $(i,j)$ retire $\delta$ à $x_i$ et l’ajoute à $x_j$.

Pour $i\le k<j$, on avait $D_k\ge x_i-y_i\ge\delta$, car aucun déficit ne précède $j$ après $i$. Après le transfert, ces écarts diminuent de $\delta$ et les autres restent inchangés. La somme totale est conservée. Les sommes des plus grandes coordonnées de $x'$ dominent ses préfixes dans l’ordre courant.

Comme $y$ est décroissant, **$y\preccurlyeq x'$**.

Les deux coordonnées modifiées étaient en désaccord avec $y$. Le choix de $\delta$ en met au moins une en accord. **Le nombre d’indices en accord augmente strictement.**

### Q2.6

#### Solution

Le sens qui part de $y=xP$ est Q2.3. Réciproquement, trions $x$ et $y$. Les préfixes de $x^\downarrow$ dominent ceux de $y^\downarrow$. La construction de Q2.5 préserve précisément ces inégalités dans l’ordre courant. On l’applique donc sans trier de nouveau, jusqu’à obtenir $y^\downarrow$.

À chaque étape, le nombre de coordonnées en accord augmente, ce qui assure l’arrêt en au plus $n$ étapes. Chaque transformation utilisée est doublement stochastique comme combinaison convexe de deux matrices de permutation.

Si $xA=x^\downarrow$ et $yB=y^\downarrow$, notons $P_0$ le produit des transformations, avec $P_0=I$ si les deux vecteurs triés coïncident. On a

$$y=xAP_0B^{-1}$$

La matrice $AP_0B^{-1}$ est doublement stochastique par Q2.1. **L’équivalence demandée est démontrée.**

### Q2.7

#### Solution

Les entrées satisfont les hypothèses de Q2.5. Le premier désaccord est un excédent et il existe un déficit après lui. Voici **Transf** en Python, avec des indices commençant à zéro.

```python
def Transf(x, y):
    n = len(x)
    i = next(r for r in range(n) if x[r] != y[r])
    j = next(r for r in range(i + 1, n) if x[r] < y[r])
    delta = min(x[i] - y[i], y[j] - x[j])
    part = delta / (x[i] - x[j])

    matrice = [[int(ligne == colonne) for colonne in range(n)]
               for ligne in range(n)]
    matrice[i][i] = 1 - part
    matrice[j][j] = 1 - part
    matrice[i][j] = part
    matrice[j][i] = part
    return matrice
```

Les quatre coefficients modifiés donnent exactement la transformation de Q2.5. Les recherches sont linéaires en $n$. Avec une sortie matricielle dense, le temps et l’espace sont en $O(n^2)$ dans le modèle à coût arithmétique unitaire.

### Q2.8

#### Solution

Pour un ensemble $C$ de colonnes, notons $N(C)$ l’ensemble des lignes qui contiennent un coefficient non nul dans au moins une colonne de $C$.

Une sous-matrice nulle ayant $t$ colonnes et $n+1-t$ lignes existe exactement lorsqu’un ensemble $C$ de $t$ colonnes vérifie $|N(C)|<|C|$. En effet, ses lignes sont choisies parmi les $n-|N(C)|$ autres.

Une sélection de coefficients non nuls, un par colonne et sur des lignes distinctes, impose donc $|N(C)|\ge |C|$ pour tout $C$.

Montrons par récurrence sur $n$ que ces dernières inégalités suffisent. Pour $n=1$, le coefficient est non nul. Pour $n>1$, supposons d’abord qu’il existe un ensemble propre non vide $C$ tel que $|N(C)|=|C|$.

Dans le bloc de colonnes $C$ et de lignes $N(C)$, les inégalités se conservent. Dans le bloc complémentaire, pour un ensemble $V$ de colonnes hors de $C$, l’inégalité appliquée à $C\cup V$ donne

$$|N(V)\setminus N(C)|\ge |V|$$

Les deux blocs étant carrés et de tailles inférieures à $n$, la récurrence fournit deux sélections que l’on réunit. Dans l’autre cas, tout ensemble propre non vide de colonnes a au moins un voisin de plus que sa taille. On choisit un coefficient non nul et on retire sa ligne et sa colonne. Tout ensemble non vide de colonnes restantes perd au plus une ligne voisine et vérifie donc encore l’inégalité. La récurrence fournit une sélection que l’on complète par le coefficient choisi.

Une sélection ainsi obtenue correspond à une permutation $\sigma$ et donne un produit $\prod_{i=1}^n M_{\sigma(i),i}$ non nul. **Tous ces produits sont nuls exactement lorsqu’il existe une sous-matrice nulle de taille $s\times t$ avec $s+t=n+1$.**

### Q2.9

#### Solution

Dans une matrice doublement stochastique, si un bloc nul occupe $s$ lignes et $t$ colonnes, la masse de ces $s$ lignes vaut $s$ et se trouve entièrement dans les $n-t$ autres colonnes. La masse totale de ces colonnes vaut $n-t$.

Ceci exclut $s+t=n+1$. Par Q2.8, il existe une permutation $\sigma$ dont tous les coefficients sélectionnés sont strictement positifs. Leur produit est donc strictement positif.

Le plus petit de ces coefficients, $c$, appartient à $(0,1]$. La matrice $P-cQ(\sigma)$ est à coefficients positifs ou nuls et toutes ses sommes de lignes et de colonnes valent $1-c$. Si $c<1$, on prend

$$\mu=1-c$$

$$\boxed{R=\frac{P-cQ(\sigma)}{1-c}}$$

Alors $R$ est doublement stochastique et $P-cQ(\sigma)=\mu R$. Si $c=1$, tous les coefficients sélectionnés valent $1$ et $P=Q(\sigma)$.

### Q2.10

#### Solution

Si $c=1$, la matrice est déjà une permutation. Sinon, Q2.9 donne $P=cQ(\sigma)+(1-c)R$. Les zéros de $P$ restent des zéros de $R$ et au moins un coefficient strictement positif de $P$ s’annule dans $R$.

En effet, un coefficient sélectionné atteint le minimum $c$. Chaque matrice doublement stochastique possède au moins $n$ coefficients strictement positifs. Avec exactement $n$ coefficients strictement positifs, il y en a un par ligne et par colonne, valant $1$.

On itère la décomposition sur la matrice résiduelle. Il y a au plus $n^2-n$ étapes non terminales, puis un terme final. En substituant à chaque étape, les coefficients des matrices de permutation sont strictement positifs et leur somme vaut $1$, car on remplace chaque poids résiduel par deux poids dont la somme est égale à ce poids.

$$P=\sum_{\ell=1}^k\alpha_\ell Q_\ell$$

$$\sum_{\ell=1}^k\alpha_\ell=1$$

$$\boxed{k\le n^2-n+1}$$

### Q2.11

#### Solution

Par Q2.6 et Q2.10, les vecteurs cherchés sont exactement les combinaisons convexes des permutations de $x=(1,0,3)$. La réciproque utilise le fait qu’une combinaison convexe de matrices de permutation est doublement stochastique.

Les conditions de majoration donnent aussi une description directe. La somme de $y$ vaut $4$, sa plus grande coordonnée vaut au plus $3$ et sa plus petite est positive ou nulle.

**On obtient l’hexagone plein découpé par le plan de somme $4$ dans le cube $[0,3]^3$.** Pour tracer sa projection orthogonale, prenons pour abscisse $u/\sqrt 2$ et pour ordonnée $v/\sqrt 6$, avec $u=y_2-y_1$ et $v=2y_3-y_1-y_2$.

Les directions sont unitaires et orthogonales à $(1,1,1)$. L’ordonnée croît suivant la projection de $e_3$ et la projection de $e_2$ est à droite.

| Sommet | Vecteur avant projection | $u$ | $v$ |
| --- | --- | ---: | ---: |
| A | $(1,0,3)$ | $-1$ | $5$ |
| B | $(3,0,1)$ | $-3$ | $-1$ |
| C | $(3,1,0)$ | $-2$ | $-4$ |
| D | $(1,3,0)$ | $2$ | $-4$ |
| E | $(0,3,1)$ | $3$ | $-1$ |
| F | $(0,1,3)$ | $1$ | $5$ |

Relier les points dans l’ordre du tableau, fermer par $FA$ et remplir l’intérieur.

```text
        A-----F
       /       \
      B         E
       \       /
        C-----D
```

## 3 — Applications aux graphes

**Colorations des arêtes d’un graphe**

### Q3.1

#### Solution

Dans une coloration propre à deux couleurs, le degré de tout sommet est au plus deux. Les composantes comportant des arêtes sont des chemins ou des cycles, et les couleurs y alternent. Les cycles comportent autant d’arêtes de chaque couleur. Un chemin comporte au plus une arête de plus d’une couleur que de l’autre. Comme $p_1>p_2$, au moins un chemin comporte une arête de plus de couleur 1. Échanger les deux couleurs sur tout ce chemin conserve la validité de la coloration et change les effectifs en **$(p_1-1,p_2+1)$**.

### Q3.2

#### Solution

Comme $q_j-q_i$ est un entier strictement positif, le réel $\lambda=1-1/(q_j-q_i)$ appartient à $[0,1]$.

Prenons $Q$ pour la transposition des indices $j$ et $i$. La transformation de Q2.4 retire une unité à $q_j$ et l’ajoute à $q_i$.

Sa matrice est doublement stochastique. **Le vecteur obtenu est donc majoré par $q$**, par Q2.3.

### Q3.3

#### Solution

Quitte à renommer les couleurs, partons de $x=p^\downarrow$ et visons $y=q^\downarrow$. On conserve les inégalités entre préfixes dans cet ordre, comme en Q2.5. Si $x\ne y$, prenons le premier excédent au premier désaccord $j$, puis le premier déficit en $i>j$. Alors $x_j>y_j\ge y_i>x_i$.

En ne gardant que les arêtes des couleurs $j$ et $i$, Q3.1 permet de transférer, dans les effectifs, une unité de la couleur $j$ vers la couleur $i$. Les autres couleurs ne changent pas. Ce transfert a la forme de celui de Q3.2.

Pour tout préfixe qui finit entre $j$ et $i-1$, l’écart avant transfert vaut au moins $x_j-y_j\ge1$. Il reste donc positif ou nul après transfert. Les autres écarts sont inchangés. À chaque étape, la quantité $\sum_{\ell=1}^n |x_\ell-y_\ell|$ diminue exactement de deux, puisque les deux indices se rapprochent chacun d’une unité de la cible. On atteint ainsi $y$. Un dernier renommage donne **une coloration de profil $q$**.

**Tournois**

### Q3.4

#### Solution

Pour chaque paire $i<j$, orientons l’arc de $x_i$ vers $x_j$. Le sommet $x_i$ bat exactement les $n-i$ sommets qui le suivent. **Le score est $(n-1,n-2,\ldots,0)$.**

### Q3.5

#### Solution

Pour tout ensemble de $k$ sommets, ses matchs internes donnent exactement $\binom{k}{2}$ victoires à ses membres. Les victoires contre l’extérieur ne peuvent qu’augmenter leur somme de scores. Cela vaut en particulier pour les $k$ plus petits scores, et la somme des $n$ scores vaut $\binom n2$.

Comme $\binom{k}{2}$ est la somme des $k$ plus petits termes du score de Q3.4, Q1.2 donne

$$\boxed{s\preccurlyeq(n-1,n-2,\ldots,0)}$$

### Q3.6

#### Solution

Posons $d=s_n$. L’hypothèse de majoration donne $d\le n-1$, et $d$ est positif ou nul. Au premier passage, le sommet $n$ bat les indices $1,\ldots,d$ et perd contre $d+1,\ldots,n-1$.

Avant tri, les scores résiduels des autres sommets sont les suivants pour $1\le j\le n-1$.

$$t_j=s_j-\mathbf 1_{j>d}$$

On retire des scores exactement les $n-1$ victoires attribuées lors de ce passage, en comptant le score $d$ du sommet $n$. On a donc

$$\sum_{j=1}^{n-1}t_j=\binom{n-1}{2}$$

Pour tout sous-ensemble de $k$ indices, la somme des scores initiaux y vaut au moins $\binom{k}{2}$ par Q1.2. Pour $k\le d$, cela donne directement $\sum_{j=1}^k t_j\ge\binom{k}{2}$. Pour $k>d$, appliquons la borne aux indices $1,\ldots,k,n$.

La somme correspondante est $\sum_{j=1}^k s_j+d$ et elle vaut au moins $\binom{k+1}{2}$. En soustrayant $d$ puis le nombre de diminutions $k-d$, on obtient

$$\sum_{j=1}^k t_j\ge\binom{k+1}{2}-k$$

Le membre de droite est $\binom{k}{2}$. Pour justifier la borne après tri, observons que chacun des groupes $j\le d$ et $j>d$ est déjà croissant. Une inversion entre les deux groupes exige que les scores initiaux des deux indices soient égaux, car ils sont entiers.

Il suffit donc de considérer, s’il existe, l’unique plateau $a,\ldots,b$ de valeur initiale $v$ qui traverse la coupure $d$ parmi les indices $1,\ldots,n-1$. Après tri, ce plateau contient d’abord des $v-1$, puis des $v$. Les valeurs extérieures au plateau peuvent rester en place.

Notons $t^\uparrow$ le vecteur trié et posons $D_0=0$. Pour les préfixes non vides, introduisons

$$D_k=\sum_{j=1}^{k}t^\uparrow_j-\binom{k}{2}$$

Les préfixes hors de l’intérieur du plateau gardent leur somme et vérifient $D_k\ge0$, en particulier pour $k=a-1$ et $k=b$. Sur cet intervalle, les accroissements $D_k-D_{k-1}=t^\uparrow_k-(k-1)$ sont non croissants, car les valeurs successives du plateau trié augmentent d’au plus un. La suite se situe donc au-dessus de la corde joignant ses deux extrémités sur cet intervalle. Tous les $D_k$ sont positifs ou nuls. En l’absence de plateau traversant la coupure, le vecteur résiduel est déjà trié. Par Q1.2,

$$\boxed{(s'_{n-1},\ldots,s'_1)\preccurlyeq(n-2,n-3,\ldots,0)}$$

Au début de l’itération d’indice $i$, les matchs encore libres sont exactement ceux entre les sommets $1,\ldots,i$. Le nombre de victoires restant à attribuer à chacun d’eux est donné par son score résiduel. Ces scores résiduels sont croissants et majorés par $(i-1,\ldots,0)$. Le calcul précédent, appliqué à ces $i$ sommets, maintient la propriété pour $i-1$, et la borne sur le plus petit score résiduel garantit sa non-négativité. Le sommet $i$ a obtenu exactement son score résiduel.

Le tri s’accompagne du même renommage des lignes et des colonnes de $M$ par $Q^{-1}MQ$, ce qui conserve les arcs déjà placés à renommage près. À $i=1$, le score résiduel vaut zéro et il n’y a plus de match à orienter. **La matrice finale est celle d’un tournoi des scores demandés, à permutation des indices près.**

## 4 — Schur-croissance et polygones

### Q4.1

#### Solution

Un vecteur et toute permutation de ses coordonnées se majorent mutuellement. Une fonction Schur-croissante leur attribue donc la même valeur, ce qui donne la symétrie.

Fixons $n-2$ coordonnées. Si une paire est majorée par une autre dans $\mathbb R^2$, Q2.6 relie les deux paires par une matrice doublement stochastique d’ordre deux. En la complétant par l’identité sur les coordonnées fixes, Q2.3 donne la majoration des deux vecteurs complets. La restriction aux deux premières coordonnées est ainsi Schur-croissante. En dimension deux, le résultat est immédiat.

Réciproquement, supposons la symétrie et la Schur-croissance en les deux premières coordonnées. Un mélange de deux coordonnées est donné par une matrice doublement stochastique d’ordre deux sur la paire. Il ne peut faire croître $f$ lorsque la paire est en début de vecteur, et la symétrie permet de mettre n’importe quelle paire en tête. Par la construction de Q2.6, si $x\preccurlyeq y$, on passe de $y$ à $x$ par des permutations et de tels mélanges. Donc $f(x)\le f(y)$. **Les deux propriétés caractérisent la Schur-croissance.**

### Q4.2

#### Solution

Posons $G(x)=(g(x_1),\ldots,g(x_n))$ et supposons $x\preccurlyeq y$. Par Q2.6, $x=yP$ pour une matrice doublement stochastique $P$. Par convexité de $g$, les poids de la colonne $j$ donnent

$$g(x_j)\le\sum_{i=1}^n P_{ij}g(y_i)$$

La croissance usuelle de $\phi$ donne alors $\phi(G(x))\le \phi(G(y)P)$. Or Q2.3 donne $G(y)P\preccurlyeq G(y)$, donc la Schur-croissance de $\phi$ entraîne

$$\phi(G(y)P)\le\phi(G(y))$$

On obtient **$\psi(x)\le\psi(y)$**, ce qui établit la Schur-croissance de $\psi$.

### Q4.3

#### Solution

Si $O$ est strictement intérieur au polygone inscrit, chaque angle orienté entre deux rayons successifs est dans $(0,\pi)$. En effet, si un écart est au moins $\pi$, tous les sommets appartiennent à un demi-cercle fermé. Le polygone est alors dans le demi-plan correspondant et $O$ ne peut pas être strictement intérieur. La triangulation par $O$ donne

$$A(\theta)=\frac12\sum_{i=1}^n\sin\theta_i$$

La fonction $-\sin/2$ est convexe sur $[0,\pi]$. Elle se prolonge par ses tangentes aux bornes en une fonction convexe sur $\mathbb R$, car les pentes de ce prolongement sont non décroissantes. Appliquons Q4.2 avec ce prolongement et $\phi(z)=\sum_i z_i$, qui est croissante au sens usuel et constante sur chaque classe de somme totale. **$-A$ est Schur-croissante sur les angles admissibles, donc $A$ est Schur-décroissante.**

### Q4.4

#### Solution

Pour tout polygone inscrit, même si $O$ est extérieur ou sur le bord, l’aire vaut

$$2A=\sum_{i=1}^n\sin\theta_i$$

En effet, en orientant les sommets dans le sens trigonométrique, la triangulation depuis $A_1$ donne la somme des déterminants $\det(A_i-A_1,A_{i+1}-A_1)$ pour $2\le i<n$, en prenant $O$ pour origine.

Les termes contenant $A_1$ se télescopent et laissent la somme des $\det(A_i,A_{i+1})$, avec $A_{n+1}=A_1$.

Si tous les angles sont dans $[0,\pi]$, la concavité stricte du sinus sur cet intervalle, avec une somme d’angles égale à $2\pi$, donne

$$2A\le n\sin(2\pi/n)$$

L’égalité impose que tous les angles soient égaux. Si un angle est strictement supérieur à $\pi$, posons $S=2\pi-\theta_i$ pour la somme des autres angles et $m=n-1$. Jensen sur ces autres angles donne

$$2A\le m\sin(S/m)-\sin S$$

Sur $[0,\pi]$, la dérivée du membre de droite par rapport à $S$ est $\cos(S/m)-\cos S\ge0$. Ce membre est donc majoré par $m\sin(\pi/m)$.

Appliquée aux $n$ angles $\pi,\pi/m,\ldots,\pi/m$, la concavité stricte donne $m\sin(\pi/m)<n\sin(2\pi/n)$. **Le polygone régulier est l’unique maximiseur à rotation près** et son aire est

$$\boxed{A_{\max}=\frac n2\sin(2\pi/n)}$$

### Q4.5

#### Solution

Pour $0\le r\le1$, on a $h_r=2\pi r$ sur les angles admissibles et on peut prendre le prolongement constant. Pour $r>1$, posons $\alpha=\arccos(1/r)$. Le demi-plan intérieur délimité par la tangente en $A_i$ est donné par $\overrightarrow{OX}\cdot\overrightarrow{OA_i}\le1$.

Si $X$ est sur $C(r)$, cette tangente exclut donc les directions à distance angulaire strictement inférieure à $\alpha$ de celle de $\overrightarrow{OA_i}$.

Entre deux rayons consécutifs, sur un secteur d’ouverture $\theta_i$, la normale la plus proche est celle d’une des deux bornes. Dans chaque sens sur le cercle, une direction doit en effet rencontrer une borne avant de rencontrer toute autre normale. L’arc restant a pour ouverture $(\theta_i-2\alpha)_+$, où $t_+=\max(t,0)$. Ainsi

$$\boxed{h_r(\theta)=r\sum_{i=1}^n(\theta_i-2\alpha)_+}$$

La fonction $t\mapsto(t-2\alpha)_+$ est convexe sur $\mathbb R$ comme maximum de deux fonctions affines. La formule définit un prolongement Schur-croissant sur $\mathbb R^n$ par Q4.2 avec la somme pour $\phi$, puis multiplication par $r$.

### Q4.6

#### Solution

À nombre de côtés $n$ fixé, le vecteur $\theta_*=(2\pi/n,\ldots,2\pi/n)$ des angles de contact du polygone régulier est majoré par tout vecteur d’angles admissibles, par l’argument de moyenne de Q1.3. Q4.5 donne donc $h_r(\theta_*)\le h_r(\theta)$ pour tout $r\ge0$. En coordonnées polaires, $h_r$ contient déjà le facteur $r$ de l’élément d’aire. Il en résulte les identités

$$A(P)=\int_0^\infty h_r(\theta)\,dr$$

$$J(P)=\int_0^\infty r^2 h_r(\theta)\,dr$$

L’aire et le moment sont donc tous deux minimisés par le polygone régulier. Si les angles ne sont pas tous égaux, leur maximum dépasse $2\pi/n$. Pour des rayons $r>1$ dans un intervalle ouvert, on peut choisir $2\arccos(1/r)$ strictement entre $2\pi/n$ et ce maximum, puisque $2\pi/n<\pi$.

Alors $h_r(\theta_*)=0$ et $h_r(\theta)>0$. Les deux inégalités intégrées sont donc strictes.

Le polygone régulier se décompose en $2n$ demi-secteurs angulaires de largeur $\pi/n$. Dans chacun, à un angle $u$ mesuré depuis la normale au côté, le rayon maximal vaut $1/\cos u$. En posant $t=\tan(\pi/n)$, on obtient

$$\boxed{A_{\min}=nt}$$

$$\boxed{J_{\min}=\frac n2\left(t+\frac{t^3}{3}\right)}$$

En effet, l’intégration radiale donne respectivement $\frac{1}{2\cos^2 u}$ et $\frac{1}{4\cos^4 u}$.

Avec le changement de variable $v=\tan u$, les intégrandes deviennent respectivement $1/2$ et $(1+v^2)/4$, que l’on intègre de $0$ à $t$ avant de multiplier par $2n$. **Le polygone régulier est l’unique minimiseur des deux grandeurs à rotation près.**

## Bilan

La majoration équivaut à l’action d’une matrice doublement stochastique, construite par mélanges de deux coordonnées. La décomposition de Birkhoff donne la description équivalente par enveloppe convexe. Dans les applications aux graphes, les transferts entre couleurs et la majoration des scores reposent sur des invariants de sommes. Dans les applications géométriques, la convexité décide du sens de comparaison et la comparaison des longueurs d’arc pour chaque rayon entraîne celle de l’aire et du moment.

# X M prime-P prime — Deuxième composition de mathématiques 1990 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures. On travaille sur un espace vectoriel complexe $E$ de dimension $n\ge 2$. On note $\mathcal L=\operatorname{End}(E)$ et $I=\operatorname{Id}_E$. Le produit des endomorphismes est leur composition. Une sous-algèbre est ici un sous-espace vectoriel stable par composition, éventuellement sans unité.

Les parties I et II sont communes aux options M′ et P′. La partie I détermine les sous-algèbres irréductibles de $\mathcal L$. La partie II établit la finitude d’un sous-groupe d’exposant borné. La partie III, réservée à M′, relie le spectre d’un groupe à la distance de ses orbites à l’origine. Les parties II et III utilisent le résultat de Q5.

## Question préliminaire

### Q0

#### Solution

Toute droite de $E$ est stable par l’endomorphisme nul. Comme $n\ge 2$, **$\{0\}$ n’est pas irréductible**.

Soit $V$ un sous-espace stable par $\mathcal L$ et contenant un vecteur $x\ne 0$. Pour tout $y\in E$, on construit un endomorphisme $a$ envoyant $x$ sur $y$ en complétant $x$ en une base et en donnant des images arbitraires aux autres vecteurs de cette base. La stabilité impose $y\in V$. Ainsi $V=E$ et **$\mathcal L$ est irréductible**.

## Partie I

On fixe une sous-algèbre irréductible $\mathcal A$ de $\mathcal L$. Pour $x\in E$, on note $\widehat x$ l’application de $\mathcal A$ dans $E$ définie par $\widehat x(a)=a(x)$.

### Q1

#### Solution

**a.** L’algèbre $\mathcal A$ est non nulle d’après la question préliminaire. Elle est stable par multiplication à gauche par ses éléments. Il existe donc, parmi ses sous-espaces non nuls possédant cette stabilité, un sous-espace $\mathcal M$ de dimension minimale.

**b.** On choisit $m_0\in\mathcal M$ non nul et $e\in E$ tel que $m_0(e)\ne 0$. Pour $a\in\mathcal A$ et $m\in\mathcal M$, on a $a(m(e))=(am)(e)$ et $am\in\mathcal M$. L’image $\widehat e(\mathcal M)$ est donc stable par $\mathcal A$. Elle est non nulle par le choix de $e$. Par irréductibilité, $\widehat e(\mathcal M)=E$, d’où **$\dim\mathcal M\ge n$**.

**c.** Si $b\in\ker\widehat e$ et $a\in\mathcal A$, alors $(ab)(e)=a(b(e))=0$. Ainsi $\ker\widehat e$ est stable par multiplication à gauche, de même que $\mathcal M\cap\ker\widehat e$. Cette intersection est stricte dans $\mathcal M$, puisque $\widehat e(\mathcal M)=E$. La minimalité de $\mathcal M$ donne **$\dim(\mathcal M\cap\ker\widehat e)=0$**.

**d.** La restriction $\widehat e|_{\mathcal M}$ est **bijective de $\mathcal M$ sur $E$**, par b et c. En particulier **$\dim\mathcal M=n$**.

### Q2

#### Solution

**a.** Posons

$$
h_x=\bigl(\widehat x|_{\mathcal M}\bigr)\circ\bigl(\widehat e|_{\mathcal M}\bigr)^{-1}
$$

Cette expression est bien définie par Q1d. Elle donne $h_x(m(e))=m(x)$ pour tout $m\in\mathcal M$. Le calcul de Q1b, appliqué à $x$, montre que $\operatorname{Im}h_x=\widehat x(\mathcal M)$ est stable par $\mathcal A$. Cette image vaut donc $\{0\}$ ou $E$. Ainsi **$h_x$ est nul ou inversible**.

**b.** Pour $a\in\mathcal A$ et $m\in\mathcal M$, les deux expressions $ah_x(m(e))$ et $h_x((am)(e))$ valent $(am)(x)$, la seconde parce que $am\in\mathcal M$. Comme les $m(e)$ parcourent $E$, **$ah_x=h_xa$**.

**c.** Si $h_x(v)=\mu v$, la commutation donne $h_x(a(v))=\mu a(v)$. Chaque sous-espace propre de $h_x$ est donc stable par $\mathcal A$. Sur $\mathbb C$, $h_x$ possède une valeur propre. Son sous-espace propre est non nul et vaut $E$ par irréductibilité. Il existe ainsi un scalaire $\lambda(x)$ tel que **$h_x=\lambda(x)I$**. L’expression obtenue en Q2a et la linéarité de $x\mapsto\widehat x$ montrent que $x\mapsto h_x$ est linéaire. Comme $I\ne 0$, $x\mapsto\lambda(x)$ l’est aussi. Enfin $h_e=I$ donne $\lambda(e)=1$.

**d.** Pour tout $m\in\mathcal M$, on a

$$
m(x-\lambda(x)e)=0
$$

On peut donc écrire

$$
m(x)=\lambda(x)m(e)
$$

Si $m\ne 0$, alors $m(e)\ne 0$ par Q1d. Comme $\lambda(e)=1$, cet endomorphisme est de **rang un et de noyau $H=\ker\lambda$**, hyperplan commun aux éléments non nuls de $\mathcal M$.

Réciproquement, soit $u\in\mathcal L$ de noyau $H$. Tout $x\in E$ s’écrit $x-\lambda(x)e+\lambda(x)e$, avec $x-\lambda(x)e\in H$. On a donc $u(x)=\lambda(x)u(e)$. Par Q1d, on choisit $m\in\mathcal M$ tel que $m(e)=u(e)$. Alors $u=m$, ce qui établit la caractérisation exacte.

### Q3

#### Solution

**a.** On reprend les notations $\mathcal M_1$, $e_1$ et $H_1$ du sujet. Tout élément de $\mathcal M_1$ annule $H_1$. Si $\mathcal M_1=\mathcal A$, cet hyperplan, non nul et strict puisque $n\ge 2$, serait stable par $\mathcal A$. Ainsi **$\mathcal M_1\subsetneq\mathcal A$**.

**b.** Pour $a\in\mathcal A$, la bijectivité de $\widehat e_1|_{\mathcal M_1}$ donne un unique $m_1\in\mathcal M_1$ tel que $m_1(e_1)=a(e_1)$. Alors $a-m_1\in\ker\widehat e_1$. L’intersection étant nulle d’après Q1c, on obtient

$$
\boxed{\mathcal A=\mathcal M_1\oplus\ker\widehat e_1}
$$

**c.** Le sous-espace $K_1=\ker\widehat e_1$ est non nul par a et b. Il est stable par multiplication à gauche par $\mathcal A$ d’après Q1c. On choisit donc un sous-espace non nul $\mathcal M_2$ de $K_1$ de dimension minimale parmi ceux qui possèdent cette stabilité. On choisit $e_2$ sur lequel un élément de $\mathcal M_2$ prend une valeur non nulle. Le raisonnement de Q1b–d s’applique. L’image de $\mathcal M_2$ par $\widehat e_2$ est stable et non nulle dans $E$. Son noyau dans $\mathcal M_2$ est stable, strict et inclus dans $K_1$, donc nul par minimalité. Ainsi $\widehat e_2|_{\mathcal M_2}$ est bijective et **$\dim\mathcal M_2=n$**.

**d.** On pose $K_0=\mathcal A$. Tant que $K_{i-1}\ne\{0\}$, on choisit dans $K_{i-1}$ un sous-espace $\mathcal M_i$ par la même minimalité. On prend $e_i$ tel que $\widehat e_i|_{\mathcal M_i}$ soit non nulle, donc bijective sur $E$ par c. On pose

$$
K_i=K_{i-1}\cap\ker\widehat e_i
$$

L’argument de b appliqué dans $K_{i-1}$ donne

$$
K_{i-1}=\mathcal M_i\oplus K_i
$$

Chaque $K_i$ est stable par multiplication à gauche et de dimension strictement inférieure à celle de $K_{i-1}$. Le procédé s’arrête donc à un indice $r$ avec $K_r=\{0\}$. Ainsi

$$
\boxed{\mathcal A=\bigoplus_{i=1}^r\mathcal M_i}
$$

Chaque $\mathcal M_i$ possède les propriétés demandées et a pour dimension $n$. La stabilité de $\mathcal M_i$ et la bijectivité de l’évaluation en $e_i$ permettent de lui appliquer Q2.

### Q4

#### Solution

**a.** Soit $V=\bigcap_{i=1}^r H_i$. Tout élément de chaque $\mathcal M_i$ s’annule sur $V$. Par Q3d, cela vaut pour tout $a\in\mathcal A$. Ainsi $a(V)=\{0\}$ et $V$ est stable par $\mathcal A$. Comme $V\subset H_1$, l’irréductibilité entraîne **$V=\{0\}$**.

**b.** On note $V^\perp$ l’ensemble des formes linéaires qui s’annulent sur $V$. Posons $L\colon E\to\mathbb C^r$, défini par $L(x)=(\ell_1(x),\ldots,\ell_r(x))$. Son noyau est $V$. Toute forme $f\in V^\perp$ définit une forme linéaire sur $\operatorname{Im}L$ par $L(x)\mapsto f(x)$, car $f$ s’annule sur $\ker L$. En prolongeant cette forme à $\mathbb C^r$ et en l’exprimant dans les coordonnées canoniques, on voit que $f$ est une combinaison linéaire des $\ell_i$. Réciproquement, chaque $\ell_i$ s’annule sur $V$. Ainsi

$$
\boxed{V^\perp=\operatorname{Vect}(\ell_1,\ldots,\ell_r)}
$$

**c.** Puisque $V=\{0\}$, les $\ell_i$ engendrent $E^*$. Il en résulte $r\ge n$. La somme directe en Q3d donne $\dim\mathcal A=rn$. Comme $\mathcal A\subset\mathcal L$ et $\dim\mathcal L=n^2$, on a $r\le n$. Ainsi **$r=n$**.

### Q5

#### Solution

Par Q3d et Q4c, $\dim\mathcal A=n^2$. Comme $\mathcal A$ est un sous-espace de $\mathcal L$ de même dimension, on obtient

$$
\boxed{\mathcal A=\mathcal L}
$$

Réciproquement, $\mathcal L$ est irréductible d’après la question préliminaire.

## Partie II

On fixe un sous-groupe $G$ de $\operatorname{GL}(E)$ et l’on note $\langle G\rangle$ le sous-espace de $\mathcal L$ qu’il engendre.

### Q6

#### Solution

**a.** Pour $a\in\mathcal L$, la forme $t_a$ définie par $t_a(b)=\operatorname{tr}(ab)$ est linéaire en $b$, et $a\mapsto t_a$ est linéaire. Dans une base de $E$, notons $A=(a_{ij})$ la matrice de $a$ et $E_{ij}$ l’unité matricielle de ligne $i$ et colonne $j$. On a

$$
\operatorname{tr}(AE_{ij})=a_{ji}
$$

Si $t_a=0$, tous les coefficients de $A$ s’annulent. L’application $a\mapsto t_a$ est injective. Comme $\mathcal L$ et $\mathcal L^*$ ont même dimension finie, **c’est un isomorphisme**.

**b.** La composition de deux éléments de $G$ reste dans $G$. Par bilinéarité, $\langle G\rangle$ est donc une sous-algèbre. Un sous-espace de $E$ stable par $\langle G\rangle$ est stable par $G$, donc, si $G$ est irréductible, $\langle G\rangle$ l’est aussi. Par Q5, $\langle G\rangle=\mathcal L$. L’isomorphisme de a envoie la famille génératrice $(g)_{g\in G}$ de $\mathcal L$ sur la famille **$(t_g)_{g\in G}$ génératrice de $\mathcal L^*$**.

### Q7

#### Solution

**a.** On suppose, jusqu’à la fin de la partie II, que $g^s=I$ pour tout $g\in G$, avec $s\ge 1$ fixé. Pour $g,g'\in G$, le produit $gg'$ appartient à $G$. Toute valeur propre de $gg'$ appartient à l’ensemble $\mu_s$ des racines $s$-ièmes de l’unité, par application de $(gg')^s$ à un vecteur propre. Notons $T$ l’ensemble des sommes de $n$ éléments de $\mu_s$. La trace étant la somme des valeurs propres comptées avec multiplicité, toutes les valeurs de $t_g(g')$ appartiennent à $T$, qui est fini.

**b.** Si $G$ est irréductible, Q6b permet d’extraire une base $(t_{g_1},\ldots,t_{g_{n^2}})$ de $\mathcal L^*$ avec $g_i\in G$. Soit $(b_1,\ldots,b_{n^2})$ la base de $\mathcal L$ caractérisée par $t_{g_i}(b_j)=\delta_{ij}$. Alors

$$
g=\sum_{i=1}^{n^2} t_{g_i}(g)b_i
$$

Chaque coordonnée $t_{g_i}(g)$ appartient à $T$. Les $n^2$ coordonnées déterminent $g$ et ne prennent qu’un nombre fini de valeurs. **Le groupe $G$ est fini.**

### Q8

#### Solution

**a.** Soit $V$ un sous-espace non nul et strict de $E$ stable par $G$. On écrit $E=V\oplus W$ avec les projections $p$ sur $V$ et $q$ sur $W$. La stabilité de $V$ implique $qgp=0$ pour tout $g\in G$. Dans des bases adaptées, la matrice de $g$ a donc la forme

$$
\begin{pmatrix}
[g_V] & B_g\\
0 & [g_W]
\end{pmatrix}
$$

où $g_V=g|_V$, $g_W=(qg)|_W$ et $B_g$ représente $(pg)|_W$. Le produit par blocs donne

$$
(gh)_V=g_Vh_V
$$

$$
(gh)_W=g_Wh_W
$$

Les blocs diagonaux de $I$ sont $I_V$ et $I_W$. En appliquant les identités à $gh$ avec $h=g^{-1}$, dans les deux ordres, on voit que les blocs diagonaux de $g$ sont inversibles. Les ensembles $G_V=\{g_V:g\in G\}$ et $G_W=\{g_W:g\in G\}$ sont donc **des sous-groupes de $\operatorname{GL}(V)$ et $\operatorname{GL}(W)$**.

**b.** Si $g_V=I_V$ et $g_W=I_W$, la décomposition en blocs donne $g=I+pgq$. Posons $N=pgq$. Comme $qp=0$, on a $N^2=0$. Le binôme de Newton donne

$$
g^s=I+s\,pgq
$$

Comme $g^s=I$, on trouve $s\,pgq=0$. Le corps $\mathbb C$ étant de caractéristique nulle, $pgq=0$ et $g=I$. Le morphisme $g\mapsto(g_V,g_W)$ a donc un noyau trivial et **est injectif**.

**c.** Les deux morphismes de a donnent

$$
(g_V)^s=I_V
$$

$$
(g_W)^s=I_W
$$

On raisonne par récurrence forte sur la dimension. En dimension un, le groupe est contenu dans les scalaires qui sont racines $s$-ièmes de l’unité. En dimension supérieure, le cas irréductible est traité en Q7b. Dans le cas réductible, $V$ et $W$ ont des dimensions strictement inférieures et les deux groupes satisfont la même hypothèse. Ils sont finis par récurrence. L’injection de $G$ dans $G_V\times G_W$ obtenue en b montre que **$G$ est fini dans tous les cas**.

## Partie III

On considère un sous-groupe $G$ de $\operatorname{GL}(E)$. On note $\lVert x\rVert$ la norme de $x\in E$ et $|a|$ la norme d’opérateur de $a\in\mathcal L$.

### Q9

#### Solution

Supposons que $\inf_{h\in G}\lVert h(x)\rVert>0$ pour tout $x\ne 0$. Soit $\lambda$ une valeur propre de $g\in G$ et $x\ne 0$ un vecteur propre associé. L’inversibilité de $g$ donne $\lambda\ne 0$. Pour tout $k\in\mathbb Z$, $g^k$ appartient à $G$ et

$$
\lVert g^k(x)\rVert=|\lambda|^k\lVert x\rVert
$$

Si $|\lambda|<1$, on fait tendre $k$ vers $+\infty$. Si $|\lambda|>1$, on fait tendre $k$ vers $-\infty$. Dans chaque cas l’infimum de l’orbite serait nul. Ainsi **$|\lambda|=1$**.

### Q10

#### Solution

**a.** Supposons $G$ irréductible et que toutes les valeurs propres de ses éléments soient de module $1$. On extrait comme en Q7b une base $(t_{g_i})_{1\le i\le n^2}$ de $\mathcal L^*$ grâce à Q6b, et on note $(b_i)_{1\le i\le n^2}$ la base correspondante de $\mathcal L$. Pour tout $g\in G$, les valeurs propres de $g_i g\in G$ sont de module $1$. En sommant ces valeurs propres avec multiplicité, on obtient

$$
|t_{g_i}(g)|\le n
$$

Par la décomposition de $g$ dans la base $(b_i)$ et l’inégalité triangulaire,

$$
|g|\le n\sum_{i=1}^{n^2}|b_i|
$$

Le membre de droite est indépendant de $g$. **$G$ est borné dans $\mathcal L$.**

**b.** Soit $C>0$ un majorant des normes des éléments de $G$. Pour tout $g\in G$, l’inverse $g^{-1}$ appartient à $G$. En appliquant $g^{-1}$ à $g(x)$, on obtient $\lVert x\rVert\le C\lVert g(x)\rVert$. Par conséquent,

$$
\boxed{\inf_{g\in G}\lVert g(x)\rVert\ge\frac{\lVert x\rVert}{C}}
$$

Le membre de droite est strictement positif pour tout $x\ne 0$.

### Q11

#### Solution

**a.** On reprend les notations de Q8. La matrice de $g$ est triangulaire par blocs. En calculant le déterminant de $XI-g$, on obtient

$$
\chi_g(X)=\chi_{g_V}(X)\chi_{g_W}(X)
$$

Toute valeur propre de $g_W$ est donc valeur propre de $g$. La même conclusion vaut pour $g_V$.

**b.** On démontre la propriété par récurrence forte sur la dimension. En dimension un, chaque élément agit par un scalaire de module $1$, donc préserve la norme. En dimension supérieure, Q10b règle le cas irréductible. Dans le cas réductible, les groupes $G_V$ et $G_W$ de Q8a satisfont l’hypothèse spectrale par a. Comme $V$ et $W$ sont de dimensions strictement inférieures à celle de $E$, la propriété s’applique à chacun par récurrence, pour la norme induite par celle de $E$.

Si $x\in V\setminus\{0\}$, alors $g(x)=g_V(x)$. L’infimum sur $G$ est celui sur $G_V$ et est strictement positif. Si $x\notin V$, posons $w=q(x)\ne 0$. Comme $qgp=0$, on a $qg(x)=g_W(w)$. La projection $q$ a une norme d’opérateur finie et positive, d’où

$$
\inf_{g\in G}\lVert g(x)\rVert\ge\frac{1}{|q|}\inf_{h\in G_W}\lVert h(w)\rVert
$$

Le membre de droite est strictement positif par récurrence. Ainsi **l’orbite de tout vecteur non nul reste à distance strictement positive de l’origine**.

### Q12

#### Solution

**a.** Dans la base canonique, $g_k(\xi,\eta)=(\xi,k\xi+\eta)$ pour $k\in\mathbb Z$ et

$$
[g_k]=\begin{pmatrix}1&0\\k&1\end{pmatrix}
$$

On a $g_k g_\ell=g_{k+\ell}$, $g_0=I$ et $g_k^{-1}=g_{-k}$. Ainsi **$G=\{g_k:k\in\mathbb Z\}$ est un sous-groupe**. Sa matrice étant triangulaire, **$1$ est l’unique valeur propre de $g_k$, de multiplicité algébrique deux**.

**b.** La droite $\{(0,\eta):\eta\in\mathbb C\}$ est fixée point par point, donc $G$ est réductible. Pour $\xi\ne 0$, la norme $\lVert g_k(\xi,\eta)\rVert$ est minorée par $|\xi|>0$, uniformément en $k$. Pour $\xi=0$ et $\eta\ne 0$, elle vaut $|\eta|$. L’exemple illustre ainsi Q11b.

D’autre part, le vecteur $(1,0)$ est de norme $1$ et

$$
\lVert g_k(1,0)\rVert=1+|k|
$$

Par conséquent **$G$ n’est pas borné**, malgré la condition spectrale et les minorations orbite par orbite. La conclusion de Q10a peut donc échouer dans le cas réductible.

## Bilan

- Une sous-algèbre complexe irréductible d’endomorphismes est l’algèbre entière. La preuve combine évaluations, minimalité de sous-espaces et dualité.
- Un sous-groupe de $\operatorname{GL}(E)$ qui satisfait $g^s=I$ pour un même entier $s$ est fini. La trace contrôle le cas irréductible et les blocs diagonaux permettent la récurrence.
- Pour un sous-groupe de $\operatorname{GL}(E)$, la condition spectrale de module $1$ équivaut à une distance strictement positive à l’origine pour chaque orbite non nulle. L’irréductibilité implique en outre la bornitude du groupe sous cette condition spectrale.

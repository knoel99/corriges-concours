# ENS MP-PC — Mathématiques-informatique 2008 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve ENS MP-PC dure quatre heures et se déroule sans calculatrice. Ses 29 questions portent sur la convexité et la géométrie des réseaux. La partie 1 établit le lemme de Farkas et la dualité en programmation linéaire. La partie 2 étudie les jauges et démontre le premier théorème de Minkowski. La partie 3 introduit les minima successifs et les réseaux admissibles. La partie 4 construit une base réduite et en déduit un encadrement des minima. Les deux premières parties sont indépendantes. Les deux dernières s’appuient principalement sur la deuxième.

## Partie 1 — Lemme de Farkas et théorème de dualité

### Q1.1

#### Solution

Si $Cx\le 0$ et $Cy\le 0$, alors $C(\lambda x+\mu y)\le 0$ pour $\lambda,\mu\ge 0$.

Si $x=Au$ et $y=Av$ avec $u,v\ge 0$, alors $\lambda x+\mu y=A(\lambda u+\mu v)$ avec $\lambda u+\mu v\ge 0$. Les deux ensembles sont donc des cônes.

Un cône est convexe en prenant les coefficients $\lambda$ et $1-\lambda$ pour $\lambda\in[0,1]$. En prenant les coefficients $\lambda$ et $0$, on obtient la stabilité par multiplication par tout $\lambda\ge 0$.

Réciproquement, si $K$ est convexe et possède cette stabilité, pour $\lambda,\mu\ge 0$ et $x,y\in K$, on a

$$\lambda x+\mu y=\frac12(2\lambda x)+\frac12(2\mu y).$$

Les deux vecteurs entre parenthèses sont dans $K$, donc leur milieu aussi. **Ces deux propriétés caractérisent les cônes.**

Pour chaque ligne $c_i$ de $C$, soit $H_i$ le demi-espace défini par $c_i x\le0$. Le cône polyédral est l'intersection de ces demi-espaces.

$$\boxed{K=\bigcap_{i=1}^{m}H_i}$$

### Q1.2

#### Solution

**a)** Pour chaque $x\in K$, l'inégalité $z\cdot x\le 1$ est conservée par combinaison convexe en $z$. Leur intersection $K^*$ est donc **convexe**.

**b)** Pour $x\in K$, on a $z\cdot x\le 1$ pour tout $z\in K^*$. Par symétrie du produit scalaire, cela donne **$K\subseteq(K^*)^*$**.

**c)** Si $K$ est un cône, alors $tx\in K$ pour $t\ge 0$ et $x\in K$.

Pour $z\in K^*$, la majoration $t(z\cdot x)\le 1$ pour tout $t\ge 0$ entraîne $z\cdot x\le 0$. Réciproquement, cette dernière inégalité pour tout $x\in K$ suffit. Les inégalités homogènes ainsi obtenues sont stables par combinaison linéaire à coefficients positifs ou nuls.

$$\boxed{K^*=\{z\in\mathbb R^n\mid \forall x\in K,\ z\cdot x\le 0\}}$$

**d)** Si $K$ est engendré par $a_1,\ldots,a_m$, la condition de **c)** équivaut à tester les seuls $a_i$, par linéarité et positivité des coefficients. On obtient le cône polyédral **$K^*=\{z\mid A^{\mathsf T}z\le 0\}$** lorsque $z$ est écrit en colonne.

**e)** Si $K=\{x\mid Cx\le 0\}$, toutes les lignes $c_i$ de $C$, identifiées à des vecteurs, appartiennent à $K^*$.

Ainsi $x\in(K^*)^*$ vérifie chaque inégalité $c_i x\le 0$ par **c)** appliqué au cône $K^*$. On en déduit $(K^*)^*\subseteq K$, puis **$(K^*)^*=K$** par **b)**.

### Q1.3

#### Solution

On repère les colonnes par leurs indices, y compris lorsque deux colonnes de $A$ sont égales.

**1. Bonne définition et sorties.** Le rang $n$ fournit la base initiale. Dans toute base courante $\mathcal D$, les coordonnées de $b$ sont uniques. À l'étape 3, $c$ est la forme linéaire qui donne la coordonnée d'indice $h$ dans cette base.

Si $k$ existe, $c(a_k)<0$ entraîne que $a_k$ est hors de l'espace engendré par $\mathcal D\setminus\{a_h\}$, sur lequel $c$ s'annule. Le remplacement donne une nouvelle base.

À l'arrêt à l'étape 2, les coordonnées de $b$ dans la base sont toutes positives ou nulles. Complétées par des zéros sur les autres indices, elles donnent $b=Ay$ avec $y\ge 0$, donc **$b\in K$**. À l'arrêt à l'étape 3, on a **$-c\in K^*$**, par Q1.2(d), puisque tous les $c(a_k)$ sont positifs ou nuls.

De plus, $c(b)$ est la coordonnée négative $\mu_h$.

$$\boxed{c(b)<0}$$

**2. Absence de cycle.** Notons $D_\ell$ l'ensemble d'indices de la base au début de l'itération $\ell$. Supposons $D_i=D_j$ avec $i<j$.

Soit $r$ le plus grand indice dont la présence varie de $D_i$ à $D_j$. Comme la présence initiale et finale coïncide, on peut prendre un départ de $r$ suivi d'un retour.

Si $r$ est absent de $D_i$, on lit le cycle en partant d'une base qui contient $r$, ce qui est permis puisque la règle de pivot est déterministe. Notons $p$ l'itération du départ et $q$ celle du retour.

Soit $c_q$ la forme de l'étape 3 à l'itération $q$.

Pour $s\in D_p$, décomposons selon l'indice.

- Si $s>r$, alors $s\in D_q$ et $s$ ne quitte pas la base à l'itération $q$. Ainsi $c_q(a_s)=0$.
- Si $s<r$, le choix de l'indice sortant à l'itération $p$ donne $\mu_s^{(p)}\ge 0$. Le choix de l'indice entrant à l'itération $q$ donne $c_q(a_s)\ge 0$.
- Pour $s=r$, on a $\mu_r^{(p)}<0$ puisque $r$ sort à l'itération $p$, et $c_q(a_r)<0$ puisqu'il rentre à l'itération $q$.

En évaluant $c_q$ sur la décomposition de $b$ dans la base $D_p$, on trouve

$$c_q(b)=\sum_{s\in D_p}\mu_s^{(p)}c_q(a_s).$$

La somme est strictement positive. Or dans la base $D_q$, la forme $c_q$ donne précisément une coordonnée négative de $b$, ce qui est contradictoire. **Aucune base indicée ne se répète.** Leur nombre étant fini, l'algorithme termine.

**3. Alternative de Farkas.** L'arrêt à l'étape 2 donne la première possibilité. À l'étape 3, $c$ donne la seconde, car elle s'annule sur les $n-1$ autres colonnes de la base courante. Si $b=Ay$ avec $y\ge 0$ et si $cA\ge 0$, alors $c(b)=(cA)y\ge 0$, ce qui exclut une valeur strictement négative. **Les deux possibilités sont exclusives et l'une se réalise.**

### Q1.4

#### Solution

**1. Cône engendré.** Soit $K$ le cône engendré par $a_1,\ldots,a_m$ et soit $A$ la matrice de ces colonnes.

Par Q1.2, l'appartenance de $b$ à $(K^*)^*$ signifie que toute forme linéaire $c$ telle que $cA\le 0$ vérifie $c(b)\le 0$.

La forme affaiblie de Farkas admise dans l'énoncé identifie cette condition à l'existence de $y\ge 0$ tel que $Ay=b$. D'où **$(K^*)^*=K$**.

Posons $S=\operatorname{Vect}(a_1,\ldots,a_m)$ et $s=\dim S$. Si $s=0$, alors $K=\{0\}$ est donné par les inégalités $x_i\le 0$ et $-x_i\le 0$ pour chaque coordonnée.

Si $s\ge 1$, considérons toutes les familles de $s-1$ générateurs indépendants. Pour chaque famille, on retient les deux formes unitaires sur $S$ qui s'annulent sur cette famille, puis on conserve celles qui sont positives ou nulles sur tous les générateurs. On obtient une famille finie $\mathcal F$, dont chaque forme s'étend à $\mathbb R^n$ en s'annulant sur $S^\perp$.

Tout point de $K$ appartient à $S$ et satisfait $c(x)\ge 0$ pour $c\in\mathcal F$.

Si $b\in S\setminus K$, Farkas appliqué dans $S$ donne une forme $c$ non nulle qui s'annule sur $s-1$ générateurs indépendants, est positive ou nulle sur tous les $a_i$ et vérifie $c(b)<0$.

Après division par sa norme, cette forme appartient à $\mathcal F$. Ainsi,

$$\boxed{K=S\cap\bigcap_{c\in\mathcal F}\{x\in\mathbb R^n\mid c(x)\ge 0\}}$$

Les équations linéaires définissant $S$ s'écrivent chacune comme deux inégalités opposées, donc **$K$ est polyédral**.

**2. Cône polyédral.** Si $K=\{x\mid Cx\le 0\}$, soit $J$ le cône engendré par les vecteurs représentant les lignes de $C$. Par Q1.2(d), $J^*=K$. Par le point 1, $J$ est aussi polyédral.

Écrivons $J=\{z\mid Dz\le 0\}$ et posons $L$ égal au cône engendré par les lignes de $D$. On obtient $L^*=J$ par Q1.2(d), puis $K=(L^*)^*$ en prenant les polaires. La bipolarité pour le cône engendré $L$ donne

$$\boxed{K=L}$$

### Q1.5

#### Solution

**Critère de réalisabilité.** L'inégalité $Ax\le b$ admet une solution si et seulement si le système suivant admet une solution $u,v,s\ge 0$.

$$\begin{pmatrix}A&-A&I_n\end{pmatrix}\begin{pmatrix}u\\v\\s\end{pmatrix}=b$$

En effet, on prend $x=u-v$ et $s=b-Ax$. Toute solution $x$ s'écrit comme une différence de deux vecteurs positifs ou nuls.

Farkas donne alors la caractérisation par les formes $y$ telles que $yA\ge 0$, $-yA\ge 0$ et $yI_n\ge 0$. Ainsi **le système est réalisable si et seulement si** tout $y\ge 0$ qui vérifie $yA=0$ vérifie également

$$\boxed{yb\ge 0}$$

**Dualité faible.** Écrivons désormais $x$ et $y$ en colonnes. Pour tout couple réalisable, $Ax\le b$, $A^{\mathsf T}y=c$ et $y\ge 0$. On a $c\cdot x=y\cdot Ax$, et donc

$$c\cdot x\le y\cdot b.$$

**Dualité forte.** Cherchons un couple réalisable vérifiant également $-c\cdot x+b\cdot y\le 0$. Le système est $B\binom{x}{y}\le d$, avec un zéro scalaire pour l'inégalité d'objectif et un zéro vectoriel pour les inégalités de signe. Ses données s'écrivent

$$B=\begin{pmatrix}A&0\\0&A^{\mathsf T}\\0&-A^{\mathsf T}\\-c^{\mathsf T}&b^{\mathsf T}\\0&-I_n\end{pmatrix}.$$

$$d=\begin{pmatrix}b\\c\\-c\\0\\0_n\end{pmatrix}.$$

Soient les multiplicateurs positifs ou nuls $\alpha,\beta,\gamma,t,\delta$ associés aux cinq blocs. S'ils annulent la matrice, ils vérifient

$$A^{\mathsf T}\alpha=t c.$$

$$A(\beta-\gamma)+t b=\delta.$$

La quantité à montrer positive ou nulle est $\alpha\cdot b+(\beta-\gamma)\cdot c$. Pour $t>0$, la deuxième relation multipliée scalairement par $\alpha$, puis la première, donnent

$$t\bigl(\alpha\cdot b+(\beta-\gamma)\cdot c\bigr)=\alpha\cdot\delta.$$

Le membre de droite est positif ou nul. Pour $t=0$, soient $x_0$ réalisable pour le primal et $y_0$ réalisable pour le dual. Comme $\alpha\ge 0$ et $A^{\mathsf T}\alpha=0$, on a $\alpha\cdot b\ge\alpha\cdot Ax_0=0$.

Par $A^{\mathsf T}y_0=c$ et $A(\beta-\gamma)=\delta$,

$$(\beta-\gamma)\cdot c=y_0\cdot\delta.$$

Ce terme est également positif ou nul. Le critère de réalisabilité s'applique, et le couple obtenu réalise l'égalité en dualité faible. Chaque valeur primale est majorée par la valeur de ce point dual, et chaque valeur duale est minorée par la valeur de ce point primal. Les deux extrema sont atteints.

$$\boxed{\max_{Ax\le b}c\cdot x=\min_{\substack{y\ge 0\\ A^{\mathsf T}y=c}}b\cdot y}$$

## Partie 2 — Corps convexes, normes et premier théorème de Minkowski

### Q2.1

#### Solution

**1. Convergence et relation fonctionnelle.** Pour $x>0$, l'intégrande est équivalent à $t^{x-1}$ en $0$ et est dominé par $t^{-2}$ pour $t$ assez grand.

Dans l'intégration par parties de $\Gamma(x+1)$, le terme $t^x e^{-t}$ tend vers zéro aux deux bornes. Ainsi

$$\boxed{\Gamma(x+1)=x\Gamma(x)}$$

**2. Intégrale bêta.** Soient $p,q>0$. Dans le produit des intégrales définissant $\Gamma(p)$ et $\Gamma(q)$, on note $s$ et $t$ leurs variables respectives.

Dans l'intégrale en $s$, le changement $u=s+t$ donne

$$\Gamma(p)\Gamma(q)=\int_0^\infty\int_t^\infty e^{-u}(u-t)^{p-1}t^{q-1}\,du\,dt$$

Les intégrandes étant positifs, on peut intégrer d'abord en $t$ sur $[0,u]$, puis en $u$ sur $\mathbb R_+$. Pour $u>0$, on pose $t=uv$ dans l'intégrale intérieure.

Les puissances et le différentiel donnent le facteur $u^{p+q-1}$, d'où

$$\boxed{\Gamma(p)\Gamma(q)=\Gamma(p+q)\int_0^1(1-v)^{p-1}v^{q-1}\,dv}$$

### Q2.2

#### Solution

Pour $R>0$, l'homothétie de rapport $R$ en dimension $n$ donne

$$\boxed{V_{r,n}(R)=R^nV_{r,n}(1)}$$

La même formule vaut pour $R=0$. Pour $n\ge 2$, la section de la boule unité à dernière coordonnée $t\in[-1,1]$ est une boule de rayon $(1-|t|^r)^{1/r}$ en dimension $n-1$. Par intégration des sections et symétrie,

$$V_{r,n}(1)=2V_{r,n-1}(1)\int_0^1(1-t^r)^{(n-1)/r}\,dt$$

On pose $v=t^r$, puis on applique la Q2.1 avec $p=1+(n-1)/r$ et $q=1/r$. La relation fonctionnelle appliquée à $q$ conduit à

$$V_{r,n}(1)=\frac{2\Gamma(1+1/r)\Gamma(1+(n-1)/r)}{\Gamma(1+n/r)}V_{r,n-1}(1)$$

Puisque $V_{r,1}(1)=2$, il vient par récurrence

$$\boxed{V_{r,n}(1)=\frac{\bigl(2\Gamma(1+1/r)\bigr)^n}{\Gamma(1+n/r)}}$$

On a $\Gamma(1)=1$, d'où $\Gamma(k+1)=k!$ pour tout entier $k\ge 0$. La Q2.1 appliquée à $p=q=1/2$ donne $\Gamma(1/2)^2=\pi$ en posant $v=\sin^2\theta$ dans l'intégrale.

Comme $\Gamma$ est positive, on obtient $\Gamma(3/2)=\sqrt{\pi}/2$. Finalement

$$\boxed{V_{1,n}(1)=\frac{2^n}{n!}}$$

$$\boxed{V_{2,n}(1)=\frac{\pi^{n/2}}{\Gamma(1+n/2)}}$$

### Q2.3

#### Solution

Pour $x,y\in\overline K$, on prend deux suites de $K$ qui convergent vers $x$ et $y$.

À coefficient $\theta\in[0,1]$ fixé, les combinaisons convexes terme à terme convergent vers $\theta x+(1-\theta)y$, qui appartient ainsi à $\overline K$.

Si $x,y\in\mathring K$, on choisit $\rho>0$ tel que les boules de rayon $\rho$ centrées en ces deux points soient incluses dans $K$.

Pour $\|h\|_2<\rho$, la combinaison convexe de $x+h$ et $y+h$ appartient à $K$.

Cela donne une boule de rayon $\rho$ autour de $\theta x+(1-\theta)y$. **L'adhérence et l'intérieur de $K$ sont convexes.**

Supposons maintenant $B_2(0,\rho)\subset K$. Pour $x\in K$ et $0\le s<1$, la convexité donne

$$sx+(1-s)B_2(0,\rho)\subset K$$

Si $x\in\overline K$ et $0<s<1$, on choisit $x'\in K$ tel que $\|sx-sx'\|_2<(1-s)\rho/2$.

La boule de centre $sx$ et de rayon $(1-s)\rho/2$ est alors incluse dans celle de centre $sx'$ et de rayon $(1-s)\rho$, donc dans $K$. Le cas $s=0$ résulte directement de l'hypothèse sur l'origine.

On a donc, pour $0\le s<1$,

$$\boxed{s\overline K\subset\mathring K}$$

Cela donne en particulier $sK\subset\mathring K$. En appliquant cette inclusion renforcée à $s=1/\lambda$ avec $\lambda>1$, on trouve

$$\boxed{\overline K\subset\lambda K}$$

### Q2.4

#### Solution

Choisissons deux rayons $\rho,R>0$ tels que $\overline B_2(0,\rho)\subset K\subset\overline B_2(0,R)$. Pour $x\ne0$, le facteur $\|x\|_2/\rho$ est admissible dans la définition de la jauge, tandis que tout facteur admissible est au moins $\|x\|_2/R$. La jauge existe donc et vérifie, pour tout $x$,

$$\frac{\|x\|_2}{R}\le f(x)$$

$$f(x)\le\frac{\|x\|_2}{\rho}$$

En particulier, **$f(x)>0$ pour $x\ne0$**.

Pour $\alpha>0$, les facteurs admissibles pour $\alpha x$ sont les $\alpha\lambda$ où $\lambda$ est admissible pour $x$. Par passage à l'infimum, et aussi pour $x=0$,

$$\boxed{f(\alpha x)=\alpha f(x)}$$

Si $x\ne0$, il existe des facteurs admissibles $\lambda_k$ qui tendent vers $f(x)>0$. Alors $x/\lambda_k\in K$ converge vers $x/f(x)$, qui appartient donc à $\overline K$.

Si $f(x)<1$, la Q2.3 donne $x\in\mathring K$ en appliquant la dilatation de rapport $f(x)$ à $x/f(x)$ pour $x\ne0$.

Réciproquement, si $x\in\mathring K$ et $x\ne0$, on a $x/s\in K$ pour $s<1$ assez proche de $1$, donc $f(x)\le s<1$.

Si $f(x)\le 1$, on a $x\in\overline K$ par convexité de $\overline K$, qui contient $0$ et, pour $x\ne0$, $x/f(x)$.

Réciproquement, $\overline K\subset\lambda K$ pour tout $\lambda>1$, donc $f(x)\le1$ pour $x\in\overline K$. Ainsi

$$\boxed{\mathring K=\{x:f(x)<1\}}$$

$$\boxed{\overline K=\{x:f(x)\le1\}}$$

Si $x,y\ne0$, le vecteur $(x+y)/(f(x)+f(y))$ est une combinaison convexe de $x/f(x)$ et $y/f(y)$, donc appartient à $\overline K$. Sa jauge est au plus $1$, d'où par homogénéité

$$\boxed{f(x+y)\le f(x)+f(y)}$$

Si l'un des deux vecteurs est nul, cette inégalité est immédiate.

### Q2.5

#### Solution

Par homogénéité appliquée à $0$ avec le facteur $2$, on a $f(0)=0$. Avec la base canonique $(e_i)$, soit $M=\max_{1\le i\le n}\max\{f(e_i),f(-e_i)\}>0$. La sous-additivité appliquée à la décomposition de $x$ suivant cette base, puis l'homogénéité appliquée à chaque coordonnée avec son signe, donnent

$$\boxed{f(x)\le M\sum_{i=1}^n |x_i|}$$

En particulier, $f$ est continue en $0$. Pour $x,y\in\mathbb R^n$, la sous-additivité donne $f(x)-f(y)\le f(x-y)$ et $f(y)-f(x)\le f(y-x)$. On en déduit

$$|f(x)-f(y)|\le M\sum_{i=1}^n|x_i-y_i|$$

La fonction $f$ est donc continue sur $\mathbb R^n$. L'ensemble $K=\{x:f(x)\le1\}$ est convexe par sous-additivité et homogénéité, et contient un voisinage de $0$ par continuité. Sur la sphère euclidienne unité, $f$ est continue et strictement positive, donc son minimum $m$ y est positif. Par homogénéité,

$$m\|x\|_2\le f(x)$$

Ainsi $K$ est borné.

Pour $\lambda>0$, on a $x\in\lambda K$ exactement si $f(x/\lambda)\le1$. Par homogénéité, la condition est $f(x)\le\lambda$.

**L'infimum des facteurs admissibles est $f(x)$, qui est donc la jauge de $K$.**

### Q2.6

#### Solution

Posons $h(z)=\sup_{x\in K} z\cdot x$. Soient $\rho,R>0$ tels que $\overline B_2(0,\rho)\subset K\subset\overline B_2(0,R)$. Par Cauchy–Schwarz et en choisissant, pour $z\ne0$, $x=\rho z/\|z\|_2$,

$$\rho\|z\|_2\le h(z)$$

$$h(z)\le R\|z\|_2$$

Le polaire $K^*=\{z:h(z)\le1\}$ est convexe comme intersection de demi-espaces affines. Les bornes précédentes montrent qu'il contient une boule de rayon $1/R$ et qu'il est borné par la boule de rayon $1/\rho$. C'est donc un corps convexe.

Pour $\lambda>0$, la condition $z\in\lambda K^*$ équivaut, par définition du polaire, à $z\cdot x\le\lambda$ pour tout $x\in K$. Cette condition signifie $h(z)\le\lambda$. En prenant l'infimum, et comme les deux fonctions s'annulent en $0$,

$$\boxed{f^*(z)=\sup_{x\in K} z\cdot x}$$

### Q2.7

#### Solution

Le cube semi-ouvert $C=[0,1)^n$ et ses translatés $u+C$, pour $u\in\mathbb Z^n$, partitionnent $\mathbb R^n$. Par translation, l'ensemble $E_u=C\cap(K-u)$ a pour volume $V_u$. Or

$$\sum_{u\in\mathbb Z^n}\operatorname{Vol}(E_u)=\operatorname{Vol}(K)$$

Le volume de $K$ dépasse $1$. Si les $E_u$ étaient deux à deux disjoints, cette somme serait au plus $\operatorname{Vol}(C)=1$. Il existe donc $u\ne v$ et $w\in E_u\cap E_v$.

Les points $z_1=u+w$ et $z_2=v+w$ appartiennent à $K$ et vérifient

$$\boxed{z_1-z_2\in\mathbb Z^n\setminus\{0\}}$$

### Q2.8

#### Solution

Si $\operatorname{Vol}(K)>2^n$, le volume de $\tfrac12 K$ dépasse $1$. D'après la Q2.7, il existe $u,v\in\tfrac12 K$ dont la différence est entière et non nulle.

Or $2u$ et $-2v$ appartiennent à $K$ par symétrie. Leur milieu $u-v$ appartient donc à $K$ par convexité.

Si $\operatorname{Vol}(K)\ge2^n$ et $K$ est fermé, pour chaque entier $m\ge1$ on applique le cas strict à $(1+1/m)K$. On obtient des points entiers non nuls $x_m$ dans le borné $2K$, qui ne contient qu'un nombre fini de points entiers.

L'un d'eux, $x$, est donc choisi pour une infinité d'indices. Pour ces indices, $x/(1+1/m)\in K$, d'où $x\in K$ par fermeture. **Dans les deux cas, $K$ contient un point entier non nul.**

### Q2.9

#### Solution

La borne $f(x)\ge\|x\|_2/R$ de la Q2.4 montre qu'il n'existe qu'un nombre fini de points entiers de jauge inférieure ou égale à $f(e_1)$. Le minimum $s$ de $f$ sur $\mathbb Z^n\setminus\{0\}$ existe donc.

Si $x\in\lambda K$ est entier non nul, alors $f(x)\le\lambda$, donc $s\le\lambda$.

Réciproquement, si $\lambda>s$ et $x$ réalise le minimum, alors $f(x/\lambda)<1$, donc $x/\lambda\in\mathring K$ par la Q2.4. Ainsi

$$\boxed{\inf\{\lambda>0:\lambda K\cap\mathbb Z^n\ne\{0\}\}=\min_{x\in\mathbb Z^n\setminus\{0\}} f(x)}$$

Pour $\lambda>2\operatorname{Vol}(K)^{-1/n}$, le volume de $\lambda K$ dépasse $2^n$. Par la Q2.8, ce rapport $\lambda$ est admissible dans l'infimum. En passant à la limite puis en prenant un minimiseur $x$, on obtient

$$\boxed{f(x)\le 2\operatorname{Vol}(K)^{-1/n}}$$

Enfin $L=A^{-1}K$ est un corps convexe symétrique. Sa jauge est $y\mapsto f(Ay)$ puisque $y\in\lambda L$ équivaut à $Ay\in\lambda K$. Par changement linéaire de variables,

$$\operatorname{Vol}(L)=|\det A|^{-1}\operatorname{Vol}(K)$$

On applique le résultat précédent à $L$. Il existe $y\in\mathbb Z^n\setminus\{0\}$ tel qu'en notant $x=Ay$,

$$\boxed{f(x)\le 2\operatorname{Vol}(K)^{-1/n}|\det A|^{1/n}}$$

### Q2.10

#### Solution

Pour $K=[-1,1]^n$, la jauge est $x\mapsto\max_i|x_i|$ et le volume est $2^n$.

La Q2.9 fournit $y\in\mathbb Z^n\setminus\{0\}$ avec $x=Ay$ vérifiant $|x_i|\le |\det A|^{1/n}$ pour tout $i$. En multipliant,

$$\boxed{|x_1\cdots x_n|\le|\det A|}$$

Pour la jauge $f(x)=\frac1n\sum_{i=1}^n|x_i|$, la boule unité est celle de rayon $n$ pour la norme $\|\cdot\|_1$. D'après la Q2.2, son volume est $(2n)^n/n!$. Une nouvelle application de la Q2.9 donne un vecteur $x=Ay$ avec $y$ entier non nul, tel que

$$\frac1n\sum_{i=1}^n|x_i|\le\frac{(n!|\det A|)^{1/n}}{n}$$

Si toutes les coordonnées sont non nulles, la concavité du logarithme donne, après exponentiation, la majoration de la moyenne géométrique des $|x_i|$ par leur moyenne arithmétique. Si l'une des coordonnées s'annule, le produit est nul. Dans les deux cas,

$$\boxed{|x_1\cdots x_n|\le|\det A|\frac{n!}{n^n}}$$

### Q2.11

#### Solution

**Pavé.** L'affirmation demande $c_i>0$ pour tout $i$. Si une borne $c_i$ est négative, l'inégalité $|x_i|\le c_i$ est impossible.

Sous l'hypothèse de positivité, le pavé $P=\prod_i[-c_i,c_i]$ est fermé, convexe et symétrique, de volume $2^n$ puisque $\prod_i c_i=1$. Il en est de même pour $A^{-1}P$ puisque $|\det A|=1$.

Par la Q2.8, $A^{-1}P$ contient $y\in\mathbb Z^n\setminus\{0\}$, donc $x=Ay$ vérifie les inégalités requises.

**Approximation simultanée.** La borne imprimée $N^{-1-1/n}$ est fausse. Pour un entier $N>2^n$, prenons $\alpha_1=1/(2N)$.

Pour tout entier $q$ tel que $1\le q\le N$, une fraction $p_1/q$ est soit au plus $0$, soit au moins $1/N$.

Son écart à $\alpha_1$ est donc au moins $1/(2N)$, strictement supérieur à $N^{-1-1/n}$.

Le résultat du pavé s'applique en dimension $n+1$ à la transformation linéaire qui envoie $(q,p_1,\ldots,p_n)$ sur

$$\begin{pmatrix} q/N\\ N^{1/n}(q\alpha_1-p_1)\\ \vdots\\ N^{1/n}(q\alpha_n-p_n)\end{pmatrix}$$

Sa matrice est triangulaire inférieure avec diagonale $1/N,-N^{1/n},\ldots,-N^{1/n}$, donc de déterminant de valeur absolue $1$. On choisit le cube avec tous les $c_i$ égaux à $1$.

On obtient un vecteur entier non nul $(q,p_1,\ldots,p_n)$ tel que $|q|\le N$ et $|q\alpha_i-p_i|\le N^{-1/n}$ pour tout $i$.

Si $q=0$, chacun des $|p_i|$ est strictement inférieur à $1$ et le vecteur est nul, ce qui est exclu. En changeant au besoin tous les signes, on obtient $1\le q\le N$ et, pour tout $i$,

$$\boxed{\left|\alpha_i-\frac{p_i}{q}\right|\le\frac{1}{qN^{1/n}}}$$

## Partie 3 — Minima successifs et réseaux admissibles

### Q3.1

#### Solution

Les infima définissant les $\lambda_i$ portent sur des facteurs de dilatation $\lambda>0$. On pose $E_0=\{0\}$.

Pour chaque $i\in\{1,\ldots,n\}$, on choisit $x_i$ minimisant $f$ sur $\mathbb Z^n\setminus E_{i-1}$. On pose alors $E_i=\operatorname{Vect}(x_1,\ldots,x_i)$.

Le choix est possible. En effet, $E_{i-1}$ est un sous-espace strict, donc un vecteur de la base canonique est hors de $E_{i-1}$. Le sous-niveau de $f$ limité par la valeur en ce vecteur est borné, puisque $\{f\le1\}=\overline K$ d’après Q2.4, et ne contient qu’un nombre fini de points entiers. Les $x_i$ sont indépendants et les $m_i=f(x_i)$ sont croissants au sens large, car les ensembles sur lesquels on minimise décroissent.

Pour $\lambda>m_i$, tous les $x_1,\ldots,x_i$ appartiennent à $\lambda K$ par Q2.4. Ainsi $\lambda_i\le m_i$.

Pour $0<\lambda<m_i$, tout point entier de $\lambda K$ a une jauge strictement inférieure à $m_i$, donc appartient à $E_{i-1}$. La dimension de l’espace engendré est alors au plus $i-1$, d’où $\lambda_i\ge m_i$. Par conséquent,

$$\boxed{f(x_i)=\lambda_i(K)}$$

et $f(x_i)$ est le minimum demandé en dehors de $E_{i-1}$. L’appartenance des $x_i$ à $\lambda_i K$ peut échouer si $K$ est ouvert.

### Q3.2

#### Solution

Les colonnes de $B$ appartiennent à $A\mathbb Z^n$. Leurs coordonnées dans la base $A$ forment donc une matrice entière $Q$ telle que

$$B=AQ.$$

De même, il existe une matrice entière $P$ telle que $A=BP$. L’inversibilité de $A$ donne $QP=I_n$, donc $P=Q^{-1}$.

Les déterminants de $Q$ et $P$ sont des entiers de produit $1$, d’où $|\det Q|=1$. On obtient

$$\boxed{|\det B|=|\det A|}$$

ce qui définit bien $\det(\Lambda)$.

### Q3.3

#### Solution

Soit $\Lambda=A\mathbb Z^n$. Le corps $A^{-1}K$ est convexe, borné, symétrique et contient $0$ dans son intérieur. Son volume vaut $\operatorname{Vol}(K)/|\det A|$.

Par Q2.8, si $\operatorname{Vol}(K)>2^n\det(\Lambda)$, alors $A^{-1}K$ contient un entier non nul, dont l’image par $A$ appartient à $K\cap\Lambda$. Toute $\Lambda$ admissible vérifie donc $2^n\det(\Lambda)\ge\operatorname{Vol}(K)$. L’infimum sur ces réseaux donne

$$\boxed{2^n\Delta(K)\ge\operatorname{Vol}(K)}$$

Réciproquement, appliquée avec $\mathbb Z^n$, cette inégalité interdit que ce réseau, de déterminant $1$, soit admissible pour un corps de volume strictement supérieur à $2^n$. On retrouve le théorème de Minkowski sous sa forme stricte. Pour $K$ fermé de volume $2^n$, on applique cette forme à $(1+1/k)K$.

Les points entiers non nuls obtenus sont dans le borné $2K$. Un même point revient pour une infinité de $k$ et appartient à $K$ par fermeture.

### Q3.4

#### Solution

Pour $v\in\mathbb Z^n$, le coefficient de $u$ dans une éventuelle décomposition de $v$ dans la base de $\Lambda(p,u)$ vaut $v_1$.

Les autres coefficients sont entiers exactement lorsque, pour chaque $i$ de $2$ à $n$,

$$v_i\equiv v_1u_i\pmod p.$$

Si $v\in Y$, la classe de $v_1$ est inversible modulo $p$.

La seule valeur admissible de $u_i$ est donc le représentant dans $\{0,\ldots,p-1\}$ de $v_i v_1^{-1}$ modulo $p$. Ces choix donnent bien $v\in\Lambda(p,u)$. Ainsi,

$$\boxed{Y=\bigsqcup_u\bigl(\Lambda(p,u)\cap Y\bigr)}$$

avec $p^{n-1}$ choix de $u$. Pour chaque $u$, la classe est non vide puisqu’elle contient $u$.

### Q3.5

#### Solution

Écrivons $s=p^{-(n-1)/n}$. D’après Q3.4, la somme sur les $p^{n-1}$ choix de $u$ des nombres $\#(K\cap s(\Lambda(p,u)\cap Y))$ vaut $\#(K\cap sY)$.

Un point de $K\cap sY$ est l’origine d’un cube de la grille qui rencontre $K$. Distincts, ces points correspondent à des cubes distincts. Notons $M_p$ la moyenne des nombres à sommer. Soit $I_p$ l’ensemble des origines des cubes de la grille qui rencontrent $K$. On obtient

$$M_p\le p^{-(n-1)}\# I_p.$$

Pour $n\ge2$, cette borne est strictement inférieure à $1$ pour $p$ assez grand, d’après la limite admise et $\operatorname{Vol}(K)<1$. Pour un certain $u$, la quantité entière comptée est donc nulle.

Choisissons de plus $p$ assez grand pour que $|x_i|<p^{1/n}$ pour tous $x\in K$ et tous $i$.

Si $v\in s^{-1}K\cap\Lambda(p,u)$, l’absence de point dans $\Lambda(p,u)\cap Y$ impose $p\mid v_1$. Les congruences de Q3.4 donnent $p\mid v_i$ pour tout $i$.

Or $|v_i|<p$ par choix de $p$, donc $v=0$. Le réseau $s\Lambda(p,u)$ est admissible. La matrice de la base de $\Lambda(p,u)$ est triangulaire de diagonale $(1,p,\ldots,p)$, donc

$$\det\bigl(s\Lambda(p,u)\bigr)=s^n p^{n-1}.$$

Ce déterminant vaut $1$. Pour $n=1$, un intervalle symétrique de longueur strictement inférieure à $1$ est contenu dans $(-1/2,1/2)$.

Le réseau $\Lambda(p,(1))=\mathbb Z$ est donc admissible et l’ensemble compté est vide pour tout $p$. **Il existe dans tous les cas un réseau admissible de déterminant $1$.**

### Q3.6

#### Solution

Soit $V=\operatorname{Vol}(K)$. Pour tout $a>V$, le corps $a^{-1/n}K$ a pour volume $V/a<1$. Il admet par Q3.5 un réseau $\Lambda$ admissible de déterminant $1$.

Alors $a^{1/n}\Lambda$ est admissible pour $K$ et son déterminant vaut $a$. Il s’ensuit que $\Delta(K)\le a$ pour tout $a>V$, puis

$$\boxed{\Delta(K)\le\operatorname{Vol}(K)}$$

## Partie 4 — Réduction de base de Lovász et Scarf

On conserve la symétrie de $K$ par rapport à $0$ des parties précédentes pour Q4.2, Q4.4, Q4.6 et Q4.7. Les autres démonstrations valent pour une jauge quelconque. On note $E_j=\operatorname{Vect}(b_1,\ldots,b_j)$, avec $E_0=\{0\}$. La définition de $f_i$ ne dépend que de $E_{i-1}$.

### Q4.1

#### Solution

L'image $\pi_i(K)$ est convexe et bornée. Une boule centrée en $0$ et contenue dans $K$ donne, par intersection avec l'espace d'arrivée de $\pi_i$, une boule relative contenue dans $\pi_i(K)$. Cette image est donc un corps convexe dans cet espace.

Pour $t>0$, $\pi_i(x)\in t\pi_i(K)$ équivaut à l'existence d'un $u\in E_{i-1}$ tel que $x+u\in tK$. Prenant l'infimum sur $t>0$, puis échangeant l'ordre des deux infimums, on obtient

$$\boxed{g_i(\pi_i(x))=\inf_{u\in E_{i-1}}f(x+u).}$$

Cette formule vaut aussi si $\pi_i(x)=0$, car on peut alors choisir $u=-x$. Comme $K$ est borné, il existe $a>0$ tel que $f(v)\ge a\|v\|_2$ pour tout $v$. D'où

$$f_i(x)\ge a\,\operatorname{dist}_2(x,E_{i-1}).$$

Les fonctions $f_i$ sont invariantes par translation dans $E_{i-1}$ et vérifient $f_i\le f$. Elles sont continues par Q2.5 appliquée à la jauge $g_i$.

### Q4.2

#### Solution

Soit $x=\sum_{j=1}^n m_jb_j$ un vecteur entier non nul et soit $k$ le plus grand indice tel que $m_k\ne0$. Les coordonnées $m_j$ sont entières puisque la famille est une base du réseau. Dans $f_k(x)$, les termes d'indices strictement inférieurs à $k$ s'effacent. Par homogénéité et symétrie,

$$f_k(x)=|m_k|f_k(b_k).$$

Puisque $|m_k|\ge1$, on a $f(x)\ge f_k(b_k)$. Sous l'hypothèse de croissance, $f_k(b_k)\ge f_1(b_1)$. Le vecteur entier $b_1$ fournit l'égalité dans la minimisation de $f$ sur les vecteurs entiers non nuls. Par Q3.1,

$$\boxed{f(b_1)=\lambda_1(K).}$$

La symétrie est nécessaire sous cette formulation. En dimension $1$, pour $K=[-2,1]$ et $b_1=1$, la condition de croissance est automatique, mais $f(b_1)=1$ et $\lambda_1(K)=1/2$.

### Q4.3

#### Solution

L'addition d'un multiple entier d'un vecteur à un autre et l'échange de deux vecteurs préservent la base du réseau. À l'étape 2, la minoration de Q4.1 entraîne que $f_i(b_{i+1}+\mu b_i)$ tend vers $+\infty$ lorsque $|\mu|$ tend vers l'infini. En effet, la projection orthogonale de $b_i$ sur $E_{i-1}^{\perp}$ est non nulle. Le minimum entier est donc atteint.

Avant une itération d'indice $i$, toutes les paires d'indice $j<i$ sont réduites. L'étape 2 conserve ces paires et impose (i) à la paire d'indice $i$. Si le test (ii) réussit, l'invariant est acquis pour l'indice $i+1$. En cas d'échange, les paires d'indice $j\le i-2$ restent inchangées, ainsi que les sous-espaces qui définissent leurs jauges. L'invariant est donc acquis pour le nouvel indice $\max(1,i-1)$.

Si l'exécution était infinie, il y aurait une infinité d'échanges, car en leur absence l'indice augmente jusqu'à $n$. Soit $i$ le plus petit indice où une infinité d'échanges ont lieu. Après le dernier échange d'indice inférieur à $i$, $E_{i-1}$ est fixe. Une addition entière conserve l'espace engendré par les $i-1$ premiers vecteurs. Tout échange d'indice supérieur ou égal à $i$ les laisse inchangés.

Fixons alors une base du réseau de cette étape et notons $T$ l'application formée par ses $n-i+1$ dernières coordonnées. Son noyau est $E_{i-1}$ et $T$ envoie $\mathbb Z^n$ dans $\mathbb Z^{n-i+1}$.

Pour $z\in\mathbb Z^n\setminus E_{i-1}$ et $u\in E_{i-1}$, $T(z+u)=Tz$ est entier non nul. L'inégalité $\|T(z+u)\|_2\le\|T\|\|z+u\|_2$ donne

$$f_i(z)\ge \frac{a}{\|T\|}.$$

Durant cette phase, $f_i(b_i)$ reste constant entre deux échanges d'indice $i$. L'unique addition susceptible de modifier $b_i$ lui ajoute un multiple de $b_{i-1}$, invisible dans $f_i$.

À chaque échange d'indice $i$, la nouvelle valeur de $f_i(b_i)$ est strictement inférieure à $(1-\varepsilon)$ fois l'ancienne. Une infinité de tels échanges la ferait tendre vers $0$, contrairement à la minoration uniforme.

**L'algorithme s'arrête. À l'indice $n$, l'invariant garantit que la base entière obtenue est réduite.**

### Q4.4

#### Solution

Posons $\rho=\tfrac12-\varepsilon$ et $d_i=f_i(b_i)$. Puisque $E_i=E_{i-1}+\mathbb R b_i$, on peut prendre l'infimum par étapes. La continuité et la minoration de Q4.1 assurent un minimum sur la droite considérée.

$$f_{i+1}(b_{i+1})=\min_{\alpha\in\mathbb R} f_i(b_{i+1}+\alpha b_i).$$

Soit $\alpha$ un point de minimum et $\mu$ un entier tel que $|\mu-\alpha|\le1/2$. La sous-additivité et la symétrie de $f_i$ donnent

$$f_i(b_{i+1}+\mu b_i)\le d_{i+1}+\tfrac12 d_i.$$

La propriété (i) d'une base réduite minore le membre gauche par $f_i(b_{i+1})$. La propriété (ii) minore cette dernière valeur par $(1-\varepsilon)d_i$. Il en résulte

$$\boxed{d_{i+1}\ge\rho d_i.}$$

Pour tout $x\in\mathbb Z^n\setminus\{0\}$, soit $k$ l'indice de sa dernière coordonnée non nulle. Le calcul de Q4.2 donne $f(x)\ge d_k$. Or $d_k\ge \rho^{k-1}d_1$ et $0<\rho<1$, donc $f(x)\ge \rho^{n-1}d_1$.

On minimise sur $x$ et on utilise $b_1$ comme candidat pour l'autre sens.

$$\boxed{\lambda_1(K)\le f(b_1).}$$

$$\boxed{f(b_1)\le \rho^{1-n}\lambda_1(K).}$$

Sans symétrie, considérons $\varepsilon=1/4$ et la base canonique $(e_1,e_2)$ de $\mathbb Z^2$. Prenons pour jauge

$$f(x,y)=h(x-y/10)+|y|/10,$$

où $h(s)=s$ pour $s\ge0$ et $h(s)=-9s$ pour $s<0$.

On a bien un corps convexe $K=\{f\le1\}$ par Q2.5, puisque $h(s)=\max(s,-9s)$ et que $f$ est strictement positive hors de $0$. La base est réduite et propre.

En effet, $f(m,1)=1-9m$ pour les entiers $m\le0$ et $f(m,1)=m$ pour les entiers $m\ge1$. Le minimum entier vaut $f(e_2)=1$. On a aussi $f(e_1)=1$.

Mais $f_2(e_2)=1/10$, alors que $\rho f(e_1)=1/4$. De plus $f(-e_2)=1/5$, d'où $\rho^{-1}\lambda_1(K)\le4/5$.

La comparaison de $d_2$ à $\rho d_1$ et la majoration de $f(b_1)$ échouent.

### Q4.5

#### Solution

Les $\mu_{i,j}$ sont des entiers scalaires. Le passage de $(b_i)$ à $(c_i)$ se fait par une matrice triangulaire supérieure entière à diagonale unité. Son inverse est entière, comme on le voit en résolvant successivement $b_i$ en fonction de $c_1,\ldots,c_i$.

Ainsi $(c_i)$ est une base de $\mathbb Z^n$ et $\operatorname{Vect}(c_1,\ldots,c_j)=E_j$ pour tout $j$. Les $f_i$ sont donc inchangées.

Pour un $i$ fixé, partons de $v=b_i$.

Pour $j=i-1,\ldots,1$, remplaçons $v$ par $v+\mu_{i,j}b_j$ en minimisant $f_j(v+\mu b_j)$ sur $\mu\in\mathbb Z$. Le minimum existe par la minoration de Q4.1.

Après le choix pour $j$, les ajouts suivants sont dans $E_{j-1}$ et conservent toutes les valeurs $f_j(v+\mu b_j)$. À la fin, on peut remplacer $b_j$ par $c_j$ dans ces arguments, car $c_j-b_j\in E_{j-1}$. On a donc construit **une base propre**.

Supposons $(b_i)$ réduite. Puisque $c_i-b_i\in E_{i-1}$, on a $f_i(c_i)=f_i(b_i)$. De plus $c_{i+1}$ diffère de $b_{i+1}+\mu_{i+1,i}b_i$ par un vecteur de $E_{i-1}$.

La propriété (i) pour $(b_i)$ donne $f_i(c_{i+1})\ge f_i(b_{i+1})$. Par (ii) pour $(b_i)$,

$$f_i(c_{i+1})\ge (1-\varepsilon)f_i(c_i).$$

La propriété de propreté fournit (i) pour les paires consécutives, donc **la nouvelle base est également réduite**.

### Q4.6

#### Solution

Supposons d'abord la base réduite propre et reprenons $\rho$ et $d_i$ de Q4.4. Pour $j<i$, soit $\alpha$ un point de minimum de $f_j(b_i+t b_j)$ sur $t\in\mathbb R$.

Ce minimum existe par la minoration de Q4.1 et vaut $f_{j+1}(b_i)$. Arrondissons $\alpha$ à un entier $\mu$ à distance au plus $1/2$. La propreté minore $f_j(b_i+\mu b_j)$ par $f_j(b_i)$.

Comme $f_j$ est sous-additive et symétrique, on obtient

$$f_j(b_i)\le f_{j+1}(b_i)+\tfrac12 d_j.$$

Par récurrence descendante à partir de $f_i(b_i)=d_i$,

$$\boxed{f_j(b_i)\le d_i+\tfrac12\sum_{k=j}^{i-1}d_k.}$$

Pour $k<i$, Q4.4 donne $d_k\le\rho^{k-i}d_i$. Comme $1/2\le 1-\rho$ et $(1-\rho)\rho^{k-i}=\rho^{k-i}-\rho^{k+1-i}$, la somme se télescope et

$$\boxed{f_1(b_i)\le \rho^{1-i}d_i.}$$

Pour $1\le k\le i$, on a $f_1(b_k)\le\rho^{1-k}d_k$ et $d_k\le\rho^{k-i}d_i$. Ainsi les $i$ premiers vecteurs de la base sont entiers, indépendants et de jauge au plus $\rho^{1-i}d_i$. Par Q3.1,

$$\boxed{\lambda_i(K)\le \rho^{1-i}d_i.}$$

Si la base est seulement réduite, la transformation de Q4.5 la rend propre et garde les fonctions $f_i$ ainsi que leurs valeurs $d_i$. La dernière inégalité s'applique donc à la base initiale.

Dans l'exemple asymétrique de Q4.4, les deux premières majorations de cette question imposeraient $f(e_2)\le3/5$ et $f(e_2)\le2/5$, alors que $f(e_2)=1$.

On a $d_2=1/10$ et $d_1=1$. Les deux bornes sur $f_1(e_2)$ donneraient respectivement $3/5$ et $2/5$.

En outre $f(x,y)\ge|x|$, par $h(s)\ge|s|$ et l'inégalité triangulaire sur $\mathbb R$. Deux vecteurs entiers indépendants ne peuvent tous deux avoir leur première coordonnée nulle.

Les candidats $e_1$ et $-e_2$ montrent alors que $\lambda_2(K)=1$, ce qui contredit la borne $\lambda_2(K)\le \rho^{-1}d_2$.

### Q4.7

#### Solution

On choisit les $x_j$ entiers comme en Q3.1. Dans la base du réseau, leurs coordonnées $x_{j,k}$ sont entières.

Si $x_{j,k}=0$ pour tout $j\le i$ et tout $k\ge i$, alors les $i$ premiers vecteurs appartiennent à $E_{i-1}$, ce qui contredit leur indépendance.

Prenons le plus grand $k\ge i$ pour lequel il existe $j\le i$ tel que $x_{j,k}\ne0$, et choisissons un tel $j$. Pour ce vecteur, $k$ est l'indice de sa dernière coordonnée non nulle. Comme en Q4.2, la symétrie et $|x_{j,k}|\ge1$ donnent

$$\lambda_j(K)\ge d_k.$$

Par Q4.4, $d_k\ge \rho^{k-i}d_i$. Comme $k\le n$ et $0<\rho<1$, on obtient

$$\boxed{\lambda_j(K)\ge \rho^{n-i}f_i(b_i).}$$

Enfin $j\le i$ donne $\boxed{\lambda_i(K)\ge\lambda_j(K)}$ par croissance des minima.

L'exemple asymétrique de Q4.4 contredit la borne pour $i=1$, car $\lambda_1(K)\le1/5$ et $\rho d_1=1/4$. L'hypothèse d'intégralité des $x_j$ est également nécessaire pour l'inégalité intermédiaire avec le $j$ sélectionné.

Ainsi pour $f(x,y)=|x|+M|y|$ avec $M>1$, la base canonique est réduite et les minima sont $1$ et $M$.

Avec les vecteurs réels $x_1=(0,1/M)$ et $x_2=(M,0)$, le choix à $i=2$ impose $j=1$ et $k=2$. La borne intermédiaire donnerait alors $1\ge M$.

## Bilan

Le lemme de Farkas caractérise les cônes engendrés et donne, dans le problème linéaire réalisable des deux côtés, l’égalité et l’atteinte des valeurs optimales. Pour un corps convexe symétrique, le volume contrôle l’existence de points du réseau et donne les bornes suivantes sur le déterminant critique.

$$2^{-n}\operatorname{Vol}(K)\le\Delta(K)$$

$$\Delta(K)\le\operatorname{Vol}(K)$$

Pour une base réduite, posons $\rho=1/2-\varepsilon$. Les jauges projetées donnent, pour chaque $i$, les deux bornes

$$\rho^{n-i} f_i(b_i)\le\lambda_i(K)$$

$$\lambda_i(K)\le\rho^{1-i} f_i(b_i).$$

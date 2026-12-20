# X-ENS PC — Maths 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/be076d896385de4c49e4037dea0cd007393f3d0c#diff-82ced8921162c8f35d1b723e729153aac9af067ec60263efe3792e6823760b04) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/05239f95b402b3096bbce2173b08af7b60f4a56b#diff-82ced8921162c8f35d1b723e729153aac9af067ec60263efe3792e6823760b04) |

## Présentation du sujet

L’épreuve du 14 avril 2025 dure quatre heures, sans calculatrice. Ses 27 questions étudient les **perturbations de rang un**. Les deux premières parties caractérisent les matrices de rang un, puis calculent le déterminant et l’inverse de $A+\mathbf{u}\mathbf{v}^{\mathsf T}$. La troisième étudie le déplacement des valeurs propres lorsque $A$ est symétrique et que $\mathbf{v}=\mathbf{u}$ est unitaire.

La quatrième partie calcule l’espérance d’un polynôme caractéristique. La cinquième utilise une comparaison de traces pour localiser une valeur propre. On identifie les vecteurs de $\mathbb R^n$ à des colonnes et l’on utilise le produit scalaire usuel.

## Première partie

### Q1

#### Solution

Les deux facteurs ont pour tailles respectives $n\times 1$ et $1\times n$. Le produit $M$ est donc carré de taille $n\times n$. Pour toute colonne $\mathbf{z}$,

$$M\mathbf{z}=\langle \mathbf{v},\mathbf{z}\rangle \mathbf{u}.$$

L’image est incluse dans la droite engendrée par $\mathbf{u}$. Elle contient $M\mathbf{v}=\|\mathbf{v}\|^2\mathbf{u}$, non nul puisque les deux vecteurs sont non nuls. Ainsi **$M$ est de rang un**.

### Q2

#### Solution

Soit $\mathbf{e}$ la colonne dont les $n$ coefficients valent $1$. Comme $J=\mathbf{e}\mathbf{e}^{\mathsf T}$ et $\mathbf{e}\ne 0$, Q1 donne

$$\boxed{\operatorname{rg}(J)=1}.$$

### Q3

#### Solution

Choisissons une colonne non nulle $\mathbf{u}$ de $K$. Elle engendre l’espace des colonnes, de dimension un. Pour tout $j$, la colonne d’indice $j$ s’écrit donc $v_j\mathbf{u}$. La colonne $\mathbf{v}$ de coordonnées $v_j$ est non nulle, car le coefficient correspondant à la colonne choisie vaut $1$. Par identification des colonnes,

$$\boxed{K=\mathbf{u}\mathbf{v}^{\mathsf T}}.$$

### Q4

#### Solution

Si les deux produits sont égaux, leurs images sont égales. D’après Q1, $\mathbf{u}$ et $\mathbf{x}$ engendrent donc la même droite. Il existe $\lambda\ne 0$ tel que $\mathbf{u}=\lambda \mathbf{x}$. Il vient

$$\mathbf{x}(\lambda \mathbf{v}-\mathbf{y})^{\mathsf T}=0.$$

Une coordonnée de $\mathbf{x}$ étant non nulle, la ligne correspondante impose $\lambda \mathbf{v}=\mathbf{y}$.

Réciproquement, les deux relations

$$
\begin{aligned}
\mathbf{u}&=\lambda \mathbf{x},\\
\mathbf{v}&=\frac{1}{\lambda}\mathbf{y}
\end{aligned}
$$

entraînent $\mathbf{u}\mathbf{v}^{\mathsf T}=\mathbf{x}\mathbf{y}^{\mathsf T}$ par simplification des facteurs scalaires. **L’équivalence est établie.**

### Q5

#### Solution

**(a)** Le coefficient diagonal d’indice $i$ de $K$ est $u_i v_i$. La somme des coefficients diagonaux donne

$$\boxed{\operatorname{Tr}(K)=\langle \mathbf{v},\mathbf{u}\rangle}.$$

**(b)** Dans $K^2=\mathbf{u}(\mathbf{v}^{\mathsf T}\mathbf{u})\mathbf{v}^{\mathsf T}$, le facteur central est le scalaire de la question précédente. Ainsi

$$\boxed{K^2=\operatorname{Tr}(K)K}.$$

**(c)** Posons $t=\operatorname{Tr}(K)$. Si $t\ne 0$, le polynôme annulateur $X(X-t)$ est scindé à racines simples sur $\mathbb R$. Ainsi $K$ est diagonalisable.

Si $t=0$, alors $K^2=0$. Une matrice diagonale de carré nul est nulle. Si $K$ était diagonalisable, elle serait donc nulle, en contradiction avec son rang. Ainsi **$K$ est diagonalisable si et seulement si sa trace est non nulle**.

### Q6

#### Solution

Si $P$ est un projecteur orthogonal de rang un, choisissons un vecteur unitaire $\mathbf{y}$ de son image. Pour tout $\mathbf{z}$, la projection orthogonale sur cette droite est donnée par

$$P\mathbf{z}=\langle \mathbf{y},\mathbf{z}\rangle \mathbf{y}.$$

On en déduit $P=\mathbf{y}\mathbf{y}^{\mathsf T}$.

Réciproquement, supposons $\mathbf{y}$ unitaire. La matrice $\mathbf{y}\mathbf{y}^{\mathsf T}$ fixe $\mathbf{y}$ et annule tout vecteur orthogonal à $\mathbf{y}$. Comme la droite et son orthogonal sont supplémentaires, **c’est le projecteur orthogonal de rang un sur $\operatorname{Vect}(\mathbf{y})$**.

## Deuxième partie

On suppose $A\in GL_n(\mathbb R)$. Les vecteurs $\mathbf{u}$ et $\mathbf{v}$ sont quelconques.

### Q7

#### Solution

Notons $L,D,R$ les trois facteurs de gauche à droite. Le produit des deux derniers vaut

$$
DR=\begin{pmatrix}
I_n & \mathbf{u}\\
-\mathbf{v}^{\mathsf T} & 1
\end{pmatrix},
$$

car les deux termes en $\mathbf{u}\mathbf{v}^{\mathsf T}$ s’annulent. En multipliant à gauche par $L$, on obtient

$$
\boxed{LDR=\begin{pmatrix}
I_n & \mathbf{u}\\
0 & 1+\langle \mathbf{v},\mathbf{u}\rangle
\end{pmatrix}}.
$$

### Q8

#### Solution

Les matrices $L$ et $R$ sont triangulaires de diagonale unité. Par multiplicativité, $\det(LDR)=\det D$. Les matrices $D$ et $LDR$ étant triangulaires supérieures par blocs, le produit des déterminants de leurs blocs diagonaux donne

$$\boxed{\det(I_n+\mathbf{u}\mathbf{v}^{\mathsf T})=1+\langle \mathbf{v},\mathbf{u}\rangle}.$$

### Q9

#### Solution

On factorise à gauche par $A$,

$$A+\mathbf{u}\mathbf{v}^{\mathsf T}=A\bigl(I_n+(A^{-1}\mathbf{u})\mathbf{v}^{\mathsf T}\bigr).$$

Par multiplicativité du déterminant et par Q8 appliquée au couple $(A^{-1}\mathbf{u},\mathbf{v})$,

$$\boxed{\det(A+\mathbf{u}\mathbf{v}^{\mathsf T})=\det(A)\bigl(1+\langle \mathbf{v},A^{-1}\mathbf{u}\rangle\bigr)}.$$

### Q10

#### Solution

Puisque $\det A\ne 0$, le produit de Q9 est non nul exactement lorsque son second facteur est non nul. **La matrice $A+\mathbf{u}\mathbf{v}^{\mathsf T}$ est donc inversible si et seulement si**

$$\boxed{\langle \mathbf{v},A^{-1}\mathbf{u}\rangle\ne -1}.$$

### Q11

#### Solution

Posons $M=A+\mathbf{u}\mathbf{v}^{\mathsf T}$ et $d=1+\langle \mathbf{v},A^{-1}\mathbf{u}\rangle$. L’hypothèse et Q10 assurent que $d\ne 0$. On calcule

$$
\begin{aligned}
MA^{-1}&=I_n+\mathbf{u}\mathbf{v}^{\mathsf T}A^{-1},\\
MA^{-1}\mathbf{u}&=d\mathbf{u}.
\end{aligned}
$$

En retranchant à la première égalité la seconde multipliée à droite par $\mathbf{v}^{\mathsf T}A^{-1}/d$, on trouve

$$M\left(A^{-1}-\frac{A^{-1}\mathbf{u}\mathbf{v}^{\mathsf T}A^{-1}}{d}\right)=I_n.$$

Comme $M$ est inversible,

$$\boxed{(A+\mathbf{u}\mathbf{v}^{\mathsf T})^{-1}=A^{-1}-\frac{A^{-1}\mathbf{u}\mathbf{v}^{\mathsf T}A^{-1}}{1+\langle \mathbf{v},A^{-1}\mathbf{u}\rangle}}.$$

### Q12

#### Solution

**Non.** Soit $\mathbf{e}_1$ le premier vecteur de la base canonique. Prenons $C=I_n-\mathbf{e}_1\mathbf{e}_1^{\mathsf T}$. Choisissons $\mathbf{u}$ et $\mathbf{v}$ tous deux égaux à $\mathbf{e}_1$. La matrice $C$ annule $\mathbf{e}_1$, donc son déterminant est nul. Après addition on retrouve $I_n$, d’où

$$\boxed{\det(C+\mathbf{u}\mathbf{v}^{\mathsf T})=1}.$$

## Troisième partie

On suppose désormais $A$ symétrique réelle et $\mathbf{u}$ unitaire. On pose $B=A+\mathbf{u}\mathbf{u}^{\mathsf T}$.

### Q13

#### Solution

La transposée de $\mathbf{u}\mathbf{u}^{\mathsf T}$ est elle-même. Par linéarité de la transposition et symétrie de $A$, on a $B^{\mathsf T}=B$. Ainsi **$B$ appartient à $S_n(\mathbb R)$**.

### Q14

#### Solution

Pour chaque indice $j$, l’orthonormalité donne

$$\left(\sum_{k=1}^n \mathbf{v}_k\mathbf{v}_k^{\mathsf T}\right)\mathbf{v}_j=\mathbf{v}_j,$$

car seul le terme d’indice $j$ subsiste. Les deux applications coïncidant sur une base,

$$\boxed{I_n=\sum_{k=1}^n \mathbf{v}_k\mathbf{v}_k^{\mathsf T}}.$$

### Q15

#### Solution

**(a)** Soit $(\mathbf{w}_1,\ldots,\mathbf{w}_n)$ une base orthonormée de vecteurs propres de $A$, associée aux valeurs propres $\lambda_k$ rangées par ordre croissant au sens large. Multiplions l’identité de Q14 à gauche par $A$. Puisque $A\mathbf{w}_k=\lambda_k\mathbf{w}_k$, on obtient

$$\boxed{A=\sum_{k=1}^n\lambda_k\mathbf{w}_k\mathbf{w}_k^{\mathsf T}}.$$

**(b)** Pour $x$ hors du spectre de $A$, la matrice $xI_n-A$ est inversible. Sur $\mathbf{w}_k$, elle agit par multiplication par $x-\lambda_k$, donc son inverse agit par multiplication par $(x-\lambda_k)^{-1}$. Le même calcul donne

$$\boxed{(xI_n-A)^{-1}=\sum_{k=1}^n\frac{\mathbf{w}_k\mathbf{w}_k^{\mathsf T}}{x-\lambda_k}}.$$

### Q16

#### Solution

**(a)** Comme $A$ est diagonalisable, $E=\ker(A-\lambda I_n)$ est de dimension $m$. La forme linéaire sur $E$ qui à $\mathbf{z}$ associe $\langle \mathbf{u},\mathbf{z}\rangle$ est de rang au plus un. Son noyau est $E\cap\{\mathbf{u}\}^{\perp}$. Le théorème du rang entraîne

$$\boxed{\dim\bigl(E\cap\{\mathbf{u}\}^{\perp}\bigr)\ge m-1}.$$

**(b)** Pour $\mathbf{z}$ dans cette intersection, le terme $\mathbf{u}\mathbf{u}^{\mathsf T}\mathbf{z}$ est nul. Il vient $B\mathbf{z}=\lambda \mathbf{z}$. Le sous-espace propre correspondant de $B$ est donc de dimension au moins $m-1$, qui est strictement positif. Par le théorème spectral, **$\lambda$ est valeur propre de $B$ de multiplicité au moins $m-1$**.

### Q17

#### Solution

Soit $x$ hors du spectre de $A$. On applique Q9 à $xI_n-A$ avec les vecteurs $-\mathbf{u}$ et $\mathbf{u}$. Par définition de $\chi_B$,

$$\chi_B(x)=\chi_A(x)\bigl(1-\mathbf{u}^{\mathsf T}(xI_n-A)^{-1}\mathbf{u}\bigr).$$

Dans le développement de Q15(b), chaque matrice $\mathbf{w}_k\mathbf{w}_k^{\mathsf T}$ vérifie

$$\mathbf{u}^{\mathsf T}\mathbf{w}_k\mathbf{w}_k^{\mathsf T}\mathbf{u}=\langle \mathbf{w}_k,\mathbf{u}\rangle^2.$$

Par conséquent,

$$\boxed{\chi_B(x)=\chi_A(x)\left(1-\sum_{k=1}^n\frac{\langle \mathbf{w}_k,\mathbf{u}\rangle^2}{x-\lambda_k}\right)}.$$

### Q18

#### Solution

**(a)** Ici $J$ désigne l’ensemble des indices $k$ pour lesquels $\langle \mathbf{w}_k,\mathbf{u}\rangle$ est non nul. Par orthonormalité de la base propre, et comme $\mathbf{u}$ est unitaire,

$$\sum_{k=1}^n\langle \mathbf{w}_k,\mathbf{u}\rangle^2=1.$$

Un des produits scalaires au moins est non nul, donc **$J\ne\varnothing$**.

**(b)** Pour $\ell\notin J$, on a $\mathbf{u}^{\mathsf T}\mathbf{w}_\ell=0$, donc $B\mathbf{w}_\ell=\lambda_\ell \mathbf{w}_\ell$. Le vecteur étant non nul, **$\lambda_\ell$ est valeur propre de $B$**.

**(c)** Si $J=\{j\}$, le développement de $\mathbf{u}$ dans la base propre et sa norme imposent $\mathbf{u}=\pm \mathbf{w}_j$. La perturbation fixe alors $\mathbf{w}_j$ et annule les autres vecteurs de la base. Ainsi $B\mathbf{w}_j=(\lambda_j+1)\mathbf{w}_j$. D’après (b), la liste des valeurs propres de $B$, avec multiplicités et sans réordonnement, est

$$\boxed{(\lambda_1,\ldots,\lambda_{j-1},\lambda_j+1,\lambda_{j+1},\ldots,\lambda_n)}.$$

### Q19

#### Solution

**(a)** Les valeurs propres de $A$ sont distinctes et tous les coefficients $a_k=\langle \mathbf{w}_k,\mathbf{u}\rangle^2$ sont strictement positifs. La fonction définie par

$$f(x)=\sum_{k=1}^n\frac{a_k}{x-\lambda_k}$$

est une somme finie de fractions rationnelles, donc de classe $\mathcal C^\infty$ hors des $\lambda_k$. On a

$$\boxed{f'(x)=-\sum_{k=1}^n\frac{a_k}{(x-\lambda_k)^2}}.$$

La dérivée est strictement négative sur ce domaine.

**(b)** Au voisinage de $\lambda_\ell$, seul le terme d’indice $\ell$ est non borné. Son numérateur étant positif,

$$
\begin{aligned}
\lim_{x\to\lambda_\ell^+}f(x)&=+\infty,\\
\lim_{x\to\lambda_\ell^-}f(x)&=-\infty.
\end{aligned}
$$

De plus, chaque terme tend vers zéro en $+\infty$, donc $f$ aussi. Sur chaque intervalle $]\lambda_\ell,\lambda_{\ell+1}[$ et sur $]\lambda_n,+\infty[$, la fonction est continue, strictement décroissante et ses limites encadrent strictement $1$. Il existe donc **une unique solution de $f(x)=1$ dans chacun de ces intervalles**.

**(c)** Ces $n$ solutions distinctes, toutes hors du spectre de $A$, sont racines de $\chi_B$ d’après Q17. Ce polynôme de degré $n$ n’en a pas d’autres et elles sont simples. Ce sont donc les valeurs propres $\mu_1,\ldots,\mu_n$ de $B$ rangées dans l’ordre croissant. Pour tout indice $k$ de $1$ à $n$, leur localisation donne

$$\boxed{\lambda_k<\mu_k}.$$

Pour $k$ de $1$ à $n-1$, on a de plus

$$\boxed{\mu_k<\lambda_{k+1}}.$$

C’est **l’entrelacement strict** demandé.

## Quatrième partie

La matrice $A$ est symétrique réelle. La variable aléatoire $\mathbf{U}$ est uniforme sur une base orthonormée $(\mathbf{u}_1,\ldots,\mathbf{u}_n)$ et $B=A+\mathbf{U}\mathbf{U}^{\mathsf T}$.

### Q20

#### Solution

Pour tout $\mathbf{w}\in\mathbb R^n$, la loi uniforme donne

$$\mathbb E\bigl[\langle \mathbf{U},\mathbf{w}\rangle^2\bigr]=\frac1n\sum_{i=1}^n\langle \mathbf{u}_i,\mathbf{w}\rangle^2.$$

La somme est le carré de la norme dans cette base orthonormée. Ainsi

$$\boxed{\mathbb E\bigl[\langle \mathbf{U},\mathbf{w}\rangle^2\bigr]=\frac{\|\mathbf{w}\|^2}{n}}.$$

### Q21

#### Solution

Pour tout réel $x$, la variable $\chi_B(x)$ prend au plus $n$ valeurs réelles et admet donc une espérance finie. Si $x$ est hors du spectre de $A$, Q17 s’applique à chaque valeur de $\mathbf{U}$. Les vecteurs propres $\mathbf{w}_k$ d’une base orthonormée de diagonalisation étant unitaires, Q20 et la linéarité donnent

$$\mathbb E[\chi_B(x)]=\chi_A(x)\left(1-\frac1n\sum_{k=1}^n\frac{1}{x-\lambda_k}\right).$$

En dérivant le produit $\chi_A(x)=\prod_{k=1}^n(x-\lambda_k)$ puis en mettant $\chi_A(x)$ en facteur, on a

$$\chi_A'(x)=\chi_A(x)\sum_{k=1}^n\frac{1}{x-\lambda_k}.$$

Il en résulte

$$\boxed{\mathbb E[\chi_B(x)]=\chi_A(x)-\frac1n\chi_A'(x)}.$$

### Q22

#### Solution

Pour tout réel $x$, la loi de $\mathbf{U}$ donne

$$\mathbb E[\chi_B(x)]=\frac1n\sum_{i=1}^n\chi_{A+\mathbf{u}_i\mathbf{u}_i^{\mathsf T}}(x).$$

Cette moyenne est polynomiale en $x$. L’identité de Q21 entre deux polynômes, vraie en dehors d’un ensemble fini, est donc vraie partout. Comme $\chi_A(\lambda_k)=0$, on obtient pour chaque $k$

$$\boxed{\mathbb E[\chi_B(\lambda_k)]=-\frac1n\chi_A'(\lambda_k)}.$$

### Q23

#### Solution

Les polynômes de la moyenne de Q22 sont tous unitaires de degré $n$. Leur moyenne est donc elle-même unitaire de degré $n$. Elle a au plus $n$ racines réelles, d’où **l’existence d’un réel $x$ tel que $\mathbb E[\chi_B(x)]\ne 0$**.

## Cinquième partie

On revient à $B=A+\mathbf{u}\mathbf{u}^{\mathsf T}$ avec $A$ symétrique réelle et $\mathbf{u}$ unitaire. Les $m$ premières valeurs propres de $A$ sont nulles et les suivantes strictement positives. On choisit $\varepsilon\in\,]0,\lambda_{m+1}[$. On note $\mu_1,\ldots,\mu_n$ les valeurs propres de $B$ dans l’ordre croissant au sens large.

### Q24

#### Solution

Aucune valeur propre de $A$ n’appartient à l’intervalle ouvert considéré. Ainsi $\varepsilon$ n’est pas valeur propre de $A$, donc **$A-\varepsilon I_n$ est inversible**.

### Q25

#### Solution

Posons $R=(A-\varepsilon I_n)^{-1}$ et définissons

$$d=1+\langle \mathbf{u},R\mathbf{u}\rangle.$$

Par hypothèse, ce nombre est strictement négatif, donc non nul. En appliquant Q10 à $A-\varepsilon I_n$ avec les deux vecteurs égaux à $\mathbf{u}$, on conclut que **$B-\varepsilon I_n$ est inversible**.

### Q26

#### Solution

Par Q11,

$$(B-\varepsilon I_n)^{-1}=R-\frac{R\mathbf{u}\mathbf{u}^{\mathsf T}R}{d}.$$

La matrice $R$ est symétrique comme inverse d’une matrice symétrique. Le numérateur de la fraction s’écrit donc $(R\mathbf{u})(R\mathbf{u})^{\mathsf T}$. Par Q5(a) et linéarité,

$$\operatorname{Tr}\bigl((B-\varepsilon I_n)^{-1}\bigr)-\operatorname{Tr}(R)=-\frac{\|R\mathbf{u}\|^2}{d}.$$

Comme $R$ est inversible et $\mathbf{u}$ non nul, le carré de norme est strictement positif. Puisque $d<0$, il vient

$$\boxed{\operatorname{Tr}\bigl((B-\varepsilon I_n)^{-1}\bigr)>\operatorname{Tr}\bigl((A-\varepsilon I_n)^{-1}\bigr)}.$$

### Q27

#### Solution

D’après Q25, $\mu_m\ne\varepsilon$. Supposons $\mu_m<\varepsilon$. Pour $k\le m$, on a $\lambda_k=0$ et $\mu_k\le\mu_m$. Les deux valeurs propres sont donc strictement inférieures à $\varepsilon$.

Pour $k>m$, on a $\lambda_k\ge\lambda_{m+1}$ et $\lambda_{m+1}>\varepsilon$. Or l’entrelacement admis donne $\lambda_k\le\mu_k$ pour tout $k$. Les deux valeurs sont donc cette fois supérieures à $\varepsilon$.

La fonction $t\mapsto 1/(t-\varepsilon)$ est décroissante sur chacun des deux intervalles séparés par $\varepsilon$. Pour tout $k$, on en déduit

$$\frac{1}{\mu_k-\varepsilon}\le\frac{1}{\lambda_k-\varepsilon}.$$

On diagonalise orthogonalement $A$ et $B$ chacune dans une base propre. Ces fractions sont alors les valeurs propres respectives de $(B-\varepsilon I_n)^{-1}$ et de $(A-\varepsilon I_n)^{-1}$. En sommant, on obtient

$$\operatorname{Tr}\bigl((B-\varepsilon I_n)^{-1}\bigr)\le\operatorname{Tr}\bigl((A-\varepsilon I_n)^{-1}\bigr),$$

ce qui contredit Q26. Par conséquent,

$$\boxed{\mu_m>\varepsilon}.$$

## Bilan

L’écriture $\mathbf{u}\mathbf{v}^{\mathsf T}$ ramène l’inversibilité d’une matrice perturbée à la non-annulation d’un scalaire. Dans le cas symétrique, la même formule détermine le polynôme caractéristique et conduit à l’entrelacement strict sous les hypothèses de Q19.

Le choix uniforme d’un vecteur d’une base orthonormée fait apparaître la dérivée de $\chi_A$ dans le polynôme moyen. Enfin, sous l’hypothèse de Q25, la comparaison des traces prouve que la $m$-ième valeur propre de $B$ franchit le seuil $\varepsilon$.

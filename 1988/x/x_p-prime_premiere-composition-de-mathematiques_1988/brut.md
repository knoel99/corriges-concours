# X P prime — Première composition de mathématiques 1988 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1d907f8c02010bca350aba77a66e2bca69db67e3#diff-4f6d4c6434fc886a1bf48cc33b529e1244629e1d1d434113bb126866f4ee006c) |

## Présentation du sujet

Cette épreuve de quatre heures étudie les endomorphismes de l’espace $\mathcal M_n(\mathbb C)$, pour $n\geq 2$, qui conservent le rang, le déterminant ou le spectre. La partie I traite l’exemple $\Gamma(X)=\operatorname{tr}(X)I-X$. La partie II classe les applications qui conservent le rang à partir des matrices de rang un et deux. La partie III en déduit les formes des applications qui conservent le déterminant ou le spectre.

On note $E=\mathbb C^n$, $I$ la matrice identité, $X^{\mathsf T}$ la transposée sans conjugaison et $\operatorname{sp}(X)$ le spectre compté avec les multiplicités algébriques. Si $(e_i)$ est la base canonique de $E$, on pose $E_{ij}=e_i e_j^{\mathsf T}$.

## Partie I

### Q1
#### Solution

Pour $X\in\mathcal M_n(\mathbb C)$, la matrice $X-\frac{\operatorname{tr}(X)}{n}I$ est de trace nulle. Comme $\operatorname{tr}(I)=n\ne 0$, on obtient la somme directe

$$\mathcal M_n(\mathbb C)=\ker\operatorname{tr}\oplus\mathbb C I.$$

La restriction de $\Gamma$ au premier sous-espace est l’opposé de l’identité. Sur le second, $\Gamma(I)=(n-1)I$. Ces deux valeurs propres sont distinctes et les sous-espaces occupent toute la dimension. Les sous-espaces propres et les multiplicités algébriques sont donc donnés par

$$\boxed{E_{-1}(\Gamma)=\ker\operatorname{tr}}.$$

$$\boxed{m_{-1}=n^2-1}.$$

$$\boxed{E_{n-1}(\Gamma)=\mathbb C I}.$$

$$\boxed{m_{n-1}=1}.$$

### Q2
#### Solution

La somme des sous-espaces propres étant directe et égale à l’espace entier, **$\Gamma$ est diagonalisable**. Le polynôme suivant s’annule sur ses deux valeurs propres, donc annule $\Gamma$.

$$\boxed{P(t)=(t+1)(t-(n-1))}.$$

Les deux valeurs propres sont non nulles. L’inverse agit par multiplication par $-1$ sur les matrices de trace nulle et par $1/(n-1)$ sur les matrices scalaires. En appliquant ces deux facteurs à la décomposition de I.1, on trouve

$$\boxed{\Gamma^{-1}(X)=-X+\frac{\operatorname{tr}(X)}{n-1}I}.$$

### Q3
#### Solution

Pour $n\geq 3$, prenons d’abord $E_{12}$, de rang un et de trace nulle. Son image est $-E_{12}$ et **le rang reste égal à un**.

La matrice $E_{11}$ est de rang un et de trace un. Son image $I-E_{11}$ est diagonale, avec un zéro et $n-1$ coefficients égaux à un. **Le rang passe de $1$ à $n-1$.**

Enfin, pour obtenir une baisse, on prend $X=\Gamma^{-1}(E_{11})$, soit

$$X=\frac{1}{n-1}I-E_{11}.$$

Ses coefficients diagonaux sont $-(n-2)/(n-1)$ en première position et $1/(n-1)$ ailleurs. Elle est inversible et son image $E_{11}$ est de rang un. **Le rang passe de $n$ à $1$.**

### Q4
#### Solution

Soit $X=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. Posons

$$J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$

Un calcul donne $JX^{\mathsf T}J^{-1}=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$, qui est aussi $\operatorname{tr}(X)I-X$. Ainsi,

$$\boxed{\Gamma(X)=JX^{\mathsf T}J^{-1}}.$$

Les matrices $A=J$ et $B=J^{-1}$ ont chacune pour déterminant $1$. La transposition conserve le rang et le déterminant. La conjugaison par $J$ les conserve également. Enfin, le polynôme caractéristique est invariant par ces deux opérations, puisque $\lambda I-X^{\mathsf T}$ est la transposée de $\lambda I-X$. Il s’ensuit

$$\boxed{\operatorname{rg}\Gamma(X)=\operatorname{rg}X}.$$

$$\boxed{\det\Gamma(X)=\det X}.$$

$$\boxed{\operatorname{sp}(\Gamma(X))=\operatorname{sp}(X)}.$$

## Partie II

### Q1.a
#### Solution

Si $x$ et $y$ sont non nuls, l’application $v\mapsto x(y^{\mathsf T}v)$ a pour image la droite $\mathbb Cx$, car la forme linéaire $y^{\mathsf T}$ prend toutes les valeurs complexes.

Réciproquement, si $X$ est de rang un, choisissons un vecteur non nul $x$ de son image. Chaque colonne de $X$ est un multiple de $x$. En rangeant les coefficients de ces multiples dans une ligne $y^{\mathsf T}$, on obtient

$$\boxed{X=xy^{\mathsf T}}.$$

La ligne est non nulle puisque $X\ne 0$.

### Q1.b
#### Solution

Supposons les couples $(x,z)$ et $(y,w)$ libres. L’application $v\mapsto (y^{\mathsf T}v,w^{\mathsf T}v)$ est surjective sur $\mathbb C^2$, puisque ses formes coordonnées sont indépendantes. L’application $(a,b)\mapsto ax+bz$ est injective et son image est $\operatorname{Vect}(x,z)$. Leur composée est $xy^{\mathsf T}+zw^{\mathsf T}$, donc cette matrice a le rang deux.

Réciproquement, soit $X$ de rang deux. Dans une base $(x,z)$ de son image, les coordonnées de $Xv$ sont deux formes linéaires $y^{\mathsf T}v$ et $w^{\mathsf T}v$. Leur application à valeurs dans $\mathbb C^2$ est surjective, car $X$ atteint toute son image. Les formes sont indépendantes, donc $(y,w)$ est libre et l’on a **la décomposition $X=xy^{\mathsf T}+zw^{\mathsf T}$ avec les deux couples libres**.

### Q2.a
#### Solution

La matrice $xy^{\mathsf T}$ est de rang un et $\Phi$ conserve le rang. D’après II.1.a, il existe donc des vecteurs non nuls $p,q$ tels que $\Phi(xy^{\mathsf T})=pq^{\mathsf T}$.

Si $p'q'^{\mathsf T}=pq^{\mathsf T}$, l’égalité des images donne $p'=\lambda p$ pour un $\lambda\in\mathbb C^*$. En simplifiant par le facteur colonne non nul, on obtient $q'=\lambda^{-1}q$. Chaque choix de $\lambda\ne 0$ convient. **Le couple est déterminé à un changement d’échelle réciproque près.**

### Q2.b
#### Solution

Par linéarité,

$$\Phi((x_1+x_2)y_0^{\mathsf T})=p_1q_1^{\mathsf T}+p_2q_2^{\mathsf T}.$$

Le premier membre est de rang au plus un. Comme $(p_1,p_2)$ est libre, II.1.b impose que $q_1$ et $q_2$ soient colinéaires. Ils sont non nuls. Posons $q_0=q_1$.

Pour $x\ne 0$, écrivons $\Phi(xy_0^{\mathsf T})=pq^{\mathsf T}$. Le vecteur $p$ est indépendant d’au moins l’un des $p_i$, sinon les deux $p_i$ appartiendraient à la droite $\mathbb Cp$. Pour cet indice $i$, la matrice $pq^{\mathsf T}+p_iq_i^{\mathsf T}$ est l’image de $(x+x_i)y_0^{\mathsf T}$, de rang au plus un. II.1.b impose $q\in\mathbb Cq_i$, donc $q\in\mathbb Cq_0$. En absorbant le scalaire dans $p$, on obtient **un facteur ligne commun $q_0^{\mathsf T}$**. Pour $x=0$, on prend le facteur colonne nul.

### Q2.c
#### Solution

Choisissons $v\in E$ tel que $q_0^{\mathsf T}v=1$. Le facteur colonne de II.2.b est alors $Ax$, où $A$ est la matrice de l’application linéaire

$$x\longmapsto\Phi(xy_0^{\mathsf T})v.$$

Si $Ax=0$, la matrice $\Phi(xy_0^{\mathsf T})$ est nulle. La conservation du rang donne $xy_0^{\mathsf T}=0$, puis $x=0$ puisque $y_0\ne 0$. Ainsi $A$ est inversible et

$$\boxed{\Phi(xy_0^{\mathsf T})=Axq_0^{\mathsf T}}.$$

### Q3
#### Solution

Fixons un $x_0\ne 0$ et un facteur colonne $p_0$ de $\Phi(x_0y_0^{\mathsf T})$. Par l’hypothèse appliquée au couple $(x_0,x)$, tout facteur colonne d’une image $\Phi(xy_0^{\mathsf T})$ non nulle est colinéaire à $p_0$. En reportant le coefficient dans le facteur ligne, on écrit chaque image sous la forme $p_0q^{\mathsf T}$, avec $q=0$ pour $x=0$.

Choisissons une ligne $\ell$ telle que $\ell p_0=1$. La ligne $q^{\mathsf T}=\ell\Phi(xy_0^{\mathsf T})$ dépend linéairement de $x^{\mathsf T}$. Toute application linéaire sur les lignes est une multiplication à droite par une matrice $B$, donc $q^{\mathsf T}=x^{\mathsf T}B$. Si cette ligne s’annule, la conservation du rang donne $x=0$. Il s’ensuit que $B^{\mathsf T}$, puis $B$, est inversible. Ainsi

$$\boxed{\Phi(xy_0^{\mathsf T})=p_0x^{\mathsf T}B}.$$

### Q4.a
#### Solution

Sous l’hypothèse H, $p_0$ et $q_0$ sont non nuls par conservation du rang. Si $y'_0=\lambda y_0$, alors $\lambda\ne 0$ et, pour tout $x$,

$$\lambda Axq_0^{\mathsf T}=p_0x^{\mathsf T}B.$$

En évaluant les deux membres sur un $v$ tel que $q_0^{\mathsf T}v=1$, on verrait que tout $Ax$ appartient à la droite $\mathbb Cp_0$. Cela contredit la surjectivité de $A$ puisque $n\geq 2$. **Les vecteurs $y_0$ et $y'_0$ sont linéairement indépendants.**

### Q4.b
#### Solution

Prenons $x=A^{-1}p_0$ et $x'$ indépendant de $x$, ce qui est possible puisque $p_0\ne 0$ et $n\geq 2$. Par II.1.b et II.4.a, la matrice $xy_0^{\mathsf T}+x'(y'_0)^{\mathsf T}$ est de rang deux. Or

$$\Phi(xy_0^{\mathsf T}+x'(y'_0)^{\mathsf T})=p_0(q_0^{\mathsf T}+x'^{\mathsf T}B).$$

Son rang est au plus un, ce qui contredit la conservation du rang. **L’hypothèse H est impossible.**

### Q5.a
#### Solution

Si $y=\lambda y_0$ avec $\lambda\in\mathbb C$, la linéarité donne, y compris pour $\lambda=0$,

$$\boxed{\Phi(xy^{\mathsf T})=\lambda Axq_0^{\mathsf T}}.$$

### Q5.b
#### Solution

Pour $y$ indépendant de $y_0$, deux cas seulement. Ou bien il existe $x_1,x_2$ non nuls dont les facteurs colonnes $p_1,p_2$ sont libres (II.2.b : un facteur ligne $q$ fixe) ; ou bien $p_1,p_2$ sont liés quels que soient $x_1,x_2$ (II.3 : un facteur colonne $p$ fixe). Le second cas est exclu par II.4, car $y_0$ réalise déjà le premier (II.2.c). Le premier cas donne donc, comme en II.2.c, une matrice inversible $A_y$ et un vecteur $q\ne 0$ tels que

$$\boxed{\Phi(xy^{\mathsf T})=A_yxq^{\mathsf T}}.$$

Si $q$ était colinéaire à $q_0$, pour $x,z$ indépendants l’image de $xy_0^{\mathsf T}+zy^{\mathsf T}$ aurait un facteur ligne commun et serait de rang au plus un. Les deux couples de facteurs de la matrice de départ sont libres, donc II.1.b lui donne le rang deux. Ainsi **$q$ et $q_0$ sont indépendants**.

Si $(A'_y,q')$ est un autre choix, la factorisation pour un $x\ne 0$ donne $q'=cq$ avec $c\ne 0$, d’après II.2.a. En évaluant les factorisations sur un vecteur $v$ tel que $q^{\mathsf T}v=1$, on obtient $A'_y=c^{-1}A_y$. Réciproquement, ce changement laisse toutes les images inchangées. **Le choix de $A_y$ est unique à un facteur scalaire non nul près.**

### Q5.c
#### Solution

Pour $y$ indépendant de $y_0$ et pour tout $x\ne 0$, la matrice $x(y_0+y)^{\mathsf T}$ est de rang un. Son image est

$$\Phi(x(y_0+y)^{\mathsf T})=Axq_0^{\mathsf T}+A_yxq^{\mathsf T}.$$

Comme $(q_0,q)$ est libre, II.1.b impose que $Ax$ et $A_yx$ soient liés. Tout vecteur non nul est donc propre pour $A^{-1}A_y$. En appliquant cet endomorphisme à chaque vecteur d’une base, puis à chaque somme de deux vecteurs distincts de la base, on voit que les valeurs propres obtenues sur les vecteurs de base sont toutes égales. Ainsi $A_y=cA$ pour un $c\ne 0$. On choisit donc $A_y=A$ en remplaçant $q$ par $cq$.

Avec II.5.a, on dispose pour tout $y$ d’une ligne $q(y)^{\mathsf T}$ telle que $\Phi(xy^{\mathsf T})=Axq(y)^{\mathsf T}$ pour tout $x$. Fixons $x_*\ne 0$ et une ligne $\ell$ telle que $\ell Ax_*=1$. Alors

$$q(y)^{\mathsf T}=\ell\Phi(x_*y^{\mathsf T}).$$

Cette expression dépend linéairement de $y^{\mathsf T}$, donc il existe une matrice $B$ telle que $q(y)^{\mathsf T}=y^{\mathsf T}B$. Si $y^{\mathsf T}B=0$, alors $\Phi(x_*y^{\mathsf T})=0$, d’où $y=0$ par conservation du rang. Ainsi $B$ est inversible et

$$\boxed{\Phi(xy^{\mathsf T})=Axy^{\mathsf T}B}.$$

### Q5.d
#### Solution

Les matrices $E_{ij}$ forment une base de $\mathcal M_n(\mathbb C)$. Sur chacune, II.5.c donne $\Phi(E_{ij})=AE_{ij}B$. Les deux applications étant linéaires, on obtient pour tout $X$

$$\boxed{\Phi(X)=AXB}.$$

### Q6.a
#### Solution

L’application $\Phi'$ définie par $\Phi'(X)=\Phi(X)^{\mathsf T}$ est linéaire et conserve le rang, comme la composée de deux applications ayant ces propriétés. Pour $y=y_0$, l’hypothèse donne

$$\boxed{\Phi'(xy_0^{\mathsf T})=B^{\mathsf T}xp_0^{\mathsf T}}.$$

La matrice $B^{\mathsf T}$ est inversible, donc II.5 s’applique à $\Phi'$ avec ce facteur gauche. Il existe une matrice inversible $C$ telle que, pour tout $x,y\in E$,

$$\boxed{\Phi'(xy^{\mathsf T})=B^{\mathsf T}xy^{\mathsf T}C}.$$

En particulier, $y_0^{\mathsf T}C=p_0^{\mathsf T}$. Par linéarité sur la base des $E_{ij}$, on a pour tout $X$

$$\boxed{\Phi'(X)=B^{\mathsf T}XC}.$$

### Q6.b
#### Solution

En transposant la formule précédente, on obtient

$$\boxed{\Phi(X)=C^{\mathsf T}X^{\mathsf T}B}.$$

**Les deux formes possibles pour un endomorphisme qui conserve le rang sont donc $X\mapsto AXB$ et $X\mapsto AX^{\mathsf T}B$, avec $A$ et $B$ inversibles.** Réciproquement, ces deux formes conservent le rang par invariance sous changement de bases et par transposition.

## Partie III

### Q1.a
#### Solution

Soit $r=\operatorname{rg}X$. Les diagonales de $J_r$ et $K$ ont ensemble $n$ coefficients non nuls. Leur somme étant $I$, chaque position est couverte. Il y a donc à chaque position exactement un coefficient non nul, égal à $1$.

Écrivons $X=PJ_rQ$ et $Y=PKQ$ avec $P,Q$ inversibles, conformément à l’équivalence donnée. La diagonale de $pJ_r+K$ contient $r$ fois $p$ et $n-r$ fois $1$, d’où

$$\boxed{\det(pX+Y)=(\det P)(\det Q)p^r}.$$

**Ce monôme est de degré $r$**, avec la convention $p^0=1$ si $r=0$.

### Q1.b
#### Solution

Posons $s=\operatorname{rg}\Psi(X)$. Choisissons des matrices inversibles $P_1,Q_1$ telles que $\Psi(X)=P_1D_sQ_1$, où $D_s$ est diagonale avec $s$ uns suivis de zéros. Avec $Z=P_1^{-1}\Psi(Y)Q_1^{-1}$, on a

$$\det(p\Psi(X)+\Psi(Y))=(\det P_1)(\det Q_1)\det(pD_s+Z).$$

Dans le dernier déterminant, seules les $s$ premières colonnes dépendent de $p$, chacune de manière affine. Sa multilinéarité donne un polynôme de degré au plus $s$. La linéarité de $\Psi$ et la conservation du déterminant donnent, pour tout $p$,

$$\det(p\Psi(X)+\Psi(Y))=\det(pX+Y).$$

Le polynôme est donc de degré $r$ d’après III.1.a. Ainsi **$r\leq s$**. En particulier, si $\Psi(X)=0$, alors $\operatorname{rg}X=0$, donc $X=0$. La dimension étant finie, **$\Psi$ est inversible**.

### Q1.c
#### Solution

Pour toute matrice $Z$, la conservation du déterminant appliquée à $\Psi^{-1}(Z)$ donne $\det\Psi^{-1}(Z)=\det Z$. On peut donc appliquer l’inégalité de III.1.b à $\Psi^{-1}$ en $Z=\Psi(X)$. On obtient $\operatorname{rg}\Psi(X)\leq\operatorname{rg}X$. Avec l’inégalité directe, **$\Psi$ conserve le rang**.

D’après la partie II, pour des matrices inversibles $A,B$, on a l’une des deux expressions

$$\boxed{\Psi(X)=AXB}$$

ou

$$\boxed{\Psi(X)=AX^{\mathsf T}B}.$$

Dans les deux cas, la conservation du déterminant en $I$ impose

$$\boxed{(\det A)(\det B)=1}.$$

Réciproquement, cette condition suffit dans chacune des deux formes, par multiplicativité du déterminant et invariance par transposition.

### Q2.a
#### Solution

La conservation du spectre entraîne celle du déterminant, donc $\Psi$ est bijective par III.1. Comme $\det\Psi(I)=1$, la matrice $G=\Psi(I)^{-1}$ existe et $\det G=1$. La linéarité donne, pour tout $p\in\mathbb C$,

$$pI-G\Psi(X)=G\Psi(pI-X).$$

En prenant les déterminants et en utilisant la conservation du déterminant, il vient

$$\boxed{\det(pI-G\Psi(X))=\det(pI-X)}.$$

Le polynôme caractéristique de $G\Psi(X)$ est donc celui de $X$, qui est aussi celui de $\Psi(X)$ par hypothèse. Comme $\Psi$ est surjective, on peut écrire toute matrice $Z$ sous la forme $\Psi(X)$. Ainsi

$$\boxed{\operatorname{sp}(GZ)=\operatorname{sp}(Z)}.$$

### Q2.b
#### Solution

L’égalité des spectres de III.2.a entraîne l’égalité des traces. On obtient pour tout $Z$

$$\operatorname{tr}((G-I)Z)=0.$$

En prenant $Z=E_{ij}$, la trace du produit vaut le coefficient d’indices $(j,i)$ de $G-I$. Tous ces coefficients sont donc nuls, soit **$G=I$**.

Ainsi $\Psi(I)=I$. Les deux formes de III.1.c donnent alors $AB=I$, donc $B=A^{-1}$. Les deux expressions possibles sont

$$\boxed{\Psi(X)=AXA^{-1}}$$

ou

$$\boxed{\Psi(X)=AX^{\mathsf T}A^{-1}}$$

avec $A$ inversible. Réciproquement, la similitude et la transposition conservent le polynôme caractéristique, donc le spectre avec multiplicités.

## Bilan

La conservation du rang donne deux formes, la multiplication à gauche et à droite par des matrices inversibles, éventuellement composée avec la transposition. La conservation du déterminant impose en plus que le produit des déterminants des deux facteurs vaille $1$. La conservation du spectre impose que ces facteurs soient inverses l’un de l’autre. Les deux passages de la partie III reposent respectivement sur le degré en $p$ de $\det(pX+Y)$ et sur les coefficients isolés par $\operatorname{tr}((G-I)E_{ij})$.

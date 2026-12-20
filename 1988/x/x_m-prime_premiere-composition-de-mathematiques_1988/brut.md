# X M prime — Première composition de mathématiques 1988 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4097c9b31984e6ba6e8a30d77a03bf9220f29626#diff-7c133cff7c986e7079a2a8052fd31290515a740cafa775ace5a4b6df7ea97e9f) |

## Présentation du sujet

Cette épreuve de quatre heures étudie les endomorphismes de l’espace vectoriel des matrices complexes qui conservent le rang, le déterminant ou le spectre. La partie I examine un exemple lié à la trace. La partie II classe les applications linéaires qui conservent le rang. La partie III en déduit les formes des applications qui conservent le déterminant ou le spectre, puis impose la préservation des matrices hermitiennes.

On note $E=\mathbb C^n$ et $\mathcal M=M_n(\mathbb C)$, avec $n\ge 2$. La transposée d’une matrice $X$ est notée $X^{\mathsf T}$ et son adjointe $X^*$.

Le spectre $\operatorname{sp}X$ compte les valeurs propres avec leur multiplicité algébrique. On note $E_{ij}$ les unités matricielles.

## Partie I

### Q1

#### Solution

La matrice $X-\frac{\operatorname{tr}X}{n}I$ est de trace nulle. Comme $\operatorname{tr}I=n$, on a la décomposition directe

$$\mathcal M=\ker(\operatorname{tr})\oplus\mathbb C I.$$

Sur ces deux facteurs, $\Gamma(X)=-X+(\operatorname{tr}X)I$ agit respectivement par multiplication par $-1$ et par $n-1$. Ces scalaires sont distincts.

**La valeur propre $-1$ a pour espace propre $\ker(\operatorname{tr})$ et pour multiplicité $n^2-1$. La valeur propre $n-1$ a pour espace propre $\mathbb C I$ et pour multiplicité $1$.**

### Q2

#### Solution

La décomposition de Q1 fournit une base propre, donc **$\Gamma$ est diagonalisable**. Le polynôme suivant s’annule sur les deux valeurs propres, donc annule $\Gamma$.

$$\boxed{P(t)=(t+1)(t-n+1).}$$

Aucune valeur propre n’est nulle. Pour déterminer l’inverse en $X$, on écrit $X=\Gamma(Y)$, d’où $\operatorname{tr}X=(n-1)\operatorname{tr}Y$. En reportant dans la définition, on obtient

$$\boxed{\Gamma^{-1}(X)=-X+\frac{\operatorname{tr}X}{n-1}I.}$$

### Q3.a

#### Solution

Posons $s=\operatorname{tr}X$. Le noyau de $\Gamma(X)$ est celui de $X-sI$.

Sous l’hypothèse $\operatorname{rg}X=n$, **les rangs sont égaux si $s\notin\operatorname{sp}X$. Ils vérifient $\operatorname{rg}\Gamma(X)<\operatorname{rg}X$ si $s\in\operatorname{sp}X$.**

### Q3.b

#### Solution

Pour $\lambda\in\mathbb C$, posons $d_\lambda=\dim\ker(X-\lambda I)$. Le théorème du rang donne

$$\operatorname{rg}\Gamma(X)-\operatorname{rg}X=d_0-d_s.$$

**Les rangs sont égaux si $d_s=d_0$. Le rang de $\Gamma(X)$ est inférieur si $d_s>d_0$ et supérieur si $d_s<d_0$.** En particulier, si $s=0$, les rangs sont égaux.

Si $s\notin\operatorname{sp}X$, alors $\Gamma(X)$ est inversible et son rang est strictement supérieur à celui de $X$.

Lorsque $s$ est une valeur propre non nulle, le spectre au sens de l’énoncé peut laisser la comparaison indéterminée. En dimension $4$, prenons $D=\operatorname{diag}(0,1,1,-1)$ et $D'=D+E_{23}$. Les deux matrices sont triangulaires de même diagonale, de trace $1$ et de rang $3$.

Le noyau de $D-I$ est de dimension $2$. Celui de $D'-I$ est de dimension $1$. Les noyaux de $D$ et de $D'$ sont tous deux la droite $\mathbb C e_1$ : $d_0=1$ dans les deux cas. Il s’ensuit que $\operatorname{rg}\Gamma(D)=3+1-2=2$ et $\operatorname{rg}\Gamma(D')=3+1-1=3$.

### Q4

#### Solution

Pour $X=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, posons $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. Cette matrice est unitaire de déterminant $1$. Le calcul donne

$$JX^{\mathsf T}J^*=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.$$

La matrice de droite est $\Gamma(X)$. La transposition conserve le rang et le polynôme caractéristique, et le passage de $X^{\mathsf T}$ à $\Gamma(X)$ est une similitude. **Le rang, le déterminant et le spectre sont donc conservés.**

Soit $A$ une autre matrice unitaire réalisant l’identité demandée. Alors $J^*A$ commute avec toute matrice, puisque $X^{\mathsf T}$ parcourt $\mathcal M$. Commuter avec les $E_{ii}$ impose à $J^*A$ d’être diagonale.

Commuter avec les $E_{ij}$ pour $i\ne j$ impose l’égalité de ses coefficients diagonaux. On a donc $A=cJ$, et $\det A=1$ impose $c^2=1$. Les deux signes conviennent.

$$\boxed{A\in\{J,-J\}.}$$

## Partie II

Dans cette partie, $\Phi$ est un endomorphisme de $\mathcal M$ qui conserve le rang.

### Q5.a

#### Solution

Soient $x,y$ non nuls. La forme linéaire $y^{\mathsf T}$ étant non nulle, l’image de $xy^{\mathsf T}$ est la droite $\mathbb C x$.

Réciproquement, si $X$ est de rang $1$, choisissons $x\ne 0$ dans son image. Alors $Xu=\ell(u)x$, où $\ell$ est une forme linéaire non nulle.

En écrivant $\ell(u)=y^{\mathsf T}u$, on obtient **$X=xy^{\mathsf T}$ avec $x,y\ne 0$.**

### Q5.b

#### Solution

Supposons les couples $(x,z)$ et $(y,w)$ libres. La matrice $xy^{\mathsf T}+zw^{\mathsf T}$ représente la composée des applications $u\mapsto(y^{\mathsf T}u,w^{\mathsf T}u)$ et $(a,b)\mapsto ax+bz$. La première est surjective sur $\mathbb C^2$ par indépendance de ses deux lignes et la seconde injective.

Le rang vaut donc $2$.

Réciproquement, pour une matrice $X$ de rang $2$, prenons une base $(x,z)$ de son image. Les coordonnées de $Xu$ dans cette base sont deux formes linéaires $y^{\mathsf T}u$ et $w^{\mathsf T}u$.

Elles sont indépendantes, car $Xu$ parcourt tout le plan image. On obtient **$X=xy^{\mathsf T}+zw^{\mathsf T}$ avec $(x,z)$ et $(y,w)$ libres.**

### Q6.a

#### Solution

La matrice $xy^{\mathsf T}$ a rang $1$, tout comme son image par $\Phi$. La Q5.a donne $\Phi(xy^{\mathsf T})=pq^{\mathsf T}$ avec $p,q\ne 0$.

Dans toute autre écriture, le premier facteur engendre la même droite image, donc vaut $\lambda p$ pour un certain $\lambda\in\mathbb C^*$. L’égalité des matrices impose alors que le second facteur vaille $\lambda^{-1}q$. **Le couple n’est donc pas unique : les couples possibles sont exactement les $(\lambda p,\lambda^{-1}q)$ pour $\lambda\ne 0$.**

### Q6.b

#### Solution

Écrivons $\Phi(x_i y_0^{\mathsf T})=p_iq_i^{\mathsf T}$ pour $i=1,2$. Par linéarité,

$$\Phi((x_1+x_2)y_0^{\mathsf T})=p_1q_1^{\mathsf T}+p_2q_2^{\mathsf T}.$$

Cette matrice est de rang au plus $1$. Les $p_i$ étant indépendants, Q5.b impose que $q_1$ et $q_2$ soient liés. Ils sont non nuls, donc engendrent la même droite. Posons $q_0=q_1$.

Pour $x\ne 0$, écrivons $\Phi(xy_0^{\mathsf T})=pq^{\mathsf T}$. Comme $p\ne 0$, il est indépendant de l’un au moins des $p_i$.

La même comparaison, appliquée à $\Phi((x+x_i)y_0^{\mathsf T})$, impose $q\in\mathbb C q_i$, donc $q\in\mathbb C q_0$. On absorbe le coefficient de proportionnalité dans $p$. Pour $x=0$, on prend $p=0$.

**Le facteur droit $q_0$ peut ainsi être fixé pour tout $x$.**

### Q6.c

#### Solution

Choisissons $u_0$ tel que $q_0^{\mathsf T}u_0=1$. Dans la décomposition obtenue en Q6.b, le facteur gauche est $\Phi(xy_0^{\mathsf T})u_0$. Il dépend linéairement de $x$. Si $A$ désigne la matrice de cette application, on a

$$\boxed{\Phi(xy_0^{\mathsf T})=Axq_0^{\mathsf T}.}$$

Pour $x\ne 0$, la matrice de gauche a rang $1$, donc $Ax\ne 0$. Ainsi $A$ est injective et, puisqu’elle est carrée, inversible.

### Q7

#### Solution

Fixons un vecteur $p_0\ne 0$ apparaissant dans une factorisation pour un $x_0\ne 0$. Par hypothèse, tous les facteurs gauches pour $x\ne 0$ sont colinéaires à $p_0$. En les renormalisant, on écrit $\Phi(xy_0^{\mathsf T})=p_0 q(x)^{\mathsf T}$ pour $x\ne 0$.

Cette formule vaut aussi en $0$ en prenant $q(0)=0$.

Choisissons une forme linéaire $\ell$ telle que $\ell p_0=1$. On a $q(x)^{\mathsf T}=\ell\Phi(xy_0^{\mathsf T})$, donc $q$ est linéaire. Pour $x\ne 0$, la conservation du rang donne $q(x)\ne 0$.

La matrice de $q$ est donc inversible. En la notant $B^{\mathsf T}$, on obtient

$$\boxed{\Phi(xy_0^{\mathsf T})=p_0 x^{\mathsf T}B.}$$

### Q8.a

#### Solution

Dans l’hypothèse $\mathrm H$, $p_0$ et $q_0$ sont non nuls par conservation du rang. Si $y'_0=\lambda y_0$ avec $\lambda\ne 0$, alors $\Phi(x(y'_0)^{\mathsf T})=\lambda Axq_0^{\mathsf T}$.

Pour tout $x\ne 0$, les deux expressions de cette matrice imposent $\mathbb C Ax=\mathbb C p_0$. C’est impossible, car $A$ est surjective et $n\ge 2$. **Les vecteurs $y_0$ et $y'_0$ sont indépendants.**

### Q8.b

#### Solution

Prenons $x=A^{-1}p_0$, qui est non nul, et choisissons $x'$ indépendant de $x$. Par Q5.b et Q8.a, la matrice $xy_0^{\mathsf T}+x'(y'_0)^{\mathsf T}$ est de rang $2$. Or

$$\Phi(xy_0^{\mathsf T}+x'(y'_0)^{\mathsf T})=p_0\bigl(q_0^{\mathsf T}+(x')^{\mathsf T}B\bigr).$$

Cette image a rang au plus $1$, en contradiction avec la conservation du rang. **L’hypothèse $\mathrm H$ est donc impossible.**

### Q9.a

#### Solution

Pour $y=\lambda y_0$, la linéarité donne

$$\boxed{\Phi(xy^{\mathsf T})=\lambda Axq_0^{\mathsf T}.}$$

### Q9.b

#### Solution

Pour $y$ indépendant de $y_0$, les Q6 et Q7 donnent les deux possibilités pour la famille $\Phi(xy^{\mathsf T})$. La forme de Q7 conduirait à l’hypothèse $\mathrm H$, écartée en Q8. Il existe donc une matrice inversible $A_y$ et un vecteur non nul $q$ tels que

$$\Phi(xy^{\mathsf T})=A_yxq^{\mathsf T}.$$

Prenons $x,x'$ indépendants. La matrice $xy_0^{\mathsf T}+x'y^{\mathsf T}$ est de rang $2$ par Q5.b. Si $q$ et $q_0$ étaient liés, son image aurait au plus le rang $1$ par factorisation du facteur droit.

Ainsi $q$ est indépendant de $q_0$.

Pour toute autre écriture $A'_yx(q')^{\mathsf T}$, les espaces lignes coïncident dès que $x\ne 0$. On a donc $q'=\lambda^{-1}q$ pour un $\lambda\ne 0$. L’égalité des deux expressions impose alors $A'_y=\lambda A_y$.

**Le choix de $A_y$ est unique à un facteur scalaire non nul près**, qui peut être compensé dans $q$.

### Q9.c

#### Solution

Pour $y$ indépendant de $y_0$, on a

$$\Phi(x(y_0+y)^{\mathsf T})=Axq_0^{\mathsf T}+A_yxq^{\mathsf T}.$$

Le membre de gauche est de rang au plus $1$. Les facteurs droits du membre de droite étant indépendants, Q5.b impose que $A_yx$ et $Ax$ soient liés pour tout $x$. Ainsi $A^{-1}A_y$ envoie chaque vecteur sur un multiple de lui-même. Dans une base, chaque vecteur de base est donc propre. En appliquant la propriété aux sommes de deux vecteurs de base distincts, on voit que les valeurs propres associées sont toutes égales.

Il s’ensuit que $A_y=\lambda A$ avec $\lambda\ne 0$. On absorbe $\lambda$ dans $q$.

En utilisant aussi Q9.a, on peut donc écrire $\Phi(xy^{\mathsf T})=Axq(y)^{\mathsf T}$ pour tout $x,y$. Pour un $x_0\ne 0$ fixé, choisissons une forme linéaire $\ell$ telle que $\ell Ax_0=1$.

Alors $q(y)^{\mathsf T}=\ell\Phi(x_0y^{\mathsf T})$, ce qui prouve la linéarité de $q$ en $y$. Si $y\ne 0$, la conservation du rang impose $q(y)\ne 0$, donc $q$ est inversible.

Notons $B^{\mathsf T}$ sa matrice. On obtient

$$\boxed{\Phi(xy^{\mathsf T})=Axy^{\mathsf T}B.}$$

### Q9.d

#### Solution

Les unités matricielles $E_{ij}=e_i e_j^{\mathsf T}$ forment une base de $\mathcal M$. Par linéarité, la formule de Q9.c s’étend à toute matrice.

$$\boxed{\Phi(X)=AXB.}$$

### Q9.e

#### Solution

L’application trilinéaire est $\varphi(x,y,u)=\Phi(xy^{\mathsf T})u$. En gardant successivement $y$ puis $x$ fixé, on trouve

$$\boxed{L(u,y)=(y^{\mathsf T}Bu)A.}$$

$$\boxed{M(u,x)=(Ax)(Bu)^{\mathsf T}.}$$

Si $y\ne 0$, la forme linéaire $u\mapsto y^{\mathsf T}Bu$ est non nulle. L’image de $f$ est donc $\mathbb C A$ et **$\operatorname{rg}f=1$.**

Si un couple inversible $(A',B')$ convient, il donne la même image de $f$ pour ce $y$. Ainsi $A'=\lambda A$ pour un $\lambda\ne 0$.

En comparant les expressions de $L(u,y)$ pour tous $u,y$, on obtient $y^{\mathsf T}(B-\lambda B')u=0$. Il vient $B'=\lambda^{-1}B$. Réciproquement, pour tout $\lambda\in\mathbb C^*$, le couple suivant convient.

$$\boxed{(A',B')=(\lambda A,\lambda^{-1}B).}$$

Si $x\ne 0$, alors $Ax\ne 0$. L’égalité $(Ax)(Bu)^{\mathsf T}=0$ impose $Bu=0$, donc $u=0$.

L’application $g$ est injective, d’où **$\operatorname{rg}g=n$.**

### Q10.a

#### Solution

La transposition est linéaire et conserve le rang, donc $\Phi'(X)=\Phi(X)^{\mathsf T}$ est un endomorphisme conservant le rang. Sous l’hypothèse de Q10,

$$\boxed{\Phi'(xy_0^{\mathsf T})=B^{\mathsf T}xp_0^{\mathsf T}.}$$

On reconnaît l’hypothèse de Q9 avec le facteur gauche inversible $B^{\mathsf T}$. Il existe donc une matrice inversible $C$ telle que, pour tout $x,y$,

$$\boxed{\Phi'(xy^{\mathsf T})=B^{\mathsf T}xy^{\mathsf T}C.}$$

En particulier, pour tout $X$,

$$\boxed{\Phi'(X)=B^{\mathsf T}XC.}$$

### Q10.b

#### Solution

En transposant cette identité, on obtient

$$\boxed{\Phi(X)=C^{\mathsf T}X^{\mathsf T}B.}$$

**Les deux formes possibles sont donc $X\mapsto AXB$ et $X\mapsto AX^{\mathsf T}B$, avec $A,B$ inversibles.** Réciproquement, chacune conserve le rang, par invariance sous transposition et multiplication par une matrice inversible.

## Partie III

### Q11.a

#### Solution

Écrivons $X=PJ_rQ$ et $Y=PKQ$, avec $P,Q$ inversibles. L’égalité $J_r+K=I$ impose que les supports diagonaux couvrent tous les indices. Leurs tailles sont $r$ et $n-r$, donc ils sont disjoints.

Ainsi chaque coefficient diagonal non nul de $J_r$ ou de $K$ vaut $1$. La matrice $\mu J_r+K$ a $\mu$ sur le support de $J_r$.

Elle a $1$ sur celui de $K$. Il vient

$$\boxed{\det(\mu X+Y)=(\det P)(\det Q)\mu^r.}$$

Le coefficient étant non nul, le monôme est de degré $r$, y compris pour $r=0$.

### Q11.b

#### Solution

Soit $s=\operatorname{rg}\Psi(X)$. Choisissons $P',Q'$ inversibles tels que $\Psi(X)=P'J_sQ'$. Ici $J_s$ est diagonale, avec ses $s$ premières entrées égales à un et les autres nulles. Après extraction des facteurs inversibles, il reste

$$\det(\mu\Psi(X)+\Psi(Y))=(\det P')(\det Q')\det\bigl(\mu J_s+(P')^{-1}\Psi(Y)(Q')^{-1}\bigr).$$

Seules les $s$ premières colonnes du dernier déterminant dépendent de $\mu$, et elles en dépendent de façon affine. Par multilinéarité, le degré est au plus $s$. D’autre part, la linéarité de $\Psi$ et la conservation du déterminant donnent

$$\det(\mu\Psi(X)+\Psi(Y))=\det(\mu X+Y).$$

Le degré vaut donc $r$, ce qui impose **$r\le s$.** Si $\Psi(X)=0$, alors $s=0$. L’inégalité force $r=0$, donc $X=0$.

Ainsi **$\Psi$ est injectif, donc inversible** en dimension finie.

### Q11.c

#### Solution

L’inverse $\Psi^{-1}$ conserve le déterminant, car $\det\Psi(Z)=\det Z$ pour tout $Z$. Appliquons-lui l’inégalité de Q11.b en $\Psi(X)$. On trouve $\operatorname{rg}\Psi(X)\le\operatorname{rg}X$. L’inégalité directe donne l’autre sens. Ainsi **$\Psi$ conserve le rang.**

Par la partie II, $\Psi$ prend l’une des deux formes suivantes, avec $A,B$ inversibles.

$$\boxed{\Psi(X)=AXB.}$$

$$\boxed{\Psi(X)=AX^{\mathsf T}B.}$$

Dans les deux cas, en évaluant en $I$, on obtient $\det A\det B=1$. Cette condition suffit aussi par multiplicativité du déterminant et invariance sous transposition.

### Q12.a

#### Solution

La conservation du spectre entraîne celle du déterminant, donc $\Psi$ est bijectif d’après Q11. On a $\det\Psi(I)=1$ et, pour $G=\Psi(I)^{-1}$, on a aussi $\det G=1$. Comme $\mu I-G\Psi(X)=G\Psi(\mu I-X)$, on obtient

$$\boxed{\det(\mu I-G\Psi(X))=\det(\mu I-X).}$$

Ainsi $G\Psi(X)$ et $X$ ont même spectre. Par hypothèse, le spectre de $X$ est aussi celui de $\Psi(X)$. Cette dernière matrice parcourt tout $\mathcal M$ quand $X$ varie.

Par conséquent, pour toute matrice $X$,

$$\boxed{\operatorname{sp}(GX)=\operatorname{sp}X.}$$

### Q12.b

#### Solution

L’égalité des spectres donne celle des traces. Ainsi $\operatorname{tr}((G-I)X)=0$ pour tout $X$. En prenant $X=E_{ji}$, on obtient $(G-I)_{ij}=0$ pour tout $i,j$.

**Donc $G=I$ et $\Psi(I)=I$.**

Dans chacune des formes de Q11.c, la condition $\Psi(I)=I$ donne $B=A^{-1}$. Pour $A$ inversible, les possibilités sont

$$\boxed{\Psi(X)=AXA^{-1}.}$$

$$\boxed{\Psi(X)=AX^{\mathsf T}A^{-1}.}$$

Réciproquement, chaque formule conserve le polynôme caractéristique, donc le spectre.

### Q12.c

#### Solution

La transposition permute les matrices hermitiennes. Dans les deux formes de Q12.b, la condition supplémentaire équivaut donc à l’hermiticité de $AHA^{-1}$ pour tout $H=H^*$. En prenant l’adjointe puis en multipliant à gauche par $A^*$ et à droite par $A$, cette condition s’écrit

$$A^*AH=HA^*A.$$

En choisissant $H=E_{ii}$, on voit que $A^*A$ est diagonale. Puis les choix $H=E_{ij}+E_{ji}$ pour $i\ne j$ forcent l’égalité des coefficients diagonaux. Ainsi $A^*A=cI$.

Pour $v\ne 0$, la quantité $v^*A^*Av$ vaut $\lVert Av\rVert^2$ et est strictement positive. Il s’ensuit que $c>0$. La matrice $U=c^{-1/2}A$ est unitaire et induit la même conjugaison que $A$.

**Les deux formes cherchées, pour $U$ unitaire, sont**

$$\boxed{\Psi(X)=UXU^*.}$$

$$\boxed{\Psi(X)=UX^{\mathsf T}U^*.}$$

La conjugaison unitaire conserve l’hermiticité, et la transposition aussi. Les deux formes conviennent donc.

## Bilan

Les matrices de rang $1$ et $2$ suffisent à déterminer les deux formes des endomorphismes qui conservent le rang. Le degré de $\det(\mu X+Y)$ permet ensuite de déduire la conservation du rang de celle du déterminant. La conservation du spectre impose de plus $\Psi(I)=I$. Enfin, préserver les hermitiennes impose que la matrice de conjugaison soit un multiple d’une matrice unitaire.

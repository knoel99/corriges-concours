# X M prime — Deuxième composition de mathématiques 1992 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures comporte 17 questions réparties en quatre parties. Les parties I à III relient la structure euclidienne réelle des matrices complexes à la géométrie des courbes unitaires. La partie IV, indépendante, étudie les endomorphismes donnés par les commutateurs sur l'espace complexe des matrices d'ordre deux de trace nulle. On note, comme dans le sujet, $\mathcal H$ l'espace des matrices hermitiennes, $\mathcal G$ celui des matrices antihermitiennes, $\mathcal U$ l'ensemble des matrices unitaires et $I$ la matrice identité.

## Partie I

### Q1

#### Solution

**a)** Pour $a,b\in F$, le produit donné s'écrit

$$
(a\mid b)=\operatorname{Re}\sum_{j,k=1}^n\overline{a_{jk}}b_{jk}.
$$

Il est bilinéaire sur $\mathbb R$ et symétrique. Pour $b=a$, on obtient

$$
(a\mid a)=\sum_{j,k=1}^n |a_{jk}|^2.
$$

Cette somme est positive et s'annule seulement pour $a=0$. **C'est un produit scalaire sur $F$.**

**b)** Les conditions qui définissent $\mathcal H$ et $\mathcal G$ sont linéaires sur $\mathbb R$. Pour toute matrice $a$,

$$
a=\frac{a+a^*}{2}+\frac{a-a^*}{2}.
$$

Le premier terme est hermitien et le second est antihermitien. Leur intersection est nulle. Pour $h\in\mathcal H$ et $k\in\mathcal G$, la relation $(hk)^*=-kh$ et la cyclicité de la trace donnent

$$
\overline{\operatorname{tr}(hk)}=-\operatorname{tr}(hk).
$$

Ainsi $(h\mid k)=0$. La multiplication par $i$ est un isomorphisme réel de $\mathcal H$ sur $\mathcal G$. Comme $\dim_{\mathbb R}F=2n^2$, il vient

$$
\boxed{F=\mathcal H\overset{\perp}{\oplus}\mathcal G}.
$$

$$
\boxed{\dim_{\mathbb R}\mathcal H=n^2}.
$$

$$
\boxed{\dim_{\mathbb R}\mathcal G=n^2}.
$$

**c)** Pour $g\in\mathcal U$, l'identité $g^*g=I$ donne $(ga)^*(gb)=a^*b$. Par conséquent,

$$
\boxed{(ga\mid gb)=(a\mid b)}.
$$

### Q2

#### Solution

La décomposition de Q1 donne $\Pi_I(x)=(x-x^*)/2$. Si $a,b\in\mathcal G$, alors $(ab)^*=b^*a^*=ba$. D'où

$$
\boxed{\Pi_I(ab)=\frac12[a,b]}.
$$

### Q3

#### Solution

Dans une norme matricielle sous-multiplicative, la série exponentielle converge absolument par comparaison avec la série de l'exponentielle réelle. Lorsque $a$ et $b$ commutent, le binôme et le produit de Cauchy donnent $\exp(a+b)=\exp(a)\exp(b)$. Le passage à l'adjointe dans la série donne $\exp(a)^*=\exp(a^*)$. Ainsi, si $a\in\mathcal G$, alors $\exp(a)^*=\exp(-a)$, qui est l'inverse de $\exp(a)$. Donc $\exp(a)\in\mathcal U$.

Réciproquement, soit $g\in\mathcal U$. D'après la diagonalisation admise et le module de ses valeurs propres, il existe une matrice unitaire $v$ et des réels $\theta_1,\ldots,\theta_n$ tels que

$$
g=v\operatorname{diag}(e^{i\theta_1},\ldots,e^{i\theta_n})v^*.
$$

La matrice $a=v\operatorname{diag}(i\theta_1,\ldots,i\theta_n)v^*$ est antihermitienne. En exponentiant terme à terme par la série, on obtient $\exp(a)=g$. Ainsi

$$
\boxed{\exp(\mathcal G)=\mathcal U}.
$$

### Q4

#### Solution

Pour $|t|\leq 1$, le reste après le terme de degré un est borné en norme par $|t|^2\sum_{k\geq2}\|a\|^k/k!$. Ainsi

$$
\exp(ta)=I+ta+O(t^2).
$$

La dérivée en $0$ est donc **$a$**. L'identité $\exp((t+h)a)=\exp(ta)\exp(ha)$ donne de même, pour tout $t$,

$$
\frac{d}{dt}\exp(ta)=\exp(ta)a.
$$

En particulier, cette application est de classe $\mathcal C^\infty$.

## Partie II

### Q5

#### Solution

**a)** Pour une courbe $\gamma$ qui passe par $I$ en $0$, on dérive $\gamma\gamma^*=I$ en $0$. Il vient

$$
\gamma'(0)+\gamma'(0)^*=0.
$$

Donc $T_I\subseteq\mathcal G$. Réciproquement, si $a\in\mathcal G$, la courbe $t\mapsto\exp(ta)$ est tracée sur $\mathcal U$, passe par $I$ en $0$ et y a pour dérivée $a$ par Q3 et Q4. Ainsi

$$
\boxed{T_I=\mathcal G}.
$$

**b)** Si $\gamma(0)=g$, la courbe $g^{-1}\gamma$ passe par $I$ en $0$. Sa dérivée $g^{-1}\gamma'(0)$ appartient à $\mathcal G$. Inversement, pour $a\in\mathcal G$, la courbe $t\mapsto g\exp(ta)$ passe par $g$ en $0$ et sa dérivée en $0$ vaut $ga$. Donc

$$
\boxed{T_g=g\mathcal G}.
$$

C'est un sous-espace vectoriel réel de $F$, image de $\mathcal G$ par une application linéaire.

### Q6

#### Solution

La multiplication à gauche par $g$ est une isométrie sur $F$ par Q1. Elle envoie $\mathcal G$ sur $T_g$ par Q5 et $\mathcal G^\perp$ sur $T_g^\perp$. En appliquant cette isométrie à la décomposition orthogonale de $g^{-1}a$, on obtient

$$
\boxed{\Pi_g(a)=g\Pi_I(g^{-1}a)}.
$$

### Q7

#### Solution

Pour tout $t\in J$, en translatant le paramètre de la courbe, on a $\gamma'(t)\in T_{\gamma(t)}$. Ainsi $\alpha=\gamma^{-1}\gamma'$ et $A=\gamma^{-1}X$ sont à valeurs dans $\mathcal G$ d'après Q5. Elles sont lisses puisque $\gamma^{-1}=\gamma^*$. La dérivée $A'$ est encore à valeurs dans $\mathcal G$, qui est un sous-espace vectoriel réel fermé. En dérivant $X=\gamma A$, on trouve

$$
\gamma(t)^{-1}X'(t)=\alpha(t)A(t)+A'(t).
$$

Par définition, $(D_\gamma X)(t)=\Pi_{\gamma(t)}(X'(t))$. La formule de Q6 et la projection du produit obtenue en Q2 donnent

$$
\boxed{(D_\gamma X)(t)=\gamma(t)\left(\frac12[\alpha(t),A(t)]+A'(t)\right)}.
$$

### Q8

#### Solution

Pour $X=\gamma'$, on a $A=\alpha$. Comme $[\alpha,\alpha]=0$, la question précédente donne $D_\gamma\gamma'=\gamma\alpha'$. Si $D_\gamma\gamma'=0$ sur $J$, alors $\alpha$ est constante sur l'intervalle $J$. Notons $b$ sa valeur dans $\mathcal G$. Puisque $\gamma'=\gamma b$, la dérivée de $\gamma(t)\exp(-tb)$ est nulle. Ce produit est donc une matrice constante $g_0\in\mathcal U$. En posant $a=g_0 b g_0^{-1}$, qui est antihermitienne, on obtient

$$
\gamma(t)=g_0\exp(tb).
$$

$$
\gamma(t)=\exp(ta)g_0.
$$

Réciproquement, pour une courbe de cette dernière forme avec $a\in\mathcal G$ et $g_0\in\mathcal U$, $\alpha(t)=g_0^{-1}ag_0$ est constante, donc $D_\gamma\gamma'=0$. **Les courbes cherchées sont exactement celles de la forme $\gamma(t)=\exp(ta)g_0$.**

### Q9

#### Solution

Pour $n=1$, $\mathcal U$ est le cercle unité de $\mathbb C$ et $\mathcal G=i\mathbb R$. Les solutions de Q8 sont les **parcours du cercle à vitesse angulaire constante**, y compris les courbes stationnaires.

Directement, $\gamma'(t)$ est orthogonale à $\gamma(t)$ puisque $|\gamma(t)|^2=1$. On peut donc écrire $\gamma'=i\omega\gamma$ avec $\omega$ réelle et lisse. Il vient

$$
\gamma''=-\omega^2\gamma+\omega' i\gamma.
$$

La tangente est la droite réelle engendrée par $i\gamma$ et la projection de l'accélération sur cette droite vaut $\omega'i\gamma$. Elle s'annule exactement lorsque $\omega$ est constante. Dans ce cas $e^{-i\omega t}\gamma(t)$ est constant. Réciproquement une telle courbe a une accélération radiale et satisfait la condition.

## Partie III

### Q10

#### Solution

Pour $a,b\in\mathcal G$, la matrice $[a,b]$ est antihermitienne et de trace nulle. Le terme hermitien $(ab+ba)/2$ est orthogonal à $\mathcal G^0$ puisque $\mathcal G^0\subseteq\mathcal G$. On en déduit

$$
\boxed{\Pi_I^0(ab)=\frac12[a,b]}.
$$

### Q11

#### Solution

On utilise les formules admises en Q10. En posant $\alpha=\gamma^{-1}\gamma'$, on a $\alpha(t)\in\mathcal G^0$ et $\alpha'(t)\in\mathcal G^0$. La première inclusion résulte de la définition du tangent par translation du paramètre, et la seconde du fait que $\mathcal G^0$ est un sous-espace fermé. En dérivant $\gamma'=\gamma\alpha$, on obtient

$$
\gamma^{-1}\gamma''=\alpha^2+\alpha'.
$$

Le carré $\alpha^2$ est hermitien, donc $\Pi_I^0(\alpha^2)=0$. Il suit

$$
D_\gamma^0\gamma'=\gamma\alpha'.
$$

La condition cherchée équivaut à $\alpha'=0$. Pour $b\in\mathcal G^0$ fixé, $\exp(tb)$ est unitaire. En trigonalisant $b$ sur $\mathbb C$, les coefficients diagonaux de l'exponentielle de la matrice triangulaire sont les exponentielles des coefficients diagonaux de $tb$. D'où

$$
\det(\exp(tb))=\exp(t\operatorname{tr}b).
$$

Cette quantité vaut $1$, donc $\exp(tb)\in\mathcal U^0$. Si $\alpha=b$ est constante, la dérivée de $\gamma(t)\exp(-tb)$ est nulle. Ce produit est une constante $g_0\in\mathcal U^0$. Posons $a=g_0bg_0^{-1}\in\mathcal G^0$ car la conjugaison unitaire commute avec la prise d'adjointe et conserve la trace. La courbe s'écrit alors $\gamma(t)=\exp(ta)g_0$. Réciproquement, cette formule définit une courbe tracée sur $\mathcal U^0$ et donne une vitesse réduite $\alpha(t)=g_0^{-1}ag_0$ constante. **Les solutions sont les courbes $\gamma(t)=\exp(ta)g_0$ avec $a\in\mathcal G^0$ et $g_0\in\mathcal U^0$.**

### Q12

#### Solution

**a)** L'addition des carrés des modules des quatre entrées de $\phi(x)$ donne $\|\phi(x)\|_F^2=2\|x\|^2$, où $\|\cdot\|_F$ est la norme du produit scalaire sur $F$. Par polarisation réelle,

$$
\boxed{(\phi(x)\mid\phi(y))=2\sum_{j=1}^{4}x_jy_j}.
$$

**b)** L'exponentielle de $t\operatorname{diag}(i,-i)$ est $\operatorname{diag}(e^{it},e^{-it})$. Dans l'expression de $\phi$, ses entrées hors diagonale imposent que $x_3$ et $x_4$ soient nuls. Sa première entrée diagonale vaut $\cos t+i\sin t$. Ainsi

$$
\boxed{\phi^{-1}\big(\exp(t\operatorname{diag}(i,-i))\big)=(\cos t,\sin t,0,0)}.
$$

### Q13

#### Solution

Soit $a\in\mathcal G^0$. Une valeur propre $\lambda$ de $a$ est imaginaire pure, car pour un vecteur propre unitaire $v$, $\lambda=v^*av$ et $\overline{v^*av}=-v^*av$. L'orthogonal complexe de $v$ est stable par $a$ puisque $a^*v=-\lambda v$. Il constitue une seconde droite propre. La trace nulle impose des valeurs propres $is$ et $-is$ pour un réel $s$. On prend une base propre orthonormée, puis on multiplie son premier vecteur par l'inverse du déterminant de la matrice de passage. Ce scalaire est de module un. La matrice de passage obtenue appartient à $\mathcal U^0$, d'où

$$
\boxed{a=g\operatorname{diag}(is,-is)g^{-1}}.
$$

La courbe de Q11 s'écrit donc $\gamma(t)=g\exp(ts\operatorname{diag}(i,-i))g^{-1}g_0$. Les multiplications à gauche et à droite par des éléments de $\mathcal U^0$ préservent $\mathcal U^0$ et son espace engendré réel $E=\phi(\mathbb R^4)$. Ce sont des isométries sur $F$, par Q1 pour la multiplication à gauche et par cyclicité de la trace pour celle à droite. Par Q12a, elles induisent des transformations orthogonales via $\phi$ sur $\mathbb R^4$. D'après Q12b, les courbes non stationnaires correspondent donc à des **grands cercles de la sphère unité de $\mathbb R^4$ parcourus à vitesse constante**, éventuellement sur un arc selon $J$.

Pour une preuve directe, écrivons $\gamma=\phi(x)$ avec $x$ à valeurs dans la sphère unité. Les vitesses en $x$ constituent $x^\perp$. En effet, la dérivation de la norme au carré donne l'inclusion, et tout $v\perp x$ est réalisé par la courbe $s\mapsto (x+sv)/\|x+sv\|$ au temps $0$. Ainsi, au point $\phi(x)$, le tangent $T_{\phi(x)}^0$ est $\phi(x^\perp)$. Par Q12a, la condition $D_\gamma^0\gamma'=0$ équivaut à $x''$ colinéaire à $x$. En dérivant deux fois $x\cdot x=1$, on obtient

$$
x''=-\|x'\|^2 x.
$$

Il en résulte que $(\|x'\|^2)'=0$, puisque $x'$ est orthogonal à $x''$. Notons $r=\|x'\|$ la vitesse constante. Si $r=0$, la courbe est stationnaire. Sinon, pour $t_0\in J$, l'équation $x''+r^2x=0$ donne

$$
x(t)=\cos(r(t-t_0))x(t_0)+\sin(r(t-t_0))\frac{x'(t_0)}{r}.
$$

Les deux vecteurs qui figurent dans cette expression sont orthonormés. On obtient le grand cercle de leur plan, parcouru à la vitesse $r$. Réciproquement, cette formule et le cas constant donnent une accélération normale à la sphère et vérifient donc l'équation.

## Partie IV

### Q14

#### Solution

Pour $u\in\mathcal G^0$, le commutateur $[u,a]$ est de trace nulle et dépend $\mathbb C$-linéairement de $a$. Comme $u^*=-u$, on a $[u,a]^*=ua^*-a^*u$. Ainsi

$$
(\alpha(u)(a)\mid b)+(a\mid\alpha(u)(b))=\operatorname{Re}\operatorname{tr}(ua^*b-a^*bu).
$$

La trace d'un commutateur étant nulle, **la somme vaut $0$**.

### Q15

#### Solution

Dans la base du sujet,

$$
E_1=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

$$
E_2=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
$$

$$
E_3=\begin{pmatrix}0&0\\1&0\end{pmatrix}.
$$

Les produits élémentaires donnent

$$
[E_1,E_2]=2E_2.
$$

$$
[E_1,E_3]=-2E_3.
$$

$$
[E_2,E_3]=E_1.
$$

Les trois matrices $u$ de l'énoncé sont $u_1=iE_1$, $u_2=E_2-E_3$ et $u_3=i(E_2+E_3)$. En plaçant les coefficients de $[u_j,E_k]$ dans la colonne $k$, on obtient dans la base $\mathcal B=(E_1,E_2,E_3)$

$$
\boxed{\operatorname{Mat}_{\mathcal B}(\alpha(u_1))=\begin{pmatrix}0&0&0\\0&2i&0\\0&0&-2i\end{pmatrix}}.
$$

$$
\boxed{\operatorname{Mat}_{\mathcal B}(\alpha(u_2))=\begin{pmatrix}0&1&1\\-2&0&0\\-2&0&0\end{pmatrix}}.
$$

$$
\boxed{\operatorname{Mat}_{\mathcal B}(\alpha(u_3))=\begin{pmatrix}0&-i&i\\-2i&0&0\\2i&0&0\end{pmatrix}}.
$$

### Q16

#### Solution

Un endomorphisme complexe $T$ qui commute avec tous les $\alpha(u)$ commute en particulier avec $\alpha(u_1)$. Les trois valeurs propres $0,2i,-2i$ de $\alpha(u_1)$ sont distinctes, donc $T$ préserve chacune des droites propres $\mathbb C E_j$. Écrivons $T(E_j)=\lambda_j E_j$. Puisque $\alpha(u_2)$ envoie $E_2$ et $E_3$ sur $E_1$, la commutation avec $\alpha(u_2)$ impose $\lambda_2=\lambda_1$ et $\lambda_3=\lambda_1$. Réciproquement, tout multiple scalaire de l'identité commute avec chaque $\alpha(u)$. **Les endomorphismes cherchés sont les $\lambda\operatorname{Id}_{\mathcal V}$ avec $\lambda\in\mathbb C$.**

### Q17

#### Solution

Soit $W$ un sous-espace complexe invariant par tous les $\alpha(u)$. On prend son orthogonal dans $\mathcal V$ pour le produit scalaire réel du sujet. Cet orthogonal est complexe car $(ix\mid w)=-(x\mid iw)$ pour $w\in W$. Pour $x\in W^\perp$ et $w\in W$, la question 14 donne

$$
(\alpha(u)(x)\mid w)=-(x\mid\alpha(u)(w)).
$$

Le membre de droite est nul par invariance de $W$, donc $W^\perp$ est invariant. La projection orthogonale $P$ sur $W$ est complexe linéaire et commute avec tous les $\alpha(u)$, puisque la décomposition en $W$ et $W^\perp$ est une décomposition en sous-espaces complexes invariants. D'après Q16, $P=\lambda\operatorname{Id}_{\mathcal V}$, et $P^2=P$ impose $\lambda\in\{0,1\}$. Les deux espaces correspondants sont invariants. **Les seuls sous-espaces cherchés sont $\{0\}$ et $\mathcal V$.**

## Bilan

La projection sur les matrices antihermitiennes transforme un produit de deux de ces matrices en un demi-commutateur. Pour une courbe unitaire, la projection tangentielle de l'accélération s'annule exactement lorsque $\gamma^{-1}\gamma'$ est constante. En dimension deux avec déterminant un, les solutions se lisent sur une sphère de dimension trois. Dans la partie IV, l'antisymétrie du commutateur pour le produit scalaire rend invariant l'orthogonal de tout sous-espace invariant, et le calcul des endomorphismes qui commutent avec l'action permet de conclure.

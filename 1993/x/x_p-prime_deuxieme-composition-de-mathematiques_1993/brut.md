# X P prime — Deuxième composition de mathématiques 1993 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie les familles $V=(v_1,\ldots,v_n)$ de $\mathbb R^n$ qui sont l'image d'une base orthonormée par un projecteur. La partie I résout les cas de rang un et de rang maximal. La partie II établit des propriétés des produits avec l'adjoint. La partie III en déduit un critère spectral et décrit tous les couples solutions.

On conserve les notations $X_V=\operatorname{Vect}(v_1,\ldots,v_n)$ et $d_V=\dim X_V$. L'adjoint d'un endomorphisme $A$ est noté $A^*$, et le produit scalaire est noté $\langle \cdot,\cdot\rangle$.

## Partie I — Cas particuliers

### Q1

#### Solution

Si $(F,P)$ est une solution, les $P(f_i)$ engendrent l'image de $P$, puisqu'on prend les images des vecteurs d'une base. Ainsi $\operatorname{Im}P=X_V$.

Pour $d_V=n$, le projecteur est surjectif et fixe tout vecteur de son image, donc $P=I_{\mathbb R^n}$. Alors $f_i=v_i$ pour tout $i$.

**Il y a une unique solution $(V,I_{\mathbb R^n})$ si $V$ est une base orthonormée. Dans les autres cas, il n'y a aucune solution.**

### Q2

#### Solution

Soit $u$ un vecteur unitaire de la droite $X_V$. Écrivons $v_i=a_i u$. Le vecteur $a=(a_1,\ldots,a_n)$ est donné dans la base canonique $(\varepsilon_i)$. On note

$$
s=\sum_{i=1}^n\lVert v_i\rVert^2
$$

et $\rho=\sqrt{s}=\lVert a\rVert>0$. Tout projecteur d'image $X_V$ s'écrit

$$
P(x)=\langle p,x\rangle u
$$

En effet, la forme linéaire qui donne la coordonnée de $P(x)$ sur $u$ s'écrit de manière unique $\langle p,x\rangle$. Comme le projecteur fixe $u$, on a $\langle p,u\rangle=1$. Réciproquement, cette même condition suffit pour que la formule définisse un projecteur d'image $X_V$.

Soit $U$ l'application orthogonale définie par $U\varepsilon_i=f_i$. L'égalité $P(f_i)=v_i$ équivaut à $\langle p,f_i\rangle=a_i$. Pour la famille entière, cela revient à

$$
Ua=p
$$

On doit ainsi avoir $\lVert p\rVert=\rho$. Réciproquement, pour un vecteur $p$ satisfaisant la condition de norme et $\langle p,u\rangle=1$, la prescription $a\mapsto p$ définit une isométrie entre les droites engendrées. Ses prolongements orthogonaux correspondent exactement aux isométries surjectives de $a^\perp$ sur $p^\perp$.

Écrivons $p=u+w$ avec $w\in u^\perp$. Par orthogonalité,

$$
\lVert w\rVert^2=s-1
$$

En dimension deux, le sous-espace $u^\perp$ est une droite. L'équation a zéro, une ou deux solutions selon que $s<1$, $s=1$ ou $s>1$.

Pour chaque $w$ obtenu, il y a exactement deux isométries de la droite $a^\perp$ sur la droite $p^\perp$. Chaque couple $(w,U)$ détermine un couple solution distinct.

**En dimension deux, il y a zéro solution si $s<1$, deux si $s=1$ et quatre si $s>1$.**

### Q3

#### Solution

Le paramétrage de Q2 reste valable. Comme $u^\perp$ est de dimension $n-1$, l'équation $\lVert w\rVert^2=s-1$ y est réalisable exactement lorsque

$$
\boxed{\sum_{i=1}^n\lVert v_i\rVert^2\ge 1}
$$

Pour $s=1$, on a $w=0$. Pour $s>1$, on choisit un vecteur unitaire $t\in u^\perp$ et l'on prend

$$
w=\sqrt{s-1}\,t
$$

Après choix d'une base orthonormée de $u^\perp$, ce paramètre décrit $S^{n-2}$.

Pour expliciter le choix de $U$, complétons $a/\rho$ et $u$ en deux bases orthonormées. Soit $L$ l'application orthogonale qui envoie la première base sur la seconde.

Pour chaque $p=u+w$, posons $z=p/\rho$ et $b=(u+z)/\lVert u+z\rVert$. Comme $\langle z,u\rangle=1/\rho>0$, le vecteur $b$ est défini. L'application

$$
H_z(x)=2\langle b,x\rangle b-x
$$

est orthogonale, car elle fixe $\mathbb R b$ et change le signe sur $b^\perp$. De plus, $\lVert u+z\rVert^2=2(1+\langle u,z\rangle)$ donne $H_z u=z$. Par conséquent $H_zLa=p$.

Toutes les applications orthogonales envoyant $a$ sur $p$ sont alors

$$
U=H_zL(I_{\mathbb R a}\oplus R)
$$

où $R$ parcourt le groupe orthogonal de $a^\perp$. En effet, $(H_zL)^{-1}U$ fixe $a$ et laisse $a^\perp$ stable.

On obtient la base par $f_i=U\varepsilon_i$ et le projecteur par $P(x)=\langle p,x\rangle u$.

**Pour $s=1$, les solutions sont en bijection avec $\mathrm O(\mathbb R^{n-1})$. Pour $s>1$, elles sont en bijection avec $S^{n-2}\times\mathrm O(\mathbb R^{n-1})$. Pour $s<1$, il n'y a aucune solution.**

## Partie II — Produits avec l'adjoint

### Q4

#### Solution

**a)** Pour tout $x$,

$$
\langle A^*Ax,x\rangle=\lVert Ax\rVert^2
$$

donc $\ker(A^*A)\subseteq\ker A$. L'autre inclusion découle de la composition. En appliquant cette égalité à $A^*$, on obtient $\ker(AA^*)=\ker A^*$.

L'orthogonal de l'image d'un endomorphisme est le noyau de son adjoint. Les images de $AA^*$ et de $A$ ont donc le même orthogonal.

$$
\boxed{\ker(A^*A)=\ker A}
$$

$$
\boxed{\operatorname{Im}(AA^*)=\operatorname{Im}A}
$$

**b)** Fixons $\lambda\ne 0$. Par associativité du produit, on a

$$
A(A^*A)=(AA^*)A
$$

Ainsi $A$ envoie l'espace propre de $A^*A$ dans celui de $AA^*$ pour la valeur propre considérée. La relation adjointe montre que $A^*$ envoie le second espace dans le premier.

Sur ces sous-espaces, les deux restrictions de $A$ et de $\lambda^{-1}A^*$ sont inverses l'une de l'autre. En effet, leurs compositions font intervenir $A^*A$ et $AA^*$, qui agissent par multiplication par $\lambda$ sur leurs espaces propres respectifs.

En outre, d'après a) et le théorème du rang,

$$
\dim\ker(AA^*)=n-\dim\operatorname{Im}A
$$

$$
\dim\ker(A^*A)=n-\dim\operatorname{Im}A
$$

Les deux produits étant autoadjoints, ils sont diagonalisables. **Ils ont les mêmes valeurs propres, avec les mêmes multiplicités.**

### Q5

#### Solution

**a)** L'hypothèse $AA^*=BB^*$ donne pour tout $x$

$$
\lVert A^*x\rVert^2=\lVert B^*x\rVert^2
$$

Les applications $A^*$ et $B^*$ ont donc même noyau. La correspondance

$$
U_0(A^*x)=B^*x
$$

définit une isométrie linéaire surjective de $\operatorname{Im}A^*$ sur $\operatorname{Im}B^*$. Comme ces images ont même dimension, on peut la prolonger en une application orthogonale $U$ en choisissant une isométrie surjective entre leurs orthogonaux. On a alors $UA^*=B^*$, d'où $AU^*=B$ en prenant l'adjoint.

$$
\boxed{A=BU}
$$

**b)** Réciproquement, si $U$ est orthogonale et $A=BU$, on prend l'adjoint de l'égalité. En composant à gauche par $U$, on obtient $UA^*=B^*$. La restriction de $U$ à $\operatorname{Im}A^*$ est ainsi fixée.

L'orthogonal de $\operatorname{Im}A^*$ est $\ker A$. Celui de $\operatorname{Im}B^*$ est $\ker B$.

**Tous les $U$ cherchés sont les prolongements de $U_0$ par une isométrie surjective arbitraire $\ker A\to\ker B$.**

Si le noyau est non nul, une telle isométrie et son opposée donnent des prolongements distincts. **L'unicité équivaut à l'inversibilité de $A$, ou, de façon équivalente, à celle de $B$.**

## Partie III — Résolution générale

### Q6

#### Solution

Soit $E=(e_1,\ldots,e_n)$ une base orthonormée et $A=A_{V,E}$. Par définition de l'adjoint, la coordonnée de $A^*x$ sur $e_i$ est $\langle x,Ae_i\rangle$. Comme $Ae_i=v_i$, on obtient

$$
A^*x=\sum_{i=1}^n\langle v_i,x\rangle e_i
$$

En appliquant $A$, on trouve l'expression indépendante de $E$

$$
\boxed{T_V x=\sum_{i=1}^n\langle v_i,x\rangle v_i}
$$

L'endomorphisme $T_V=AA^*$ est autoadjoint positif. Par Q4 a), son image est $X_V$ et son noyau est $X_V^\perp$.

### Q7

#### Solution

Si $(F,P)$ est solution, $P=A_{V,F}$. L'indépendance établie en Q6 entraîne $T_V=PP^*$.

Réciproquement, soit $P$ idempotent avec $T_V=PP^*$. Fixons une base orthonormée $E$ et posons $A=A_{V,E}$.

Comme $AA^*=PP^*$, Q5 fournit un automorphisme orthogonal $U$ tel que $A=PU$.

En prenant $f_i=Ue_i$, on obtient une base orthonormée $F$. Comme $PU=A$, on a $P(f_i)=v_i$ pour tout $i$.

**Le problème admet donc des solutions si et seulement si $T_V=PP^*$ pour un endomorphisme idempotent $P$.**

### Q8

#### Solution

Dans le cas de rang un, reprenons le vecteur unitaire $u\in X_V$ et le réel $s=\sum_i\lVert v_i\rVert^2$. Si $\pi_{X_V}$ désigne la projection orthogonale sur $X_V$, Q6 donne

$$
T_V=s\,\pi_{X_V}
$$

Pour $PP^*=T_V$, l'image de $P$ doit être $X_V$ d'après Q4 a). Tout projecteur sur cette droite s'écrit $P(x)=\langle u+w,x\rangle u$ avec $w\in u^\perp$. Son adjoint est donné par $P^*(x)=\langle u,x\rangle(u+w)$, de sorte que

$$
PP^*=(1+\lVert w\rVert^2)\,\pi_{X_V}
$$

L'équation de Q7 se ramène donc à $\lVert w\rVert^2=s-1$. Pour $n\ge 2$, en particulier dans le cas de Q3, $u^\perp$ contient un vecteur unitaire et cette équation est réalisable exactement lorsque

$$
\boxed{\sum_{i=1}^n\lVert v_i\rVert^2\ge 1}
$$

### Q9

#### Solution

**a)** Posons $X=X_V$, $Y=X^\perp$ et $d=d_V$. Par Q4 a), l'équation $PP^*=T_V$ impose $\operatorname{Im}P=X$.

Tout projecteur d'image $X$ fixe $X$. Sa restriction à $Y$ est une application linéaire $C:Y\to X$. Dans la décomposition orthogonale $X\oplus Y$, on obtient

$$
P=\begin{pmatrix} I_X & C \\ 0 & 0 \end{pmatrix}
$$

Réciproquement, tout endomorphisme de cette forme est idempotent et a pour image $X$. Le calcul donne

$$
PP^*=\begin{pmatrix} I_X+CC^* & 0 \\ 0 & 0 \end{pmatrix}
$$

Notons $T_X=T_V|_X$. C'est un endomorphisme de $X$, autoadjoint, dont les valeurs propres sont précisément les valeurs propres strictement positives de $T_V$ avec leurs multiplicités. La condition $PP^*=T_V$ équivaut à

$$
T_X-I_X=CC^*
$$

Le membre de droite est positif et de rang au plus $\dim Y=n-d$. Toute valeur propre positive de $T_V$ est donc au moins égale à $1$. De plus, le nombre $r$ de celles strictement supérieures à $1$ est au plus $n-d$, avec multiplicité.

Réciproquement, supposons ces deux conditions vérifiées. Choisissons une base orthonormée $(x_1,\ldots,x_d)$ de $X$ formée de vecteurs propres de $T_X$.

Notons $\lambda_i$ la valeur propre associée à $x_i$. Les $r$ premières sont choisies strictement supérieures à $1$.

Puisque $r\le \dim Y$, on peut choisir une famille orthonormée $(y_1,\ldots,y_r)$ de $Y$. Définissons $C:Y\to X$ par

$$
C(y)=\sum_{i=1}^r \sqrt{\lambda_i-1}\,\langle y_i,y\rangle x_i
$$

L'adjoint envoie $x_i$ sur $\sqrt{\lambda_i-1}\,y_i$ si $i\le r$ et sur le vecteur nul sinon.

L'orthonormalité des $y_i$ donne $CC^*x_i=(\lambda_i-1)x_i$ pour tout $i$, ce qui fournit le projecteur voulu. On conclut par Q7.

**Toutes les valeurs propres non nulles de $T_V$ doivent être au moins égales à $1$. Il doit y en avoir au plus $n-d_V$ strictement supérieures à $1$, avec multiplicité. Ces deux conditions sont suffisantes.**

**b)** Lorsque le critère est vérifié, gardons la base spectrale de $X$ fixée. Pour toute solution $C$ de $CC^*=T_X-I_X$, on a

$$
\langle C^*x_i,C^*x_j\rangle=(\lambda_i-1)\delta_{ij}
$$

Ainsi $C^*x_i=0$ pour $i>r$. Les $C^*x_i/\sqrt{\lambda_i-1}$ pour $i\le r$ forment une famille orthonormée de $Y$.

Cela montre que la construction de a) donne tous les projecteurs possibles, avec une unique famille $(y_i)$ pour chacun. Si $r=0$, la famille est vide et le seul projecteur possible est la projection orthogonale sur $X$.

Fixons une base orthonormée $E=(e_i)$ de $\mathbb R^n$ et posons $A=A_{V,E}$. Pour chaque projecteur $P$ obtenu, Q5 montre que les applications orthogonales $U$ telles que $A=PU$ sont obtenues en prolongeant

$$
U_0(A^*x)=P^*x
$$

par une isométrie surjective $\ker A\to\ker P$ arbitraire. Les deux noyaux ont dimension $n-d$. On prend alors

$$
\boxed{F=(Ue_1,\ldots,Ue_n)}
$$

On retrouve $C$ en restreignant $P$ à $Y$. L'application $U$ est déterminée par l'image de la base $E$, qui est $F$.

**Les solutions sont donc exactement les couples obtenus en choisissant la famille orthonormée de $Y$ puis le prolongement orthogonal propre à ce $P$.**

## Bilan

Le produit $A_{V,E}A_{V,E}^*$ élimine le choix initial de la base orthonormée. La décomposition $X_V\oplus X_V^\perp$ ramène ensuite l'équation à la recherche d'un facteur $C$ vérifiant $CC^*=T_V|_{X_V}-I_{X_V}$. Le spectre donne à la fois sa positivité et son rang, puis les isométries entre noyaux déterminent les bases associées à chaque projecteur.

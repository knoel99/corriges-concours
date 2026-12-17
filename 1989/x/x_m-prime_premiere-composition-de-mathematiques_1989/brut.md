# X-ENS M prime — Première composition de mathématiques 1989 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette composition de quatre heures étudie la distance entre deux projecteurs orthogonaux. La partie I compare deux normes sur les endomorphismes. La partie II relie proximité, égalité des rangs et isométries entre les images. La partie III détermine les distances extrêmes à rangs fixés et étudie la diagonalisation du produit. Les douze questions suivent l’énoncé de l’option M′.

On note $I$ l’identité de l’espace euclidien réel $E$ de dimension $n\ge 2$. Dans l’algèbre $\mathcal L$ de ses endomorphismes, le produit $ab$ désigne $a\circ b$. On écrit $\|a\|_{\mathrm{op}}$ pour la norme à trois barres du sujet et $|a|$ pour la norme issue de la trace.

## Partie I — Deux normes sur les endomorphismes

### Q1

#### Solution

**a.** Dans une base orthonormée $(e_i)$ de $E$, la définition de l’adjoint donne

$$
\begin{aligned}
(a\mid b)&=\operatorname{tr}(a^*b)\\
&=\sum_{i=1}^n\langle ae_i,be_i\rangle.
\end{aligned}
$$

Cette forme est bilinéaire et symétrique. Sur la diagonale, on trouve

$$
\boxed{|a|^2=\sum_{i=1}^n\|ae_i\|^2}.
$$

Cette somme est positive ou nulle et ne s’annule que si $a$ annule une base, donc si $a=0$. Il s’agit bien d’un **produit scalaire**.

**b.** Par cyclicité de la trace,

$$
\begin{aligned}
|a^*|^2&=\operatorname{tr}(aa^*)\\
&=\operatorname{tr}(a^*a).
\end{aligned}
$$

Ainsi $\boxed{|a^*|=|a|}$.

**c.** Posons $u_i=a^*e_i$ et $v_j=be_j$. La coordonnée de $abe_j$ suivant $e_i$ vaut $\langle u_i,v_j\rangle$ par définition de l’adjoint. En sommant les carrés des coordonnées, puis en appliquant Cauchy-Schwarz, on obtient

$$
\begin{aligned}
|ab|^2&=\sum_{i,j}\langle u_i,v_j\rangle^2\\
&\le \sum_{i,j}\|u_i\|^2\|v_j\|^2\\
&=|a^*|^2|b|^2.
\end{aligned}
$$

Par conséquent $\boxed{|ab|\le |a|\,|b|}$.

**d.** Si $a=0$ ou $b=0$, il y a égalité. Sinon, chaque famille contient un vecteur non nul. Comme les écarts dans les inégalités de Cauchy-Schwarz sont positifs ou nuls, l’égalité de la somme impose la colinéarité de chaque $u_i$ avec chaque $v_j$.

Un $u_i$ non nul engendre alors une droite qui contient tous les $v_j$. L’un de ces derniers est non nul et impose à tous les $u_i$ d’appartenir à cette droite. Réciproquement, si les deux familles sont portées par une même droite, il y a égalité terme à terme.

Ces deux familles engendrent respectivement les images de $a^*$ et de $b$. **Pour deux facteurs non nuls, il y a donc égalité si et seulement si $\operatorname{Im} b$ et $\operatorname{Im} a^*$ sont une même droite.** Cette droite est $(\ker a)^\perp$.

### Q2

#### Solution

**a.** L’endomorphisme $a^*a$ est symétrique et $\langle a^*ax,x\rangle=\|ax\|^2$. Ses valeurs propres $\lambda_1,\ldots,\lambda_n$, comptées avec multiplicité, sont positives ou nulles. Dans une base orthonormée propre, on a

$$
\|ax\|^2=\sum_{i=1}^n\lambda_i x_i^2.
$$

Pour $x$ unitaire, ce nombre est majoré par la plus grande valeur propre, atteinte sur un vecteur propre unitaire associé. La trace fournit l’autre norme. Ainsi

$$
\boxed{|a|=\sqrt{\sum_{i=1}^n\lambda_i}}
$$

$$
\boxed{\|a\|_{\mathrm{op}}=\sqrt{\max_i\lambda_i}}.
$$

**b.** La somme des valeurs propres est au moins égale à leur maximum et au plus égale à $n$ fois ce maximum. Il vient

$$
\begin{aligned}
\|a\|_{\mathrm{op}}&\le |a|,\\
\|a\|_{\mathrm{op}}&\ge \frac{|a|}{\sqrt n}.
\end{aligned}
$$

Pour $a=I$, les deux normes valent respectivement $1$ et $\sqrt n$. Le plus grand coefficient possible est donc $\boxed{K=1/\sqrt n}$.

**c.** Dans une base orthonormée, prenons $a_t$ de matrice diagonale $\operatorname{diag}(1,t,\ldots,t)$ pour $t\in[0,1]$. On a

$$
\frac{\|a_t\|_{\mathrm{op}}}{|a_t|}=\frac{1}{\sqrt{1+(n-1)t^2}}.
$$

Cette fonction continue décroît de $1$ à $K$. **Tout le segment $[K,1]$ est parcouru.**

### Q3

#### Solution

**a.** Pour tout vecteur $z$, l’inégalité de Cauchy-Schwarz donne

$$
\max_{y\in S}|\langle z,y\rangle|=\|z\|.
$$

La borne est atteinte pour $y=z/\|z\|$ si $z\ne 0$, et en tout point de la sphère unité $S$ sinon. Ainsi

$$
\begin{aligned}
\|a\|_{\mathrm{op}}&=\sup_{x,y\in S}|\langle ax,y\rangle|\\
&=\sup_{x,y\in S}|\langle x,a^*y\rangle|\\
&=\|a^*\|_{\mathrm{op}}.
\end{aligned}
$$

**b.** Par homogénéité, la définition de la norme d’opérateur donne $\|az\|\le\|a\|_{\mathrm{op}}\|z\|$ pour tout vecteur $z$. D’après Q1.a,

$$
\begin{aligned}
|ab|^2&=\sum_i\|a(be_i)\|^2\\
&\le \|a\|_{\mathrm{op}}^2|b|^2.
\end{aligned}
$$

En appliquant cette majoration à $b^*a^*$ et en utilisant Q1.b et Q3.a, on obtient les deux comparaisons

$$
\boxed{|ab|\le \|a\|_{\mathrm{op}}\,|b|}
$$

$$
\boxed{|ab|\le |a|\,\|b\|_{\mathrm{op}}}.
$$

## Partie II — Projecteurs orthogonaux et isométries

On note $\mathcal P$ l’ensemble des projecteurs orthogonaux. Pour $f,g\in\mathcal P$, on pose $U=\operatorname{Im} f$ et $V=\operatorname{Im} g$. Leurs dimensions respectives sont notées $p$ et $q$.

### Q4

#### Solution

**a.** Dans une base orthonormée adaptée à son image et à l’orthogonal de celle-ci, un projecteur orthogonal a une matrice diagonale à coefficients dans $\{0,1\}$. Il vérifie

$$
\begin{aligned}
f^2&=f,\\
f^*&=f.
\end{aligned}
$$

Réciproquement, la première relation donne la décomposition $x=fx+(x-fx)$ en un élément de l’image et un élément du noyau. Leur intersection est nulle puisque $f$ fixe tout vecteur de son image. La seconde relation rend ces espaces orthogonaux, car $\langle fx,y\rangle=\langle x,fy\rangle$ s’annule pour $y\in\ker f$. **Les deux relations sont nécessaires et suffisantes.**

**b.** Pour $f\in\mathcal P$, on a $f^*f=f$. La matrice précédente donne $\operatorname{tr} f=p$, donc $|f|=\sqrt p$. Tous les rangs se réalisent par projection sur des sous-espaces engendrés par des vecteurs d’une base orthonormée. L’ensemble demandé est

$$
\boxed{\{0,1,\sqrt 2,\ldots,\sqrt n\}}.
$$

### Q5

#### Solution

Soient $u,v$ des vecteurs unitaires directeurs de $U,V$ tels que $\langle u,v\rangle=\cos\alpha$. Dans une base orthonormée de premier vecteur $u$, tous les autres vecteurs sont annulés par $f$. Comme $gu=\langle v,u\rangle v$, la somme de Q1.a donne

$$
\begin{aligned}
(f\mid g)&=\langle u,gu\rangle\\
&=\cos^2\alpha.
\end{aligned}
$$

Les deux projecteurs sont de norme $1$. Par développement du carré, $|f-g|^2=2-2\cos^2\alpha$. Comme le sinus est positif ou nul sur l’intervalle donné,

$$
\boxed{|f-g|=\sqrt 2\sin\alpha}.
$$

### Q6

#### Solution

**a.** Supposons $|f-g|<1$. Pour $x\in\ker(gf)$, posons $y=fx$. Alors $fy=y$ et $gy=0$. Par Q2.b,

$$
\begin{aligned}
\|fx\|&=\|(f-g)y\|\\
&\le |f-g|\,\|fx\|.
\end{aligned}
$$

L’hypothèse impose $fx=0$. Or tout $y\in U\cap\ker g$ s’écrit $fx$ avec $x\in\ker(gf)$. Donc $\boxed{U\cap\ker g=\{0\}}$.

**b.** La somme directe précédente donne $p+n-q\le n$, soit $p\le q$. En échangeant les deux projecteurs, on obtient $q\le p$ et $V\cap\ker f=\{0\}$. Ainsi **les rangs sont égaux** et les deux sommes directes sont de dimension $n$.

$$
\begin{aligned}
E&=U\oplus\ker g,\\
E&=V\oplus\ker f.
\end{aligned}
$$

**c.** En dimension trois, les hypothèses $f\ne 0$ et $f\ne I$ laissent les rangs un et deux. Pour deux droites, Q5 donne $\sin\alpha<1/\sqrt 2$. Pour deux plans, on applique Q5 aux projecteurs sur leurs droites normales puisque

$$
|(I-f)-(I-g)|=|f-g|.
$$

Dans les deux cas, le sinus est strictement croissant sur $[0,\pi/2]$. La condition équivaut donc à ce que **les images soient de même dimension et forment un angle non orienté strictement inférieur à $\pi/4$**.

### Q7

#### Solution

**a. Non.** Deux projecteurs sur des droites orthogonales sont de rang un et leur distance vaut $\sqrt 2$ d’après Q5.

**b.** Soit $u$ l’application envoyant une base orthonormée adaptée à $U\oplus U^\perp$ sur une autre adaptée à $V\oplus V^\perp$, dans cet ordre. Elle est orthogonale puisqu’elle transforme une base orthonormée en une base orthonormée. Comme $p=q$, elle envoie $U$ sur $V$ et les orthogonaux l’un sur l’autre. Le conjugué $ufu^{-1}$ fixe $V$ et annule $V^\perp$. Ainsi

$$
\boxed{g=ufu^{-1}}.
$$

**c.** L’endomorphisme $a=uf$ s’annule sur $\ker f$. Sur $U$, il coïncide avec $u$ et réalise donc une isométrie sur $V$. Son adjoint $a^*=fu^{-1}$ s’annule sur $\ker g$ et coïncide sur $V$ avec **l’isométrie inverse**.

**d.** En utilisant $u^*u=I$ et $f^2=f$, on trouve

$$
\begin{aligned}
a^*a&=fu^*uf\\
&=f,\\
aa^*&=uf^2u^{-1}\\
&=g.
\end{aligned}
$$

### Q8

#### Solution

**a.** Supposons $E=U\oplus\ker g$ et posons $s=I-f+fgf$. Cet endomorphisme est symétrique. Puisque $I-f$ et $g$ sont des projecteurs orthogonaux,

$$
\begin{aligned}
\langle sx,x\rangle&=\|(I-f)x\|^2+\|gfx\|^2\\
&\le \|(I-f)x\|^2+\|fx\|^2\\
&=\|x\|^2.
\end{aligned}
$$

Si la première somme est nulle, alors $x=fx$ et $gx=0$, d’où $x=0$ par somme directe. En appliquant cet encadrement aux vecteurs propres unitaires, on obtient $\boxed{\operatorname{Sp}(s)\subset ]0,1]}$.

**b.** D’après le théorème spectral, $E$ est somme orthogonale des espaces propres $E_\lambda(s)$. Sur chacun d’eux, définissons $t$ par

$$
t_{\mid E_\lambda(s)}=\sqrt\lambda\, I_{E_\lambda(s)}.
$$

Dans une base orthonormée propre de $s$, la matrice de $t$ est diagonale à coefficients strictement positifs. Ainsi **$t$ est symétrique, inversible, à valeurs propres positives et $t^2=s$**.

**c.** Toute autre solution $r$ commute avec son carré $s$. Elle préserve donc chaque $E_\lambda(s)$. Sa restriction à cet espace est symétrique et ses valeurs propres sont positives, de carré $\lambda$. Le théorème spectral impose que cette restriction soit l’homothétie de rapport $\sqrt\lambda$. Ainsi $r=t$ et **la solution est unique**.

**d.** Sur $\ker f$, on a $sx=x$, donc $t^{-1}x=x$ par construction. Pour $z\in U$ et $x\in\ker f$, la symétrie de l’inverse donne

$$
\begin{aligned}
\langle t^{-1}z,x\rangle&=\langle z,t^{-1}x\rangle\\
&=\langle z,x\rangle\\
&=0.
\end{aligned}
$$

Ainsi $U$ est stable par $t^{-1}$. Les deux composés agissent comme l’inverse sur l’image et sont nuls sur le noyau de $f$, d’où

$$
\boxed{t^{-1}f=ft^{-1}}.
$$

**e.** Pour $b=gt^{-1}f$, on a $b^*=ft^{-1}g$. Comme $fgf=sf$ et que $t^{-1}$ commute avec $f$,

$$
\begin{aligned}
b^*b&=ft^{-1}gt^{-1}f\\
&=t^{-1}(fgf)t^{-1}\\
&=t^{-1}st^{-1}f\\
&=f.
\end{aligned}
$$

Ainsi $\|bx\|^2=\langle fx,x\rangle$, soit $\|bx\|^2=\|fx\|^2$. L’application $b$ est nulle sur $\ker f$ et isométrique sur $U$. Son image est contenue dans $V$. L’hypothèse de supplémentarité donne $p=q$, donc $b(U)=V$.

Son adjoint est nul sur $V^\perp$ et, pour $x\in U$, on a $b^*bx=x$. Il induit donc sur $V$ l’isométrie inverse, **comme en Q7.c**. Par suite $bb^*$ fixe $V$ et annule $V^\perp$. Finalement

$$
\boxed{b^*b=f}
$$

$$
\boxed{bb^*=g}.
$$

## Partie III — Produit de projecteurs et distances extrêmes

### Q9

#### Solution

**a.** L’image de $fg$ est contenue dans $U$. Notons $h$ la restriction de ce produit à $U$. Comme $f$ fixe ce sous-espace point par point, $h$ y coïncide avec $fgf$. Elle est donc symétrique et, pour $x\in U$,

$$
\begin{aligned}
\langle hx,x\rangle&=\|gx\|^2\\
&\le \|x\|^2.
\end{aligned}
$$

Les valeurs propres de $h$ sont donc dans $[0,1]$. Dans une base adaptée à $U\oplus U^\perp$, la matrice de $fg$ est triangulaire par blocs, de blocs diagonaux la matrice de $h$ et le bloc nul. On a donc $\chi_{fg}(X)=X^{n-p}\chi_h(X)$ et

$$
\boxed{\operatorname{Sp}(fg)\subset[0,1]}.
$$

**b. Oui.** Pour $\lambda\in[0,1]$, choisissons deux vecteurs orthonormés $e_1,e_2$ et posons

$$
v=\sqrt\lambda\,e_1+\sqrt{1-\lambda}\,e_2.
$$

Ce vecteur est unitaire. Prenons pour $f$ le projecteur orthogonal sur la droite dirigée par $e_1$. Prenons pour $g$ celui sur la droite dirigée par $v$. Les deux projections successives donnent

$$
\begin{aligned}
ge_1&=\sqrt\lambda\,v,\\
fge_1&=\sqrt\lambda\,fv\\
&=\lambda e_1.
\end{aligned}
$$

Comme $e_1$ est non nul, **toute valeur du segment est réalisable**, y compris aux deux bornes.

**c.** On développe le carré dans le produit scalaire de Q1. Avec la symétrie de $f$ et Q4.b, on a

$$
\begin{aligned}
|f-g|^2&=|f|^2+|g|^2-2(f\mid g)\\
&=p+q-2\operatorname{tr}(f^*g).
\end{aligned}
$$

On en déduit

$$
\boxed{|f-g|^2=p+q-2\operatorname{tr}(fg)}.
$$

**d.** Si $fg=gf$, alors $(fg)^*=fg$ et $(fg)^2=fg$. Son image est contenue dans $U$ et $V$, et tout élément de leur intersection est fixé. Ainsi **$fg$ est le projecteur orthogonal sur $U\cap V$**. Son noyau est

$$
\begin{aligned}
\ker(fg)&=(U\cap V)^\perp\\
&=U^\perp+V^\perp.
\end{aligned}
$$

Posons $m=\dim(U\cap V)$. La valeur $1$ a pour multiplicité $m$. La valeur $0$ a pour multiplicité $n-m$. Une multiplicité nulle signifie l’absence de la valeur propre. La trace vaut $m$, donc

$$
\boxed{|f-g|^2=p+q-2m}.
$$

### Q10

#### Solution

**a.** D’après Q4, l’ensemble $\mathcal P_p$ des projecteurs orthogonaux de rang $p$ est défini par les trois équations

$$
\begin{aligned}
f^2-f&=0,\\
f^*-f&=0,\\
\operatorname{tr} f&=p.
\end{aligned}
$$

Leurs membres de gauche sont polynomiaux dans les coefficients de la matrice en base orthonormée, donc continus. L’ensemble est fermé dans $\mathcal L$ et borné puisque $|f|=\sqrt p$. En dimension finie, il est donc **compact pour toute norme**, par équivalence des normes.

**b.** Fixons $g\in\mathcal P_q$ et posons $\delta(f)=|f-g|$. Pour tout $f\in\mathcal P_p$, la cyclicité de la trace donne

$$
\begin{aligned}
|(I-g)f|^2&=\operatorname{tr}(f(I-g)f)\\
&=p-\operatorname{tr}(fg),\\
|(I-f)g|^2&=q-\operatorname{tr}(fg).
\end{aligned}
$$

La trace de $fg$ est donc au plus $\min(p,q)$. D’après Q9.c, on a $\delta(f)^2\ge |p-q|$. Il y a égalité exactement lorsque l’image de plus petite dimension est incluse dans l’autre.

- Si $p\le q$, il faut et il suffit que $(I-g)f=0$. Cela signifie $U\subseteq V$, ou encore $\ker g\subseteq\ker f$.
- Si $p\ge q$, il faut et il suffit que $(I-f)g=0$. Cela signifie $V\subseteq U$, ou encore $\ker f\subseteq\ker g$.

On réalise la première position en choisissant dans $V$ un sous-espace de dimension $p$. Pour la seconde, on complète une base de $V$ jusqu’à $p$ vecteurs indépendants. Dans le premier cas $gf=f$ et dans le second $fg=g$. Le passage à l’adjoint donne la commutation dans les deux cas. Ainsi

$$
\boxed{\min_{f\in\mathcal P_p}\delta(f)=\sqrt{|p-q|}}.
$$

**c.** Le projecteur $I-g$ a pour rang $n-q$. En additionnant les identités de Q9.c pour $g$ et $I-g$, on obtient

$$
|f-g|^2+|f-(I-g)|^2=n.
$$

Le minimum précédent appliqué à $I-g$ vaut $\sqrt{|p+q-n|}$. Par ailleurs, la formule de Grassmann donne

$$
\begin{aligned}
m&=p+q-\dim(U+V)\\
&\ge p+q-n.
\end{aligned}
$$

Posons $m_0=\max(0,p+q-n)$. En distinguant le signe de $p+q-n$ dans la valeur absolue, on trouve

$$
\begin{aligned}
\max_{f\in\mathcal P_p}\delta(f)&=\sqrt{n-|p+q-n|}\\
&=\boxed{\sqrt{p+q-2m_0}}.
\end{aligned}
$$

Les positions d’égalité sont exactement les suivantes.

- Si $p+q\le n$, on a $U\subseteq\ker g$, ou encore $V\subseteq\ker f$. Les images sont orthogonales et $m=0$.
- Si $p+q\ge n$, on a $\ker g\subseteq U$, ou encore $\ker f\subseteq V$. Les noyaux sont orthogonaux et $U+V=E$, donc $m=p+q-n$.

Ces positions sont réalisables et entraînent la commutation avec $I-g$, donc avec $g$. Ainsi, **parmi les projecteurs qui commutent avec $g$, le maximum est atteint exactement pour $m=m_0$**, par Q9.d.

### Q11

#### Solution

**a.** Pour $0<q<n$, on emploie la décomposition orthogonale $V\oplus\ker g$ et les matrices du sujet

$$
G=\begin{pmatrix}I_q&0\\0&0\end{pmatrix},
$$

$$
F=\begin{pmatrix}A&B\\C&D\end{pmatrix}.
$$

La symétrie de $F$ équivaut aux trois relations

$$
\begin{aligned}
A^*&=A,\\
D^*&=D,\\
C&=B^*.
\end{aligned}
$$

Sous ces conditions, l’égalité $F^2=F$ s’écrit

$$
\begin{aligned}
A^2+BB^*&=A,\\
AB+BD&=B,\\
B^*B+D^2&=D.
\end{aligned}
$$

La relation du bloc inférieur gauche est l’adjointe de la deuxième. Par Q4.a, **ces six relations sont nécessaires et suffisantes**.

**b.** On a

$$
FG=\begin{pmatrix}A&0\\B^*&0\end{pmatrix},
$$

$$
GF=\begin{pmatrix}A&B\\0&0\end{pmatrix}.
$$

Le spectre de $FG$ est la réunion de celui de $A$ et de $\{0\}$. Comme $A$ est symétrique, ses valeurs propres sont toutes dans $\{0,1\}$ si et seulement si $A^2=A$. D’après a, cela équivaut à $BB^*=0$, donc à $\boxed{B=0}$ puisque $\langle BB^*x,x\rangle=\|B^*x\|^2$. C’est exactement la condition $\boxed{fg=gf}$.

**c. Non.** Les bornes et les conditions d’égalité de Q10 ont été établies pour tous les $f\in\mathcal P_p$. Au minimum, les images de $f$ et $g$ sont emboîtées. Au maximum, celles de $f$ et $I-g$ le sont. Ces deux situations imposent $fg=gf$.

### Q12

#### Solution

**a.** Supposons d’abord $0<q<n$. Dans les coordonnées de Q11, un couple non nul $(x,y)\in V\oplus\ker g$ est propre pour $\lambda$ si et seulement si

$$
\begin{aligned}
Ax&=\lambda x,\\
B^*x&=\lambda y.
\end{aligned}
$$

Pour $\lambda\ne 0$, les vecteurs propres sont donc exactement

$$
\boxed{\begin{pmatrix}x\\ \lambda^{-1}B^*x\end{pmatrix}}
$$

où $x$ est un vecteur propre de $A$ pour $\lambda$.

Pour $\lambda=0$, la condition $Ax=0$ implique $B^*x=0$ car

$$
\|B^*x\|^2=\langle (A-A^2)x,x\rangle.
$$

Le vecteur $y$ est libre. En identifiant $\ker A$ à un sous-espace de $V$, on a donc

$$
\ker(fg)=\ker A\oplus\ker g.
$$

Or $F$ envoie $(x,0)$ sur $(Ax,B^*x)$. Le calcul précédent montre que ce dernier couple est nul exactement lorsque $Ax=0$. On a donc $\ker A=V\cap\ker f$, d’où

$$
\boxed{\ker(fg)=(V\cap\ker f)\oplus\ker g}.
$$

Les vecteurs propres pour $0$ sont les éléments non nuls de cet espace.

Si $q=0$, le produit est nul et tout vecteur non nul est propre pour $0$. Si $q=n$, le produit est $f$. Les vecteurs non nuls de $U$ sont alors propres pour $1$, ceux de $\ker f$ pour zéro.

**b.** Pour $0<q<n$, prenons une base propre $(x_i)$ de la matrice symétrique $A$. Pour chaque indice $i$ tel que la valeur propre associée à $x_i$ soit non nulle, relevons $x_i$ par la formule de a. Pour $x_i\in\ker A$, prenons $(x_i,0)$. Notons $w_i$ les vecteurs ainsi obtenus. Adjoignons-leur les $n-q$ vecteurs $(0,y_j)$ issus d’une base de $\ker g$.

Considérons une relation linéaire

$$
\sum_{i=1}^q\alpha_i w_i+\sum_{j=1}^{n-q}\beta_j(0,y_j)=0.
$$

La projection sur $V$ donne

$$
\sum_{i=1}^q\alpha_i x_i=0.
$$

Tous les $\alpha_i$ sont donc nuls, puis tous les $\beta_j$ par indépendance des $y_j$. On obtient ainsi une base de $n$ vecteurs propres. Les cas $q=0$ et $q=n$ sont immédiats d’après a. Ainsi **$fg$ est toujours diagonalisable sur $\mathbb R$**.

## Bilan

La distance minimale vaut $\sqrt{|p-q|}$ et correspond à l’inclusion d’une image dans l’autre. La distance maximale vaut $\sqrt{n-|p+q-n|}$ et s’obtient en remplaçant la seconde image par son orthogonal dans cette condition d’inclusion. À chacun des deux extrêmes, les projecteurs commutent. En général, le produit reste diagonalisable, même lorsqu’il n’est pas symétrique.

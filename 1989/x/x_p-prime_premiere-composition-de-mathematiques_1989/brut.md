# X-ENS P prime — Première composition de mathématiques 1989 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures porte sur la distance entre deux projecteurs orthogonaux. La partie I compare deux normes sur les endomorphismes. La partie II relie la distance à la position des images et construit une isométrie entre elles. La partie III détermine les distances extrêmes à rangs fixés.

On suit la numérotation du sujet commun pour l’option P′. L’espace euclidien réel $E$ est de dimension $n\ge 2$. On note $\mathcal L$ l’espace de ses endomorphismes et $I$ l’identité.

L’adjoint de $a$ est noté $a^*$. Le produit $ab$ désigne la composée $a\circ b$. On écrit $\|a\|_{\mathrm{op}}$ pour la norme à trois barres du sujet et $|a|$ pour la norme issue de la trace.

## Partie I

### Q1

#### Solution

**a.** Fixons une base orthonormée $(e_i)$ de $E$. Notons $A,B$ les matrices respectives de $a,b$. La matrice de l’adjoint est la transposée de la matrice initiale. Ainsi

$$
\begin{aligned}
\operatorname{tr}(a^*b)&=\sum_j\langle ae_j,be_j\rangle\\
&=\sum_{i,j}A_{ij}B_{ij}.
\end{aligned}
$$

Cette somme est bilinéaire et symétrique. Pour $b=a$, elle est positive ou nulle et ne s’annule que si tous les coefficients de $A$ sont nuls, soit pour l’endomorphisme nul. **On obtient donc un produit scalaire sur $\mathcal L$**, avec

$$|a|^2=\sum_j\|ae_j\|^2.$$

**b.** La transposition permute les coefficients, donc conserve la somme de leurs carrés. Ainsi

$$\boxed{|a^*|=|a|}$$

**c.** Un coefficient du produit est la somme des produits des termes d’une ligne de $A$ par ceux d’une colonne de $B$. Par l’inégalité de Cauchy-Schwarz,

$$
(AB)_{ij}^2\le \left(\sum_k A_{ik}^2\right)\left(\sum_k B_{kj}^2\right).
$$

Le premier facteur est indépendant de $j$ et le second est indépendant de $i$. Par sommation,

$$
\begin{aligned}
|ab|^2&\le\left(\sum_{i,k} A_{ik}^2\right)\left(\sum_{k,j} B_{kj}^2\right)\\
&=|a|^2|b|^2.
\end{aligned}
$$

En prenant les racines carrées, on obtient

$$\boxed{|ab|\le |a|\,|b|}$$

### Q2

#### Solution

**a.** L’endomorphisme $a^*a$ est symétrique et positif puisque $\langle a^*ax,x\rangle=\|ax\|^2$. Notons $\lambda_1,\ldots,\lambda_n$ ses valeurs propres avec multiplicité, dans l’ordre croissant. Dans une base orthonormée propre, un vecteur unitaire de coordonnées $x_i$ vérifie

$$\|ax\|^2=\sum_i\lambda_i x_i^2.$$

Les poids $x_i^2$ ont pour somme $1$. Le maximum est donc $\lambda_n$, atteint sur un vecteur propre unitaire associé. La trace donne l’autre norme.

$$
\begin{aligned}
\boxed{|a|=\sqrt{\sum_i\lambda_i}}\\
\boxed{\|a\|_{\mathrm{op}}=\sqrt{\lambda_n}}
\end{aligned}
$$

**b.** Les valeurs propres étant positives ou nulles, leur somme est comprise entre $\lambda_n$ et $n\lambda_n$. Il vient

$$
\begin{aligned}
\|a\|_{\mathrm{op}}&\le |a|,\\
\frac{|a|}{\sqrt n}&\le \|a\|_{\mathrm{op}}.
\end{aligned}
$$

Pour $a=I$, la norme d’opérateur vaut $1$ et la norme issue de la trace vaut $\sqrt n$. La seconde borne est donc optimale.

$$\boxed{K=\frac{1}{\sqrt n}}$$

### Q3

#### Solution

**a.** Pour tout $z\in E$, le supremum de $|\langle z,y\rangle|$ sur la sphère unité vaut $\|z\|$ par Cauchy-Schwarz. Pour $z$ non nul, il est atteint en $y=z/\|z\|$. Notons $S$ cette sphère. Il en résulte

$$
\begin{aligned}
\|a\|_{\mathrm{op}}&=\sup_{(x,y)\in S^2}|\langle ax,y\rangle|\\
&=\sup_{(x,y)\in S^2}|\langle x,a^*y\rangle|\\
&=\|a^*\|_{\mathrm{op}}.
\end{aligned}
$$

**b.** Pour chaque vecteur $e_j$ d’une base orthonormée,

$$\|abe_j\|^2\le \|a\|_{\mathrm{op}}^2\|be_j\|^2.$$

En sommant sur la base et en appliquant Q1.a, on a

$$
\begin{aligned}
|ab|^2&\le\|a\|_{\mathrm{op}}^2\sum_j\|be_j\|^2\\
&=\|a\|_{\mathrm{op}}^2|b|^2.
\end{aligned}
$$

En prenant la racine carrée, il vient

$$\boxed{|ab|\le \|a\|_{\mathrm{op}}\,|b|}$$

En appliquant ce résultat à $b^*a^*$, adjoint de $ab$, et en utilisant Q1.b et Q3.a, on obtient aussi

$$\boxed{|ab|\le |a|\,\|b\|_{\mathrm{op}}}$$

## Partie II

On note $\mathcal P$ l’ensemble des projecteurs orthogonaux. Pour un couple $(f,g)$ de tels projecteurs, on pose $U=\operatorname{Im}f$ et $V=\operatorname{Im}g$.

### Q4

#### Solution

**a.** Un projecteur orthogonal agit par l’identité sur son image et par zéro sur l’orthogonal de celle-ci. Dans une base orthonormée adaptée, sa matrice est diagonale à coefficients $0$ ou $1$. Les deux conditions nécessaires sont donc

$$
\begin{aligned}
f^2&=f,\\
f^*&=f.
\end{aligned}
$$

Réciproquement, la première relation donne la décomposition de tout $x$ en $fx$ dans l’image et $x-fx$ dans le noyau. Par la seconde, si $z\in\ker f$, alors $\langle fx,z\rangle=\langle x,fz\rangle$ est nul. La décomposition est orthogonale. **Ces deux conditions caractérisent donc les projecteurs orthogonaux.**

**b.** D’après les deux conditions précédentes et la matrice diagonale obtenue en a,

$$
\begin{aligned}
|f|^2&=\operatorname{tr}(f^*f)\\
&=\operatorname{tr}(f)\\
&=\operatorname{rg}f.
\end{aligned}
$$

Tout rang de $0$ à $n$ est réalisé en projetant sur un sous-espace de la dimension voulue. Ainsi

$$\boxed{\{|f|\mid f\in\mathcal P\}=\{\sqrt{k}\mid k\in\{0,\ldots,n\}\}}$$

### Q5

#### Solution

Prenons des vecteurs unitaires $u$ et $v$ dirigeant les deux droites, orientés de sorte que $\langle u,v\rangle=\cos\alpha$. La formule de projection sur la seconde droite donne

$$gu=\langle u,v\rangle v.$$

Dans une base orthonormée commençant par $u$, seule la première composante diagonale de $fg$ peut être non nulle, car son image est contenue dans $\mathbb Ru$. Donc

$$
\begin{aligned}
\operatorname{tr}(fg)&=\langle gu,fu\rangle\\
&=\langle gu,u\rangle\\
&=\cos^2\alpha.
\end{aligned}
$$

En développant le carré de la norme de Q1 et en utilisant Q4.b,

$$
\begin{aligned}
|f-g|^2&=|f|^2+|g|^2-2\operatorname{tr}(fg)\\
&=2-2\cos^2\alpha.
\end{aligned}
$$

Comme $\alpha$ appartient à $[0,\pi/2]$,

$$\boxed{|f-g|=\sqrt 2\,\sin\alpha}$$

### Q6

#### Solution

On suppose $|f-g|<1$.

**a.** Si $x\in\ker(gf)$, alors $(f-g)fx=fx$ par idempotence de $f$. La définition de la norme d’opérateur et Q2.b donnent

$$\|fx\|\le |f-g|\,\|fx\|.$$

L’hypothèse impose donc $fx=0$, et les deux quantités comparées sont nulles. Or tout $x\in U\cap\ker g$ appartient à $\ker(gf)$ et vérifie $fx=x$. Ainsi **la somme de $U$ et de $\ker g$ est directe**.

**b.** La somme directe précédente donne $\dim U+n-\dim V\le n$. En échangeant $f$ et $g$, on obtient l’inégalité inverse entre les dimensions et la seconde somme directe. Les deux sommes ont alors dimension $n$. Ainsi

$$
\begin{aligned}
\operatorname{rg}f&=\operatorname{rg}g,\\
U\oplus\ker g&=E,\\
V\oplus\ker f&=E.
\end{aligned}
$$

**c.** En dimension trois, si $f$ est distinct du projecteur nul et de l’identité, le rang commun est $1$ ou $2$.

Pour deux droites, Q5 donne la condition $\sin\alpha<1/\sqrt 2$. Le sinus est strictement croissant sur $[0,\pi/2]$. Pour deux plans, on applique Q5 aux projecteurs $I-f$ et $I-g$ sur leurs normales, dont la différence est $g-f$.

Ainsi **les images doivent être deux droites ou deux plans faisant un angle strictement inférieur à $\pi/4$**, l’angle de deux plans étant celui de leurs normales. Réciproquement, cette condition suffit par le même calcul.

### Q7

#### Solution

**a. Non.** Les projecteurs sur deux droites orthogonales ont tous deux rang $1$ et leur distance vaut $\sqrt 2$ d’après Q5.

**b.** Les deux rangs étant égaux, choisissons des bases orthonormées adaptées respectivement à $U\oplus U^\perp$ et à $V\oplus V^\perp$. L’application $u$ envoyant la première sur la seconde dans l’ordre est orthogonale.

Elle envoie l’image de $f$ sur celle de $g$ et le noyau de l’un sur celui de l’autre. Alors $ufu^{-1}$ fixe $V$ et annule $V^\perp$, d’où

$$\boxed{g=ufu^{-1}}$$

**c.** L’endomorphisme $a=uf$ annule $\ker f$. Sur $U$, il coïncide avec $u$ et réalise donc une isométrie sur $V$. De plus

$$
\begin{aligned}
a^*&=fu^{-1}\\
&=u^{-1}g.
\end{aligned}
$$

Ainsi $a^*$ annule $\ker g$. De $V$ sur $U$, il induit l’isométrie réciproque.

**d.** En composant ces restrictions sur les deux décompositions orthogonales, on trouve

$$
\begin{aligned}
\boxed{a^*a=f}\\
\boxed{aa^*=g}
\end{aligned}
$$

### Q8

#### Solution

On suppose $U\oplus\ker g=E$ et l’on pose $s=I-f+fgf$.

**a.** L’endomorphisme $s$ est symétrique. Comme $f$ et $g$ sont des projecteurs orthogonaux,

$$
\begin{aligned}
\langle sx,x\rangle&=\|(I-f)x\|^2+\|gfx\|^2\\
&\le \|(I-f)x\|^2+\|fx\|^2\\
&=\|x\|^2.
\end{aligned}
$$

L’annulation des deux carrés de la première ligne impose $x=fx$ et $gx=0$. Ainsi $x$ appartient à $U\cap\ker g$, qui est réduit à zéro. En appliquant ces bornes aux vecteurs propres unitaires, il vient

$$\boxed{\operatorname{Sp}(s)\subset ]0,1]}$$

**b.** Dans une base orthonormée propre de $s$, remplaçons chaque valeur propre $\lambda_i$ par $\sqrt{\lambda_i}$ sur la diagonale. L’endomorphisme $t$ obtenu est symétrique, inversible, à valeurs propres strictement positives et vérifie

$$\boxed{t^2=s}$$

**d.** Pour $x\in\ker f$, on a $sx=x$, donc $(t+I)(t-I)x=0$. Puisque $t+I$ est inversible, $tx=x$ et $t^{-1}x=x$.

Pour $y\in U$ et $z\in\ker f$, la symétrie de l’inverse de $t$ donne

$$
\begin{aligned}
\langle t^{-1}y,z\rangle&=\langle y,t^{-1}z\rangle\\
&=\langle y,z\rangle\\
&=0.
\end{aligned}
$$

Ainsi $t^{-1}$ stabilise aussi l’orthogonal de $\ker f$, à savoir $U$. Comme $f$ agit par un scalaire sur chacun de ces deux sous-espaces stables,

$$\boxed{t^{-1}f=ft^{-1}}$$

**e.** Posons $b=gt^{-1}f$. Avec $g^2=g$, la commutation précédente et $fgf=sf$, on obtient

$$
\begin{aligned}
b^*b&=ft^{-1}gt^{-1}f\\
&=t^{-1}(fgf)t^{-1}\\
&=t^{-1}st^{-1}f\\
&=f.
\end{aligned}
$$

L’application $b$ annule $\ker f$ par définition. Pour $x,y$ dans $U$, on a

$$
\begin{aligned}
\langle bx,by\rangle&=\langle x,b^*by\rangle\\
&=\langle x,y\rangle.
\end{aligned}
$$

La restriction de $b$ à $U$ est donc une isométrie à valeurs dans $V$. Par l’hypothèse de supplémentarité et le théorème du rang,

$$
\begin{aligned}
\dim U&=n-\dim\ker g\\
&=\dim V.
\end{aligned}
$$

Cette isométrie est donc surjective.

Tout vecteur de $V$ s’écrit $bx$ avec $x\in U$. Alors $b^*bx=x$, donc $b^*$ induit l’isométrie réciproque.

Sur $\ker g$, l’adjoint $b^*=ft^{-1}g$ est nul. On retrouve les actions décrites en Q7.c et, en composant,

$$\boxed{bb^*=g}$$

## Partie III

On note désormais $p=\dim U$ et $q=\dim V$ les rangs respectifs des deux projecteurs.

### Q9

#### Solution

**a.** Pour $g=0$, le produit est nul. Pour $g=I$, il se réduit à $f$. Supposons donc $0<q<n$.

Sur $V$, considérons l’endomorphisme $h$ induit par $gfg$. Il est symétrique. Pour tout vecteur unitaire $x$ de $V$,

$$
\begin{aligned}
\langle hx,x\rangle&=\|fx\|^2\\
&\le 1.
\end{aligned}
$$

Ses valeurs propres sont donc réelles et comprises entre $0$ et $1$.

Le produit $fg$ annule $\ker g$. Pour $x\in V$, la composante de $fgx$ dans ce sous-espace est $hx$.

Dans une base orthonormée adaptée à la décomposition en image et noyau de $g$, la matrice de $fg$ est donc de la forme

$$\operatorname{Mat}(fg)=\begin{pmatrix}A&0\\C&0\end{pmatrix},$$

où $A$ représente $h$. La matrice étant triangulaire par blocs, son polynôme caractéristique vaut

$$\chi_{fg}(X)=X^{n-q}\chi_A(X).$$

Ainsi

$$\boxed{\operatorname{Sp}(fg)\subset[0,1]}$$

**c.** Par Q1, le produit scalaire de $f$ et $g$ vaut $\operatorname{tr}(fg)$. Le développement du carré de la distance donne donc, par Q4.b,

$$\boxed{|f-g|^2=p+q-2\operatorname{tr}(fg)}$$

**d.** Si $fg=gf$, le passage à l’adjoint conserve le produit. De plus,

$$
\begin{aligned}
(fg)^2&=f^2g^2\\
&=fg.
\end{aligned}
$$

Le produit est donc symétrique et idempotent. Son image est contenue dans $U$ et dans $V$, et tout élément de leur intersection est fixé. Ainsi **$fg$ est le projecteur orthogonal sur $U\cap V$**, de noyau

$$
\begin{aligned}
\ker(fg)&=(U\cap V)^\perp\\
&=U^\perp+V^\perp.
\end{aligned}
$$

La seconde égalité résulte du passage à l’orthogonal de la somme. Posons $m=\dim(U\cap V)$. Le produit agit par l’identité sur l’intersection et s’annule sur son orthogonal. Son polynôme caractéristique est

$$\chi_{fg}(X)=(X-1)^m X^{n-m}.$$

On retient donc $1$ si $m>0$ et $0$ si l’intersection est distincte de l’espace entier. La trace vaut $m$, d’où

$$\boxed{|f-g|^2=p+q-2m}$$

### Q10

#### Solution

**a.** L’ensemble $\mathcal P_p$ des projecteurs orthogonaux de rang $p$ est défini par les trois équations

$$
\begin{aligned}
f^2-f&=0,\\
f^*-f&=0,\\
\operatorname{tr}(f)&=p.
\end{aligned}
$$

En effet, la trace d’un projecteur est son rang. Les membres de gauche de ces équations dépendent polynomialement des coefficients de la matrice de $f$ dans une base orthonormée. Ainsi $\mathcal P_p$ est fermé. Il est borné puisque $|f|=\sqrt p$.

Toute partie fermée et bornée d’un espace normé de dimension finie est compacte, et les normes y sont équivalentes. **La compacité vaut pour toute norme sur $\mathcal L$.**

**b.** Fixons $g$ de rang $q$ et posons $\delta(f)=|f-g|$. Cette fonction continue atteint ses extrêmes sur le compact non vide $\mathcal P_p$. Posons $T=\operatorname{tr}(fg)$.

Complétons une base orthonormée $(u_1,\ldots,u_p)$ de $U$ par une base orthonormée de $\ker f$. Les vecteurs ajoutés sont orthogonaux à l’image de $fg$ et ne contribuent donc pas à la trace. En sommant sur les $p$ premiers indices, il vient

$$
\begin{aligned}
T&=\sum_i\langle gu_i,u_i\rangle\\
&=\sum_i\|gu_i\|^2\\
&\le p.
\end{aligned}
$$

Comme $\operatorname{tr}(gf)=T$, on obtient aussi $T\le q$. Minimiser $\delta$ revient par Q9.c à maximiser $T$. Pour les projecteurs qui commutent, $T$ vaut $m$.

**Premier cas, $p\le q$.** On atteint $T=p$ en choisissant $U\subseteq V$. Cette inclusion équivaut à $\ker g\subseteq\ker f$ et donne $gf=f$, puis $fg=f$ par adjonction.

Parmi les projecteurs commutant avec $g$, elle caractérise exactement le cas $m=p$. Le minimum est atteint pour chacun de ces projecteurs et vaut

$$\boxed{\min_{\mathcal P_p}\delta=\sqrt{q-p}}$$

**Second cas, $p>q$.** Prolongeons une base de $V$ en une famille libre de taille $p$. Prenons pour $U$ l’espace engendré. L’inclusion $V\subseteq U$ équivaut alors à $\ker f\subseteq\ker g$.

On a alors $fg=g$, puis $gf=g$ par adjonction, et par suite $T=q$. Parmi les projecteurs commutant avec $g$, la condition $V\subseteq U$ caractérise le cas $m=q$. On obtient

$$\boxed{\min_{\mathcal P_p}\delta=\sqrt{p-q}}$$

Pour $p=q$, le minimum nul impose $f=g$.

**c.** La formule de Grassmann donne

$$
\begin{aligned}
m&=p+q-\dim(U+V)\\
&\ge p+q-n.
\end{aligned}
$$

Puisque $m$ est aussi positif ou nul, il est minoré par

$$m_0=\max(0,p+q-n).$$

Dans la somme de Q10.b, choisissons les $m$ premiers vecteurs dans $U\cap V$. Ils contribuent chacun pour $1$ et les autres contributions sont positives ou nulles. Ainsi $T\ge m$ pour tout $f$. La Q9.c donne la borne globale

$$
\begin{aligned}
\delta(f)^2&\le p+q-2m\\
&\le p+q-2m_0.
\end{aligned}
$$

Parmi les projecteurs commutant avec $g$, la borne $T=m_0$ équivaut à $m=m_0$. En cas de commutation, $g$ stabilise $U$ puisque $g(fx)=f(gx)$. En décomposant tout vecteur de l’image du premier projecteur suivant l’image et le noyau du second, on a donc la somme orthogonale

$$U=(U\cap V)\oplus(U\cap\ker g).$$

**Si $p+q\le n$**, l’égalité $m=0$ équivaut alors à $U\subseteq\ker g$. Par orthogonalité, cela revient à $V\subseteq\ker f$. Le noyau du second projecteur est de dimension au moins $p$, donc un tel sous-espace existe. Les deux produits sont alors nuls et le maximum vaut $\sqrt{p+q}$.

**Si $p+q>n$**, l’égalité $m=p+q-n$ équivaut alors à $\dim(U\cap\ker g)=n-q$. Cela signifie $\ker g\subseteq U$ ou, de façon équivalente, $\ker f\subseteq V$.

Pour réaliser ce cas, on choisit dans $V$ un sous-espace $W$ de dimension $p+q-n$. On prend

$$U=\ker g\oplus W.$$

On a bien $\dim U=p$ et $U\cap V=W$. Le projecteur obtenu agit par l’identité sur $\ker g$ et par la projection sur $W$ dans $V$. Il commute donc avec le second projecteur.

Le maximum vaut alors $\sqrt{2n-p-q}$.

Dans les deux cas, la valeur de $m$ au maximum parmi les projecteurs commutant avec $g$ est donc $m_0$, et la borne globale est atteinte.

$$\boxed{\max_{\mathcal P_p}\delta=\sqrt{p+q-2m_0}}$$

### Q11

#### Solution

Pour $0<q<n$, dans la décomposition orthogonale $E=V\oplus\ker g$, les matrices du sujet sont

$$
\begin{aligned}
G&=\begin{pmatrix}I_q&0\\0&0\end{pmatrix},\\
F&=\begin{pmatrix}A&B\\C&D\end{pmatrix}.
\end{aligned}
$$

**a.** La symétrie de $F$ équivaut aux relations

$$
\begin{aligned}
A^*&=A,\\
D^*&=D,\\
C&=B^*.
\end{aligned}
$$

Sous ces conditions, l’idempotence équivaut à

$$
\begin{aligned}
A^2+BB^*&=A,\\
AB+BD&=B,\\
B^*B+D^2&=D.
\end{aligned}
$$

Le bloc inférieur gauche donne l’adjointe de la deuxième équation. **Ces six relations sont nécessaires et suffisantes** par Q4.a.

**b.** Les deux produits s’écrivent

$$
\begin{aligned}
FG&=\begin{pmatrix}A&0\\B^*&0\end{pmatrix},\\
GF&=\begin{pmatrix}A&B\\0&0\end{pmatrix}.
\end{aligned}
$$

Le polynôme caractéristique de $FG$ est $X^{n-q}\chi_A(X)$. Pour que ses racines appartiennent toutes à $\{0,1\}$, il faut et il suffit que $A^2=A$, puisque $A$ est symétrique.

Par Q11.a, cela équivaut à $BB^*=0$, donc à **$B=0$**, car $\langle BB^*x,x\rangle=\|B^*x\|^2$. On lit alors sur les deux produits que **$fg=gf$**.

**c.** Les valeurs propres de $A$ appartiennent à $[0,1]$ par Q9.a et leur somme vaut $T$. Le bloc $A$ représente la restriction de $gfg$ à $V$.

Au minimum de $\delta$, on a $T=\min(p,q)$. Le rang du bloc est limité par son ordre $q$ et par $p$, puisque l’application se factorise par $U$.

Le bloc étant symétrique, son rang est le nombre de valeurs propres non nulles comptées avec multiplicité. Chacune étant au plus égale à $1$, leur somme ne peut atteindre $\min(p,q)$ que si toutes les valeurs propres non nulles valent $1$.

Au maximum de $\delta$, on a $T=m_0$. Or $gfg$ fixe $U\cap V$. Cela fournit au moins $m_0$ valeurs propres égales à $1$. Comme toutes les valeurs propres sont positives ou nulles, les autres sont nulles.

Dans les deux cas Q11.b donne $fg=gf$. Si $q$ vaut $0$ ou $n$, la commutation est automatique. **Tout projecteur qui réalise un extremum commute avec $g$.**

## Bilan

La distance minimale est $\sqrt{|p-q|}$ et correspond à l’inclusion de la plus petite image dans la plus grande. La distance maximale est $\sqrt{p+q-2\max(0,p+q-n)}$. Elle correspond à des images orthogonales si $p+q\le n$ et à des noyaux orthogonaux si $p+q>n$. Tous les couples extrémaux commutent.

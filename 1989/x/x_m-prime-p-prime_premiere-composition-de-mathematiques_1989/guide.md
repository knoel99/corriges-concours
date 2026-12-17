# X M prime-P prime — Première composition de mathématiques 1989 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette composition de quatre heures étudie les normes sur les endomorphismes d'un espace euclidien réel de dimension $n\ge 2$, puis les projecteurs orthogonaux et leurs produits. La partie I compare la norme euclidienne des endomorphismes et la norme d'opérateur. La partie II relie la distance entre deux projecteurs à la géométrie de leurs images. La partie III étudie les extrema de cette distance à rangs fixés et la diagonalisation d'un produit de deux projecteurs.

Les douze questions sont traitées dans l'ordre du sujet. Les questions 1.d, 2.c, 8.c, 9.b et 12 sont réservées à l'option M′. On note $I$ l'identité, $\lvert a\rvert$ la norme définie en Q1 et $\lVert a\rVert_{\mathrm{op}}$ la norme à triples barres du sujet.

Les calculs de trace et les changements de base orthonormale reviennent d'une partie à l'autre. Q1.a, Q2.b, Q4 et Q7.b donnent des points d'appui accessibles. Les passages les plus longs sont la normalisation de $g$ sur $\operatorname{Im}f$ en Q8, les cas d'égalité de Q10 et le traitement de la valeur propre nulle en Q12. Avant d'aborder Q10, gardez sous les yeux la formule de Q9.c et la décomposition des espaces en image et noyau.

## Partie I

La partie distingue deux manières de mesurer un endomorphisme. Pour la norme euclidienne, on additionne les carrés des normes des images des vecteurs d'une base orthonormale. Pour la norme d'opérateur, on maximise la norme de l'image d'un seul vecteur unitaire.

**Rappel de cours.** Dans une base orthonormale, l'adjoint est représenté par la transposée. La trace de $a^*b$ peut donc se lire colonne par colonne. Le théorème spectral donne une base orthonormale propre pour tout endomorphisme symétrique réel. Si cet endomorphisme est positif, ses valeurs propres sont positives ou nulles, car on peut évaluer sa forme quadratique sur chacun de ses vecteurs propres.

### Q1

> [!INDICATION]
> Pour a et b, revenez à la définition de la trace en base orthonormale. La somme des termes diagonaux permet de faire apparaître des produits scalaires dans $E$.

> [!INDICATION]
> Pour c, voyez chaque coefficient de $AB$ comme le produit scalaire d'une ligne par une colonne. Sommez les inégalités de Cauchy–Schwarz après avoir élevé au carré.

> [!INDICATION]
> Pour d, repérez ce qu'impose l'égalité de deux sommes lorsque chaque terme de la première minore le terme correspondant de la seconde. Isolez d'abord le cas des facteurs nuls.

#### Solution

**a.** Dans une base orthonormale $(e_i)_{1\le i\le n}$ de $E$, on a

$$
\operatorname{tr}(a^*b)=\sum_{i=1}^n\langle a(e_i),b(e_i)\rangle .
$$

Cette expression est bilinéaire et symétrique. Pour $b=a$, elle est positive ou nulle et s'annule exactement lorsque chaque $a(e_i)$ est nul. **C'est un produit scalaire sur $\mathcal L(E)$.**

**b.** Par cyclicité de la trace, $\operatorname{tr}(aa^*)=\operatorname{tr}(a^*a)$. Ainsi

$$
\boxed{\lvert a^*\rvert=\lvert a\rvert}.
$$

**c.** Soient $A$ et $B$ les matrices de $a$ et $b$ dans la même base orthonormale. Notons $L_i$ la $i$-ième ligne de $A$ et $C_j$ la $j$-ième colonne de $B$, vues comme vecteurs de $\mathbb R^n$. Le produit matriciel donne

$$
\lvert ab\rvert^2=\sum_{i,j}(L_i\cdot C_j)^2.
$$

On applique Cauchy–Schwarz à chaque produit scalaire, puis on somme.

$$
\sum_{i,j}(L_i\cdot C_j)^2 \le\left(\sum_i\lVert L_i\rVert^2\right)\left(\sum_j\lVert C_j\rVert^2\right).
$$

Le produit de droite vaut $\lvert a\rvert^2\lvert b\rvert^2$, d'où

$$
\boxed{\lvert ab\rvert\le\lvert a\rvert\lvert b\rvert}.
$$

**d (M′).** Si l'un des facteurs est nul, l'égalité est acquise. Sinon, chaque défaut dans l'inégalité de Cauchy–Schwarz est positif ou nul. Leur somme est nulle exactement lorsque chaque couple formé d'une ligne et d'une colonne non nulles est colinéaire. En fixant une ligne et une colonne non nulles, on en déduit que toutes les lignes de $A$ et toutes les colonnes de $B$ sont contenues dans une même droite. Elles engendrent respectivement les images de $a^*$ et de $b$. Réciproquement, si ces images coïncident et sont de dimension un, toutes les inégalités sont des égalités.

**L'égalité a lieu si l'un des facteurs est nul, ou si $\operatorname{Im}a^*$ et $\operatorname{Im}b$ sont une même droite.**

> [!METHODE]
> Pour chercher l'égalité dans une somme d'inégalités, introduisez les écarts terme à terme. Dans Q1.d, une ligne et une colonne non nulles permettent de transmettre une direction commune à toutes les lignes et colonnes utiles. Les colonnes proviennent de $b$, tandis que les lignes de la matrice de $a$ deviennent les colonnes de celle de $a^*$. L'ordre des facteurs explique ainsi quelles images interviennent.

### Q2

> [!INDICATION]
> Diagonalisez $a^*a$ dans une base orthonormale et exprimez-y $\lVert a(x)\rVert^2$ pour un vecteur unitaire.

> [!INDICATION]
> Pour b, comparez la plus grande valeur propre à la somme des valeurs propres. Cherchez un exemple où les valeurs propres sont toutes égales pour tester l'optimalité.

> [!INDICATION]
> Pour c, faites varier les coefficients diagonaux entre une matrice de rang un et l'identité, en gardant un même coefficient maximal. Cherchez alors quel théorème d'analyse permet de couvrir les valeurs intermédiaires.

#### Solution

**a.** L'endomorphisme $a^*a$ est symétrique positif puisque $\langle a^*a(x),x\rangle=\lVert a(x)\rVert^2$. Soient $\lambda_1,\ldots,\lambda_n$ ses valeurs propres comptées avec multiplicité, et $\lambda_{\max}$ la plus grande. Dans une base orthonormale propre, pour un vecteur unitaire de coordonnées $x_i$, le carré de la norme de son image est $\sum_i\lambda_i x_i^2$. Ce carré est majoré par $\lambda_{\max}$, borne atteinte sur un vecteur propre unitaire associé. La trace donne l'autre norme.

$$
\boxed{\lvert a\rvert=\sqrt{\sum_{i=1}^n\lambda_i}}.
$$

$$
\boxed{\lVert a\rVert_{\mathrm{op}}=\sqrt{\lambda_{\max}}}.
$$

**b.** Les valeurs propres sont positives ou nulles, donc $\lambda_{\max}\le\sum_i\lambda_i$ et $\sum_i\lambda_i\le n\lambda_{\max}$. Il en résulte

$$
\frac{\lvert a\rvert}{\sqrt n}\le\lVert a\rVert_{\mathrm{op}}.
$$

$$
\lVert a\rVert_{\mathrm{op}}\le\lvert a\rvert .
$$

Pour $a=I$, la norme d'opérateur vaut $1$ et la norme euclidienne vaut $\sqrt n$. **La meilleure constante est $K=1/\sqrt n$.**

**c (M′).** Dans une base orthonormale, prenons $a_t$ de matrice diagonale $\operatorname{diag}(1,t,\ldots,t)$ pour $t\in[0,1]$. Alors

$$
\frac{\lVert a_t\rVert_{\mathrm{op}}}{\lvert a_t\rvert} =\frac{1}{\sqrt{1+(n-1)t^2}}.
$$

Ce rapport est continu et vaut $1$ pour $t=0$, puis $K$ pour $t=1$. **Son ensemble de valeurs sur les endomorphismes non nuls est exactement $[K,1]$.**

> [!PIEGE]
> Les valeurs propres employées sont celles de $a^*a$, dont la forme quadratique mesure les carrés des normes des images par $a$. Un endomorphisme non nul peut avoir un spectre réduit à zéro, comme celui qui envoie $e_2$ sur $e_1$ et annule les autres vecteurs d'une base.

### Q3

> [!INDICATION]
> Pour a, représentez $\lVert a(x)\rVert$ à l'aide d'un produit scalaire avec un second vecteur unitaire. L'adjoint permet de déplacer $a$ dans ce produit.

> [!INDICATION]
> Pour b, écrivez la norme euclidienne du produit en sommant sur une base orthonormale. Pour faire intervenir la norme d'opérateur de l'autre facteur, regardez le produit adjoint.

#### Solution

**a.** Pour tout $z\in E$, sa norme est le supremum de $\lvert\langle z,y\rangle\rvert$ sur les vecteurs unitaires $y$, par Cauchy–Schwarz et le choix de $y=z/\lVert z\rVert$ lorsque $z\ne 0$. Si $S$ est la sphère unité, on a

$$
\lVert a\rVert_{\mathrm{op}} =\sup_{(x,y)\in S^2}\lvert\langle a(x),y\rangle\rvert .
$$

En passant à l'adjoint dans le produit scalaire et en prenant d'abord le supremum en $x$, on obtient

$$
\boxed{\lVert a\rVert_{\mathrm{op}}=\lVert a^*\rVert_{\mathrm{op}}}.
$$

**b.** Pour chaque vecteur $e_i$ d'une base orthonormale, $\lVert ab(e_i)\rVert\le\lVert a\rVert_{\mathrm{op}}\lVert b(e_i)\rVert$. On élève au carré et on somme pour obtenir la première borne

$$
\boxed{\lvert ab\rvert\le\lVert a\rVert_{\mathrm{op}}\lvert b\rvert}.
$$

On applique cette borne à $b^*a^*$, puis on utilise Q1.b et Q3.a. On en déduit

$$
\boxed{\lvert ab\rvert\le\lvert a\rvert\lVert b\rVert_{\mathrm{op}}}.
$$

> [!METHODE]
> La première estimation de b s'applique directement aux vecteurs qui sortent de $b$. Pour obtenir la seconde avec la même preuve, l'adjoint est utile parce qu'il inverse l'ordre du produit. Les deux normes y sont invariantes, chacune par la question qui lui correspond.

## Partie II

La distance entre projecteurs se lit d'abord sur deux droites, puis sert à comparer des images et des noyaux. Les dernières questions construisent des isométries entre images, à partir de bases adaptées en Q7 et d'une racine carrée symétrique en Q8.

**Rappel de cours.** Un projecteur orthogonal $f$ décompose tout $x$ en $f(x)$ et $(I-f)(x)$, deux composantes orthogonales. Le théorème de Pythagore donne

$$
\lVert x\rVert^2=\lVert f(x)\rVert^2+\lVert(I-f)(x)\rVert^2 .
$$

En particulier, un projecteur orthogonal contracte les normes au sens large. Il conserve la norme d'un vecteur exactement lorsque ce vecteur appartient à son image.

### Q4

> [!INDICATION]
> Dans le sens direct, prenez une base orthonormale adaptée au sous-espace sur lequel on projette. Dans la réciproque, décomposez $x$ en $f(x)$ et $x-f(x)$, puis cherchez comment l'adjoint donne l'orthogonalité.

> [!INDICATION]
> Pour b, calculez d'abord le carré de la norme à l'aide de la trace. Demandez-vous combien de coefficients diagonaux non nuls possède un projecteur dans une base adaptée.

#### Solution

**a.** Un projecteur orthogonal agit par l'identité sur son image et par zéro sur l'orthogonal de son image. Dans une base orthonormale adaptée, sa matrice est donc diagonale, à coefficients $0$ ou $1$. Il vérifie

$$
\boxed{f^2=f}.
$$

$$
\boxed{f^*=f}.
$$

Réciproquement, si $f^2=f$, alors $f$ fixe son image et $x-f(x)$ appartient à son noyau pour tout $x\in E$. On a donc $E=\operatorname{Im}f\oplus\ker f$. Si de plus $f^*=f$, pour $x=f(z)$ et $y\in\ker f$, on a $\langle x,y\rangle=\langle z,f(y)\rangle$, d'où $\langle x,y\rangle=0$. **Ces deux relations caractérisent les projecteurs orthogonaux.**

**b.** Puisque $f^*f=f$, la norme au carré vaut $\operatorname{tr}(f)$. La matrice diagonale précédente montre que cette trace est le rang de $f$. Chaque entier de $0$ à $n$ est le rang d'un projecteur orthogonal, en projetant sur le sous-espace engendré par un nombre correspondant de vecteurs d'une base orthonormale.

$$
\boxed{\big\{\lvert f\rvert\;:\;f\text{ projecteur orthogonal}\big\}=\big\{\sqrt{0},\sqrt{1},\ldots,\sqrt{n}\big\}}.
$$

> [!PIEGE]
> L'idempotence suffit pour avoir un projecteur sur son image parallèlement à son noyau. Pour que cette projection soit orthogonale, il faut encore justifier l'orthogonalité de la somme. La symétrie donne précisément cette propriété.

### Q5

> [!INDICATION]
> Choisissez deux vecteurs unitaires qui orientent les droites de façon à retrouver l'angle du sujet dans leur produit scalaire. Écrivez la projection de $x$ sur chacun d'eux.

> [!INDICATION]
> Développez le carré de $f-g$ sous la trace. Pour calculer le terme croisé, prenez une base orthonormale dont le premier vecteur dirige l'image de $f$.

#### Solution

Choisissons des vecteurs unitaires $u$ et $v$ dirigeant les images de $f$ et $g$, avec $\langle u,v\rangle=\cos\alpha$. Alors

$$
fg(x)=\langle v,x\rangle\cos\alpha\,u .
$$

Dans une base orthonormale qui commence par $u$, tout coefficient diagonal de $fg$ autre que le premier est nul. Le premier vaut $\cos^2\alpha$. Comme $f$ et $g$ sont symétriques et idempotents, la cyclicité de la trace donne

$$
\lvert f-g\rvert^2=2-2\cos^2\alpha .
$$

L'angle $\alpha$ appartient à $[0,\pi/2]$. On obtient

$$
\boxed{\lvert f-g\rvert=\sqrt{2}\,\sin\alpha}.
$$

> [!METHODE]
> Pour calculer le terme croisé, on projette le vecteur unitaire $u$ sur la droite de $v$, puis on revient sur la droite de $u$. Chacune de ces étapes introduit le même cosinus. Pour vérifier la formule aux extrémités, deux droites confondues donnent une distance nulle et deux droites orthogonales donnent une distance de $\sqrt 2$.

### Q6

> [!INDICATION]
> Pour a, appliquez $f-g$ à $f(x)$ et utilisez la définition de la norme d'opérateur. Que devient le terme $gf(x)$ pour le choix de $x$ du sujet ?

> [!INDICATION]
> Pour b, traduisez la somme directe en inégalité sur les dimensions et recommencez en échangeant $f$ et $g$.

> [!INDICATION]
> Pour c, traitez d'abord les droites avec Q5. Pour étudier deux plans, cherchez des projecteurs de rang un construits à partir de $f$ et $g$, dont la différence a la même norme.

#### Solution

**a.** Pour $x\in\ker(gf)$, l'idempotence de $f$ donne $(f-g)f(x)=f(x)$. Par Q2.b,

$$
\lVert f(x)\rVert\le\lvert f-g\rvert\lVert f(x)\rVert .
$$

L'hypothèse $\lvert f-g\rvert<1$ impose donc $f(x)=0$. Si $x\in\operatorname{Im}f\cap\ker g$, alors $f(x)=x$ et $gf(x)=0$, donc $x=0$. **La somme $\operatorname{Im}f+\ker g$ est directe.**

**b.** Cette somme directe donne $\operatorname{rg}f+\dim\ker g\le n$, donc $\operatorname{rg}f\le\operatorname{rg}g$. En échangeant $f$ et $g$, on obtient l'inégalité inverse et la nullité de $\operatorname{Im}g\cap\ker f$. Les deux sommes directes sont ainsi de dimension $n$.

$$
\boxed{\operatorname{rg}f=\operatorname{rg}g}.
$$

$$
\boxed{\operatorname{Im}f\oplus\ker g=E}.
$$

$$
\boxed{\operatorname{Im}g\oplus\ker f=E}.
$$

**c.** Le rang commun est $1$ ou $2$. Au rang $1$, Q5 donne l'équivalence entre $\lvert f-g\rvert<1$ et $\alpha<\pi/4$, où $\alpha$ est l'angle non obtus des images. Au rang $2$, on applique Q5 aux projecteurs $I-f$ et $I-g$ sur les droites normales aux deux plans. La norme de leur différence vaut encore $\lvert f-g\rvert$. **L'angle non obtus entre les deux droites images, ou entre les normales aux deux plans images, est strictement inférieur à $\pi/4$.**

> [!PIEGE]
> La comparaison de Q6.a utilise d'abord la norme d'opérateur, car on applique $f-g$ à un vecteur. Le passage à la norme simple se fait ensuite par Q2.b. Pour les plans, la notion d'angle utilisée en c est celle des droites normales. Deux plans distincts se rencontrent selon une droite, dont les vecteurs ne mesurent pas cette inclinaison.

### Q7

> [!INDICATION]
> Pour a, testez le cas de deux droites dont l'angle est maximal.

> [!INDICATION]
> Pour b, construisez $u$ en envoyant une base orthonormale adaptée à $f$ sur une base orthonormale adaptée à $g$. Pour c et d, simplifiez l'adjoint de $uf$ et faites agir chaque application sur les deux sous-espaces concernés.

#### Solution

**a. Non.** Deux projecteurs orthogonaux sur des droites perpendiculaires ont même rang et vérifient $\lvert f-g\rvert=\sqrt 2$ par Q5.

**b.** Choisissons une base orthonormale adaptée à $\operatorname{Im}f\oplus\ker f$ et une autre adaptée à $\operatorname{Im}g\oplus\ker g$, avec les vecteurs des images placés en premier. L'automorphisme $u$ qui envoie la première base sur la seconde est orthogonal. Il envoie $\operatorname{Im}f$ sur $\operatorname{Im}g$ et $\ker f$ sur $\ker g$. Le conjugué $ufu^{-1}$ agit donc par l'identité sur $\operatorname{Im}g$ et par zéro sur $\ker g$, d'où

$$
\boxed{g=ufu^{-1}}.
$$

**c.** L'application $a=uf$ s'annule sur $\ker f$ et se restreint sur $\operatorname{Im}f$ à l'isométrie surjective $u|_{\operatorname{Im}f}$ vers $\operatorname{Im}g$. Son adjoint est $a^*=fu^{-1}$. Il s'annule sur $\ker g$ et se restreint sur $\operatorname{Im}g$ à l'isométrie inverse vers $\operatorname{Im}f$.

**d.** Dans $a^*a$, les facteurs $u^{-1}$ et $u$ se simplifient, ce qui donne $f^2$. Dans $aa^*$, on obtient $uf^2u^{-1}$. Ainsi

$$
\boxed{a^*a=f}.
$$

$$
\boxed{aa^*=g}.
$$

> [!METHODE]
> Dans la base de départ de Q7.b, les premiers vecteurs servent à construire l'isométrie entre images. Les suivants prolongent cette isométrie à tout $E$ grâce à l'égalité des dimensions des noyaux. Le produit $uf$ retient seulement l'action sur l'image de $f$, tandis que le produit $fu^{-1}$ retient l'action inverse sur l'image de $g$.

### Q8

> [!INDICATION]
> Pour a, exprimez la forme quadratique de $s$ à l'aide de carrés de normes. L'hypothèse de somme directe sert à exclure son annulation sur un vecteur non nul.

> [!INDICATION]
> Pour b et c, travaillez espace propre par espace propre. Pour discuter l'unicité, commencez par montrer qu'une racine proposée laisse ces espaces stables.

> [!INDICATION]
> Pour d et e, identifiez l'action de $s$ sur $\ker f$ et regardez le produit $sf$. Une commutation avec $f$ doit permettre de faire apparaître ce produit dans $b^*b$.

#### Solution

**a.** Pour $s=I-f+fgf$, les deux termes $I-f$ et $fgf$ sont symétriques. Pour tout $x\in E$,

$$
\langle s(x),x\rangle=\lVert(I-f)(x)\rVert^2+\lVert gf(x)\rVert^2 .
$$

Comme $g$ est un projecteur orthogonal, $\lVert gf(x)\rVert\le\lVert f(x)\rVert$. Par orthogonalité des deux composantes de $x$ selon $f$, la forme quadratique est majorée par $\lVert x\rVert^2$. Si elle s'annule, $x=f(x)$ et $g(x)=0$. L'intersection $\operatorname{Im}f\cap\ker g$ étant nulle par hypothèse, on a $x=0$. En appliquant ces bornes aux vecteurs propres non nuls de $s$, on conclut que **toutes ses valeurs propres appartiennent à $]0,1]$.**

**b.** Par le théorème spectral, $E$ est somme orthogonale des espaces propres $E_\lambda(s)$ de $s$. Définissons $t$ par

$$
t|_{E_\lambda(s)}=\sqrt{\lambda}\,I_{E_\lambda(s)} .
$$

Cet endomorphisme est symétrique, inversible et à valeurs propres strictement positives. **Il vérifie $t^2=s$.**

**c (M′).** Soit $T$ une racine vérifiant les mêmes conditions. Puisque $s=T^2$, $T$ commute avec $s$ et laisse stable chaque $E_\lambda(s)$. Sa restriction à cet espace est symétrique, à valeurs propres positives de carré $\lambda$. Par diagonalisation, cette restriction est donc $\sqrt{\lambda}\,I_{E_\lambda(s)}$. **On a $T=t$, d'où l'unicité.**

**d.** Sur $\ker f$, l'endomorphisme $s$ vaut l'identité. Ainsi, $\ker f\subset E_1(s)$ et la construction de Q8.b montre que $t^{-1}$ y vaut l'identité. Comme $t^{-1}$ est symétrique, il laisse stable $(\ker f)^\perp=\operatorname{Im}f$. Dans la décomposition $\operatorname{Im}f\oplus\ker f$, $f$ agit par l'identité sur le premier terme et par zéro sur le second. **Il commute donc avec $t^{-1}$.**

**e.** Pour $b=gt^{-1}f$, on a $b^*=ft^{-1}g$. L'idempotence de $g$ et Q8.d donnent

$$
b^*b=t^{-1}fgf\,t^{-1}.
$$

Or $sf=fgf$. En remplaçant $s$ par $t^2$ et en commutant $f$ avec $t^{-1}$, on obtient

$$
\boxed{b^*b=f}.
$$

L'application $b$ s'annule sur $\ker f$. Elle est isométrique sur $\operatorname{Im}f$ puisque $\lVert b(x)\rVert^2=\langle f(x),x\rangle$. Son image est contenue dans $\operatorname{Im}g$. L'hypothèse $\operatorname{Im}f\oplus\ker g=E$ donne $\operatorname{rg}f=\operatorname{rg}g$, donc $b$ induit une isométrie surjective de $\operatorname{Im}f$ sur $\operatorname{Im}g$. Son adjoint s'annule sur $\ker g=(\operatorname{Im}b)^\perp$ et, sur $\operatorname{Im}g$, agit comme l'isométrie inverse, par l'identité $b^*b=f$. Ce sont les propriétés de $a$ et de $a^*$ en Q7.c. En particulier, $bb^*$ agit par l'identité sur $\operatorname{Im}g$ et par zéro sur $\ker g$.

$$
\boxed{bb^*=g}.
$$

> [!METHODE]
> Sur l'image de $f$, la quantité $\lVert gf(x)\rVert^2$ mesure la déformation introduite par $g$. La racine carrée de la restriction de $fgf$ à ce sous-espace fournit le facteur de normalisation. Appliquer son inverse avant $g$ compense cette déformation et donne l'isométrie $b$ sur l'image de $f$.

> [!PIEGE]
> Dans la preuve d'unicité, le fait que la racine commute avec $s$ assure qu'elle conserve chaque espace propre, y compris pour une valeur propre multiple. C'est la positivité de la racine qui impose ensuite un même scalaire sur tout cet espace.

## Partie III

La distance se ramène à une trace, dont on cherche les valeurs extrêmes. Le découpage matriciel selon l'image et le noyau de $g$ donne ensuite accès au spectre et aux vecteurs propres du produit.

**Rappel de cours.** En dimension finie, un ensemble fermé et borné est compact et les normes sont équivalentes. Pour une matrice triangulaire par blocs, le polynôme caractéristique est le produit de ceux des blocs diagonaux. Cette propriété permet de lire les valeurs propres. La construction d'une base propre demande en plus de résoudre les équations où interviennent les blocs hors diagonale.

### Q9

> [!INDICATION]
> Pour a, analysez la restriction du produit à l'image de $f$. Introduisez un facteur $f$ supplémentaire à un endroit où il agit par l'identité, puis utilisez la forme quadratique obtenue.

> [!INDICATION]
> Pour b, cherchez un exemple formé de deux projecteurs de rang un dans un plan, avec un angle réglable entre les images.

> [!INDICATION]
> Pour c et d, reprenez le développement sous la trace utilisé en Q5. Sous l'hypothèse de commutation, vérifiez aussi les deux identités qui caractérisent un projecteur orthogonal.

#### Solution

**a.** Posons $U=\operatorname{Im}f$ et $V=\operatorname{Im}g$. Comme $fg$ prend ses valeurs dans $U$, sa matrice dans une base adaptée à $U\oplus U^\perp$ est triangulaire par blocs. Ses blocs diagonaux sont $(fg)|_U$ et le bloc nul sur $U^\perp$. Sur $U$, le premier bloc coïncide avec la restriction de l'endomorphisme symétrique $fgf$. Pour $x\in U$,

$$
\langle fg(x),x\rangle=\lVert g(x)\rVert^2 .
$$

Cette quantité est comprise entre $0$ et $\lVert x\rVert^2$. En évaluant sur les vecteurs propres du premier bloc, on conclut que **toutes les valeurs propres de $fg$ sont dans $[0,1]$.**

**b (M′).** Fixons $\lambda\in[0,1]$ et deux vecteurs orthonormaux $e_1,e_2$. Prenons $f$ et $g$ projecteurs orthogonaux sur les droites dirigées par $e_1$ et par $\sqrt{\lambda}\,e_1+\sqrt{1-\lambda}\,e_2$, respectivement. La projection sur chacune de ces droites donne

$$
fg(e_1)=\lambda e_1 .
$$

**La construction réalise toute valeur de $[0,1]$, extrémités comprises.**

**c.** L'endomorphisme $f-g$ est symétrique, et

$$
(f-g)^2=f+g-fg-gf .
$$

En prenant la trace, avec $\operatorname{tr}(gf)=\operatorname{tr}(fg)$ et la trace de chaque projecteur égale à son rang, on trouve

$$
\boxed{\lvert f-g\rvert^2=p+q-2\operatorname{tr}(fg)} .
$$

**d.** Si $f$ et $g$ commutent, $fg$ est symétrique et idempotent. Son image est contenue dans $U$ et, par commutation, dans $V$. Tout vecteur de $U\cap V$ est fixé par $fg$. Ainsi $fg$ est le **projecteur orthogonal sur $U\cap V$** et

$$
\boxed{\ker(fg)=U^\perp+V^\perp}.
$$

En posant $m=\dim(U\cap V)$, les multiplicités de $1$ et $0$ valent respectivement $m$ et $n-m$, une valeur propre de multiplicité nulle étant absente. Q9.c donne

$$
\boxed{\lvert f-g\rvert^2=p+q-2m}.
$$

> [!METHODE]
> Distinguez les deux usages du produit $fg$. Pour le spectre, on le restreint à son espace d'arrivée $\operatorname{Im}f$, où il coïncide avec la restriction de $fgf$. Pour la distance, sa trace apparaît après développement du carré. L'expression de la trace par la seule dimension de l'intersection a été obtenue en d sous l'hypothèse de commutation.

### Q10

> [!INDICATION]
> Pour a, remplacez la contrainte de rang par une condition de trace en utilisant Q4. Cherchez ensuite une borne uniforme de la norme.

> [!INDICATION]
> Pour b, écrivez la trace de $fg$ dans une base orthonormale adaptée à l'image de $f$. Examinez ce que signifie l'égalité lorsque chaque terme non nul atteint sa borne, puis échangez les deux projecteurs.

> [!INDICATION]
> Pour c, reliez la trace à celle d'un produit qui utilise le projecteur sur $\ker g$. Réutilisez la recherche du maximum de trace faite en b avec les rangs correspondants.

#### Solution

**a.** Notons $\mathcal P_p$ l'ensemble des projecteurs orthogonaux de rang $p$. Les conditions $f^2=f$, $f^*=f$ et $\operatorname{tr}(f)=p$ définissent exactement $\mathcal P_p$, par Q4. Les applications figurant dans ces conditions sont continues en dimension finie, donc $\mathcal P_p$ est fermé. Il est borné pour $\lvert\cdot\rvert$, puisque $\lvert f\rvert=\sqrt p$ sur $\mathcal P_p$. **Il est compact pour toute norme, par équivalence des normes en dimension finie.**

**b.** Gardons $U=\operatorname{Im}f$ et $V=\operatorname{Im}g$, et posons $\delta(f)=\lvert f-g\rvert$. Dans une base orthonormale $(e_i)_{1\le i\le n}$ dont les $p$ premiers vecteurs engendrent $U$, on a

$$
\operatorname{tr}(fg)=\sum_{i=1}^p\lVert g(e_i)\rVert^2 .
$$

En effet, $\langle fg(e_i),e_i\rangle=\langle g(e_i),f(e_i)\rangle$. Chaque terme de la somme est au plus $1$ et vaut $1$ exactement si $e_i\in V$. Ainsi $\operatorname{tr}(fg)\le p$, avec égalité exactement si $U\subset V$. En échangeant $f$ et $g$, on obtient la borne $q$, avec égalité exactement si $V\subset U$. Par Q9.c, on minimise $\delta$ en maximisant la trace. La borne $\min(p,q)$ est atteinte et ses cas d'égalité se lisent suivant les rangs.

- **Si $p\le q$**, on prend $U$ de dimension $p$ contenu dans $V$. L'égalité a lieu exactement pour $U\subset V$, ou, de façon équivalente, $\ker g\subset\ker f$.
- **Si $p\ge q$**, on choisit $U$ de dimension $p$ contenant $V$. L'égalité a lieu exactement pour $V\subset U$, ou $\ker f\subset\ker g$.

Dans les deux cas, l'inclusion des images entraîne la commutation. En effet, si $U\subset V$, on a $gf=f$ puis $fg=f$ par adjonction. L'autre cas s'obtient en échangeant les rôles.

$$
\boxed{\min_{f\in\mathcal P_p}\delta(f)=\sqrt{\lvert p-q\rvert}}.
$$

**c.** Appliquons Q10.b à $f$ et $I-g$, dont les rangs sont $p$ et $n-q$. Puisque

$$
\operatorname{tr}(fg)=p-\operatorname{tr}\big(f(I-g)\big),
$$

la plus petite trace de $fg$ vaut $m_{\min}=p-\min(p,n-q)$, soit

$$
m_{\min}=\max(0,p+q-n).
$$

L'égalité a lieu précisément dans les configurations suivantes, qui assurent la commutation de $f$ avec $I-g$, donc avec $g$.

- **Si $p+q\le n$**, $U\subset V^\perp=\ker g$. On peut choisir $U$ de dimension $p$ dans $\ker g$, et alors $m=0$.
- **Si $p+q\ge n$**, $V^\perp\subset U$, ou, de façon équivalente, $\ker f\subset V$. On peut choisir $U$ de dimension $p$ contenant $\ker g$, et alors $m=p+q-n$.

Pour les projecteurs commutants, Q9.d donne $\delta(f)=\sqrt{p+q-2m}$. Le maximum correspond exactement à $m=m_{\min}$.

$$
\boxed{\max_{f\in\mathcal P_p}\delta(f)=\sqrt{p+q-2\max(0,p+q-n)}} .
$$

> [!METHODE]
> L'égalité dans la borne de trace se lit dans une base entière de l'image. Si chacun de ses vecteurs est fixé par $g$, l'image de $f$ est incluse dans celle de $g$. Le passage à $I-g$ applique la même idée à l'orthogonal de cette dernière. Au seuil $p+q=n$, les deux cas de c coïncident et imposent $\operatorname{Im}f=\ker g$.

### Q11

> [!INDICATION]
> Pour a, écrivez séparément la symétrie de $F$ et l'égalité obtenue en multipliant ses blocs. Repérez les équations transposées l'une de l'autre.

> [!INDICATION]
> Pour b, calculez $FG$ et utilisez sa triangularité par blocs. Reliez le spectre du bloc diagonal symétrique à son idempotence, puis faites intervenir l'équation du bloc supérieur gauche de $F^2$.

> [!INDICATION]
> Pour c, relisez les conditions géométriques d'égalité dans les deux bornes de Q10. Que font les produits sur les images incluses l'une dans l'autre ?

#### Solution

**a.** Dans la base orthonormale adaptée à $\operatorname{Im}g\oplus\ker g$, écrivons

$$
G=\begin{pmatrix}I_q&0\\0&0\end{pmatrix}.
$$

$$
F=\begin{pmatrix}A&B\\ C&D\end{pmatrix}.
$$

La symétrie de $F$ équivaut aux trois relations

$$
A^{\mathsf T}=A .
$$

$$
D^{\mathsf T}=D .
$$

$$
C=B^{\mathsf T}.
$$

Sous ces relations, l'idempotence de $F$ équivaut aux trois suivantes, le bloc inférieur gauche étant la transposée du bloc supérieur droit.

$$
A^2+BB^{\mathsf T}=A .
$$

$$
AB+BD=B .
$$

$$
B^{\mathsf T}B+D^2=D .
$$

**Ces six relations sont nécessaires et suffisantes** par Q4.a.

**b.** Les produits ont pour matrices

$$
FG=\begin{pmatrix}A&0\\ C&0\end{pmatrix}.
$$

$$
GF=\begin{pmatrix}A&B\\0&0\end{pmatrix}.
$$

Le spectre de $FG$ hors de $0$ est celui de $A$ hors de $0$, par triangularité par blocs. Comme $A$ est symétrique, son spectre est contenu dans $\{0,1\}$ exactement lorsque $A^2=A$. Par Q11.a, cela équivaut à $BB^{\mathsf T}=0$. Pour tout $x\in\mathbb R^q$,

$$
x^{\mathsf T}BB^{\mathsf T}x=\lVert B^{\mathsf T}x\rVert^2 .
$$

On obtient ainsi **la condition nécessaire et suffisante $B=0$**. Elle entraîne $C=0$, d'où $fg=gf$.

**c. Non.** Les cas d'égalité établis en Q10.b et Q10.c portent sur tous les projecteurs de rang $p$. Tout projecteur réalisant l'un des extrema vérifie l'une des inclusions d'images donnant la commutation avec $g$.

> [!PIEGE]
> Une matrice triangulaire par blocs peut avoir les mêmes valeurs propres que sa partie diagonale sans être diagonalisable. Ici, en b, c'est la relation imposée par l'idempotence de $F$ qui annule le bloc hors diagonale lorsque le spectre de $A$ est contenu dans $\{0,1\}$.

### Q12

> [!INDICATION]
> Pour a, écrivez l'équation de vecteur propre en séparant les deux composantes. Distinguez le cas où l'on peut diviser par la valeur propre de celui où elle est nulle.

> [!INDICATION]
> Pour la valeur propre nulle, utilisez la relation du bloc supérieur gauche en Q11.a pour étudier $C$ sur $\ker A$. Pour b, partez d'une base orthonormale propre de $A$ et complétez avec des vecteurs dont la première composante est nulle.

#### Solution

**Q12 est réservée à l'option M′.**

**a.** Pour $q=0$, on a $fg=0$ et tous les vecteurs non nuls sont propres pour $0$. Pour $q=n$, on a $fg=f$. Les espaces propres pour $0$ et $1$ sont $\ker f$ et $\operatorname{Im}f$, en écartant les espaces nuls.

Supposons $0<q<n$ et écrivons un vecteur en coordonnées $(x,y)$ dans la décomposition utilisée en Q11. L'équation de vecteur propre pour $\lambda$ impose

$$
Ax=\lambda x .
$$

$$
Cx=\lambda y .
$$

Si $\lambda\ne 0$, les vecteurs propres sont exactement les $(x,\lambda^{-1}Cx)$, où $x$ est un vecteur propre de $A$ pour $\lambda$. Si $\lambda=0$, Q11.a donne

$$
\lVert Cx\rVert^2=x^{\mathsf T}(A-A^2)x .
$$

Ainsi $Ax=0$ entraîne $Cx=0$. L'espace propre pour $0$ est constitué des $(x,y)$ avec $x\in\ker A$ et $y$ quelconque, soit **$\ker A\oplus\ker g$**, où $\ker A$ est vu comme sous-espace de $\operatorname{Im}g$.

**b.** Pour $0<q<n$, choisissons une base propre $(x_i)_{1\le i\le q}$ de $A$, qui est symétrique. Pour chaque valeur propre $\lambda_i\ne 0$, relevons $x_i$ en $(x_i,\lambda_i^{-1}Cx_i)$. Pour $\lambda_i=0$, relevons-le en $(x_i,0)$. Ce sont des vecteurs propres de $fg$ par Q12.a. En leur ajoutant une base de $\ker g$, on obtient une famille libre, car la projection sur $\operatorname{Im}g$ des $q$ premiers vecteurs est la base $(x_i)$. Elle compte $n$ vecteurs. Les cas $q=0$ et $q=n$ donnent respectivement l'endomorphisme nul et le projecteur $f$, tous deux diagonalisables. **Dans tous les cas, $fg$ est diagonalisable sur $\mathbb R$.**

> [!METHODE]
> Dans une équation propre par blocs, une valeur propre non nulle permet souvent de calculer la seconde composante à partir de la première. Pour la valeur propre nulle, il faut vérifier la compatibilité des deux équations. Ici, $\ker A$ est contenu dans $\ker C$ grâce à l'identité quadratique, ce qui permet de relever tous les vecteurs de la base propre de $A$.

## Bilan

- **Normes et adjoints.** Pour comparer les deux normes, diagonalisez $a^*a$. Pour estimer un produit, distinguez la somme sur une base et le supremum sur la sphère. Pour retrouver l'égalité en Q1.d, revenez aux inégalités de Cauchy–Schwarz prises une à une.
- **Projecteurs orthogonaux.** Les décompositions en image et noyau expliquent la contraction de la norme, le passage aux droites normales pour deux plans et la construction de l'isométrie de Q7. En Q8, le calcul de la forme quadratique permet de construire puis d'utiliser la racine carrée.
- **Extrema sous contrainte de rang.** Pour refaire Q10, repartez de la trace calculée dans une base de l'image de $f$. Reconstituez d'abord ses cas d'égalité, puis faites intervenir le projecteur complémentaire pour obtenir l'autre borne. Le raisonnement vaut aussi quand l'un des rangs est nul ou maximal.
- **Spectre et diagonalisation.** Pour refaire Q12, gardez séparées la lecture des valeurs propres et la construction des vecteurs propres. Écrivez les équations par blocs et vérifiez le cas de la valeur propre nulle avant de compter les vecteurs indépendants.

Les prérequis à revoir sont le théorème spectral réel, la cyclicité de la trace, les décompositions orthogonales et l'équivalence des normes en dimension finie. Q2, Q5 et Q11 se prêtent à une reprise indépendante sur des matrices de petite taille.

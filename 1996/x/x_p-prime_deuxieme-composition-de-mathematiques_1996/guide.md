# X P prime — Deuxième composition de mathématiques 1996 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures relie algèbre euclidienne et optimisation en dimension finie. Elle part d’une construction spectrale pour aboutir à une norme sur l’espace des endomorphismes.

- **Q1 à Q4.** Le théorème spectral donne l’existence et l’unicité de la racine carrée symétrique positive. L’adjoint permet ensuite de construire $|A|$ pour tout $A$.
- **Q5 à Q9.** Les projecteurs orthogonaux décrivent les isométries partielles. On construit l’isométrie qui identifie l’image de $A$ à celle de $|A|$.
- **Q10 à Q13.** Des rotations et des réflexions permettent d’exploiter un maximum de trace. La compacité et Cauchy–Schwarz interviennent ensuite dans la démonstration qui conduit à la norme.

Les Q1 à Q3 et les Q5 à Q6 mobilisent directement des résultats de cours. La Q8 demande de soigner la définition d’une application à partir d’antécédents, et les Q10 et Q11 demandent de trouver les bonnes variations autour d’un maximum. Dans le temps de l’épreuve, il est possible de mener Q12 indépendamment de Q10 et Q11 dès que les propriétés des adjoints d’isométries partielles sont établies. Cherchez chaque question avant de lire la première indication, puis reprenez le raisonnement avant d’ouvrir la solution.

## Première partie

Les questions commencent par le cas symétrique, où le théorème spectral s’applique, puis reviennent à un endomorphisme quelconque à travers son produit avec son adjoint.

### Q1

> [!INDICATION]
> Écrire la forme quadratique dans une base orthonormée de vecteurs propres. Pour la relation $B^2=A$, choisir d’abord la base propre de $B$.

> [!INDICATION]
> Comparer les carrés de deux valeurs propres distinctes de $B$. Pour construire la racine, décrire directement son action sur chaque sous-espace propre de $A$.

#### Solution

**a)** D'après le théorème spectral, il existe une base orthonormée $(e_i)_{1\le i\le n}$ de vecteurs propres de $A$. Notons $\lambda_i$ la valeur propre associée à $e_i$. Pour $x=\sum_i x_i e_i$, on a

$$
\langle Ax,x\rangle=\sum_{i=1}^n\lambda_i x_i^2.
$$

En prenant $x=e_i$, on voit que la positivité impose $\lambda_i\ge 0$ pour chaque $i$. La somme ci-dessus donne la réciproque. **Un endomorphisme symétrique est positif si et seulement si toutes ses valeurs propres sont positives ou nulles.**

**b)** Supposons $B^2=A$ avec $B$ symétrique positif. Dans une base orthonormée de vecteurs propres de $B$, un vecteur de valeur propre $\mu$ pour $B$ a pour valeur propre $\mu^2$ pour $A$. Comme tous les $\mu$ sont positifs ou nuls, deux d'entre eux ont le même carré seulement s'ils sont égaux. En regroupant les vecteurs de base pour chaque valeur propre de $A$, on obtient, pour tout $\mu$ dans le spectre de $B$,

$$
\boxed{\ker(B-\mu I_E)=\ker(A-\mu^2 I_E)}.
$$

Chaque valeur propre de $A$ est un carré de cette forme. **Les deux familles de sous-espaces propres coïncident.**

**c)** Sur le sous-espace propre de $A$ associé à $\lambda$, faisons agir $B$ par multiplication par $\sqrt{\lambda}$. Ces sous-espaces forment une somme directe orthogonale égale à $E$, donc $B$ est symétrique. Ses valeurs propres sont positives ou nulles et son carré agit comme $A$ sur chaque sous-espace. La question b) impose cette action à toute racine carrée symétrique positive de $A$. **Il existe une unique telle racine, notée $A^{1/2}$.**

> [!METHODE]
> Le théorème spectral fournit une décomposition orthogonale en sous-espaces propres pour tout endomorphisme symétrique réel. On peut définir un nouvel endomorphisme en prescrivant un scalaire sur chaque sous-espace entier. Cette définition est indépendante du choix d’une base dans un sous-espace de dimension supérieure à un.

> [!PIEGE]
> Un carré perd le signe. Par exemple, un endomorphisme diagonal de coefficients $1$ et $-1$ a deux droites propres distinctes alors que son carré est l’identité. Dans b), la positivité de $B$ garantit que la mise au carré distingue ses valeurs propres.

### Q2

> [!INDICATION]
> Chercher un endomorphisme qui envoie chaque vecteur sur un vecteur orthogonal. La définition de la positivité autorise une forme quadratique identiquement nulle.

#### Solution

En dimension $2$, prenons l'endomorphisme $J$ de matrice

$$
[J]=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$

Pour $x$ de coordonnées $(s,t)$, on a

$$
\langle Jx,x\rangle=(-t)s+st.
$$

Ce produit est nul pour tout $x$. **L'endomorphisme $J$ est donc positif et sa matrice montre qu'il est non symétrique.** En dimension supérieure, on le prolonge par zéro sur l'orthogonal du plan. En dimension $1$, tout endomorphisme est symétrique.

> [!METHODE]
> Tout endomorphisme $T$ se décompose en sa partie symétrique $(T+T^*)/2$ et sa partie antisymétrique $(T-T^*)/2$. Pour un endomorphisme antisymétrique $K$, le réel $\langle Kx,x\rangle$ est égal à son opposé par passage à l’adjoint. La positivité au sens du sujet dépend donc uniquement de la partie symétrique. Ajouter $I$ à l’exemple donne même une forme quadratique strictement positive sur les vecteurs non nuls.

### Q3

> [!INDICATION]
> Tester $A^*A$ sur un vecteur dans le produit scalaire. Pour l’image, relier l’image d’un adjoint à un noyau.

> [!INDICATION]
> Pour $kA$, calculer d’abord le carré de la racine recherchée et tenir compte de son signe.

#### Solution

**a)** Le calcul de l'adjoint donne

$$
(A^*A)^*=A^*A.
$$

De plus, pour tout $x$,

$$
\langle A^*Ax,x\rangle=\|Ax\|^2.
$$

Ainsi $A^*A$ est symétrique positif. Si $A^*Ax=0$, l'identité précédente donne $Ax=0$. L'implication réciproque est immédiate, d'où

$$
\boxed{\ker(A^*A)=\ker A}.
$$

Puisque $\operatorname{Im}T^*=(\ker T)^\perp$ pour tout endomorphisme $T$, les images de $A^*A$ et de $A^*$ sont toutes deux égales à $(\ker A)^\perp$. Ainsi

$$
\boxed{\operatorname{Im}(A^*A)=\operatorname{Im}A^*}.
$$

**b)** Pour $k\in\mathbb R$, on a

$$
(kA)^*(kA)=k^2 A^*A.
$$

L'endomorphisme $|k|\,|A|$ est symétrique positif et son carré vaut $k^2A^*A$. Par unicité de la racine,

$$
\boxed{|kA|=|k|\,|A|}.
$$

> [!METHODE]
> Pour établir $\operatorname{Im}T^*=(\ker T)^\perp$, partir de l’identité $(\operatorname{Im}T^*)^\perp=\ker T$. Un vecteur $x$ est orthogonal à tous les $T^*y$ exactement lorsque $Tx$ est orthogonal à tous les $y$. On reprend ensuite l’orthogonal en dimension finie.

### Q4

> [!INDICATION]
> Calculer les produits scalaires des colonnes de la matrice de l’énoncé, donnée à la page 105 du PDF. Repérer quelles colonnes se trouvent sur des axes différents.

#### Solution

La matrice de l'énoncé, lue sur le PDF local, est

$$
[A]=\begin{pmatrix}
0&\alpha&0\\
\beta&0&0\\
0&0&0
\end{pmatrix}.
$$

Dans la base naturelle orthonormée, la matrice de $A^*A$ est la matrice de Gram des colonnes de $[A]$. Ces colonnes sont deux à deux orthogonales, d'où

$$
[A^*A]=\begin{pmatrix}
\beta^2&0&0\\
0&\alpha^2&0\\
0&0&0
\end{pmatrix}.
$$

En prenant les racines positives ou nulles des coefficients diagonaux, on trouve

$$
\boxed{[\,|A|\,]=\begin{pmatrix}
|\beta|&0&0\\
0&|\alpha|&0\\
0&0&0
\end{pmatrix}}.
$$

> [!PIEGE]
> Dans la diagonale de $A^*A$, la première entrée est le carré de la norme de la première colonne. Ici, elle fait donc intervenir $\beta$. Multiplier dans l’autre ordre calculerait les produits scalaires des lignes.

> [!METHODE]
> Si les colonnes sont orthogonales, les entrées diagonales de la racine sont directement les normes des colonnes. Pour une matrice quelconque, diagonaliser d’abord la matrice de Gram en base orthonormée puis prendre la racine de chaque valeur propre.

## Deuxième partie

Le comportement de l’isométrie partielle est déterminé sur le noyau et son orthogonal. Les deux projecteurs associés permettent de contrôler ensuite ses compositions avec l’adjoint.

### Q5

> [!INDICATION]
> Passer des normes aux produits scalaires par polarisation dans le sous-espace où $U$ conserve les normes.

> [!INDICATION]
> Pour identifier $U^*U$, tester son produit scalaire avec un vecteur quelconque. Pour l’adjoint, représenter un élément de $\operatorname{Im}U$ par un antécédent orthogonal à $\ker U$.

#### Solution

Posons $F=(\ker U)^\perp$ et notons $P_F$ le projecteur orthogonal sur $F$.

**a)** Pour $x,y\in F$, les deux vecteurs $x+y$ et $x-y$ appartiennent encore à $F$. La polarisation donne

$$
\begin{aligned}
4\langle Ux,Uy\rangle
&=\|U(x+y)\|^2-\|U(x-y)\|^2\\
&=\|x+y\|^2-\|x-y\|^2\\
&=4\langle x,y\rangle.
\end{aligned}
$$

Donc **$U$ conserve le produit scalaire sur $F$.**

**b)** Puisque $U$ s'annule sur $F^\perp$, on peut remplacer $Ux$ et $Uy$ par $UP_Fx$ et $UP_Fy$. Par a), pour tous $x,y\in E$,

$$
\begin{aligned}
\langle U^*Ux,y\rangle
&=\langle UP_Fx,UP_Fy\rangle\\
&=\langle P_Fx,P_Fy\rangle\\
&=\langle P_Fx,y\rangle.
\end{aligned}
$$

Il vient

$$
\boxed{U^*U=P_F}.
$$

**c)** L'égalité $\ker U^*=(\operatorname{Im}U)^\perp$ suit de la définition de l'adjoint. Chaque $z\in\operatorname{Im}U$ s'écrit $z=Ux$ avec $x\in F$, puisque $U=UP_F$. D'après b),

$$
U^*z=x.
$$

Puisque $\|Ux\|=\|x\|$ sur $F$, cela prouve que $U^*$ est partiellement isométrique. Sur $\operatorname{Im}U$, l'endomorphisme $UU^*$ fixe $z$ puisque $UU^*z=Ux$. Il s'annule sur $(\operatorname{Im}U)^\perp$. On a ainsi

$$
\boxed{UU^*=P_{\operatorname{Im}U}}.
$$

> [!METHODE]
> La restriction de $U$ à $F$ est une isométrie bijective de $F$ sur $\operatorname{Im}U$. Sur cette image, $U^*$ joue le rôle d’inverse, car la composition $U^*U$ fixe $F$. Les deux projecteurs de la question correspondent aux deux espaces entre lesquels agit cette isométrie.

### Q6

> [!INDICATION]
> Utiliser Q3a) pour repérer le noyau de $U^*U$. Rappeler ensuite ce que fait un projecteur symétrique sur l’orthogonal de son noyau.

#### Solution

Supposons que $P=U^*U$ soit un projecteur. Il est symétrique d'après Q3a), donc orthogonal. Son noyau est $\ker U$, toujours d'après Q3a). Il fixe donc chaque $x\in(\ker U)^\perp$. Pour un tel $x$,

$$
\begin{aligned}
\|Ux\|^2
&=\langle Px,x\rangle\\
&=\|x\|^2.
\end{aligned}
$$

**L'endomorphisme $U$ est partiellement isométrique.**

> [!METHODE]
> Pour tout projecteur $P$, l’image est l’ensemble des vecteurs fixés. Si $P=P^*$, la relation entre image et noyau vue en Q3 donne $\operatorname{Im}P=(\ker P)^\perp$. Les Q5 et Q6 expriment ainsi l’isométrie partielle par une équation sur les coefficients de $U$. Cette équation servira pour le passage à la limite en Q11.

### Q7

> [!INDICATION]
> Composer deux projections orthogonales sur des droites distinctes et non perpendiculaires. Vérifier sur quelle droite le produit devrait conserver la norme.

#### Solution

En dimension $n\ge 2$, prenons deux vecteurs orthonormés $e_1,e_2$ et posons $w=(e_1+e_2)/\sqrt{2}$. Soient $P$ et $Q$ les projecteurs orthogonaux sur les droites engendrées par $e_1$ et $w$, respectivement. Chacun est partiellement isométrique puisqu'il fixe l'orthogonal de son noyau. Pour tout $x\in E$,

$$
PQx=\frac{\langle x,w\rangle}{\sqrt{2}}e_1.
$$

Le noyau de $PQ$ est donc $w^\perp$. Or $w$ est unitaire et

$$
\|PQw\|=\frac{1}{\sqrt{2}}.
$$

**Ainsi le produit $PQ$ n'est pas partiellement isométrique.** En dimension $1$, les seuls endomorphismes partiellement isométriques sont les multiplications par $0$, $1$ et $-1$, qui sont stables par produit.

> [!PIEGE]
> Pour réfuter l’isométrie partielle, il faut une perte de norme sur $(\ker(PQ))^\perp$. Une perte de norme sur un vecteur quelconque est compatible avec l’isométrie partielle. Le calcul de $PQx$ identifie exactement le sous-espace sur lequel faire le test.

### Q8

> [!INDICATION]
> Chercher à définir $U$ d’abord sur $\operatorname{Im}A$. Comparer les normes de $Ax$ et $|A|x$ pour traiter les antécédents multiples.

> [!INDICATION]
> Choisir le prolongement sur l’orthogonal de l’image en utilisant la condition sur le noyau. Interpréter ensuite $U^*U$ comme un projecteur.

#### Solution

**a)** Écrivons $S=|A|$. Pour tout $x\in E$,

$$
\begin{aligned}
\|Sx\|^2
&=\langle S^2x,x\rangle\\
&=\|Ax\|^2.
\end{aligned}
$$

En particulier $\ker S=\ker A$. Sur $\operatorname{Im}A$, posons

$$
U(Ax)=Sx.
$$

Si $Ax=Ay$, alors $x-y\in\ker A$ et donc $Sx=Sy$. La définition est ainsi indépendante du choix de l'antécédent. Elle donne une application linéaire qui conserve la norme sur $\operatorname{Im}A$. Prolongeons-la par zéro sur $(\operatorname{Im}A)^\perp$. Comme la restriction à $\operatorname{Im}A$ est injective, le noyau de $U$ est exactement $(\operatorname{Im}A)^\perp$. Ainsi $U$ est partiellement isométrique et vérifie

$$
\boxed{UA=|A|}.
$$

$$
\boxed{(\ker U)^\perp=\operatorname{Im}A}.
$$

D'après Q5b), $U^*U$ est le projecteur orthogonal sur $\operatorname{Im}A$. Ce projecteur fixe chaque $Ax$, d'où

$$
\boxed{U^*UA=A}.
$$

**b)** La relation $UA=|A|$ fixe $U$ sur $\operatorname{Im}A$. La seconde condition fixe son noyau, donc son action nulle sur $(\operatorname{Im}A)^\perp$. **La somme directe de ces deux sous-espaces assure l'unicité de $U$.**

> [!METHODE]
> Quand une application est définie par la règle $Ax\mapsto Sx$, le premier contrôle porte sur deux antécédents du même vecteur. Leur différence appartient à $\ker A$. Une fois établi que $S$ annule cette différence, la linéarité se déduit en prenant, pour une combinaison d’images, la même combinaison d’antécédents. La conservation de la norme assure ensuite l’injectivité sur le sous-espace de départ.

### Q9

> [!INDICATION]
> Écrire $Ae_1$ et $Ae_2$ comme des multiples de vecteurs de base. Appliquer la relation de Q8 à ces deux antécédents, puis utiliser la condition de noyau pour la troisième colonne.

#### Solution

Avec les notations de Q4, la matrice de $A$ montre que $Ae_1=\beta e_2$ et $Ae_2=\alpha e_1$. Comme $\alpha$ et $\beta$ sont non nuls, l'image de $A$ est le plan engendré par $e_1$ et $e_2$, et $Ue_3=0$. En appliquant $UA=|A|$ à $e_1$, puis à $e_2$, on obtient

$$
Ue_2=\frac{|\beta|}{\beta}e_1.
$$

$$
Ue_1=\frac{|\alpha|}{\alpha}e_2.
$$

La matrice cherchée, obtenue en rangeant ces images par colonnes, est

$$
\boxed{[U]=\begin{pmatrix}
0&\beta/|\beta|&0\\
\alpha/|\alpha|&0&0\\
0&0&0
\end{pmatrix}}.
$$

> [!METHODE]
> Plus généralement, si $Ae_i$ est un multiple non nul d’un vecteur de base, la relation $U(Ae_i)=|A|e_i$ donne directement l’image de ce vecteur de base par $U$. Dans cet exemple, elle ramène le calcul à deux rapports entre un réel non nul et sa valeur absolue.

## Troisième partie

Le maximum de trace est caractérisé par de petites variations orthogonales. Les majorations qui suivent exploitent les projecteurs de la partie précédente et se combinent dans l’inégalité triangulaire.

### Q10

> [!INDICATION]
> Pour a), faire varier une rotation sur un seul plan de coordonnées en laissant son orthogonal fixe. Quelle condition nécessaire d’extremum obtient-on à l’angle nul ?

> [!INDICATION]
> Pour b), choisir un automorphisme orthogonal qui change le signe d’un seul vecteur unitaire et fixe son orthogonal. Calculer la trace dans une base qui commence par ce vecteur.

#### Solution

**a)** Dans une base orthonormée $(e_i)$, notons $t_{ij}$ les coefficients de $T$. Pour $i<j$, soit $R_\theta$ la rotation d'angle $\theta$ dans le plan orienté par $(e_i,e_j)$, qui fixe son orthogonal. En calculant les deux termes diagonaux modifiés, on obtient

$$
\operatorname{Tr}(R_\theta T)-\operatorname{Tr}T
= (\cos\theta-1)(t_{ii}+t_{jj}) + \sin\theta(t_{ij}-t_{ji}).
$$

La fonction de $\theta$ à gauche atteint son maximum en $0$. Sa dérivée en $0$ s'annule, d'où $t_{ij}=t_{ji}$. Cette égalité vaut pour tout couple $i<j$, donc **$T$ est symétrique**, y compris en dimension $1$.

**b)** Pour tout vecteur unitaire $x$, notons $P_x$ le projecteur orthogonal sur $\mathbb R x$. La réflexion $I_E-2P_x$ est orthogonale. L'hypothèse donne

$$
\operatorname{Tr}T-2\operatorname{Tr}(P_xT)\leq \operatorname{Tr}T.
$$

Dans une base orthonormée commençant par $x$, le seul terme diagonal éventuellement non nul de $P_xT$ vaut $\langle Tx,x\rangle$. Ainsi, $\langle Tx,x\rangle\geq 0$ pour tout $x$ unitaire. Par homogénéité, **$T$ est positif**.

> [!METHODE]
> Avec la convention $R_\theta e_i=\cos\theta\,e_i+\sin\theta\,e_j$, les deux coefficients diagonaux modifiés de $R_\theta T$ valent respectivement $\cos\theta\,t_{ii}-\sin\theta\,t_{ji}$ et $\sin\theta\,t_{ij}+\cos\theta\,t_{jj}$. Le terme en sinus mesure donc la différence entre deux entrées opposées par transposition. Une famille de rotations à un seul paramètre suffit pour tester chaque paire d’entrées.

> [!PIEGE]
> Dans b), la réflexion est autorisée parce que l’hypothèse concerne tous les automorphismes orthogonaux. En dimension supérieure, changer simultanément deux signes donnerait seulement une information sur la somme de deux coefficients diagonaux.

### Q11

> [!INDICATION]
> Pour prouver que $G$ est fermé, traduire la propriété d’isométrie partielle en une équation grâce aux Q5 et Q6. Pour la bornitude, décomposer un vecteur suivant le noyau et son orthogonal.

> [!INDICATION]
> Après avoir choisi un maximiseur, le multiplier à gauche par un automorphisme orthogonal. Vérifier l’admissibilité du produit, puis reconnaître l’hypothèse de Q10.

#### Solution

D'après les Q5 et Q6, l'ensemble $G$ est défini par les deux équations

$$
(V^*V)^2=V^*V.
$$

$$
V^*VA=A.
$$

Ces équations polynomiales en les coefficients de $V$ donnent un ensemble fermé. De plus, tout $V$ partiellement isométrique est contractant. En effet, décomposons $x=x_0+x_1$ suivant $\ker V$ et $(\ker V)^\perp$. Comme $Vx=Vx_1$,

$$
\begin{aligned}
\lVert Vx\rVert &= \lVert x_1\rVert \\
&\leq \lVert x\rVert.
\end{aligned}
$$

Chaque coefficient de $V$ est donc de valeur absolue au plus $1$ en base orthonormée. Ainsi, $G$ est compact. Il contient $I_E$, et $f$ est continue puisque linéaire en les coefficients de $V$. **La fonction $f$ est bornée et atteint son maximum sur $G$.**

Soit $V_0$ un maximiseur. Pour tout automorphisme orthogonal $R$, on a

$$
(RV_0)^*(RV_0)=V_0^*V_0.
$$

Il en résulte que $RV_0\in G$, donc

$$
\operatorname{Tr}(RV_0A)\leq \operatorname{Tr}(V_0A).
$$

La Q10 montre que $T=V_0A$ est symétrique positif. De plus,

$$
\begin{aligned}
T^2 &= T^*T \\
     &= A^*V_0^*V_0A \\
     &= A^*A.
\end{aligned}
$$

L'unicité de la racine carrée symétrique positive donne

$$
\boxed{V_0A=|A|}.
$$

> [!METHODE]
> En dimension finie, identifier les endomorphismes à leurs $n^2$ coefficients permet d’utiliser le théorème des bornes atteintes sur un fermé borné non vide. La définition de l’isométrie partielle porte sur un sous-espace qui dépend de $V$. L’équation polynomiale sert précisément à exprimer la fermeture sans faire varier l’orthogonal du noyau dans l’argument.

> [!METHODE]
> Pour exploiter une propriété du maximum, chercher des transformations qui préservent les contraintes. Ici, la multiplication à gauche par $R$ préserve le produit avec l’adjoint qui figure dans les deux équations de $G$. En particulier, la description vaut pour chaque maximiseur et la valeur maximale est $\operatorname{Tr}|A|$.

### Q12

> [!INDICATION]
> Pour a), déplacer un facteur sous la trace afin de faire apparaître le projecteur de Q5c). Choisir ensuite une base adaptée à son image.

> [!INDICATION]
> Pour b), utiliser la racine carrée de $A$ dans chacun des produits scalaires indiqués. Appliquer Cauchy–Schwarz aux deux familles de vecteurs et identifier les sommes de carrés par une trace.

#### Solution

**a)** Par cyclicité de la trace,

$$
\operatorname{Tr}(V^*AV)=\operatorname{Tr}(AVV^*).
$$

D'après la Q5c, $VV^*$ est le projecteur orthogonal sur $\operatorname{Im}V$. Soit $(e_i)$ une base orthonormée dont les $r$ premiers vecteurs forment une base de $\operatorname{Im}V$. Comme tous les $\langle Ae_i,e_i\rangle$ sont positifs ou nuls,

$$
\begin{aligned}
\operatorname{Tr}(AVV^*) &= \sum_{i=1}^r \langle Ae_i,e_i\rangle \\
&\leq \sum_{i=1}^n \langle Ae_i,e_i\rangle \\
&= \operatorname{Tr}A.
\end{aligned}
$$

**b)** Posons $S=A^{1/2}$ et prenons une base orthonormée $(e_i)$. Écrivons $A=S^2$ dans la trace et faisons passer $UV$ puis $S$ de l’autre côté du produit scalaire. On obtient

$$
\operatorname{Tr}(UVA)=\sum_{i=1}^n\langle S e_i,S V^*U^*e_i\rangle.
$$

Cauchy–Schwarz dans $E^n$ donne

$$
\operatorname{Tr}(UVA)
\leq
\left(\sum_{i=1}^n\lVert S e_i\rVert^2\right)^{1/2}
\left(\sum_{i=1}^n\lVert S V^*U^*e_i\rVert^2\right)^{1/2}.
$$

La première somme vaut $\operatorname{Tr}A$. La seconde vaut $\operatorname{Tr}(UVAV^*U^*)$. L'endomorphisme $VAV^*$ est symétrique positif, car sa forme quadratique en $x$ vaut $\langle AV^*x,V^*x\rangle$. La Q12a appliquée à $U^*$ avec $VAV^*$, puis à $V^*$ avec $A$, donne

$$
\begin{aligned}
\operatorname{Tr}(UVAV^*U^*) &\leq \operatorname{Tr}(VAV^*) \\
&\leq \operatorname{Tr}A.
\end{aligned}
$$

Comme $\operatorname{Tr}A\geq 0$, il vient

$$
\boxed{\operatorname{Tr}(UVA)\leq\operatorname{Tr}A}.
$$

> [!METHODE]
> Pour toute application linéaire $M$ et toute base orthonormée $(e_i)$, on a
>
> $$
> \sum_{i=1}^n\|Me_i\|^2=\operatorname{Tr}(M^*M).
> $$
>
> Chaque terme est une entrée diagonale de $M^*M$. Ici, pour $M=SV^*U^*$, la composition avec son adjoint introduit $S^2$, qui vaut $A$. On applique ensuite a) successivement aux deux isométries partielles adjointes.

> [!PIEGE]
> Le produit $UV$ peut perdre la propriété d’isométrie partielle, comme en Q7. Il reste contractant, propriété qui donne aussi une preuve directe de b). Dans une base orthonormée de vecteurs propres de $A$ associée aux valeurs propres $\lambda_i\geq0$,
>
> $$
> \begin{aligned}
> \operatorname{Tr}(UVA) &= \sum_{i=1}^n\lambda_i\langle UV e_i,e_i\rangle\\
> &\leq \sum_{i=1}^n\lambda_i\\
> &= \operatorname{Tr}A.
> \end{aligned}
> $$
>
> La majoration terme à terme vient de Cauchy–Schwarz et de la contraction de $U$ puis de $V$.

### Q13

> [!INDICATION]
> Partir d’une trace appliquée à un endomorphisme symétrique positif construit à partir de $A$. Séparer la vérification des trois axiomes.

> [!INDICATION]
> Pour l’inégalité triangulaire, écrire la trace de la somme en utilisant l’isométrie partielle associée à cette somme. Transformer chaque terme à l’aide de l’isométrie partielle associée au terme correspondant.

#### Solution

Pour tout $A\in\operatorname{End}E$, posons

$$
\boxed{N(A)=\operatorname{Tr}|A|}.
$$

Les valeurs propres de $|A|$ sont positives ou nulles. Ainsi $N(A)\geq0$, avec égalité seulement si $|A|=0$. Or $\ker |A|=\ker A$, donc cela équivaut à $A=0$. La Q3b donne, pour tout réel $k$,

$$
N(kA)=|k|N(A).
$$

Pour tout endomorphisme $X$, notons $U_X$ l'isométrie partielle de la Q8. On a $|X|=U_X X$ et $X=U_X^*|X|$. Pour $A,B\in\operatorname{End}E$, on en déduit

$$
\begin{aligned}
N(A+B) &= \operatorname{Tr}\bigl(U_{A+B}(A+B)\bigr) \\
&= \operatorname{Tr}(U_{A+B}U_A^*|A|)
 + \operatorname{Tr}(U_{A+B}U_B^*|B|) \\
&\leq \operatorname{Tr}|A|+\operatorname{Tr}|B|.
\end{aligned}
$$

La dernière inégalité découle de la Q12b, puisque $U_A^*$ et $U_B^*$ sont partiellement isométriques. Ainsi, **$N$ est une norme**. Si $A$ est symétrique positif, alors $A$ est lui-même la racine carrée symétrique positive de $A^*A$. On a donc **$N(A)=\operatorname{Tr}A$**.

> [!PIEGE]
> L’ensemble admissible $G$ de Q11 varie avec l’endomorphisme $A$. Pour majorer les deux termes de la somme avec un même facteur à gauche, la preuve principale utilise Q12b). Elle fonctionne quels que soient les noyaux des endomorphismes additionnés.

> [!METHODE]
> Une autre preuve de l’inégalité triangulaire consiste à maximiser sur un ensemble fixe. L’isométrie de Q8 envoie $\operatorname{Im}A$ sur $\operatorname{Im}|A|$. Ces deux sous-espaces ont donc la même dimension. Choisissons une base orthonormée dans chacun de leurs orthogonaux et envoyons terme à terme la première sur la seconde. On prolonge ainsi l’isométrie en un automorphisme orthogonal $R_A$, qui vérifie $R_AA=|A|$. Comme tout automorphisme orthogonal appartient à $G$ pour tout $A$, Q11 donne alors
>
> $$
> N(A)=\max_{R\in O(E)}\operatorname{Tr}(RA).
> $$
>
> Pour un même $R\in O(E)$, chaque terme de $\operatorname{Tr}(RA)+\operatorname{Tr}(RB)$ est majoré par son maximum. En maximisant la somme, on retrouve l’inégalité triangulaire.

## Bilan

- **Réduction spectrale.** Pour construire une racine carrée symétrique positive, définir son action sur chaque sous-espace propre. Refaire Q1b) avec deux valeurs propres opposées aide à identifier le rôle de l’hypothèse de positivité.
- **Adjoint et projection.** Le produit $U^*U$ est le projecteur sur $(\ker U)^\perp$ et $UU^*$ celui sur $\operatorname{Im}U$. Dans un calcul matriciel, nommer les deux sous-espaces avant d’utiliser les projecteurs.
- **Construction sur une image.** La règle de Q8 part des antécédents, descend à l’image, puis se prolonge sur l’orthogonal. La même démarche sert chaque fois qu’une application linéaire est donnée par son action sur les images d’une autre.
- **Optimisation de la trace.** En Q10, une rotation dans un plan teste la symétrie et une réflexion teste la positivité dans une direction. En Q11, vérifier que la contrainte est conservée sous ces transformations permet d’appliquer Q10 à un maximiseur.
- **Inégalité triangulaire.** En Q13, le choix de l’isométrie partielle associée à la somme fixe le facteur de gauche. Q12b) permet ensuite de majorer les deux contributions. Les prérequis à retravailler sont la cyclicité de la trace, Cauchy–Schwarz dans un produit d’espaces euclidiens et les axiomes d’une norme.

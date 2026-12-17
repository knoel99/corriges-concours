# X P prime — Deuxième composition de mathématiques 1993 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures pose un problème d'algèbre euclidienne. Étant donnée une famille $V=(v_1,\ldots,v_n)$ de $\mathbb R^n$, peut-on l'obtenir en appliquant le même projecteur à chacun des vecteurs d'une base orthonormée ? Quand la réponse est affirmative, il faut retrouver tous les projecteurs et toutes les bases qui conviennent.

- **Partie I, Q1 à Q3.** Le rang maximal est immédiat. En rang un, la géométrie des sphères et la liberté de compléter une base orthonormée permettent de décrire les solutions.
- **Partie II, Q4 et Q5.** Les calculs sur les adjoints, le théorème spectral et le prolongement des isométries donnent les outils du problème général.
- **Partie III, Q6 à Q9.** On construit un endomorphisme indépendant de la base. Son spectre fournit les deux conditions d'existence et une construction des couples solutions.

Sur les quatre heures, Q1, Q4 a) et Q6 sont des points d'entrée courts. Si le dénombrement de Q2 ou le paramétrage de Q3 prend du temps, on peut avancer sur la partie II, qui est indépendante. Garder du temps pour Q9 b), où deux choix successifs sont à justifier. Après avoir lu une indication, reprendre le calcul avant d'ouvrir la solution.

On conserve les notations $X_V=\operatorname{Vect}(v_1,\ldots,v_n)$ et $d_V=\dim X_V$. L'adjoint d'un endomorphisme $A$ est noté $A^*$, et le produit scalaire est noté $\langle \cdot,\cdot\rangle$.

## Partie I — Cas particuliers

**Rappel de cours.** Un endomorphisme $P$ vérifiant $P^2=P$ fixe son image. La décomposition $x=P(x)+(x-P(x))$ montre que l'espace est la somme directe de son image et de son noyau. Ces sous-espaces peuvent être obliques. Un projecteur est orthogonal exactement lorsque son noyau est l'orthogonal de son image.

### Q1

> [!INDICATION]
> Puisque $F$ est une base, que peut-on dire de l'image de $P$ à partir des seules images des $f_i$ ? Que fait un projecteur sur sa propre image ?

#### Solution

Si $(F,P)$ est une solution, les $P(f_i)$ engendrent l'image de $P$, puisqu'on prend les images des vecteurs d'une base. Ainsi $\operatorname{Im}P=X_V$.

Pour $d_V=n$, le projecteur est surjectif et fixe tout vecteur de son image, donc $P=I_{\mathbb R^n}$. Alors $f_i=v_i$ pour tout $i$.

**Il y a une unique solution $(V,I_{\mathbb R^n})$ si $V$ est une base orthonormée. Dans les autres cas, il n'y a aucune solution.**

### Q2

> [!INDICATION]
> Choisir un vecteur unitaire sur la droite image et représenter la coordonnée de $P(x)$ sur ce vecteur par un produit scalaire. Traduire l'idempotence en évaluant $P$ sur la droite image.

> [!INDICATION]
> Lire les coordonnées du vecteur représentant la forme linéaire dans la base $F$. Une fois la norme fixée, compter les vecteurs possibles, puis les façons de compléter l'isométrie entre deux droites.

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

Fixons un vecteur unitaire dans $a^\perp$. Son image peut être l'un ou l'autre des deux vecteurs unitaires de $p^\perp$. Ces deux choix produisent deux bases ordonnées distinctes. Pour deux $w$ distincts, c'est déjà le projecteur qui change, puisque $p$ est le représentant unique de la forme linéaire.

**En dimension deux, il y a zéro solution si $s<1$, deux si $s=1$ et quatre si $s>1$.**

> [!METHODE]
> Dans un dénombrement de couples, repérer d'abord les choix qui déterminent le premier objet. Compter ensuite les possibilités pour le second lorsque le premier est fixé.

### Q3

> [!INDICATION]
> Reprendre les deux contraintes sur le vecteur $p$ de Q2. Dans quel sous-espace se trouve sa composante libre ?

> [!INDICATION]
> Une fois une application orthogonale envoyant $a$ sur $p$ choisie, comparer les autres à cette application. Que peut faire une application orthogonale qui fixe $a$ ?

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

Les conditions sur $p$ décrivent l'intersection de la sphère de rayon $\rho$ centrée à l'origine avec l'hyperplan affine des vecteurs dont la composante sur $u$ vaut un.

Le centre de la section est $u$, à distance $1$ de l'origine. Quand $\rho=1$, l'hyperplan est tangent. Quand $\rho>1$, la section est une sphère dans un espace affine de dimension $n-1$, d'où l'exposant $n-2$.

Pour expliciter le choix de $U$, complétons $a/\rho$ et $u$ en deux bases orthonormées. Soit $L$ l'application orthogonale qui envoie la première base sur la seconde.

Pour chaque $p=u+w$, posons $z=p/\rho$ et $b=(u+z)/\lVert u+z\rVert$. Comme $\langle z,u\rangle=1/\rho>0$, le vecteur $b$ est défini. L'application

$$
H_z(x)=2\langle b,x\rangle b-x
$$

est orthogonale, car elle fixe $\mathbb R b$ et change le signe sur $b^\perp$. De plus, $\lVert u+z\rVert^2=2(1+\langle u,z\rangle)$ donne $H_z u=z$.

En effet, $2\langle b,u\rangle b$ vaut $u+z$ après substitution de $b$. Par conséquent $H_zLa=p$.

Toutes les applications orthogonales envoyant $a$ sur $p$ sont alors

$$
U=H_zL(I_{\mathbb R a}\oplus R)
$$

où $R$ parcourt le groupe orthogonal de $a^\perp$. En effet, $(H_zL)^{-1}U$ fixe $a$ et laisse $a^\perp$ stable.

On obtient la base par $f_i=U\varepsilon_i$ et le projecteur par $P(x)=\langle p,x\rangle u$.

**Pour $s=1$, les solutions sont en bijection avec $\mathrm O(\mathbb R^{n-1})$. Pour $s>1$, elles sont en bijection avec $S^{n-2}\times\mathrm O(\mathbb R^{n-1})$. Pour $s<1$, il n'y a aucune solution.**

## Partie II — Produits avec l'adjoint

**Rappel de cours.** Si $M$ est un endomorphisme d'un espace euclidien, l'identité $\langle Mx,y\rangle=\langle x,M^*y\rangle$ caractérise l'adjoint. Elle donne $(\operatorname{Im}M)^\perp=\ker M^*$ en faisant varier $x$. Le théorème spectral fournit une base orthonormée de vecteurs propres pour tout endomorphisme autoadjoint.

### Q4

> [!INDICATION]
> En a), prendre le produit scalaire de $A^*Ax$ avec $x$, puis appliquer le résultat à $A^*$. Pour les images, passer aux orthogonaux.

> [!INDICATION]
> En b), appliquer $A$ à une relation de vecteur propre. Chercher ensuite une application inverse pour une valeur propre non nulle et traiter zéro à l'aide du rang.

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

On peut vérifier les deux compositions sur un vecteur. Pour $x$ dans l'espace propre de $A^*A$, l'application de $A$ puis de $\lambda^{-1}A^*$ donne

$$
\lambda^{-1}A^*Ax=x
$$

Pour $y$ dans l'autre espace propre, la composition en sens inverse donne

$$
\lambda^{-1}AA^*y=y
$$

En outre, d'après a) et le théorème du rang,

$$
\dim\ker(AA^*)=n-\dim\operatorname{Im}A
$$

$$
\dim\ker(A^*A)=n-\dim\operatorname{Im}A
$$

Les deux produits étant autoadjoints, ils sont diagonalisables. **Ils ont les mêmes valeurs propres, avec les mêmes multiplicités.**

### Q5

> [!INDICATION]
> Comparer les normes de $A^*x$ et de $B^*x$ et regarder ce que devient l'équation $A=BU$ lorsqu'on prend l'adjoint.

> [!INDICATION]
> Isoler le sous-espace où l'équation détermine $U$. Prolonger l'application en complétant des bases orthonormées, puis examiner la liberté dans le choix du prolongement.

#### Solution

**a)** L'hypothèse $AA^*=BB^*$ donne pour tout $x$

$$
\lVert A^*x\rVert^2=\lVert B^*x\rVert^2
$$

Les applications $A^*$ et $B^*$ ont donc même noyau. La correspondance

$$
U_0(A^*x)=B^*x
$$

est bien définie. Deux antécédents de $A^*x$ diffèrent d'un élément de $\ker A^*$, qui est aussi le noyau de $B^*$. Ils donnent donc la même image par $U_0$.

La linéarité découle de la formule et la conservation des normes suffit pour celle des produits scalaires par polarisation. Enfin, tout élément de $\operatorname{Im}B^*$ est de la forme $U_0(A^*x)$. Ainsi $U_0$ est une isométrie linéaire surjective de $\operatorname{Im}A^*$ sur $\operatorname{Im}B^*$.

Ces images ont donc même dimension, ainsi que leurs orthogonaux. Pour prolonger $U_0$, on choisit une base orthonormée de chaque orthogonal et on associe les vecteurs correspondants. L'application orthogonale $U$ ainsi obtenue vérifie $UA^*=B^*$, d'où $AU^*=B$ en prenant l'adjoint.

$$
\boxed{A=BU}
$$

**b)** Réciproquement, si $U$ est orthogonale et $A=BU$, on prend l'adjoint de l'égalité. En composant à gauche par $U$, on obtient $UA^*=B^*$. La restriction de $U$ à $\operatorname{Im}A^*$ est ainsi fixée.

L'orthogonal de $\operatorname{Im}A^*$ est $\ker A$. Celui de $\operatorname{Im}B^*$ est $\ker B$.

**Tous les $U$ cherchés sont les prolongements de $U_0$ par une isométrie surjective arbitraire $\ker A\to\ker B$.**

Si le noyau est non nul, une telle isométrie et son opposée donnent des prolongements distincts. **L'unicité équivaut à l'inversibilité de $A$, ou, de façon équivalente, à celle de $B$.**

> [!PIEGE]
> Dans $A=BU$, l'application orthogonale agit à droite. Prendre l'adjoint avant de chercher les vecteurs sur lesquels elle est imposée. L'hypothèse porte sur $AA^*$ et $BB^*$. La restriction de $U$ se lit sur $\operatorname{Im}A^*$.

## Partie III — Résolution générale

L'ordre des deux facteurs avec l'adjoint est lié au problème. La base des antécédents peut être transformée par une application orthogonale, tandis que les vecteurs images $v_i$ restent fixés. Q6 construit l'endomorphisme qui enregistre les données du côté des images.

### Q6

> [!INDICATION]
> Développer $A_{V,E}^*x$ dans la base $E$. Calculer chaque coordonnée par la définition de l'adjoint, puis appliquer $A_{V,E}$ à ce développement.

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

On retrouve aussi le noyau directement à partir de la formule obtenue. Le produit scalaire avec $x$ donne

$$
\langle T_V x,x\rangle=\sum_{i=1}^n\langle v_i,x\rangle^2
$$

Si $x$ est dans le noyau, tous les termes du membre de droite s'annulent, donc $x$ est orthogonal à chacun des $v_i$. La réciproque se lit dans l'expression de $T_Vx$.

### Q7

> [!INDICATION]
> Dans le sens direct, faire intervenir la base $F$ dans la définition de $T_V$. Dans l'autre sens, fixer une base $E$ et utiliser Q5 pour changer la base des antécédents.

#### Solution

Si $(F,P)$ est solution, $P=A_{V,F}$. L'indépendance établie en Q6 entraîne $T_V=PP^*$.

Réciproquement, soit $P$ idempotent avec $T_V=PP^*$. Fixons une base orthonormée $E$ et posons $A=A_{V,E}$.

Comme $AA^*=PP^*$, Q5 fournit un automorphisme orthogonal $U$ tel que $A=PU$.

En prenant $f_i=Ue_i$, on obtient une base orthonormée $F$. Comme $PU=A$, on a $P(f_i)=v_i$ pour tout $i$.

**Le problème admet donc des solutions si et seulement si $T_V=PP^*$ pour un endomorphisme idempotent $P$.**

> [!METHODE]
> Pour vérifier le sens du changement de base, tester la composition sur un seul vecteur $e_i$. On veut arriver à $v_i$ en passant par $f_i$, ce qui fixe l'ordre des deux applications. Dans le produit avec l'adjoint, les deux facteurs orthogonaux adjacents se simplifient.

### Q8

> [!INDICATION]
> Écrire la formule de Q6 lorsque tous les $v_i$ sont proportionnels au même vecteur unitaire. Reprendre l'écriture de $P$ de Q2 pour calculer $PP^*$ et comparer les coefficients.

#### Solution

Dans le cas de rang un, reprenons le vecteur unitaire $u\in X_V$ et le réel $s=\sum_i\lVert v_i\rVert^2$. Si $\pi_{X_V}$ désigne la projection orthogonale sur $X_V$, Q6 donne

$$
T_V=s\,\pi_{X_V}
$$

Pour $PP^*=T_V$, l'image de $P$ doit être $X_V$ d'après Q4 a). Tout projecteur sur cette droite s'écrit $P(x)=\langle u+w,x\rangle u$ avec $w\in u^\perp$. Son adjoint est donné par $P^*(x)=\langle u,x\rangle(u+w)$, de sorte que

$$
PP^*=(1+\lVert w\rVert^2)\,\pi_{X_V}
$$

Le coefficient obtenu est la norme au carré de $u+w$. Le terme $1$ provient du fait que le projecteur fixe la droite image. La composante $w$ mesure le terme supplémentaire, dû à l'action du projecteur sur l'orthogonal de cette droite.

L'équation de Q7 se ramène donc à $\lVert w\rVert^2=s-1$. Pour $n\ge 2$, en particulier dans le cas de Q3, $u^\perp$ contient un vecteur unitaire et cette équation est réalisable exactement lorsque

$$
\boxed{\sum_{i=1}^n\lVert v_i\rVert^2\ge 1}
$$

### Q9

> [!INDICATION]
> L'équation de Q7 fixe l'image du projecteur. Décomposer l'espace orthogonalement selon cette image et son orthogonal, puis repérer le seul bloc de $P$ qui reste libre.

> [!INDICATION]
> Calculer le produit par l'adjoint. Pour construire le bloc libre, diagonaliser la restriction de $T_V$ à son image et examiner la dimension du domaine du bloc libre.

> [!INDICATION]
> Pour décrire toutes les solutions, partir des images des vecteurs propres par l'adjoint du bloc libre. Une fois $P$ fixé, revenir à Q5 pour obtenir toutes les bases possibles.

#### Solution

**a)** Posons $X=X_V$, $Y=X^\perp$ et $d=d_V$. Par Q4 a), l'équation $PP^*=T_V$ impose $\operatorname{Im}P=X$.

Tout projecteur d'image $X$ fixe $X$. Sa restriction à $Y$ est une application linéaire $C:Y\to X$. Dans la décomposition orthogonale $X\oplus Y$, on obtient

$$
P=\begin{pmatrix} I_X & C \\ 0 & 0 \end{pmatrix}
$$

Réciproquement, tout endomorphisme de cette forme est idempotent et a pour image $X$.

Pour $x\in X$ et $y\in Y$, on a $P(x+y)=x+C(y)$. Ce vecteur appartient à $X$, où une deuxième application de $P$ le fixe.

L'adjoint s'obtient en transposant les blocs et en remplaçant $C$ par $C^*:X\to Y$, car les deux sous-espaces sont orthogonaux. Le calcul donne

$$
PP^*=\begin{pmatrix} I_X+CC^* & 0 \\ 0 & 0 \end{pmatrix}
$$

Notons $T_X=T_V|_X$. C'est un endomorphisme de $X$, autoadjoint, dont les valeurs propres sont précisément les valeurs propres strictement positives de $T_V$ avec leurs multiplicités. La condition $PP^*=T_V$ équivaut à

$$
T_X-I_X=CC^*
$$

Le membre de droite est positif et de rang au plus $\dim Y=n-d$. Toute valeur propre positive de $T_V$ est donc au moins égale à $1$. De plus, le nombre $r$ de celles strictement supérieures à $1$ est au plus $n-d$, avec multiplicité.

Soustraire $I_X$ diminue de $1$ chacune des valeurs propres sur $X$. Une valeur égale à $1$ devient nulle et ne contribue donc pas au rang du produit $CC^*$.

Les valeurs propres nulles de $T_V$ correspondent à $Y$, qui reste dans le noyau du produit $PP^*$.

Réciproquement, supposons ces deux conditions vérifiées. Choisissons une base orthonormée $(x_1,\ldots,x_d)$ de $X$ formée de vecteurs propres de $T_X$.

Notons $\lambda_i$ la valeur propre associée à $x_i$. Les $r$ premières sont choisies strictement supérieures à $1$.

Puisque $r\le \dim Y$, on peut choisir une famille orthonormée $(y_1,\ldots,y_r)$ de $Y$. Définissons $C:Y\to X$ par

$$
C(y)=\sum_{i=1}^r \sqrt{\lambda_i-1}\,\langle y_i,y\rangle x_i
$$

L'adjoint envoie $x_i$ sur $\sqrt{\lambda_i-1}\,y_i$ si $i\le r$ et sur le vecteur nul sinon.

L'orthonormalité des $y_i$ donne $CC^*x_i=(\lambda_i-1)x_i$ pour tout $i$, ce qui fournit le projecteur voulu. On conclut par Q7.

**Toutes les valeurs propres non nulles de $T_V$ doivent être au moins égales à $1$. Il doit y en avoir au plus $n-d_V$ strictement supérieures à $1$, avec multiplicité. Ces deux conditions sont suffisantes.**

Pour voir le rôle de la condition de rang, considérons la famille $(\sqrt{2}\,\varepsilon_1,\sqrt{2}\,\varepsilon_2,0)$ en dimension trois. Le spectre de $T_V$ se lit sur sa matrice dans la base canonique.

$$
\operatorname{Mat}(T_V)=\begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 0 \end{pmatrix}
$$

Dans ce cas $T_X-I_X$ a rang deux et $Y$ est une droite. Tout produit $CC^*$ obtenu à partir de $C:Y\to X$ a donc rang au plus un, ce qui exclut l'existence d'un couple solution.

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

par une isométrie surjective $\ker A\to\ker P$ arbitraire. Les deux noyaux ont dimension $n-d$.

Décomposons $e_i$ suivant $\operatorname{Im}A^*\oplus\ker A$. La seconde composante est $\pi_{\ker A} e_i$, où $\pi_{\ker A}$ est la projection orthogonale sur $\ker A$.

La restriction de $A^*$ à $X$ est un isomorphisme sur son image, puisque $\ker A^*=Y$. La première composante s'écrit donc $A^*x$ pour un unique $x\in X$. En appliquant $A$ à la décomposition, il vient

$$
T_Xx=v_i
$$

L'application $U$ envoie la première composante sur $P^*x$. Elle agit sur la seconde par l'isométrie choisie $J$. On obtient ainsi

$$
f_i=P^*T_X^{-1}v_i+J(\pi_{\ker A}e_i)
$$

En regroupant les $f_i$, on obtient

$$
\boxed{F=(Ue_1,\ldots,Ue_n)}
$$

On retrouve $C$ en restreignant $P$ à $Y$. L'application $U$ est déterminée par l'image de la base $E$, qui est $F$.

**Les solutions sont donc exactement les couples obtenus en choisissant la famille orthonormée de $Y$ puis le prolongement orthogonal propre à ce $P$.**

## Bilan

- **Reconnaître ce que les images déterminent.** Dès que les $f_i$ forment une base, les $v_i$ engendrent l'image du projecteur. En rang un, sa description revient à un vecteur de norme imposée et à une équation de produit scalaire.
- **Réviser le passage aux orthogonaux.** Les relations entre adjoint, noyau et image servent à comparer deux endomorphismes et à identifier les sous-espaces sur lesquels une isométrie peut être choisie librement.
- **Construire à partir du spectre.** Pour écrire un endomorphisme autoadjoint sous la forme $CC^*$, vérifier sa positivité et le nombre de directions orthogonales disponibles dans le domaine de $C$. Dans une base propre, les coefficients du facteur sont les racines carrées des valeurs propres.
- **Vérifier les cas extrêmes.** En rang maximal, $Y$ est nul, donc $T_V$ doit être l'identité et le projecteur est l'identité. En rang un avec $n\ge 2$, la contrainte de rang est automatique et le seuil sur l'unique valeur propre positive rend le résultat de la partie I.

# X-ENS P prime — Première composition de mathématiques 1989 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment mesurer l’écart entre deux sous-espaces d’un espace euclidien ? À chaque sous-espace on associe son projecteur orthogonal. On peut alors soustraire les deux projecteurs et prendre la norme de leur différence. On interprète d’abord cette distance pour deux droites, puis on cherche les positions relatives qui la rendent minimale ou maximale en dimension quelconque.

- **Partie I, Q1 à Q3.** On construit une norme sur les endomorphismes et on la compare à la norme d’opérateur. La traduction matricielle de la trace et le théorème spectral permettent d’avancer rapidement.
- **Partie II, Q4 à Q8.** On étudie les images des projecteurs proches, puis on construit de deux façons une isométrie entre des sous-espaces de même dimension. La Q8 demande une attention particulière à l’ordre des facteurs.
- **Partie III, Q9 à Q11.** On relie la distance à la trace d’un produit. La difficulté consiste à obtenir des bornes sans hypothèse de commutation, avant d’examiner les cas d’égalité.

Sur les **quatre heures** de l’épreuve, on peut réserver 40 minutes à la partie I, 1 h 30 à la partie II et 1 h 35 à la partie III, en gardant 15 minutes de relecture. Les Q4 et Q5 sont accessibles indépendamment des majorations de Q3. En cas de blocage sur la racine carrée de Q8, on peut reprendre en Q9 avec les propriétés élémentaires des projecteurs.

Les onze questions suivent les repères du fac-similé commun. Les lettres propres à M′ sont omises et les deux cas demandés en P′ sont détaillés en Q10.b.

**Notations.** L’espace euclidien réel $E$ est de dimension $n\ge 2$. On note $\mathcal L$ l’espace de ses endomorphismes et $I$ l’identité. L’adjoint de $a$ s’écrit $a^*$.

Dans $ab$, on applique d’abord $b$. La norme d’un vecteur est $\|x\|$. Pour un endomorphisme, on distingue la norme $|a|$ définie en Q1 et la norme d’opérateur $\|a\|_{\mathrm{op}}$, notée avec trois barres dans l’énoncé.

## Partie I

**Rappel de cours.** Dans une base orthonormée, la matrice de l’adjoint est la transposée. La trace se calcule dans n’importe quelle base et vérifie $\operatorname{tr}(ab)=\operatorname{tr}(ba)$. Le choix de la base permet donc de simplifier les calculs sans changer le résultat.

### Q1

> [!INDICATION]
> Écrire un coefficient diagonal du produit de la transposée de $A$ par $B$. Quelles colonnes interviennent ?

> [!INDICATION]
> Pour c, écrire séparément un coefficient de $AB$. Appliquer Cauchy-Schwarz avant de sommer sur les deux indices libres.

#### Solution

**a. Passer de la trace à un produit scalaire connu.** Fixons une base orthonormée $(e_1,\ldots,e_n)$ et notons $A,B$ les matrices de $a,b$. Le coefficient diagonal d’indice $j$ de la matrice de $a^*b$ vaut $\langle a^*be_j,e_j\rangle$. La définition de l’adjoint donne alors

$$
\begin{aligned}
(a\mid b)&=\operatorname{tr}(a^*b)\\
&=\sum_j\langle ae_j,be_j\rangle\\
&=\sum_{i,j}A_{ij}B_{ij}.
\end{aligned}
$$

La dernière somme est bilinéaire et symétrique. Pour $b=a$, on obtient une somme de carrés. Si elle est nulle, toutes les colonnes de $A$ le sont, donc $a$ est nul. On a bien **un produit scalaire sur $\mathcal L$**. Pour sa norme, retenons les deux expressions

$$
\begin{aligned}
|a|^2&=\sum_j\|ae_j\|^2\\
&=\sum_{i,j}A_{ij}^2.
\end{aligned}
$$

**b.** Passer à l’adjoint échange les indices $i$ et $j$. La somme des carrés reste donc inchangée et

$$\boxed{|a^*|=|a|}$$

**c.** Dans le calcul de $(AB)_{ij}$, on multiplie une ligne de $A$ par une colonne de $B$. C’est le produit scalaire de deux vecteurs de $\mathbb R^n$. Par Cauchy-Schwarz,

$$
\begin{aligned}
(AB)_{ij}^2&=\left(\sum_k A_{ik}B_{kj}\right)^2\\
&\le \left(\sum_k A_{ik}^2\right)\left(\sum_k B_{kj}^2\right).
\end{aligned}
$$

Le premier facteur dépend seulement de $i$ et le second seulement de $j$. Par distributivité,

$$
\begin{aligned}
|ab|^2&\le \left(\sum_{i,k} A_{ik}^2\right)\left(\sum_{k,j} B_{kj}^2\right)\\
&=|a|^2|b|^2.
\end{aligned}
$$

Les normes étant positives ou nulles, on conclut que

$$\boxed{|ab|\le |a|\,|b|}$$

> [!METHODE]
> La formule par colonnes s’utilise aussi sans écrire de matrice. Si l’on connaît une majoration de $\|ax\|$ pour tout vecteur $x$, on peut l’appliquer à chaque vecteur d’une base orthonormée, puis sommer les carrés.

### Q2

> [!INDICATION]
> Chercher quel endomorphisme symétrique permet d’écrire $\|ax\|^2$ comme un produit scalaire avec $x$.

> [!INDICATION]
> Dans une base propre orthonormée, utiliser la contrainte sur les coordonnées d’un vecteur unitaire. Pour tester la meilleure constante, essayer un endomorphisme qui conserve toutes les longueurs.

#### Solution

**a.** Notons $S$ la sphère unité. Par définition,

$$\|a\|_{\mathrm{op}}=\sup_{x\in S}\|ax\|.$$

L’endomorphisme $a^*a$ est symétrique et

$$\langle a^*ax,x\rangle=\|ax\|^2.$$

**Rappel de cours.** Le théorème spectral donne une base orthonormée de vecteurs propres pour tout endomorphisme symétrique réel. Ici, en évaluant l’identité précédente sur chacun de ces vecteurs, on constate que les valeurs propres sont toutes positives ou nulles.

Notons-les $\lambda_1,\ldots,\lambda_n$, répétées selon leurs multiplicités et rangées par ordre croissant. La trace de $a^*a$ se lit sur la diagonale dans cette base, donc

$$\boxed{|a|=\sqrt{\sum_i\lambda_i}}$$

Pour un vecteur unitaire de coordonnées $x_i$ dans cette base, les carrés des coordonnées ont pour somme $1$. On en déduit

$$
\begin{aligned}
\|ax\|^2&=\sum_i\lambda_i x_i^2\\
&\le \lambda_n\sum_i x_i^2\\
&=\lambda_n.
\end{aligned}
$$

En prenant un vecteur propre unitaire associé à $\lambda_n$, on atteint la borne. Ainsi

$$\boxed{\|a\|_{\mathrm{op}}=\sqrt{\lambda_n}}$$

**b.** La somme contient son plus grand terme et les autres sont positifs ou nuls. D’autre part, elle contient $n$ termes, tous majorés par $\lambda_n$. En prenant les racines carrées des deux inégalités, on obtient

$$
\begin{aligned}
\|a\|_{\mathrm{op}}&\le |a|,\\
\frac{1}{\sqrt n}|a|&\le\|a\|_{\mathrm{op}}.
\end{aligned}
$$

La constante $1/\sqrt n$ convient donc. Pour établir son optimalité, choisissons $a=I$. Toutes les valeurs propres de $I^*I$ valent $1$.

Ainsi $|I|=\sqrt n$ tandis que $\|I\|_{\mathrm{op}}=1$. Toute constante admissible vérifie alors $K\sqrt n\le 1$. Finalement,

$$\boxed{K=\frac{1}{\sqrt n}}$$

> [!PIEGE]
> La formule de la norme d’opérateur fait intervenir les valeurs propres de $a^*a$. Un endomorphisme $a$ non nul peut avoir pour seule valeur propre zéro. Par exemple, dans le plan, l’application qui envoie $(x,y)$ sur $(y,0)$ a une norme d’opérateur égale à $1$.

### Q3

> [!INDICATION]
> Pour faire apparaître l’adjoint, exprimer la norme d’un vecteur à l’aide de ses produits scalaires avec les vecteurs unitaires.

> [!INDICATION]
> Pour b, utiliser la formule de Q1 sur les colonnes du produit. Pour obtenir la seconde estimation, passer à l’adjoint du produit entier.

#### Solution

**a.** Pour $z\in E$, Cauchy-Schwarz donne $|\langle z,y\rangle|\le\|z\|$ lorsque $y$ est unitaire. Si $z$ est non nul, le choix $y=z/\|z\|$ réalise l’égalité. Si $z$ est nul, tous les vecteurs unitaires conviennent. On a donc

$$\|z\|=\sup_{y\in S}|\langle z,y\rangle|.$$

Appliquons cette formule à $z=ax$. Les deux vecteurs unitaires variant indépendamment, on peut prendre le supremum sur $x$ en premier après avoir fait passer $a$ à droite.

$$
\begin{aligned}
\|a\|_{\mathrm{op}}&=\sup_{(x,y)\in S^2}|\langle ax,y\rangle|\\
&=\sup_{(x,y)\in S^2}|\langle x,a^*y\rangle|\\
&=\sup_{y\in S}\|a^*y\|\\
&=\|a^*\|_{\mathrm{op}}.
\end{aligned}
$$

**b.** Par homogénéité, la définition de la norme d’opérateur donne $\|az\|\le\|a\|_{\mathrm{op}}\|z\|$ pour tout vecteur $z$, y compris le vecteur nul. Appliquons cette inégalité à chaque $be_j$.

$$
\begin{aligned}
|ab|^2&=\sum_j\|a(be_j)\|^2\\
&\le\|a\|_{\mathrm{op}}^2\sum_j\|be_j\|^2\\
&=\|a\|_{\mathrm{op}}^2|b|^2.
\end{aligned}
$$

Il vient

$$\boxed{|ab|\le\|a\|_{\mathrm{op}}\,|b|}$$

Pour placer la norme d’opérateur sur le second facteur, utilisons l’identité $(ab)^*=b^*a^*$. Les deux normes sont conservées par passage à l’adjoint, d’après Q1.b et Q3.a. Ainsi

$$
\begin{aligned}
|ab|&=|b^*a^*|\\
&\le\|b^*\|_{\mathrm{op}}\,|a^*|\\
&=|a|\,\|b\|_{\mathrm{op}}.
\end{aligned}
$$

Ces deux majorations affinent celle de Q1.c puisque la norme d’opérateur est majorée par la norme issue de la trace.

## Partie II

On note $\mathcal P$ l’ensemble des projecteurs orthogonaux, $U=\operatorname{Im}f$ et $V=\operatorname{Im}g$. On va d’abord calculer la distance entre deux projecteurs de rang un, puis étudier ce qu’une petite distance impose aux images en dimension quelconque.

**Rappel de cours.** Tout sous-espace $U$ de $E$ admet un supplémentaire orthogonal $U^\perp$. Projeter orthogonalement sur $U$ revient à garder la composante dans $U$ de la décomposition de chaque vecteur. Le théorème de Pythagore donne

$$\|x\|^2=\|fx\|^2+\|x-fx\|^2.$$

On a donc $\|fx\|\le\|x\|$, avec égalité exactement lorsque $x\in U$.

### Q4

> [!INDICATION]
> Pour le sens direct, choisir une base orthonormée dont les premiers vecteurs engendrent l’image. Pour la réciproque, décomposer $x$ en $fx$ et $x-fx$ et chercher où se trouvent ces deux vecteurs.

> [!INDICATION]
> Pour b, revenir à la définition de $|f|^2$ et compter les termes non nuls dans une base adaptée.

#### Solution

**a.** Si $f$ projette orthogonalement sur $U$, prenons des bases orthonormées de l’image et de son orthogonal et juxtaposons-les. La matrice de $f$ est diagonale, avec des $1$ sur le premier groupe de vecteurs et des $0$ sur le second. On lit les relations

$$
\begin{aligned}
f^2&=f,\\
f^*&=f.
\end{aligned}
$$

Réciproquement, supposons ces deux identités vérifiées. La première donne $f(x-fx)=0$, donc la décomposition

$$x=fx+(x-fx)$$

est une somme d’un élément de l’image et d’un élément du noyau. La seconde identité permet, pour tout $z\in\ker f$, d’écrire

$$
\begin{aligned}
\langle fx,z\rangle&=\langle x,fz\rangle\\
&=0.
\end{aligned}
$$

Les deux sous-espaces sont donc orthogonaux et leur somme est $E$. Ainsi $f$ est bien la projection orthogonale sur son image. **Symétrie et idempotence sont nécessaires et suffisantes.**

**b.** Si l’image est de dimension $k$, la diagonale de la matrice précédente présente exactement $k$ coefficients égaux à $1$. Par conséquent,

$$
\begin{aligned}
|f|^2&=\operatorname{tr}(f^*f)\\
&=\operatorname{tr}(f)\\
&=k.
\end{aligned}
$$

Tous les rangs de $0$ à $n$ sont possibles. Il suffit de projeter sur l’espace engendré par les $k$ premiers vecteurs d’une base orthonormée. L’ensemble cherché est donc

$$\boxed{\{|f|\mid f\in\mathcal P\}=\{\sqrt{k}\mid k\in\{0,\ldots,n\}\}}$$

> [!PIEGE]
> L’identité $f^2=f$ autorise des projections obliques. Dans la réciproque, c’est le calcul du produit scalaire avec un vecteur du noyau qui établit l’orthogonalité.

### Q5

> [!INDICATION]
> Choisir un vecteur unitaire sur chacune des deux droites et écrire la formule de projection sur une droite.

> [!INDICATION]
> Développer le carré de la distance dans l’espace euclidien de Q1. Pour calculer le terme croisé, commencer la base par un vecteur de l’image de $f$.

#### Solution

Prenons sur chaque droite un vecteur unitaire, $u$ sur la première et $v$ sur la seconde. Le choix de leurs signes permet de prendre $\langle u,v\rangle=\cos\alpha$. Les deux projections s’écrivent

$$
\begin{aligned}
fx&=\langle x,u\rangle u,\\
gx&=\langle x,v\rangle v.
\end{aligned}
$$

Dans une base orthonormée commençant par $u$, les vecteurs suivants sont orthogonaux à l’image de $fg$, qui est contenue dans $\mathbb Ru$. Tous les termes diagonaux de $fg$ à partir du deuxième sont donc nuls. Il reste

$$
\begin{aligned}
\operatorname{tr}(fg)&=\langle fgu,u\rangle\\
&=\langle gu,fu\rangle\\
&=\langle u,v\rangle^2\\
&=\cos^2\alpha.
\end{aligned}
$$

Le terme croisé est précisément $(f\mid g)=\operatorname{tr}(fg)$ puisque $f$ est symétrique. D’après Q4.b, les deux normes valent $1$. On obtient

$$
\begin{aligned}
|f-g|^2&=|f|^2+|g|^2-2(f\mid g)\\
&=2-2\cos^2\alpha\\
&=2\sin^2\alpha.
\end{aligned}
$$

L’angle entre les droites est pris dans $[0,\pi/2]$, où le sinus est positif ou nul. Ainsi

$$\boxed{|f-g|=\sqrt 2\,\sin\alpha}$$

On peut vérifier les deux extrémités. Deux droites confondues donnent le même projecteur. Pour deux droites perpendiculaires, la différence des projecteurs a pour coefficients diagonaux $1$ et $-1$ sur leur plan dans la base $(u,v)$, et s’annule sur l’orthogonal du plan. Sa norme vaut bien $\sqrt 2$.

### Q6

> [!INDICATION]
> En a, prendre $x$ dans le noyau de $gf$. Que font séparément les deux projecteurs au vecteur $fx$ ? Utiliser ensuite la comparaison de Q2.

> [!INDICATION]
> En b, une somme directe donne d’abord une inégalité de dimensions. Quelle hypothèse subsiste lorsqu’on échange les deux projecteurs ?

> [!INDICATION]
> En dimension trois, si les images sont des plans, chercher deux projecteurs de rang un dont la différence ait la même norme.

#### Solution

On suppose $|f-g|<1$.

**a.** Prenons $x\in\ker(gf)$ et posons $y=fx$. Comme $f$ est un projecteur, $fy=y$. Le choix de $x$ donne $gy=0$.

Le vecteur $y$ est donc fixé par $f-g$. En utilisant la définition de la norme d’opérateur, puis Q2.b, on trouve

$$
\begin{aligned}
\|fx\|&=\|(f-g)y\|\\
&\le\|f-g\|_{\mathrm{op}}\|y\|\\
&\le |f-g|\,\|fx\|.
\end{aligned}
$$

Or $1-|f-g|$ est strictement positif. L’inégalité force $\|fx\|=0$, de sorte que les deux membres de la comparaison demandée sont nuls.

Si $z\in U\cap\ker g$, on a $fz=z$ et donc $gfz=0$. En appliquant le résultat précédent à $z$, on obtient $fz=0$, d’où $z=0$. On a prouvé

$$\boxed{U\cap\ker g=\{0\}}$$

**b.** La somme est directe, donc sa dimension est la somme des deux dimensions. Elle reste au plus égale à $n$, ce qui donne

$$\dim U+n-\dim V\le n.$$

Ainsi $\dim U\le\dim V$. L’hypothèse fait jouer le même rôle aux deux projecteurs. On obtient de même que $V\cap\ker f$ est nul et que $\dim V\le\dim U$. Les rangs sont égaux. Les deux sommes directes ont donc dimension $n$, ce qui prouve

$$
\begin{aligned}
U\oplus\ker g&=E,\\
V\oplus\ker f&=E.
\end{aligned}
$$

**c.** En dimension trois, l’exclusion du projecteur nul et de l’identité laisse les rangs $1$ et $2$.

- Au rang $1$, les images sont deux droites. Par Q5, la condition équivaut à $\sin\alpha<1/\sqrt 2$. Le sinus est strictement croissant sur $[0,\pi/2]$, donc $\alpha<\pi/4$.
- Au rang $2$, les images sont deux plans. Les projecteurs sur les droites normales sont $I-f$ et $I-g$. Leur différence vaut $g-f$, de même norme que $f-g$. On retrouve le cas des droites en prenant pour $\alpha$ l’angle des normales.

La condition géométrique nécessaire et suffisante est donc d’avoir **deux droites ou deux plans faisant un angle strictement inférieur à $45^\circ$**. Les images peuvent être confondues. À $45^\circ$ exactement, la distance vaut $1$.

> [!PIEGE]
> La somme $U\oplus\ker g$ est directe. Elle n’est orthogonale que si $U$ est l’orthogonal de $\ker g$, c’est-à-dire si $U=V$. La question suivante exploite précisément la distinction entre égalité des rangs et égalité des images.

### Q7

> [!INDICATION]
> Pour tester la réciproque de Q6, reprendre deux droites dans une position particulière.

> [!INDICATION]
> Pour construire $u$, apparier deux bases orthonormées en respectant les images et les noyaux. Écrire ensuite l’adjoint de $uf$ et utiliser la relation de conjugaison.

#### Solution

**a.** On peut choisir deux droites orthogonales puisque $n\ge 2$. Leurs projecteurs sont de rang un, mais leur distance vaut $\sqrt 2$ d’après Q5. **L’égalité des rangs ne suffit donc pas.**

**b.** Soit $k$ le rang commun. Construisons deux bases orthonormées $(e_i)$ et $(v_i)$. Leurs $k$ premiers vecteurs engendrent respectivement $U$ et $V$. Les vecteurs suivants engendrent les noyaux respectifs.

L’application linéaire $u$ définie par $ue_i=v_i$ envoie une base orthonormée sur une base orthonormée. C’est donc un automorphisme orthogonal.

Pour les $k$ premiers indices, les deux applications $gu$ et $uf$ ont la même action. Elles envoient toutes deux $e_i$ sur $v_i$. Sur les vecteurs suivants, elles sont nulles. Ainsi $gu=uf$, ce qui donne

$$\boxed{g=ufu^{-1}}$$

**c.** Pour $a=uf$, on projette d’abord sur $U$, puis on applique $u$. Ainsi $a$ est nul sur $\ker f$.

Sa restriction à $U$ coïncide avec celle de $u$ et réalise une isométrie sur $V$. Comme $u^*=u^{-1}$, la relation de b donne

$$
\begin{aligned}
a^*&=fu^{-1}\\
&=u^{-1}g.
\end{aligned}
$$

Ainsi $a^*$ annule $\ker g$. Sur $V$, il agit comme l’isométrie réciproque, à valeurs dans $U$.

**d.** Sur $U$, la composition $a^*a$ effectue l’aller et le retour par ces deux isométries. Elle fixe donc l’image et s’annule sur le noyau du premier projecteur. La composition $aa^*$ joue le même rôle pour $V$ et $\ker g$. On le vérifie directement par le calcul

$$
\begin{aligned}
a^*a&=fu^{-1}uf\\
&=f,\\
aa^*&=uf^2u^{-1}\\
&=g.
\end{aligned}
$$

> [!METHODE]
> Pour reconnaître une projection, déterminer sur quel sous-espace l’application est l’identité et sur quel supplémentaire elle est nulle. Ces deux restrictions déterminent toute l’application.

### Q8

> [!INDICATION]
> Pour encadrer les valeurs propres de $s$, calculer $\langle sx,x\rangle$. Utiliser deux fois la propriété de Pythagore, d’abord pour la décomposition associée à $f$, puis pour la projection de $fx$ sur $V$.

> [!INDICATION]
> Construire $t$ dans une base propre de $s$. Pour étudier son action sur $\ker f$, factoriser $t^2-I$ et examiner lequel des deux facteurs est inversible.

> [!INDICATION]
> Dans le produit $b^*b$, rapprocher les deux occurrences de $f$ du facteur $g$. Comparer le produit obtenu au milieu avec $sf$. Pour $bb^*$, raisonner sur les images et les noyaux comme en Q7.

#### Solution

On suppose à présent $U\oplus\ker g=E$. On cherche à construire une isométrie entre les deux images à partir des projecteurs eux-mêmes. La restriction de $g$ à $U$ est déjà injective, mais une projection peut raccourcir les vecteurs. La racine carrée introduite dans la question va permettre de compenser cet effet.

**a. Encadrer la forme quadratique.** On pose $s=I-f+fgf$. L’endomorphisme $fgf$ est symétrique, car le passage à l’adjoint renverse l’ordre de trois facteurs symétriques dont le premier et le dernier sont identiques. Il en va donc de même de $s$.

Pour tout projecteur orthogonal $h$, les vecteurs $hz$ et $z-hz$ sont orthogonaux. On a donc $\langle hz,z\rangle=\|hz\|^2$. Appliquons cette identité à $I-f$ et à $g$.

$$
\begin{aligned}
\langle sx,x\rangle&=\langle (I-f)x,x\rangle+\langle gfx,fx\rangle\\
&=\|(I-f)x\|^2+\|gfx\|^2\\
&\le\|(I-f)x\|^2+\|fx\|^2\\
&=\|x\|^2.
\end{aligned}
$$

Pour la borne inférieure, il faut exclure l’annulation simultanée des deux carrés lorsque $x$ est non nul. Le premier s’annule seulement si $x=fx$. Le second impose alors $gx=0$. Un tel vecteur appartient à $U\cap\ker g$, qui est réduit à zéro par hypothèse.

Prenons pour $x$ un vecteur propre unitaire de $s$. Le produit scalaire calculé est alors la valeur propre associée, d’où

$$\boxed{\operatorname{Sp}(s)\subset ]0,1]}$$

**b. Construire la racine carrée.** Par le théorème spectral, choisissons une base orthonormée $(e_i)$ de vecteurs propres de $s$, de valeurs propres respectives $\lambda_i$. Définissons $t$ par

$$te_i=\sqrt{\lambda_i}\,e_i.$$

Sa matrice dans cette base est diagonale réelle à coefficients strictement positifs, donc $t$ est symétrique, inversible et à valeurs propres strictement positives. Comme $t^2e_i=\lambda_i e_i$ pour chaque vecteur de la base, **on a $t^2=s$**.

**d. Stabilité des deux sous-espaces.** Pour $x\in\ker f$, les termes contenant $f$ à droite s’annulent. Il reste $sx=x$, donc

$$(t+I)(t-I)x=0.$$

Les valeurs propres de $t$ étant positives, $-1$ n’en est pas une. Le facteur $t+I$ est inversible. Il vient $tx=x$, puis $t^{-1}x=x$. Ainsi **l’inverse fixe chaque vecteur du noyau de $f$**.

L’inverse d’un endomorphisme symétrique inversible est symétrique. Si $y\in U$ et $z\in\ker f$, on en déduit

$$
\begin{aligned}
\langle t^{-1}y,z\rangle&=\langle y,t^{-1}z\rangle\\
&=\langle y,z\rangle\\
&=0.
\end{aligned}
$$

Ainsi $t^{-1}y$ appartient à $(\ker f)^\perp$, qui est $U$.

Les produits $ft^{-1}$ et $t^{-1}f$ agissent donc tous deux comme $t^{-1}$ sur l’image. Sur $\ker f$, ils s’annulent tous deux. D’où

$$\boxed{ft^{-1}=t^{-1}f}$$

**e. Identifier les deux produits.** Pour $b=gt^{-1}f$, on a $b^*=ft^{-1}g$. Par idempotence de $f$,

$$
\begin{aligned}
sf&=f-f^2+fgf^2\\
&=fgf.
\end{aligned}
$$

En utilisant l’idempotence de $g$, la commutation établie en d et l’égalité $s=t^2$, on obtient

$$
\begin{aligned}
b^*b&=ft^{-1}gt^{-1}f\\
&=t^{-1}(fgf)t^{-1}\\
&=t^{-1}sf t^{-1}\\
&=t^{-1}st^{-1}f\\
&=f.
\end{aligned}
$$

La définition de $b$ montre qu’il annule $\ker f$ et prend ses valeurs dans $V$. Pour $x,y\in U$, le calcul précédent donne

$$
\begin{aligned}
\langle bx,by\rangle&=\langle x,b^*by\rangle\\
&=\langle x,y\rangle.
\end{aligned}
$$

La restriction à $U$ est donc une isométrie, en particulier une injection. La supplémentarité de $U$ et de $\ker g$ donne

$$
\begin{aligned}
\dim U&=n-\dim\ker g\\
&=\dim V.
\end{aligned}
$$

L’injection de $U$ dans $V$ est donc surjective.

Sur $V$, écrivons tout vecteur sous la forme $bx$ avec $x\in U$. On a $b^*(bx)=fx$, donc $b^*(bx)=x$. Sur le noyau du second projecteur, l’adjoint est nul par définition de $b$.

On retrouve exactement les propriétés de $a$ et de $a^*$ en Q7.c. En particulier, $bb^*$ fixe $V$ et annule $\ker g$. Ainsi

$$\boxed{bb^*=g}$$

> [!PIEGE]
> La commutation démontrée en d permet de permuter $f$ et $t^{-1}$. Elle n’autorise aucun échange de $g$ avec $t^{-1}$. C’est pourquoi on calcule d’abord $b^*b$ et on termine par l’action de $bb^*$ sur les deux sous-espaces.

## Partie III

On fixe les notations $p=\dim U$ et $q=\dim V$. La Q9 introduit le terme de trace qui commande la distance. On étudie ensuite ses bornes en choisissant des bases adaptées aux sous-espaces.

**Rappel de cours.** Pour une matrice triangulaire par blocs, le déterminant est le produit des déterminants des blocs diagonaux. En appliquant cette propriété à la matrice caractéristique, on obtient une factorisation du polynôme caractéristique, y compris lorsque la matrice de départ n’est pas symétrique.

### Q9

> [!INDICATION]
> Pour a, décomposer $E$ suivant l’image et le noyau de $g$. Que devient le produit $fg$ sur le noyau ? Sur l’image, projeter le résultat de nouveau sur cette image.

> [!INDICATION]
> Pour c, reprendre le développement de Q5. Pour d, tester les deux critères de Q4.a et examiner quels vecteurs sont fixés par les deux projections.

#### Solution

**a. Localiser le spectre.** L’adjoint de $fg$ est $gf$. Rien ne permet encore de supposer que ces deux produits sont égaux. On va donc appliquer le théorème spectral à un autre endomorphisme.

Si $g=0$, le produit est nul. Si $g=I$, le produit est le projecteur $f$.

Supposons désormais $0<q<n$. Notons $h$ la restriction de $gfg$ à $V$. Cet endomorphisme est symétrique. Pour $x\in V$, on a $gx=x$, donc

$$
\begin{aligned}
\langle hx,x\rangle&=\langle fgx,gx\rangle\\
&=\langle fx,x\rangle\\
&=\|fx\|^2.
\end{aligned}
$$

Sur chaque vecteur propre unitaire de $h$, cette quantité est comprise entre $0$ et $1$.

Pour un vecteur de $V$, on obtient la composante dans $V$ de son image par $fg$ en projetant à nouveau. C’est précisément l’action de $h$. Pour un vecteur de $\ker g$, le produit $fg$ s’annule.

Choisissons une base orthonormée adaptée à $V\oplus\ker g$. En notant $A$ la matrice de $h$, on obtient pour un certain bloc $C$

$$\operatorname{Mat}(fg)=\begin{pmatrix}A&0\\C&0\end{pmatrix}.$$

Le polynôme caractéristique est alors

$$\chi_{fg}(X)=X^{n-q}\chi_A(X).$$

Le polynôme caractéristique de $fg$ est donc scindé sur $\mathbb R$. Les seules racines possibles sont zéro et les valeurs propres de $h$, d’où

$$\boxed{\operatorname{Sp}(fg)\subset[0,1]}$$

**c. Calculer la distance.** Le produit scalaire de Q1, la symétrie de $f$ et la formule de Q4.b donnent

$$
\begin{aligned}
|f-g|^2&=|f|^2+|g|^2-2(f\mid g)\\
&=p+q-2\operatorname{tr}(fg).
\end{aligned}
$$

Cette identité vaut pour tout couple de projecteurs orthogonaux.

**d. Exploiter la commutation.** On suppose maintenant $fg=gf$. Le produit est symétrique, car son adjoint vaut $gf$. Il est aussi idempotent, puisque

$$
\begin{aligned}
(fg)^2&=f^2g^2\\
&=fg.
\end{aligned}
$$

Il s’agit donc d’un projecteur orthogonal. L’écriture $fg$ montre que son image est dans $U$. L’écriture $gf$ montre qu’elle est aussi dans $V$. Réciproquement, tout vecteur de $U\cap V$ est fixé par les deux projecteurs et donc par leur produit. Ainsi

$$\boxed{\operatorname{Im}(fg)=U\cap V}$$

Le noyau est l’orthogonal de cette image. Or un vecteur est orthogonal à $U^\perp+V^\perp$ exactement lorsqu’il appartient à la fois à $U$ et à $V$. En passant une nouvelle fois à l’orthogonal, on obtient

$$\boxed{\ker(fg)=U^\perp+V^\perp}$$

Posons $m=\dim(U\cap V)$. La valeur propre $1$ apparaît avec multiplicité $m$ si l’intersection est non nulle. La valeur propre $0$ apparaît avec multiplicité $n-m$ si $m<n$. Il n’y a pas d’autre valeur propre.

La trace vaut $m$, donc la formule de c devient

$$\boxed{|f-g|^2=p+q-2m}$$

> [!PIEGE]
> Pour deux droites distinctes qui ne sont pas perpendiculaires, l’intersection est nulle alors que la trace de $fg$ vaut $\cos^2\alpha$ d’après Q5. Remplacer la trace par la dimension de l’intersection sans vérifier la commutation conduirait donc à une distance erronée.

### Q10

> [!INDICATION]
> Pour a, chercher une fonction continue qui coïncide avec le rang sur les projecteurs. Quelle quantité reste constante sur $\mathcal P_p$ d’après Q4 ?

> [!INDICATION]
> Pour b, calculer la trace dans une base orthonormée qui commence par l’image de $f$. Refaire le calcul en échangeant les rôles. Selon la plus petite des deux dimensions, comment choisir une image par rapport à l’autre ?

> [!INDICATION]
> Pour c, imposer que les premiers vecteurs de la base appartiennent à l’intersection des deux images. Utiliser la formule de Grassmann pour savoir combien de tels vecteurs sont inévitables.

#### Solution

**a. Compacité.** On note $\mathcal P_p$ l’ensemble des projecteurs orthogonaux de rang $p$. D’après Q4, cet ensemble est décrit par les trois équations

$$
\begin{aligned}
f^2-f&=0,\\
f^*-f&=0,\\
\operatorname{tr}(f)&=p.
\end{aligned}
$$

Leurs membres de gauche dépendent polynomialement des coefficients de la matrice de $f$ dans une base orthonormée. L’ensemble des solutions est donc fermé. Il est borné pour la norme issue de la trace puisque chacun de ses éléments a pour norme $\sqrt p$.

**Rappel de cours.** Dans un espace vectoriel normé de dimension finie, les parties compactes sont exactement les parties fermées et bornées. Toutes les normes y sont équivalentes. Par suite, **$\mathcal P_p$ est compact pour toute norme sur $\mathcal L$**. Il est non vide pour tout rang admissible par Q4.b.

L’emploi de la trace est essentiel ici. Le rang n’est pas continu sur l’ensemble des endomorphismes. Les multiples strictement positifs de l’identité ont tous rang $n$ et peuvent tendre vers l’endomorphisme nul.

**b. Distance minimale.** Le projecteur $g$ est fixé et l’on fait varier $f$ dans $\mathcal P_p$. La fonction $\delta(f)=|f-g|$ est continue, donc elle atteint son minimum et son maximum. Posons $T=\operatorname{tr}(fg)$. La Q9.c donne

$$\delta(f)^2=p+q-2T.$$

La distance étant positive ou nulle, le minimum de $\delta$ correspond au maximum de $T$.

Commençons par une borne valable **même sans commutation**. Complétons une base orthonormée $(u_1,\ldots,u_p)$ de $U$ par une base orthonormée de $\ker f$. Pour chaque vecteur ajouté $z$, le terme diagonal $\langle fgz,z\rangle$ est nul, car $fgz$ appartient à l’orthogonal du noyau. En sommant sur les premiers indices, il reste

$$
\begin{aligned}
T&=\sum_i\langle fgu_i,u_i\rangle\\
&=\sum_i\langle gu_i,fu_i\rangle\\
&=\sum_i\|gu_i\|^2\\
&\le p.
\end{aligned}
$$

Chaque terme est au plus égal à $1$, car $g$ est une projection orthogonale. En utilisant $\operatorname{tr}(gf)=T$ et en partant d’une base de $V$, on trouve aussi $T\le q$. Ainsi

$$T\le\min(p,q).$$

Cherchons les projecteurs commutant avec $g$ qui réalisent cette borne. Pour eux, Q9.d donne $T=m$, la dimension de l’intersection.

**Premier cas, $p\le q$.** L’intersection a dimension $p$ exactement lorsque $U\subseteq V$. Par passage aux orthogonaux, cela revient à $\ker g\subseteq\ker f$. On peut choisir n’importe quel sous-espace de la dimension voulue dans $V$.

Alors $g$ fixe l’image de $f$, d’où $gf=f$. En prenant l’adjoint, on obtient $fg=f$. La commutation est bien vérifiée et la borne est atteinte. Ainsi

$$\boxed{\min_{\mathcal P_p}\delta=\sqrt{q-p}}$$

**Second cas, $p>q$.** L’intersection a dimension $q$ exactement lorsque $V\subseteq U$. Cela équivaut à $\ker f\subseteq\ker g$.

On complète une base orthonormée de $V$ par $p-q$ vecteurs d’une base orthonormée de son orthogonal. Leur réunion engendre $U$. Cette fois $fg=g$, puis $gf=g$ par passage à l’adjoint. Ainsi

$$\boxed{\min_{\mathcal P_p}\delta=\sqrt{p-q}}$$

Dans le cas limite $p=q$, l’inclusion force l’égalité des images et donc des projecteurs. La distance minimale est nulle.

**c. Distance maximale.** Il faut maintenant rendre $T$ aussi petit que possible. La dimension $m$ de l’intersection peut varier avec $f$. Par la formule de Grassmann,

$$
\begin{aligned}
m&=p+q-\dim(U+V)\\
&\ge p+q-n.
\end{aligned}
$$

Comme $m$ est aussi positif ou nul, posons $m_0=\max(0,p+q-n)$. Dans la base de $U$ employée en b, commençons par une base orthonormée de $U\cap V$. Les premiers vecteurs, fixés par $g$, fournissent chacun un terme égal à $1$ dans la somme des carrés. Les autres termes sont positifs ou nuls. Il en résulte la borne générale

$$
\begin{aligned}
T&\ge m\\
&\ge m_0.
\end{aligned}
$$

Pour les projecteurs qui commutent, il reste à réaliser $m=m_0$. La commutation implique que $g$ stabilise $U$, car $g(fx)=f(gx)$. Les deux composantes d’un vecteur de $U$ suivant l’image et le noyau du second projecteur restent donc dans $U$. Ainsi

$$U=(U\cap V)\oplus(U\cap\ker g).$$

**Si $p+q\le n$**, on cherche $m=0$. D’après la décomposition, cela équivaut ici à $U\subseteq\ker g$, ou encore à $V\subseteq\ker f$.

Le noyau de $g$ est de dimension $n-q$. On peut donc y choisir $p$ vecteurs orthonormés pour engendrer $U$. Les deux produits sont alors nuls. Les images sont orthogonales et

$$\boxed{\max_{\mathcal P_p}\delta=\sqrt{p+q}}$$

**Si $p+q>n$**, les images ont forcément des vecteurs non nuls en commun. Pour obtenir $m=p+q-n$, il faut et il suffit, dans la décomposition précédente, que le second terme ait dimension $n-q$. Cela signifie que $\ker g\subseteq U$, ou encore $\ker f\subseteq V$. Les deux noyaux sont alors orthogonaux.

Pour réaliser cette inclusion, choisissons dans $V$ un sous-espace $W$ de dimension $p+q-n$. Prenons

$$U=\ker g\oplus W.$$

La projection sur $U$ agit par l’identité sur $\ker g$. Sur $V$, elle agit par la projection sur $W$. Elle conserve donc les deux sous-espaces sur lesquels $g$ agit par un scalaire et commute avec $g$. On obtient

$$\boxed{\max_{\mathcal P_p}\delta=\sqrt{2n-p-q}}$$

Les deux expressions s’écrivent $\sqrt{p+q-2m_0}$. Pour un projecteur commutant qui réalise le maximum, $m$ prend précisément cette valeur minimale $m_0$.

> [!METHODE]
> Pour vérifier le second cas, passer aux projecteurs complémentaires. Cette opération conserve la distance et échange les images avec les noyaux. Lorsque la somme des rangs dépasse $n$, la somme des rangs complémentaires est inférieure à $n$.

### Q11

> [!INDICATION]
> Traduire la symétrie et l’idempotence de $F$ bloc par bloc. Repérer en particulier la relation entre $A$ et le produit de $B$ par son adjoint.

> [!INDICATION]
> Comparer les deux produits de matrices et retrouver le polynôme caractéristique de Q9.a. Sur quel bloc peut-on appliquer le théorème spectral ?

> [!INDICATION]
> Pour le minimum de la distance, majorer le nombre de valeurs propres non nulles de $A$. Pour le maximum, compter les directions que $A$ fixe obligatoirement. Comparer chaque fois avec la trace imposée par Q10.

#### Solution

**a.** On suppose $0<q<n$. Dans la base orthonormée adaptée à $V\oplus\ker g$, les matrices sont

$$
\begin{aligned}
G&=\begin{pmatrix}I_q&0\\0&0\end{pmatrix},\\
F&=\begin{pmatrix}A&B\\C&D\end{pmatrix}.
\end{aligned}
$$

L’adjoint échange les deux blocs hors diagonale et transpose chaque bloc. La condition $F^*=F$ équivaut donc à

$$
\begin{aligned}
A^*&=A,\\
D^*&=D,\\
C&=B^*.
\end{aligned}
$$

Sous ces trois conditions, calculons le carré de $F$.

$$
F^2=\begin{pmatrix}A^2+BB^*&AB+BD\\B^*A+DB^*&B^*B+D^2\end{pmatrix}.
$$

Le bloc inférieur gauche est l’adjoint du bloc supérieur droit. Il suffit donc d’ajouter les trois équations

$$
\begin{aligned}
A^2+BB^*&=A,\\
AB+BD&=B,\\
B^*B+D^2&=D.
\end{aligned}
$$

Par Q4.a, **les six conditions réunies caractérisent les projecteurs orthogonaux**.

**b.** Multiplier par $G$ à droite annule les dernières colonnes, tandis que multiplier par $G$ à gauche annule les dernières lignes. Ainsi

$$
\begin{aligned}
FG&=\begin{pmatrix}A&0\\B^*&0\end{pmatrix},\\
GF&=\begin{pmatrix}A&B\\0&0\end{pmatrix}.
\end{aligned}
$$

D’après Q9.a, les valeurs propres de $FG$ sont zéro et celles de $A$. Il faut donc que toutes les valeurs propres du bloc symétrique $A$ appartiennent à $\{0,1\}$. Dans une base orthonormée propre, cette condition équivaut à l’idempotence de la matrice diagonale, donc à $A^2=A$.

D’après la première équation issue de $F^2=F$, cette idempotence équivaut à $BB^*=0$. Pour tout vecteur $x$ de $\mathbb R^q$,

$$\langle BB^*x,x\rangle=\|B^*x\|^2.$$

L’annulation de $BB^*$ impose donc celle de $B^*$ et celle de $B$. La réciproque est immédiate. La condition nécessaire et suffisante demandée est

$$\boxed{B=0}$$

Les deux produits écrits plus haut montrent que c’est aussi exactement la condition de commutation **$fg=gf$**.

**c.** La Q10 a fourni des projecteurs commutant avec $g$ qui réalisent les bornes globales. Reste à savoir si d’autres projecteurs peuvent réaliser ces mêmes bornes.

Le bloc $A$ représente la restriction de $gfg$ à $V$. Par Q9.a, ses valeurs propres appartiennent à $[0,1]$. Comme le second bloc diagonal de $FG$ est nul, leur somme est

$$\operatorname{tr}(A)=T.$$

**Au minimum de la distance**, Q10.b impose $T=\min(p,q)$. D’une part, $A$ est d’ordre $q$. D’autre part, pour calculer son action, on projette d’abord sur $U$, puis sur $V$. Son rang est donc aussi au plus $p$.

Comme $A$ est diagonalisable, il possède au plus $\min(p,q)$ valeurs propres non nulles, comptées avec multiplicité. Chacune vaut au plus $1$. Pour que leur somme atteigne $\min(p,q)$, elles doivent toutes valoir $1$.

**Au maximum de la distance**, Q10.c impose $T=m_0$. Tout vecteur de $U\cap V$ est fixé par $gfg$. Le bloc fixe donc au moins $m$ vecteurs indépendants, avec $m\ge m_0$. Ils suffisent déjà à atteindre la trace imposée.

Les autres valeurs propres étant positives ou nulles, on a nécessairement $m=m_0$ et toutes les valeurs propres restantes sont nulles.

Dans les deux situations, le spectre de $FG$ est contenu dans $\{0,1\}$. La Q11.b permet de conclure. **Tout projecteur extrémal commute avec $g$.** Pour les rangs exclus du calcul par blocs, $g$ est nul ou égal à l’identité et commute d’emblée avec tout endomorphisme.

## Bilan

Le calcul de Q5 illustre à lui seul le principe de la dernière partie. Projeter un vecteur unitaire d’une droite sur l’autre donne une longueur dont le carré vaut $\cos^2\alpha$. En dimension quelconque, Q10 remplace ce carré par une somme de carrés de longueurs projetées.

Prenons une base orthonormée de $U$ adaptée à $U\cap V$. Chaque vecteur de la base appartenant à $V$ apporte $1$ à la trace. Chaque vecteur de la base orthogonal à $V$ apporte zéro.

- **Minimum pour $p\le q$.** La distance vaut $\sqrt{q-p}$ lorsque $U\subseteq V$.
- **Minimum pour $p>q$.** Elle vaut $\sqrt{p-q}$ lorsque $V\subseteq U$.
- **Maximum pour $p+q\le n$.** Les images sont orthogonales et la distance vaut $\sqrt{p+q}$.
- **Maximum pour $p+q>n$.** Les noyaux sont orthogonaux et la distance vaut $\sqrt{2n-p-q}$.

La Q11 prouve que cette liste est exhaustive. Pour vérifier les formules, on peut reprendre les deux plans de Q6 dans l’espace de dimension trois. Ils ont au moins une droite commune, et la distance maximale vaut $\sqrt 2$. Elle est atteinte quand leurs normales sont orthogonales, en accord avec le calcul par les angles.

Trois gestes se réutilisent dans d’autres problèmes d’algèbre euclidienne. Choisir une base adaptée simplifie la trace. Calculer $\langle sx,x\rangle$ permet de contrôler le spectre d’un endomorphisme symétrique. Enfin, pour construire une isométrie comme en Q8, on peut vérifier la conservation du produit scalaire sur l’espace de départ, puis utiliser les dimensions pour prouver la surjectivité.

# X-ENS M prime — Première composition de mathématiques 1989 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Que peut-on déduire de la distance entre deux projecteurs orthogonaux sur la position de leurs images ? Pour deux droites, un angle suffit. En dimension supérieure, la trace d’un produit permet de traiter aussi des sous-espaces de dimensions différentes.

- **Partie I, Q1 à Q3.** On compare la norme définie par la trace à la norme d’opérateur. Le cas d’égalité de Q1.d demande de suivre chaque terme d’une somme.
- **Partie II, Q4 à Q8.** On passe des droites aux sous-espaces supplémentaires. La question la plus longue, Q8, construit une isométrie entre deux images à l’aide de la racine carrée d’un endomorphisme symétrique.
- **Partie III, Q9 à Q12.** On cherche les projecteurs de rang imposé les plus proches et les plus éloignés d’un projecteur donné. Une écriture par blocs permet ensuite de construire une base propre du produit.

**Organisation des quatre heures.** On peut réserver 45 minutes à la première partie, 1 h 20 à la deuxième, 1 h 40 à la troisième et 15 minutes à la relecture. Les calculs de Q4, Q5, Q9.c et Q11.a sont accessibles indépendamment des passages difficiles. Si Q8.c résiste, la racine construite en Q8.b suffit pour poursuivre. La version M′ comprend les questions 1.d, 2.c, 8.c, 9.b et l’ensemble de la question 12.

**Notations.** On travaille dans un espace euclidien réel $E$ de dimension $n\ge 2$. On note $\mathcal L$ l’algèbre de ses endomorphismes et $I$ l’identité. Le produit $ab$ signifie $a\circ b$. On réserve $\|x\|$ aux vecteurs, $|a|$ à la norme de Q1 et $\|a\|_{\mathrm{op}}$ à la norme à trois barres de Q2.

## Partie I — Deux normes sur les endomorphismes

**Rappel de cours.** Dans une base orthonormée $(e_i)$, la matrice de l’adjoint est la transposée de celle de l’endomorphisme. La trace est la somme des coefficients diagonaux. On peut donc la calculer en sommant les produits scalaires $\langle ae_i,e_i\rangle$.

### Q1

> [!INDICATION]
> Pour a et b, écrire la trace dans une base orthonormée et faire passer l’adjoint de l’autre côté du produit scalaire.

> [!INDICATION]
> Pour c, exprimer le coefficient de ligne $i$ et de colonne $j$ d’un produit de matrices comme un produit scalaire. Appliquer Cauchy-Schwarz avant de sommer.

> [!INDICATION]
> Pour d, isoler d’abord les facteurs nuls. S’il reste une ligne non nulle et une colonne non nulle, examiner les contraintes qu’elles imposent à toutes les autres.

#### Solution

**a. Le produit scalaire.** Pour une base orthonormée $(e_1,\ldots,e_n)$, la définition de l’adjoint donne

$$
\begin{aligned}
\operatorname{tr}(a^*b)&=\sum_{i=1}^n\langle e_i,a^*be_i\rangle\\
&=\sum_{i=1}^n\langle ae_i,be_i\rangle.
\end{aligned}
$$

Chaque terme est bilinéaire en $a,b$ et symétrique. Pour $b=a$, il vient

$$
\operatorname{tr}(a^*a)=\sum_{i=1}^n\|ae_i\|^2.
$$

La somme est positive ou nulle. Si elle est nulle, tous les $ae_i$ sont nuls. Comme les $e_i$ engendrent $E$, on a $a=0$. On a donc bien un produit scalaire, noté $(a\mid b)$. La formule à conserver pour la suite est

$$
\boxed{|a|^2=\sum_{i=1}^n\|ae_i\|^2}.
$$

Autrement dit, on additionne les carrés des normes des colonnes de la matrice de $a$.

**b. Passage à l’adjoint.** La transposition permute les coefficients de la matrice. On peut aussi utiliser directement la trace, car $\operatorname{tr}(uv)=\operatorname{tr}(vu)$.

$$
\begin{aligned}
|a^*|^2&=\operatorname{tr}(aa^*)\\
&=\operatorname{tr}(a^*a)\\
&=|a|^2.
\end{aligned}
$$

D’où $\boxed{|a^*|=|a|}$.

**c. Norme du composé.** Les vecteurs $u_i=a^*e_i$ et $v_j=be_j$ représentent respectivement les lignes de la première matrice et les colonnes de la seconde. Le coefficient étudié est

$$
\langle e_i,abe_j\rangle=\langle u_i,v_j\rangle.
$$

La somme des carrés des coordonnées de $abe_j$ donne sa norme au carré. En sommant aussi sur les colonnes, on obtient

$$
\begin{aligned}
|ab|^2&=\sum_{i,j}\langle u_i,v_j\rangle^2\\
&\le \sum_{i,j}\|u_i\|^2\|v_j\|^2\\
&=\left(\sum_i\|u_i\|^2\right)\left(\sum_j\|v_j\|^2\right)\\
&=|a^*|^2|b|^2.
\end{aligned}
$$

La question b puis le passage à la racine donnent $\boxed{|ab|\le |a|\,|b|}$.

**d. Cas d’égalité.** Un facteur nul donne toujours l’égalité. Supposons les deux facteurs non nuls. Chaque écart dans l’inégalité de Cauchy-Schwarz est positif ou nul. La somme des écarts est donc nulle exactement quand tous les écarts sont nuls.

Fixons un $u_{i_0}$ non nul. Tous les $v_j$ lui sont colinéaires. L’un au moins, disons $v_{j_0}$, est non nul. À son tour, il impose à tous les $u_i$ d’appartenir à la même droite. Comme ces familles engendrent les images respectives de $a^*$ et de $b$, on obtient

$$
\operatorname{Im} a^*=\operatorname{Im} b
$$

et cette image est une droite. Réciproquement, sur une même droite tout couple de vecteurs réalise l’égalité de Cauchy-Schwarz.

**En conclusion, il faut et il suffit qu’un facteur soit nul ou que les images de $a^*$ et de $b$ soient une même droite.**

> [!PIEGE]
> Deux facteurs de rang un ne suffisent pas. Si $a$ et $b$ projettent sur deux droites orthogonales, le produit est nul alors que les deux normes valent $1$. L’espace à comparer à l’image de $b$ est $(\ker a)^\perp$, qui est l’image de $a^*$.

### Q2

> [!INDICATION]
> Dans une base orthonormée propre de $a^*a$, examiner les coefficients qui pondèrent les valeurs propres dans $\|ax\|^2$ lorsque $x$ est unitaire.

> [!INDICATION]
> Pour tester la constante optimale, essayer des valeurs propres toutes égales. Pour la dernière question, garder une entrée diagonale fixe et faire varier ensemble les autres.

#### Solution

**a. Calcul spectral.** On a $(a^*a)^*=a^*a$ et

$$
\langle a^*ax,x\rangle=\|ax\|^2.
$$

Le théorème spectral fournit une base orthonormée propre de $a^*a$. L’identité précédente, appliquée aux vecteurs de cette base, montre que les valeurs propres $\lambda_1,\ldots,\lambda_n$ sont positives ou nulles.

La première norme fait intervenir la trace, donc la somme de ces valeurs, répétées suivant leurs multiplicités.

$$
\boxed{|a|=\sqrt{\sum_{i=1}^n\lambda_i}}.
$$

Pour la seconde, écrivons $x$ dans cette même base. Si $x$ est unitaire, les nombres $x_i^2$ sont positifs ou nuls et leur somme vaut $1$. Ainsi

$$
\begin{aligned}
\|ax\|^2&=\sum_{i=1}^n\lambda_i x_i^2\\
&\le \max_i\lambda_i.
\end{aligned}
$$

Un vecteur de la base associé à la plus grande valeur propre réalise l’égalité. Le supremum est donc atteint, et

$$
\boxed{\|a\|_{\mathrm{op}}=\sqrt{\max_i\lambda_i}}.
$$

**b. La meilleure constante.** Avec $M=\max_i\lambda_i$, la somme vaut au moins $M$ et au plus $nM$. On prend les racines pour obtenir

$$
\begin{aligned}
\|a\|_{\mathrm{op}}&\le |a|,\\
\frac{|a|}{\sqrt n}&\le \|a\|_{\mathrm{op}}.
\end{aligned}
$$

Il faut encore exclure toute constante plus grande. Pour l’identité, les $n$ valeurs propres valent $1$. L’inégalité demandée impose donc $K\sqrt n\le 1$. La plus grande constante est bien $\boxed{K=1/\sqrt n}$.

**c. Toutes les valeurs intermédiaires.** Le passage de l’identité à un projecteur de rang un se fait en diminuant toutes les entrées diagonales sauf la première. Dans une base orthonormée, choisissons

$$
\operatorname{Mat}(a_t)=\operatorname{diag}(1,t,\ldots,t)
$$

pour $t\in[0,1]$. Pour chaque paramètre, $a_t$ est non nul puisqu’il fixe le premier vecteur de la base. La plus grande valeur propre de $a_t^*a_t$ reste $1$, les autres valent $t^2$. Ainsi

$$
\frac{\|a_t\|_{\mathrm{op}}}{|a_t|}=\frac{1}{\sqrt{1+(n-1)t^2}}.
$$

À $t=0$, le quotient vaut $1$. À $t=1$, il vaut $K$. La continuité et le théorème des valeurs intermédiaires assurent que **l’ensemble des valeurs est exactement $[K,1]$**.

> [!METHODE]
> Pour montrer qu’une constante est optimale, établir d’abord une borne valable pour tous les objets, puis exhiber un objet pour lequel elle est atteinte. Ici, la somme est égale à $n$ fois le maximum précisément lorsque toutes les valeurs propres sont égales.

### Q3

> [!INDICATION]
> Pour comparer les deux normes d’opérateur, exprimer la norme d’un vecteur comme un maximum de produits scalaires.

> [!INDICATION]
> Pour le produit $ab$, appliquer la définition de la norme d’opérateur à chacune des colonnes de $b$. Comment inverser l’ordre des facteurs à l’aide de l’adjoint ?

#### Solution

**a. Deux vecteurs unitaires.** Notons $S$ la sphère unité. Pour tout $z\in E$, Cauchy-Schwarz donne $|\langle z,y\rangle|\le\|z\|$ sur $S$. Si $z\ne0$, on atteint la borne avec $y=z/\|z\|$. Si $z=0$, tout $y\in S$ convient. En appliquant cette propriété une fois à $ax$, puis à $a^*y$, on trouve

$$
\begin{aligned}
\|a\|_{\mathrm{op}}&=\sup_{x\in S}\sup_{y\in S}|\langle ax,y\rangle|\\
&=\sup_{y\in S}\sup_{x\in S}|\langle x,a^*y\rangle|\\
&=\|a^*\|_{\mathrm{op}}.
\end{aligned}
$$

L’échange des deux supremums est licite puisque les couples parcourent le même ensemble $S\times S$.

**b. Deux majorations.** Par homogénéité, $\|az\|\le\|a\|_{\mathrm{op}}\|z\|$ pour tout $z$, y compris le vecteur nul. Dans une base orthonormée, il vient

$$
\begin{aligned}
|ab|^2&=\sum_j\|a(be_j)\|^2\\
&\le \|a\|_{\mathrm{op}}^2\sum_j\|be_j\|^2\\
&=\|a\|_{\mathrm{op}}^2|b|^2.
\end{aligned}
$$

D’où la première estimation

$$
\boxed{|ab|\le \|a\|_{\mathrm{op}}\,|b|}.
$$

La norme de Q1 est conservée par passage à l’adjoint. On peut donc appliquer cette estimation dans l’ordre inverse.

$$
\begin{aligned}
|ab|&=|b^*a^*|\\
&\le \|b^*\|_{\mathrm{op}}\,|a^*|\\
&=|a|\,\|b\|_{\mathrm{op}}.
\end{aligned}
$$

> [!METHODE]
> La somme des carrés des longueurs des colonnes mesure l’action sur toute une base. La norme d’opérateur mesure l’allongement maximal d’un seul vecteur unitaire. Cette distinction explique le choix des deux normes dans la majoration.

## Partie II — Projecteurs orthogonaux et isométries

On note $\mathcal P$ l’ensemble des projecteurs orthogonaux. Pour deux tels projecteurs, on pose $U=\operatorname{Im} f$ et $V=\operatorname{Im} g$. On note $p$ et $q$ leurs dimensions respectives.

**Rappel de cours.** Si $f$ projette orthogonalement sur $U$, tout vecteur admet une décomposition orthogonale. Ses composantes $fx$ et $(I-f)x$ appartiennent respectivement à l’image et au noyau du projecteur. Le théorème de Pythagore donne

$$
\|x\|^2=\|fx\|^2+\|(I-f)x\|^2.
$$

En particulier $\|fx\|\le\|x\|$, avec égalité exactement lorsque $x\in U$.

### Q4

> [!INDICATION]
> Choisir une base orthonormée dont les premiers vecteurs engendrent l’image. Pour la réciproque, construire les deux composantes d’un vecteur à partir de $x$ et de $fx$.

> [!INDICATION]
> Pour calculer la norme, compter les vecteurs de cette base que le projecteur fixe.

#### Solution

**a. Caractérisation.** Dans une base orthonormée adaptée à $U\oplus U^\perp$, un projecteur orthogonal a des $1$ puis des $0$ sur la diagonale, et tous les autres coefficients sont nuls. La matrice est égale à son carré et à sa transposée. Les deux conditions nécessaires sont donc

$$
\begin{aligned}
f^2&=f,\\
f^*&=f.
\end{aligned}
$$

Réciproquement, la première assure que $f$ fixe son image et que $f(x-fx)=0$. La décomposition

$$
x=fx+(x-fx)
$$

montre que l’image et le noyau engendrent $E$. Leur intersection est nulle puisqu’un vecteur à la fois fixé et annulé est nul. Enfin, pour $y\in\ker f$, la deuxième condition donne

$$
\begin{aligned}
\langle fx,y\rangle&=\langle x,fy\rangle\\
&=0.
\end{aligned}
$$

Ces deux sous-espaces sont donc supplémentaires orthogonaux. **Les deux conditions suffisent.**

**b. Valeurs de la norme.** Le calcul est particulièrement court dans la base précédente.

$$
\begin{aligned}
|f|^2&=\operatorname{tr}(f^*f)\\
&=\operatorname{tr} f\\
&=p.
\end{aligned}
$$

Pour chaque rang $p$ de zéro à $n$, il suffit de projeter sur l’espace engendré par les $p$ premiers vecteurs d’une base orthonormée. On obtient donc

$$
\boxed{\{0,1,\sqrt 2,\ldots,\sqrt n\}}.
$$

> [!PIEGE]
> Tout projecteur orthogonal non nul a une norme d’opérateur égale à $1$, puisqu’il fixe un vecteur unitaire. La norme issue de la trace peut dépasser $1$.

### Q5

> [!INDICATION]
> Choisir un vecteur unitaire directeur de chaque droite. Développer le carré de la distance dans le produit scalaire de Q1.

> [!INDICATION]
> Pour le terme croisé, prendre une base orthonormée dont le premier vecteur dirige l’image de $f$. Combien de termes peuvent subsister ?

#### Solution

Choisissons des vecteurs unitaires $u,v$ dirigés suivant les deux droites. Quitte à changer le signe de $v$, leur produit scalaire vaut $\cos\alpha$. Les projections sont données par

$$
\begin{aligned}
fx&=\langle u,x\rangle u,\\
gx&=\langle v,x\rangle v.
\end{aligned}
$$

Complétons $u$ en une base orthonormée. Tous les vecteurs de cette base sauf le premier sont annulés par $f$. La formule de Q1.a donne

$$
\begin{aligned}
(f\mid g)&=\langle u,gu\rangle\\
&=\langle u,v\rangle^2\\
&=\cos^2\alpha.
\end{aligned}
$$

Chaque projecteur a pour rang un. En utilisant Q4.b, on en déduit

$$
\begin{aligned}
|f-g|^2&=|f|^2+|g|^2-2(f\mid g)\\
&=2-2\cos^2\alpha\\
&=2\sin^2\alpha.
\end{aligned}
$$

Sur $[0,\pi/2]$, le sinus est positif ou nul. Finalement

$$
\boxed{|f-g|=\sqrt 2\sin\alpha}.
$$

> [!METHODE]
> Contrôler les deux configurations extrêmes. Pour deux droites confondues, la distance s’annule. Pour deux droites orthogonales, $f-g$ a pour coefficients diagonaux $1$ et $-1$ dans une base unitaire portée par ces droites. On retrouve le facteur $\sqrt 2$.

### Q6

> [!INDICATION]
> Pour $x\in\ker(gf)$, étudier séparément l’action de chaque projecteur sur le vecteur $fx$. Comparer ensuite les normes de Q2.

> [!INDICATION]
> Échanger les rôles des deux projecteurs pour obtenir une seconde inégalité de dimensions.

> [!INDICATION]
> Dans l’espace à trois dimensions, comment associer à chaque plan une droite sans modifier la distance entre les projecteurs considérés ?

#### Solution

**a. Une intersection nulle.** Soit $x\in\ker(gf)$. Le vecteur $y=fx$ est fixé par $f$ et annulé par $g$. Ainsi $(f-g)y=y$. La définition de la norme d’opérateur puis Q2.b donnent précisément la comparaison demandée

$$
\begin{aligned}
\|fx\|&=\|(f-g)y\|\\
&\le \|f-g\|_{\mathrm{op}}\|y\|\\
&\le |f-g|\,\|fx\|.
\end{aligned}
$$

Comme $1-|f-g|>0$, il vient $\|fx\|=0$. Si maintenant $y\in U\cap\ker g$, on peut écrire $y=fx$ et on a nécessairement $gfx=0$. Le raisonnement précédent donne $y=0$. **La somme de $U$ et de $\ker g$ est directe.**

**b. Comparaison des rangs.** Une somme directe dans $E$ a une dimension au plus égale à $n$. Le théorème du rang donne donc

$$
\begin{aligned}
p+n-q&=\dim(U\oplus\ker g)\\
&\le n.
\end{aligned}
$$

Ainsi $p\le q$. Comme $|g-f|=|f-g|$, on peut échanger les rôles de $f$ et de $g$. On obtient la somme directe de $V$ et de $\ker f$, ainsi que $q\le p$. On a donc $\boxed{p=q}$, ce qui porte les deux sommes à la dimension de $E$.

$$
\begin{aligned}
E&=U\oplus\ker g,\\
E&=V\oplus\ker f.
\end{aligned}
$$

**c. Interprétation en dimension trois.** Comme $f$ est distinct de zéro et de l’identité, le rang commun vaut un ou deux. Au rang un, la formule de Q5 donne $\sin\alpha<1/\sqrt 2$. Au rang deux, on considère les projections sur les droites normales aux plans. Elles vérifient

$$
|(I-f)-(I-g)|=|f-g|.
$$

Or l’angle non orienté des deux plans est celui des deux normales. La condition est donc, dans les deux cas, que les images soient de même dimension et que leur angle vérifie

$$
\boxed{\alpha<\frac{\pi}{4}}.
$$

> [!PIEGE]
> La majoration de a reste valable pour $fx=0$. Diviser d’emblée par sa norme ferait perdre précisément le cas que l’on doit établir. Par ailleurs, les deux sommes directes de b peuvent être obliques.

### Q7

> [!INDICATION]
> Tester la réciproque de Q6 sur deux droites. Pour la conjugaison, construire deux bases orthonormées en commençant par les images des projecteurs.

> [!INDICATION]
> Pour c et d, décrire ce que fait le changement de base aux noyaux. Dans le calcul de l’adjoint, lire les facteurs en sens inverse.

#### Solution

**a. La réciproque échoue.** Les projecteurs sur deux droites orthogonales sont de même rang. D’après Q5, leur distance vaut $\sqrt 2$, qui dépasse $1$.

**b. Construction de $u$.** Prenons une base orthonormée de $U$ et complétons-la par une base orthonormée de $\ker f$. Faisons de même avec $V$ et $\ker g$. Puisque les rangs sont égaux, les deux premières listes ont la même longueur.

L’application linéaire $u$ envoyant la première base complète sur la seconde dans l’ordre est un automorphisme orthogonal. Elle envoie $U$ sur $V$ et le noyau du premier projecteur sur celui du second. L’application $u^{-1}$ ramène tout vecteur de $V$ dans $U$, où le premier projecteur le fixe. Sur $\ker g$, le même passage conduit dans $\ker f$. On en déduit

$$
\boxed{g=ufu^{-1}}.
$$

**c. Action de $a$ et de son adjoint.** Posons $a=uf$. L’orthogonalité de $u$ et la symétrie de $f$ donnent

$$
\begin{aligned}
a^*&=f^*u^*\\
&=fu^{-1}.
\end{aligned}
$$

Les quatre restrictions se lisent alors directement.

- Sur $\ker f$, l’application $a$ est nulle.
- Sur $U$, elle agit comme $u$ et envoie isométriquement cet espace sur $V$.
- Sur $\ker g$, l’adjoint $a^*$ est nul puisque $u^{-1}$ ramène ce noyau dans celui du premier projecteur.
- Sur $V$, il agit comme $u^{-1}$, l’isométrie inverse à valeurs dans $U$.

**d. Les deux compositions.** L’ordre des facteurs détermine l’espace sur lequel on revient au point de départ.

$$
\begin{aligned}
a^*a&=fu^{-1}uf\\
&=f^2\\
&=f,\\
aa^*&=uf^2u^{-1}\\
&=ufu^{-1}\\
&=g.
\end{aligned}
$$

> [!METHODE]
> Prolonger une isométrie de $U$ sur $V$ par zéro sur $U^\perp$. Son adjoint s’obtient en prolongeant l’isométrie inverse par zéro sur $V^\perp$. Les deux produits avec l’adjoint redonnent les projecteurs sur les espaces de départ et d’arrivée.

### Q8

> [!INDICATION]
> Pour borner les valeurs propres de $s$, exprimer $\langle sx,x\rangle$ comme une somme de carrés. Rechercher séparément le cas où la somme est nulle.

> [!INDICATION]
> Pour l’unicité, une racine carrée commute avec son carré. Étudier ce que cela implique sur chaque espace propre de $s$, y compris ceux de dimension supérieure à un.

> [!INDICATION]
> Pour e, utiliser la commutation de d afin de faire apparaître $fgf$ dans le produit $b^*b$. Comparer ensuite $fgf$ à $sf$.

#### Solution

**a. Le rôle de la somme directe.** On suppose $E=U\oplus\ker g$. Les trois termes de $s=I-f+fgf$ sont symétriques, le dernier parce que l’ordre des facteurs est inchangé par passage à l’adjoint. Or pour tout projecteur orthogonal $P$, on a $\langle Pz,z\rangle=\|Pz\|^2$. En l’appliquant à $I-f$ puis à $g$, on obtient

$$
\begin{aligned}
\langle sx,x\rangle&=\langle(I-f)x,x\rangle+\langle gfx,fx\rangle\\
&=\|(I-f)x\|^2+\|gfx\|^2\\
&\le \|(I-f)x\|^2+\|fx\|^2\\
&=\|x\|^2.
\end{aligned}
$$

Si la somme des deux carrés s’annule, on a $x=fx$ et $gfx=0$. Ainsi $x$ est à la fois dans $U$ et dans $\ker g$. La somme directe impose $x=0$. Pour un vecteur propre unitaire de $s$, le produit scalaire calculé est la valeur propre elle-même. On a donc

$$
\boxed{\operatorname{Sp}(s)\subset ]0,1]}.
$$

**b. Construction de la racine.** Le théorème spectral décompose $E$ en somme orthogonale des espaces propres de $s$. Sur chaque espace $E_\lambda(s)$, définissons

$$
tx=\sqrt{\lambda}\,x.
$$

Cette prescription détermine un endomorphisme de $E$. Dans une base orthonormée propre de $s$, sa matrice est diagonale à coefficients strictement positifs par a. Il est donc symétrique et inversible. Le calcul sur chaque espace propre donne $\boxed{t^2=s}$.

**c. Unicité.** Soit $r$ une autre racine vérifiant toutes les conditions de b. Les produits $rs$ et $sr$ valent tous deux $r^3$. Pour $x\in E_\lambda(s)$ on a donc

$$
\begin{aligned}
s(rx)&=r(sx)\\
&=\lambda rx.
\end{aligned}
$$

Donc $E_\lambda(s)$ est stable par $r$. La restriction de $r$ y est symétrique. Chacune de ses valeurs propres $\mu$ est positive et vérifie $\mu^2=\lambda$. Le seul choix est $\mu=\sqrt\lambda$. En diagonalisant cette restriction on obtient l’homothétie de rapport $\sqrt\lambda$, quelle que soit la dimension de l’espace. Ainsi **$r=t$ sur chaque espace propre, donc sur $E$**.

**d. Action de l’inverse.** Pour $x\in\ker f$, la définition de $s$ donne $sx=x$. La construction de b montre que $t$ puis $t^{-1}$ fixent $x$. Pour $z\in U$ et $x\in\ker f$, la symétrie de $t^{-1}$ donne

$$
\begin{aligned}
\langle t^{-1}z,x\rangle&=\langle z,t^{-1}x\rangle\\
&=\langle z,x\rangle\\
&=0.
\end{aligned}
$$

Ainsi $t^{-1}z\in U$. Sur ce sous-espace, les deux composés $ft^{-1}$ et $t^{-1}f$ agissent comme $t^{-1}$. Sur $\ker f$, ils sont nuls. D’où

$$
\boxed{ft^{-1}=t^{-1}f}.
$$

**e. L’isométrie cherchée.** On pose $b=gt^{-1}f$. L’adjoint est $b^*=ft^{-1}g$. Pour simplifier le produit, observons d’abord que

$$
\begin{aligned}
sf&=(I-f)f+fgf^2\\
&=fgf.
\end{aligned}
$$

On peut maintenant déplacer $t^{-1}$ à travers $f$ aux deux extrémités du calcul, en laissant $g$ à sa place.

$$
\begin{aligned}
b^*b&=ft^{-1}g^2t^{-1}f\\
&=t^{-1}(fgf)t^{-1}\\
&=t^{-1}st^{-1}f\\
&=f.
\end{aligned}
$$

Il en résulte

$$
\begin{aligned}
\|bx\|^2&=\langle b^*bx,x\rangle\\
&=\|fx\|^2.
\end{aligned}
$$

Ainsi $b$ annule $\ker f$ et préserve la norme sur $U$. Son image est contenue dans $V$ puisque la dernière opération est la projection $g$. La relation de départ sur les dimensions donne $p+n-q=n$, donc $p=q$. L’isométrie de $U$ dans $V$ est par conséquent surjective.

Sur $\ker g$, l’adjoint $b^*$ est nul. Pour $y\in V$, écrivons $y=bx$ avec $x\in U$. Alors $b^*y=fx$, donc $b^*y=x$. On retrouve les quatre propriétés de Q7.c. Le composé $bb^*$ fixe donc $V$ et annule $\ker g$, ce qui prouve la seconde identité.

$$
\boxed{b^*b=f}
$$

$$
\boxed{bb^*=g}.
$$

> [!PIEGE]
> La stabilité d’un espace propre de $s$ par une racine carrée n’impose pas à elle seule que cette racine y soit scalaire. Pour $s=I$, une symétrie orthogonale a aussi pour carré $I$. La positivité des valeurs propres écarte le choix du signe négatif.

> [!METHODE]
> Sur $U$, la projection $g$ peut raccourcir les vecteurs. Le calcul de a montre que pour un vecteur propre unitaire de $s$ appartenant à $U$, la norme après projection est $\sqrt\lambda$. Le facteur $t^{-1}$ compense cette perte avant la projection.

## Partie III — Produit de projecteurs et distances extrêmes

Le produit $fg$ a pour adjoint $gf$. Il est donc symétrique exactement lorsque les facteurs commutent. Pour l’étudier en général, on cherchera d’abord un sous-espace sur lequel il agit comme un endomorphisme symétrique.

### Q9

> [!INDICATION]
> Sur quel sous-espace l’action de $fg$ coïncide-t-elle avec celle de $fgf$ ? Où se trouve l’image de $fg$ ?

> [!INDICATION]
> Pour b, reprendre les deux droites de Q5 et calculer l’effet des projections successives sur un vecteur directeur de la première.

> [!INDICATION]
> Développer la distance au carré avant d’utiliser la commutation. Sous cette hypothèse supplémentaire, déterminer les vecteurs fixés par les deux projecteurs.

#### Solution

**a. Localisation du spectre.** Le produit $fg$ envoie tout $E$ dans $U$. Ce sous-espace est donc stable. Notons $h$ la restriction de $fg$ à $U$. Elle y coïncide avec celle de $fgf$, puisque $f$ y agit comme l’identité. Cette restriction est symétrique. Pour $x\in U$,

$$
\begin{aligned}
\langle hx,x\rangle&=\langle gx,fx\rangle\\
&=\|gx\|^2\\
&\le \|x\|^2.
\end{aligned}
$$

En prenant des vecteurs propres unitaires de $h$, on situe ses valeurs propres dans $[0,1]$. Soit $H$ la matrice de cette restriction dans une base de $U$. En complétant par une base de $U^\perp$, on obtient

$$
\operatorname{Mat}(fg)=\begin{pmatrix}H&L\\0&0\end{pmatrix}.
$$

Le déterminant d’une matrice triangulaire par blocs est le produit des déterminants des blocs diagonaux. Ainsi $\chi_{fg}(X)=X^{n-p}\chi_h(X)$. Le bloc complémentaire ajoute seulement des zéros si $p<n$. On obtient

$$
\boxed{\operatorname{Sp}(fg)\subset[0,1]}.
$$

**b. Réalisation d’une valeur donnée.** Deux projections successives sur des droites faisant un angle $\alpha$ multiplient un vecteur de la première droite par $\cos^2\alpha$ si l’on finit sur cette droite. Fixons donc $\lambda\in[0,1]$ et deux vecteurs orthonormés $e_1,e_2$. Le vecteur

$$
v=\sqrt\lambda\,e_1+\sqrt{1-\lambda}\,e_2
$$

est unitaire. Prenons pour $f$ la projection orthogonale sur la droite dirigée par $e_1$. Pour $g$, choisissons la droite dirigée par $v$. Alors

$$
\begin{aligned}
ge_1&=\sqrt\lambda\,v,\\
fge_1&=\sqrt\lambda\,fv\\
&=\lambda e_1.
\end{aligned}
$$

**Toute valeur du segment est donc réalisable**, y compris $0$ pour des droites orthogonales et $1$ pour des droites confondues.

**c. Distance et trace.** On développe la norme de Q1 en utilisant Q4.b et la symétrie de $f$.

$$
\begin{aligned}
|f-g|^2&=|f|^2+|g|^2-2(f\mid g)\\
&=p+q-2\operatorname{tr}(fg).
\end{aligned}
$$

Cette formule vaut pour tout couple de projecteurs orthogonaux.

**d. Quand les facteurs commutent.** L’hypothèse $fg=gf$ donne la symétrie de $fg$ et permet de calculer son carré.

$$
\begin{aligned}
(fg)^2&=f^2g^2\\
&=fg.
\end{aligned}
$$

D’après Q4, le produit est un projecteur orthogonal. L’écriture $fg$ place son image dans $U$. L’écriture $gf$ la place aussi dans $V$. Inversement, tout vecteur commun aux deux images est fixé successivement par $g$ puis $f$. Ainsi **$fg$ projette orthogonalement sur $U\cap V$**.

Le noyau est l’orthogonal de cette image. Comme l’orthogonal d’une somme est l’intersection des orthogonaux, on obtient en dimension finie

$$
\begin{aligned}
\ker(fg)&=(U\cap V)^\perp\\
&=U^\perp+V^\perp.
\end{aligned}
$$

Posons $m=\dim(U\cap V)$. Dans une base adaptée, les $m$ premiers coefficients diagonaux valent $1$. Les $n-m$ autres valent $0$. Ces effectifs sont les multiplicités des valeurs propres, une valeur de multiplicité nulle étant absente. La trace vaut $m$, d’où

$$
\boxed{|f-g|^2=p+q-2m}.
$$

> [!PIEGE]
> Pour deux droites faisant un angle de $\pi/4$, leur intersection est nulle et la trace du produit vaut $1/2$ d’après Q5. On ne peut donc pas remplacer la trace par la dimension de l’intersection avant d’avoir justifié la commutation.

### Q10

> [!INDICATION]
> Pour la compacité, remplacer la condition de rang par une équation continue valable sur l’ensemble des projecteurs.

> [!INDICATION]
> Pour le minimum, chercher à écrire les écarts entre la trace du produit et chacun des rangs comme des carrés de normes. Les projections complémentaires permettent de mesurer ce qui est perdu.

> [!INDICATION]
> Pour le maximum, calculer la somme des carrés des distances de $f$ à $g$ et à $I-g$. Quel est le rang du second projecteur ?

#### Solution

**a. Compacité.** Par Q4, l’ensemble $\mathcal P_p$ des projecteurs orthogonaux de rang $p$ est défini par les équations

$$
\begin{aligned}
f^2-f&=0,\\
f^*-f&=0,\\
\operatorname{tr}f&=p.
\end{aligned}
$$

Les applications intervenant à gauche sont continues, car leurs coordonnées dans une base fixée sont polynomiales. L’ensemble est fermé. Il est aussi borné puisque $|f|=\sqrt p$. En dimension finie, tout fermé borné est compact et toutes les normes sont équivalentes. Ainsi **$\mathcal P_p$ est compact pour toute norme sur $\mathcal L$**. La fonction continue $\delta(f)=|f-g|$ y atteint ses deux extrêmes.

**b. Détermination du minimum.** On fixe $g\in\mathcal P_q$. D’après Q9.c, minimiser la distance revient à maximiser $T=\operatorname{tr}(fg)$. Pour majorer $T$ sans supposer que les deux projecteurs commutent, on calcule

$$
\begin{aligned}
|(I-g)f|^2&=\operatorname{tr}\bigl(f(I-g)^2f\bigr)\\
&=\operatorname{tr}(f^2)-\operatorname{tr}(fgf)\\
&=p-T.
\end{aligned}
$$

La dernière ligne utilise la cyclicité de la trace et $f^2=f$. En échangeant $f$ et $g$, on trouve aussi

$$
|(I-f)g|^2=q-T.
$$

Donc $T\le\min(p,q)$, ce qui donne

$$
\begin{aligned}
\delta(f)^2&\ge p+q-2\min(p,q)\\
&=|p-q|.
\end{aligned}
$$

L’un des deux carrés doit s’annuler pour qu’il y ait égalité. C’est ce qui détermine la position des deux images.

- Pour $p\le q$, il faut et il suffit que $(I-g)f=0$. Tous les vecteurs de $U$ sont alors fixés par $g$. Autrement dit, $U\subseteq V$, ce qui équivaut à $\ker g\subseteq\ker f$.
- Pour $p\ge q$, on demande $(I-f)g=0$. La condition est $V\subseteq U$, ou encore $\ker f\subseteq\ker g$.

Dans la première situation, on choisit $p$ vecteurs d’une base de $V$ pour engendrer $U$. Dans la seconde, on complète une base de $V$ par $p-q$ vecteurs de $V^\perp$ pris dans une base de cet espace. Chaque fois, le projecteur orthogonal sur $U$ réalise l’égalité. Ainsi

$$
\boxed{\min_{f\in\mathcal P_p}\delta(f)=\sqrt{|p-q|}}.
$$

Lorsque $U\subseteq V$, on a $gf=f$. En passant à l’adjoint, on obtient $fg=f$. Lorsque l’inclusion est inversée, les deux composés valent $g$. Les projecteurs trouvés commutent donc tous avec $g$.

**c. Détermination du maximum.** Le projecteur complémentaire $I-g$ a pour image $\ker g$ et pour noyau $V$. Son rang est $n-q$. Comme $\operatorname{tr}(f(I-g))=p-T$, la formule de Q9.c donne

$$
\begin{aligned}
|f-(I-g)|^2&=p+n-q-2(p-T)\\
&=n-|f-g|^2.
\end{aligned}
$$

La plus grande distance à $g$ est donc réalisée exactement par les projecteurs les plus proches de $I-g$. La question b donne

$$
\max_{f\in\mathcal P_p}\delta(f)^2=n-|p+q-n|.
$$

Pour relier cette valeur à $m$, la formule de Grassmann donne

$$
\begin{aligned}
m&=p+q-\dim(U+V)\\
&\ge p+q-n.
\end{aligned}
$$

Comme $m$ est aussi positif ou nul, posons $m_0=\max(0,p+q-n)$. Les deux formes de la réponse sont

$$
\begin{aligned}
\max_{f\in\mathcal P_p}\delta(f)&=\sqrt{n-|p+q-n|}\\
&=\boxed{\sqrt{p+q-2m_0}}.
\end{aligned}
$$

L’application des conditions d’égalité de b à $I-g$ donne toute la géométrie cherchée.

- Si $p+q\le n$, il faut et il suffit que $U\subseteq\ker g$. C’est équivalent à $V\subseteq\ker f$. Les images sont orthogonales et l’intersection a pour dimension $m_0=0$.
- Si $p+q\ge n$, il faut et il suffit que $\ker g\subseteq U$, ce qui équivaut à $\ker f\subseteq V$. Les noyaux sont orthogonaux. Puisque $V+\ker g=E$, on a alors $U+V=E$ et l’intersection a pour dimension $m_0=p+q-n$.

Ces positions sont réalisables par la construction de b. Elles entraînent la commutation avec $I-g$, donc avec $g$. **Parmi les projecteurs commutant avec $g$, l’égalité $m=m_0$ caractérise le maximum** d’après Q9.d.

> [!METHODE]
> Deux contrôles rapides permettent de vérifier les signes. Si $p=q$, la distance minimale est nulle et impose $f=g$. Si $p+q=n$, la distance maximale est $\sqrt n$ et impose $f=I-g$.

### Q11

> [!INDICATION]
> Traduire séparément la symétrie et l’idempotence de $F$. Quelle relation entre les blocs est la transposée d’une autre ?

> [!INDICATION]
> Comparer les deux produits matriciels avec $G$. Utiliser la symétrie de $A$ pour transformer une condition sur son spectre en une identité polynomiale.

> [!INDICATION]
> Reprendre les cas d’égalité de Q10. À quel moment a-t-on fait intervenir la commutation dans leur démonstration ?

#### Solution

**a. Les relations par blocs.** Supposons $0<q<n$. Dans une base orthonormée adaptée à $V\oplus\ker g$, on écrit

$$
G=\begin{pmatrix}I_q&0\\0&0\end{pmatrix},
$$

$$
F=\begin{pmatrix}A&B\\C&D\end{pmatrix}.
$$

La matrice $B$ représente une application de $\ker g$ vers $V$. Les blocs de $F^*=F$ donnent

$$
\begin{aligned}
A^*&=A,\\
D^*&=D,\\
C&=B^*.
\end{aligned}
$$

On remplace désormais $C$ par $B^*$ et on calcule

$$
F^2=\begin{pmatrix}
A^2+BB^*&AB+BD\\
B^*A+DB^*&B^*B+D^2
\end{pmatrix}.
$$

Le bloc inférieur gauche est l’adjoint du bloc supérieur droit. Il reste donc trois relations à imposer

$$
\begin{aligned}
A^2+BB^*&=A,\\
AB+BD&=B,\\
B^*B+D^2&=D.
\end{aligned}
$$

Par Q4.a, **ces six relations caractérisent les projecteurs orthogonaux**.

**b. Condition sur $B$.** À droite, $G$ annule les dernières colonnes. À gauche, il annule les dernières lignes. Ainsi

$$
FG=\begin{pmatrix}A&0\\B^*&0\end{pmatrix},
$$

$$
GF=\begin{pmatrix}A&B\\0&0\end{pmatrix}.
$$

Le premier produit est triangulaire par blocs. Son polynôme caractéristique est $X^{n-q}\chi_A(X)$. Le problème porte donc sur les seules valeurs propres de $A$.

La matrice $A$ est symétrique réelle, donc diagonalisable. Dire que chacune de ses valeurs propres vaut $0$ ou $1$ revient à dire que son carré lui est égal. Par a, cette condition équivaut à $BB^*=0$. Or pour tout $x\in V$,

$$
\langle BB^*x,x\rangle=\|B^*x\|^2.
$$

Si $BB^*=0$, cette norme s’annule pour tout $x$, donc $B^*=0$. Réciproquement, $B=0$ donne $BB^*=0$. La condition cherchée est donc

$$
\boxed{B=0}.
$$

La comparaison des deux produits montre que cette condition est aussi nécessaire et suffisante pour avoir $\boxed{fg=gf}$.

**c. Les extrêmes hors du cas commutatif.** Les identités de Q10.b sur les carrés des normes valent pour tout $f$. Elles imposent l’inclusion d’une image dans l’autre au minimum. Au maximum, on retrouve cette inclusion entre les images de $f$ et de $I-g$. Dans les deux cas, la commutation avec $g$ est une conséquence de l’égalité. **Seuls des projecteurs qui commutent avec $g$ peuvent donc réaliser un extrême.**

> [!PIEGE]
> La matrice triangulaire par blocs $FG$ permet de lire son polynôme caractéristique. Pour en déduire une base propre, il faut encore tenir compte du bloc $B^*$, surtout lorsque $A$ admet la valeur propre nulle.

### Q12

> [!INDICATION]
> Écrire l’équation propre pour un vecteur à deux composantes dans $V\oplus\ker g$. Pour quelle valeur de $\lambda$ la seconde équation cesse-t-elle de déterminer la seconde composante ?

> [!INDICATION]
> Pour $x\in\ker A$, utiliser la première relation de Q11.a issue du carré de $F$ afin de calculer $\|B^*x\|^2$.

> [!INDICATION]
> Partir d’une base propre du premier bloc. Comment contrôler l’indépendance des vecteurs obtenus dans $E$ à l’aide de la projection $g$ ?

#### Solution

**a. Vecteurs propres.** Supposons $0<q<n$. Écrivons un vecteur de $E$ sous la forme $(x,y)$ dans $V\oplus\ker g$. Le produit de Q11.b donne

$$
FG\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}Ax\\B^*x\end{pmatrix}.
$$

Le couple doit être non nul et satisfaire

$$
\begin{aligned}
Ax&=\lambda x,\\
B^*x&=\lambda y.
\end{aligned}
$$

**Si $\lambda\ne 0$**, la seconde équation détermine $y$. On doit avoir $x\ne0$, car sinon $y$ serait nul aussi. Réciproquement, pour tout vecteur propre $x$ de $A$ associé à $\lambda$, on obtient un vecteur propre du produit en prenant

$$
\boxed{\begin{pmatrix}x\\\lambda^{-1}B^*x\end{pmatrix}}.
$$

Ceci décrit tous les vecteurs propres pour cette valeur.

**Si $\lambda=0$**, il faut avoir $Ax=0$ et $B^*x=0$. La première condition entraîne la seconde, car Q11.a donne pour $x\in\ker A$

$$
\begin{aligned}
\|B^*x\|^2&=\langle BB^*x,x\rangle\\
&=\langle (A-A^2)x,x\rangle\\
&=0.
\end{aligned}
$$

Il n’y a aucune contrainte sur $y$. On prend donc tous les couples non nuls avec $x\in\ker A$ et $y\in\ker g$. De plus, $F$ annule $(x,0)$ exactement quand $Ax=0$, d’après le calcul précédent. On peut ainsi identifier les deux écritures du noyau

$$
\begin{aligned}
\ker(fg)&=\ker A\oplus\ker g\\
&=(V\cap\ker f)\oplus\ker g.
\end{aligned}
$$

**Aux rangs extrêmes**, si $q=0$, le produit est nul, donc tout vecteur non nul est propre pour $0$. Si $q=n$, on a $fg=f$. Les vecteurs non nuls de $U$ sont propres pour $1$. Ceux de $\ker f$ sont propres pour $0$. Un espace réduit à zéro ne fournit aucun vecteur propre.

**b. Construction d’une base propre.** Les deux rangs extrêmes sont réglés par a. Pour $0<q<n$, choisissons une base propre $(x_1,\ldots,x_q)$ de $A$, possible par symétrie. À chaque $x_i$ de valeur propre $\lambda_i$ associons un vecteur $w_i$ de l’espace entier.

- Si $\lambda_i\ne 0$, on prend $w_i=(x_i,\lambda_i^{-1}B^*x_i)$.
- Si $\lambda_i=0$, on prend $w_i=(x_i,0)$.

Dans les deux cas, $w_i$ est propre et sa première composante est $x_i$. Complétons la famille par les vecteurs $(0,y_j)$, où les $y_j$ forment une base de $\ker g$. Ils sont propres pour $0$.

Projetons une relation de dépendance entre ces vecteurs sur $V$. Elle devient une relation entre les $x_i$, ce qui annule les coefficients des $w_i$. Il ne reste alors qu’une relation entre les $y_j$, donc tous les autres coefficients sont également nuls. On a construit $n$ vecteurs propres indépendants. Ainsi **$fg$ est toujours diagonalisable sur $\mathbb R$**.

> [!METHODE]
> Pour voir la différence entre une base propre et une base orthonormée propre, reprendre deux droites faisant un angle de $\pi/4$. Avec $g$ sur le premier axe et $f$ sur la première bissectrice, le produit a pour première colonne $(1/2,1/2)$ et pour seconde colonne le vecteur nul. Les directions propres sont la première bissectrice et le second axe. Elles ne sont pas orthogonales.

## Bilan

- **Normes.** Dans une base orthonormée, la norme issue de la trace additionne les contributions de toutes les colonnes au carré. La plus grande valeur propre de $a^*a$ donne le carré de la norme d’opérateur.
- **Géométrie.** Un vecteur fixé par un projecteur et annulé par l’autre empêche leur distance d’être strictement inférieure à $1$. Pour deux droites, le seuil correspond exactement à un angle de $\pi/4$.
- **Optimisation.** Les carrés $|(I-g)f|^2$ et $|(I-f)g|^2$ donnent à la fois la borne et les cas d’égalité. Le passage au projecteur complémentaire transforme le maximum en un problème de minimum.
- **Diagonalisation.** La relation $BB^*=A-A^2$ permet de traiter la valeur propre nulle sans division. C’est elle qui permet de compléter les vecteurs propres issus de $A$ par ceux de $\ker g$.

Pour reprendre le sujet sans aide, refaire Q8.c en justifiant la stabilité de chaque espace propre, puis Q12.b en expliquant pourquoi la projection sur la première composante suffit à prouver la liberté.

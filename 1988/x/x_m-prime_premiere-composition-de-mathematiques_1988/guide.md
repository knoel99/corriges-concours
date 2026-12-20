# X M prime — Première composition de mathématiques 1988 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4097c9b31984e6ba6e8a30d77a03bf9220f29626#diff-96c02e425fc30f0bd4b877b0b771f06255fe550ce004080ff2fe57620fb87930) |

## Présentation du sujet

Cette épreuve de quatre heures étudie les endomorphismes de l’espace vectoriel des matrices complexes qui conservent le rang, le déterminant ou le spectre.

On note $E=\mathbb C^n$ et $\mathcal M=M_n(\mathbb C)$, avec $n\ge 2$. La transposée d’une matrice $X$ est notée $X^{\mathsf T}$ et son adjointe $X^*$.

Le spectre $\operatorname{sp}X$ compte les valeurs propres avec leur multiplicité algébrique. On note $E_{ij}$ les unités matricielles.

La partie I enchaîne des applications de la décomposition en somme directe, du théorème du rang et de la similitude. Dans la partie II, on passe des matrices de rang $1$ à la classification de $\Phi$. Le point qui demande le plus d’attention est le passage d’une formule valable à $y$ fixé à une formule qui vaut simultanément pour tous les $y$. La partie III exploite cette classification. On peut chercher les calculs de déterminants et de traces des Q11 et Q12 avant d’avoir établi les formes finales de la partie II.

La partie I est indépendante de la suite : les Q5 à Q7 donnent les points d’appui de la partie II. Si la preuve de Q9.c bloque, avancer en admettant provisoirement la classification de la partie II permet de traiter les mécanismes propres à la partie III. Avant de lire une solution, essayez de tirer une étape de la première indication. Les questions les plus structurantes proposent une seconde piste.

## Partie I

### Rappels de cours

Le noyau d’une forme linéaire non nulle est un hyperplan. Pour construire un supplémentaire, il suffit de trouver un vecteur sur lequel la forme ne s’annule pas. La projection sur ce supplémentaire s’obtient en ajustant le coefficient de ce vecteur pour que la différence soit dans le noyau.

Pour une matrice carrée, le théorème du rang relie le rang à la dimension du noyau. La multiplicité algébrique d’une valeur propre se lit dans le polynôme caractéristique. Sa multiplicité géométrique se calcule en résolvant le système propre. Ces multiplicités coïncident pour une matrice diagonalisable.

La transposition conserve le déterminant, y compris celui de $tI-X$. La similitude conserve elle aussi le polynôme caractéristique. Pour distinguer transposée et adjointe sur $\mathbb C$, gardez à l’esprit que seule l’adjointe conjugue les coefficients.

### Q1

> [!INDICATION]
> Décomposer $\mathcal M$ selon le noyau de la trace et la droite engendrée par la matrice identité. Calculer séparément l’action de $\Gamma$ sur ces deux sous-espaces.

#### Solution

La matrice $X-\frac{\operatorname{tr}X}{n}I$ est de trace nulle. Comme $\operatorname{tr}I=n$, on a la décomposition directe

$$\mathcal M=\ker(\operatorname{tr})\oplus\mathbb C I.$$

Sur ces deux facteurs, $\Gamma(X)=-X+(\operatorname{tr}X)I$ agit respectivement par multiplication par $-1$ et par $n-1$. Ces scalaires sont distincts.

**La valeur propre $-1$ a pour espace propre $\ker(\operatorname{tr})$ et pour multiplicité $n^2-1$. La valeur propre $n-1$ a pour espace propre $\mathbb C I$ et pour multiplicité $1$.**

> [!METHODE]
> Pour une application de la forme $X\mapsto aX+\ell(X)V$, regarder d’abord $\ker\ell$ et $\mathbb C V$. Lorsque $\ell(V)\ne 0$, ces deux sous-espaces sont supplémentaires et réduisent le calcul des valeurs propres à deux actions scalaires.

### Q2

> [!INDICATION]
> Un polynôme en $\Gamma$ agit sur chaque espace propre par un scalaire. Chercher un polynôme qui annule ces deux actions.

> [!INDICATION]
> Pour déterminer l’antécédent d’une matrice donnée, prendre d’abord la trace de l’équation qui le définit.

#### Solution

La décomposition de Q1 fournit une base propre, donc **$\Gamma$ est diagonalisable**. Le polynôme suivant s’annule sur les deux valeurs propres, donc annule $\Gamma$.

$$\boxed{P(t)=(t+1)(t-n+1).}$$

Aucune valeur propre n’est nulle. Pour déterminer l’inverse en $X$, on écrit $X=\Gamma(Y)$, d’où $\operatorname{tr}X=(n-1)\operatorname{tr}Y$. En reportant dans la définition, on obtient

$$\boxed{\Gamma^{-1}(X)=-X+\frac{\operatorname{tr}X}{n-1}I.}$$

On peut également déduire l’inverse du polynôme annulateur. Si $\operatorname{Id}_{\mathcal M}$ désigne l’application identité de $\mathcal M$, la relation obtenue est

$$\Gamma^2-(n-2)\Gamma=(n-1)\operatorname{Id}_{\mathcal M}.$$

En factorisant par $\Gamma$, on lit une autre écriture de son inverse.

$$\Gamma^{-1}=\frac{\Gamma-(n-2)\operatorname{Id}_{\mathcal M}}{n-1}.$$

> [!PIEGE]
> L’inverse demandé est celui de l’application $\Gamma$. Il est défini sur toute matrice $X$, même singulière.

### Q3.a

> [!INDICATION]
> Puisque $X$ est déjà de rang maximal, chercher à quelle condition il existe un vecteur non nul annulé par $\Gamma(X)$.

#### Solution

Posons $s=\operatorname{tr}X$. Le noyau de $\Gamma(X)$ est celui de $X-sI$.

Sous l’hypothèse $\operatorname{rg}X=n$, **les rangs sont égaux si $s\notin\operatorname{sp}X$. Ils vérifient $\operatorname{rg}\Gamma(X)<\operatorname{rg}X$ si $s\in\operatorname{sp}X$.**

### Q3.b

> [!INDICATION]
> Utiliser le théorème du rang pour ramener la comparaison à celle des dimensions des noyaux. Identifier les espaces propres correspondants de $X$.

> [!INDICATION]
> Pour tester ce que détermine le spectre, comparer une matrice diagonale ayant une valeur propre répétée et une matrice triangulaire de même diagonale qui modifie l’espace propre associé.

#### Solution

Pour $\lambda\in\mathbb C$, posons $d_\lambda=\dim\ker(X-\lambda I)$. Le théorème du rang donne

$$\operatorname{rg}\Gamma(X)-\operatorname{rg}X=d_0-d_s.$$

**Les rangs sont égaux si $d_s=d_0$. Le rang de $\Gamma(X)$ est inférieur si $d_s>d_0$ et supérieur si $d_s<d_0$.** En particulier, si $s=0$, les rangs sont égaux.

Si $s\notin\operatorname{sp}X$, alors $\Gamma(X)$ est inversible et son rang est strictement supérieur à celui de $X$.

Lorsque $s$ est une valeur propre non nulle, le spectre au sens de l’énoncé peut laisser la comparaison indéterminée. En dimension $4$, prenons $D=\operatorname{diag}(0,1,1,-1)$ et $D'=D+E_{23}$. Les deux matrices sont triangulaires de même diagonale, de trace $1$ et de rang $3$.

Le noyau de $D-I$ est de dimension $2$. Celui de $D'-I$ est de dimension $1$. Les noyaux de $D$ et de $D'$ sont tous deux la droite $\mathbb C e_1$ : $d_0=1$ dans les deux cas. Il s’ensuit que $\operatorname{rg}\Gamma(D)=3+1-2=2$ et $\operatorname{rg}\Gamma(D')=3+1-1=3$.

En dimension $3$, le cas où $s\ne 0$ appartient au spectre de $X$ singulière se précise. Une des trois valeurs propres est $0$ et une autre $s$.

La dernière est donc $0$, car leur somme vaut $s$. Ainsi $s$ est simple, d’où $\operatorname{rg}\Gamma(X)=2$. Comme $s\ne 0$ et $X$ est singulière, son rang vaut $1$ ou $2$ : si $\operatorname{rg}X=2$, les rangs sont égaux ; si $\operatorname{rg}X=1$, $\operatorname{rg}\Gamma(X)=2>\operatorname{rg}X$.

> [!PIEGE]
> La présence de $s$ dans le spectre suffit pour décider si $X-sI$ est singulière. Pour lire le rang exact, il faut la dimension de l’espace propre. La multiplicité de $s$ dans le polynôme caractéristique donne une borne supérieure de cette dimension.

### Q4

> [!INDICATION]
> Écrire les quatre coefficients de $\Gamma(X)$. Essayer de retrouver cette matrice à partir de $X^{\mathsf T}$ par une similitude associée à un échange de coordonnées signé.

> [!INDICATION]
> Si deux matrices unitaires réalisent la même conjugaison, exprimer la propriété que vérifie leur quotient en composant les deux conjugaisons.

#### Solution

Pour $X=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, posons $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. Cette matrice est unitaire de déterminant $1$. Le calcul donne

$$JX^{\mathsf T}J^*=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.$$

La matrice de droite est $\Gamma(X)$. La transposition conserve le rang et le polynôme caractéristique, et le passage de $X^{\mathsf T}$ à $\Gamma(X)$ est une similitude. **Le rang, le déterminant et le spectre sont donc conservés.**

Soit $A$ une autre matrice unitaire réalisant l’identité demandée. Alors $J^*A$ commute avec toute matrice, puisque $X^{\mathsf T}$ parcourt $\mathcal M$. Commuter avec les $E_{ii}$ impose à $J^*A$ d’être diagonale.

Commuter avec les $E_{ij}$ pour $i\ne j$ impose l’égalité de ses coefficients diagonaux. On a donc $A=cJ$, et $\det A=1$ impose $c^2=1$. Les deux signes conviennent.

$$\boxed{A\in\{J,-J\}.}$$

> [!METHODE]
> Pour tester la commutation avec toutes les matrices, prendre successivement les projections $E_{ii}$ puis les unités $E_{ij}$ pour $i\ne j$. Les premières isolent les directions de la base canonique. Les secondes les relient et empêchent la matrice de commutation d’agir par des scalaires différents sur deux directions.

## Partie II

Dans cette partie, $\Phi$ est un endomorphisme de $\mathcal M$ qui conserve le rang.

### Rappels de cours

L’action de la matrice $xy^{\mathsf T}$ sur un vecteur $u$ s’écrit

$$u\longmapsto (y^{\mathsf T}u)x.$$

Pour des facteurs non nuls, son image est la droite dirigée par $x$ et son espace des lignes est la droite dirigée par $y^{\mathsf T}$. Cette lecture permet de comparer deux factorisations sans développer leurs coefficients.

Deux formes linéaires indépendantes sur $E$ définissent une application surjective de $E$ vers $\mathbb C^2$. Un vecteur $u$ permet donc de prescrire arbitrairement les deux valeurs de ces formes. Cet outil intervient chaque fois qu’on doit détecter un rang $2$.

### Q5.a

> [!INDICATION]
> Pour une matrice de rang $1$, choisir un générateur de l’image. Quelle est la nature de la fonction qui associe à $u$ la coordonnée de $Xu$ sur ce générateur ?

#### Solution

Soient $x,y$ non nuls. La forme linéaire $y^{\mathsf T}$ étant non nulle, l’image de $xy^{\mathsf T}$ est la droite $\mathbb C x$.

Réciproquement, si $X$ est de rang $1$, choisissons $x\ne 0$ dans son image. Alors $Xu=\ell(u)x$, où $\ell$ est une forme linéaire non nulle.

En écrivant $\ell(u)=y^{\mathsf T}u$, on obtient **$X=xy^{\mathsf T}$ avec $x,y\ne 0$.**

La coordonnée est linéaire. C’est la composée de $u\mapsto Xu$ avec l’application linéaire qui identifie la droite image à $\mathbb C$ en envoyant son générateur sur un. Cette même extraction de coefficient servira en Q6.c et en Q9.c.

### Q5.b

> [!INDICATION]
> Dans un sens, étudier quelles paires de coefficients devant $x$ et $z$ sont accessibles lorsque le vecteur d’entrée varie. Dans l’autre, choisir une base du plan image.

#### Solution

Supposons les couples $(x,z)$ et $(y,w)$ libres. La matrice $xy^{\mathsf T}+zw^{\mathsf T}$ représente la composée des applications $u\mapsto(y^{\mathsf T}u,w^{\mathsf T}u)$ et $(a,b)\mapsto ax+bz$. La première est surjective sur $\mathbb C^2$ par indépendance de ses deux lignes et la seconde injective.

Le rang vaut donc $2$.

Réciproquement, pour une matrice $X$ de rang $2$, prenons une base $(x,z)$ de son image. Les coordonnées de $Xu$ dans cette base sont deux formes linéaires $y^{\mathsf T}u$ et $w^{\mathsf T}u$.

Elles sont indépendantes, car $Xu$ parcourt tout le plan image. On obtient **$X=xy^{\mathsf T}+zw^{\mathsf T}$ avec $(x,z)$ et $(y,w)$ libres.**

> [!METHODE]
> Lorsque $y^{\mathsf T}$ et $w^{\mathsf T}$ sont indépendantes, on peut prescrire les deux coordonnées de la sortie. Choisir $(1,0)$ pour un vecteur d’entrée et $(0,1)$ pour un autre. On vérifie ainsi directement que les deux vecteurs $x$ et $z$ appartiennent à l’image de la somme.

### Q6.a

> [!INDICATION]
> Pour examiner l’unicité, comparer les images des deux matrices écrites comme produits d’une colonne par une ligne.

#### Solution

La matrice $xy^{\mathsf T}$ a rang $1$, tout comme son image par $\Phi$. La Q5.a donne $\Phi(xy^{\mathsf T})=pq^{\mathsf T}$ avec $p,q\ne 0$.

Dans toute autre écriture, le premier facteur engendre la même droite image, donc vaut $\lambda p$ pour un certain $\lambda\in\mathbb C^*$. L’égalité des matrices impose alors que le second facteur vaille $\lambda^{-1}q$. **Le couple n’est donc pas unique : les couples possibles sont exactement les $(\lambda p,\lambda^{-1}q)$ pour $\lambda\ne 0$.**

### Q6.b

> [!INDICATION]
> Appliquer Q5.b à la somme des deux images associées à $x_1$ et $x_2$. Quel est le rang maximal de la matrice d’origine ?

> [!INDICATION]
> Pour une nouvelle factorisation de facteur gauche $p$, chercher avec lequel des deux facteurs gauches précédents on peut reproduire cet argument.

#### Solution

Écrivons $\Phi(x_i y_0^{\mathsf T})=p_iq_i^{\mathsf T}$ pour $i=1,2$. Par linéarité,

$$\Phi((x_1+x_2)y_0^{\mathsf T})=p_1q_1^{\mathsf T}+p_2q_2^{\mathsf T}.$$

Cette matrice est de rang au plus $1$. Les $p_i$ étant indépendants, Q5.b impose que $q_1$ et $q_2$ soient liés. Ils sont non nuls, donc engendrent la même droite. Posons $q_0=q_1$.

Pour $x\ne 0$, écrivons $\Phi(xy_0^{\mathsf T})=pq^{\mathsf T}$. Comme $p\ne 0$, il est indépendant de l’un au moins des $p_i$.

La même comparaison, appliquée à $\Phi((x+x_i)y_0^{\mathsf T})$, impose $q\in\mathbb C q_i$, donc $q\in\mathbb C q_0$. On absorbe le coefficient de proportionnalité dans $p$. Pour $x=0$, on prend $p=0$.

**Le facteur droit $q_0$ peut ainsi être fixé pour tout $x$.**

> [!METHODE]
> Le test sur une somme seule ne suffit que pour la paire de matrices comparée. Les deux directions indépendantes $p_1,p_2$ servent ensuite de références. Un vecteur non nul ne peut appartenir à leurs deux droites, de sorte que ce test peut être appliqué à chaque nouveau facteur gauche.

### Q6.c

> [!INDICATION]
> Évaluer la matrice image sur un vecteur choisi une fois pour toutes afin d’isoler le facteur gauche. Déduire l’injectivité de l’application ainsi obtenue à partir des rangs.

#### Solution

Choisissons $u_0$ tel que $q_0^{\mathsf T}u_0=1$. Dans la décomposition obtenue en Q6.b, le facteur gauche est $\Phi(xy_0^{\mathsf T})u_0$. Il dépend linéairement de $x$. Si $A$ désigne la matrice de cette application, on a

$$\boxed{\Phi(xy_0^{\mathsf T})=Axq_0^{\mathsf T}.}$$

Pour $x\ne 0$, la matrice de gauche a rang $1$, donc $Ax\ne 0$. Ainsi $A$ est injective et, puisqu’elle est carrée, inversible.

Le choix d’un même $u_0$ est important. Il montre que l’on extrait le facteur gauche par une opération linéaire uniforme. L’unicité de ce facteur pour le $q_0$ choisi en découle aussi, car multiplier l’égalité de deux telles factorisations à droite par $u_0$ redonne les deux colonnes.

### Q7

> [!INDICATION]
> Fixer un représentant de la droite contenant les facteurs gauches. Utiliser ensuite une forme linéaire ajustée sur ce représentant pour lire la ligne variable.

#### Solution

Fixons un vecteur $p_0\ne 0$ apparaissant dans une factorisation pour un $x_0\ne 0$. Par hypothèse, tous les facteurs gauches pour $x\ne 0$ sont colinéaires à $p_0$. En les renormalisant, on écrit $\Phi(xy_0^{\mathsf T})=p_0 q(x)^{\mathsf T}$ pour $x\ne 0$.

Cette formule vaut aussi en $0$ en prenant $q(0)=0$.

Choisissons une forme linéaire $\ell$ telle que $\ell p_0=1$. On a $q(x)^{\mathsf T}=\ell\Phi(xy_0^{\mathsf T})$, donc $q$ est linéaire. Pour $x\ne 0$, la conservation du rang donne $q(x)\ne 0$.

La matrice de $q$ est donc inversible. En la notant $B^{\mathsf T}$, on obtient

$$\boxed{\Phi(xy_0^{\mathsf T})=p_0 x^{\mathsf T}B.}$$

> [!METHODE]
> Les Q6 et Q7 épuisent les cas pour $y_0$ fixé. Soit deux facteurs gauches sont indépendants et l’argument des sommes force une direction commune à droite, soit tous les facteurs gauches sont dans la même droite. La représentation des lignes variables sous la forme $x^{\mathsf T}B$ s’obtient en transposant l’écriture matricielle de l’application $x\mapsto q(x)$.

### Q8.a

> [!INDICATION]
> Sous une hypothèse de proportionnalité, utiliser la linéarité en $y$ pour comparer les deux expressions. Faire varier la droite image de l’une d’entre elles.

#### Solution

Dans l’hypothèse $\mathrm H$, $p_0$ et $q_0$ sont non nuls par conservation du rang. Si $y'_0=\lambda y_0$ avec $\lambda\ne 0$, alors $\Phi(x(y'_0)^{\mathsf T})=\lambda Axq_0^{\mathsf T}$.

Pour tout $x\ne 0$, les deux expressions de cette matrice imposent $\mathbb C Ax=\mathbb C p_0$. C’est impossible, car $A$ est surjective et $n\ge 2$. **Les vecteurs $y_0$ et $y'_0$ sont indépendants.**

### Q8.b

> [!INDICATION]
> Le choix proposé dans l’énoncé fait coïncider deux facteurs gauches. Calculer le rang avant et après application de $\Phi$ en exploitant cette coïncidence.

#### Solution

Prenons $x=A^{-1}p_0$, qui est non nul, et choisissons $x'$ indépendant de $x$. Par Q5.b et Q8.a, la matrice $xy_0^{\mathsf T}+x'(y'_0)^{\mathsf T}$ est de rang $2$. Or

$$\Phi(xy_0^{\mathsf T}+x'(y'_0)^{\mathsf T})=p_0\bigl(q_0^{\mathsf T}+(x')^{\mathsf T}B\bigr).$$

Cette image a rang au plus $1$, en contradiction avec la conservation du rang. **L’hypothèse $\mathrm H$ est donc impossible.**

### Q9.a

> [!INDICATION]
> Sortir le scalaire $\lambda$ du produit et utiliser la linéarité de $\Phi$.

#### Solution

Pour $y=\lambda y_0$, la linéarité donne

$$\boxed{\Phi(xy^{\mathsf T})=\lambda Axq_0^{\mathsf T}.}$$

### Q9.b

> [!INDICATION]
> Appliquer l’alternative des Q6 et Q7 avec $y$ à la place de $y_0$, puis utiliser Q8.

> [!INDICATION]
> Pour tester l’indépendance des facteurs droits, former une matrice de rang $2$ avec $y_0$ et $y$. Pour la question d’unicité, considérer l’espace des lignes de la matrice image pour un $x$ non nul.

#### Solution

Pour $y$ indépendant de $y_0$, les Q6 et Q7 donnent les deux possibilités pour la famille $\Phi(xy^{\mathsf T})$. La forme de Q7 conduirait à l’hypothèse $\mathrm H$, écartée en Q8. Il existe donc une matrice inversible $A_y$ et un vecteur non nul $q$ tels que

$$\Phi(xy^{\mathsf T})=A_yxq^{\mathsf T}.$$

Prenons $x,x'$ indépendants. La matrice $xy_0^{\mathsf T}+x'y^{\mathsf T}$ est de rang $2$ par Q5.b. Si $q$ et $q_0$ étaient liés, son image aurait au plus le rang $1$ par factorisation du facteur droit.

Ainsi $q$ est indépendant de $q_0$.

Pour toute autre écriture $A'_yx(q')^{\mathsf T}$, les espaces lignes coïncident dès que $x\ne 0$. On a donc $q'=\lambda^{-1}q$ pour un $\lambda\ne 0$. L’égalité des deux expressions impose alors $A'_y=\lambda A_y$.

**Le choix de $A_y$ est unique à un facteur scalaire non nul près**, qui peut être compensé dans $q$.

> [!PIEGE]
> Dans le test d’indépendance des facteurs droits, utiliser deux vecteurs indépendants $x,x'$ à gauche. Avec le même $x$ dans les deux termes, la matrice source factoriserait déjà à gauche et ne pourrait pas servir de test de rang $2$.

### Q9.c

> [!INDICATION]
> Utiliser cette fois le même $x$ dans deux termes, avec $y$ et $y_0$ à droite. Leurs images ont des facteurs droits indépendants par Q9.b.

> [!INDICATION]
> Une fois la dépendance entre les deux facteurs gauches obtenue pour chaque $x$, tester $A^{-1}A_y$ sur une base et sur les sommes de deux vecteurs de cette base. Puis isoler le facteur droit en gardant $x$ fixé.

#### Solution

Pour $y$ indépendant de $y_0$, on a

$$\Phi(x(y_0+y)^{\mathsf T})=Axq_0^{\mathsf T}+A_yxq^{\mathsf T}.$$

Le membre de gauche est de rang au plus $1$. Les facteurs droits du membre de droite étant indépendants, Q5.b impose que $A_yx$ et $Ax$ soient liés pour tout $x$. Ainsi $A^{-1}A_y$ envoie chaque vecteur sur un multiple de lui-même. Dans une base, chaque vecteur de base est donc propre. En appliquant la propriété aux sommes de deux vecteurs de base distincts, on voit que les valeurs propres associées sont toutes égales.

Il s’ensuit que $A_y=\lambda A$ avec $\lambda\ne 0$. On absorbe $\lambda$ dans $q$.

En utilisant aussi Q9.a, on peut donc écrire $\Phi(xy^{\mathsf T})=Axq(y)^{\mathsf T}$ pour tout $x,y$. Pour un $x_0\ne 0$ fixé, choisissons une forme linéaire $\ell$ telle que $\ell Ax_0=1$.

Alors $q(y)^{\mathsf T}=\ell\Phi(x_0y^{\mathsf T})$, ce qui prouve la linéarité de $q$ en $y$. Si $y\ne 0$, la conservation du rang impose $q(y)\ne 0$, donc $q$ est inversible.

Notons $B^{\mathsf T}$ sa matrice. On obtient

$$\boxed{\Phi(xy^{\mathsf T})=Axy^{\mathsf T}B.}$$

Le coefficient de proportionnalité entre $A_yx$ et $Ax$ pourrait, à ce stade, dépendre de $x$. Si $D=A^{-1}A_y$ et $De_i=\lambda_i e_i$, la linéarité donne

$$D(e_i+e_j)=\lambda_i e_i+\lambda_j e_j.$$

La colinéarité avec $e_i+e_j$ force $\lambda_i=\lambda_j$ par indépendance. Le même scalaire convient donc pour tous les vecteurs, et son absorption dans $q$ ne dépend que de $y$.

> [!METHODE]
> La linéarité en $y$ se prouve après cette normalisation. On fixe $x_0$ et $\ell$ une seule fois. Ils permettent de récupérer $q(y)$ par une formule linéaire en $y$.

### Q9.d

> [!INDICATION]
> Chercher une base de $\mathcal M$ dont chaque élément est déjà de la forme $xy^{\mathsf T}$.

#### Solution

Les unités matricielles $E_{ij}=e_i e_j^{\mathsf T}$ forment une base de $\mathcal M$. Par linéarité, la formule de Q9.c s’étend à toute matrice.

$$\boxed{\Phi(X)=AXB.}$$

### Q9.e

> [!INDICATION]
> Organiser le produit $\Phi(xy^{\mathsf T})u$ pour isoler successivement le vecteur $x$ puis le vecteur $y$.

> [!INDICATION]
> Pour $f$, chercher la droite parcourue par ses valeurs. Cette droite doit être la même pour une seconde factorisation de $\Phi$. Pour $g$, étudier le noyau en utilisant le facteur gauche fixé.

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

> [!PIEGE]
> Le rang demandé pour $g$ est la dimension d’un sous-espace de matrices. Chacune des matrices $M(u,x)$ est de rang au plus $1$. Leurs facteurs droits parcourent toutes les lignes quand $u$ varie, ce qui donne un espace de dimension $n$ pour $x\ne 0$.

### Q10.a

> [!INDICATION]
> Transposer le produit dans la formule donnée pour $y_0$ et reconnaître la situation d’une question déjà résolue.

#### Solution

La transposition est linéaire et conserve le rang, donc $\Phi'(X)=\Phi(X)^{\mathsf T}$ est un endomorphisme conservant le rang. Sous l’hypothèse de Q10,

$$\boxed{\Phi'(xy_0^{\mathsf T})=B^{\mathsf T}xp_0^{\mathsf T}.}$$

On reconnaît l’hypothèse de Q9 avec le facteur gauche inversible $B^{\mathsf T}$. Il existe donc une matrice inversible $C$ telle que, pour tout $x,y$,

$$\boxed{\Phi'(xy^{\mathsf T})=B^{\mathsf T}xy^{\mathsf T}C.}$$

En particulier, pour tout $X$,

$$\boxed{\Phi'(X)=B^{\mathsf T}XC.}$$

### Q10.b

> [!INDICATION]
> Revenir à $\Phi$ en utilisant le fait que la transposition est une involution. Vérifier l’ordre dans lequel réapparaissent les facteurs.

#### Solution

En transposant cette identité, on obtient

$$\boxed{\Phi(X)=C^{\mathsf T}X^{\mathsf T}B.}$$

**Les deux formes possibles sont donc $X\mapsto AXB$ et $X\mapsto AX^{\mathsf T}B$, avec $A,B$ inversibles.** Réciproquement, chacune conserve le rang, par invariance sous transposition et multiplication par une matrice inversible.

> [!METHODE]
> Au terme de la classification, les deux formules se distinguent par l’effet sur une famille où $y$ est fixé. Pour $AXB$, la direction du facteur droit reste fixe. Pour $AX^{\mathsf T}B$, c’est la direction du facteur gauche qui reste fixe.

## Partie III

### Rappels de cours

Pour une matrice de rang $r$, on peut choisir dans l’espace de départ une famille de $r$ vecteurs dont les images forment une base de l’image, puis compléter cette famille par une base du noyau. On complète les images obtenues en une base de l’espace d’arrivée. La matrice devient diagonale, de rang $r$, avec des coefficients égaux à $0$ ou $1$. L’équivalence utilise donc deux changements de base, celui du départ et celui de l’arrivée.

Le spectre compté avec multiplicités détermine à la fois le déterminant et la trace. Pour vérifier qu’une matrice est nulle à partir d’égalités de traces, les unités matricielles permettent d’isoler chacune de ses entrées. En fin de partie, l’adjointe d’un produit renverse l’ordre des facteurs, propriété essentielle pour réécrire une condition d’hermiticité.

### Q11.a

> [!INDICATION]
> Mettre en facteur les deux matrices de changement de base communes à $X$ et $Y$. Sur la diagonale de la matrice restante, utiliser à la fois la somme $J_r+K$ et les deux rangs.

#### Solution

Écrivons $X=PJ_rQ$ et $Y=PKQ$, avec $P,Q$ inversibles. L’égalité $J_r+K=I$ impose que les supports diagonaux couvrent tous les indices. Leurs tailles sont $r$ et $n-r$, donc ils sont disjoints.

Ainsi chaque coefficient diagonal non nul de $J_r$ ou de $K$ vaut $1$. La matrice $\mu J_r+K$ a $\mu$ sur le support de $J_r$.

Elle a $1$ sur celui de $K$. Il vient

$$\boxed{\det(\mu X+Y)=(\det P)(\det Q)\mu^r.}$$

Le coefficient étant non nul, le monôme est de degré $r$, y compris pour $r=0$.

Pour $r=0$, la matrice $X$ est nulle et $Y$ est inversible. Pour $r=n$, la matrice $Y$ est nulle et le déterminant est homogène de degré $n$ par rapport au paramètre.

L’argument par supports disjoints englobe ces deux cas sans modifier les choix de $P$ et $Q$.

### Q11.b

> [!INDICATION]
> Après mise sous forme d’équivalence de $\Psi(X)$, combien de colonnes du déterminant contiennent le paramètre ?

> [!INDICATION]
> Comparer le degré à celui trouvé en Q11.a en exploitant à la fois la linéarité de $\Psi$ et la conservation du déterminant. Tester ensuite le noyau de $\Psi$.

#### Solution

Soit $s=\operatorname{rg}\Psi(X)$. Choisissons $P',Q'$ inversibles tels que $\Psi(X)=P'J_sQ'$. Ici $J_s$ est diagonale, avec ses $s$ premières entrées égales à un et les autres nulles. Après extraction des facteurs inversibles, il reste

$$\det(\mu\Psi(X)+\Psi(Y))=(\det P')(\det Q')\det\bigl(\mu J_s+(P')^{-1}\Psi(Y)(Q')^{-1}\bigr).$$

Seules les $s$ premières colonnes du dernier déterminant dépendent de $\mu$, et elles en dépendent de façon affine. Par multilinéarité, le degré est au plus $s$. D’autre part, la linéarité de $\Psi$ et la conservation du déterminant donnent

$$\det(\mu\Psi(X)+\Psi(Y))=\det(\mu X+Y).$$

Le degré vaut donc $r$, ce qui impose **$r\le s$.** Si $\Psi(X)=0$, alors $s=0$. L’inégalité force $r=0$, donc $X=0$.

Ainsi **$\Psi$ est injectif, donc inversible** en dimension finie.

> [!METHODE]
> Dans le développement multilinéaire en colonnes, tout terme de degré $k$ provient du choix de la partie en $\mu$ dans $k$ colonnes distinctes. Si seules $s$ colonnes possèdent une telle partie, les termes de degré supérieur à $s$ sont impossibles. Des annulations peuvent abaisser ce degré, d’où la borne et l’intérêt du monôme témoin de Q11.a.

### Q11.c

> [!INDICATION]
> Une propriété de conservation survit-elle au passage à l’inverse ? Appliquer la comparaison des rangs à cet inverse. Une fois la partie II utilisée, tester le déterminant à une matrice bien choisie.

#### Solution

L’inverse $\Psi^{-1}$ conserve le déterminant, car $\det\Psi(Z)=\det Z$ pour tout $Z$. Appliquons-lui l’inégalité de Q11.b en $\Psi(X)$. On trouve $\operatorname{rg}\Psi(X)\le\operatorname{rg}X$. L’inégalité directe donne l’autre sens. Ainsi **$\Psi$ conserve le rang.**

Par la partie II, $\Psi$ prend l’une des deux formes suivantes, avec $A,B$ inversibles.

$$\boxed{\Psi(X)=AXB.}$$

$$\boxed{\Psi(X)=AX^{\mathsf T}B.}$$

Dans les deux cas, en évaluant en $I$, on obtient $\det A\det B=1$. Cette condition suffit aussi par multiplicativité du déterminant et invariance sous transposition.

> [!METHODE]
> Une comparaison de rangs valable pour toute application d’une classe peut devenir une égalité si la classe contient aussi l’inverse. Il faut vérifier la bijectivité avant d’utiliser cet argument. Ici, Q11.b la fournit à partir du cas de rang nul.

### Q12.a

> [!INDICATION]
> Factoriser la matrice $\mu I-G\Psi(X)$ par $G$ à gauche. Utiliser ensuite la linéarité de $\Psi$ avant de prendre le déterminant.

> [!INDICATION]
> Comparer le spectre ainsi obtenu à celui de $\Psi(X)$, puis examiner les matrices que peut prendre $\Psi(X)$ lorsque $X$ varie.

#### Solution

La conservation du spectre entraîne celle du déterminant, donc $\Psi$ est bijectif d’après Q11. On a $\det\Psi(I)=1$ et, pour $G=\Psi(I)^{-1}$, on a aussi $\det G=1$. Comme $\mu I-G\Psi(X)=G\Psi(\mu I-X)$, on obtient

$$\boxed{\det(\mu I-G\Psi(X))=\det(\mu I-X).}$$

Ainsi $G\Psi(X)$ et $X$ ont même spectre. Par hypothèse, le spectre de $X$ est aussi celui de $\Psi(X)$. Cette dernière matrice parcourt tout $\mathcal M$ quand $X$ varie.

Par conséquent, pour toute matrice $X$,

$$\boxed{\operatorname{sp}(GX)=\operatorname{sp}X.}$$

> [!PIEGE]
> L’égalité des polynômes caractéristiques porte d’abord sur $G\Psi(X)$ et $X$. Pour remplacer $\Psi(X)$ par une matrice arbitraire dans cette comparaison, il faut réunir deux faits. Le spectre de $\Psi(X)$ est celui de $X$. Comme $\Psi$ est surjectif, ses valeurs décrivent tout l’espace.

### Q12.b

> [!INDICATION]
> Prendre une fonction simple du spectre qui soit linéaire en la matrice. Choisir ensuite $X$ pour isoler une entrée de $G-I$.

#### Solution

L’égalité des spectres donne celle des traces. Ainsi $\operatorname{tr}((G-I)X)=0$ pour tout $X$. En prenant $X=E_{ji}$, on obtient $(G-I)_{ij}=0$ pour tout $i,j$.

**Donc $G=I$ et $\Psi(I)=I$.**

Dans chacune des formes de Q11.c, la condition $\Psi(I)=I$ donne $B=A^{-1}$. Pour $A$ inversible, les possibilités sont

$$\boxed{\Psi(X)=AXA^{-1}.}$$

$$\boxed{\Psi(X)=AX^{\mathsf T}A^{-1}.}$$

Réciproquement, chaque formule conserve le polynôme caractéristique, donc le spectre.

Le placement des indices vient de la multiplication. La matrice $(G-I)E_{ji}$ a pour seule colonne éventuellement non nulle sa colonne $i$. Celle-ci est la colonne $j$ de $G-I$.

Sa trace est donc le coefficient de ligne $i$ et de colonne $j$ de $G-I$.

### Q12.c

> [!INDICATION]
> Vérifier comment la transposition agit sur les hermitiennes. Pour une similitude, écrire que son image d’une hermitienne coïncide avec son adjointe.

> [!INDICATION]
> Regrouper en un seul facteur les matrices provenant de $A$ et de son adjointe. Tester la relation obtenue sur des hermitiennes très simples. Quel effet aurait la multiplication de $A$ par un scalaire non nul sur la similitude ?

#### Solution

La transposition permute les matrices hermitiennes. Dans les deux formes de Q12.b, la condition supplémentaire équivaut donc à l’hermiticité de $AHA^{-1}$ pour tout $H=H^*$. En prenant l’adjointe puis en multipliant à gauche par $A^*$ et à droite par $A$, cette condition s’écrit

$$A^*AH=HA^*A.$$

En choisissant $H=E_{ii}$, on voit que $A^*A$ est diagonale. Puis les choix $H=E_{ij}+E_{ji}$ pour $i\ne j$ forcent l’égalité des coefficients diagonaux. Ainsi $A^*A=cI$.

Pour $v\ne 0$, la quantité $v^*A^*Av$ vaut $\lVert Av\rVert^2$ et est strictement positive. Il s’ensuit que $c>0$. La matrice $U=c^{-1/2}A$ est unitaire et induit la même conjugaison que $A$.

**Les deux formes cherchées, pour $U$ unitaire, sont**

$$\boxed{\Psi(X)=UXU^*.}$$

$$\boxed{\Psi(X)=UX^{\mathsf T}U^*.}$$

La conjugaison unitaire conserve l’hermiticité, et la transposition aussi. Les deux formes conviennent donc.

> [!METHODE]
> Les matrices diagonales $E_{ii}$ et les symétriques $E_{ij}+E_{ji}$ suffisent ici. Commuter avec les premières force les axes à être stables. Commuter avec les secondes identifie les actions sur ces axes. La positivité de $\lVert Av\rVert^2$ permet ensuite de diviser par la racine carrée du scalaire obtenu.

## Bilan

Les matrices de rang $1$ et $2$ suffisent à déterminer les deux formes des endomorphismes qui conservent le rang. Le degré de $\det(\mu X+Y)$ permet ensuite de déduire la conservation du rang de celle du déterminant. La conservation du spectre impose de plus $\Psi(I)=I$. Enfin, préserver les hermitiennes impose que la matrice de conjugaison soit un multiple d’une matrice unitaire.

**Techniques à retravailler**

- En Q3, écrire les deux rangs à l’aide des noyaux, puis identifier les espaces propres correspondants.
- En Q5 à Q9, faire varier les facteurs d’une somme de deux produits colonne-ligne. Refaire le test en partant d’une matrice source de rang $2$ en Q8.b, puis en partant d’une matrice source de rang au plus $1$ en Q9.c.
- En Q11, savoir ramener une matrice à sa forme d’équivalence pour borner le degré d’un déterminant multiaffine en ses colonnes.
- En Q12, savoir isoler un coefficient par une trace et transformer une condition d’hermiticité en une relation de commutation. Les Q11.b et Q12.b se prêtent à une reprise isolée en supposant seulement les résultats des questions précédentes.

# HEC Option générale — Mathématiques I 1988 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c91c78358ca2cb0c1160c8dd136f9b26132658f0#diff-6d9e4307cb501579b9fd5795efd72ece6f1708282bf9530900733a11f846b61d) |

## Présentation du sujet

Un polynôme d’interpolation prend exactement les valeurs prescrites aux nœuds. Que se passe-t-il **entre** les nœuds ou **au-delà du dernier** ? La partie II permet de voir l’écart sur deux courbes ; la partie III l’étudie quand le nombre de nœuds augmente. Le point d’évaluation est $1$ : les nœuds s’en approchent mais aucun ne lui est égal.

- **Partie I, Q1 à Q4 :** construire les polynômes de Lagrange et prouver l’unicité par un argument de degré.
- **Partie II, Q5 à Q9 :** calculer un seul interpolateur, en déduire un second par composition et comparer deux courbes sans calculatrice.
- **Partie III, Q10 à Q25 :** factoriser l’erreur, étudier une intégrale logarithmique puis comparer deux produits. Le passage délicat est celui d’une **somme approchée** à un **produit équivalent** : il faut connaître la précision de l’approximation.

**Organisation du travail.** Les parties I et II peuvent être menées rapidement en gardant les polynômes sous forme factorisée. Réserver du temps pour III.3, où les puissances de la longueur d’une maille sont essentielles. Le calcul de $Q_n(1)$ en III.4(a) est accessible même si l’estimation intégrale n’est pas achevée. Les repères I.1, II.1(a), etc., dans les solutions, sont ceux de l’énoncé.

## Partie I — Interpolation d’une fonction par un polynôme

**Rappel de cours.** Un polynôme non nul de degré $d$ a au plus $d$ racines distinctes. Ici, ce résultat permet de transformer une égalité en un nombre fini de points en une identité polynomiale.

### Q1
> [!INDICATION]
> Distinguer la variable $x$ de l’indice fixé $j$. Quels facteurs dépendent de $x$ ? Que devient chaque quotient lorsqu’on remplace $x$ par $x_j$ ?

#### Solution
**I.1.** Fixons $j$. Le polynôme s’écrit
$$L_j(x)=\frac{\displaystyle\prod_{k\ne j}(x-x_k)}{\displaystyle\prod_{k\ne j}(x_j-x_k)},$$
où les produits portent sur les indices de $1$ à $n$ autres que $j$. Le dénominateur est une constante non nulle. Au numérateur, les $n-1$ facteurs sont de degré un et deux facteurs différents ont des racines différentes. Ainsi **le degré est $n-1$ ; les racines sont les $x_k$ pour $k\ne j$, chacune de multiplicité un**.

En $x_j$, numérateur et dénominateur coïncident. On retiendra la propriété complète :
$$L_j(x_k)=\begin{cases}
1 & \text{si }k=j,\\
0 & \text{si }k\ne j.
\end{cases}$$

Cela vaut aussi pour $n=1$ : le produit vide est le polynôme constant $1$.

### Q2
> [!INDICATION]
> Dans la somme définissant $Q$, fixer d’abord le nœud d’évaluation. Examiner les termes un par un à l’aide de I.1.

#### Solution
**I.2(a).** Au point $x_k$, le terme d’indice $j$ vaut $P(x_j)L_j(x_k)$. Pour $j\ne k$, le second facteur est nul ; pour $j=k$, il vaut $1$. Il reste donc
$$\boxed{Q(x_k)=P(x_k)}$$

À ce stade, on n’a pas utilisé l’hypothèse sur le degré de $P$ : il s’agit seulement d’une égalité de valeurs aux nœuds.

### Q3
> [!INDICATION]
> Passer de la question « ces deux polynômes sont-ils égaux ? » à la question « combien de racines leur différence peut-elle avoir ? ».

#### Solution
**I.2(b).** Puisque $Q$ est une combinaison linéaire des $L_j$, il est de degré strictement inférieur à $n$, tout comme $P$. Si $P-Q$ était non nul, son degré serait au plus $n-1$. Or I.2(a) lui donne déjà $n$ racines distinctes. La contradiction prouve l’identité
$$\boxed{P(x)=\sum_{j=1}^n P(x_j)L_j(x)\quad\text{pour tout }x\in\mathbb R}$$

> [!METHODE]
> En prenant pour $P$ le polynôme constant $1$, on obtient $\sum_{j=1}^n L_j=1$. C’est un moyen de contrôler un calcul explicite de polynômes de Lagrange.

### Q4
> [!INDICATION]
> Pour l’existence, choisir les coefficients d’une combinaison des $L_j$ à partir des valeurs imposées. Pour l’unicité, comparer deux candidats plutôt que de résoudre un système.

#### Solution
**I.3.** La propriété de I.1 permet de fixer la valeur en $x_j$ sans modifier celles aux autres nœuds : il suffit d’utiliser un multiple de $L_j$. Posons donc
$$\boxed{P_f(x)=\sum_{j=1}^n f(x_j)L_j(x)}$$

Le degré est au plus $n-1$, et le calcul de I.2(a) donne $P_f(x_k)=f(x_k)$ pour chaque $k$. C’est l’existence.

Si $R$ est un autre interpolateur de degré strictement inférieur à $n$, le polynôme $R-P_f$ s’annule aux $n$ nœuds. Par I.2(b), ou directement par le nombre de racines, cette différence est nulle. C’est l’unicité.

> [!PIEGE]
> La continuité de $f$ n’intervient pas dans cette construction : seules ses valeurs aux nœuds sont utilisées. En revanche, la borne sur le degré est indispensable à l’unicité : ajouter à $P_f$ un multiple de $\prod_{k=1}^n(x-x_k)$ ne change aucune de ces valeurs.

## Partie II — Exemples

Les nœuds du premier exemple sont des carrés. Conserver cette information pour le second exemple évite de calculer six nouveaux polynômes de Lagrange.

### Q5
> [!INDICATION]
> Former le numérateur avec les deux nœuds autres que celui d’indice $j$. Le dénominateur est la valeur de ce numérateur au nœud restant.

#### Solution
**II.1(a).** Pour $L_1$, on part de $(x-9)(x-25)$. Sa valeur en $1$ est $(-8)(-24)=192$. Pour $L_2$, la valeur de normalisation est $(9-1)(9-25)=-128$ ; pour $L_3$, elle est $(25-1)(25-9)=384$. On obtient
$$\begin{aligned}
L_1(x)&=\frac{(x-9)(x-25)}{192},\\
L_2(x)&=-\frac{(x-1)(x-25)}{128},\\
L_3(x)&=\frac{(x-1)(x-9)}{384}.
\end{aligned}$$

La forme factorisée fait apparaître les deux racines de chaque polynôme et permet de vérifier immédiatement la normalisation.

### Q6
> [!INDICATION]
> Calculer les ordonnées correspondant aux trois nœuds avant de développer quoi que ce soit. Réduire ensuite la somme de Lagrange à un dénominateur commun.

#### Solution
**II.1(b).** Pour $f(x)=64/(x+7)$, les dénominateurs aux nœuds sont $8,16,32$. Les valeurs à interpoler sont donc $8,4,2$, respectivement. D’après I.3,
$$P_f=8L_1+4L_2+2L_3.$$

Avec les expressions de II.1(a), le calcul se fait sans fractions intermédiaires en multipliant par $192$ :
$$\begin{aligned}
192P_f(x)&=8(x-9)(x-25)-6(x-1)(x-25)+(x-1)(x-9)\\
&=8(x^2-34x+225)-6(x^2-26x+25)+(x^2-10x+9)\\
&=3x^2-126x+1659.
\end{aligned}$$

Après division par $3$,
$$\boxed{64P_f(x)=x^2-42x+553}$$

Les coefficients sont entiers comme annoncé. Par exemple, en $9$, le membre de droite vaut $256$, ce qui rend bien $P_f(9)=4$.

### Q7
> [!INDICATION]
> Que deviennent les six abscisses du second exemple lorsqu’on les élève au carré ? Une fois un candidat trouvé, vérifier la condition de degré avant d’invoquer l’unicité.

#### Solution
**II.2(a).** Pour $x\in[-6,6]$, on a $x^2\in[0,36]$ et $g(x)=f(x^2)$. Aux nœuds $-5,-3,-1,1,3,5$, les carrés sont précisément des nœuds du premier exemple. Il en résulte qu’aux six points imposés, $P_f(x^2)$ vaut $f(x^2)$, donc $g(x)$.

La composition avec le carré donne un polynôme de degré $4$, strictement inférieur à $6$. L’unicité de I.3 s’applique et donne
$$\boxed{P_g(x)=P_f(x^2)=\frac{x^4-42x^2+553}{64}}$$

> [!METHODE]
> Pour identifier un interpolateur sans le calculer dans la base de Lagrange, deux vérifications suffisent : les valeurs aux nœuds **et** le degré.

### Q8
> [!INDICATION]
> Exploiter la parité ou factoriser la dérivée. Pour calculer les valeurs aux extrema, on peut aussi compléter le carré dans l’expression en $x^2$.

#### Solution
**II.2(b).** La factorisation de la dérivée donne
$$P_g'(x)=\frac{x(x^2-21)}{16}.$$

Pour $x>0$, cette dérivée est négative avant $\sqrt{21}$ et positive après. La fonction étant paire, on en déduit les variations sur l’autre moitié de l’intervalle. Pour lire les valeurs minimales, écrivons
$$P_g(x)=\frac{(x^2-21)^2+112}{64}.$$

| De $x=$ | À $x=$ | Signe de $P_g'$ à l’intérieur | Variation |
|---:|---:|:---:|---|
| $-6$ | $-\sqrt{21}$ | $-$ | $337/64\ \searrow\ 7/4$ |
| $-\sqrt{21}$ | $0$ | $+$ | $7/4\ \nearrow\ 553/64$ |
| $0$ | $\sqrt{21}$ | $-$ | $553/64\ \searrow\ 7/4$ |
| $\sqrt{21}$ | $6$ | $+$ | $7/4\ \nearrow\ 337/64$ |

Les deux minima ont la même ordonnée $7/4$. Sur l’intervalle demandé, le maximum est atteint en $0$.

### Q9
> [!INDICATION]
> Construire d’abord la moitié droite : points d’interpolation, extrémités, tangentes horizontales. Reste à savoir dans quel ordre vertical placer les deux arcs entre deux nœuds.

> [!INDICATION]
> Pour comparer les ordonnées, poser $t=x^2$ et réduire la différence au même dénominateur. Les trois valeurs interpolées fournissent déjà des racines du numérateur en $t$.

#### Solution
**II.2(c).** Choisissons la même unité en abscisse et en ordonnée. Les deux fonctions sont paires. Sur la partie droite, la courbe de $g$ part avec une tangente horizontale, puis descend strictement jusqu’en $6$, car
$$g'(x)=-\frac{128x}{(x^2+7)^2}.$$

Voici les points de construction, dans l’ordre où on les rencontre de gauche à droite sur cette partie :

| $x$ | $g(x)$ | $P_g(x)$ | Particularité |
|---:|---:|---:|---|
| $0$ | $64/7$ | $553/64$ | Tangentes horizontales |
| $1$ | $8$ | $8$ | Point commun |
| $3$ | $4$ | $4$ | Point commun |
| $\sqrt{21}$ | $16/7$ | $7/4$ | Minimum de $P_g$ |
| $5$ | $2$ | $2$ | Point commun |
| $6$ | $64/43$ | $337/64$ | Extrémités droites |

Pour relier ces points, déterminons le signe de $P_g-g$. Avec $t=x^2$, le numérateur de la différence sur le dénominateur $64(t+7)$ est
$$(t+7)(t^2-42t+553)-4096.$$
Ce polynôme unitaire de degré trois s’annule en $1,9,25$ par interpolation ; on connaît donc sa factorisation complète. Ainsi
$$P_g(x)-g(x)=\frac{(x^2-1)(x^2-9)(x^2-25)}{64(x^2+7)}.$$

La branche de $P_g$ part **sous** celle de $g$, passe **au-dessus** en traversant le point $(1,8)$, puis **au-dessous** après $(3,4)$. Elle atteint son minimum, remonte, recoupe $g$ en $(5,2)$ et termine **au-dessus**. Réfléchir les deux branches par rapport à l’axe des ordonnées achève la construction sur $[-6,6]$.

> [!PIEGE]
> Relier les points communs ne suffit pas : $g$ continue de décroître entre $5$ et $6$, alors que l’interpolateur croît déjà. La position relative empêche de dessiner à tort deux arcs tangents ou confondus.

## Partie III — Étude d’une suite de polynômes d’interpolation

On note $\alpha>0$ le paramètre de $f(x)=1/(x+\alpha^2)$. Pour chaque $n$, posons $m_k=(2k-1)/(2n)$ ; les nœuds sont $x_k=m_k^2$. Le polynôme $P_n$ est celui associé à ces $n$ nœuds. L’idée de cette partie est de calculer l’erreur **sans développer $P_n$**.

**1. Calcul de $f(x)-P_n(x)$**

### Q10
> [!INDICATION]
> Traiter séparément la borne sur le degré et la valeur en un nœud. Pour la seconde, utiliser la définition de l’interpolation et non la somme de Lagrange.

#### Solution
**III.1(a).** Le polynôme $P_n$ est de degré au plus $n-1$, donc $(x+\alpha^2)P_n(x)$ a pour degré au plus $n$. Il en est de même de $A(x)=1-(x+\alpha^2)P_n(x)$. Pour chaque $k$, le remplacement de $P_n(x_k)$ par $f(x_k)$ donne
$$A(x_k)=1-(x_k+\alpha^2)\frac{1}{x_k+\alpha^2}=0.$$

Ainsi **les $n$ nœuds sont racines de $A$**. Le choix de $A$ a éliminé le dénominateur de la fonction rationnelle sans perdre les zéros de l’erreur.

### Q11
> [!INDICATION]
> Traduire chaque racine en un facteur polynomial. Pourquoi peut-on multiplier tous ces facteurs, et quel degré reste-t-il pour le quotient ?

#### Solution
**III.1(b).** Les $m_k$ sont strictement croissants et positifs, donc leurs carrés $x_k$ sont distincts. Le théorème de factorisation par les racines assure que le produit
$$Q_n(x)=\prod_{k=1}^n(x-x_k)$$
divise $A$. Comme $Q_n$ a pour degré $n$, le quotient ne peut pas avoir un degré strictement positif. Il existe donc un réel $c_n$ tel que
$$\boxed{A(x)=c_nQ_n(x)\quad\text{pour tout }x\in\mathbb R}$$

### Q12
> [!INDICATION]
> Chercher une valeur de $x$ pour laquelle on connaît $A(x)$ sans connaître $P_n(x)$. Employer cette valeur dans l’identité **polynomiale**, puis seulement revenir à la fraction rationnelle.

#### Solution
**III.1(c).** Prenons $x=-\alpha^2$ : le facteur $x+\alpha^2$, qui multiplie $P_n(x)$ dans $A(x)$, s’annule alors et $A(-\alpha^2)=1$. Pour calculer le produit de l’autre membre, on sort un signe moins de chacun de ses $n$ facteurs :
$$Q_n(-\alpha^2)=(-1)^n\prod_{k=1}^n(\alpha^2+x_k).$$

Aucun de ces facteurs n’est nul. On en déduit
$$c_n=\frac{(-1)^n}{\displaystyle\prod_{k=1}^n(\alpha^2+x_k)}.$$

Sur le domaine de $f$, le quotient $A(x)/(x+\alpha^2)$ est précisément $f(x)-P_n(x)$. Ainsi
$$\boxed{f(x)-P_n(x)=\frac{(-1)^nQ_n(x)}{(x+\alpha^2)\displaystyle\prod_{k=1}^n(\alpha^2+x_k)}}$$

> [!PIEGE]
> On n’a pas évalué $f$ en $-\alpha^2$. L’identité entre polynômes y a un sens, mais l’identité obtenue après division n’en a pas. Cette dernière vaut sur $[0,1]$, et sur $\mathbb R\setminus\{-\alpha^2\}$ si l’on prolonge $f$ par sa formule rationnelle.

**2. Étude d’une fonction auxiliaire**

### Q13
> [!INDICATION]
> Dans l’intégration par parties, dériver le logarithme par rapport à $u$. Dans l’intégrale restante, écrire le numérateur $u^2$ comme la différence de $x^2+u^2$ et d’une constante en $u$.

#### Solution
**III.2(a).** Fixons $x>0$. La fonction $u\mapsto\ln(x^2+u^2)$ est de classe $C^1$ sur $[0,1]$. Une primitive de $1$ étant $u$, l’intégration par parties donne
$$h(x)=\big[u\ln(x^2+u^2)\big]_0^1-\int_0^1\frac{2u^2}{x^2+u^2}\,du.$$

Le terme de bord inférieur est nul. Dans l’intégrale, utilisons
$$\frac{u^2}{x^2+u^2}=1-\frac{x^2}{x^2+u^2}.$$

Il reste donc à ajouter à $\ln(1+x^2)-2$ le terme $2x^2\int_0^1 du/(x^2+u^2)$. Par le changement de variable $v=u/x$, l’intégrale vaut $x^{-1}\arctan(1/x)$. Finalement,
$$\boxed{h(x)=\ln(1+x^2)-2+2x\arctan(1/x)}$$

### Q14
> [!INDICATION]
> Dériver le produit contenant l’arctangente avant de simplifier. Pour exprimer le résultat avec l’argument $x$, utiliser la relation entre les arctangentes de deux réels positifs inverses.

#### Solution
**III.2(b).** La dérivée de $x\mapsto\arctan(1/x)$ est $-1/(1+x^2)$. En dérivant la formule obtenue à la question précédente, on a donc
$$\begin{aligned}
h'(x)&=\frac{2x}{1+x^2}+2\arctan(1/x)-\frac{2x}{1+x^2}\\
&=2\arctan(1/x).
\end{aligned}$$

Pour $x>0$, les angles $\arctan x$ et $\arctan(1/x)$ sont complémentaires. D’où la forme demandée :
$$\boxed{h'(x)=\pi-2\arctan x}$$

### Q15
> [!INDICATION]
> Pour les variations, choisir la forme de la dérivée dont le signe se lit immédiatement. Pour le prolongement, récrire $h$ elle-même sans faire intervenir $1/x$.

#### Solution
**III.2(c).** Sous la forme $2\arctan(1/x)$, la dérivée est strictement positive pour tout $x>0$. Ainsi $h$ est **strictement croissante**. En outre, puisque $x^2+u^2\ge x^2$, son intégrale est minorée par $2\ln x$, qui tend vers $+\infty$ en $+\infty$.

Pour $x>0$, remplaçons $\arctan(1/x)$ par $\pi/2-\arctan x$ dans la formule de $h$ :
$$h(x)=\ln(1+x^2)-2+\pi x-2x\arctan x.$$

Le membre de droite est défini et de classe $C^1$ même en $0$. Sa restriction à $[0,+\infty[$ est donc le prolongement cherché. Sa valeur et sa dérivée à droite en $0$ sont
$$\boxed{h(0)=-2,\qquad h'(0)=\pi}$$

> [!METHODE]
> Une formule sans singularité prolongeant la fonction règle en une fois la continuité et la dérivabilité au bord. Le seul calcul de la limite de $h$ n’aurait réglé que la continuité.

### Q16
> [!INDICATION]
> Comparer le niveau demandé aux ordonnées des deux extrémités de $[0,1]$. Pour $h(1)$, regarder le signe de l’intégrande plutôt que d’estimer une arctangente.

#### Solution
**III.2(d).** Notons $\ell=2\ln 2-2$. Puisque $\ln 2=\int_1^2 du/u$, on a $0<\ln 2<1$. Ainsi $\ell$ est strictement compris entre $-2$ et $0$.

D’un côté, $h(0)=-2$. De l’autre, $h(1)$ est l’intégrale de $\ln(1+u^2)$ sur $[0,1]$ : l’intégrande est continu, positif ou nul, et strictement positif sur $]0,1]$. Donc $h(1)>0$. Le niveau $\ell$ est strictement entre $h(0)$ et $h(1)$.

Le théorème des valeurs intermédiaires donne l’existence et la stricte croissance donne l’unicité :
$$\boxed{\text{Il existe un unique }\alpha_0\in]0,1[\text{ tel que }h(\alpha_0)=2\ln 2-2.}$$

### Q17
> [!INDICATION]
> Compléter le tableau des variations par la concavité et la tangente à l’extrémité gauche.

> [!INDICATION]
> Pour préciser la forme de la branche infinie, extraire $\ln(x^2)$ du logarithme dans l’intégrale. Comparer le reste à l’aide de $\ln(1+s)\le s$ pour $s\ge0$.

#### Solution
**III.2(e).** La dérivée seconde vaut $-2/(1+x^2)$ : la pente diminue strictement, de $\pi$ à $0$, et la courbe est concave. Pour construire la courbe du prolongement, placer les repères suivants :

| Abscisse | Ordonnée | Pente de la tangente |
|---:|---:|---:|
| $0$ | $-2$ | $\pi$ |
| $\alpha_0$ | $2\ln 2-2$ | $\pi-2\arctan\alpha_0$ |
| $1$ | $\ln 2-2+\pi/2$ | $\pi/2$ |

Tracer en $(0,-2)$ la tangente $y=-2+\pi x$. La courbe part sous cette tangente, monte jusqu’au niveau $\ell$ en $\alpha_0$, puis traverse une seule fois l’axe des abscisses entre $\alpha_0$ et $1$.

À grande abscisse, on peut guider le tracé par une courbe connue. En effet,
$$h(x)-2\ln x=\int_0^1\ln\!\left(1+\frac{u^2}{x^2}\right)du.$$
L’intégrande est positif pour $u>0$ et majoré par $u^2/x^2$. En intégrant,
$$0<h(x)-2\ln x\le\frac{1}{3x^2}.$$

La courbe monte donc indéfiniment **en s’approchant par-dessus de $y=2\ln x$**. La pente tend vers zéro sans qu’il y ait d’asymptote horizontale.

**3. Détermination d’un équivalent de $c_n$**

Le logarithme transforme le produit intervenant dans $c_n$ en une somme. Les trois questions sur $G$ établissent la précision d’une approximation par la valeur de la fonction au milieu d’un intervalle.

### Q18
> [!INDICATION]
> Identifier les deux rôles de $t$ : c’est la longueur de l’intervalle d’intégration, mais il déplace aussi le point où $F$ est évaluée dans le second terme.

#### Solution
**III.3(a), i.** L’énoncé imprime $a+1$ comme borne supérieure ; c’est une coquille, car avec cette borne $F$ sortirait de $[0,1]$ dès que $a>0$, et $G(0)$ ne vaudrait pas $0$ en général, alors que III.3(a)iii en a besoin. Pour $0\le t\le1-a$, la définition cohérente avec l’intervalle de longueur $t$ est
$$G(t)=\int_a^{a+t}F(u)\,du-tF(a+t/2).$$

La dérivée de l’intégrale par rapport à sa borne mobile est $F(a+t)$. Dans le produit qui suit, le facteur $t$ contribue un terme $F(a+t/2)$ ; la dérivée de l’argument de $F$ contribue un facteur $1/2$. En tenant compte du signe moins,
$$\boxed{G'(t)=F(a+t)-F(a+t/2)-\frac t2 F'(a+t/2)}$$

### Q19
> [!INDICATION]
> Reconnaître dans $G'(x)$ l’erreur commise en remplaçant $F$ par son approximation affine. Quelle est la distance entre le point de développement et le point d’évaluation ?

> [!INDICATION]
> Dans le reste intégral, majorer seulement la dérivée seconde ; intégrer exactement le facteur qui la multiplie.

#### Solution
**III.3(a), ii.** Posons $m=a+x/2$ et $b=a+x$. Les points $m,b$ appartiennent à $[0,1]$, et la distance $b-m$ vaut $x/2$. La formule de Taylor avec reste intégral à l’ordre un s’écrit
$$F(b)=F(m)+(b-m)F'(m)+\int_m^b(b-u)F''(u)\,du.$$

En reportant dans la formule de $G'(x)$, les deux premiers termes disparaissent. Comme $F''$ est continue, $M=\sup_{u\in[0,1]}|F''(u)|$ est fini. Le noyau $b-u$ étant positif ou nul sur l’intervalle d’intégration,
$$\begin{aligned}
|G'(x)|&\le M\int_m^b(b-u)\,du\\
&=\frac{M}{2}(b-m)^2.
\end{aligned}$$

En substituant la demi-longueur $x/2$, on trouve
$$\boxed{|G'(x)|\le \frac{Mx^2}{8}}$$

> [!PIEGE]
> Le développement est centré en $a+x/2$, pas en $a$. C’est la demi-longueur qui est élevée au carré ; utiliser la longueur entière ne donne pas la constante demandée.

### Q20
> [!INDICATION]
> Que vaut l’erreur pour un intervalle de longueur nulle ? Reconstituer l’erreur sur un intervalle de longueur $x$ à partir de sa dérivée.

#### Solution
**III.3(a), iii.** L’intégrale et le terme de milieu s’annulent tous deux pour $t=0$. Ainsi $G(0)=0$ et $G(x)=\int_0^xG'(t)\,dt$. Il vient
$$\begin{aligned}
|G(x)|&\le\int_0^x|G'(t)|\,dt\\
&\le\int_0^x\frac{Mt^2}{8}\,dt.
\end{aligned}$$

On a donc la majoration locale
$$\boxed{\left|\int_a^{a+x}F(u)\,du-xF(a+x/2)\right|\le\frac{Mx^3}{24}}$$

L’erreur porte ici sur une **intégrale**. Pour une **valeur moyenne**, on divisera par la longueur de l’intervalle.

### Q21
> [!INDICATION]
> Identifier le milieu de la maille $[(k-1)/n,k/n]$. Prendre garde à la différence entre ce milieu et le nœud d’interpolation.

> [!INDICATION]
> Calculer $F''$ puis chercher un majorant valable pour tout $u\in[0,1]$. Il n’est pas nécessaire qu’il soit optimal.

#### Solution
**III.3(b).** Pour $F(u)=\ln(\alpha^2+u^2)$, les dérivées successives sont
$$\begin{aligned}
F'(u)&=\frac{2u}{\alpha^2+u^2},\\
F''(u)&=\frac{2(\alpha^2-u^2)}{(\alpha^2+u^2)^2}.
\end{aligned}$$

Au numérateur, $|\alpha^2-u^2|\le\alpha^2+1$ sur $[0,1]$. Au dénominateur, $(\alpha^2+u^2)^2\ge\alpha^4>0$. On peut donc employer la borne $M\le 2(1+\alpha^2)/\alpha^4$.

Appliquons III.3(a), iii, avec $a=(k-1)/n$ et $x=1/n$. Le milieu de la maille est $m_k$, **non** $x_k$ ; mais son carré est $x_k$, si bien que $F(m_k)=\ln(\alpha^2+x_k)$. Avant normalisation, la borne d’erreur est $M/(24n^3)$. En multipliant par $n$ pour passer à la valeur moyenne sur la maille, on obtient
$$\boxed{\left|\ln(\alpha^2+x_k)-n\int_{(k-1)/n}^{k/n}\ln(\alpha^2+u^2)\,du\right|\le\frac{1+\alpha^2}{12\alpha^4 n^2}}$$

### Q22
> [!INDICATION]
> Transformer le produit en somme et additionner les erreurs, pas seulement les valeurs approchées. Quel contrôle sur une différence de logarithmes permet de conclure que le quotient des produits tend vers $1$ ?

#### Solution
**III.3(c).** Tous les facteurs de $a_n$ sont positifs. On peut donc écrire
$$\ln a_n=\sum_{k=1}^n\ln(\alpha^2+x_k).$$

En sommant les intégrales de III.3(b), on reconstitue $n$ fois l’intégrale sur $[0,1]$, soit $nh(\alpha)$. L’inégalité triangulaire donne, pour la somme des $n$ erreurs,
$$|\ln a_n-nh(\alpha)|\le n\,\frac{1+\alpha^2}{12\alpha^4 n^2}.$$

Pour $\alpha>0$ fixé, le membre de droite tend vers zéro. C’est la différence des logarithmes, et non seulement leur différence divisée par $n$, qui tend vers zéro. Ainsi
$$\frac{a_n}{e^{nh(\alpha)}}=\exp\!\big(\ln a_n-nh(\alpha)\big)\longrightarrow1.$$

On a démontré
$$\boxed{a_n\sim e^{nh(\alpha)}}$$

Si l’on souhaite une expression sans intégrale, la base $e^{h(\alpha)}$ vaut $(1+\alpha^2)\exp(-2+2\alpha\arctan(1/\alpha))$. Enfin, puisque $c_n=(-1)^n/a_n$,
$$\boxed{c_n\sim(-1)^n e^{-nh(\alpha)}}$$

> [!METHODE]
> Une somme de Riemann ordinaire aurait fourni $(\ln a_n)/n\to h(\alpha)$. Ce serait insuffisant : un terme constant ajouté à $\ln a_n$ est invisible après division par $n$, mais donne un facteur multiplicatif constant après exponentiation. L’estimation au point milieu élimine précisément cette incertitude.

**4. Étude en $x=1$**

### Q23
> [!INDICATION]
> Factoriser chaque $1-x_k$ comme une différence de deux carrés. Écrire les premiers et derniers entiers de chacune des deux listes de facteurs ainsi obtenues.

#### Solution
**III.4(a).** Puisque $x_k=((2k-1)/(2n))^2$, la factorisation donne
$$1-x_k=\frac{(2n-2k+1)(2n+2k-1)}{(2n)^2}.$$

Quand $k$ va de $1$ à $n$, le premier facteur du numérateur parcourt les impairs de $2n-1$ à $1$ en décroissant ; le second parcourt les impairs de $2n+1$ à $4n-1$ en croissant. Le produit total contient donc **tous** les impairs de $1$ à $4n-1$, sans répétition.

Dans $(4n)!$, le produit des facteurs pairs vaut $2^{2n}(2n)!$. Le produit des impairs vaut par conséquent $(4n)!/[2^{2n}(2n)!]$. Il reste à diviser par le produit des $n$ dénominateurs, soit $(2n)^{2n}$ :
$$\boxed{Q_n(1)=\frac{(4n)!}{2^{4n}n^{2n}(2n)!}}$$

Pour $n=1$, on retrouve $3/4$, qui est bien $1-(1/2)^2$.

### Q24
> [!INDICATION]
> Appliquer Stirling séparément en $4n$ et en $2n$. Simplifier séparément les racines carrées, les puissances de $n$ et les puissances des constantes.

#### Solution
**III.4(b).** La formule admise donne
$$\begin{aligned}
(4n)!&\sim\sqrt{8\pi n}\,(4n/e)^{4n},\\
(2n)!&\sim\sqrt{4\pi n}\,(2n/e)^{2n}.
\end{aligned}$$

Le quotient des racines carrées vaut $\sqrt{2}$. Les puissances de $n$ s’annulent : il y en a $4n$ au numérateur et $2n+2n$ au dénominateur. Le facteur provenant de $e$ est $e^{-2n}$. Enfin, pour les puissances de $2$, le facteur restant est
$$\frac{4^{4n}}{2^{4n}2^{2n}}=4^n.$$

Ainsi
$$\boxed{Q_n(1)\sim\sqrt{2}\left(\frac{4}{e^2}\right)^n}$$

> [!PIEGE]
> Supprimer les racines carrées de Stirling sous prétexte qu’on compare des puissances donnerait le bon taux exponentiel, mais pas un équivalent. Le facteur $\sqrt{2}$ subsiste lorsque les exponentielles se compensent.

### Q25
> [!INDICATION]
> Reprendre l’erreur exacte de III.1(c) au point $1$, puis comparer les bases exponentielles du numérateur et du dénominateur. Quel rôle joue le niveau défini en III.2(d) ?

> [!INDICATION]
> Traiter séparément le cas où les deux bases sont égales. Revenir alors à l’équivalent complet, y compris son facteur constant.

#### Solution
**III.4(c).** Tous les nœuds sont inférieurs à $1$, donc $Q_n(1)>0$. Puisque $a_n>0$, la formule exacte
$$f(1)-P_n(1)=\frac{(-1)^nQ_n(1)}{(1+\alpha^2)a_n}$$
donne aussi le signe de l’erreur. Pour la convergence vers $f(1)$, il suffit d’abord d’examiner son module. En posant $\ell=2\ln 2-2$, l’équivalent de $Q_n(1)$ s’écrit $\sqrt{2}\,e^{n\ell}$. Celui de $a_n$ donne alors
$$|f(1)-P_n(1)|\sim\frac{\sqrt{2}}{1+\alpha^2}\,e^{n[\ell-h(\alpha)]}.$$

Or $h$ est strictement croissante et $h(\alpha_0)=\ell$. Les trois cas sont donc les suivants :

| Paramètre | Signe de $\ell-h(\alpha)$ | Comportement du module de l’erreur |
|---|:---:|---|
| $0<\alpha<\alpha_0$ | $+$ | Tend vers $+\infty$ |
| $\alpha=\alpha_0$ | $0$ | Tend vers $\sqrt{2}/(1+\alpha_0^2)$ |
| $\alpha>\alpha_0$ | $-$ | Tend vers $0$ |

En particulier, au seuil, l’alternance du signe ne fait pas disparaître l’erreur. Les termes pairs de $P_n(1)$ tendent vers $(1-\sqrt{2})/(1+\alpha_0^2)$, tandis que les termes impairs tendent vers $(1+\sqrt{2})/(1+\alpha_0^2)$.

La réponse est donc l’intervalle **ouvert** au seuil :
$$\boxed{P_n(1)\longrightarrow f(1)\quad\Longleftrightarrow\quad\alpha\in]\alpha_0,+\infty[}$$

## Bilan

Trois méthodes se réutilisent indépendamment. Pour **identifier un interpolateur**, vérifier ses valeurs aux nœuds et borner son degré. Pour **calculer une erreur rationnelle**, éliminer le dénominateur : les nœuds donnent les racines du polynôme obtenu, et une évaluation bien choisie en fixe la constante. Pour **estimer un produit**, sommer les logarithmes en contrôlant l’erreur absolue de la somme avant d’exponentier.

Ici, la précision du point milieu et la constante de Stirling règlent le cas où les taux exponentiels sont égaux. La conclusion concerne précisément **la valeur en $1$** : l’accord exact aux nœuds ne garantit pas la convergence en ce point, et l’étude ne conclut pas à une convergence uniforme sur $[0,1]$.

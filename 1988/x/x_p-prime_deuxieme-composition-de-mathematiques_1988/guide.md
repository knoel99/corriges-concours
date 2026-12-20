# X P prime — Deuxième composition de mathématiques 1988 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3e98e080c3bc7dea308555d49434d1acfef7c9e0#diff-4509ca06a48982de9b87f53cd070d8d5b1c3935597dbb6e652d3b65f067313d6) |

## Présentation du sujet

Ce problème de quatre heures cherche à prévoir le nombre de zéros d'une fonction à partir des signes de ses coefficients. Le compte tient compte de l'ordre de chaque zéro et peut valoir $+\infty$.

- La partie I établit les outils locaux et globaux de comptage. Elle mobilise les formules de Taylor, le théorème de Rolle, les séries entières et les changements de variable.
- La partie II prouve une règle de signes pour les sommes finies d'exponentielles. Elle en déduit la règle de Descartes pour les polynômes, traite un exemple où la borne est atteinte, puis étend la majoration à des séries.
- La partie III traduit le contrôle des zéros en une condition sur des déterminants de fonctions et de leurs dérivées. Le passage des cofacteurs au signe de tous les sous-déterminants, puis la récurrence par division et dérivation, demandent le plus de recul.

I.1, I.2 et II.2 donnent des points d'appui rapides. Travaillez tôt la transformation de II.1.b, qui ressert en II.4.d. En partie III, on peut traiter III.1 et III.2.a avec les outils de la partie I, même si la preuve d'équivalence prend plus de temps.

Les questions Q1 à Q31 suivent l'ordre du sujet. Chaque solution commence par le repère imprimé. Le symbole $Z_I(f)$ précise l'intervalle de comptage quand plusieurs intervalles interviennent.

## Partie I

On part du comportement près d'un zéro, puis on additionne les contributions sur un intervalle.

**Rappels de cours.** Pour une fonction de classe $C^n$, les coefficients du développement de Taylor-Young en $x_0$ sont les dérivées successives en $x_0$ divisées par les factorielles. Le reste intégral s'obtient en intégrant sur le segment qui joint $x_0$ au point d'évaluation. Une dérivation sous une intégrale sur un segment est justifiée à chaque ordre si la dérivée partielle correspondante est continue sur le produit du segment et du domaine local de la variable.

Sur un segment, Rolle place un zéro de la dérivée dans l'intervalle ouvert entre deux points de même valeur. Pour travailler sur un intervalle ouvert ou non borné, on peut l'appliquer sur des segments choisis à l'intérieur de l'intervalle. Une seule borne valable sur tous ces segments suffit à exclure une infinité de zéros.

### Q1

> [!INDICATION]
> Développer $f$ à l'ordre $n$ près de $x_0$ et étudier le quotient par la puissance recherchée.

> [!INDICATION]
> Pour le sens réciproque, comparer la taille de la factorisation proposée aux termes possibles du développement à l'ordre précédent.

#### Solution

**I.1.a.** Si les dérivées d'ordre inférieur à $n$ s'annulent en $x_0$, Taylor-Young donne

$$
f(x)=\frac{f^{(n)}(x_0)}{n!}(x-x_0)^n+o((x-x_0)^n)
$$

Le quotient $f(x)/(x-x_0)^n$ se prolonge donc continûment à $J$ en posant $g_n(x_0)=f^{(n)}(x_0)/n!$.

Réciproquement, si $f(x)=(x-x_0)^n g_n(x)$ avec $g_n$ continue, alors $f(x)=o((x-x_0)^{n-1})$. L'unicité du développement limité à l'ordre $n-1$ impose la nullité des dérivées correspondantes.

Dans les deux sens, **l'ordre vaut exactement $n$ si et seulement si $g_n(x_0)\ne0$**.

### Q2

> [!INDICATION]
> Utiliser la continuité du facteur obtenu en I.1.a. Pour le contre-exemple, chercher une fonction qui se raccorde à la fonction nulle sur un côté de $x_0$.

#### Solution

**I.1.b.** Si l'ordre est fini, la continuité de $g_n$ et sa valeur non nulle en $x_0$ donnent un voisinage où $g_n$ ne s'annule pas.

**Le zéro est isolé.** Pour le contre-exemple, on prend $f(x)=0$ pour $x\le x_0$ et $f(x)=\exp(-1/(x-x_0)^2)$ pour $x>x_0$. À droite, chaque dérivée est un polynôme en $1/(x-x_0)$ multiplié par l'exponentielle et tend vers zéro. Les prolongements successifs des dérivées à gauche par zéro sont donc dérivables au raccord, par le théorème de la limite de la dérivée.

**Le zéro $x_0$ est d'ordre infini et n'est pas isolé.**

> [!PIEGE]
> La platitude signifie l'annulation de toutes les dérivées en un point. Pour en déduire qu'un zéro plat peut être non isolé, il suffit de construire un exemple qui cumule les deux propriétés. Une fonction égale à l'exponentielle du contre-exemple des deux côtés, sauf en $x_0$, aurait un zéro plat mais isolé.

### Q3

> [!INDICATION]
> Écrire $f(x)-f(x_0)$ comme une intégrale sur le segment joignant les deux points.

> [!INDICATION]
> Pour diviser par une puissance plus élevée, utiliser Taylor avec reste intégral. Paramétrer toujours le segment par une variable dans $[0,1]$ avant de dériver.

#### Solution

**I.1.c.** Comme $f(x_0)=0$, le théorème fondamental de l'analyse appliqué entre $x_0$ et $x$ donne, après changement de variable,

$$
\boxed{g_1(x)=\int_0^1 f'\bigl(x+t(x_0-x)\bigr)\,dt}
$$

Plus généralement, le reste intégral de Taylor en $x_0$ donne

$$
\boxed{g_n(x)=\frac{1}{(n-1)!}\int_0^1 t^{n-1} f^{(n)}\bigl(x+t(x_0-x)\bigr)\,dt}
$$

L'identité s'étend en $x_0$ par continuité. Pour tout $k\ge0$, la dérivée d'ordre $k$ de l'intégrande par rapport à $x$ est $t^{n-1}(1-t)^k f^{(n+k)}(x+t(x_0-x))$.

Elle est continue et bornée lorsque $t$ parcourt $[0,1]$ et $x$ un compact de $J$. La dérivation sous l'intégrale à tout ordre donne **$g_n\in C^\infty(J)$**.

> [!METHODE]
> Quand le paramètre va de $0$ à $1$, l'argument de la dérivée va de $x$ à $x_0$. Le poids $t^{n-1}$ provient de la distance de cet argument à $x$.
>
> Dériver par rapport à $x$ multiplie chaque fois l'intégrande par $1-t$. L'intégration se fait sur un segment fixe, y compris au point $x=x_0$.

### Q4

> [!INDICATION]
> Supposer qu'il y a une infinité de zéros distincts et regarder le comportement d'une suite de zéros dans le segment.

#### Solution

**I.2.a.** Une infinité de zéros distincts dans $[a,b]$ aurait un point d'accumulation dans $[a,b]$. Ce serait un zéro par continuité, et la question I.1.b lui impose l'ordre infini. **Si tous les ordres sont finis, $Z(f)$ est fini.**

> [!PIEGE]
> Le point d'accumulation peut être une extrémité du segment. Il reste dans $J$, où le résultat local I.1.b s'applique. Si l'intervalle de comptage était ouvert, une accumulation à une borne extérieure à cet intervalle échapperait à l'hypothèse.

### Q5

> [!INDICATION]
> Déterminer, de part et d'autre d'un zéro, de quel facteur dépend le signe. Parcourir ensuite le segment de gauche à droite.

#### Solution

**I.2.b.** Au voisinage d'un zéro d'ordre $m$, la factorisation de I.1.a montre que le signe de $f$ change exactement lorsque $m$ est impair. Entre deux zéros consécutifs le signe est constant, ce qui donne

$$
\boxed{(-1)^{Z(f)}=\operatorname{sgn}(f(a)f(b))}
$$

> [!METHODE]
> Le signe du produit aux extrémités mesure si le parcours comporte un nombre pair ou impair de renversements. Un zéro pair compte dans $Z(f)$, mais ne contribue pas à ses variations de signe. Les deux extrémités doivent être hors de l'ensemble des zéros pour que ce test ait un sens.

### Q6

> [!INDICATION]
> Faire deux comptes pour $f'$ : aux zéros connus de $f$, puis dans les intervalles ouverts qui les séparent.

> [!INDICATION]
> Pour l'amélioration, comparer la dérivée au bord à la pente de la sécante reliant ce bord au zéro le plus proche.

#### Solution

**I.2.c.** S'il y a $r\ge1$ zéros distincts d'ordres $m_1,\ldots,m_r$, ceux d'ordre $m_j\ge2$ donnent des zéros de $f'$ d'ordre $m_j-1$. Rolle donne en plus au moins un zéro entre deux zéros consécutifs. Ainsi

$$
\boxed{Z(f')\ge Z(f)-1}
$$

L'inégalité est immédiate si $r=0$. Pour $f(x)=(x-c)^m$ avec $c\in(a,b)$ et $m\ge1$, il y a égalité.

Si $f(a)f'(a)>0$ et s'il existe au moins un zéro, le premier zéro $x_1$ vérifie $x_1>a$.

Le théorème des accroissements finis entre $a$ et $x_1$ fournit une valeur de $f'$ de signe opposé à $f(a)$, donc de signe opposé à $f'(a)$.

La continuité fournit un zéro de $f'$ dans $(a,x_1)$.

Si $f(b)f'(b)<0$, les accroissements finis entre le dernier zéro et $b$ fournissent de même une valeur de $f'$ de même signe que $f(b)$, puis un zéro de $f'$ après le dernier zéro de $f$.

Si $r\ge1$, les zéros déjà comptés (ceux d'ordre $m_j-1$ et ceux de Rolle) sont tous dans $[x_1,x_r]$ : le zéro supplémentaire, situé avant $x_1$ dans le premier cas et après $x_r$ dans le second, lui est donc distinct. Dans chacun de ces deux cas, **$Z(f')\ge Z(f)$**, y compris lorsque $Z(f)=0$, où l'inégalité est triviale.

> [!METHODE]
> Les zéros comptés au titre des multiplicités et ceux fournis par Rolle sont à des points différents. Pour gagner un terme dans le total, cherchez un intervalle encore libre à gauche du premier zéro ou à droite du dernier. Une pente de sécante donne le signe intermédiaire de la dérivée même si le zéro atteint est multiple.

### Q7

> [!INDICATION]
> Traiter séparément la présence d'un zéro d'ordre infini et celle d'une infinité de points distincts. Pour la réciproque, commencer par une fonction très simple.

#### Solution

**I.2.d.** Un zéro d'ordre infini de $f$ l'est aussi pour $f'$. Une infinité de zéros distincts de $f$ permet, par Rolle sur des listes finies de longueur arbitraire, d'obtenir autant de zéros distincts de $f'$ qu'on le veut.

**Ainsi $Z(f)=+\infty$ entraîne $Z(f')=+\infty$.** La réciproque est fausse pour $f=1$.

> [!PIEGE]
> Rolle donne assez de zéros distincts à partir d'une liste finie de longueur arbitraire. Cette preuve ne suppose pas qu'on puisse énumérer les zéros dans l'ordre avec un premier et un dernier. Dans le sens inverse, une dérivée plate peut correspondre à une fonction dont la valeur est non nulle.

### Q8

> [!INDICATION]
> Dériver assez de fois pour retirer les premiers coefficients. Choisir l'ordre de dérivation en tenant compte du comportement en $0$.

> [!INDICATION]
> Appliquer le contrôle des zéros par la dérivée sur des segments de borne droite arbitraire.

#### Solution

**I.3.** Écrivons $f(x)=\sum_{k\ge0}a_k x^k$ et choisissons $q$ tel que $a_k\ge0$ pour $k\ge q$.

S'il existe un indice $m\ge q$ tel que $a_m>0$, la dérivation terme à terme donne, pour $0\le x<\rho$,

$$
f^{(m)}(x)\ge m!a_m
$$

Sur tout segment $[0,r]$ avec $0<r<\rho$, les applications successives de I.2.d excluent un compte infini pour les dérivées d'ordre inférieur à $m$. En appliquant ensuite I.2.c à chaque ordre, on obtient $Z_{[0,r]}(f)\le m$. Tout zéro ou toute liste finie de zéros de $[0,\rho)$ appartient à un tel segment. **Il en résulte que $Z_{[0,\rho)}(f)\le m$.**

Si la queue est nulle, $f$ est un polynôme dont le nombre de zéros est fini dès qu'il est non nul. **La série identiquement nulle, de rayon $+\infty$, est un contre-exemple à l'énoncé pris littéralement.**

> [!METHODE]
> Choisir précisément un rang où le coefficient est strictement positif laisse une constante positive dans la dérivée et traite le point $0$. Une borne indépendante de la borne droite du segment est indispensable. Une simple finitude pour chaque segment laisserait possible une accumulation vers $\rho$, ou une suite de zéros qui tend vers l'infini.

### Q9

> [!INDICATION]
> Étudier séparément l'ensemble des zéros et leurs ordres, à l'aide de la factorisation locale ou de la formule de Leibniz.

#### Solution

**I.4.** Comme $u$ ne s'annule pas dans $I$, les zéros de $uf$ et de $f$ dans $I$ coïncident.

En un zéro fini d'ordre $m$, le facteur continu de I.1.a est multiplié par $u$ et garde une valeur non nulle. En un zéro d'ordre infini, la formule de Leibniz donne la nullité de toutes les dérivées du produit. On obtient dans tous les cas

$$
\boxed{Z_I(uf)=Z_I(f)}
$$

### Q10

> [!INDICATION]
> Employer la monotonie de $\varphi$ pour étudier la préimage de l'intervalle.

> [!INDICATION]
> Près d'un point envoyé sur un zéro, factoriser aussi la différence $\varphi(t)-\varphi(t_0)$.

#### Solution

**I.5.** La dérivée continue $\varphi'$ garde un signe strict sur $J_1$.

La fonction $\varphi$ est donc strictement monotone, et $I'=\varphi^{-1}(I)$ est un intervalle que $\varphi$ envoie bijectivement sur $I$, puisque $I\subset J\subset\varphi(J_1)$.

Soit $t_0\in I'$ et $x_0=\varphi(t_0)$. Par I.1.a, on écrit $\varphi(t)-x_0=(t-t_0)v(t)$ avec $v(t_0)=\varphi'(t_0)\ne0$.

Si $x_0$ est un zéro de $f$ d'ordre au moins $m$, alors

$$
(f\circ\varphi)(t)=(t-t_0)^m v(t)^m g_m(\varphi(t))
$$

Le facteur continu en $t_0$ est non nul si l'ordre est exactement $m$. Si l'ordre est infini, la factorisation s'applique à tout $m$. La bijection conserve donc chaque ordre et donne

$$
\boxed{Z_{I'}(f\circ\varphi)=Z_I(f)}
$$

> [!PIEGE]
> La bijectivité suffit à mettre les zéros en correspondance. La dérivée non nulle sert à conserver leurs ordres. Par exemple, la composition de $x\mapsto x$ avec $t\mapsto t^3$ change un zéro simple en un zéro triple.

## Partie II

On suit les coefficients dans l'ordre des exposants. Le passage aux séries demande de contrôler la convergence sur des compacts avant d'appliquer le raisonnement sur les zéros.

**Rappels de cours.** Un terme exponentiel a toujours un signe strict s'il est multiplié par un coefficient non nul. Pour comparer deux termes, on peut diviser par l'un des facteurs exponentiels et étudier l'exponentielle du différentiel d'exposants. Une série de fonctions dérivables se dérive terme à terme sur un intervalle lorsque la série converge en un point et que la série des dérivées converge uniformément sur les segments, avec les hypothèses usuelles de continuité. La convergence normale sur chaque segment fournit cette uniformité. On peut réappliquer le théorème aux dérivées successives.

On écrit en II.1 $f(x)=\sum_{j=0}^n a_j e^{-\lambda_j x}$, avec les exposants $\lambda_j$ rangés dans l'ordre croissant.

### Q11

> [!INDICATION]
> Dans une combinaison supposée identiquement nulle, choisir le terme non nul qui décroît le moins vite relativement aux autres quand $x$ tend vers $+\infty$.

> [!INDICATION]
> Appliquer le même raisonnement à la différence de deux écritures, après avoir regroupé les termes de même exposant.

#### Solution

**II.1.a.** Dans une combinaison exponentielle finie identiquement nulle, s'il existe un coefficient non nul, on multiplie par $e^{\lambda_* x}$, où $\lambda_*$ est le plus petit exposant affecté d'un tel coefficient. À $+\infty$, le coefficient correspondant est alors la limite de la combinaison multipliée, qui vaut pourtant zéro. Par différence de deux représentations, après réunion des exposants, **les termes de coefficient non nul sont donc les mêmes, dans le même ordre**. Le nombre $N(a)$ est intrinsèque.

### Q12

> [!INDICATION]
> Calculer la transformation sur un terme exponentiel. Examiner les signes de son nouveau coefficient de chaque côté de $\mu$.

> [!INDICATION]
> Ramener la comparaison des zéros à celle d'une fonction et de sa dérivée. Choisir des segments contenant les zéros à prendre en compte.

#### Solution

**II.1.b.** Pour $\lambda_{i-1}<\mu<\lambda_i$, le coefficient d'exposant $\lambda_j$ dans $g(x)=e^{-\mu x}(e^{\mu x}f(x))'$ vaut

$$
b_j=(\mu-\lambda_j)a_j
$$

Les signes sont conservés jusqu'à $i-1$ et renversés à partir de $i$. Le changement entre $i-1$ et $i$ est supprimé et les autres sont conservés. Ainsi

$$
\boxed{N(b)=N(a)-1}
$$

D'après I.4, $e^{\mu x}f$ a les mêmes zéros que $f$, et sa dérivée les mêmes que $g$. Les résultats I.2.c et I.2.d s'appliquent sur tout segment.

Ils donnent $Z(g)\ge Z(f)-1$ lorsque $Z(f)$ est fini et $Z(g)=+\infty$ lorsque $Z(f)=+\infty$ : il suffit de prendre un segment contenant tous les zéros dans le premier cas, ou un zéro plat ou des listes arbitrairement longues dans le second.

> [!METHODE]
> La position de $\mu$ est importante : renverser les signes de tout un tronçon conserve ses variations internes. Seule la jonction entre les deux tronçons change. En choisissant une jonction qui présente déjà une alternance, on en efface une.

### Q13

> [!INDICATION]
> Construire une récurrence en prenant pour paramètre le nombre de variations de signe.

> [!INDICATION]
> Pour la parité, comparer les signes de la somme aux deux extrémités de la droite en isolant à chaque fois un terme dominant.

#### Solution

**II.1.c.** On supprime les coefficients nuls et on renumérote les termes restants. Si $N(a)=0$, tous les termes possèdent le même signe et $Z(f)=0$. Par récurrence sur $N(a)$, II.1.b donne $Z(g)\le N(a)-1$ et impose que $Z(f)$ soit fini. Puis $Z(f)\le Z(g)+1$ donne

$$
\boxed{Z(f)\le N(a)}
$$

Aux deux extrémités, la multiplication par une exponentielle positive montre que $f$ a le signe de $a_0$ au voisinage de $+\infty$ et celui de $a_n$ au voisinage de $-\infty$. On applique I.2.b sur un segment contenant tous les zéros avec des extrémités assez éloignées.

Comme $(-1)^{N(a)}=\operatorname{sgn}(a_0a_n)$, on obtient **$N(a)-Z(f)$ entier pair et positif ou nul**.

> [!PIEGE]
> La récurrence sur le nombre de signes fournit une majoration. Pour obtenir la parité, il faut en plus identifier les signes aux deux extrémités. Près de $-\infty$, le terme d'exposant maximal domine, car l'argument de l'exponentielle est $-\lambda_jx$.

### Q14

> [!INDICATION]
> Choisir un changement de variable qui transforme les monômes en exponentielles. Pour atteindre les racines négatives, réfléchir à l'effet de remplacer $x$ par $-x$.

#### Solution

**II.2.** Pour le polynôme $f(x)=\sum_{j=0}^n a_j x^j$, la fonction $t\mapsto f(e^{-t})$ est la somme exponentielle de II.1 avec $\lambda_j=j$. La bijection $t\mapsto e^{-t}$ conserve les multiplicités par I.5, appliqué avec $J=]0,+\infty[=\varphi(\mathbb R)$. Ainsi

$$
\boxed{N(a)-Z_+(f)\in 2\mathbb N}
$$

Ici et dans la suite, $\mathbb N$ comprend zéro. Les racines négatives de $f$ correspondent aux racines positives de $f(-x)$, avec le même ordre. Les coefficients de $f(-x)$ sont les $a'_j=(-1)^j a_j$. Donc

$$
\boxed{N(a')-Z_-(f)\in 2\mathbb N}
$$

> [!METHODE]
> Le changement de variable couvre toutes les abscisses strictement positives et conserve leur multiplicité par I.5. Une racine en $0$ ne figure dans aucun des deux comptes. Il est donc possible de laisser les coefficients nuls d'indices bas dans le tableau des signes.

### Q15

> [!INDICATION]
> Exprimer $k^x$ en fonction de $\log k$. Remettre les exposants dans l'ordre requis par II.1.

#### Solution

**II.3.a.** Dans $F(x)=\sum_{k=1}^n(-1)^{n-k}\binom nk k^x$, les exposants au sens de II.1 sont les $-\log k$. Dans l'ordre croissant des exposants, les $k$ décroissent et les $n$ coefficients non nuls alternent. Par II.1.c,

$$
\boxed{Z(F)\le n-1}
$$

### Q16

> [!INDICATION]
> Suivre l'action de $x\,d/dx$ sur chaque monôme du binôme, avec une attention particulière à la constante.

> [!INDICATION]
> Suivre aussi l'ordre en $1$ de la suite des polynômes et confronter les zéros obtenus à la majoration précédente.

#### Solution

**II.3.b.** L'opérateur $x\,d/dx$ envoie $x^k$ sur $kx^k$ et annule les constantes. Le développement de $f_0(x)=(x-1)^n$ donne donc, pour $j\ge1$,

$$
f_j(x)=\sum_{k=1}^n(-1)^{n-k}\binom nk k^j x^k
$$

Ainsi $F(j)=f_j(1)$ pour $j\ge1$. Au rang zéro, $f_0(1)=0$ et le terme constant du binôme est absent de $F(0)$, d'où

$$
F(0)=(-1)^{n+1}
$$

Chaque passage de $f_j$ à $f_{j+1}$ fait perdre exactement une unité à l'ordre en $1$ tant qu'il est positif, puisque $x$ ne s'annule pas en $1$.

Ainsi $F(j)=0$ pour $1\le j<n$. Ces $n-1$ zéros distincts atteignent la borne de II.3.a.

**Les zéros de $F$ sont exactement $1,\ldots,n-1$, tous simples.** Pour $n=1$, la liste est vide.

> [!PIEGE]
> Le rang $j=0$ demande un calcul séparé, car le terme constant fait encore partie de $f_0$. Quand des zéros distincts atteignent à eux seuls une majoration qui compte les ordres, tout zéro supplémentaire ou toute multiplicité supplémentaire dépasserait cette borne.

### Q17

> [!INDICATION]
> Comparer la série en un point de convergence et en un point situé à sa droite. Utiliser le signe des termes à partir d'un rang.

#### Solution

**II.4.a.** On considère la série de terme général $a_n e^{-\lambda_n x}$. Au point où la série converge, elle converge absolument puisque la queue est de signe constant. Si elle converge en $x_0$ et si $x>x_0$, alors, à partir d'un rang où $\lambda_n\ge0$,

$$
|a_n|e^{-\lambda_n x}\le |a_n|e^{-\lambda_n x_0}
$$

L'ensemble des points de convergence contient tous les points situés à droite de chacun de ses éléments. Son infimum $\alpha$, avec les conventions usuelles pour l'ensemble vide et l'ensemble non minoré, a donc la propriété demandée.

> [!METHODE]
> L'abscisse sépare les deux intervalles ouverts. Au point $\alpha$ lui-même, la comparaison n'impose aucun comportement. La convergence absolue sur la partie convergente vient ici du signe constant de la queue, car la valeur absolue d'une exponentielle est toujours l'exponentielle.

### Q18

> [!INDICATION]
> Choisir les exposants entiers. Pour obtenir les deux abscisses infinies, comparer la taille des coefficients à celle d'une puissance géométrique arbitraire.

#### Solution

**II.4.b.** On prend $\lambda_n=n$ dans les trois exemples.

- Avec $a_n=e^{-n^2}$, à $x$ fixé le terme est majoré par $e^{-n}$ pour $n$ assez grand. **On a $\alpha=-\infty$.**
- Avec $a_n=e^{n^2}$, à $x$ fixé le terme général tend vers $+\infty$. **On a $\alpha=+\infty$.**
- Avec $a_n=1$, la série géométrique de raison $e^{-x}$ converge exactement pour $x>0$. **On a $\alpha=0$.**

### Q19

> [!INDICATION]
> Choisir un point de convergence à gauche du compact sur lequel on souhaite dériver.

> [!INDICATION]
> Après dérivation, les puissances de l'exposant peuvent être contrôlées grâce à l'écart avec ce point. Pour la comparaison inverse, regarder la taille de $\lambda_n$ à partir d'un rang.

#### Solution

**II.4.c.** Soit $K$ un compact non vide de $I=(\alpha,+\infty)$, de minimum $u$. On choisit $y\in I$ avec $y<u$.

Pour tout entier $r\ge0$, la fonction $t\mapsto t^r e^{-(u-y)t}$ est bornée par une constante $C_r$ sur $[0,+\infty)$.

Pour tous les $n$ tels que $\lambda_n\ge0$,

$$
\sup_{x\in K}|a_n(-\lambda_n)^r e^{-\lambda_n x}|\le C_r|a_n|e^{-\lambda_n y}
$$

La série à droite converge. La convergence normale sur les compacts à tout ordre et le théorème de dérivation terme à terme donnent $F\in C^\infty(I)$ et

$$
\boxed{F'(x)=\sum_{n\ge0}(-\lambda_n a_n)e^{-\lambda_n x}}
$$

Si la série dérivée converge en un point, elle y converge absolument, puisque ses termes sont de signe constant à partir d'un rang. On a $|\lambda_n|\ge1$ pour $n$ assez grand. Par comparaison, la série initiale converge au même point. Réciproquement, pour $x>\alpha$, la majoration ci-dessus appliquée au compact $K=\{x\}$ (avec $\alpha<y<x$) donne la convergence absolue de la série dérivée en $x$. **L'abscisse de la série dérivée est donc $\alpha$.**

> [!METHODE]
> Sur un compact, la perte créée par les dérivées est polynomiale en $\lambda_n$. Le choix d'un point de comparaison strictement à gauche laisse un facteur exponentiel qui absorbe cette perte. En sens inverse, la convergence de la série dérivée contrôle déjà les coefficients originaux puisque $|\lambda_n|$ dépasse $1$ sur la queue.

### Q20

> [!INDICATION]
> Chercher à reproduire sur la série la transformation de II.1.b, en s'appuyant sur la dérivation déjà justifiée.

> [!INDICATION]
> Une fois la récurrence appliquée à la série transformée, se ramener à des segments de l'intervalle de convergence.

#### Solution

**II.4.d.** Comme les coefficients sont de même signe à partir d'un rang, $N(a)$ compte tous les changements de signe de la suite après suppression des termes nuls. On raisonne par récurrence sur $s=N(a)$. Si $s=0$, tous les termes non nuls ont le même signe. La somme garde ce signe en tout point de $I$.

Si $s>0$, on choisit deux coefficients non nuls successifs de signes opposés dans la liste privée de ses zéros. On fixe $\mu$ strictement entre leurs exposants, distinct de tous les $\lambda_n$. Posons $H(x)=e^{\mu x}F(x)$.

Sa série, d'exposants $\lambda_n-\mu$, a la même abscisse que celle de $F$, car ses termes sont multipliés par le même facteur non nul en chaque $x$. D'après c, la série de $H'$ a encore cette abscisse. Ses coefficients sont

$$
c_n=(\mu-\lambda_n)a_n
$$

Le facteur est positif d'un côté de la paire choisie, négatif de l'autre. Comme en II.1.b, $N(c)=s-1$ et l'hypothèse de récurrence donne $Z_I(H')\le s-1$. Sur chaque segment inclus dans $I$, I.2.c et I.2.d donnent $Z(H)\le s$. Un zéro d'ordre infini ou une liste de zéros dont les ordres totalisent plus de $s$ appartiendrait à un tel segment. Enfin, par I.4,

$$
\boxed{Z_I(F)\le N(a)}
$$

> [!METHODE]
> Le produit par une exponentielle modifie les exposants, mais conserve les points où la série converge. La partie c s'applique donc à la série décalée. Pour passer de la dérivée à la fonction, on n'a besoin ni de limites au bord de l'intervalle ni d'un premier zéro global : tout dépassement de la borne possède un témoin sur un segment.

### Q21

> [!INDICATION]
> Reprendre l'idée de II.2. Déterminer où le changement de variable place la frontière du disque de convergence sur l'axe réel.

#### Solution

**II.5.a.** On prend $\lambda_n=n$ dans II.4 et on note $F$ la somme de $\sum_{n\ge0} a_n e^{-nt}$.

Pour $\rho<+\infty$, son abscisse vaut $\alpha=-\log\rho$, par convergence des séries entières pour $|x|<\rho$ et divergence pour $|x|>\rho$.

Si $\rho=+\infty$, on a $\alpha=-\infty$.

L'application $t\mapsto e^{-t}$ envoie bijectivement $(\alpha,+\infty)$ sur $(0,\rho)$ et $F(t)=f(e^{-t})$. Pour $f$ restreinte à l'intervalle $]0,\rho[$ (contenu dans $\varphi(\mathbb R)=]0,+\infty[$), I.5 et II.4.d donnent

$$
\boxed{Z_{(0,\rho)}(f)\le N(a)}
$$

> [!METHODE]
> Le changement de variable $t\mapsto e^{-t}$ inverse l'ordre des abscisses. Le petit bord $x\to0^+$ correspond à $t\to+\infty$. Le rayon fini correspond à une borne gauche finie pour $t$, tandis que le rayon infini laisse $t$ parcourir toute la droite.

### Q22

> [!INDICATION]
> Chercher une série dont la queue garde un signe et dont la somme demeure bornée près du rayon. Jouer sur le coefficient constant pour contrôler le signe de la somme.

#### Solution

**II.5.b.** Prenons

$$
f(x)=-1+\sum_{n=1}^{\infty}\frac{x^n}{n(n+1)}
$$

Son rayon vaut $1$ par le critère du rapport. Ses coefficients présentent un seul changement de signe. Comme $\sum_{n\ge1}1/(n(n+1))=1$, la somme des termes de rang au moins un est strictement inférieure à $1$ pour $0<x<1$. Ainsi $Z_{(0,1)}(f)=0$ et **$N(a)-Z_{(0,1)}(f)=1$ est impair**.

> [!PIEGE]
> La parité de II.1.c utilisait les signes des termes extrêmes comme signes de la somme près des deux bords. Ici, une queue de même signe peut rester bornée au bord du rayon. Le choix du terme constant peut alors imposer le même signe à la somme sur tout l'intervalle.

## Partie III

La nullité d'un wronskien détecte une multiplicité élevée en un point. Pour contrôler les zéros sur tout l'intervalle, on étudie ensuite les signes des wronskiens des sous-familles.

**Rappels de cours.** Un système homogène carré admet une solution non nulle exactement lorsque le déterminant de sa matrice est nul. Dans le développement d'un déterminant, le cofacteur en ligne $u$ et colonne $v$ porte le signe $(-1)^{u+v}$ si l'on numérote à partir de $1$. Extraire un facteur de chacune des colonnes multiplie le déterminant par le produit de ces facteurs. Une matrice triangulaire a pour déterminant le produit de ses coefficients diagonaux.

Pour une famille ordonnée de $p$ fonctions, le wronskien a pour colonnes les fonctions et pour lignes les dérivées d'ordres $0$ à $p-1$. La propriété $P_n$ est la borne $Z(\sum a_jh_j)\le N(a)$ pour tout vecteur de coefficients non nul.

La propriété $Q_n$ demande que, pour chaque $p$, les wronskiens des $p$-sous-familles d'indices croissants soient partout non nuls et de même signe.

### Q23

> [!INDICATION]
> Écrire toutes les conditions de nullité en $x_0$ comme un système linéaire homogène en les coefficients de la combinaison.

#### Solution

**III.1.** Les conditions d'annulation des dérivées d'ordres $0$ à $p-1$ en $x_0$ de $\sum_{j=1}^p a_j h_{n_j}$ forment un système homogène en les coefficients $a_j$.

L'entrée à la ligne $k+1$ et à la colonne $j$ est $h_{n_j}^{(k)}(x_0)$. Le système possède une solution non nulle exactement quand son déterminant est nul. **C'est l'équivalence demandée entre annulation du wronskien et existence d'une combinaison à coefficients non tous nuls ayant un zéro d'ordre au moins $p$.**

### Q24

> [!INDICATION]
> Compléter les coefficients de la sous-famille par des zéros. Comparer le maximum de variations de signe à la multiplicité qu'impliquerait un wronskien nul.

#### Solution

**III.2.a.** Si le wronskien d'une sous-famille de $p$ fonctions s'annulait, III.1 fournirait une combinaison ayant un zéro d'ordre au moins $p$. Son vecteur, complété par des zéros, a au plus $p-1$ changements de signe. Cela contredit $P_n$. **Chaque wronskien est non nul et de signe constant** par continuité sur $I$ ; on note $\varepsilon(n_1,\ldots,n_p)$ ce signe.

> [!METHODE]
> Un wronskien nul donnerait, en un seul point, une multiplicité déjà trop grande pour la borne globale. La continuité fixe ensuite le signe en fonction de $x$. Comparer ces signes entre deux choix d'indices demande encore un argument.

### Q25

> [!INDICATION]
> Dans le système normalisé, identifier le seul coefficient non nul du second membre. Développer les déterminants qui servent à calculer les inconnues.

> [!INDICATION]
> Utiliser ensuite la multiplicité imposée pour déterminer le nombre de changements de signe de la solution du système.

#### Solution

**III.2.b.** Notons $\Delta$ le wronskien total évalué en $x_0$ et $\Delta_i$ celui obtenu en omettant $h_i$, évalué en $x_0$. La matrice du système demandé a pour déterminant $\Delta\ne0$. Le second membre vaut le dernier vecteur canonique. Le système a donc une unique solution et les cofacteurs de la dernière ligne donnent

$$
\boxed{a_i=(-1)^{n+i}\frac{\Delta_i}{\Delta}}
$$

La combinaison correspondante a un zéro d'ordre $n$ en $x_0$ pour $n\ge1$. Par $P_n$, son vecteur de $n+1$ coefficients réalise au moins $n$ changements de signe ; un vecteur de $n+1$ termes en réalise au plus $n$, donc exactement $n$. Tous les coefficients sont donc non nuls et leurs signes alternent. En particulier,

$$
\boxed{\operatorname{sgn}(a_0a_i)=(-1)^i}
$$

Le produit des formules pour $a_0$ et $a_i$ montre que $\operatorname{sgn}(a_0a_i)=(-1)^i\operatorname{sgn}(\Delta_0\Delta_i)$. Comme $\operatorname{sgn}(a_0a_i)=(-1)^i$, on en déduit $\operatorname{sgn}(\Delta_0\Delta_i)=1$. **Les wronskiens obtenus en omettant un indice quelconque ont le même signe**, chacun étant de signe constant par a. Ainsi $\varepsilon(0,\ldots,i-1,i+1,\ldots,n)$, signe de $\Delta_i$, ne dépend pas de $i$ : il vaut $\varepsilon(1,\ldots,n)$ pour $i=0$ et $\varepsilon(0,\ldots,n-1)$ pour $i=n$.

> [!METHODE]
> L'ordre des lignes et des colonnes fixe le signe du cofacteur. Les indices de fonctions commencent à zéro, alors que les coordonnées de la matrice commencent à un. En comparant les produits avec le coefficient d'indice zéro, le déterminant total intervient au carré et disparaît du calcul du signe.

### Q26

> [!INDICATION]
> Considérer d'abord deux sous-familles ayant tous leurs indices en commun sauf un. Appliquer le résultat précédent à une famille qui les contient toutes les deux.

#### Solution

**III.2.c.** Toute sous-famille vérifie la propriété $P$ correspondant à sa taille, puisque l'insertion de coefficients nuls ne modifie pas $N$. Deux ensembles de $p$ indices qui diffèrent d'un indice sont obtenus en ôtant chacun un indice à leur réunion de taille $p+1$. Leurs wronskiens ont donc le même signe, par b appliqué à la réunion (le raisonnement de b vaut pour cette sous-famille de $p+1$ fonctions, qui vérifie la propriété $P$ de sa taille). Une suite de tels remplacements relie deux ensembles quelconques de taille $p$.

Lorsque $p=n+1$, la famille est unique. **On a obtenu $Q_n$.**

> [!METHODE]
> La comparaison locale entre deux listes qui diffèrent d'un indice se propage. Pour construire la chaîne, remplacer à chaque étape un indice qui n'est pas dans la liste cible par un indice de la cible encore absent. Le nombre d'indices distincts de la cible diminue à chaque remplacement.

### Q27

> [!INDICATION]
> Écrire les déterminants pour une et deux colonnes. Pour le second, faire apparaître une dérivée de quotient.

#### Solution

**III.2.d.** Pour $p=1$, **tous les $h_i$ sont de même signe strict sur $I$**. Pour $p=2$, si $i<j$, on a

$$
W(h_i,h_j)=h_i^2\left(\frac{h_j}{h_i}\right)'
$$

Sous la condition d'ordre $1$, la condition d'ordre $2$ équivaut donc à ce que **toutes les dérivées $(h_j/h_i)'$, pour $i<j$, aient le même signe strict sur $I$**.

> [!PIEGE]
> L'ordre des indices fixe l'ordre du quotient. Inverser les indices échange les colonnes du wronskien et renverse son signe. La propriété exige en outre une dérivée partout non nulle, condition plus forte que la seule monotonie stricte du quotient.

### Q28

> [!INDICATION]
> Développer les dérivées des produits par Leibniz en regroupant les contributions par ordre de dérivation de $f_j$.

> [!INDICATION]
> Après division de toutes les fonctions par $f_j$, développer le déterminant le long de la colonne qui contient une constante.

#### Solution

**III.3.a.** Par la formule de Leibniz, la matrice du wronskien de $\psi f_1,\ldots,\psi f_p$ est le produit $TM$, où $M$ est la matrice du wronskien des $f_j$.

La matrice $T$ est triangulaire inférieure d'entrée $\binom{k}{\ell}\psi^{(k-\ell)}$ à la ligne $k+1$ et à la colonne $\ell+1$ pour $\ell\le k$.

Sa diagonale vaut $\psi$. Ainsi

$$
\boxed{W(\psi f_1,\ldots,\psi f_p)=\psi^p W(f_1,\ldots,f_p)}
$$

Là où $f_j\ne0$, on applique cette identité à $\psi=1/f_j$. Dans le wronskien des quotients, la colonne $j$ a pour seule entrée non nulle le $1$ de la première ligne. En développant suivant cette colonne, on trouve

$$
\boxed{\frac{W(f_1,\ldots,f_p)}{f_j^p}
=(-1)^{j-1}W\left(\left(\frac{f_1}{f_j}\right)',\ldots,
\widehat{\left(\frac{f_j}{f_j}\right)'},\ldots,
\left(\frac{f_p}{f_j}\right)'\right)}
$$

Le chapeau indique l'omission du quotient d'indice $j$, les autres gardant leur ordre. Pour $p=1$, le déterminant vide vaut $1$.

> [!METHODE]
> L'identité de multiplication vient du fait que la dérivée d'ordre $k$ du produit fait intervenir seulement les dérivées d'ordre au plus $k$ de chaque fonction. Le développement par la colonne de la constante retire ensuite la première ligne, donc il reste les dérivées des quotients, dans l'ordre des lignes suivant.

### Q29

> [!INDICATION]
> Réinsérer la fonction $h_i$ dans la liste ordonnée. Comparer le signe du cofacteur associé à sa position au signe issu des fonctions transformées qui la précèdent.

#### Solution

**III.3.b.** Pour chaque $j\ne i$, notons $G_j$ la fonction transformée correspondant à $h_j$.

D'après l'énoncé, $G_j=-(h_j/h_i)'$ si $j<i$ et $G_j=(h_j/h_i)'$ si $j>i$.

Prenons $p$ de ces fonctions dans l'ordre de leurs indices $j_1<\cdots<j_p$. Notons $r$ le nombre de ces indices inférieurs à $i$.

Insérons $i$ dans cette liste et notons $\ell_1<\cdots<\ell_{p+1}$ la liste obtenue. Les signes moins donnent un facteur $(-1)^r$.

En appliquant III.3.a au wronskien des fonctions d'indices $\ell_1,\ldots,\ell_{p+1}$, on obtient le même facteur $(-1)^r$, puisque $h_i$ est en colonne $r+1$. Ainsi

$$
W(G_{j_1},\ldots,G_{j_p})
=\frac{W(h_{\ell_1},\ldots,h_{\ell_{p+1}})}{h_i^{p+1}}
$$

Le numérateur est non nul et son signe ne dépend que de $p+1$ par $Q_n$. Le dénominateur a un signe constant par $Q_n$ à l'ordre $1$. **La famille transformée vérifie $Q_{n-1}$.**

> [!METHODE]
> Il faut compter les indices de la sous-famille située avant $i$, même s'ils ne sont pas consécutifs. Leur nombre apparaît deux fois et les deux facteurs de signe s'annulent. Le dénominateur peut être négatif selon $h_i$ et la parité de sa puissance, mais son signe reste fixe pour la taille considérée.

### Q30

> [!INDICATION]
> Utiliser la famille de III.3.b dans une récurrence sur le nombre de fonctions. Pour éliminer un coefficient, diviser par sa fonction puis dériver.

> [!INDICATION]
> Choisir le coefficient éliminé au voisinage d'un changement de signe. Comparer les deux jonctions de signes avant et après cette élimination.

#### Solution

**III.3.c.** III.2 prouve $P_n\Rightarrow Q_n$. Montrons la réciproque par récurrence sur $n$.

Pour $n=0$, $Q_0$ dit que $h_0$ ne s'annule pas, donc $P_0$ est vérifiée. Supposons $n\ge1$ et l'implication $Q_{n-1}\Rightarrow P_{n-1}$ acquise, et soit $h_0,\ldots,h_n$ vérifiant $Q_n$.

Soit $h=\sum_{j=0}^n a_jh_j$ avec $a\ne0$. Si $N(a)=0$, les $h_j$ ont le même signe strict par $Q_n$ et les coefficients non nuls ont le même signe.

Ainsi $Z(h)=0$.

Si $N(a)>0$, choisissons $i$ comme le second indice d'une paire de coefficients non nuls consécutifs de signes opposés, après suppression des coefficients nuls.

La dérivée de $h/h_i$ est une combinaison des $H$ dont le vecteur $b$ s'obtient en supprimant $a_i$, en opposant les coefficients avant $i$ et en gardant ceux qui suivent.

Le terme non nul qui précédait $a_i$ prend alors le signe de $a_i$. La jonction avec le prochain terme non nul, s'il existe, conserve donc l'ancien changement ou l'ancienne absence de changement qui suivait $a_i$. Le changement avec son prédécesseur est supprimé. Ainsi $b\ne0$ et

$$
N(b)=N(a)-1
$$

D'après III.3.b, la suite $H_0,\ldots,H_{n-1}$ vérifie $Q_{n-1}$, donc $P_{n-1}$ par récurrence ; comme $(h/h_i)'=\sum_k b_kH_k$ avec $b\ne0$, on a $Z_I((h/h_i)')\le N(b)=N(a)-1$. Sur chaque segment de $I$, I.2.c et I.2.d donnent $Z(h/h_i)\le N(a)$. La borne vaut sur $I$ entier en prenant des segments contenant des listes finies de zéros ou un éventuel zéro d'ordre infini. La multiplication par $h_i$ conserve les ordres par I.4. **On a $P_n$, d'où l'équivalence des deux propriétés.**

> [!METHODE]
> Le pivot $h_i$ cumule deux fonctions : il est non nul, ce qui autorise la division partout, et il est choisi à une jonction de signes, ce qui permet de retirer une variation. La dérivation abaisse de un la borne disponible avec l'hypothèse de récurrence. Rolle transfère ensuite cette borne à la combinaison initiale en ajoutant au plus un.

### Q31

> [!INDICATION]
> Essayer des fonctions dont chaque dérivation multiplie la colonne correspondante par un nombre constant. Identifier le déterminant qui reste après factorisation.

#### Solution

**III.3.d.** Prenons $h_i(x)=e^{\lambda_i x}$ pour une suite strictement croissante de réels $\lambda_i$. Pour $i_1<\cdots<i_p$, on sort $e^{\lambda_{i_j}x}$ de la colonne $j$. Le déterminant restant est celui de Vandermonde, d'où

$$
W(h_{i_1},\ldots,h_{i_p})(x)
=\exp\left(x\sum_j\lambda_{i_j}\right)
\prod_{u<v}(\lambda_{i_v}-\lambda_{i_u})
$$

Les indices du produit et de la somme parcourent $1,\ldots,p$. Ce wronskien est strictement positif pour toute sous-famille et tout $x$. **Cette famille vérifie $Q_n$ et donc $P_n$.**

## Bilan

- Pour compter les zéros après dérivation, additionner les contributions aux zéros multiples et celles de Rolle dans les intervalles séparant deux zéros. Vérifier séparément le cas d'un zéro plat.
- Pour une suite de coefficients, supprimer mentalement les termes nuls avant de choisir une jonction de signes. La même idée efface une alternance dans les sommes finies, dans les séries et dans les combinaisons de la partie III.
- Dans une série exponentielle, garder une marge entre le compact de dérivation et un point de convergence. Cette marge permet de justifier les dérivations successives à l'aide d'une même série numérique convergente.
- Pour les wronskiens, maîtriser l'ordre des lignes et des colonnes. Le cofacteur d'une colonne devenue constante donne le signe qui se compense avec les renversements de coefficients.

À reprendre sans les indications : I.2.c pour le comptage avec multiplicité, II.1.b et II.4.d pour le choix du changement de signe, puis III.3.c pour réutiliser ce choix avec un pivot. Les rappels à revoir sont Taylor avec reste intégral, la dérivation de séries sur les compacts et le calcul de cofacteurs.

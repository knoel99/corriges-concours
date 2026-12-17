# X-ENS PSI — Maths PSI 1998 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette composition de quatre heures étudie l’approximation par interpolation polynomiale. L’enjeu est de passer de l’égalité aux nœuds à une estimation entre les nœuds, puis de comprendre quand l’interpolant se rapproche de la fonction sur tout l’intervalle.

- Les **préliminaires** introduisent le théorème de Rolle itéré, un exemple de fonction infiniment dérivable dont toutes les dérivées s’annulent en zéro et une borne sur la distance entre $1/\sqrt2$ et les nombres rationnels.
- La **partie I** construit le polynôme interpolateur en normalisant des produits, puis exprime son erreur en fonction d’une dérivée de la fonction à interpoler.
- La **partie II** exploite le pas maximal d’une subdivision pour majorer uniformément l’erreur. Les bornes sur les dérivées servent aussi à justifier le développement de Taylor.
- La **partie III** calcule exactement l’erreur pour $f_\alpha(x)=(x^2+\alpha^2)^{-1}$. Des sommes de logarithmes deviennent ensuite des intégrales. La singularité réelle du logarithme explique la longueur de Q8 et la condition arithmétique de Q10.

Les questions Q1.1–Q1.4, Q3.1 et Q4.1–Q4.2 reposent sur des outils directs. En partie III, Q6 et Q7 restent accessibles avec la parité, la division de polynômes et les sommes de Riemann usuelles. L’énoncé autorise à utiliser un résultat fourni même si on n’a pas établi sa preuve. En cas de blocage sur les indices de Q8, on peut donc reprendre à Q9 avec la limite annoncée.

## Préliminaires

**Rappels de cours.** Le théorème de Rolle s’applique à une fonction continue sur un segment, dérivable à l’intérieur, qui prend la même valeur aux deux bornes. Le zéro de la dérivée se trouve strictement entre les bornes. Par ailleurs, la croissance de l’exponentielle domine toute puissance à l’infini. Pour prolonger une dérivée au point zéro, on examine d’abord le taux d’accroissement qui définit cette dérivée en zéro.

### Q0.1

> [!INDICATION]
> Ordonner les trois zéros. Sur quels segments peut-on appliquer Rolle une première fois ?

#### Solution

Soient $u<v<w$ trois zéros de $\phi$. Le théorème de Rolle donne un zéro de $\phi'$ dans $]u,v[$ et un autre dans $]v,w[$. Une nouvelle application entre ces deux zéros donne **un zéro de $\phi''$ dans $]a,b[$**.

### Q0.2.1

> [!INDICATION]
> Dériver le produit sur $I\setminus\{0\}$. Introduire $u=1/x$ pour exprimer tous les facteurs issus de la dérivation comme des polynômes en $u$.

#### Solution

Pour $x\ne0$, on a $f(x)=e^{-1/x^2}$, donc $P_0=1$ convient à l’ordre zéro. Supposons que la formule soit vraie à l’ordre $m$. Sur $I\setminus\{0\}$, la dérivée de $1/x$ vaut $-1/x^2$ et celle de $-1/x^2$ vaut $2/x^3$. En dérivant le produit, on obtient la formule à l’ordre $m+1$ en posant

$$
\boxed{P_{m+1}(u)=-u^2P_m'(u)+2u^3P_m(u)}
$$

Ce terme est encore un polynôme, ce qui achève la récurrence.

$$
\boxed{f^{(m)}(x)=P_m(1/x)e^{-1/x^2}}
$$

### Q0.2.2

> [!INDICATION]
> Comparer une puissance de $1/|x|$ au facteur exponentiel quand $x$ s’approche de zéro.

> [!INDICATION]
> À l’ordre suivant, commencer par le taux d’accroissement en zéro. Vérifier ensuite la continuité de la dérivée que l’on vient de construire.

#### Solution

Pour tout polynôme $P$, $P(u)e^{-u^2}$ tend vers zéro lorsque $|u|$ tend vers l’infini. Il en va de même avec le polynôme $uP(u)$. En particulier, $f$ est continue en zéro et $f(0)=0$ par définition. Si $f^{(m)}(0)=0$, alors, pour $x\ne0$,

$$
\frac{f^{(m)}(x)-f^{(m)}(0)}{x}=\frac1x P_m(1/x)e^{-1/x^2}.
$$

Le membre de droite tend vers zéro, ce qui donne $f^{(m+1)}(0)=0$. La formule de Q0.2.1 appliquée à l’ordre $m+1$ donne aussi la continuité de cette dérivée en zéro. Par récurrence, **$f$ est de classe $C^\infty$ et toutes ses dérivées en zéro, y compris celle d’ordre zéro, sont nulles**.

> [!PIEGE]
> La limite de la formule de $f^{(m)}(x)$ sur l’intervalle privé de zéro donne un prolongement continu. L’existence de la dérivée au point zéro se démontre avec le taux d’accroissement de la dérivée d’ordre précédent.

### Q0.3

> [!INDICATION]
> Étudier le quotient de l’écart par $n$. Utiliser une fraction de sa limite pour le minorer à partir d’un certain rang.

#### Solution

Le quotient $(u_n-v_n)/n$ tend vers $l-l'>0$. À partir d’un certain rang,

$$
u_n-v_n\ge \frac{l-l'}2n.
$$

Ainsi, **$u_n-v_n\longrightarrow+\infty$**.

### Q0.4

> [!INDICATION]
> Utiliser que $\beta=1/\sqrt2$ est une racine de $2X^2-1$ et qu’aucun rationnel ne l’est.

> [!INDICATION]
> Évaluer $2X^2-1$ en $k/n$, éliminer le dénominateur et factoriser la différence de deux carrés. Quel facteur est borné uniformément quand $|k|\le n$ ?

#### Solution

Posons $\beta=1/\sqrt2$. Pour $n\ge 1$ et $|k|\le n$, on a

$$
\left|\beta-\frac{k}{n}\right|\left|\beta+\frac{k}{n}\right|=\frac{|n^2-2k^2|}{2n^2}.
$$

L’entier $n^2-2k^2$ est non nul par irrationalité de $\beta$. Comme $|\beta+k/n|\le 1+\beta$, il vient

$$
\left|\beta-\frac{k}{n}\right|\ge \frac{1}{2(1+\beta)n^2}.
$$

La constante $\boxed{C=1-1/\sqrt2}$ convient. Elle est optimale puisque l’égalité est atteinte pour $n=k=1$.

> [!METHODE]
> La minoration provient d’un entier non nul, donc de valeur absolue au moins $1$. Quand on évaluera des logarithmes de distances aux nœuds, une borne polynomiale comme $Cn^{-2}$ empêchera un seul nœud de contribuer à l’échelle de $n$.

## Partie I

Les nœuds d’interpolation sont $a_1,\ldots,a_n$. Les deux bornes $a$ et $b$ complètent la subdivision, et la formule du reste devra les couvrir. **Rappels de cours.** Un polynôme non nul de degré $d$ a au plus $d$ racines distinctes. Pour prouver l’existence d’un interpolant, on peut construire un polynôme pour chaque nœud qui vaut $1$ en ce nœud et $0$ aux autres. Pour estimer l’erreur, on ajoute une contrainte au point $x$ et on applique Rolle à la fonction auxiliaire obtenue.

### Q1.1

> [!INDICATION]
> À un nœud donné, repérer le seul produit $S_{(i)}$ susceptible de ne pas s’annuler. Le normaliser avant de combiner les valeurs de $f$.

#### Solution

Pour chaque $i$ de $1$ à $n$, considérons le polynôme

$$
S_{(i)}(t)=\prod_{\substack{1\le j\le n\\j\ne i}}(t-a_j)
$$

Il s’annule en tous les nœuds intérieurs sauf $a_i$. Il est de degré $n-1$ et $S_{(i)}(a_i)$ est non nul. La combinaison

$$
\boxed{L(f)(t)=\sum_{i=1}^{n}f(a_i)\frac{S_{(i)}(t)}{S_{(i)}(a_i)}}
$$

est donc de degré au plus $n-1$. En $a_i$, seul le terme d’indice $i$ peut être non nul et sa valeur est $f(a_i)$.

> [!METHODE]
> La normalisation par $S_{(i)}(a_i)$ est ce qui permet d’utiliser directement $f(a_i)$ comme coefficient. La construction est aussi valable pour $n=1$, avec un produit vide égal à $1$.

### Q1.2

> [!INDICATION]
> Soustraire deux candidats et comparer le degré de leur différence à son nombre de racines distinctes.

#### Solution

La différence de deux polynômes convenables est de degré au plus $n-1$ et possède les $n$ racines distinctes $a_1,\ldots,a_n$. Elle est nulle, d’où **l’unicité de $L(f)$**.

### Q1.3

> [!INDICATION]
> Spécialiser les produits de Q1.1 à deux nœuds. Chaque produit de base contient un seul facteur.

#### Solution

Pour deux nœuds, la formule de Q1.1 donne

$$
\boxed{L(f)(t)=f(a_1)\frac{t-a_2}{a_1-a_2}+f(a_2)\frac{t-a_1}{a_2-a_1}}
$$

### Q1.4

> [!INDICATION]
> Choisir $f$ polynomiale et utiliser l’unicité pour déterminer les fonctions que $L$ reproduit exactement.

#### Solution

On prend **$f(t)=t^{n-2}$**, avec $f=1$ si $n=2$. C’est un polynôme non nul de degré $n-2$ qui vérifie les conditions d’interpolation pour ses propres valeurs. Par unicité, $L(f)=f$.

### Q2.1

> [!INDICATION]
> Évaluer les deux membres de $(P)$ aux nœuds intérieurs. Vérifier que le produit $S$ n’a pas de facteur associé aux bornes.

#### Solution

En chaque nœud intérieur $a_i$, $S(a_i)=0$ et $L(f)(a_i)=f(a_i)$. **La propriété $(P)$ y est vraie pour tout $\xi\in I$.** Aux extrémités $a$ et $b$, le polynôme $S$ est non nul. Ces deux points restent donc à traiter.

### Q2.2

> [!INDICATION]
> Écrire la différence entre $f(x)$ et la valeur imposée en $a_1$. Reconnaître le quotient des accroissements entre les deux points.

#### Solution

Lorsque $n=1$, $L(f)$ est le polynôme constant de valeur $f(a_1)$ et $S(x)=x-a_1$. Pour $x\ne a_1$, le théorème des accroissements finis sur le segment joignant $a_1$ à $x$ donne un point $\xi$ strictement entre les deux tel que

$$
\boxed{f(x)=L(f)(x)+f'(\xi)S(x).}
$$

Cette identité est $(P)$ pour $n=1$.

### Q2.3.a

> [!INDICATION]
> L’équation $\phi(x)=0$ est linéaire en $\lambda$. Justifier que le coefficient de $\lambda$ est non nul.

#### Solution

Comme $S(x)\ne0$, l’unique valeur qui annule $\phi(x)$ est

$$
\boxed{\lambda=\frac{f(x)-L(f)(x)}{S(x)}.}
$$

### Q2.3.b

> [!INDICATION]
> Exploiter d’abord le choix de $\lambda$, puis les points où $f$ et $L(f)$ coïncident et où $S$ s’annule.

#### Solution

Trois zéros sont **$x,a_1,a_2$**. Le premier résulte du choix de $\lambda$. Les deux autres viennent de l’interpolation et de l’annulation de $S$ aux nœuds. Ils sont distincts et intérieurs car $x$ est hors de la subdivision.

### Q2.3.c

> [!INDICATION]
> Appliquer Q0.1 aux zéros trouvés. À la dérivée seconde, suivre séparément les contributions de $L(f)$ et de $S$. Pour une borne, écrire Rolle sur les segments qui joignent les zéros.

#### Solution

D’après Q0.1, $\phi''$ s’annule en un point $\xi\in]a,b[$. Si $x$ est une extrémité de $I$, les mêmes applications de Rolle entre les trois zéros ordonnés donnent deux zéros intérieurs de $\phi'$ puis un zéro de $\phi''$. Comme $L(f)$ est affine et $S$ est unitaire de degré deux, on a

$$
\phi''(\xi)=f''(\xi)-2\lambda.
$$

Donc $\lambda=f''(\xi)/2$. La valeur de $\lambda$ trouvée en Q2.3.a donne $(P)$ aux points où $S$ est non nul. Q2.1 couvre les nœuds intérieurs.

$$
\boxed{f(x)=L(f)(x)+\frac{f''(\xi)}{2}S(x)}
$$

> [!PIEGE]
> Le produit $S$ s’annule uniquement aux nœuds intérieurs. Même si Q2.3.a place $x$ hors de toute la subdivision, $(P)$ demande aussi le résultat aux bornes. Rolle s’applique sur un segment dont l’une des bornes est $a$ ou $b$, car la dérivabilité est requise à l’intérieur du segment.

### Q2.4

> [!INDICATION]
> Reprendre la fonction auxiliaire pour $n$ nœuds. Compter ses zéros distincts après avoir imposé celui en $x$.

> [!INDICATION]
> Compter les zéros obtenus après chaque niveau de dérivation. Identifier le terme qui subsiste en dérivant $S$ exactement $n$ fois.

#### Solution

Soit $x\in I$ distinct des nœuds intérieurs. Avec $\lambda$ choisi comme en Q2.3.a, la fonction $\phi=f-L(f)-\lambda S$ possède les $n+1$ zéros distincts $x,a_1,\ldots,a_n$. On les ordonne et on applique Rolle entre deux zéros consécutifs. À chaque ordre de dérivation, on obtient au moins un zéro entre deux zéros consécutifs de la dérivée précédente. À l’ordre $n$, il reste au moins un zéro $\xi\in]a,b[$ de $\phi^{(n)}$. Or

$$
\phi^{(n)}(\xi)=f^{(n)}(\xi)-n!\lambda.
$$

En substituant la valeur de $\lambda$, et compte tenu de Q2.1, on obtient pour tout $x\in I$ l’identité $(P)$ pour un certain $\xi\in I$.

$$
\boxed{f(x)=L(f)(x)+\frac{f^{(n)}(\xi)}{n!}S(x).}
$$

> [!METHODE]
> Le coefficient $\lambda$ absorbe l’erreur au point $x$ et ajoute donc un zéro aux $n$ que l’on connaissait déjà. À l’ordre $n$, la dérivée de $L(f)$ disparaît et le monôme dominant de $S$ fournit le facteur $n!$. Le comptage se fait pour la même subdivision tout au long de la preuve.

## Partie II

**Rappels de cours.** La norme uniforme sur $I$ est le supremum du module sur $I$. Le pas $h(\sigma)$ contrôle chaque longueur de maille, y compris celles qui bordent $a$ et $b$. Pour Taylor-Lagrange à l’ordre $N$, l’estimation du reste suppose un contrôle de la dérivée d’ordre $N+1$ sur le segment allant du centre au point d’évaluation.

Dans cette partie, on note $h=h(\sigma)$.

### Q3.1

> [!INDICATION]
> Pour chaque position de $x$, compter combien de mailles séparent $x$ de chacun des nœuds.

#### Solution

Pour $n=1$, la distance de $x$ à $a_1$ est au plus $h$, quel que soit $x\in I$. Pour $n=2$, si $x$ est entre $a_1$ et $a_2$, chacune des deux distances est au plus $h$. Dans les deux intervalles extérieurs, la distance au nœud le plus proche est au plus $h$ et l’autre au plus $2h$, par l’inégalité triangulaire. Ainsi **$|S(x)|\le n!h^n$ pour $n=1,2$**.

### Q3.2

> [!INDICATION]
> Dans une maille extérieure, exprimer la distance au $p$-ième nœud par la distance au voisin immédiat et la somme des pas complets qui les séparent.

#### Solution

Pour $j=0$, la distance $a_p-x$ est la somme de $a_1-x$ et de $p-1$ longueurs de pas, chacune au plus $h$. On a donc $a_p-x\le ph$. Pour $j=n$, de même $x-a_p\le(n+1-p)h$. En multipliant les $n$ inégalités positives dans chacun des cas,

$$
\boxed{|S(x)|\le n!h^n.}
$$

### Q3.3

> [!INDICATION]
> Faire deux comptes de mailles à partir de $]a_j,a_{j+1}[$. Pour le produit de gauche, partir de $a_j$. Pour celui de droite, partir de $a_{j+1}$.

#### Solution

Pour $p<j$, la distance $x-a_p$ est au plus $(j+1-p)h$. Pour $q>j$, la distance $a_q-x$ est au plus $(q-j)h$. En multipliant chaque famille de bornes, on obtient

$$
\boxed{\prod_{p=1}^{j-1}(x-a_p)\le j!\,h^{j-1}.}
$$

$$
\boxed{\prod_{q=j+1}^{n}(a_q-x)\le (n-j)!\,h^{n-j}.}
$$

Le premier produit est égal à $1$ lorsque $j=1$.

### Q3.4

> [!INDICATION]
> Repérer le facteur qui ne figure dans aucun des produits de Q3.3. Après multiplication, comparer le produit de factorielles à $n!$.

#### Solution

Il reste à multiplier les deux bornes de Q3.3 par celle du facteur $x-a_j$, qui vaut au plus $h$. Dans un intervalle intérieur,

$$
|S(x)|\le j!(n-j)!\,h^n.
$$

Or le quotient de $n!$ par $j!(n-j)!$ est un coefficient binomial et vaut au moins $1$. Avec Q3.2 on a (1) hors de la subdivision, puis partout par continuité.

$$
\boxed{\|S\|_{\infty,I}\le n!h^n.}
$$

> [!METHODE]
> Dans une maille intérieure, le produit se lit en trois morceaux. À gauche de $a_j$, les coefficients dans les majorations vont de $j$ à $2$. À droite, ils vont de $1$ à $n-j$. Le facteur d’indice $j$ complète ces produits. Vérifier le nombre total de facteurs permet de retrouver la puissance $h^n$.

### Q4.1

> [!INDICATION]
> Écrire la forme des dérivées d’ordre $m$. Distinguer le facteur qui dépend de $m$ et le facteur en $x$, borné sur $I$.

#### Solution

L’appartenance à $E_M$ exige, pour tout $m\ge0$, la borne $\|f^{(m)}\|_{\infty,I}\le M^{m+1}$. Posons $B=\max(|a|,|b|)$. Les dérivées du sinus et de l’exponentielle vérifient respectivement

$$
|(\sin(\omega\,\cdot))^{(m)}(x)|\le |\omega|^m.
$$

$$
|(e^{\omega\,\cdot})^{(m)}(x)|\le |\omega|^m e^{|\omega|B}.
$$

Pour $m=0$, le facteur $|\omega|^0$ désigne $1$, y compris si $\omega=0$. Avec $M=\max(1,|\omega|,e^{|\omega|B})$, les deux bornes sont inférieures ou égales à $M^{m+1}$. **Les deux fonctions appartiennent à $E$.**

### Q4.2

> [!INDICATION]
> Repérer à partir de quel ordre les dérivées cessent de contribuer. Trouver un majorant commun pour le nombre fini de dérivées qui restent.

#### Solution

Soit $P$ un polynôme non nul de degré $d$. Les dérivées jusqu’à l’ordre $d$ sont bornées sur $I$ par continuité et les suivantes sont nulles. Avec

$$
M=\max\left(1,\max_{0\le m\le d}\|P^{(m)}\|_{\infty,I}\right),
$$

on a $\|P^{(m)}\|_{\infty,I}\le M^{m+1}$ pour tout $m$. Le polynôme nul appartient à $E_1$. **Toutes les fonctions polynômes appartiennent à $E$.**

### Q4.3

> [!INDICATION]
> Comparer les modules des termes à ceux d’une série exponentielle.

> [!INDICATION]
> Utiliser Taylor-Lagrange pour relier la somme à $f(x)$. Écrire l’argument pour un centre qui appartient effectivement à $I$.

#### Solution

L’expression en zéro suppose $0\in I$. Plus généralement, fixons un centre $c\in I$. Pour tout $x\in I$,

$$
\left|\frac{f^{(m)}(c)}{m!}(x-c)^m\right|\le M\frac{(M|x-c|)^m}{m!}.
$$

La série majorante est une série exponentielle convergente. De plus, l’inégalité de Taylor-Lagrange sur le segment joignant $c$ à $x$ donne

$$
\left|f(x)-\sum_{m=0}^{N}\frac{f^{(m)}(c)}{m!}(x-c)^m\right|\le M\frac{(M|x-c|)^{N+1}}{(N+1)!}
$$

Le majorant tend vers zéro. Ainsi **la série de Taylor centrée en $c$ converge absolument et sa somme vaut $f(x)$**. On prend $c=0$ lorsque $0\in I$.

> [!PIEGE]
> La convergence absolue de la série n’identifie pas à elle seule sa somme. La seconde étape consiste à faire tendre vers zéro le reste de Taylor. Pour un centre fixé, la majoration du reste demeure valable uniformément en $x\in I$ si l’on remplace $|x-c|$ par $b-a$.

### Q4.4

> [!INDICATION]
> Combiner la valeur des dérivées en zéro avec la conséquence de l’appartenance à $E$ établie en Q4.3.

#### Solution

Sur $[-1,1]$, toutes les dérivées en zéro de la fonction de Q0.2 sont nulles. Si cette fonction appartenait à $E$, Q4.3 l’identifierait à la série de Taylor nulle sur tout l’intervalle. Or $f(1)=e^{-1}$. Donc **$f\notin E$**.

### Q5

> [!INDICATION]
> Dans le reste d’interpolation, majorer la dérivée par la définition de $E_M$ et le produit par (1). Utiliser le fait que $h(\sigma_m)$ tend vers zéro avec $M$ fixé.

#### Solution

Fixons $M>0$ tel que $f\in E_M$. Pour chaque subdivision $\sigma_m$ de longueur $m$, la formule $(P)$ et (1) donnent

$$
\|f-L_m(f)\|_{\infty,I}\le M\bigl(Mh(\sigma_m)\bigr)^m.
$$

À partir d’un certain rang, $Mh(\sigma_m)\le 1/2$. L’erreur uniforme est donc majorée par $M2^{-m}$ à partir de ce rang. **$L_m(f)$ converge uniformément vers $f$ sur $I$.**

> [!METHODE]
> La factorielle de (1) se simplifie avec celle du reste de Q2.4. La valeur de $\xi$ peut varier avec $x$ sans gêner le passage à la norme uniforme, puisque la borne des dérivées vaut en tout point de $I$. La même estimation s’applique à des longueurs $d_m$ tendant vers l’infini, avec l’exposant $d_m$ à la place de $m$.

## Partie III

**Rappels de cours.** Une racine $u$ d’un polynôme donne le facteur $t-u$. Si plusieurs racines sont distinctes, on peut diviser par le produit de leurs facteurs. Une identité entre polynômes réels se prolonge à l’argument complexe en évaluant les mêmes coefficients. Dans les produits étudiés ensuite, le logarithme convertit les facteurs en termes de sommes de Riemann. Près d’une singularité, on doit estimer les termes trop proches avant de comparer somme et intégrale.

On travaille sur $I=[-1,1]$ avec $f_\alpha(t)=1/(t^2+\alpha^2)$ et $\alpha>0$.

### Q6.1

> [!INDICATION]
> Étudier l’effet de $t\mapsto -t$ sur chaque facteur du produit. La symétrie permet de retrouver le même ensemble de nœuds.

#### Solution

La symétrie permute les racines intérieures de $S$. Dans le produit de ses $n$ facteurs, remplacer $t$ par $-t$ revient donc à permuter les facteurs et à multiplier par $(-1)^n$.

$$
\boxed{S(-t)=(-1)^nS(t).}
$$

### Q6.2

> [!INDICATION]
> Montrer d’abord que l’interpolant est pair en examinant le polynôme obtenu après avoir remplacé $t$ par $-t$.

> [!INDICATION]
> Multiplier par $t^2+\alpha^2$ pour éliminer le dénominateur. Utiliser les nœuds, puis la parité, pour trouver la forme du quotient par $S$. Choisir une valeur complexe qui annule $t^2+\alpha^2$.

#### Solution

La fonction $f_\alpha$ est paire. Pour chaque nœud $u$, le symétrique $-u$ est aussi un nœud, donc $L(f_\alpha)(-u)=f_\alpha(-u)$ et $f_\alpha(-u)=f_\alpha(u)$. Par unicité de l’interpolant, $L(f_\alpha)$ est pair. Posons

$$
D(t)=1-(t^2+\alpha^2)L(f_\alpha)(t).
$$

Le polynôme $D$ est pair, de degré au plus $n+1$, et s’annule aux $n$ racines simples de $S$. Ainsi $D=S H$ avec $\deg H\le 1$. Lorsque $n$ est impair, $S$ est impair et $H$ est impair, donc $H(t)=ct$. En évaluant en $i\alpha$, on a $D(i\alpha)=1$ et $S(i\alpha)\ne0$ puisque les racines de $S$ sont réelles. On en déduit

$$
\boxed{1-(t^2+\alpha^2)L(f_\alpha)(t)=\frac{t S(t)}{i\alpha S(i\alpha)}.}
$$

Le membre de droite est de degré exactement $n+1$. Il en résulte que **$L(f_\alpha)$ est de degré $n-1$**.

### Q6.3

> [!INDICATION]
> Reprendre le même quotient par $S$ et réexaminer sa parité dans ce cas. Évaluer au même point complexe.

#### Solution

Lorsque $n$ est pair, $S$ est pair. Avec les mêmes notations, $H$ est pair et de degré au plus $1$, donc constant. L’évaluation en $i\alpha$ donne

$$
\boxed{1-(t^2+\alpha^2)L(f_\alpha)(t)=\frac{S(t)}{S(i\alpha)}.}
$$

Le membre de droite est de degré $n$, donc **$L(f_\alpha)$ est de degré $n-2$**.

> [!METHODE]
> Le point complexe $i\alpha$ annule le dénominateur initial, tandis que $S(i\alpha)\ne0$ puisque les nœuds sont réels. Évaluer une identité polynomiale en ce point fixe le coefficient qui restait après comparaison des degrés et des parités.

### Q7.1

> [!INDICATION]
> Par parité, intégrer sur $[0,1]$. Intégrer par parties en dérivant le logarithme, puis isoler une primitive faisant intervenir l’arctangente.

#### Solution

Par parité, $\Phi(\alpha)=\int_0^1\ln(t^2+\alpha^2)\,dt$. Une intégration par parties donne

$$
\Phi(\alpha)=\ln(1+\alpha^2)-2\int_0^1\frac{t^2}{t^2+\alpha^2}\,dt.
$$

En écrivant $t^2/(t^2+\alpha^2)=1-\alpha^2/(t^2+\alpha^2)$, on obtient

$$
\boxed{\Phi(\alpha)=\ln(1+\alpha^2)-2+2\alpha\arctan(1/\alpha).}
$$

L’arctangente est bornée, d’où **$\lim_{\alpha\to0^+}\Phi(\alpha)=-2$**.

### Q7.2

> [!INDICATION]
> Apparier les racines de signes opposés et traiter celle en zéro à part. Reconnaître une somme de Riemann après passage au logarithme.

#### Solution

Pour la subdivision régulière $\pi_n=\{k/n:\ k\in\mathbb Z,\ |k|\le n\}$, le polynôme $P_n$ a pour racines les seuls nœuds intérieurs. En groupant les facteurs associés aux indices $k$ et $-k$ autour du facteur d’indice zéro, on trouve

$$
\frac1n\ln|P_n(i\alpha)|=\frac{\ln\alpha}{n}+\frac1n\sum_{k=1}^{n-1}\ln\bigl(\alpha^2+(k/n)^2\bigr).
$$

Le premier terme tend vers zéro. La somme de Riemann, dont le terme de bord $k=n$ est omis, converge vers l’intégrale sur $[0,1]$ de la fonction continue $t\mapsto\ln(\alpha^2+t^2)$. Ainsi,

$$
\boxed{\lim_{n\to\infty}\frac1n\ln|P_n(i\alpha)|=\Phi(\alpha).}
$$

> [!PIEGE]
> La subdivision contient $2n+1$ points, dont $2n-1$ nœuds intérieurs. Une fois les facteurs appariés, la normalisation $1/n$ correspond au pas sur $[0,1]$. Le facteur du nœud $0$ est isolé avant de former la somme.

### Q8.1

> [!INDICATION]
> Prendre la partie entière de $n/\sqrt2$. Utiliser l’écart entre $n$ et $n/\sqrt2$ pour réserver au moins deux indices à droite de $k(n)$ avant le dernier nœud.

#### Solution

On reprend $\beta=1/\sqrt2$ et on pose $k(n)=\lfloor n\beta\rfloor$. Comme $n\beta$ est irrationnel, les deux inégalités $k(n)<n\beta$ et $n\beta<k(n)+1$ sont strictes. Dès que $n(1-\beta)\ge3$, on a $k(n)+2\le n-1$. De plus, $k(n)\ge0$ entraîne $k(n)-2\ge-n$ si $n\ge2$. Ces deux conditions sont satisfaites pour tout $n\ge11$, donc **on peut prendre $N_0=11$**.

### Q8.2

> [!INDICATION]
> Couper au point singulier. Sur chaque morceau, prendre la distance au point singulier comme variable.

> [!INDICATION]
> Prolonger une primitive de $\ln$ au point zéro. Étudier ensuite les variations de $\Psi$ et utiliser la même primitive pour l’intégrale tronquée.

#### Solution

Posons $F(s)=s\ln s-s$ pour $s>0$, prolongée par $F(0)=0$. La singularité logarithmique est intégrable puisque $F'(s)=\ln s$ pour $s>0$ et $F$ est continue en zéro. On coupe l’intégrale de part et d’autre de $x$ et on utilise $s=|t-x|$ sur chaque morceau. Il vient, avec $0\ln0=0$,

$$
\boxed{\Psi(x)=(1+x)\ln(1+x)+(1-x)\ln(1-x)-2.}
$$

La fonction $\Psi$ est paire, continue sur $[-1,1]$ et dérivable sur $]-1,1[$, avec

$$
\Psi'(x)=\ln\frac{1+x}{1-x}.
$$

Elle est strictement croissante sur $[0,1]$. En particulier **$\Psi(\beta)>\Psi(0)=-2$**. En notant $k=k(n)$,

$$
\int_{(k-1)/n}^{(k+2)/n}\ln|t-\beta|\,dt=F\bigl(\beta-(k-1)/n\bigr)+F\bigl((k+2)/n-\beta\bigr)
$$

Les deux arguments de $F$ tendent vers zéro. **L’intégrale tend donc vers zéro.**

> [!METHODE]
> Dans l’intégrale singulière, les mots « intégrable de part et d’autre » permettent de faire le changement de variable séparément pour chaque intégrale impropre. La primitive prolongée par continuité justifie à la fois l’existence des intégrales et le passage à la limite lorsque la zone centrale se resserre.

### Q8.3

> [!INDICATION]
> Les deux nœuds sont à moins d’une maille de $\beta$. Pour éviter une distance extrêmement petite, utiliser aussi la borne arithmétique de Q0.4.

#### Solution

Pour $p=k(n)$ ou $p=k(n)+1$, la distance $|\beta-p/n|$ est inférieure à $1/n$ et Q0.4 la minore par $C/n^2$. Par croissance du logarithme,

$$
\frac{\ln C-2\ln n}{n}\le\frac1n\ln|\beta-p/n|
$$

$$
\frac1n\ln|\beta-p/n|\le-\frac{\ln n}{n}
$$

Les deux bornes tendent vers zéro. **Les deux suites $w'_n$ et $w''_n$ convergent vers zéro.**

> [!PIEGE]
> Le pas de la grille borne la distance aux deux nœuds les plus proches par le haut. Une borne inférieure est nécessaire pour exclure un logarithme négatif de taille comparable à $n$, voire supérieure.

### Q8.4

> [!INDICATION]
> Sur chaque maille, les valeurs aux deux extrémités encadrent l’intégrande. Déterminer leur ordre de chaque côté de $\beta$.

#### Solution

Écrivons $k=k(n)$ et supposons $k+1\le p\le n-1$. Sur la maille $[p/n,(p+1)/n]$, la décroissance de $\psi$ donne

$$
\frac1n\psi\bigl((p+1)/n\bigr)\le\int_{p/n}^{(p+1)/n}\psi(t)\,dt
$$

$$
\int_{p/n}^{(p+1)/n}\psi(t)\,dt\le\frac1n\psi(p/n)
$$

Si $-n\le p\le k-1$, la maille est à gauche de $\beta$. Par croissance,

$$
\frac1n\psi(p/n)\le\int_{p/n}^{(p+1)/n}\psi(t)\,dt
$$

$$
\int_{p/n}^{(p+1)/n}\psi(t)\,dt\le\frac1n\psi\bigl((p+1)/n\bigr)
$$

### Q8.5

> [!INDICATION]
> Additionner les inégalités maille par maille. Comparer la somme des extrémités gauches et celle des extrémités droites à la somme qui contient tous les nœuds, bornes comprises.

#### Solution

Notons $T_+$ et $T_-$ les sommes demandées, avec les deux extrémités incluses dans chaque somme.

$$
T_+=\frac1n\sum_{p=k+2}^{n}\psi(p/n).
$$

$$
T_-=\frac1n\sum_{p=-n}^{k-1}\psi(p/n).
$$

On somme les inégalités de Q8.4 sur les mailles recouvrant chaque intervalle. La somme aux extrémités gauches omet le dernier point et la somme aux extrémités droites omet le premier. On obtient

$$
T_+-\frac{\psi((k+2)/n)}n\le\int_{(k+2)/n}^1\psi(t)\,dt
$$

$$
\int_{(k+2)/n}^1\psi(t)\,dt\le T_+-\frac{\psi(1)}n
$$

$$
T_--\frac{\psi((k-1)/n)}n\le\int_{-1}^{(k-1)/n}\psi(t)\,dt
$$

$$
\int_{-1}^{(k-1)/n}\psi(t)\,dt\le T_--\frac{\psi(-1)}n
$$

> [!METHODE]
> Si l’on somme les rectangles sur un intervalle maillé, chacun des deux choix d’extrémité oublie exactement un nœud. Les valeurs oubliées sont évaluées à des points différents, ce qui compte lorsque l’une des bornes se rapproche de la singularité.

### Q8.6

> [!INDICATION]
> Choisir le signe du logarithme qui donne les monotonies de Q8.4. Contrôler les termes aux extrémités mobiles de Q8.5 grâce à leur distance à $\beta$.

> [!INDICATION]
> Remettre l’intégrale sur le petit intervalle central. Comparer ensuite ligne par ligne les indices de la somme à ceux du produit $P_n(\beta)$.

#### Solution

On prend $\psi(t)=-\ln|t-\beta|$, qui est intégrable et possède les monotonies de Q8.4. Chacun des points $(k-1)/n$ et $(k+2)/n$ est à une distance de $\beta$ comprise entre $1/n$ et $2/n$. Les valeurs de $\psi$ en ces points, divisées par $n$, tendent donc vers zéro, tout comme $\psi(\pm1)/n$. Par Q8.5, l’écart entre $T_++T_-$ et la somme des intégrales sur les deux intervalles tronqués tend vers zéro. Q8.2 permet de rétablir l’intégrale centrale dans la limite. En remettant le signe du logarithme, notons $D_n$ l’ensemble $\{-n,\ldots,n\}\setminus\{k(n),k(n)+1\}$. On obtient

$$
\boxed{\frac1n\sum_{p\in D_n}\ln|p/n-\beta|\longrightarrow\Psi(\beta).}
$$

Ici les indices sont **entiers relatifs**. Avec l’indication imprimée $p\in\mathbb N$, la même preuve avec la borne gauche $0$ donne $\int_0^1\ln|t-\beta|\,dt$. L’intégrale omise sur $[-1,0]$ est strictement positive. En effet, après $t\mapsto -t$, la concavité de $t\mapsto\ln(\beta+t)$ donne

$$
\int_0^1\ln(\beta+t)\,dt\ge \tfrac12\ln\bigl(\beta(\beta+1)\bigr).
$$

Le membre de droite est positif car $\beta(\beta+1)=1/2+\beta>1$.

Pour retrouver $\ln|P_n(\beta)|/n$, on retire de la somme corrigée les deux termes de bord $p=\pm n$, dont les logarithmes sont indépendants de $n$, et on ajoute $w'_n$ et $w''_n$, qui tendent vers zéro par Q8.3. Finalement,

$$
\boxed{\lim_{n\to\infty}\frac1n\ln|P_n(\beta)|=\Psi(\beta).}
$$

> [!METHODE]
> Les nœuds immédiatement autour de $\beta$ et les bornes de coupure ont deux rôles distincts. Les premiers exigent la minoration de Q0.4. Les secondes restent à au moins un pas de $\beta$, ce qui suffit pour faire disparaître leurs contributions dans l’encadrement de Q8.5.

### Q9

> [!INDICATION]
> Appliquer Q6.2 à la grille régulière. Prendre le logarithme du module de l’erreur et comparer les deux taux limites pour $x=\beta$ quand $\alpha$ est petit.

> [!INDICATION]
> Pour interpréter « tende vers l’infini », compter aussi les facteurs réels négatifs de $P_n(x)$. Examiner à part les points rationnels qui reviennent sur la grille.

#### Solution

Pour tout $\alpha>0$, la formule de Q6.2 sur $\pi_n$ donne l’erreur

$$
R_n(f_\alpha)(x)-f_\alpha(x)=-\frac{xP_n(x)}{(x^2+\alpha^2)i\alpha P_n(i\alpha)}.
$$

Comme $\Phi(\alpha)\to-2$ lorsque $\alpha\to0^+$ et $\Psi(\beta)>-2$, il existe $\alpha_0>0$ tel que $\Phi(\alpha_0)<\Psi(\beta)$. Les limites de Q7.2 et Q8.6 donnent, par Q0.3,

$$
\ln|P_n(\beta)|-\ln|P_n(i\alpha_0)|\longrightarrow+\infty.
$$

Le facteur restant dans le module de l’erreur en $\beta$ est une constante strictement positive. Ainsi,

$$
\boxed{|R_n(f_{\alpha_0})(\beta)-f_{\alpha_0}(\beta)|\longrightarrow+\infty.}
$$

La divergence est à entendre en module. En effet, pour $x$ irrationnel dans $]0,1[$, exactement $n-1-\lfloor nx\rfloor$ facteurs de $P_n(x)$ sont négatifs. Le signe de $i\alpha P_n(i\alpha)$ est $(-1)^n$, comme on le voit en appariant les racines opposées et en comptant le facteur $(i\alpha)^2$. Avec le signe moins dans l’erreur, il vient

$$
\operatorname{sgn}\bigl(R_n(f_\alpha)(x)-f_\alpha(x)\bigr)=(-1)^{\lfloor nx\rfloor}.
$$

La partie entière augmente sans borne par pas de $0$ ou $1$, donc les deux signes reviennent une infinité de fois. Par parité, il en va de même pour $x$ irrationnel dans $]-1,0[$. Pour $x$ rationnel dans $]-1,1[$, l’erreur s’annule pour une infinité de $n$ puisque $x$ est alors un nœud intérieur pour les multiples d’un dénominateur. **Aucun point intérieur ne donne de divergence vers un infini signé.** En $\beta$ et pour $\alpha_0$, les deux sous-suites de signes opposés tendent chacune vers l’infini de leur signe.

Les $\pi_n$ ont pour longueur $2n-1$ et pour pas $1/n$. Si $f_{\alpha_0}\in E$, la preuve de Q5 donnerait pour un certain $M>0$ l’estimation uniforme $M(M/n)^{2n-1}$, qui tend vers zéro. La divergence en $\beta$ contredit cette conclusion. **Donc $f_{\alpha_0}\notin E$**.

> [!PIEGE]
> Le calcul logarithmique concerne le module. La parité de l’interpolant et le décompte des facteurs négatifs sont indispensables pour répondre à la formulation signée. Lorsque $\lfloor nx\rfloor$ augmente de $0$ ou de $1$ à chaque pas et tend vers l’infini, il prend toutes les valeurs entières à partir de son point de départ.

### Q10

> [!INDICATION]
> Reprendre le découpage de Q8 autour de $x$. Identifier l’étape où la nature arithmétique du point intervient et remplacer Q0.4 par la définition de $\mathcal A$.

#### Solution

Fixons $x\in\mathcal A$. Par définition, il existe $r\ge2$ et $C>0$ tels que, pour $n\ge1$ et tout entier $p$ avec $|p|\le n$,

$$
|x-p/n|\ge Cn^{-r}.
$$

En particulier, $x$ est irrationnel et appartient à $]-1,1[$. Posons $k=\lfloor nx\rfloor$. Pour $n$ assez grand, les deux points $k/n$ et $(k+1)/n$ qui encadrent $x$ sont intérieurs. Les deux logarithmes correspondants divisés par $n$ tendent vers zéro car les distances sont comprises entre $Cn^{-r}$ et $1/n$.

Appliquons les encadrements de Q8.4 et Q8.5 à $\psi(t)=-\ln|t-x|$, avec la même coupure entre $(k-1)/n$ et $(k+2)/n$. Les deux distances de ces bornes à $x$ sont comprises entre $1/n$ et $2/n$. Les termes de bord des encadrements, divisés par $n$, tendent donc vers zéro. L’intégrale sur l’intervalle de coupure tend aussi vers zéro, par la continuité de la primitive $F$ utilisée en Q8.2. La somme des logarithmes normalisée sur les deux intervalles tronqués tend donc vers $\Psi(x)$. On rétablit les deux termes proches de $x$ et on enlève les contributions de $\pm1$, qui tendent vers zéro après division par $n$. D’où

$$
\boxed{\lim_{n\to\infty}\frac1n\ln|P_n(x)|=\Psi(x).}
$$

> [!METHODE]
> Le même argument s’applique à tout $x\in\mathcal A$ parce que, à distance fixée de $-1$ et de $1$, les quatre indices de coupure sont disponibles pour $n$ assez grand. Pour les points rationnels intérieurs, des facteurs de $P_n(x)$ s’annulent sur une infinité de grilles. On ne peut donc pas leur appliquer cette limite logarithmique.

### Q11

> [!INDICATION]
> Établir le taux logarithmique de l’erreur sur $\mathcal A$. Étudier les variations des deux fonctions qui y apparaissent.

> [!INDICATION]
> Pour prouver la maximalité, trouver une famille dense dans $\mathcal A$ en partant de Q0.4. Pour tester $x=\alpha$ dans l’intervalle, comparer les intégrandes après avoir apparié $t$ et $-t$.

#### Solution

Pour $x\in\mathcal A$, $x\ne0$ et l’erreur de Q9 est non nulle. Les deux limites logarithmiques donnent

$$
\lim_{n\to\infty}\frac1n\ln|R_n(f_\alpha)(x)-f_\alpha(x)|=\Psi(x)-\Phi(\alpha).
$$

Si $\Psi(x)<\Phi(\alpha)$, l’erreur tend vers zéro. Si $\Psi(x)>\Phi(\alpha)$, son module tend vers $+\infty$.

D’après Q8.2, $\Psi$ est paire et strictement croissante sur $[0,1]$, avec $\Psi(0)=-2$ et $\Psi(1)=2\ln2-2$. Par comparaison des intégrandes dans Q7.1, $\Phi$ est strictement croissante sur $]0,+\infty[$. Elle est continue, tend vers $-2$ en $0^+$ et vers $+\infty$ à l’infini, car $\Phi(\alpha)\ge2\ln\alpha$. Il existe donc un unique seuil $\alpha_*>0$ tel que

$$
\Phi(\alpha_*)=2\ln2-2.
$$

Pour $0<\alpha<\alpha_*$, soit $b_\alpha$ l’unique point de $]0,1[$ tel que $\Psi(b_\alpha)=\Phi(\alpha)$. Dans ce cas, l’intervalle recherché est

$$
\boxed{J_\alpha=]-b_\alpha,b_\alpha[.}
$$

Pour $\alpha\ge\alpha_*$, il vaut

$$
\boxed{J_\alpha=]-1,1[.}
$$

Pour la maximalité, $\mathcal A$ est dense dans $]-1,1[$. En effet, la borne de Q0.4 pour $\beta$ vaut pour tout entier $k$ car, lorsque $|k|>n$, la distance est au moins $1-\beta=C$. Si $y=\beta+p/q$ appartient à $[-1,1]$, avec $p\in\mathbb Z$ et $q\ge1$, alors

$$
|y-k/n|=\left|\beta-\frac{qk-pn}{qn}\right|.
$$

La borne $C(qn)^{-2}$ place $y$ dans $\mathcal A$. Ces translatés rationnels sont denses. Pour $\alpha<\alpha_*$, tout intervalle ouvert qui déborde de $]-b_\alpha,b_\alpha[$ contient donc un point de $\mathcal A$ avec $|x|>b_\alpha$, où l’erreur diverge en module. Le comportement éventuel aux deux points d’égalité n’intervient pas dans le choix du plus grand intervalle ouvert.

Enfin, si $0<\alpha<1$, on apparie $t$ et $-t$ dans l’intégrale qui définit $\Psi$.

$$
\Psi(\alpha)=\int_0^1\ln|t^2-\alpha^2|\,dt.
$$

Pour $0<t<1$ et $t\ne\alpha$, on a $|t^2-\alpha^2|<t^2+\alpha^2$. Par intégration des deux fonctions logarithmes, $\Psi(\alpha)<\Phi(\alpha)$, ce qui donne $\alpha\in J_\alpha$. Pour $\alpha\ge1$, on a $\alpha\notin J_\alpha$ puisque $J_\alpha\subset ]-1,1[$. **L’ensemble demandé est $]0,1[$.**

> [!PIEGE]
> Un taux logarithmique nul laisse ouverte la limite de l’erreur elle-même. Pour décider de l’intervalle ouvert maximal, il suffit de prouver la convergence en son intérieur et d’exhiber, dans toute extension ouverte, un point de $\mathcal A$ où le taux est strictement positif.

### Q12

> [!INDICATION]
> Évaluer $Q_r$ en $k/n$ et multiplier par une puissance de $n$ pour obtenir un entier. Distinguer les fractions proches de $x_0$ et les autres.

> [!INDICATION]
> Près de $x_0$, utiliser $Q_r'(x_0)\ne0$ pour montrer que les fractions n’annulent pas $Q_r$. Relier ensuite la valeur du polynôme à la distance à sa racine.

#### Solution

L’appartenance à $\mathcal A$ suppose $x_0\in[-1,1]$. Cette hypothèse est nécessaire puisque, par exemple, $\sqrt2$ est une racine simple de $t^2-2$ et est hors de cet intervalle.

Montrons la minoration arithmétique sous les hypothèses sur $Q_r$, même pour $x_0$ quelconque. Comme $x_0$ est irrationnel, $r\ge2$. La dérivée de $Q_r$ est non nulle en $x_0$. Il existe donc $\delta>0$ tel que $Q_r'$ soit de signe constant et strict sur $[x_0-\delta,x_0+\delta]$. Dans cet intervalle, $x_0$ est l’unique zéro de $Q_r$. Posons $M=\sup_{[x_0-\delta,x_0+\delta]}|Q_r'|$.

Si $|x_0-k/n|<\delta$, l’irrationalité de $x_0$ assure $Q_r(k/n)\ne0$. Or $n^r Q_r(k/n)$ est un entier, obtenu en multipliant chaque terme du polynôme par $n^r$. Sa valeur absolue est donc au moins $1$. Le théorème des accroissements finis donne

$$
n^{-r}\le|Q_r(k/n)|
$$

$$
|Q_r(k/n)|\le M|k/n-x_0|
$$

Si $|x_0-k/n|\ge\delta$, on a directement la minoration par $\delta n^{-r}$. Ainsi, avec $C=\min(\delta,1/M)>0$,

$$
\boxed{|x_0-k/n|\ge Cn^{-r}.}
$$

**Si $x_0\in[-1,1]$, cette minoration établit $x_0\in\mathcal A$.**

> [!METHODE]
> La localisation isole la racine $x_0$ et écarte les éventuelles autres racines de $Q_r$ quand on utilise l’argument de l’entier non nul. Hors du voisinage, la distance est déjà minorée par un nombre positif indépendant de $n$.

## Bilan

Pour reconstruire la preuve du reste, partir de la différence entre la fonction et son interpolant. Ajouter un multiple du produit des distances qui annule cette différence au point d’évaluation. Les applications successives de Rolle transforment le nombre de zéros en une information sur la dérivée d’ordre $n$.

La convergence uniforme de Q5 associe une hypothèse sur les dérivées et une hypothèse sur le pas. Dans Q9–Q11, où l’erreur est connue exactement, la comparaison se fait entre les taux de deux produits. Les logarithmes établissent la convergence ou la divergence en module dès que les taux sont strictement différents. La question du signe se résout ensuite à partir des facteurs réels.

Pour s’entraîner, refaire Q2.4 en plaçant $x$ à une extrémité, puis Q3.3 en prenant $j=1$ pour vérifier le produit vide. Les questions Q4.3 et Q7.2 permettent de revoir deux usages distincts de la convergence, celui du reste de Taylor et celui d’une somme de Riemann. Reprendre enfin Q8.5 et Q10 en écrivant tous les indices sur la grille avant de passer à la limite.

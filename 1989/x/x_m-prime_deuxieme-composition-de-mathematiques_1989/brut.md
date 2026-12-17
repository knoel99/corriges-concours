# X M prime — Deuxième composition de mathématiques 1989 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures porte sur l’équation suivante, où $\lambda$ est strictement positif.

$$
f'(x)=f(\lambda x).
$$

On note $(E)$ cette équation. La partie I traite des solutions sur $\mathbb R$ lorsque $0<\lambda<1$. La partie II construit, pour ce même régime, des solutions sur $]0,+\infty[$ à partir de données fixées sur un segment. La partie III étudie le régime $\lambda>1$, puis les raccordements en zéro. Les questions principales sont numérotées en continu. Q1–Q2 correspondent aux préliminaires, Q3–Q6 à I.1–I.4, Q7–Q10 à II.1–II.4 et Q11–Q16 à III.1–III.6.

## Questions préliminaires

### Q1

#### Solution

**a.** Sur chacun des domaines $I$ autorisés, la multiplication par $\lambda$ envoie $I$ dans $I$. La fonction $f$ est continue car dérivable. Si $f$ est de classe $C^k$ sur $I$, alors $f'=f(\lambda\,\cdot)$ est de classe $C^k$ sur $I$, donc $f$ est de classe $C^{k+1}$ sur $I$. Ainsi, **$f$ est de classe $C^\infty$ sur $I$**.

**b.** La formule suivante vaut pour tout $x\in I$ et tout entier $p\geq 1$.

$$
\boxed{f^{(p)}(x)=\lambda^{p(p-1)/2}f(\lambda^p x)}
$$

Pour $p=1$, c’est $(E)$. En dérivant la formule au rang $p$, le facteur $\lambda^p$ de la dérivation composée multiplie la puissance déjà présente et $f'(\lambda^p x)$ se remplace par $f(\lambda^{p+1}x)$. Cela donne l’exposant $p(p+1)/2$.

### Q2

#### Solution

Pour $\lambda=1$, l’équation équivaut à $(e^{-x}f(x))'=0$. Sur $\mathbb R$, **les solutions sont les fonctions $x\mapsto Ce^x$, où $C\in\mathbb R$**.

## I

### Q3

#### Solution

**a.** On pose $m_n=n(n-1)/2$ pour $n\in\mathbb N$. Les coefficients de Taylor en zéro sont donnés par Q1, avec $f^{(n)}(0)=\lambda^{m_n}f(0)$. Pour $x\neq0$, soit $M_x$ le maximum de $|f|$ sur $[-|x|,|x|]$. Si $\xi$ est entre $0$ et $x$, alors $\lambda^{N+1}\xi$ appartient à ce même segment. La formule de Taylor-Lagrange donne donc

$$
\left|f(x)-f(0)\sum_{n=0}^N\lambda^{m_n}\frac{x^n}{n!}\right|\leq M_x\frac{|x|^{N+1}}{(N+1)!}.
$$

Le membre de droite tend vers zéro. Avec l’égalité immédiate en $x=0$, on obtient

$$
\boxed{f(x)=f(0)\sum_{n=0}^\infty\lambda^{m_n}\frac{x^n}{n!}}.
$$

Les valeurs absolues des termes sont majorées par $|f(0)|\,|x|^n/n!$. **Le rayon de convergence est infini.**

**b.** Soit $F(x,\lambda)$ la somme de la série avec $f(0)=1$. La dérivation terme à terme donne

$$
\partial_x F(x,\lambda)=\sum_{n=0}^{\infty}\lambda^{m_{n+1}}\frac{x^n}{n!}.
$$

Comme $m_{n+1}=m_n+n$, cette somme est $F(\lambda x,\lambda)$. La fonction $F(\cdot,\lambda)$ est donc solution et vaut $1$ en zéro. Toutes les solutions sont ses multiples, d’où **la dimension $1$**.

### Q4

#### Solution

**a.** Pour un ordre de dérivation $k\in\mathbb N$, les termes tels que $m_n<k$ ont une dérivée d’ordre $k$ nulle. Pour $m_n\geq k$, sur $|x|\leq R$ et $0<\lambda<1$, on a

$$
\left|\partial_\lambda^k\left(\lambda^{m_n}\frac{x^n}{n!}\right)\right|\leq (1+m_n)^k\frac{R^n}{n!}.
$$

Le majorant est sommable en $n$ par la règle du quotient. Les séries des dérivées de tout ordre convergent donc normalement sur ces domaines. Le théorème de dérivation terme à terme montre que **$F$ est indéfiniment dérivable par rapport à $\lambda$**.

**b.** Pour $k=0$, la convergence normale sur chaque bande $|x|\leq R$ donne la convergence uniforme au voisinage de tout point de $\mathbb R\times]0,1[$. Les termes étant continus en $(x,\lambda)$, **$F$ est continue en ce couple**.

### Q5

#### Solution

**a.** Sur $[0,+\infty[$, les termes de la série de $f$ sont positifs ou nuls. Pour $n>\alpha$, le seul terme d’ordre $n$ fournit un minorant et donne

$$
\boxed{\lim_{x\to+\infty}\frac{f(x)}{x^\alpha}=+\infty}.
$$

Prenons $\varepsilon=\beta/2$. Pour $n$ assez grand, $\lambda^{(n-1)/2}\leq\varepsilon$, d’où $\lambda^{m_n}\leq \varepsilon^n$. En séparant les premiers termes dans un polynôme $P$, on a sur $[0,+\infty[$

$$
f(x)\leq P(x)+e^{\varepsilon x}.
$$

Il vient

$$
\boxed{\lim_{x\to+\infty}\frac{f(x)}{e^{\beta x}}=0}.
$$

**b.** La positivité de $f$ sur $[0,+\infty[$, l’équation $(E)$ et la formule de Q1 donnent $f'>0$ et $f''>0$ sur cette demi-droite. De plus, $f'(x)=f(\lambda x)$ tend vers $+\infty$. Comme $f(x)/x$ tend vers $+\infty$, **le graphe présente une branche parabolique de direction verticale, strictement croissante et strictement convexe**.

### Q6

#### Solution

Si les zéros étaient bornés à gauche, $f$ serait de signe strictement constant sur une demi-droite à gauche. En changeant $f$ en $-f$ au besoin, supposons-la strictement positive sur cette demi-droite. Alors $f'(u)=f(\lambda u)>0$ pour $u$ suffisamment négatif. Pour $x$ assez négatif et $t\in[x/\lambda,x]$, on a $\lambda t\in[x,\lambda x]$ dans la zone de croissance. D’où $f(\lambda t)\geq f(x)$ et

$$
f(x)-f(x/\lambda)\geq (x-x/\lambda)f(x).
$$

Comme $f(x/\lambda)>0$, cela impose $x-x/\lambda<1$, alors que $x-x/\lambda$ tend vers $+\infty$ lorsque $x$ tend vers $-\infty$. **Il existe donc des zéros de $f$ arbitrairement loin vers $-\infty$.**

## II

### Q7

#### Solution

Pour décrire le facteur exponentiel, posons $u=\lambda a$, $v=a$ et $c=1/(v-u)$. À l’intérieur de $[u,v]$, on a

$$
\exp\!\left(\frac{1}{(x-v)(x-u)}\right)=e^{-c/(x-u)}e^{-c/(v-x)}.
$$

Pour $s>0$, chaque dérivée de $e^{-c/s}$ est le produit de cette exponentielle par un polynôme en $1/s$, comme on le vérifie par récurrence. Ces produits et leurs quotients par $s$ tendent vers zéro lorsque $s$ tend vers $0^+$. Le prolongement par zéro pour $s\leq0$ est donc $C^\infty$ et toutes ses dérivées y valent zéro en $s=0$. La formule de Leibniz appliquée avec $\varphi_1$ donne, pour tout $p\geq 0$,

$$
\boxed{\varphi^{(p)}((\lambda a)^+)=0}
$$

$$
\boxed{\varphi^{(p)}(a^-)=0}.
$$

### Q8

#### Solution

**a.** Sur $J_n=[\lambda^{n+1}a,\lambda^n a]$ pour $n\geq0$, l’identité $g(x)=g'(x/\lambda)$ impose par récurrence

$$
\boxed{g(x)=\lambda^{-n(n-1)/2}\,\varphi^{(n)}(x/\lambda^n)}.
$$

En effet, passer de $J_n$ à $J_{n+1}$ dérive l’expression du rang $n$, ce qui ajoute le facteur $\lambda^{-n}$, puis remplace $x$ par $x/\lambda$. Par Q7, toutes les dérivées aux deux bouts de chaque $J_n$ sont nulles. Les expressions se raccordent en classe $C^\infty$ et l’identité de construction donne $(E)$ sur $]0,a[$.

Pour prolonger vers la droite, posons $b_j=\lambda^{-j}a$. Dès que $g$ est connue jusqu’à $b_j$, on pose sur $[b_j,b_{j+1}]$

$$
g(x)=g(b_j)+\int_{b_j}^x g(\lambda t)\,dt.
$$

L’argument $\lambda t$ parcourt l’intervalle précédent, avec $J_0$ pour la première étape. La valeur est raccordée par la formule. Pour tout ordre $p+1$, la dérivée du morceau de droite en $b_j$ vaut $\lambda^p g^{(p)}(\lambda b_j)$. En $b_0=a$, ce nombre est nul par Q7 et coïncide avec la dérivée du morceau initial. Pour $j\geq1$, l’équation sur le morceau de gauche donne la même valeur, car le raccord en $\lambda b_j=b_{j-1}$ est déjà établi. La récurrence construit ainsi **une unique solution sur $]0,+\infty[$ de restriction $\varphi$**.

**b.** Les choix $\varphi_1(x)=x^k$ pour $k\in\mathbb N$ donnent des restrictions linéairement indépendantes. En effet, sur $]\lambda a,a[$, on divise toute combinaison linéaire nulle par le facteur exponentiel strictement positif et on obtient un polynôme nul sur un intervalle. Les solutions correspondantes sont donc linéairement indépendantes. **L’espace des solutions est de dimension infinie.**

### Q9

#### Solution

**a.** La construction de Q8 donne $g(\lambda^n a)=0$ pour tout $n\geq0$. **Ces zéros tendent vers zéro.**

**b.** Les zéros excluent une limite infinie et imposeraient la valeur zéro à une éventuelle limite finie. Si cette limite existait, en posant $g(0)=0$ et en intégrant $(E)$, on aurait pour $x\geq0$

$$
g(x)=\int_0^x g(\lambda t)\,dt.
$$

Pour $0<b<\min(1,a)$, posons $M_b=\max_{[0,b]}|g|$. Comme $\lambda t$ reste dans $[0,b]$ pour $t\in[0,b]$, on aurait $M_b\leq bM_b$. Ainsi, $g$ serait nulle sur $[0,b]$. Son annulation sur $[0,b]$ impose $g'=0$ sur $]0,b/\lambda[$ par $(E)$, puis $g=0$ sur $[0,b/\lambda]$. En itérant, $g$ serait identiquement nulle, ce qui contredit $\varphi\not\equiv0$. **$g$ n’a pas de limite en zéro.**

**c.** Si $g$ était bornée sur $]0,a]$, alors $g'(x)=g(\lambda x)$ le serait également. L’inégalité des accroissements finis entraînerait l’existence d’une limite finie en zéro. D’après **b**, **$g$ n’est pas bornée sur $]0,a]$**.

**d.** Soit $A_n=\max_{J_n}|g|$ et $L=(1-\lambda)a$. Sur $J_n$, l’équation entraîne $|g'|\leq A_{n+1}$. Les deux valeurs de $g$ aux bouts de $J_n$ étant nulles, on intègre depuis le bout le plus proche de $x$. Il vient

$$
A_n\leq \tfrac{L}{2}\lambda^n A_{n+1}.
$$

Comme $A_0>0$, la récurrence donne pour $n\geq1$

$$
A_n\geq A_0\left(\frac{2}{L}\right)^n\lambda^{-n(n-1)/2}.
$$

Ainsi, **$A_n$ est strictement croissante à partir d’un certain rang et tend vers $+\infty$**. En prenant la racine $n$-ième du minorant, on obtient également

$$
\boxed{\lim_{n\to\infty}\sqrt[n]{A_n}=+\infty}.
$$

### Q10

#### Solution

**a.** Le prolongement intégral de Q8 conserve par récurrence la positivité au sens large de $g$ et assure sa croissance sur $[a,+\infty[$. De plus,

$$
g(a/\lambda)=\frac1\lambda\int_{\lambda a}^{a}\varphi(u)\,du.
$$

Cette valeur est strictement positive car $\varphi$ est continue, positive ou nulle, et non identiquement nulle. Pour $x\geq\lambda^{-3}a$, on a $\lambda^2x\geq a/\lambda$ et $\lambda^3x\geq a$. Ainsi, $g''(x)=\lambda g(\lambda^2x)>0$ et $g'''(x)=\lambda^3g(\lambda^3x)\geq0$. **$g''$ est strictement positive et croissante au sens large sur $[\lambda^{-3}a,+\infty[$.**

**b.** Sur cette demi-droite, $g''$ est minorée par la constante strictement positive $g''(\lambda^{-3}a)$. Par deux intégrations, $g'$ puis $g$ tendent vers $+\infty$, et $g(x)/x$ tend aussi vers $+\infty$. **Le graphe a une branche parabolique de direction verticale.**

On peut préciser l’ordre de croissance. Sur $[a/\lambda,a/\lambda^2]$, $g$ et la solution normalisée $F(\cdot,\lambda)$ de I sont strictement positives. Il existe deux constantes $c,C>0$ telles que $cF\leq g\leq CF$ sur ce segment. L’intégration de $(E)$ sur les segments suivants propage ces deux inégalités. Les comparaisons de I.3 s’appliquent donc à $g$ au voisinage de $+\infty$.

## III

### Q11

#### Solution

On suppose que $h$ ne s’annule plus à partir d’un certain point. Quitte à remplacer $h$ par $-h$, supposons $h>0$ à partir de ce point. L’équation donne alors $h'>0$ pour $x$ assez grand. Pour $t\in[x/\lambda,x]$ avec $x$ assez grand, $\lambda t$ appartient à $[x,\lambda x]$, donc $h(\lambda t)\geq h(x)$. Il vient

$$
h(x)-h(x/\lambda)\geq (1-\lambda^{-1})x h(x).
$$

Comme $h(x/\lambda)>0$, on déduit $(1-\lambda^{-1})x<1$, impossible pour $x$ arbitrairement grand. **Toute solution $h$ admet des zéros arbitrairement grands.**

### Q12

#### Solution

**a.** Posons $b_n=a\lambda^{-n}$ et $J_n=[b_{n+1},b_n]$ pour $n\geq-1$. Notons $M_n=\max_{J_n}|h|$, de sorte que $J_{-1}=[a,\lambda a]$ et $M_{-1}=M$. Pour $x\in J_n$ avec $n\geq 0$,

$$
h(x)=h(b_n)-\int_x^{b_n}h(\lambda t)\,dt.
$$

Le point $b_n$ et les arguments $\lambda t$ appartiennent à $J_{n-1}$. La longueur de $J_n$ est $Ka\lambda^{-n}$, où $K=1-\lambda^{-1}$. Ainsi $M_n\leq (1+Ka\lambda^{-n})M_{n-1}$, puis

$$
\boxed{|h(x)|\leq M\prod_{p=0}^{n}(1+Ka\lambda^{-p})}
$$

pour tout $x\in J_n$.

**b.** Par $1+u\leq e^u$ et la somme géométrique,

$$
\prod_{p=0}^{n}(1+Ka\lambda^{-p})\leq \exp\!\big(a(1-\lambda^{-n-1})\big).
$$

Donc **$|h(x)|\leq Me^a$ sur $]0,a]$**.

**c.** Pour $0<x\leq a/\lambda$, l’équation donne $|h'(x)|\leq Me^a$. L’inégalité des accroissements finis montre que les valeurs de $h$ satisfont le critère de Cauchy en $0^+$. On note $\ell$ la limite finie obtenue. Pour $p\geq1$, Q1 donne

$$
\boxed{\lim_{x\to0^+}h^{(p)}(x)=\lambda^{p(p-1)/2}\ell}.
$$

### Q13

#### Solution

Pour $a'<0$, posons $b=-a'>0$, $r(t)=k(-t)$ pour $t>0$ et $M'=\max_{[\lambda a',a']}|k|$. L’équation devient $r'(t)=-r(\lambda t)$. Le signe disparaît dans la majoration par valeurs absolues de III.2 appliquée à $r$ et à $b$. Pour tout $n\geq0$ et tout $x\in[\lambda^{-n}a',\lambda^{-n-1}a']$,

$$
\boxed{|k(x)|\leq M'\prod_{p=0}^{n}(1+K|a'|\lambda^{-p})}.
$$

On en déduit **$|k(x)|\leq M'e^{|a'|}$ sur $[a',0[$**. L’équation borne $k'$ sur $[a'/\lambda,0[$, ce qui donne une limite finie $\ell_-$ pour $k$ en $0^-$. En appliquant Q1 directement à $k$, on trouve pour $p\geq1$

$$
\boxed{\lim_{x\to0^-}k^{(p)}(x)=\lambda^{p(p-1)/2}\ell_-}.
$$

### Q14

#### Solution

**a.** Posons

$$
B=\int_a^{\lambda a}\varphi(t)\,dt.
$$

On a $B>0$. Par le calcul de Q7 appliqué à $[a,\lambda a]$, $\varphi$ et toutes ses dérivées s’annulent aux deux bouts du segment. Comme $\psi(x)=\int_x^{\lambda a}\varphi(t)\,dt$, on a

$$
\boxed{\psi(a)=B}
$$

$$
\boxed{\psi(\lambda a)=0}.
$$

Pour tout $p\geq1$, $\psi^{(p)}=-\varphi^{(p-1)}$. Ainsi, **toutes les dérivées d’ordre strictement positif valent zéro à droite en $a$ et à gauche en $\lambda a$**.

**b.** À partir de $\psi$ sur $[a,\lambda a]$, on prolonge à droite par $h_1(x)=h_1'(x/\lambda)$ sur chaque nouveau segment $[\lambda^j a,\lambda^{j+1}a]$ pour $j\geq1$. À gauche, à partir de $b_n=\lambda^{-n}a$, on pose sur $[b_{n+1},b_n]$

$$
h_1(x)=h_1(b_n)-\int_x^{b_n}h_1(\lambda t)\,dt.
$$

Au premier raccord de droite, la condition à l’ordre $p$ est $\psi^{(p)}(\lambda a)=\lambda^{-p}\psi^{(p+1)}(a)$. Au premier raccord de gauche, la valeur est fixée par l’intégrale et la condition à l’ordre $p+1$ est la même, réécrite. Ces conditions sont satisfaites pour tout $p\geq0$ par **a**. Les égalités aux raccords suivants se déduisent par dérivation à droite et par l’équation à gauche, à partir des raccords déjà établis. Les formules assurent $(E)$ sur chaque morceau puis aux raccords par continuité. **On obtient une unique solution $h_1$ sur $]0,+\infty[$ de restriction $\psi$.**

**c.** Sur le segment initial, $0\leq h_1\leq B$. Supposons cette borne valable sur le segment précédent en se rapprochant de zéro. Dans la formule intégrale de **b**, l’intégrande est alors compris entre $0$ et $B$. Il vient, pour $x\in J_n=[b_{n+1},b_n]$,

$$
h_1(x)-h_1(b_n)\geq -BKa\lambda^{-n}.
$$

De plus, $h_1(x)\leq h_1(b_n)$. En cumulant depuis $a$, on obtient

$$
\boxed{h_1(x)-h_1(a)\geq -BKa\sum_{p=0}^{n}\lambda^{-p}}.
$$

La somme multipliée par $Ka$ vaut $a(1-\lambda^{-n-1})$. Puisque $a<1$, ce minorant donne $h_1(x)\geq B(1-a)>0$, ce qui valide la récurrence avec $h_1(x)\leq B$. Par III.2.c,

$$
\boxed{\lim_{x\to0^+}h_1(x)\geq B(1-a)}.
$$

La limite est donc strictement positive.

### Q15

#### Solution

**a.** Ici $\lambda=2$, $a=1/2$ et $B=1$. Le produit $(x-1)(x-1/2)$ est invariant sous $x\mapsto 3/2-x$. Comme $\varphi_1$ est constante, $\varphi$ est symétrique sous cette réflexion. Le changement de variable dans l’intégrale de $\varphi$ donne

$$
\psi(x)+\psi(3/2-x)=1.
$$

**Le graphe de $\psi$ est symétrique par rapport au point $(3/4,1/2)$.**

**b.** Les intégrales de $\psi(x)$ et de $\psi(3/2-x)$ sur $[1/2,1]$ sont égales. En intégrant l’identité de **a**, leur somme vaut $1/2$. Ainsi,

$$
\boxed{\int_{1/2}^1\psi(x)\,dx=\frac14}.
$$

**c.** La positivité de $h_1$ sur $]0,1/2]$ vient de III.4.c. Sur $[1/2,1[$, on a $\psi>0$ car $\varphi>0$ à l’intérieur de $[1/2,1]$. Ainsi $h_1'(x)=h_1(2x)>0$ sur $]0,1/2[$. Sur $]1/2,1[$, on a $h_1'=-\varphi<0$. **Le maximum est $(1/2,1)$ et le minimum sur $]0,1]$ est $(1,0)$.** Les tangentes en ces deux points sont horizontales.

Sur $]0,1/4[$, $h_1''(x)=2h_1(4x)>0$. Sur $]1/4,1/2[$, $h_1''(x)=-2\varphi(2x)<0$. Sur $]1/2,1[$, on a $h_1''=-\varphi'$. La dérivée du produit $(x-1)(x-1/2)$ est $2x-3/2$, et la dérivée de son inverse est de signe opposé. Donc $\varphi'$ est strictement positive avant $3/4$ et strictement négative après $3/4$. Il s’ensuit que **le graphe est convexe sur $]0,1/4]$ et $[3/4,1]$, concave sur $[1/4,3/4]$**. L’annulation de $h_1''$ en $1/2$ ne change pas le sens de la convexité.

La symétrie donne $h_1(3/4)=1/2$. En intégrant $(E)$ entre $1/4$ et $1/2$, puis en utilisant **b**, on trouve

$$
h_1(1/4)=1-\frac12\int_{1/2}^{1}\psi(u)\,du.
$$

Ainsi, **les points d’inflexion sont $(1/4,7/8)$ et $(3/4,1/2)$**. La pente au premier vaut

$$
\boxed{h_1'(1/4)=1}.
$$

Le tableau donne les points et le sens de chaque arc du tracé. La valeur $\ell$ en zéro désigne la limite, calculée en **d** sous forme d’encadrement.

| Abscisse | $0^+$ | $1/4$ | $1/2$ | $3/4$ | $1$ |
| --- | --- | --- | --- | --- | --- |
| Ordonnée | $\ell$ | $7/8$ | $1$ | $1/2$ | $0$ |
| Arc jusqu’au point suivant | Croissant, convexe | Croissant, concave | Décroissant, concave | Décroissant, convexe | |

Voici un croquis de la courbe sous forme de points. Les astérisques repèrent les extrema et les points d’inflexion. Le cercle vide marque la limite en zéro. Les pentes se lisent dans les calculs ci-dessus.

~~~text
  y
  1 |                    ........*..........
    |                 ....                 ..
7/8 |              *...                     .
    |           ....                        ..
    |        ....                            .
    |     ....                               ..
    | .....                                   .
    |o.                                       .
    |                                         ..
    |                                          .
1/2 |                                          *
    |                                          .
    |                                          ..
    |                                           .
    |                                           .
    |                                           ..
    |                                            .
    |                                            ..
    |                                             .
    |                                             ..
  0 +----------------------------------------------..........* x
     0            1/4           1/2           3/4           1
~~~

**d.** Notons $\ell=h_1(0)$ la valeur du prolongement continu. Cette valeur est strictement positive. D’après $(E)$, $h_1'$ tend vers $\ell$ en $0^+$. Par le théorème des accroissements finis, la dérivée à droite du prolongement vaut $\ell$. La tangente a pour équation $y=\ell(1+x)$ et **coupe l’axe des abscisses en $(-1,0)$**.

En intégrant $h_1'(t)=h_1(2t)$ pour $0\leq t\leq 1/4$, on obtient

$$
\frac78-\ell=\int_0^{1/4} h_1(2t)\,dt.
$$

Comme $h_1$ est croissante sur $[0,1/2]$, l’intégrande est compris entre $\ell$ et $1$. Il vient $\frac78-\ell\leq\frac14$ et $\frac78-\ell\geq\ell/4$. Ces deux inégalités donnent respectivement les bornes $5/8$ et $7/10$, soit

$$
\boxed{h_1(0)\in[0{,}625\,;\,0{,}7]}.
$$

La largeur de l’encadrement est $0{,}075$.

### Q16

#### Solution

**a.** Pour construire des solutions à gauche, on pose $r(t)=k(-t)$ pour $t>0$. L’équation est alors $r'(t)=-r(\lambda t)$. Partons d’une fonction $\eta$ de classe $C^\infty$ sur $[a,\lambda a]$, non nulle et dont les valeurs et les dérivées de tout ordre sont nulles aux deux bouts, par exemple $\varphi$ de III.4. En reprenant la récurrence de III.4.b, on prolonge à droite par $r(t)=-r'(t/\lambda)$ et à gauche depuis chaque extrémité $b_n$ par

$$
r(t)=r(b_n)+\int_t^{b_n}r(\lambda u)\,du.
$$

Les raccords initiaux tiennent par annulation des dérivées aux deux bouts et se propagent, comme en III.4.b, avec le signe de la nouvelle équation. On obtient ainsi une solution non nulle $k(x)=r(-x)$ sur $]-\infty,0[$.

Plus généralement, toute solution $k$ sur cette demi-droite admet une limite $\ell_-$ en $0^-$ par III.3. Prenons une solution $h_1$ de III.4 avec $a<1$ et notons $L>0$ sa limite en $0^+$. En posant $f=k$ à gauche, $f=(\ell_-/L)h_1$ à droite et $f(0)=\ell_-$, on obtient une fonction continue. Ses dérivées sur les deux demi-droites tendent vers $\ell_-$ en zéro. Le théorème des accroissements finis donne alors $f'(0)=\ell_-$, ce qui est précisément $(E)$ en zéro. **Toute solution $k$ se prolonge donc à $\mathbb R$.**

**b.** On peut choisir, dans la construction de **a**, des profils $\eta_j(t)=t^j\varphi(t)$ pour $j\in\mathbb N$ avec $\varphi$ strictement positive à l’intérieur. Une combinaison linéaire de leurs prolongements globaux ne peut être nulle que si les profils ont une combinaison nulle. En divisant par $\varphi$ sur l’intervalle ouvert, on obtient un polynôme identiquement nul. **L’espace des solutions sur $\mathbb R$ est de dimension infinie.**

**c.** Si $f(0)\neq0$, la formule de Q1 impose les coefficients $\lambda^{n(n-1)/2}f(0)/n!$ à un éventuel développement en série entière. Pour $x\neq0$, le rapport des valeurs absolues de deux termes consécutifs vaut $|x|\lambda^n/(n+1)$ et tend vers $+\infty$. Le rayon de la série de Taylor est donc nul.

Si $f(0)=0$, toutes les dérivées en zéro sont nulles. Un développement en série entière donnerait alors $f=0$ sur $]-\delta,\delta[$ pour un certain $\delta>0$. L’identité $f(y)=f'(y/\lambda)$ propagerait la nullité à $]-\lambda\delta,\lambda\delta[$, puis à $\mathbb R$ par itération. **Aucune solution globale non identiquement nulle n’est développable en série entière au voisinage de zéro.**

## Bilan

Pour $0<\lambda<1$, les solutions globales sont développables en série entière sur $\mathbb R$ et déterminées par leur valeur en zéro. Le choix de profils sur un segment donne une infinité de solutions sur la demi-droite positive, avec accumulation de zéros et absence de borne en zéro pour les profils étudiés. Pour $\lambda>1$, les limites des solutions et de leurs dérivées en zéro permettent des raccordements globaux. L’espace obtenu est de dimension infinie et ses solutions non nulles ne sont pas analytiques en zéro.

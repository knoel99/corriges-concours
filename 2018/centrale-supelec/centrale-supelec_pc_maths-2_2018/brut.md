# Centrale-Supélec PC — Maths 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrices autorisées. Les 35 questions relient trois propriétés de la fonction zêta : la convergence de sa série de définition, son intervention dans les coefficients de Taylor d’une fonction $f$, et son rôle de normalisation dans une loi de probabilité sur les entiers strictement positifs.

## Partie I — Fonction zêta

### Q1
#### Solution

La série de Riemann $\sum_{n\ge1}n^{-x}$ converge si et seulement si $x>1$. Ainsi,

$$\boxed{\mathcal D_\zeta=]1,+\infty[}$$

### Q2
#### Solution

Pour tout $a>1$ et tout $x\ge a$, on a $0<n^{-x}\le n^{-a}$. La série majorante converge. La série définissant $\zeta$ converge donc normalement sur $[a,+\infty[$ et ses termes sont continus. Tout point de $\mathcal D_\zeta$ étant intérieur à un tel intervalle, **$\zeta$ est continue sur $\mathcal D_\zeta$.**

### Q3
#### Solution

Si $1<x<y$, toutes les différences $n^{-x}-n^{-y}$ sont positives ou nulles. Celle d’indice 2 donne

$$\zeta(x)-\zeta(y)\ge 2^{-x}-2^{-y}>0.$$

Ainsi, **$\zeta$ est strictement décroissante.**

### Q4
#### Solution

Le premier terme de la série vaut 1 et tous les suivants sont positifs. Décroissante et minorée par 1, **$\zeta$ admet en $+\infty$ une limite finie, supérieure ou égale à 1.**

### Q5
#### Solution

Pour $x>1$, la fonction $t\mapsto t^{-x}$ est décroissante sur $]0,+\infty[$. Elle est majorée par $n^{-x}$ sur $[n,n+1]$ et minorée par $n^{-x}$ sur $[n-1,n]$. Ces intervalles étant de longueur 1, pour $n\ge2$,

$$\boxed{\int_n^{n+1}\frac{\mathrm dt}{t^x}\le\frac1{n^x}\le\int_{n-1}^{n}\frac{\mathrm dt}{t^x}}$$

### Q6
#### Solution

Sommons l’encadrement de Q5 pour $2\le n\le N$, puis faisons tendre $N$ vers l’infini :

$$\int_2^\infty t^{-x}\,\mathrm dt\le \zeta(x)-1\le\int_1^\infty t^{-x}\,\mathrm dt.$$

Pour $b>0$, l’intégrale de $t^{-x}$ de $b$ à l’infini vaut $b^{1-x}/(x-1)$. Par conséquent,

$$\boxed{1+\frac1{(x-1)2^{x-1}}\le\zeta(x)\le1+\frac1{x-1}}$$

### Q7
#### Solution

Lorsque $x\to1^+$, le minorant de Q6 tend vers $+\infty$, puisque $2^{x-1}\to1$. Donc

$$\boxed{\lim_{x\to1^+}\zeta(x)=+\infty}$$

### Q8
#### Solution

L’inégalité $0\le\zeta(x)-1\le 1/(x-1)$ donne

$$\boxed{\lim_{x\to+\infty}\zeta(x)=1}$$

### Q9
#### Solution

La courbe est formée d’**une branche strictement décroissante**, dans la région $x>1$, $y>1$. Elle admet **l’asymptote verticale $x=1$** et **l’asymptote horizontale $y=1$**, approchée par-dessus en $+\infty$. La branche est strictement convexe : le terme $2^{-x}$ est strictement convexe et la somme des autres termes est convexe, par passage à la limite dans l’inégalité de convexité des sommes partielles.

## Partie II — Étude d’une fonction définie par une somme

### II.A – Ensemble de définition et variations

### Q10
#### Solution

Les entiers $-1,-2,\ldots$ sont exclus par les dénominateurs. Pour tout autre réel $x$, le terme général s’écrit

$$u_n(x)=\frac1{n+x}-\frac1n=-\frac{x}{n(n+x)}.$$

À $x$ fixé, il est en $O(n^{-2})$. Il y a convergence absolue, d’où

$$\boxed{\mathcal D_f=\mathbb R\setminus\{-1,-2,-3,\ldots\}}$$

### Q11
#### Solution

Soit $K$ un segment inclus dans $\mathcal D_f$ et soit $M=\max_{x\in K}|x|$. Pour $n>2M$, on a $|n+x|\ge n/2$ sur $K$, d’où $|u_n(x)|\le 2M/n^2$. La série de fonctions continues converge normalement sur $K$. Ainsi, **$f$ est continue sur $\mathcal D_f$.**

Sur chaque intervalle du domaine, chaque $u_n$ est strictement décroissante, car $u_n'(x)=-1/(n+x)^2<0$. Pour deux points ordonnés de cet intervalle, les différences des termes sont toutes de même signe strict, donc leur somme aussi. Ainsi, **$f$ est strictement décroissante sur $]-1,+\infty[$ et sur chaque $]-k-1,-k[$, pour $k\ge1$.**

### II.B – Équivalents

### Q12
#### Solution

Notons $H_k=\sum_{j=1}^k1/j$. Par décalage des indices,

$$\sum_{n=1}^N\left(\frac1{n+k}-\frac1n\right)=\sum_{j=1}^k\frac1{N+j}-H_k.$$

La première somme du membre de droite tend vers zéro à $k$ fixé. Ainsi,

$$\boxed{f(k)=-H_k}$$

### Q13
#### Solution

Posons $m=\lfloor x\rfloor$ pour $x\ge1$. La décroissance de $f$ et Q12 donnent

$$H_m\le -f(x)\le H_{m+1}.$$

La comparaison avec l’intégrale de $1/t$ donne $\ln(m+1)\le H_m\le1+\ln m$. Comme $m\le x<m+1$, les deux bornes de $-f(x)$ sont équivalentes à $\ln x$. Ainsi,

$$\boxed{f(x)\underset{x\to+\infty}{\sim}-\ln x}$$

### Q14
#### Solution

Si $x+k=-j$ avec $j\ge1$ entier, alors $x=-(j+k)$, ce qui contredit $x\in\mathcal D_f$. Ainsi $x+k\in\mathcal D_f$. En soustrayant les sommes partielles de même rang, on trouve

$$\sum_{n=1}^N\left(\frac1{n+x+k}-\frac1{n+x}\right)=\sum_{j=1}^k\frac1{N+x+j}-\sum_{j=1}^k\frac1{x+j}.$$

La première somme à droite tend vers zéro. Il reste

$$\boxed{f(x+k)-f(x)=-\sum_{j=1}^k\frac1{x+j}}$$

### Q15
#### Solution

Dans l’expression $f(x)=f(x+k)+\sum_{j=1}^k1/(x+j)$, on a $f(x+k)\to f(0)=0$ lorsque $x\to-k$. Les termes d’indice $j<k$ ont une limite finie. Par conséquent,

$$\boxed{f(x)\underset{x\to-k}{\sim}\frac1{x+k}}$$

La limite **à droite est $+\infty$**, celle **à gauche est $-\infty$**.

### II.C – Série entière

### Q16
#### Solution

La valeur absolue du coefficient de $x^k$ est $\zeta(k+1)$, qui tend vers 1 et est majorée par $\zeta(2)$. Pour $|x|<1$, la série converge absolument par comparaison géométrique. Pour $|x|\ge1$, son terme général ne tend pas vers zéro. Ainsi, **$R=1$, avec divergence en $-1$ et en $1$.**

### Q17
#### Solution

Pour $k\ge1$, les termes sont de classe $\mathcal C^\infty$ sur $\mathcal D_f$, avec

$$u_n^{(k)}(x)=\frac{(-1)^k k!}{(n+x)^{k+1}}.$$

Sur le segment $K$ de Q11, pour $n>2M$, la valeur absolue de cette dérivée est majorée par $k!2^{k+1}/n^{k+1}$. À chaque ordre $k\ge1$, la série des dérivées converge donc normalement sur tout segment du domaine. Le théorème de dérivation terme à terme, appliqué successivement, donne **$f\in\mathcal C^\infty(\mathcal D_f)$** et

$$\boxed{f^{(k)}(x)=(-1)^k k!\sum_{n=1}^\infty\frac1{(n+x)^{k+1}}}$$

### Q18
#### Solution

Pour $-1<x<1$, tous les $n+x$ sont positifs. Pour $n\ge2$ et $k\ge1$, on a $(n+x)^{-(k+1)}\le(n-1)^{-2}$, car $n+x>n-1\ge1$. En isolant $n=1$ dans Q17,

$$\boxed{|f^{(k)}(x)|\le k!\left(\zeta(2)+\frac1{(1+x)^{k+1}}\right)}$$

La constante $A=\zeta(2)$ convient.

### Q19
#### Solution

Posons $h(x)=(1+x)^{-1}-1$ et $g=f-h$. La majoration de la queue de série en Q18 donne $|g^{(k)}(t)|\le k!A$ sur $]-1,1[$. L’inégalité de Taylor-Lagrange en 0 donne, pour $|x|<1$,

$$\left|g(x)-\sum_{k=0}^N\frac{g^{(k)}(0)}{k!}x^k\right|\le A|x|^{N+1}.$$

Le reste tend vers zéro. Or $g(0)=0$ et, pour $k\ge1$, on a $g^{(k)}(0)/k!=(-1)^k(\zeta(k+1)-1)$. En ajoutant la série géométrique de $h$, dont le coefficient à l’ordre $k\ge1$ est $(-1)^k$, on obtient

$$\boxed{f(x)=\sum_{k=1}^\infty(-1)^k\zeta(k+1)x^k\qquad(-1<x<1)}$$

### II.D – Intégrales

### Q20
#### Solution

En $1$, le quotient $(t^x-1)/(1-t)$ tend vers $-x$. En $0$, il tend vers $-1$ si $x>0$ et il est identiquement nul si $x=0$. Si $x<0$, il est équivalent à $t^x$ en $0$, intégrable si et seulement si $x>-1$. Ainsi, **l’intégrale converge exactement pour $x\in]-1,+\infty[$**, et la convergence est absolue.

### Q21
#### Solution

Pour $x>-1$ et $0<t<1$, les fonctions $(t^x-1)\sum_{n=0}^{N-1}t^n$ convergent vers $(t^x-1)/(1-t)$. Elles sont dominées en valeur absolue par $|t^x-1|/(1-t)$, intégrable d’après Q20. Par convergence dominée,

$$
\begin{aligned}
\int_0^1\frac{t^x-1}{1-t}\,\mathrm dt
&=\lim_{N\to\infty}\sum_{n=0}^{N-1}\int_0^1(t^{n+x}-t^n)\,\mathrm dt\\
&=\lim_{N\to\infty}\sum_{n=0}^{N-1}\left(\frac1{n+x+1}-\frac1{n+1}\right)\\
&=f(x).
\end{aligned}
$$

### Q22
#### Solution

Au voisinage de $x=0$, on peut dériver l’intégrale de Q21 à tout ordre. En effet, pour $|x|\le1/2$ et $j\ge1$, la dérivée d’ordre $j$ de l’intégrande est majorée en valeur absolue par

$$\frac{t^{-1/2}|\ln t|^j}{1-t}.$$

Ce majorant est intégrable : il est en $O(t^{-3/4})$ en $0$ et en $O((1-t)^{j-1})$ en $1$. En dérivant $k$ fois et en évaluant en $0$, puis en identifiant avec Q17, on trouve

$$\boxed{\zeta(k+1)=\frac1{k!}\int_0^1\frac{(-\ln t)^k}{1-t}\,\mathrm dt\qquad(k\ge1)}$$

### Q23
#### Solution

Le changement de variable $t=e^{-u}$ dans Q22 transforme $\mathrm dt/(1-t)$ en $-\mathrm du/(e^u-1)$ et renverse les bornes. Ainsi,

$$\boxed{\zeta(k+1)=\frac1{k!}\int_0^\infty\frac{u^k}{e^u-1}\,\mathrm du\qquad(k\ge1)}$$

## Partie III — Probabilités

On écrit $a\mid X$ pour l’événement $\{X\in a\mathbb N^*\}$.

### III.A – Loi zêta

### Q24
#### Solution

Pour $x>1$, les masses $1/(\zeta(x)n^x)$ sont positives et leur somme vaut 1 par définition de $\zeta(x)$. **Elles définissent une loi de probabilité sur $\mathbb N^*$.** On peut prendre pour $X$ l’identité de $\mathbb N^*$ muni de cette loi.

### Q25
#### Solution

Par positivité, l’espérance est finie si et seulement si $\sum_{n\ge1}n^{1-x}$ converge, soit **si et seulement si $x>2$**. Dans ce cas,

$$\boxed{\mathbb E(X)=\frac{\zeta(x-1)}{\zeta(x)}}$$

### Q26
#### Solution

Pour $k\in\mathbb N$, le terme d’indice $n$ du moment d’ordre $k$ est $n^{k-x}/\zeta(x)$. Le critère de Riemann donne la condition nécessaire et suffisante **$x>k+1$**, et alors

$$\boxed{\mathbb E(X^k)=\frac{\zeta(x-k)}{\zeta(x)}}$$

Pour $k=0$, ce moment vaut 1 pour tout $x>1$.

### Q27
#### Solution

La variance est finie si et seulement si $x>3$. Dans ce cas, la formule de la variance donne

$$\boxed{\operatorname{Var}(X)=\frac{\zeta(x-2)}{\zeta(x)}-\left(\frac{\zeta(x-1)}{\zeta(x)}\right)^2}$$

Pour $2<x\le3$, l’espérance existe mais le moment centré d’ordre 2 est infini. Pour $1<x\le2$, l’espérance n’est pas finie.

### Q28
#### Solution

En sommant sur les multiples de $a$, il vient

$$
\begin{aligned}
\mathbb P(a\mid X)
&=\frac1{\zeta(x)}\sum_{j=1}^\infty(aj)^{-x}\\
&=\boxed{a^{-x}}.
\end{aligned}
$$

### III.B – Mutuelle indépendance

### Q29
#### Solution

Pour toute partie non vide $I$ de $\{1,\ldots,n\}$, les $q_i$ étant premiers distincts, leur divisibilité simultanée équivaut à celle de leur produit. Ainsi,

$$
\begin{aligned}
\mathbb P\left(\bigcap_{i\in I}\{q_i\mid X\}\right)
&=\left(\prod_{i\in I}q_i\right)^{-x}\\
&=\prod_{i\in I}\mathbb P(q_i\mid X).
\end{aligned}
$$

C’est la **mutuelle indépendance** des événements considérés.

### Q30
#### Solution

Les événements $B_n$ décroissent et leur intersection est $\{X=1\}$, car tout entier au moins égal à 2 admet un diviseur premier. Par continuité décroissante, $\mathbb P(B_n)\to\mathbb P(X=1)$. D’autre part, l’indépendance des complémentaires donne $\mathbb P(B_n)=\prod_{k=1}^n(1-p_k^{-x})$. On en déduit

$$\boxed{\frac1{\zeta(x)}=\lim_{n\to\infty}\prod_{k=1}^n(1-p_k^{-x})\qquad(x>1)}$$

### III.C – Deux variables indépendantes suivant une loi zêta

### Q31
#### Solution

Posons $D_k=\{p_k\mid X\}\cap\{p_k\mid Y\}$. Alors $C_n=\bigcap_{k=1}^n D_k^c$ et **$A=\bigcap_{n\ge1}C_n$**. Pour une partie finie non vide $I$, posons $d=\prod_{k\in I}p_k$. Par indépendance de $X$ et $Y$,

$$
\begin{aligned}
\mathbb P\left(\bigcap_{k\in I}D_k\right)
&=\mathbb P(d\mid X)\mathbb P(d\mid Y)\\
&=d^{-2x}\\
&=\prod_{k\in I}p_k^{-2x}.
\end{aligned}
$$

Le cas d’un singleton donne $\mathbb P(D_k)=p_k^{-2x}$ : les $D_k$ sont donc mutuellement indépendants dans toute famille finie. Il en va de même des complémentaires. Par continuité décroissante et par Q30 au paramètre $2x$,

$$
\begin{aligned}
\mathbb P(A)
&=\lim_{n\to\infty}\prod_{k=1}^n(1-p_k^{-2x})\\
&=\boxed{\frac1{\zeta(2x)}}.
\end{aligned}
$$

### III.D – Deux variables indépendantes suivant une loi uniforme

### Q32
#### Solution

L’événement $\{k\mid W_n\}$ signifie que $k$ divise à la fois $U_n$ et $V_n$. Il y a $\lfloor n/k\rfloor$ multiples de $k$ parmi les $n$ valeurs possibles de chaque variable. Par indépendance,

$$\boxed{\mathbb P(k\mid W_n)=\left(\frac{\lfloor n/k\rfloor}{n}\right)^2}$$

### Q33
#### Solution

L’inclusion $\{W_n=k\}\subset\{k\mid W_n\}$ et Q32 donnent $\mathbb P(W_n=k)\le 1/k^2$. Ainsi, pour tout $n$ et tout $m\ge1$,

$$\mathbb P(W_n>m)\le\sum_{k=m+1}^\infty\frac1{k^2}\le\int_m^\infty\frac{\mathrm dt}{t^2}=\frac1m.$$

En prenant le complémentaire, puis la limite en $n$ dans la somme finie des $m$ premières masses, on obtient

$$1-\frac1m\le\sum_{k=1}^m\ell_k\le1.$$

Pour $\varepsilon>0$, choisissons $M=\lceil1/\varepsilon\rceil$. Alors

$$\boxed{1-\varepsilon\le\sum_{k=1}^m\ell_k\le1\qquad(m\ge M)}$$

### Q34
#### Solution

Chaque $\ell_k$ est positif ou nul comme limite de probabilités. Par Q33, les sommes partielles tendent vers 1. Ainsi, **$(\ell_k)_{k\ge1}$ définit une loi de probabilité sur $\mathbb N^*$.**

### Q35
#### Solution

Appliquons le passage à la limite admis à l’ensemble $a\mathbb N^*$. Pour tout $a\ge1$, Q32 donne

$$\mathbb P(a\mid W)=\lim_{n\to\infty}\left(\frac{\lfloor n/a\rfloor}{n}\right)^2=\frac1{a^2}.$$

D’après Q28, ce sont les probabilités de divisibilité d’une variable de loi zêta de paramètre 2. Par le critère d’identification admis, **$W$ suit la loi zêta de paramètre 2** :

$$\boxed{\ell_k=\frac1{\zeta(2)k^2}\qquad(k\ge1)}$$

En particulier, **la proportion des couples d’entiers premiers entre eux dans $\{1,\ldots,n\}^2$ tend vers $\ell_1=1/\zeta(2)$**, soit $6/\pi^2$ avec la valeur classique de $\zeta(2)$.

## Bilan

L’encadrement intégral détermine les asymptotes de $\zeta$. Les dérivées de $f$ en 0 fournissent à la fois ses coefficients de Taylor et une représentation intégrale des $\zeta(k+1)$. En probabilités, l’identité $\mathbb P(a\mid X)=a^{-x}$ conduit au produit sur les nombres premiers et permet d’identifier la loi limite du PGCD uniforme.

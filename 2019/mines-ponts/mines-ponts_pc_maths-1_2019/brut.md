# Mines-Ponts PC — Maths 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de trois heures, sans calculatrice, porte sur le **comportement asymptotique de sommes de séries entières**. Pour un entier $p\ge 1$ et un réel $r>0$, on étudie

$$
S_{r,p}(z)=\sum_{n=1}^{+\infty}\frac{(pn)^r}{(pn)!}z^{pn}.
$$

Après les généralités et les cas particuliers (Q1 et Q2), une loi de Poisson permet de traiter le cas $p=1$ (Q3 à Q9). La sommation d’Abel et les racines de l’unité donnent ensuite la relation $H_{r,p}$ pour tout $p$ fixé (Q10 à Q17),

$$
S_{r,p}(x)\underset{x\to+\infty}{\sim}\frac{x^r e^x}{p}.
$$

Les trois dernières questions appliquent ce résultat à une équation différentielle. On adopte les conventions $0^0=1$ et $0^r=0$ pour $r>0$.

## Partie I — Généralités, cas particuliers

### Q1

#### Solution

Posons $a_n=(pn)^r/(pn)!$ pour $n\ge 1$. Pour $z$ complexe non nul,

$$
\frac{|a_{n+1}z^{n+1}|}{|a_nz^n|}=\frac{|z|(1+1/n)^r}{(pn+1)\cdots(pn+p)}.
$$

Ce quotient tend vers zéro. La première série converge absolument pour tout $z$ par la règle de d’Alembert, la convergence en zéro étant immédiate. En y substituant $z^p$ à $z$, on obtient la convergence absolue de la seconde en tout point de $\mathbb C$. **Les deux rayons de convergence sont infinis.**

### Q2

#### Solution

Pour $r=0$, les poids valent tous $1$ dès le premier indice de sommation. Le développement de l’exponentielle et sa partie paire, privés de leur terme constant, donnent pour tout réel $x$

$$
\boxed{S_{0,1}(x)=e^x-1}
$$

$$
\boxed{S_{0,2}(x)=\frac{e^x+e^{-x}}{2}-1}.
$$

Après division par $e^x$, les limites à l’infini sont respectivement $1$ et $1/2$. **Les relations $H_{0,1}$ et $H_{0,2}$ sont donc vérifiées.**

## Partie II — Une démonstration probabiliste de $H_{r,1}$

Pour $x>0$, la variable $X_x$ suit la loi de Poisson de paramètre $x$. On pose $Z_x=X_x/x$ et l’on fixe $r>0$.

### Q3

#### Solution

Pour $n\in\mathbb N$, notons $p_n=\mathbb P(X_x=n)$. La loi de Poisson donne $p_n=e^{-x}x^n/n!$. Par la formule de transfert, la série qui définit l’espérance de $Z_x^r$ vérifie

$$
\begin{aligned}
\sum_{n=0}^{+\infty}\left(\frac{n}{x}\right)^r p_n&=\frac{e^{-x}}{x^r}\sum_{n=1}^{+\infty}\frac{n^r x^n}{n!}\\
&=\frac{e^{-x}}{x^r}S_{r,1}(x).
\end{aligned}
$$

Son premier terme est nul et elle converge par Q1. Ainsi $Z_x^r$ est intégrable et

$$
\boxed{\mathbb E(Z_x^r)=\frac{S_{r,1}(x)}{x^r e^x}}.
$$

### Q4

#### Solution

La loi de Poisson donne $\mathbb E(X_x)=x$ et $\operatorname{Var}(X_x)=x$. Ainsi $\mathbb E(Z_x)=1$ et $\operatorname{Var}(Z_x)=1/x$.

Pour l’événement $B_x=\{|Z_x-1|\ge x^{-1/3}\}$, l’inégalité de Bienaymé-Tchebychev fournit

$$
\begin{aligned}
\mathbb P(B_x)&\le \frac{1/x}{(x^{-1/3})^2}\\
&=x^{-1/3}.
\end{aligned}
$$

Cette probabilité **tend vers zéro** lorsque $x$ tend vers $+\infty$.

### Q5

#### Solution

Pour $x>1$, posons $b_x=1-x^{-1/3}$ et $A_x=\{Z_x\ge b_x\}$. Par positivité de $b_x$ et croissance de la fonction puissance d’exposant $r$,

$$
Z_x^r\ge b_x^r\mathbf 1_{A_x}.
$$

En prenant les espérances, on obtient

$$
\boxed{(1-x^{-1/3})^r\,\mathbb P(A_x)\le \mathbb E(Z_x^r)}.
$$

Sur le complémentaire de $A_x$, on a $|Z_x-1|>x^{-1/3}$. D’après Q4, $\mathbb P(A_x)$ tend donc vers $1$. Comme $b_x$ tend aussi vers $1$,

$$
\boxed{(1-x^{-1/3})^r\,\mathbb P(A_x)\xrightarrow[x\to+\infty]{}1}.
$$

### Q6

#### Solution

Pour $N\ge 1$, considérons le produit

$$
Y_{x,N}=\prod_{k=0}^{N-1}(X_x-k).
$$

Sur l’événement $\{X_x=n\}$, ce produit est nul si $n<N$ et vaut $n!/(n-N)!$ sinon. Cette variable est donc positive ou nulle. La série de son espérance converge puisque

$$
\begin{aligned}
\sum_{n=N}^{+\infty}\frac{n!}{(n-N)!}e^{-x}\frac{x^n}{n!}
&=x^N e^{-x}\sum_{j=0}^{+\infty}\frac{x^j}{j!}\\
&=x^N.
\end{aligned}
$$

Ainsi $Y_{x,N}$ est intégrable et

$$
\boxed{\mathbb E(Y_{x,N})=x^N}.
$$

### Q7

#### Solution

Posons $H_0=1$ et, pour $j\ge 1$, $H_j(T)=\prod_{i=0}^{j-1}(T-i)$. Les polynômes $H_0,\ldots,H_N$, unitaires de degrés respectifs $0,\ldots,N$, forment une base de $\mathbb R_N[T]$ par échelonnement des degrés. Écrivons

$$
T^N=\sum_{k=0}^N a_k H_k(T).
$$

Le coefficient dominant donne $a_N=1$. L’évaluation en zéro donne $a_0=0$ puisque $N\ge 1$. En évaluant en $X_x$, on obtient pour tout $x>0$, avec les mêmes coefficients réels,

$$
\boxed{X_x^N=\sum_{k=1}^N a_kY_{x,k}}.
$$

D’après Q6 et la linéarité de l’espérance,

$$
\begin{aligned}
\mathbb E(Z_x^N)&=\frac{1}{x^N}\sum_{k=1}^N a_k\mathbb E(Y_{x,k})\\
&=1+\sum_{k=1}^{N-1}a_k x^{k-N}.
\end{aligned}
$$

Toutes les puissances de la somme tendent vers zéro, donc **$\mathbb E(Z_x^N)$ tend vers $1$**.

### Q8

#### Solution

Écrivons $N=\lfloor r\rfloor$ et $s=r-N$. Si $s=0$, la convention sur $0^0$ assure que la fonction puissance est constante égale à $1$.

Si $0<s<1$, on calcule sur $]0,+\infty[$

$$
\frac{\mathrm d^2}{\mathrm d t^2}t^s=s(s-1)t^{s-2}.
$$

Cette dérivée seconde est négative. La fonction est donc concave et majorée par sa tangente en $1$. L’inégalité se prolonge par continuité en zéro. Dans les deux cas, pour tout $t\ge 0$,

$$
\boxed{t^s\le 1+s(t-1)}.
$$

En multipliant par $t^N$ puis en prenant $t=Z_x$, on obtient

$$
\boxed{Z_x^r\le (1-s)Z_x^N+sZ_x^{N+1}}.
$$

### Q9

#### Solution

Le minorant de Q5 tend vers $1$. D’autre part, Q8 donne

$$
\mathbb E(Z_x^r)\le (1-s)\mathbb E(Z_x^N)+s\mathbb E(Z_x^{N+1}).
$$

Pour $N\ge 1$, ce majorant tend vers $1$ par Q7. Si $N=0$, la même limite résulte de Q7 à l’ordre un et de l’identité $Z_x^0=1$. Par encadrement,

$$
\boxed{\mathbb E(Z_x^r)\xrightarrow[x\to+\infty]{}1}.
$$

La formule de Q3 établit donc $H_{r,1}$,

$$
\boxed{S_{r,1}(x)\underset{x\to+\infty}{\sim}x^r e^x}.
$$

## Partie III — Démonstration de $H_{r,p}$ pour $p\ge 2$

On fixe $p\ge 2$ et $r>0$. Pour $x>0$, on note $q=\lfloor x\rfloor$ et l’on pose, pour tout entier naturel $n$,

$$
u_n(x)=\frac{n^r x^n}{n!}.
$$

En particulier, $u_0(x)=0$.

### Q10

#### Solution

Sur $[1,+\infty[$, on a

$$
\varphi_x(t)=t\left(1-\frac1t\right)^r-x.
$$

Les deux facteurs du produit sont continus, positifs ou nuls et strictement croissants sur cet intervalle. La fonction $\varphi_x$ est donc continue et strictement croissante. Elle vaut $-x$ en $1$. Le second facteur tendant vers $1$, la fonction tend vers $+\infty$.

Par le théorème des valeurs intermédiaires et la stricte croissance, elle a **un unique zéro $t_x>1$**, est strictement négative avant ce zéro et strictement positive après.

Pour tout $n\ge 1$,

$$
\begin{aligned}
\frac{u_{n-1}(x)}{u_n(x)}&=\frac{n^{1-r}(n-1)^r}{x}\\
&=1+\frac{\varphi_x(n)}{x}.
\end{aligned}
$$

Posons $h=\lfloor t_x\rfloor$. Ce rapport est au plus égal à $1$ lorsque $1\le n\le h$. Il est strictement supérieur à $1$ pour $n>h$. La suite **croît jusqu’au rang $h$ puis décroît**, d’où

$$
\boxed{M_x=u_{\lfloor t_x\rfloor}(x)}.
$$

Si $t_x$ est entier, le maximum est également atteint au rang $h-1$.

### Q11

#### Solution

Pour $\alpha$ réel fixé, le développement de $(1-v)^r$ au premier ordre en zéro donne

$$
\begin{aligned}
\varphi_x(x+\alpha)&=(x+\alpha)\left(1-\frac1{x+\alpha}\right)^r-x\\
&=(x+\alpha)\left(1-\frac{r}{x+\alpha}+o\left(\frac{1}{x+\alpha}\right)\right)-x\\
&=\alpha-r+o(1).
\end{aligned}
$$

La limite est donc **$\alpha-r$**. Soit $\varepsilon>0$. Pour $x$ assez grand, $\varphi_x(x+r-\varepsilon)$ est strictement négatif et $\varphi_x(x+r+\varepsilon)$ strictement positif.

Par croissance stricte, le zéro est entre ces deux arguments. Ainsi $|t_x-x-r|<\varepsilon$ pour tout $x$ assez grand, ce qui prouve

$$
\boxed{t_x-x-r\xrightarrow[x\to+\infty]{}0}.
$$

### Q12

#### Solution

Fixons $j\in\mathbb Z$ et posons $n=q+j$. Comme la différence $n-x$ reste bornée, on a $n\sim x$ à l’infini. D’après Q10,

$$
\frac{u_{n-1}(x)}{u_n(x)}=\frac{n}{x}\left(1-\frac1n\right)^r.
$$

Ce rapport et son inverse tendent vers $1$. Pour $k>0$, on a par télescopage

$$
\frac{u_{q+k}(x)}{u_q(x)}=\prod_{j=1}^{k}\frac{u_{q+j}(x)}{u_{q+j-1}(x)}.
$$

Pour $k<0$, dès que $q+k\ge 1$, on a de même

$$
\frac{u_{q+k}(x)}{u_q(x)}=\prod_{j=k+1}^{0}\frac{u_{q+j-1}(x)}{u_{q+j}(x)}.
$$

Le nombre de facteurs est fixe et le cas $k=0$ est immédiat. Ainsi, pour tout entier relatif $k$ fixé,

$$
\boxed{u_{q+k}(x)\underset{x\to+\infty}{\sim}u_q(x)}.
$$

### Q13

#### Solution

Soit $m\ge 1$ fixé. Pour $q>m$, Q12 donne, par somme d’un nombre fixe de termes,

$$
\frac{1}{u_q(x)}\sum_{i=q-m}^{q}u_i(x)\xrightarrow[x\to+\infty]{}m+1.
$$

La limite étant strictement supérieure à $m$, pour $x$ assez grand,

$$
\boxed{\sum_{i=q-m}^{q}u_i(x)\ge m\,u_q(x)}.
$$

Appliquons cette première inégalité avec $m+1$ à la place de $m$. Par positivité des termes,

$$
(m+1)u_q(x)\le S_{r,1}(x).
$$

D’après Q9, le quotient de $S_{r,1}(x)$ par $x^r e^x$ tend vers $1$. Il est donc inférieur à $(m+1)/m$ pour $x$ assez grand. Il vient

$$
\boxed{u_q(x)\le \frac{x^r e^x}{m}}.
$$

### Q14

#### Solution

Pour tout $\varepsilon>0$, on choisit d’abord $m$ tel que $1/m<\varepsilon$. D’après Q13, le quotient positif $u_q(x)/(x^r e^x)$ est alors inférieur à $\varepsilon$ pour $x$ assez grand.

Ce quotient tend donc vers zéro. Par Q12, pour tout entier relatif $k$ fixé,

$$
\boxed{u_{q+k}(x)=o(x^r e^x)}.
$$

Posons $b=\lfloor r\rfloor$. On a

$$
t_x-q-b=(x-q)+(r-b)+(t_x-x-r).
$$

Les deux premiers termes appartiennent à $[0,1[$ et le dernier tend vers zéro par Q11. La somme appartient donc à $]-1,3[$ pour $x$ assez grand. Ainsi $\lfloor t_x\rfloor-q$ est l’un des quatre entiers $b-1,b,b+1,b+2$. Il en résulte

$$
M_x\le \sum_{k=b-1}^{b+2}u_{q+k}(x).
$$

Chacun de ces quatre termes est négligeable devant $x^r e^x$, donc

$$
\boxed{M_x=o(x^r e^x)}.
$$

### Q15

#### Solution

Soit $z$ de module $1$ et distinct de $1$. La somme géométrique s’écrit

$$
D_n=\frac{1-z^n}{1-z}.
$$

Comme $|z^n|=1$, l’inégalité triangulaire donne

$$
\boxed{|D_n|\le \frac{2}{|1-z|}}.
$$

Pour $n\ge 1$, on a alors

$$
\begin{aligned}
|D_nu_{n-1}(x)|&\le \frac{2}{|1-z|}u_{n-1}(x),\\
|D_nu_n(x)|&\le \frac{2}{|1-z|}u_n(x).
\end{aligned}
$$

Comme $u_0(x)=0$, les deux séries majorantes ont pour somme $2S_{r,1}(x)/|1-z|$, finie par Q1. **Les deux séries demandées convergent donc absolument.**

### Q16

#### Solution

Pour $x>0$, la convergence absolue de Q15 permet de décaler l’indice de la première série. Le terme $D_1u_0(x)$ est nul et $D_{n+1}-D_n=z^n$. Ainsi

$$
\begin{aligned}
\sum_{n=1}^{+\infty}D_n\bigl(u_{n-1}(x)-u_n(x)\bigr)&=\sum_{n=1}^{+\infty}(D_{n+1}-D_n)u_n(x)\\
&=\sum_{n=1}^{+\infty}z^nu_n(x)\\
&=S_{r,1}(zx).
\end{aligned}
$$

La convergence de la série des $u_n(x)$ assure que $u_n(x)$ tend vers zéro lorsque $n$ tend vers l’infini. Avec $h=\lfloor t_x\rfloor$, la monotonie établie en Q10 donne par télescopage

$$
\begin{aligned}
\sum_{n=1}^{+\infty}|u_{n-1}(x)-u_n(x)|&=\bigl(u_h(x)-u_0(x)\bigr)+\bigl(u_h(x)-0\bigr)\\
&=2M_x.
\end{aligned}
$$

En utilisant la borne de Q15, on obtient pour tout $x>0$

$$
\boxed{|S_{r,1}(zx)|\le \frac{4M_x}{|1-z|}}.
$$

Comme $z$ est fixé, Q14 entraîne

$$
\boxed{S_{r,1}(zx)=o(x^r e^x)}.
$$

### Q17

#### Solution

Posons $\xi=\exp(2i\pi/p)$ et, pour $n\ge 1$,

$$
C_n=\sum_{k=0}^{p-1}\xi^{kn}.
$$

Lorsque $p$ divise $n$, tous les termes valent $1$. On a alors $C_n=p$. Sinon, la raison $\xi^n$ est différente de $1$ et la formule de la somme géométrique donne

$$
\begin{aligned}
C_n&=\frac{1-\xi^{pn}}{1-\xi^n}\\
&=0.
\end{aligned}
$$

Pour tout réel $x$, en intervertissant une somme finie et des séries absolument convergentes,

$$
\begin{aligned}
\sum_{k=0}^{p-1}S_{r,1}(\xi^kx)&=\sum_{n=1}^{+\infty}C_n\frac{n^r x^n}{n!}\\
&=p\sum_{j=1}^{+\infty}\frac{(pj)^r x^{pj}}{(pj)!}\\
&=pS_{r,p}(x).
\end{aligned}
$$

Le terme d’indice $k=0$ est équivalent à $x^r e^x$ par Q9. Pour $1\le k<p$, le complexe $\xi^k$ est de module un et distinct de $1$. La somme des autres termes, en nombre fixe, est donc négligeable devant $x^r e^x$ par Q16.

Après division par $p$, on obtient $H_{r,p}$,

$$
\boxed{S_{r,p}(x)\underset{x\to+\infty}{\sim}\frac{x^r e^x}{p}}.
$$

## Partie IV — Application à une équation différentielle

### Q18

#### Solution

Soit $f(t)=\sum_{n=0}^{+\infty}c_nt^n$ une solution sur $\mathbb R$ de l’équation $tf''(t)-f(t)=0$. En dérivant terme à terme, on obtient

$$
tf''(t)-f(t)=-c_0+\sum_{n=1}^{+\infty}\bigl(n(n+1)c_{n+1}-c_n\bigr)t^n.
$$

L’unicité des coefficients impose $c_0=0$ et, pour $n\ge 1$,

$$
c_{n+1}=\frac{c_n}{n(n+1)}.
$$

La condition $f'(0)=1$ fixe $c_1=1$. Par récurrence, pour tout $n\ge 1$,

$$
\boxed{c_n=\frac{1}{(n-1)!\,n!}}.
$$

Réciproquement, le quotient $c_{n+1}/c_n$ tend vers zéro. La série obtenue a donc un rayon infini et la relation de récurrence assure que sa somme vérifie l’équation sur $\mathbb R$, y compris en zéro. L’unique solution demandée est

$$
\boxed{f(t)=\sum_{n=1}^{+\infty}\frac{t^n}{(n-1)!\,n!}}.
$$

### Q19

#### Solution

Pour $n\ge 1$, on a

$$
c_n=\frac{n}{(2n)!}\binom{2n}{n}.
$$

La formule de Stirling donne

$$
\begin{aligned}
\binom{2n}{n}&\underset{n\to+\infty}{\sim}\frac{\sqrt{4\pi n}\,(2n/e)^{2n}}{2\pi n\,(n/e)^{2n}}\\
&=\frac{4^n}{\sqrt{\pi n}}.
\end{aligned}
$$

Par conséquent,

$$
\boxed{c_n\underset{n\to+\infty}{\sim}\frac{1}{\sqrt{\pi}}\frac{\sqrt n}{(2n)!}\,4^n}.
$$

### Q20

#### Solution

Pour $n\ge 0$, posons

$$
b_n=\frac{4^n\sqrt n}{\sqrt\pi\,(2n)!}.
$$

Ces nombres sont strictement positifs dès le rang $1$ et $c_n\sim b_n$ d’après Q19. Pour tout $t\in\mathbb R$,

$$
b_n t^n=\frac{1}{\sqrt{2\pi}}\frac{(2n)^{1/2}}{(2n)!}(4t)^n.
$$

La première série de Q1, prise avec $p=2$ et $r=1/2$, assure donc que la série entière de coefficients $b_n$ a un rayon infini. Le lemme de comparaison admis s’applique et donne, en notant $B$ la somme de cette série,

$$
f(t)\underset{t\to+\infty}{\sim}B(t).
$$

Pour $t>0$, on a

$$
\begin{aligned}
B(t)&=\frac{1}{\sqrt{2\pi}}\sum_{n=1}^{+\infty}\frac{\sqrt{2n}}{(2n)!}(2\sqrt t)^{2n}\\
&=\frac{1}{\sqrt{2\pi}}S_{1/2,2}(2\sqrt t).
\end{aligned}
$$

La relation $H_{1/2,2}$ établie en Q17 donne alors

$$
B(t)\underset{t\to+\infty}{\sim}\frac{(2\sqrt t)^{1/2}}{2\sqrt{2\pi}}e^{2\sqrt t}.
$$

Finalement,

$$
\boxed{f(t)\underset{t\to+\infty}{\sim}\frac{t^{1/4}}{2\sqrt{\pi}}e^{2\sqrt t}}.
$$

## Bilan

Les moments de la loi de Poisson donnent l’équivalent de la série complète. Son plus grand terme est négligeable devant sa somme, ce qui permet de contrôler les sommes aux arguments complexes de Q16. La sélection des multiples de $p$ conserve ainsi une proportion asymptotique $1/p$ de la somme. Pour l’équation différentielle, la comparaison des coefficients ramène le calcul au cas des indices pairs et de l’exposant $1/2$.

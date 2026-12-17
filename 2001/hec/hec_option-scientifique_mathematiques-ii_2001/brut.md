# HEC Option scientifique — Mathématiques II 2001 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve du 9 mai 2001 dure quatre heures, sans calculatrice. Un assureur perçoit des primes à débit constant et paie des indemnités à des dates aléatoires. On détermine la loi du nombre de sinistres, puis la probabilité d’un déficit après un ou deux règlements. Les deux dernières parties étudient le risque de déficit sur un horizon illimité.

Les délais $\Delta_i$ et les coûts $C_i$ sont tous indépendants. Leurs lois sont exponentielles, de moyennes respectives $1$ et $c>0$. On pose $T_0=0$ et, pour tout entier $n\ge 1$,

$$
T_n=\sum_{i=1}^n\Delta_i.
$$

Les repères Q1 à Q38 suivent les sous-questions dans l’ordre de l’énoncé. Chaque solution commence par le repère d’origine.

## Partie I — Étude d’une variable aléatoire

### Q1
#### Solution

**I.1** Chaque délai a pour espérance et pour variance $1$. Par linéarité de l’espérance et par indépendance pour la variance, on obtient, pour tout entier naturel $n$,

$$
\boxed{\mathbb E(T_n)=n.}
$$

$$
\boxed{\operatorname{Var}(T_n)=n.}
$$

Ces deux égalités valent aussi au rang zéro puisque $T_0$ est constante et nulle.

### Q2
#### Solution

**I.2 a)** Fixons $t\ge 0$ et un entier $n>t$. Sur l’événement $[T_n<t]$, la différence $n-T_n$ est strictement supérieure à $n-t$, qui est positif. Ainsi,

$$
\boxed{[T_n<t]\subseteq [\,|T_n-n|\ge n-t\,].}
$$

### Q3
#### Solution

**I.2 b)** L’inclusion précédente et l’inégalité de Bienaymé-Tchebychev appliquée à $T_n$ au seuil $n-t$ donnent

$$
\mathbb P(T_n<t)\le \frac{n}{(n-t)^2}.
$$

Le majorant est équivalent à $1/n$ lorsque $n$ tend vers l’infini. Par encadrement,

$$
\boxed{\lim_{n\to+\infty}\mathbb P(T_n<t)=0.}
$$

### Q4
#### Solution

**I.2 c)** La suite des dates est croissante, donc la suite des événements $[T_k<t]$ est décroissante. Par continuité décroissante de la probabilité et d’après I.2 b),

$$
\boxed{\mathbb P\left(\bigcap_{k=1}^{+\infty}[T_k<t]\right)=0.}
$$

### Q5
#### Solution

**I.3** Notons $A_k=[T_k\le t]$. Par croissance stricte des dates, l’ensemble des indices tels que $T_n\le t$ est infini exactement sur l’événement

$$
E_t=\bigcap_{k=1}^{+\infty}A_k.
$$

Celui-ci est négligeable, car il est inclus dans l’intersection de I.2 c) prise au seuil $t+1$. Pour $n\ge 1$, on a

$$
[N(t)=n]=A_n\cap[T_{n+1}>t].
$$

La convention de l’énoncé donne la réunion disjointe

$$
[N(t)=0]=[T_1>t]\cup E_t.
$$

Toutes les fibres sont mesurables. Comme $N(t)$ est à valeurs dans $\mathbb N$, **c’est une variable aléatoire réelle** et

$$
\boxed{\mathbb P(N(t)=0)=\mathbb P(T_1>t).}
$$

### Q6
#### Solution

**I.4 a)** Pour $n\ge 1$, la date $T_n$ est une somme d’exponentielles indépendantes de paramètre $1$. Elle suit **la loi gamma de forme $n$ et de taux $1$**.

On choisit la densité nulle sur $]-\infty,0]$ et donnée pour $x>0$ par

$$
\boxed{f_{T_n}(x)=\frac{x^{n-1}}{(n-1)!}e^{-x}.}
$$

En effet, la formule est celle de $\Delta_1$ au rang un et la convolution avec la densité de $\Delta_{n+1}$ donne, pour $x>0$,

$$
\begin{aligned}
f_{T_{n+1}}(x)&=\int_0^x \frac{u^{n-1}}{(n-1)!}e^{-u}e^{-(x-u)}\,du\\
&=\frac{x^n}{n!}e^{-x}.
\end{aligned}
$$

### Q7
#### Solution

**I.4 b)** Soit $t>0$. Appliquons à l’exponentielle la formule de Taylor avec reste intégral à l’ordre $n$ entre zéro et $t$. Après multiplication par $e^{-t}$, on obtient

$$
\boxed{1=\sum_{k=0}^{n}\frac{t^k e^{-t}}{k!}+e^{-t}\int_0^t\frac{(t-u)^n}{n!}e^u\,du.}
$$

Le changement de variable $v=t-u$ et I.4 a) donnent

$$
\begin{aligned}
e^{-t}\int_0^t\frac{(t-u)^n}{n!}e^u\,du&=\int_0^t\frac{v^n}{n!}e^{-v}\,dv\\
&=\mathbb P(T_{n+1}\le t).
\end{aligned}
$$

Hors de $E_t$, avoir au plus $n$ sinistres à la date considérée signifie que $T_{n+1}>t$. Ainsi,

$$
\begin{aligned}
\mathbb P(N(t)\le n)&=\mathbb P(T_{n+1}>t)\\
&=\boxed{e^{-t}\sum_{k=0}^n\frac{t^k}{k!}}.
\end{aligned}
$$

### Q8
#### Solution

**I.4 c)** Pour $t>0$, la probabilité du rang zéro vaut $e^{-t}$ d’après I.3. Pour $n\ge 1$, la différence des probabilités cumulées à deux rangs successifs donne

$$
\mathbb P(N(t)=n)=e^{-t}\frac{t^n}{n!}.
$$

Ainsi **$N(t)$ suit la loi de Poisson de paramètre $t$**. À la date zéro, la stricte positivité des délais impose $N(0)=0$, ce qui correspond à la loi de Poisson de paramètre nul.

## Partie II — Étude de la probabilité d’être en déficit après le premier ou le second sinistre

Le capital initial $a$ est réel et le débit de primes $r$ est strictement positif. On écrit $K$ pour $K_a$ et on pose $d=c+r$. Avec la convention de la somme vide,

$$
K(t)=a+rt-\sum_{i=1}^{N(t)}C_i.
$$

Les pertes nettes $L_i=C_i-r\Delta_i$ sont indépendantes et de même loi. Comme $N(T_n)=n$, on a

$$
K(T_n)=a-\sum_{i=1}^n L_i.
$$

On note $D_n(a)$ l’événement $[K_a(T_n)<0]$.

### Q9
#### Solution

**II.1 a)** Posons $Y=-r\Delta_1$. Pour $y<0$,

$$
\begin{aligned}
\mathbb P(Y\le y)&=\mathbb P(\Delta_1\ge -y/r)\\
&=e^{y/r}.
\end{aligned}
$$

La fonction de répartition vaut $1$ pour $y\ge 0$ et est continue en zéro. Une densité de $Y$ est donc

$$
\boxed{f_Y(y)=\frac1r e^{y/r}\mathbf 1_{]-\infty,0[}(y).}
$$

### Q10
#### Solution

**II.1 b)** Les variables $C_1$ et $Y$ sont indépendantes. Dans la convolution de leurs densités, le coût $u$ doit être positif et $x-u$ négatif. Il vient

$$
\begin{aligned}
f(x)&=\frac{1}{cr}\int_{\max(0,x)}^{+\infty}e^{-u/c}e^{(x-u)/r}\,du\\
&=\frac1d\exp\left(\frac xr-\frac{d}{cr}\max(0,x)\right).
\end{aligned}
$$

Pour $x\le 0$, on obtient

$$
\boxed{f(x)=\frac1d e^{x/r}.}
$$

Pour $x\ge 0$, on obtient

$$
\boxed{f(x)=\frac1d e^{-x/c}.}
$$

Les deux expressions valent $1/d$ en zéro, donc $f$ est continue sur $\mathbb R$.

### Q11
#### Solution

**II.1 c)** Notons $p_1(a)$ la probabilité de $D_1(a)$. Comme $K(T_1)=a-L_1$, on a $p_1(a)=1-F(a)$.

Pour $a\le 0$, l’intégration de la première branche de $-\infty$ à $a$ donne

$$
F(a)=\frac rd e^{a/r}.
$$

$$
\boxed{p_1(a)=1-\frac rd e^{a/r}.}
$$

Pour $a>0$, on calcule la probabilité de dépassement en intégrant la seconde branche de $a$ à $+\infty$. Il vient

$$
F(a)=1-\frac cd e^{-a/c}.
$$

$$
\boxed{p_1(a)=\frac cd e^{-a/c}.}
$$

Cette dernière expression vaut aussi en zéro, où $p_1(0)=c/d$.

### Q12
#### Solution

**II.2 a)** On pose $g(x)=\mathbb P([L_1\le x]\cap[L_1+L_2\le a])$. Pour $h>0$, notons $J_h$ l’événement $[x<L_1\le x+h]$. Par différence d’événements emboîtés,

$$
g(x+h)-g(x)=\mathbb P(J_h\cap[L_1+L_2\le a]).
$$

Sur $J_h$, la condition $L_2\le a-x-h$ suffit pour que la somme soit au plus $a$. Inversement, si la somme est au plus $a$, alors $L_2<a-x$.

Par indépendance de $L_1$ et $L_2$,

$$
\boxed{g(x+h)-g(x)\ge \mathbb P(J_h)\mathbb P(L_2\le a-x-h).}
$$

$$
\boxed{g(x+h)-g(x)\le \mathbb P(J_h)\mathbb P(L_2<a-x).}
$$

### Q13
#### Solution

**II.2 b)** Après division par $h$, les deux bornes de II.2 a) s’écrivent respectivement $u_hF(a-x-h)$ et $u_hF(a-x)$, avec

$$
u_h=\frac{F(x+h)-F(x)}h.
$$

En effet, $L_2$ a la même loi que $L_1$ et n’a pas d’atome.

La continuité de la densité entraîne $F'=f$. Ainsi $u_h$ tend vers $f(x)$ quand $h$ tend vers zéro à droite. Par continuité de $F$ et encadrement,

$$
\boxed{g'_d(x)=f(x)F(a-x).}
$$

### Q14
#### Solution

**II.3 a)** Posons $B=[L_1\le a]\cap[L_1+L_2\le a]$. Pour chaque entier naturel $n$, on restreint cet événement en posant

$$
B_n=B\cap[-n<L_1].
$$

Les événements $B_n$ forment une suite croissante de réunion $B$ puisque $L_1$ est à valeurs réelles. La continuité croissante de la probabilité donne

$$
\boxed{\mathbb P(B)=\lim_{n\to+\infty}\mathbb P(B_n).}
$$

### Q15
#### Solution

**II.3 b)** Pour $-n<a$, la dérivabilité de $g$ admise dans l’énoncé et la continuité de sa dérivée donnent

$$
\begin{aligned}
\mathbb P(B_n)&=g(a)-g(-n)\\
&=\int_{-n}^{a}f(x)F(a-x)\,dx.
\end{aligned}
$$

La fonction intégrée est positive ou nulle et majorée par la densité $f$. L’intégrale impropre converge donc et II.3 a) entraîne

$$
\boxed{\mathbb P(B)=\int_{-\infty}^{a}f(x)F(a-x)\,dx.}
$$

### Q16
#### Solution

**II.3 c)** Posons $p_2(a)=\mathbb P(D_1(a)\cup D_2(a))$. L’absence de déficit aux deux dates équivaut à la réalisation de $B$, car les pertes cumulées sont $L_1$ puis $L_1+L_2$. Par complémentarité,

$$
\boxed{p_2(a)=1-\int_{-\infty}^{a}f(x)F(a-x)\,dx.}
$$

On écrit $1$ comme somme de $\mathbb P(L_1>a)$ et de l’intégrale de la densité jusqu’à $a$. Puisque $1-F(a-x)=\mathbb P(L_2>a-x)$, il vient

$$
\boxed{p_2(a)=\mathbb P(L_1>a)+\int_{-\infty}^{a} f(x)\mathbb P(L_2>a-x)\,dx.}
$$

### Q17
#### Solution

**II.4** Supposons $a\ge 0$. Dans la dernière intégrale, $a-x$ est positif ou nul, donc la probabilité sous l’intégrale vaut $(c/d)e^{-(a-x)/c}$. En scindant en zéro selon les deux expressions de $f$, on obtient

$$
\begin{aligned}
p_2(a)-p_1(a)&=\frac{c}{d^2}e^{-a/c}\left(\int_{-\infty}^{0}e^{(1/r+1/c)x}\,dx+\int_0^a 1\,dx\right)\\
&=\frac{c}{d^2}e^{-a/c}\left(\frac{rc}{d}+a\right).
\end{aligned}
$$

Après addition de $p_1(a)$ et remplacement de $d$,

$$
\boxed{p_2(a)=\frac{c}{c+r}\left(1+\frac{a}{c+r}+\frac{rc}{(c+r)^2}\right)e^{-a/c}.}
$$

## Partie III — Étude de la probabilité d’être en déficit au cours du temps : deux premiers cas

On fait varier $a$ et on rétablit la notation $K_a$. En incluant l’instant initial, le risque étudié s’écrit

$$
\Pi(a)=\mathbb P\left(\bigcup_{n=0}^{+\infty}D_n(a)\right).
$$

### Q18
#### Solution

**III.1** Pour $a\le b$ et tout entier naturel $n$,

$$
K_b(T_n)=K_a(T_n)+(b-a).
$$

Tout déficit pour le capital initial $b$ se produit donc aussi pour le capital initial $a$ sur la même trajectoire. En prenant la réunion sur $n$ puis les probabilités, on trouve $\Pi(b)\le\Pi(a)$. **La fonction $\Pi$ est décroissante sur $\mathbb R$.**

### Q19
#### Solution

**III.2** L’événement de déficit au premier sinistre est inclus dans celui d’un déficit au premier ou au deuxième, lui-même inclus dans l’événement de déficit à un rang quelconque. Pour tout réel $a$,

$$
\begin{aligned}
\Pi(a)&\ge p_2(a)\\
p_2(a)&\ge p_1(a).
\end{aligned}
$$

Pour $a\ge 0$, on a donc les deux minorations

$$
\boxed{\Pi(a)\ge\frac cd e^{-a/c}.}
$$

$$
\boxed{\Pi(a)\ge\frac cd\left(1+\frac ad+\frac{rc}{d^2}\right)e^{-a/c}.}
$$

Pour $a<0$, dans l’intégrale de II.3 c), seul intervient le côté négatif de $f$. Ainsi,

$$
\begin{aligned}
p_2(a)-p_1(a)&=\frac{c}{d^2}e^{-a/c}\int_{-\infty}^a e^{(1/r+1/c)x}\,dx\\
&=\frac{rc^2}{d^3}e^{a/r}.
\end{aligned}
$$

Les deux minorants sont alors $1-(r/d)e^{a/r}$ et $1-(r/d)(1-c^2/d^2)e^{a/r}$. En fait, **$\Pi(a)=1$ dès que $a<0$**, à cause du rang zéro.

### Q20
#### Solution

**III.3** Soit $a\ge 0$. Une première perte nette supérieure à $a$ entraîne le déficit immédiatement. Pour une première perte de montant $x\le a$, le capital restant est $a-x$. Les pertes suivantes sont indépendantes de la première et ont la même loi que les pertes du modèle initial. Le risque ultérieur est donc $\Pi(a-x)$. En pondérant ces deux possibilités par la loi de $L_1$, on retrouve l’équation admise

$$
\boxed{\Pi(a)=\mathbb P(L_1>a)+\int_{-\infty}^{a} f(x)\Pi(a-x)\,dx.}
$$

### Q21
#### Solution

**III.4 a)** Chaque perte nette a pour moyenne $c-r$. Par linéarité de l’espérance, pour tout entier naturel $n$,

$$
\boxed{\mathbb E(K_a(T_n))=a+n(r-c).}
$$

- Si $c>r$, l’espérance tend vers **$-\infty$**.
- Si $c=r$, l’espérance reste égale à **$a$**.
- Si $c<r$, l’espérance tend vers **$+\infty$**.

### Q22
#### Solution

**III.4 b)** Par indépendance du coût et du délai, la variance de $L_i$ vaut $c^2+r^2$. Les pertes étant indépendantes et le capital initial constant,

$$
\boxed{\operatorname{Var}(K_a(T_n))=n(c^2+r^2).}
$$

### Q23
#### Solution

**III.5 a)** Supposons $c>r$ et $a\ge 0$. Si $n>a/(c-r)$, la moyenne $m_n=a+nr-nc$ est strictement négative. Sur $[K_a(T_n)\ge 0]$, on a alors

$$
|K_a(T_n)-m_n|\ge -m_n.
$$

L’inégalité de Bienaymé-Tchebychev majore la probabilité de cet événement par $n(c^2+r^2)/m_n^2$. En passant au complémentaire,

$$
\boxed{\mathbb P(K_a(T_n)<0)\ge 1-\frac{n(c^2+r^2)}{(a+nr-nc)^2}.}
$$

### Q24
#### Solution

**III.5 b)** La fraction soustraite à $1$ tend vers zéro, son numérateur étant de degré un en $n$ et son dénominateur de degré deux. La probabilité d’un déficit au rang $n$ tend donc vers $1$. Comme $\Pi(a)$ majore chacune de ces probabilités et ne dépasse pas $1$,

$$
\boxed{\Pi(a)=1.}
$$

### Q25
#### Solution

**III.6 a)** Supposons désormais $c=r$ et $a\ge 0$. Les variables $X_i=r\Delta_i-C_i$ sont indépendantes, de même loi, centrées et de variance $2c^2$. Le théorème central limite appliqué à leur somme donne

$$
\frac{K_a(T_n)-a}{c\sqrt{2n}}\xrightarrow{\mathcal L}\mathcal N(0,1).
$$

Pour tout réel $y$, la continuité de la fonction de répartition $\Phi$ de cette loi donne

$$
\boxed{\lim_{n\to+\infty}\mathbb P(K_a(T_n)\le a+y\sqrt n)=\Phi\left(\frac{y}{c\sqrt 2}\right).}
$$

### Q26
#### Solution

**III.6 b)** Pour $y>0$, il suffit de prendre $n>(a/y)^2$. Alors $a-y\sqrt n$ est strictement négatif et $a+y\sqrt n$ strictement positif. Les inclusions des événements correspondants donnent

$$
\boxed{\mathbb P(K_a(T_n)\le a-y\sqrt n)\le\mathbb P(K_a(T_n)<0).}
$$

$$
\boxed{\mathbb P(K_a(T_n)<0)\le\mathbb P(K_a(T_n)\le a+y\sqrt n).}
$$

### Q27
#### Solution

**III.6 c)** Pour chaque $y>0$ fixé, les deux probabilités extrêmes ont pour limites $\Phi(-y/(c\sqrt 2))$ et $\Phi(y/(c\sqrt 2))$.

Par continuité de $\Phi$ en zéro, ces limites sont arbitrairement proches de $1/2$ pour $y$ assez petit. Pour un tel $y$ fixé, les bornes de III.6 b) sont alors elles-mêmes proches de $1/2$ pour $n$ assez grand. Ainsi,

$$
\boxed{\lim_{n\to+\infty}\mathbb P(K_a(T_n)<0)=\frac12.}
$$

La probabilité de la réunion sur tous les rangs majore celle de chaque rang. Elle vérifie donc

$$
\boxed{\Pi(a)\ge\frac12.}
$$

## Partie IV — Étude de la probabilité d’être en déficit au cours du temps : le dernier cas

Dans toute cette partie, $c<r$ et $a\ge 0$. On conserve $d=c+r$.

### Q28
#### Solution

**IV.1 a)** Pour $n\in\mathbb N$ et $u\ge 0$, posons

$$
P_n(u)=\sum_{k=0}^{n}\frac{u^k}{k!\,d^k}.
$$

Au rang zéro, la minoration par $p_1(a)$ établie en III.2 donne le résultat puisque $P_0$ vaut $1$. Supposons la minoration vraie au rang $n$ pour tout capital positif ou nul. La fonction intégrée en III.3 étant positive ou nulle, on peut restreindre l’intégrale à $[0,a]$. Ainsi,

$$
\begin{aligned}
\Pi(a)&\ge\frac cd e^{-a/c}+\frac1d\int_0^a e^{-x/c}\Pi(a-x)\,dx\\
&\ge\frac cd e^{-a/c}\left(1+\frac1d\int_0^a P_n(a-x)\,dx\right).
\end{aligned}
$$

L’intégration terme à terme donne

$$
\begin{aligned}
1+\frac1d\int_0^a P_n(a-x)\,dx&=1+\sum_{k=0}^{n}\frac{a^{k+1}}{(k+1)!\,d^{k+1}}\\
&=P_{n+1}(a).
\end{aligned}
$$

On a donc établi par récurrence la minoration

$$
\boxed{\Pi(a)\ge\frac{c}{c+r}e^{-a/c}\sum_{k=0}^n\frac{a^k}{k!(c+r)^k}.}
$$

### Q29
#### Solution

**IV.1 b)** À $a$ fixé, la somme partielle tend vers $e^{a/(c+r)}$. En passant à la limite dans la minoration et en réduisant l’exposant, on obtient

$$
\boxed{\Pi(a)\ge\frac{c}{c+r}\exp\left(-\frac{ar}{c(c+r)}\right).}
$$

### Q30
#### Solution

**IV.2 a)** Soit $\lambda\in[0,1/c[$. Les nombres $1/c-\lambda$ et $1+r\lambda$ sont strictement positifs. Par transfert et intégration des exponentielles décroissantes, on obtient

$$
\begin{aligned}
\mathbb E(e^{\lambda C_1})&=\frac1c\int_0^{+\infty}e^{-(1/c-\lambda)u}\,du\\
&=\frac{1}{1-c\lambda},\\
\mathbb E(e^{-\lambda r\Delta_1})&=\int_0^{+\infty}e^{-(1+r\lambda)u}\,du\\
&=\frac{1}{1+r\lambda}.
\end{aligned}
$$

Par indépendance de $C_1$ et $\Delta_1$, le produit est intégrable et

$$
\boxed{\mathbb E(e^{\lambda L_1})=\frac{1}{(1+r\lambda)(1-c\lambda)}.}
$$

### Q31
#### Solution

**IV.2 b)** Pour $n\ge 1$, on pose $S_n=\sum_{k=1}^{n}L_k$. L’exponentielle de $\lambda S_n$ est le produit des $e^{\lambda L_k}$, indépendantes et de même espérance finie pour $\lambda\in[0,1/c[$. Ainsi,

$$
\boxed{\mathbb E(e^{\lambda S_n})=\frac{1}{(1+r\lambda)^n(1-c\lambda)^n}.}
$$

### Q32
#### Solution

**IV.3 a)** Pour $\lambda\in[0,1/c[$, l’exponentielle $e^{\lambda(S_n-a)}$ est positive et vaut au moins un sur $[S_n>a]$. Elle majore donc l’indicatrice de cet événement. Par passage à l’espérance,

$$
\boxed{\mathbb P(S_n>a)\le e^{-\lambda a}\mathbb E(e^{\lambda S_n}).}
$$

### Q33
#### Solution

**IV.3 b)** Posons $\alpha=1/c-1/r$. Pour $\lambda\in]0,\alpha[$,

$$
(1+r\lambda)(1-c\lambda)=1+cr\lambda(\alpha-\lambda).
$$

Ce produit est strictement supérieur à $1$. La série est donc **géométrique convergente**, de raison l’inverse de ce produit. Sa somme à partir de $n=1$ est

$$
\begin{aligned}
M_\lambda&=\sum_{n=1}^{+\infty}\frac{1}{(1+r\lambda)^n(1-c\lambda)^n}\\
&=\frac{1}{cr\lambda(\alpha-\lambda)}.
\end{aligned}
$$

Notons

$$
U_a=\bigcup_{n=1}^{+\infty}[S_n>a].
$$

La sous-additivité dénombrable puis IV.3 a) et IV.2 b) donnent

$$
\begin{aligned}
\mathbb P(U_a)&\le\sum_{n=1}^{+\infty}\mathbb P(S_n>a)\\
&\le \boxed{e^{-\lambda a}M_\lambda}.
\end{aligned}
$$

### Q34
#### Solution

**IV.4 i)** Le rang zéro ne donne aucun déficit et $K_a(T_n)=a-S_n$ pour $n\ge 1$. On a donc

$$
\Pi(a)=\mathbb P\left(\bigcup_{n=1}^{+\infty}[S_n>a]\right).
$$

Fixons $\lambda\in]0,\alpha[$. Le majorant $M_\lambda e^{-\lambda a}$ de IV.3 b) tend vers zéro quand $a$ tend vers l’infini. Comme $\Pi$ est positive ou nulle,

$$
\boxed{\lim_{a\to+\infty}\Pi(a)=0.}
$$

### Q35
#### Solution

**IV.4 ii)** Soit $\lambda\in]0,\alpha[$. Choisissons $\mu\in]\lambda,\alpha[$ et appliquons IV.3 b) avec ce paramètre. On obtient

$$
e^{\lambda a}\Pi(a)\le M_\mu e^{-(\mu-\lambda)a}.
$$

Le membre de droite tend vers zéro, donc il est inférieur à $1$ à partir d’un certain seuil. Pour tout $a$ assez grand,

$$
\boxed{\Pi(a)\le e^{-\lambda a}.}
$$

### Q36
#### Solution

**IV.5 a)** Si $\psi$ est identiquement nulle, la conclusion est immédiate. Sinon, choisissons $b\ge 0$ tel que $|\psi(b)|>0$. Par la limite nulle, il existe $R>b$ tel que, pour $x\ge R$,

$$
|\psi(x)|<|\psi(b)|.
$$

La fonction continue $|\psi|$ atteint son maximum sur le segment $[0,R]$. Celui-ci est au moins égal à $|\psi(b)|$, donc **c’est un maximum sur tout $\mathbb R_+$**.

### Q37
#### Solution

**IV.5 b)** La fonction $\psi=\Pi_1-\Pi_2$ est continue et tend vers zéro à l’infini. D’après IV.5 a), $|\psi|$ atteint son maximum $M$ en un point $b\ge 0$. En soustrayant les deux équations en $b$, on trouve

$$
\psi(b)=\int_{-\infty}^b f(x)\psi(b-x)\,dx.
$$

Puisque $b-x\ge 0$ sur le domaine d’intégration,

$$
\begin{aligned}
M&\le M\int_{-\infty}^b f(x)\,dx\\
&=M F(b).
\end{aligned}
$$

Or $1-F(b)=(c/d)e^{-b/c}$ est strictement positif. On a donc $M=0$, d’où

$$
\boxed{\Pi_1=\Pi_2\text{ sur }\mathbb R_+.}
$$

### Q38
#### Solution

**IV.5 c)** La fonction $u(a)=(c/r)e^{-\alpha a}$ est continue sur $\mathbb R_+$ et tend vers zéro à l’infini. Comme $\alpha\in]0,1/c[$ et $(1+r\alpha)(1-c\alpha)=1$, la question IV.2 a) donne

$$
\int_{-\infty}^{+\infty}e^{\alpha x}f(x)\,dx=1.
$$

D’autre part, pour $a\ge 0$,

$$
\begin{aligned}
\int_a^{+\infty}e^{\alpha x}f(x)\,dx&=\frac1d\int_a^{+\infty}e^{-x/r}\,dx\\
&=\frac rd e^{-a/r}.
\end{aligned}
$$

Par différence et puisque $\alpha+1/r=1/c$,

$$
\begin{aligned}
\int_{-\infty}^a f(x)u(a-x)\,dx&=u(a)\left(1-\frac rd e^{-a/r}\right)\\
&=u(a)-\frac cd e^{-a/c}\\
&=u(a)-\mathbb P(L_1>a).
\end{aligned}
$$

Ainsi $u$ vérifie l’équation de III.3. La fonction $\Pi$ est continue sur $\mathbb R_+$ par hypothèse et tend vers zéro d’après IV.4 i). Pour tout $a\ge 0$, l’unicité prouvée en IV.5 b) donne

$$
\boxed{\Pi(a)=\frac cr\exp\left[-a\left(\frac1c-\frac1r\right)\right].}
$$

## Bilan

Le nombre de sinistres jusqu’à $t$ suit la loi de Poisson de paramètre $t$. Pour un capital initial négatif, le déficit est immédiat. Pour un capital initial positif ou nul, les résultats demandés dépendent du gain moyen $r-c$ entre deux règlements.

- Si $c>r$, le déficit survient presque sûrement.
- Si $c=r$, la probabilité de déficit au rang $n$ tend vers $1/2$. On en déduit $\Pi(a)\ge 1/2$.
- Si $c<r$, le risque vaut $c/r$ en zéro et décroît exponentiellement avec le capital initial, au taux $1/c-1/r$.

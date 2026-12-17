# X M prime — Première composition de mathématiques 1994 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures de l’École polytechnique comporte quatorze questions en cinq parties. Elle étudie l’opérateur $A$ défini sur $\Omega=\mathbb R\setminus\pi\mathbb Z$ par

$$
A(f)(x)=f''(x)+\cot x\,f'(x).
$$

On reprend les notations $E_k^p$ et $E_k^i$ du sujet pour les fonctions réelles $C^k$ et $2\pi$-périodiques, respectivement paires et impaires. Les parties I et II traitent du prolongement aux points de $\pi\mathbb Z$. Les parties III et IV résolvent des équations linéaires, puis la partie V résout une équation non linéaire par itération.

## Partie I

### Q1

#### Solution

Soit $f\in E_1^i$. Par périodicité, $f(m\pi)=f(-m\pi)$ pour tout entier $m$. Par imparité, ces deux valeurs sont opposées. Ainsi $f(m\pi)=0$. Pour $t\ne 0$ assez petit, la $\pi$-périodicité de la cotangente donne

$$
f(m\pi+t)\cot(m\pi+t)=\frac{f(m\pi+t)-f(m\pi)}{t}\,\frac{t\cos t}{\sin t}.
$$

Le premier facteur tend vers $f'(m\pi)$ et le second vers $1$. Le produit est pair et $2\pi$-périodique sur $\Omega$, propriétés conservées par son unique prolongement continu. Ce prolongement appartient donc à $E_0^p$ et vérifie

$$
\boxed{(f\cot)(m\pi)=f'(m\pi).}
$$

### Q2

#### Solution

**a)** Dériver la relation de parité montre que $f'$ a la parité opposée à celle de $f$. Dériver la relation de périodicité montre que $f'$ est $2\pi$-périodique. Comme $f'$ est de classe $C^{k-1}$, on a $f'\in E_{k-1}^i$ si $f\in E_k^p$, et $f'\in E_{k-1}^p$ si $f\in E_k^i$. Enfin,

$$
\int_0^{2\pi}f'(x)\,dx=f(2\pi)-f(0).
$$

Cette intégrale est donc nulle.

**b)** Posons $G(x)=\int_0^x g(t)\,dt$. La différence $G(x+2\pi)-G(x)$ est constante en $x$, puisque sa dérivée est nulle. Cette constante vaut $\int_0^{2\pi}g(t)\,dt$, donc vaut zéro. Le changement de variable $t=-u$ montre que $G$ est paire si $g$ est impaire, et impaire si $g$ est paire.

Si $g\in E_{k-1}^i$, **les primitives dans $E_k^p$ sont les $G+C$, avec $C\in\mathbb R$**. Si $g\in E_{k-1}^p$, **l’unique primitive dans $E_k^i$ est $G$**, car elle doit s’annuler en $0$.

## Partie II

### Q3

#### Solution

**a)** Pour $f\in E_2^p$, Q2 donne $f'\in E_1^i$. Q1 appliquée à $f'$ donne

$$
\boxed{A(f)(m\pi)=2f''(m\pi).}
$$

**b)** Sur $\Omega$, la dérivée du produit $f'\sin$ donne l’identité suivante, qui s’étend à $\mathbb R$ par continuité.

$$
\boxed{\frac{d}{dx}\bigl(f'(x)\sin x\bigr)=A(f)(x)\sin x.}
$$

**c)** Si $A(f)=0$, le produit $f'\sin$ est constant et s’annule en $0$. Ainsi $f'=0$ sur $\Omega$, puis sur $\mathbb R$ par continuité. Comme les constantes sont annulées par $A$,

$$
\boxed{\ker A=\mathbb R\,\mathbf 1.}
$$

**d)** En intégrant l’identité de **b)**,

$$
\int_0^\pi A(f)(x)\sin x\,dx=[f'(x)\sin x]_0^\pi.
$$

**Cette intégrale est nulle.**

### Q4

#### Solution

Soit $h\in E_0^p$ tel que $\int_0^\pi h(u)\sin u\,du=0$. Posons

$$
H(y)=\int_0^y h(u)\sin u\,du.
$$

La fonction $h\sin$ est impaire et $2\pi$-périodique. Son intégrale sur une période est nulle, comme on le voit sur $[-\pi,\pi]$. D’après Q2, $H$ est paire et $2\pi$-périodique. Comme $H(0)=H(\pi)=0$, elle s’annule sur $\pi\mathbb Z$.

Soit $g=H/\sin$ sur $\Omega$. Au voisinage de $b=m\pi$, la continuité de $h$ et le développement de $\sin(b+t)$ donnent, après intégration,

$$
H(b+t)=(-1)^m h(b)\frac{t^2}{2}+o(t^2).
$$

Il en résulte

$$
g(b+t)=\frac{h(b)}{2}\,t+o(t).
$$

En posant $g(b)=0$, on obtient une fonction dérivable en $b$, avec $g'(b)=h(b)/2$. Sur $\Omega$,

$$
g'=h-g\cot.
$$

Comme $g(b+t)\cot(b+t)$ tend vers $h(b)/2$, la dérivée de $g$ est continue en $b$. Le quotient de $H$ par $\sin$ est impair et $2\pi$-périodique, et le prolongement conserve ces propriétés. Ainsi $g\in E_1^i$ et sa primitive nulle en $0$ appartient à $E_2^p$ par Q2. C’est la fonction

$$
\boxed{f(x)=\int_0^x\frac{\int_0^y h(u)\sin u\,du}{\sin y}\,dy.}
$$

L’intégrande désigne le prolongement $g$, y compris pour les multiples de $\pi$, où il vaut zéro. Sur $\Omega$, $g'+g\cot=h$ donne $A(f)=h$. L’égalité s’étend par continuité. Deux solutions normalisées en $0$ diffèrent d’une constante par Q3c, et cette constante est nulle.

### Q5

#### Solution

Notons $h_n=A(f_n)$. La limite uniforme $h$ appartient à $E_0^p$ et, par Q3d puis passage à la limite,

$$
\int_0^\pi h(x)\sin x\,dx=0.
$$

Notons $T(h)$ la solution de Q4 normalisée en $0$. Pour toute donnée $v$ vérifiant les hypothèses de Q4, on peut intégrer $v(u)\sin u$ de $0$ à $y$ ou prendre l’opposé de l’intégrale de $y$ à $\pi$. Pour $0<y<\pi$, cela donne

$$
|(T(v))'(y)|\le \|v\|_\infty\frac{1-|\cos y|}{\sin y}.
$$

Le quotient vaut $\sin y/(1+|\cos y|)$, donc est majoré par $1$. En intégrant, puis en utilisant la parité et la périodicité de $T(v)$,

$$
\|T(v)\|_\infty\le\pi\|v\|_\infty.
$$

La formule de Q4 donne la linéarité de $T$. Comme $f_n-f_n(0)=T(h_n)$ et que $f_n(0)\to f(0)$, la borne précédente donne la convergence uniforme de $f_n$ vers $f(0)+T(h)$. La limite simple imposée est donc cette fonction. **On a $f\in E_2^p$ et $A(f)=h$.**

### Q6

#### Solution

La parité et la périodicité font de $\xi$ et $\eta$ des points d’extremum de $f$ sur $\mathbb R$, même s’ils sont aux extrémités de $[0,\pi]$. Les dérivées premières y sont nulles, tandis que $f''(\xi)\le 0$ et $f''(\eta)\ge 0$. Sur $]0,\pi[$, le terme $f'\cot$ s’annule aux extrema. En $0$ ou $\pi$, on utilise Q3a. Dans tous les cas,

$$
\boxed{A(f)(\xi)\le 0.}
$$

$$
\boxed{A(f)(\eta)\ge 0.}
$$

## Partie III

### Q7

#### Solution

Soit $\mu>0$ et posons $h=(A-\mu I)(f)$ comme dans (1). Aux points $\xi$ et $\eta$ de Q6, on obtient

$$
\mu f(\xi)\le -h(\xi).
$$

$$
-\mu f(\eta)\le h(\eta).
$$

Comme $\|f\|_\infty=\max(f(\xi),-f(\eta))$, on en déduit

$$
\boxed{\|f\|_\infty\le\frac{\|h\|_\infty}{\mu}.}
$$

L’égalité a lieu pour les fonctions constantes. Les mêmes inégalités donnent $f\le 0$ si $h\ge 0$, et $f\ge 0$ si $h\le 0$.

### Q8

#### Solution

**a)** On a $P_n=\{P(\cos x):P\in\mathbb R_n[X]\}$. En effet, la formule d’addition donne

$$
\cos((k+1)x)=2\cos x\cos(kx)-\cos((k-1)x).
$$

Elle fournit des polynômes de degrés respectifs $0,\ldots,n$ qui forment une base de $\mathbb R_n[X]$. Avec $t=\cos x$ et $f(x)=P(\cos x)$, la dérivation donne sur $\Omega$

$$
A(f)(x)=(1-t^2)P''(t)-2tP'(t).
$$

L’égalité se prolonge par continuité. Le second membre est polynomial en $t$ de degré au plus $n$. Ainsi $A-\mu I$ induit un endomorphisme de $P_n$. Il est injectif par Q7, donc surjectif en dimension finie.

$$
\boxed{(A-\mu I)(P_n)=P_n.}
$$

**b)** Soit $h\in E_1^p$. Le théorème de Weierstrass donne des polynômes $p_j$ qui approchent uniformément la fonction continue $t\mapsto h(\arccos t)$ sur $[-1,1]$. On choisit l’erreur d’approximation inférieure ou égale à $2^{-j}$. Les fonctions $h_j(x)=p_j(\cos x)$ vérifient donc $\|h_j-h\|_\infty\le 2^{-j}$, la borne obtenue sur $[0,\pi]$ s’étendant à $\mathbb R$ par parité et périodicité. D’après **a)**, il existe un polynôme trigonométrique pair $f_j$ tel que

$$
(A-\mu I)(f_j)=h_j.
$$

Q7 appliquée aux différences donne

$$
\|f_{j+1}-f_j\|_\infty\le\frac{2^{-j-1}+2^{-j}}{\mu}.
$$

La série $\sum_j(f_{j+1}-f_j)$ converge normalement, donc $(f_j)$ converge uniformément vers une fonction $f$. Comme $A(f_j)=h_j+\mu f_j$ converge uniformément vers $h+\mu f$, Q5 donne $f\in E_2^p$ et $A(f)=h+\mu f$. **L’équation (1) admet cette unique solution** par Q7 appliquée à la différence de deux solutions.

## Partie IV

### Q9

#### Solution

Soit $f\in E_2^p$ tel que $A(f)=-2f$ et $f(0)=0$. Le second membre $-2f$ satisfait la condition intégrale de Q4 par Q3d. Choisissons $\delta\in]0,\pi[$ assez petit pour que $2\delta\tan(\delta/2)<1$, et posons $B=\max_{[0,\delta]}|f|$. Sur $[0,\delta]$, Q4 donne, en majorant l’intégrale intérieure par $2B(1-\cos y)$ en valeur absolue,

$$
|f(x)|\le 2B\int_0^x\tan(y/2)\,dy.
$$

Il s’ensuit que

$$
B\le 2\delta\tan(\delta/2)\,B.
$$

Donc $B=0$ et, par parité, **$f$ s’annule sur $[-\delta,\delta]$**.

### Q10

#### Solution

Pour $f_0(x)=\cos x$, on a $f_0\in E_2^p$ et $f_0(0)=1$. Sur $\Omega$, $(\cos x)'=-\sin x$ donne

$$
A(f_0)(x)=-2\cos x.
$$

Par continuité, cette égalité vaut sur $\mathbb R$. **La fonction $f_0=\cos$ convient.**

### Q11

#### Solution

Soit $f\in\ker(A+2I)$ et posons $g=f-f(0)f_0$. Q9 donne $g=0$ près de $0$. En un point de ce voisinage dans $]0,\pi[$, les données $g$ et $g'$ sont donc nulles. L’unicité du problème de Cauchy sur $]0,\pi[$ s’applique car les coefficients $\cot x$ et $2$ y sont continus. Ainsi $g=0$ sur $]0,\pi[$, puis sur $\mathbb R$ par continuité, parité et périodicité. Avec Q10,

$$
\boxed{\ker(A+2I)=\mathbb R\cos.}
$$

### Q12

#### Solution

Sur $]0,\pi[$, la théorie des équations linéaires d’ordre deux à coefficients continus donne un espace de solutions de **dimension $2$**. Posons $c(x)=\cos x$ et $L(x)=\log\cot(x/2)$. On a

$$
L'(x)=-\frac{1}{\sin x}.
$$

Ainsi $A(L)=0$ car $\sin x\,L'(x)$ est constante. Par la règle du produit et l’équation satisfaite par $c$,

$$
(A+2I)(cL-1)=2c'L'-2.
$$

Ce membre est nul. En $\pi/2$, $c$ vaut zéro et $cL-1$ vaut $-1$. Ces deux solutions sont donc indépendantes et les solutions s’écrivent, pour $b,d\in\mathbb R$,

$$
\boxed{f(x)=b\cos x+d\bigl(\cos x\log\cot(x/2)-1\bigr).}
$$

Lorsque $x\to 0^+$, $\cos x$ tend vers $1$ et $L(x)$ tend vers $+\infty$. **La limite vaut $b$ si $d=0$, $+\infty$ si $d>0$ et $-\infty$ si $d<0$.**

## Partie V

### Q13

#### Solution

On suppose $a>0$ et $h\in E_1^p$ strictement positive, avec $h(x)e^m\le a\le h(x)e^M$ pour tout $x$ et $m\le M$. On cherche à résoudre (2), soit $A(f)+a=he^f$. Notons $R_\mu$ l’application qui associe à une donnée de $E_1^p$ sa solution de (1) obtenue en Q8b. Elle est linéaire par unicité et renverse l’ordre par Q7. Pour tout $x$, posons

$$
G_x(t)=h(x)e^t-a-\mu t.
$$

Pour $\psi\in E_2^p$, la fonction $x\mapsto G_x(\psi(x))$ appartient à $E_1^p$. On peut donc poser

$$
S(\psi)=R_\mu\bigl(x\mapsto G_x(\psi(x))\bigr).
$$

La récurrence de l’énoncé s’écrit $\phi_{k+1}=S(\phi_k)$, avec $\phi_0=m$.

**a)** Comme $A(m)=0$,

$$
(A-\mu I)(\phi_1-m)=he^m-a.
$$

Le second membre est négatif ou nul, donc **$\phi_1\ge m$** par Q7.

**b)** Prenons

$$
\boxed{\mu_0=e^M\|h\|_\infty.}
$$

Si $\mu\ge\mu_0$, alors $G_x'(t)=h(x)e^t-\mu\le 0$ sur $[m,M]$. Puisque $R_\mu$ renverse l’ordre, $S$ préserve l’ordre sur les fonctions à valeurs dans $[m,M]$. D’autre part,

$$
(A-\mu I)(S(M)-M)=he^M-a.
$$

Le second membre est positif ou nul, donc $S(M)\le M$. Comme $S(m)\ge m$, la croissance de $S$ donne $m\le S(\psi)\le M$ dès que $m\le\psi\le M$. À partir de $\phi_1\ge\phi_0$, elle donne aussi $\phi_{k+1}\ge\phi_k$ par récurrence. **La suite est croissante et majorée par $M$ en tout point.**

### Q14

#### Solution

**a)** Conservons $\mu\ge\mu_0$ et posons $c=e^m\min_{[0,\pi]}h>0$. Sur $[m,M]$,

$$
|G_x'(t)|\le\mu-c.
$$

Par l’inégalité des accroissements finis et Q7, pour $\psi,\chi\in E_2^p$ à valeurs dans $[m,M]$,

$$
\|S(\psi)-S(\chi)\|_\infty\le \left(1-\frac{c}{\mu}\right)\|\psi-\chi\|_\infty.
$$

Le facteur $q=1-c/\mu$ appartient à $[0,1[$. On a donc pour $k\ge 0$

$$
\|\phi_{k+1}-\phi_k\|_\infty\le q^k\|\phi_1-\phi_0\|_\infty.
$$

La série des différences est normalement convergente. **La suite $(\phi_k)$ converge uniformément vers une fonction $\phi$ à valeurs dans $[m,M]$.**

**b)** L’exponentielle est lipschitzienne sur $[m,M]$, donc $he^{\phi_k}$ converge uniformément vers $he^\phi$. La récurrence donne

$$
A(\phi_{k+1})=he^{\phi_k}-a+\mu(\phi_{k+1}-\phi_k).
$$

Le membre de droite converge uniformément vers $he^\phi-a$. On obtient par Q5 que $\phi\in E_2^p$ et que

$$
\boxed{A(\phi)+a=he^\phi.}
$$

Pour toute donnée $a>0$ et $h$ comme dans l’énoncé, les bornes requises peuvent être prises égales à $m=\log(a/\max_{[0,\pi]}h)$ et $M=\log(a/\min_{[0,\pi]}h)$.

Si $f$ et $g$ résolvent (2), alors $A(f-g)=h(e^f-e^g)$. En un point où $f-g$ atteint un maximum strictement positif, le membre de gauche est négatif ou nul par Q6, tandis que celui de droite est strictement positif. Ainsi $f\le g$. En échangeant $f$ et $g$, on obtient l’inégalité inverse. **La solution est unique dans $E_2^p$.**

## Bilan

L’écriture sous forme de dérivée de produit donne l’image de $A$ et son noyau. Pour $\mu>0$, le signe aux extrema donne à la fois l’unicité de (1), la stabilité en norme uniforme et la comparaison nécessaire à l’itération de la partie V. Pour $\mu=-2$, le noyau périodique est engendré par $\cos$, tandis que la seconde solution sur $]0,\pi[$ diverge au voisinage de $0$.

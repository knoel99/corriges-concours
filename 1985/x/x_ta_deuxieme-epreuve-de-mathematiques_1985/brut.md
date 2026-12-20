# X TA — Deuxième épreuve de mathématiques 1985 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2bf23c5dc58754d5877aef1f070c25e9b9663115#diff-42547c923267a588ac807904388f82dac28dc57e1de52286bc2131d4af9f4e6c) |

## Présentation du sujet

L’épreuve de quatre heures comprend deux problèmes et onze questions. Le premier étudie les coefficients binomiaux de rang donné modulo un entier, puis deux familles de sous-séries de l’exponentielle. Sa partie III est indépendante des deux premières. Le second développe en série de Fourier le prolongement périodique de $x^2$, puis sa convolution avec une fonction périodique.

## Problème n° 1 — Partie I

### Q1

#### Solution

La somme $S_{p,q}(n)$ réunit les coefficients binomiaux de rang congru à $q$ modulo $p$.

$$
S_{p,q}(n)=\sum_{t=0}^{\lfloor(n-q)/p\rfloor}\binom{n}{pt+q}
$$

Une somme dont la borne supérieure est négative est vide. Posons $P_n(X)=(1+X)^n$. Pour $n>0$, le binôme évalué en $1$ et en $-1$ donne

$$
S_{2,0}(n)+S_{2,1}(n)=2^n
$$

$$
S_{2,0}(n)-S_{2,1}(n)=0
$$

En effet, chaque rang est affecté du signe de sa parité dans $P_n(-1)$. En additionnant et en soustrayant les deux équations, on obtient

$$
\boxed{S_{2,0}(n)=2^{n-1}}
$$

$$
\boxed{S_{2,1}(n)=2^{n-1}}
$$

### Q2

#### Solution

Soit $j=-\tfrac12+i\tfrac{\sqrt3}{2}$. On a $j^3=1$ et $1+j=e^{i\pi/3}$. Écrivons $S_r=S_{3,r}(n)$ pour cette question.

$$
P_n(j)=S_0+jS_1+j^2S_2
$$

Posons $c=\cos(n\pi/3)$ et $s=\sin(n\pi/3)$. En évaluant $P_n(1)$ puis en prenant les parties réelle et imaginaire de $P_n(j)=e^{in\pi/3}$, on obtient le système réel suivant.

$$
S_0+S_1+S_2=2^n
$$

$$
S_0-\frac{S_1+S_2}{2}=c
$$

$$
\frac{\sqrt3}{2}(S_1-S_2)=s
$$

Les deux premières équations donnent $S_0$ et $S_1+S_2$. La dernière donne $S_1-S_2$. On en déduit

$$
\boxed{S_{3,0}(n)=\frac{2^n+2c}{3}}
$$

$$
\boxed{S_{3,1}(n)=\frac{2^n-c+\sqrt3\,s}{3}}
$$

$$
\boxed{S_{3,2}(n)=\frac{2^n-c-\sqrt3\,s}{3}}
$$

Les corrections trigonométriques sont bornées. Pour $r\in\{0,1,2\}$, lorsque $n$ tend vers $+\infty$,

$$
\boxed{S_{3,r}(n)\sim\frac{2^n}{3}}
$$

### Q3

#### Solution

Écrivons $S_r=S_{4,r}(n)$ pour cette question. Pour $n\ge1$, les évaluations en $1$ et $-1$ donnent

$$
S_0+S_1+S_2+S_3=2^n
$$

$$
S_0-S_1+S_2-S_3=0
$$

Ainsi, les deux sommes $S_0+S_2$ et $S_1+S_3$ valent $2^{n-1}$. Comme $i^4=1$, l’évaluation en $i$ donne

$$
P_n(i)=(S_0-S_2)+i(S_1-S_3)
$$

D’autre part, $P_n(i)=2^{n/2}e^{in\pi/4}$. Posons $C=\cos(n\pi/4)$ et $D=\sin(n\pi/4)$. Les parties réelle et imaginaire donnent respectivement $S_0-S_2=2^{n/2}C$ et $S_1-S_3=2^{n/2}D$. Il vient

$$
\boxed{S_{4,0}(n)=2^{n-2}+2^{n/2-1}C}
$$

$$
\boxed{S_{4,1}(n)=2^{n-2}+2^{n/2-1}D}
$$

$$
\boxed{S_{4,2}(n)=2^{n-2}-2^{n/2-1}C}
$$

$$
\boxed{S_{4,3}(n)=2^{n-2}-2^{n/2-1}D}
$$

La valeur absolue de la correction est au plus $2^{n/2-1}$, qui est négligeable devant $2^{n-2}$. Pour tous les rangs $r$ de $0$ à $3$,

$$
\boxed{S_{4,r}(n)\sim\frac{2^n}{4}}
$$

## Problème n° 1 — Partie II

### Q1

#### Solution

Pour $p>0$, on pose $\alpha=e^{2i\pi/p}$. Si $p$ divise $\ell$, alors $\alpha^\ell=1$. Les termes de la somme valent tous un. Sinon, $\alpha^\ell\ne1$. Dans ce cas, la formule de la somme géométrique donne

$$
\sum_{m=1}^{p}\alpha^{\ell(m-1)}=\frac{1-(\alpha^\ell)^p}{1-\alpha^\ell}
$$

Le numérateur est nul, puisque $\alpha^p=1$. Ainsi, si $p$ divise $\ell$,

$$
\boxed{\sum_{m=1}^{p}\alpha^{\ell(m-1)}=p}
$$

Dans l’autre cas,

$$
\boxed{\sum_{m=1}^{p}\alpha^{\ell(m-1)}=0}
$$

### Q2

#### Solution

Le coefficient de $A_p$ d’indices $(u,v)$ est $\alpha^{(u-1)(v-1)}$. Comme $\overline\alpha=\alpha^{-1}$, la règle du produit matriciel donne

$$
(A_p\overline{A_p})_{u,v}=\sum_{m=1}^{p}\alpha^{(u-v)(m-1)}
$$

La différence $u-v$ est un multiple de $p$ seulement si $u=v$, car $|u-v|\le p-1<p$. La question précédente donne donc

$$
\boxed{A_p\overline{A_p}=pI_p}
$$

Le produit a pour déterminant $p^p\ne0$, d’où l’inversibilité de $A_p$ et la formule

$$
\boxed{A_p^{-1}=\frac{1}{p}\overline{A_p}}
$$

### Q3

#### Solution

On suppose $0\le q\le p-1<n$ comme dans l’énoncé. Si $m=pt+q$, alors $(\alpha^k)^m=\alpha^{kq}$. En regroupant les termes du binôme évalué en $\alpha^k$, on obtient, pour $0\le k\le p-1$,

$$
\sum_{q=0}^{p-1}\alpha^{kq}S_{p,q}(n)=(1+\alpha^k)^n
$$

Les inconnues sont rangées par $q$ croissant. Les lignes suivent l’ordre croissant des indices d’évaluation. Le coefficient en ligne $k+1$ et colonne $q+1$ est $\alpha^{kq}$. La matrice du système est donc $A_p$. La formule de l’inverse donne

$$
S_{p,q}(n)=\frac1p\sum_{k=0}^{p-1}\alpha^{-kq}(1+\alpha^k)^n
$$

Le terme de rang zéro vaut $2^n$ dans la somme. Pour $1\le k<p$, les termes de rangs $k$ et $p-k$ sont conjugués. Si $p$ est pair, $\alpha^{p/2}=-1$. Le terme de rang $p/2$ est donc nul puisque $n>0$. On utilise

$$
1+\alpha^k=2\cos\!\left(\frac{\pi k}{p}\right)e^{i\pi k/p}
$$

En prenant deux fois la partie réelle dans chaque paire, il vient

$$
\boxed{S_{p,q}(n)=\frac{2^n}{p}+\frac{2^{n+1}}{p}\sum_{k=1}^{\lfloor(p-1)/2\rfloor}\cos^n\!\left(\frac{\pi k}{p}\right)\cos\!\left(\frac{(n-2q)\pi k}{p}\right)}
$$

Pour $p=1$ ou $p=2$, la somme de correction est vide. Pour $p\ge3$ fixé, la somme qui multiplie $2^{n+1}/p$ est bornée en valeur absolue par $\lfloor(p-1)/2\rfloor\cos^n(\pi/p)$, qui tend vers zéro. Ainsi, à $p$ et $q$ fixés,

$$
\boxed{S_{p,q}(n)\sim\frac{2^n}{p}}
$$

Pour $p=2$, on retrouve la valeur exacte de la partie I. Pour $p=3$ et $p=4$, la somme de correction n’a que le terme $k=1$. Les formules d’addition du cosinus redonnent les trois expressions pour $p=3$ et les quatre expressions pour $p=4$.

## Problème n° 1 — Partie III

### Q1

#### Solution

Pour $r$ de $0$ à $2$, on considère

$$
f_r(x)=\sum_{t=0}^{\infty}\frac{x^{3t+r}}{(3t+r)!}
$$

Pour tout $x\in\mathbb C$, la série des modules de chaque $f_r(x)$ est majorée par $\sum_{m\ge0}|x|^m/m!=e^{|x|}$. Les trois séries convergent donc absolument. Pour $j=-\tfrac12+i\tfrac{\sqrt3}{2}$, les trois classes de rang dans la série de l’exponentielle donnent

$$
e^x=f_0(x)+f_1(x)+f_2(x)
$$

$$
e^{jx}=f_0(x)+jf_1(x)+j^2f_2(x)
$$

$$
e^{j^2x}=f_0(x)+j^2f_1(x)+jf_2(x)
$$

On multiplie respectivement ces relations par $1$, $j^{-r}$ et $j^{-2r}$, puis on les additionne. Le coefficient de $f_r$ vaut $3$. Les deux autres coefficients sont nuls par l’identité $1+j+j^2=0$. Ainsi,

$$
3f_r(x)=e^x+j^{-r}e^{jx}+j^{-2r}e^{j^2x}
$$

Posons $\theta_r=\sqrt3\,x/2-2\pi r/3$. Les deux derniers termes sont $e^{-x/2}e^{i\theta_r}$ et $e^{-x/2}e^{-i\theta_r}$. L’expression demandée, valable sur $\mathbb C$ pour $r\in\{0,1,2\}$, est

$$
\boxed{f_r(x)=\frac{e^x+2e^{-x/2}\cos\!\left(\frac{\sqrt3\,x}{2}-\frac{2\pi r}{3}\right)}{3}}
$$

### Q2

#### Solution

Pour $r\in\{0,1,2,3\}$, la série des modules de $\phi_r(x)=\sum_{t\ge0}x^{4t+r}/(4t+r)!$ est majorée par $e^{|x|}$. Les quatre séries convergent absolument pour tout $x$ complexe. Regroupons les rangs pairs et impairs dans les séries hyperboliques et trigonométriques.

$$
\cosh x=\phi_0(x)+\phi_2(x)
$$

$$
\cos x=\phi_0(x)-\phi_2(x)
$$

$$
\sinh x=\phi_1(x)+\phi_3(x)
$$

$$
\sin x=\phi_1(x)-\phi_3(x)
$$

Dans les séries trigonométriques, le signe $(-1)^m$ aux rangs $2m$ et $2m+1$ distingue les deux classes dans chaque parité : les rangs $4t$ et $4t+1$ ont le signe $+$, les rangs $4t+2$ et $4t+3$ le signe $-$. Par addition et soustraction,

$$
\boxed{\phi_0(x)=\frac{\cosh x+\cos x}{2}}
$$

$$
\boxed{\phi_1(x)=\frac{\sinh x+\sin x}{2}}
$$

$$
\boxed{\phi_2(x)=\frac{\cosh x-\cos x}{2}}
$$

$$
\boxed{\phi_3(x)=\frac{\sinh x-\sin x}{2}}
$$

## Problème n° 2

### Q1

#### Solution

Dans la convention de l’énoncé, $a_0$ est la moyenne de $f$. Avec $\frac{1}{2\pi}\int_0^{2\pi}t^2\,dt=\frac{1}{2\pi}\cdot\frac{8\pi^3}{3}$, on obtient

$$
\boxed{a_0=\frac{4\pi^2}{3}}
$$

Soit $n\ge1$. Par intégration par parties et par périodicité du sinus et du cosinus,

$$
\int_0^{2\pi}t\sin(nt)\,dt=-\frac{2\pi}{n}
$$

$$
\int_0^{2\pi}t\cos(nt)\,dt=0
$$

Une autre intégration par parties sur $t^2$ donne des termes de bord nuls pour $a_n$ (car $\sin(2n\pi)=0$) et égaux à $-4\pi^2/n$ pour $b_n$ (car $\cos(2n\pi)=1$). Avec ces deux intégrales, on obtient

$$
a_n=-\frac{2}{n\pi}\int_0^{2\pi}t\sin(nt)\,dt
$$

$$
b_n=-\frac{4\pi}{n}+\frac{2}{n\pi}\int_0^{2\pi}t\cos(nt)\,dt
$$

Par conséquent,

$$
\boxed{a_n=\frac{4}{n^2}}
$$

$$
\boxed{b_n=-\frac{4\pi}{n}}
$$

Soit $L_x$ la moyenne des limites latérales de $f$ en $x$. Pour trouver la limite de la somme partielle $g_N(x)$, on insère les intégrales des coefficients et on utilise le noyau pair $D_N(u)=1+2\sum_{n=1}^N\cos(nu)$. Son intégrale sur $[0,\pi]$ vaut $\pi$. Par sommation géométrique, pour $0<u\le\pi$,

$$
D_N(u)=\frac{\sin((N+\tfrac12)u)}{\sin(u/2)}
$$

En repliant l’intégrale sur $[0,\pi]$, on obtient

$$
g_N(x)-L_x=\frac1{2\pi}\int_0^\pi\frac{f(x-u)+f(x+u)-2L_x}{\sin(u/2)}\sin((N+\tfrac12)u)\,du
$$

Le quotient est de classe $\mathcal C^1$ par morceaux sur $[0,\pi]$ après prolongement en $0$. En effet, près de $0$ son numérateur est un polynôme en $u$ sans terme constant et son dénominateur a un zéro simple. Une intégration par parties sur chacun des morceaux donne une intégrale d’ordre $O(1/N)$. Ainsi, $g(x)=L_x$. Par conséquent, **$g(x)=f(x)$ hors de $2\pi\mathbb Z$**. En $2k\pi$, les limites à gauche et à droite valent respectivement $4\pi^2$ et $0$. Leur moyenne donne **$g(2k\pi)=2\pi^2$**, avec $f(2k\pi)=0$.

En $0$, tous les sinus sont nuls et tous les cosinus valent $1$. La somme des inverses des carrés, notée $S_1$, vérifie donc

$$
2\pi^2=\frac{4\pi^2}{3}+4S_1
$$

$$
\boxed{\sum_{n=1}^{\infty}\frac{1}{n^2}=\frac{\pi^2}{6}}
$$

En $\pi$, on a $g(\pi)=\pi^2$ et $\cos(n\pi)=(-1)^n$. Notons $S_2$ la somme alternée des inverses des carrés dont le premier terme vaut $1$. On obtient

$$
\pi^2=\frac{4\pi^2}{3}-4S_2
$$

$$
\boxed{\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n^2}=\frac{\pi^2}{12}}
$$

### Q2

#### Solution

La périodicité de $f$ donne $F(x+2\pi)=F(x)$ pour tout $x$ réel. Pour $0\le x<2\pi$, on a $x-t\in[0,2\pi[$ lorsque $0\le t\le x$. Lorsque $x<t\le2\pi$, on utilise le représentant $x-t+2\pi$ dans $[0,2\pi[$. Ainsi,

$$
\boxed{F(x)=\int_0^x h(t)(x-t)^2\,dt+\int_x^{2\pi}h(t)(x-t+2\pi)^2\,dt}
$$

Le choix de la valeur de l’intégrande au point isolé $t=x$ est sans effet. En développant les carrés, on fait intervenir les fonctions $x\mapsto\int_0^x t^j h(t)\,dt$ pour $j\in\{0,1,2\}$. Elles sont continues sur $[0,2\pi]$ car $t^j h(t)$ y est bornée. La formule affichée définit donc une fonction continue sur le segment fermé. Aux deux extrémités, elle vaut $\int_0^{2\pi}h(t)(2\pi-t)^2\,dt$. Le raccord périodique montre que **$F$ est continue sur $\mathbb R$.**

### Q3

#### Solution

Fixons $x$. Sur l’intervalle d’intégration, $f(x-t)$ et $g(x-t)$ coïncident sauf lorsque $t-x\in 2\pi\mathbb Z$. Ces points ne modifient pas l’intégrale. En intégrant la série de $g(x-t)$ terme à terme comme le permet l’énoncé, et en développant $\cos(n(x-t))$ et $\sin(n(x-t))$, on obtient

$$
F(x)=A_0+\sum_{n=1}^{\infty}\bigl(A_n\cos(nx)+B_n\sin(nx)\bigr)
$$

Avec $\alpha_0,\alpha_n,\beta_n$ les coefficients de Fourier de $h$ dans la même convention, les coefficients de cette série sont

$$
\boxed{A_0=2\pi a_0\alpha_0}
$$

$$
\boxed{A_n=\pi(a_n\alpha_n-b_n\beta_n)}
$$

$$
\boxed{B_n=\pi(a_n\beta_n+b_n\alpha_n)}
$$

L’intégrale de $h$ sur la période vaut $2\pi\alpha_0$. Ses intégrales contre les cosinus valent $\pi\alpha_n$ et celles contre les sinus valent $\pi\beta_n$. En développant l’intégrale du carré de l’écart entre $h$ et sa somme partielle de Fourier, l’orthogonalité donne

$$
\pi\sum_{n=1}^N(\alpha_n^2+\beta_n^2)\le\int_0^{2\pi} h(t)^2\,dt
$$

Ainsi, $\sum_{n\ge1}(\alpha_n^2+\beta_n^2)$ converge. Il en est de même de $\sum_{n\ge1}(a_n^2+b_n^2)$ par les formules de Q1. L’inégalité de Cauchy–Schwarz donne alors $\sum_{n\ge1}(|A_n|+|B_n|)<\infty$. Cette convergence normale permet, par intégration et orthogonalité, d’identifier $A_0,A_n,B_n$ aux coefficients de Fourier de $F$.

Prenons $h(t)=f(-t)$. Le changement de variable $u=2\pi-t$ donne $\alpha_0=a_0$ et $\alpha_n=a_n$. Comme le sinus est impair, $\beta_n=-b_n$. Les termes sinus s’annulent. Le coefficient de $\cos(nx)$ vaut alors $\pi(a_n^2+b_n^2)$. En évaluant la série en $0$, avec $S_3$ la somme des inverses des puissances quatrièmes,

$$
F(0)=\frac{32\pi^5}{9}+16\pi S_3+16\pi^3 S_1
$$

D’après la définition intégrale,

$$
F(0)=\int_0^{2\pi} f(-t)^2\,dt
$$

Sur $]0,2\pi[$, on a $f(-t)=(2\pi-t)^2$. Il vient

$$
F(0)=\frac{32\pi^5}{5}
$$

En reportant $S_1=\pi^2/6$, on trouve $16\pi S_3=8\pi^5/45$. Finalement,

$$
\boxed{\sum_{n=1}^{\infty}\frac1{n^4}=\frac{\pi^4}{90}}
$$

## Bilan

Les évaluations du binôme aux racines de l’unité donnent les sommes exactes par classe et l’équivalent $2^n/p$. Le regroupement des termes de l’exponentielle donne des expressions élémentaires pour les sous-séries de la partie III. Dans le problème 2, la valeur moyenne aux sauts permet d’évaluer $S_1$. L’évaluation en $\pi$ donne $S_2$ et la convolution avec la fonction réfléchie donne $S_3$.

# HEC Toutes options — Mathématiques II 1983 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Première partie

### Question 1

Avec $q=1+x+x^2$, on a $f_1=1/q$, $g_1=x/q$, $h_1=x^2/q$, d’où

$$
f'_1=-\frac{2x+1}{q^2},\qquad g'_1=\frac{1-x^2}{q^2},\qquad h'_1=\frac{x(x+2)}{q^2}.
$$

Le dénominateur est positif. Le tableau donne, pour chaque fonction, les abscisses et les valeurs dans leur ordre de parcours.

| Fonction | Abscisses successives | Variations et valeurs |
|---|---|---|
| $f_1$ | $-\infty,\ -1/2,\ +\infty$ | $0\nearrow4/3\searrow0$ |
| $g_1$ | $-\infty,\ -1,\ 1,\ +\infty$ | $0\searrow-1\nearrow1/3\searrow0$ |
| $h_1$ | $-\infty,\ -2,\ 0,\ +\infty$ | $1\nearrow4/3\searrow0\nearrow1$ |

![Les trois fonctions rationnelles dans un même repère orthonormal.](figures/variations-1983.svg)

### Question 2

La dérivation donne

$$
f''_1=\frac{6x(x+1)}{q^3},\qquad
g''_1=\frac{2(x^3-3x-1)}{q^3},\qquad
h''_1=-\frac{2(x^3+3x^2-1)}{q^3}.
$$

Le premier numérateur s’annule en $-1$ et $0$ en changeant de signe. Pour $p(x)=x^3-3x-1$, la dérivée $3(x^2-1)$ a pour zéros $-1,1$. On a $p(-1)=1$ et $p(1)=-3$. Compte tenu des limites en $\pm\infty$, il existe trois racines simples, une sur chacun des trois intervalles de monotonie. Enfin $x^3+3x^2-1=-p(-1-x)$, donc trois nouvelles racines simples. **Il y a respectivement deux, trois et trois points d’inflexion.**

En approchant les racines de $p$ par dichotomie, on trouve $-1{,}53209$, $-0{,}34730$ et $1{,}87939$. Les ordonnées et les pentes s’obtiennent en évaluant la fonction et sa dérivée avant arrondi.

| Courbe | Abscisse | Ordonnée | Pente |
|---|---:|---:|---:|
| $f_1$ | $-1$ | $1$ | $1$ |
| $f_1$ | $0$ | $1$ | $-1$ |
| $g_1$ | $-1{,}53$ | $-0{,}84$ | $-0{,}41$ |
| $g_1$ | $-0{,}35$ | $-0{,}45$ | $1{,}47$ |
| $g_1$ | $1{,}88$ | $0{,}29$ | $-0{,}06$ |
| $h_1$ | $-2{,}88$ | $1{,}29$ | $0{,}06$ |
| $h_1$ | $-0{,}65$ | $0{,}55$ | $-1{,}47$ |
| $h_1$ | $0{,}53$ | $0{,}16$ | $0{,}41$ |

## Deuxième partie

### Question 1

Pour $0\le x\le1$, $(1-x)q(x)=1-x^3\le1$ et $q(x)\ge1+x>0$. Ainsi

$$
\boxed{1-x\le\frac1{q(x)}\le\frac1{1+x}.}
$$

### Question 2

Pour $n\ge2$,

$$
\frac1{n+1}=\int_0^1(1-t)^n\,dt\le I_n\le \int_0^1(1+t)^{-n}\,dt
=\frac{1-2^{1-n}}{n-1}\le\frac1{n-1}.
$$

Les deux bornes extrêmes multipliées par $n$ tendent vers 1. **$I_n\sim1/n$.**

### Question 3

Pour $n\ge3$, le changement $u=1-t$ donne $\int_0^1t(1-t)^n\,dt=1/(n+1)-1/(n+2)=1/((n+1)(n+2))$. Posons $H_j=\int_1^2 u^{-j}\,du=(1-2^{1-j})/(j-1)$ pour $j>1$. Avec $u=1+t$,

$$
\int_0^1\frac{t\,dt}{(1+t)^n}=H_{n-1}-H_n
=\frac{1-2^{2-n}}{n-2}-\frac{1-2^{1-n}}{n-1}.
$$

Cette expression est $1/((n-2)(n-1))+O(2^{-n})$, donc est équivalente à $1/n^2$, comme la première intégrale. Par II.1, ces deux intégrales encadrent $J_n$. **$J_n\sim1/n^2$.**

### Question 4

Pour $n\ge4$, après $u=1-t$,

$$
\int_0^1 t^2(1-t)^n\,dt=\frac1{n+1}-\frac2{n+2}+\frac1{n+3}
=\frac{2}{(n+1)(n+2)(n+3)}.
$$

Après $u=1+t$, l’autre intégrale vaut

$$
\int_0^1\frac{t^2\,dt}{(1+t)^n}
=H_{n-2}-2H_{n-1}+H_n
=\frac{1-2^{3-n}}{n-3}-2\frac{1-2^{2-n}}{n-2}+\frac{1-2^{1-n}}{n-1}.
$$

En réunissant les termes sans puissance de 2, on trouve $2/((n-3)(n-2)(n-1))+O(2^{-n})$. Les deux intégrales sont équivalentes à $2/n^3$ et encadrent $K_n$. **$K_n\sim2/n^3$.**

## Troisième partie

### Question 1

On obtient

$$
I_1=\left[\frac2{\sqrt3}\arctan\frac{2t+1}{\sqrt3}\right]_0^1
=\frac2{\sqrt3}\left(\frac\pi3-\frac\pi6\right)
=\boxed{\frac{\pi\sqrt3}{9}}.
$$

### Question 2

Puisque $(2t+1)^2=4q(t)-3$, on a

$$
\left(\frac{2t+1}{q(t)^n}\right)'=(2-4n)q(t)^{-n}+3nq(t)^{-n-1}.
$$

Après intégration sur $[0,1]$, le membre de gauche vaut $3^{1-n}-1$. Ainsi

$$
\boxed{I_{n+1}=\frac{2(2n-1)}{3n}I_n+\frac1n(3^{-n}-1/3).}
$$

En posant $L=\pi\sqrt3$, les trois substitutions successives donnent

| Intégrale | Valeur exacte | Au millième |
|---|---|---:|
| $I_2$ | $2L/27$ | $0{,}403$ |
| $I_3$ | $-1/9+2L/27$ | $0{,}292$ |
| $I_4$ | $-2/9+20L/243$ | $0{,}226$ |

### Question 3

L’identité $2t=q'(t)-1$ donne $2J_n+I_n=\int_0^1 q'(t)q(t)^{-n}\,dt=B_n$, où $B_1=\ln3$ et $B_n=(1-3^{1-n})/(n-1)$ pour $n\ge2$. L’identité $t^2=q(t)-t-1$ donne alors, avec $I_0=1$,

$$
\boxed{J_n=\frac{B_n-I_n}{2},\qquad K_n=I_{n-1}-\frac{B_n+I_n}{2}.}
$$

En conservant $L=\pi\sqrt3$, les valeurs sont

| $n$ | $J_n$ | Au millième | $K_n$ | Au millième |
|---:|---|---:|---|---:|
| $1$ | $\ln(3)/2-L/18$ | $0{,}247$ | $1-\ln(3)/2-L/18$ | $0{,}148$ |
| $2$ | $1/3-L/27$ | $0{,}132$ | $-1/3+2L/27$ | $0{,}070$ |
| $3$ | $5/18-L/27$ | $0{,}076$ | $-1/6+L/27$ | $0{,}035$ |

## Quatrième partie

### Question 1

En 0, toutes les fonctions sont continues. En $+\infty$ elles sont respectivement équivalentes à $t^{-2n}$, $t^{1-2n}$ et $t^{2-2n}$. L’intégrale de $t^p$ converge à l’infini lorsque $p<-1$. Pour $n$ entier positif, **$I'_n$ converge pour $n\ge1$, et $J'_n,K'_n$ pour $n\ge2$**. Les deux autres intégrales du rang 1 divergent vers $+\infty$.

### Question 2

Avec $L=\pi\sqrt3$, l’arctangente de III.1 tend vers $\pi/2$ en $+\infty$, d’où $I'_1=2L/9$. Pour $n\ge1$, $(2t+1)/q(t)^n\to0$, donc l’intégration de l’identité de III.2 donne $I'_{n+1}=2(2n-1)I'_n/(3n)-1/(3n)$. Pour $n\ge2$, $\int_0^{+\infty}q'(t)q(t)^{-n}\,dt=1/(n-1)$. Ainsi $J'_n=(1/(n-1)-I'_n)/2$ et $K'_n=I'_{n-1}-I'_n-J'_n$. Les résultats sont

| $n$ | $I'_n$ | $J'_n$ | $K'_n$ |
|---:|---|---|---|
| $1$ | $2L/9$ | diverge | diverge |
| $2$ | $-1/3+4L/27$ | $2/3-2L/27$ | $-1/3+4L/27$ |
| $3$ | $-1/2+4L/27$ | $1/2-2L/27$ | $-1/3+2L/27$ |

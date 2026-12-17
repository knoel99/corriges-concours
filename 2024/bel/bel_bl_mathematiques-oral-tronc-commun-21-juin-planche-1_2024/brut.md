# BEL BL — Mathématiques (oral, tronc commun) — 21 juin, planche 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a9c98e732c7109980c262430d6d70a39367fcec4#diff-4c7d9e82f1fc54d62346a3141b3110669feb72cb073b6871f5fd45f2ec061acb) |

## Présentation du sujet

Cette planche de l’oral de mathématiques de l’ENS Paris en voie B/L comporte deux exercices indépendants. Le premier étudie une variable à densité, une variable entière qui en dépend et le minimum d’un échantillon indépendant. Le second classe les limites d’une suite récurrente positive selon sa valeur initiale. Le sujet prévoit 90 minutes de préparation et environ 30 minutes d’interrogation.

## Exercice 1

### Q1

#### Solution

La densité est nulle sur $]-\infty,1]$. Ainsi, pour tout $t\le 1$,

$$
\boxed{\mathbb{P}(X>t)=1}
$$

Pour $t>1$, on intègre la densité de $t$ à $+\infty$. Une primitive de $\alpha x^{-\alpha-1}$ est $-x^{-\alpha}$, qui tend vers $0$ en $+\infty$. Il vient

$$
\boxed{\mathbb{P}(X>t)=t^{-\alpha}}
$$

### Q2

#### Solution

La variable $X$ est positive presque sûrement. Son espérance, éventuellement infinie, est donnée par

$$
\mathbb{E}[X]=\alpha\int_1^{+\infty}x^{-\alpha}\,\mathrm{d}x
$$

Pour $\alpha\ne 1$, la primitive $x^{1-\alpha}/(1-\alpha)$ de $x^{-\alpha}$ admet une limite finie en $+\infty$ exactement lorsque $\alpha>1$. Pour $\alpha=1$, la primitive $\ln x$ diverge en $+\infty$. **L’espérance est donc finie si et seulement si $\alpha>1$.** Dans ce cas, l’évaluation de l’intégrale donne

$$
\boxed{\mathbb{E}[X]=\frac{\alpha}{\alpha-1}}
$$

### Q3

#### Solution

Puisque $X>1$ presque sûrement, $Y=\lceil\ln X\rceil$ prend ses valeurs dans $\mathbb{N}^{*}$ presque sûrement. Pour tout entier $k\ge 1$, l’événement $\{Y=k\}$ équivaut à $X\in]\mathrm{e}^{k-1},\mathrm{e}^{k}]$ par définition de la partie entière supérieure et par croissance de l’exponentielle. Par différence de probabilités de queue,

$$
\mathbb{P}(Y=k)=\mathbb{P}(X>\mathrm{e}^{k-1})-\mathbb{P}(X>\mathrm{e}^{k})
$$

La Q1 donne, y compris pour $k=1$,

$$
\boxed{\mathbb{P}(Y=k)=(1-\mathrm{e}^{-\alpha})\,\mathrm{e}^{-\alpha(k-1)}}
$$

Pour $k\le 0$, la probabilité est nulle. **$Y$ suit la loi géométrique de paramètre $1-\mathrm{e}^{-\alpha}$ sur $\mathbb{N}^{*}$.**

### Q4

#### Solution

Pour tout $n\ge 1$, on a $Y_n>1$ presque sûrement. Pour $t\le 0$, la probabilité demandée vaut donc $1$ et **la limite vaut $1$**.

Soit $t>0$. L’événement $\{n(Y_n-1)>t\}$ se produit exactement lorsque tous les $X_i$ dépassent $1+t/n$. Par indépendance et d’après Q1,

$$
\mathbb{P}\bigl(n(Y_n-1)>t\bigr)=\left(1+\frac{t}{n}\right)^{-\alpha n}
$$

Comme $\ln(1+h)/h$ tend vers $1$ lorsque $h$ tend vers $0$, on obtient

$$
\lim_{n\to+\infty} n\ln\!\left(1+\frac{t}{n}\right)=t
$$

Par continuité de l’exponentielle,

$$
\boxed{\lim_{n\to+\infty}\mathbb{P}\bigl(n(Y_n-1)>t\bigr)=\mathrm{e}^{-\alpha t}}
$$

## Exercice 2

### Q1

#### Solution

Comme $u_0>0$ et que le carré d’un terme strictement positif est strictement positif, la récurrence donne $u_n>0$ pour tout $n$. Si la suite admet une limite finie, le numérateur $u_n^2$ reste borné. Alors $u_{n+1}=u_n^2/(n+1)$ tend vers $0$, qui est aussi la limite de $(u_n)$. La positivité exclut une limite égale à $-\infty$.

**Les deux limites possibles sont $0$ et $+\infty$.**

### Q2

#### Solution

**(2a)** Pour tout $n\in\mathbb{N}$, la positivité permet d’écrire

$$
\frac{u_{n+1}}{u_n}=\frac{u_n}{n+1}
$$

Si $u_{n+1}\le u_n$, ce quotient donne $u_n\le n+1$. Il s’ensuit que $u_{n+1}<n+2$. Le même quotient au rang $n+1$ donne alors $u_{n+2}<u_{n+1}$. En partant de $u_{p+1}\le u_p$, cette implication montre par récurrence que la suite est décroissante à partir du rang $p$. Elle est minorée par $0$, donc elle converge. **Sa limite est $0$ d’après Q1.**

**(2b)** Si l’hypothèse de (2a) échoue, on a $u_{n+1}>u_n$ pour tout $n$. Le quotient donne alors $u_n>n+1$ pour tout $n$. **La suite est strictement croissante et tend vers $+\infty$.**

### Q3

#### Solution

Si $u_p\le p+1$, le quotient de Q2 donne $u_{p+1}\le u_p$. La question (2a) montre que **la suite converge vers $0$**.

### Q4

#### Solution

Supposons $u_n\ge n+2$ à un rang $n$. La croissance du carré sur les réels positifs donne

$$
u_{n+1}\ge\frac{(n+2)^2}{n+1}
$$

Or

$$
\frac{(n+2)^2}{n+1}=n+3+\frac{1}{n+1}
$$

Ainsi $u_{n+1}\ge n+3$. En partant de $u_p\ge p+2$, on obtient par récurrence $u_n\ge n+2$ pour tout $n\ge p$. **La suite tend donc vers $+\infty$.**

### Q5

#### Solution

Notons $u_n(x)$ le terme de rang $n$ de la suite de valeur initiale $x>0$. Pour tout $n$, la fonction $x\mapsto u_n(x)$ est continue et strictement croissante sur $]0,+\infty[$, par récurrence et par composition avec la fonction $s\mapsto s^2/(n+1)$.

Comme $u_1(1)=1$, la preuve de (2a) donne $u_n(1)\le 1$ pour tout $n$. D’après la récurrence de Q4, $u_n(2)\ge n+2$ pour tout $n$. Par le théorème des valeurs intermédiaires et la stricte croissance de $x\mapsto u_n(x)$, il existe un unique $a_n\in[1,2]$ tel que

$$
u_n(a_n)=n+1
$$

La relation de récurrence donne $u_{n+1}(a_n)=n+1$, tandis que $u_{n+1}(a_{n+1})=n+2$. La stricte croissance de $x\mapsto u_{n+1}(x)$ entraîne $a_n<a_{n+1}$. La suite $(a_n)$ est croissante et majorée par $2$. Elle converge vers un réel $a$ tel que

$$
\boxed{a\in[1,2]}
$$

Si $0<x<a$, alors $x<a_n$ pour un certain $n$. On obtient $u_n(x)<n+1$ et Q3 donne **la convergence vers $0$**. Si $x>a$, alors $x>a_n$ pour tout $n$, d’où $u_n(x)>n+1$ pour tout $n$. Par comparaison, **la suite tend vers $+\infty$**.

## Bilan

La probabilité de queue de $X$ permet de calculer les masses de $Y$ et la limite associée au minimum renormalisé. Pour la suite récurrente, le quotient de deux termes consécutifs sépare les deux régimes de variation. En cherchant la valeur initiale qui atteint le seuil $n+1$ au rang $n$, on obtient une suite croissante dont la limite donne le seuil recherché.

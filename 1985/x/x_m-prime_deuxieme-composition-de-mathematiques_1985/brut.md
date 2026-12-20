# X M prime — Deuxième composition de mathématiques 1985 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a37e00e1f9d661a205725628a6ccc318ebd37b6#diff-d99474d0f2b8c4d7c704b7c3ee8a27c50a7d23b15cc2fb84238ee6e754e2e51e) |

## Présentation du sujet

Cette épreuve de quatre heures étudie l’ensemble $E$ des réels pour lesquels converge l’intégrale ci-dessous. Pour $x\in E$, on pose

$$\varphi(x)=\int_0^{+\infty} f(t)e^{-x\lambda(t)}\,dt.$$

La fonction $f$ est intégrable sur tout segment de $\mathbb R_+$ et $\lambda$ est positive, croissante au sens large et non bornée. En particulier, $\lambda(t)\to+\infty$. Pour $A\ge 0$, on note

$$F_A(x)=\int_0^A f(t)e^{-x\lambda(t)}\,dt.$$

Le poids est borné et monotone en $t$ sur chaque segment, ce qui assure l’existence de ces intégrales tronquées. La partie I traite le cas $f\ge 0$, la partie II autorise les changements de signe, et la partie III donne des conditions pour retrouver la convergence en $x=0$ à partir de la limite de $\varphi$ à droite.

## Partie I

### Q1

#### Solution

Si $x\in E$ et $y\ge x$, la positivité de $f$ et de $\lambda$ donne

$$f(t)e^{-y\lambda(t)}\le f(t)e^{-x\lambda(t)}.$$

Par comparaison, $y\in E$. Un tel ensemble non vide est $\mathbb R$ s’il est non minoré.

Dans le cas minoré, posons $a=\inf E$. Pour tout $y>a$, la définition de l’infimum fournit $x\in E$ avec $x<y$, d’où $y\in E$. La forme de la demi-droite dépend de l’appartenance de sa borne à l’ensemble.

$$\boxed{E\in\{\mathbb R,\ ]a,+\infty[,\ [a,+\infty[\}}$$

### Q2

#### Solution

**a.** Prenons $f(t)=e^{\lambda(t)^2}$. Pour $x$ fixé, $\lambda(t)^2-x\lambda(t)\ge 0$ dès que $t$ est assez grand. L’intégrande est alors au moins égal à $1$, donc **$E=\varnothing$**.

**b.** Prenons $f(t)=e^{-t-\lambda(t)^2}$. En complétant le carré, on obtient, pour tout $x\in\mathbb R$,

$$f(t)e^{-x\lambda(t)}\le e^{x^2/4}e^{-t}.$$

Le majorant est intégrable sur $\mathbb R_+$, donc **$E=\mathbb R$**.

**c.** Choisissons par récurrence une suite d’entiers positifs $(T_n)_{n\ge1}$. Imposons $T_{n+1}\ge T_n+2$ et $\lambda(T_n)\ge n$, ce que permet la croissance vers l’infini de $\lambda$.

Pour une suite positive $(w_n)$, posons $f=w_n$ sur $[T_n,T_n+1[$ et $f=0$ ailleurs. Cette fonction est en escalier sur chaque segment.

En zéro, la masse du $n$-ième créneau vaut $w_n$. Pour $x>0$, sa contribution pondérée est au plus $w_ne^{-xn}$. Pour $x<0$, elle est au moins $w_ne^{|x|n}$.

- Avec $w_n=1$, les masses pondérées sont sommables pour $x>0$. Elles ne tendent pas vers zéro pour $x\le 0$. On obtient **$E=]0,+\infty[$**.
- Avec $w_n=n^{-2}$, les masses sont sommables pour $x\ge0$. Pour $x<0$, le minorant $n^{-2}e^{|x|n}$ tend vers $+\infty$, d’où **$E=[0,+\infty[$**.

### Q3

#### Solution

**a.** La fonction $\lambda$ est bornée sur $[0,A]$. Le poids $e^{-x\lambda(t)}$ dépend donc continûment du paramètre, uniformément en la variable d’intégration au voisinage de chaque $x_0$. Ainsi $F_A$ est continue.

Si $x_0\in E$, alors pour $x\ge x_0$,

$$|\varphi(x)-F_A(x)|\le \int_A^{+\infty} f(t)e^{-x_0\lambda(t)}\,dt.$$

Le majorant tend vers zéro quand $A\to+\infty$. La convergence des intégrales tronquées est donc uniforme sur $[x_0,+\infty[$. **$\varphi$ est continue à droite en $x_0$.**

**b.** Pour $x_0$ intérieur à $E$, choisissons $b\in E$ avec $b<x_0$.

L’estimation précédente en $b$ donne la convergence uniforme des $F_A$ sur $[b,+\infty[$, d’où la **continuité en $x_0$**.

### Q4

#### Solution

**a.** Soit $M$ un majorant de $\varphi$ sur $E$. Pour tout $x>a$, la positivité de l’intégrande donne $F_A(x)\le M$.

À troncature fixée, la continuité de $F_A$ en $a$ donne $F_A(a)\le M$. Comme $F_A(a)$ croît avec $A$, il admet une limite finie. **Ainsi $a\in E$.**

**b.** Si $a\notin E$, la contraposée de la question précédente montre que $\varphi$ est non majorée sur $E$. La comparaison des intégrandes montre aussi que $\varphi$ est décroissante au sens large. Il s’ensuit que

$$\boxed{\lim_{x\downarrow a}\varphi(x)=+\infty}.$$

### Q5

#### Solution

Notons $S(x)$ la somme de la série pondérée pour $x>0$ et $\ell$ sa limite à droite en zéro.

Pour tout $x\ge0$, désignons par $S_N(x)$ la somme partielle jusqu’au rang $N$. Par positivité, pour $x>0$,

$$S_N(x)\le S(x).$$

En faisant tendre $x$ vers zéro à $N$ fixé, on obtient $S_N(0)\le\ell$. Les sommes partielles en zéro, croissantes et majorées, convergent vers un réel $S\le\ell$.

Pour $x>0$, chaque facteur $e^{-x\alpha_n}$ est au plus $1$, donc $S(x)\le S$. À la limite, $\ell\le S$. Ainsi

$$\boxed{\sum_n u_n=\ell}.$$

## Partie II

### Q1

#### Solution

**a.** Pour $y>0$, posons $k_y(t)=y\lambda'(t)e^{-y\lambda(t)}$. Ce poids est positif ou nul, car $\lambda$ est croissante et donc $\lambda'\ge0$. Il est l’opposé de la dérivée de $t\mapsto e^{-y\lambda(t)}$, d’où

$$\int_0^{+\infty} k_y(t)\,dt=e^{-y\lambda(0)}.$$

Comme $|Gk_y|\le\|G\|_\infty k_y$, **$\psi(y)=\int_0^{+\infty}G(t)k_y(t)\,dt$ converge absolument**.

**b.** Soit $x\in E$. La fonction $G_x(T)=F_T(x)$ est continûment dérivable, bornée et de limite $\varphi(x)$. Pour $y>0$, l’intégration par parties donne (le terme en $t=0$ est nul, car $G_x(0)=F_0(x)=0$)

$$F_A(x+y)=G_x(A)e^{-y\lambda(A)}+\int_0^A G_x(t)k_y(t)\,dt.$$

Le terme de bord tend vers zéro et le second terme converge d’après a. Ainsi $x+y\in E$ et

$$\boxed{\varphi(x+y)=\int_0^{+\infty}G_x(t)k_y(t)\,dt}.$$

On retrouve le même raisonnement d’ordre qu’en I.1. **$E$ est vide, égal à $\mathbb R$, ou une demi-droite de la forme $]a,+\infty[$ ou $[a,+\infty[$.**

### Q2

#### Solution

**a.** Supposons $G(t)\to\ell$. On a

$$\psi(y)-\ell e^{-y\lambda(0)}=\int_0^{+\infty}(G(t)-\ell)k_y(t)\,dt.$$

Fixons $\varepsilon>0$. Pour $T$ assez grand, $|G(t)-\ell|\le\varepsilon$ dès que $t\ge T$.

La contribution de $[T,+\infty[$ est, en module, au plus $\varepsilon$, car la masse totale de $k_y$ est au plus $1$.

Pour la contribution de $[0,T]$, on a

$$\left|\int_0^T (G(t)-\ell)k_y(t)\,dt\right|\le\|G-\ell\|_\infty\bigl(e^{-y\lambda(0)}-e^{-y\lambda(T)}\bigr).$$

Cette quantité tend vers zéro lorsque $y\downarrow0$. Comme $e^{-y\lambda(0)}\to1$, on obtient **$\psi(y)\to\ell$**.

**b.** Si $x\in E$, on applique a à $G_x$, dont la limite est $\varphi(x)$. La représentation de II.1.b donne **$\varphi(x+y)\to\varphi(x)$ lorsque $y\downarrow0$**.

**c.** Si $x_0$ est intérieur à $E$, choisissons $b\in E$ avec $b<x_0$. Écrivons $x=b+y$.

Prenons $y$ dans un voisinage de $x_0-b$ où $y\ge\delta>0$. D’après II.1.b, $\varphi(b+y)$ est la limite des intégrales tronquées de $G_bk_y$, continues en $y$ (le noyau dépend continûment du paramètre et reste borné sur les segments). Pour la queue, on dispose de l’estimation uniforme suivante.

$$\left|\int_A^{+\infty}G_b(t)k_y(t)\,dt\right|\le\|G_b\|_\infty e^{-\delta\lambda(A)}.$$

En effet, $\int_A^{+\infty}k_y(t)\,dt=e^{-y\lambda(A)}$. Ce majorant tend vers zéro, ce qui prouve la **continuité de $\varphi$ en $x_0$**.

### Q3

#### Solution

**a.** Ici, $\lambda(t)=t$ et $f(t)=\cos t$. Pour $x>0$, on a $|\cos t|e^{-xt}\le e^{-xt}$.

Supposons $x\le0$. Sur chacun des intervalles $J_n=[2\pi n,2\pi n+\pi/3]$, on a $\cos t\ge 1/2$ et $e^{-xt}\ge 1$. L’intégrale sur $J_n$ est donc au moins $\pi/6$.

Cela contredit le critère de Cauchy pour l’intégrale impropre. **$E=]0,+\infty[$ est ouvert et non fermé dans $\mathbb R$.**

**b.** Une primitive de $e^{-xt}\cos t$ est $e^{-xt}(\sin t-x\cos t)/(1+x^2)$. Elle tend vers zéro à l’infini pour $x>0$, donc

$$\boxed{\varphi(x)=\frac{x}{1+x^2}}.$$

En particulier, **$\lim_{x\downarrow0}\varphi(x)=0$**. La fonction est bornée sur $E$, puisque $2x\le 1+x^2$, alors que $0\notin E$. L’hypothèse $f\ge 0$ de I.4.a est donc essentielle.

**c.** **Oui, pour tout $x\in E$**, par la majoration exponentielle de a.

### Q4

#### Solution

**a.** Ici, $\lambda(t)=\sqrt t$. Pour $x>0$, le changement de variable $u=\sqrt t$ donne

$$\int_0^{+\infty}e^{-x\sqrt t}\,dt=\int_0^{+\infty}2u e^{-xu}\,du.$$

Cette intégrale converge, ce qui assure la convergence absolue. Pour $x\le0$, sur les intervalles $J_n$ de II.3.a, le poids est au moins $1$ et $\cos t\ge 1/2$. Le critère de Cauchy exclut ces $x$, donc **$E=]0,+\infty[$**.

**b.** En intégrant par parties à partir d’une borne strictement positive puis en la faisant tendre vers zéro, on trouve, pour $x>0$,

$$\varphi(x)=\frac{x}{2}\int_0^{+\infty}\sin t\,t^{-1/2}e^{-x\sqrt t}\,dt.$$

Le bord inférieur tend vers zéro car $\sin t\to0$. Sur $[0,1]$, le module de l’intégrande est majoré par $t^{-1/2}$, dont l’intégrale vaut $2$.

Sur $[1,+\infty[$, le poids $w_x(t)=t^{-1/2}e^{-x\sqrt t}$ décroît vers zéro. Une intégration par parties avec la primitive $-\cos t$ de $\sin t$ borne la queue en module par $2w_x(1)\le2$.

L’intégrale est donc bornée indépendamment de $x>0$, d’où **$\lim_{x\downarrow0}\varphi(x)=0$**.

**c.** Puisque $t/(1+t)=1-1/(1+t)$, l’intégrale demandée est $\varphi(x)-B(x)$, avec

$$B(x)=\int_0^{+\infty}\frac{\cos t}{1+t}e^{-x\sqrt t}\,dt.$$

Pour $x\ge0$, le poids $v_x(t)=e^{-x\sqrt t}/(1+t)$ décroît vers zéro. Une intégration par parties avec $\sin t$ borne la queue à partir de $A>0$ par $2v_x(A)\le 2/(1+A)$.

L’intégrale qui définit $B$ converge donc aussi pour $x=0$. La convergence uniforme des intégrales tronquées, continues en $x$, donne $B(x)\to B(0)$.

D’après b, la limite demandée existe et vaut $-B(0)$. Ainsi

$$\boxed{\lim_{x\downarrow0}\int_0^{+\infty}\frac{t\cos t}{1+t}e^{-x\sqrt t}\,dt=-\int_0^{+\infty}\frac{\cos t}{1+t}\,dt}.$$

### Q5

#### Solution

**a.** Avec $\lambda(t)=\ln(1+t)$, le poids est $(1+t)^{-x}$. Pour $x>0$, on intègre par parties avec la primitive $\sin t$ de $\cos t$. Le terme de bord tend vers zéro et on obtient

$$\varphi(x)=x\int_0^{+\infty}\frac{\sin t}{(1+t)^{x+1}}\,dt.$$

L’intégrale du second membre est absolument convergente pour $x>0$. Pour $x\le 0$, le poids est au moins $1$ et le critère de Cauchy appliqué sur les $J_n$ de II.3.a exclut la convergence. Ainsi **$E=]0,+\infty[$**.

**b.** Si $x>1$, le poids lui-même est intégrable. Pour $0<x\le1$, on a

$$\int_{J_n}|\cos t|(1+t)^{-x}\,dt\ge \frac{\pi}{6}(1+2\pi n+\pi/3)^{-x}.$$

La série de ces minorants diverge par comparaison avec la série de Riemann d’exposant $x$. **La convergence absolue a lieu exactement pour $x>1$.**

**c.** Le poids $w(t)=(1+t)^{-x-1}$ décroît de $1$ à $0$. En intégrant par parties avec $-\cos t$, on obtient

$$\left|\int_0^{+\infty}\frac{\sin t}{(1+t)^{x+1}}\,dt\right|\le 2.$$

En reportant dans la formule de a, on obtient **$\lim_{x\downarrow0}\varphi(x)=0$**.

## Partie III

### Q1

#### Solution

Dans cette partie, $E$ contient $]0,+\infty[$ et $\varphi(x)\to\ell\in\mathbb R$ lorsque $x\downarrow0$.

On suppose ici $f(t)\lambda(t)\to0$ d’après $H_1$. D’après $H_2$, on a $\lambda(t)\ge Kt$ pour $t$ assez grand, avec $K>0$.

**a.** Posons

$$D(x)=\int_0^{1/x}\bigl(1-e^{-x\lambda(t)}\bigr)f(t)\,dt.$$

Pour $s\ge0$, on a $0\le 1-e^{-s}\le s$.

Pour $\varepsilon>0$, choisissons $T>0$ tel que $|f(t)\lambda(t)|\le\varepsilon$ dès que $t\ge T$. Si $1/x\ge T$, alors

$$|D(x)|\le x\int_0^T |f(t)\lambda(t)|\,dt+\varepsilon.$$

L’intégrale sur le segment est finie. En faisant tendre $x$ vers zéro puis $\varepsilon$ vers zéro, on obtient **$D(x)\to0$**.

**b.** Augmentons $T$ pour que $H_2$ s’applique pour tout $t\ge T$.

Si $1/x\ge T$, on a $|f(t)|\le\varepsilon/(Kt)$ et $e^{-x\lambda(t)}\le e^{-Kxt}$ pour $t\ge 1/x$. Avec $u=xt$,

$$\int_{1/x}^{+\infty}|f(t)|e^{-x\lambda(t)}\,dt\le \frac{\varepsilon}{K}\int_1^{+\infty}\frac{e^{-Ku}}{u}\,du.$$

Le coefficient de $\varepsilon$ est fini et indépendant de $x$. La queue pondérée tend donc vers zéro. Or

$$\int_0^{1/x} f(t)\,dt=\varphi(x)+D(x)-\int_{1/x}^{+\infty} f(t)e^{-x\lambda(t)}\,dt.$$

Le membre de droite tend vers $\ell$. Comme $1/x$ parcourt tous les réels positifs et tend vers l’infini quand $x\downarrow0$, **$0\in E$ et $\varphi(0)=\ell$**.

**c.** Sous $H'_2$, on a $\lambda(t)\ge Kt^\alpha$ pour $t$ assez grand, avec $\alpha>1$.

D’après $H_1$, le produit $f\lambda$ est borné en module à l’infini par une constante $C$, donc

$$|f(t)|\le \frac{C}{Kt^\alpha}.$$

La comparaison donne directement **la convergence absolue de $\int_0^{+\infty} f(t)\,dt$**.

### Q2

#### Solution

**a.** Prenons $f(t)=\cos t$ et $\lambda(t)=t$. Par II.3, $E=]0,+\infty[$ et $\varphi(x)\to0$ quand $x\downarrow0$.

La condition $H_2$ vaut avec $K=1$. Aux points $t=2\pi n$, le produit $f(t)\lambda(t)$ vaut $2\pi n$, ce qui exclut $H_1$.

On a donc un exemple avec **$0\notin E$**.

**b.** Prenons $\lambda(t)=\ln(1+t)$ et $f(t)=\cos(\ln(1+t))/(1+t)$. Ce choix satisfait $H_1$, car

$$|f(t)\lambda(t)|\le \frac{\ln(1+t)}{1+t}.$$

La condition $H_2$ échoue puisque $\lambda(t)/t\to0$.

Par le changement de variable $u=\ln(1+t)$, l’intégrale de définition devient celle de II.3. Pour $x>0$, on a donc $\varphi(x)=x/(1+x^2)$, de limite nulle en zéro. Au paramètre $x=0$, on a

$$\int_0^A f(t)\,dt=\sin\bigl(\ln(1+A)\bigr).$$

Cette quantité oscille lorsque $A\to+\infty$, donc **$0\notin E$**.

## Bilan

La positivité permet de comparer directement les poids et impose une divergence de $\varphi$ au bord gauche si ce bord est exclu. Dans le cas signé, la primitive de l’intégrande fournit, après intégration par parties, les estimations de convergence et de continuité. En partie III, la coupure à $1/x$ ramène la convergence en zéro au contrôle du produit $f\lambda$ et de la croissance de $\lambda$.

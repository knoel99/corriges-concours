# BCE ECG — Maths 2 approfondies (ESCP-HEC) 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fc5a7f01e573bac42bf07c2fe1405fb470365fa0#diff-f66ced17cdf87c1254db52158ae8a37e22174c38fe3736137a20d9c10bb1f020) |

## Présentation du sujet

Épreuve du mardi 2 mai 2023 (8 h – 12 h, 4 heures, calculatrice interdite), conception ESCP BS – HEC Paris. Un seul problème de vingt-cinq questions : deux questions préliminaires puis trois parties, autour de la **loi arcsinus** et du **dernier passage en $0$** d'une marche aléatoire sur $\mathbb{Z}$.

- **Questions préliminaires** (1 et 2) : deux limites avec la partie entière.
- **Première partie** (3 à 8) : fonction $\arcsin$, primitive $G$ de $g:x\mapsto 1/\sqrt{x(1-x)}$, loi arcsinus (densité, espérance, simulation), puis encadrement et limite de la somme des $1/\sqrt{k(n-k)}$.
- **Deuxième partie** (9 à 20) : marche aléatoire $S_n=X_1+\dots+X_n$, intervalle de confiance de $\theta$, loi du dernier instant $2L_n$ de passage en $0$ avant l'instant $2n$, calcul de $p_n$ quand $\theta=\frac12$.
- **Troisième partie** (21 à 25) : simulation, convergence de $C_n=\frac{\sqrt n}{4^n}\binom{2n}{n}$, puis convergence en loi de $L_n/n$ vers la loi arcsinus.

**Difficulté et gestion du temps.** Le sujet est long et progressif. Les questions 1 à 6, 9, 10, 12, 13, 15, 17, 21 et 22 sont abordables et rapportent vite. Les questions 7, 8, 18, 19 et 23 demandent du soin sur les indices et les cas limites. Les résultats sont presque tous donnés par l'énoncé : on peut avancer en admettant une question. La fonction $\arcsin$ n'est pas au programme, d'où les questions 3 et 4 qui en établissent les propriétés.

## Questions préliminaires

### Q1

> [!INDICATION]
> Encadrer $\lfloor nx\rfloor$ à l'aide de la définition, puis diviser par $n$.

#### Solution

Soit $x\in\mathbb{R}$ et $n\in\mathbb{N}^*$. Par définition de la partie entière, $\lfloor nx\rfloor\le nx<\lfloor nx\rfloor+1$, donc $nx-1<\lfloor nx\rfloor\le nx$. En divisant par $n>0$ :

$$
x-\frac1n<\frac{\lfloor nx\rfloor}{n}\le x
$$

Les deux membres extrêmes tendent vers $x$. Par encadrement, **$\displaystyle\lim_{n\to+\infty}\frac{\lfloor nx\rfloor}{n}=x$**.

### Q2

> [!INDICATION]
> Majorer $\lfloor n/2\rfloor$ par $n/2$.

#### Solution

Pour tout $n\in\mathbb{N}$, $\lfloor n/2\rfloor\le n/2$, donc

$$
n-\left\lfloor\frac n2\right\rfloor\ge\frac n2
$$

Comme $n/2$ tend vers $+\infty$, **$n-\lfloor n/2\rfloor$ tend vers $+\infty$** par minoration.

## Première partie — La loi arcsinus

**Fil de la partie.** On construit une primitive $G$ de $g$ sur $]0,1[$, continue sur $[0,1]$ : elle donne à la fois la loi arcsinus (questions 5 et 6) et, par comparaison entre somme et intégrale, la limite de la question 8, qui servira à la fin du problème.

### Q3

> [!INDICATION]
> a) Poser $\theta=\arcsin(x)$ : que vaut $\sin\theta$, et quel est le signe de $\cos\theta$ ?

> [!INDICATION]
> b) Continuité : théorème de la bijection. Dérivabilité : écrire le taux d'accroissement de $\arcsin$ en $x_0$ à l'aide de $\theta=\arcsin(x)$ et reconnaître l'inverse d'un taux d'accroissement de $\sin$.

#### Solution

**a)** Soit $x\in[-1,1]$ et $\theta=\arcsin(x)$. Alors $\theta\in\left[-\frac\pi2,\frac\pi2\right]$ et $\sin\theta=x$. Sur cet intervalle, $\cos\theta\ge0$, et $\cos^2\theta=1-\sin^2\theta=1-x^2$. Donc

$$
\boxed{\cos(\arcsin(x))=\sqrt{1-x^2}}
$$

**b)** La fonction $\sin$ est continue sur $\left[-\frac\pi2,\frac\pi2\right]$ et strictement croissante, car sa dérivée $\cos$ est strictement positive sur $\left]-\frac\pi2,\frac\pi2\right[$. D'après le théorème de la bijection, sa réciproque $\arcsin$ est continue et strictement croissante sur $[-1,1]$.

Soit $x_0\in\,]-1,1[$ et $\theta_0=\arcsin(x_0)\in\left]-\frac\pi2,\frac\pi2\right[$. Pour $x\in[-1,1]$ avec $x\ne x_0$, on pose $\theta=\arcsin(x)$ ; on a $\theta\ne\theta_0$ et

$$
\frac{\arcsin(x)-\arcsin(x_0)}{x-x_0}=\frac{\theta-\theta_0}{\sin\theta-\sin\theta_0}
$$

Quand $x$ tend vers $x_0$, $\theta$ tend vers $\theta_0$ par continuité de $\arcsin$, et le taux d'accroissement de $\sin$ en $\theta_0$ tend vers $\cos\theta_0$, qui est non nul. Le quotient ci-dessus tend donc vers $\frac{1}{\cos\theta_0}$. Avec la question 3a, $\cos\theta_0=\sqrt{1-x_0^2}$. Ainsi $\arcsin$ est dérivable sur $]-1,1[$ et

$$
\boxed{\arcsin'(x)=\frac{1}{\sqrt{1-x^2}}}
$$

> [!PIEGE]
> En $x_0=\pm1$, $\cos\theta_0=0$ : le raisonnement ne s'applique pas, et $\arcsin$ n'est pas dérivable en ces points. L'énoncé ne demande la dérivabilité que sur l'intervalle ouvert.

### Q4

> [!INDICATION]
> a) $G$ est une composée : vérifier que $\sqrt{x}$ reste dans le domaine où $\arcsin$ est continue, puis dérivable.

> [!INDICATION]
> b) Les variations de $g$ sont l'inverse de celles de $x\mapsto x(1-x)$. Chercher aussi une symétrie.

#### Solution

**a)** La fonction $x\mapsto\sqrt x$ est continue sur $[0,1]$, à valeurs dans $[0,1]$, et $\arcsin$ est continue sur $[-1,1]$ : par composition, $G$ est continue sur $[0,1]$.

Sur $]0,1[$, $x\mapsto\sqrt x$ est dérivable, à valeurs dans $]0,1[$, où $\arcsin$ est dérivable. Par composition, $G$ est dérivable sur $]0,1[$ et, pour tout $x\in\,]0,1[$ :

$$
G'(x)=2\times\frac{1}{2\sqrt x}\times\frac{1}{\sqrt{1-(\sqrt x)^2}}=\frac{1}{\sqrt{x(1-x)}}=g(x)
$$

**b)** La fonction $g$ est définie, continue et strictement positive sur $]0,1[$. On pose $h(x)=x(1-x)$, de sorte que $g=h^{-1/2}$. Pour tout $x\in\,]0,1[$ :

$$
g'(x)=-\frac12\,h'(x)\,h(x)^{-3/2}=\frac{2x-1}{2\big(x(1-x)\big)^{3/2}}
$$

Donc $g'$ est du signe de $2x-1$ : $g$ est strictement décroissante sur $\left]0,\frac12\right]$ et strictement croissante sur $\left[\frac12,1\right[$. Son minimum vaut $g\left(\frac12\right)=2$.

Quand $x$ tend vers $0$ ou vers $1$, $x(1-x)$ tend vers $0$ par valeurs positives, donc $g(x)$ tend vers $+\infty$ : les droites d'équations $x=0$ et $x=1$ sont asymptotes verticales. Enfin $g(1-x)=g(x)$ : la courbe est symétrique par rapport à la droite d'équation $x=\frac12$.

| $x$ | $0$ |  | $\frac12$ |  | $1$ |
|---|---|---|---|---|---|
| $g'(x)$ |  | $-$ | $0$ | $+$ |  |
| $g(x)$ | $+\infty$ | décroît | $2$ | croît | $+\infty$ |

**Graphe.** Courbe en forme de U, au-dessus de la droite $y=2$, tangente horizontale au point $\left(\frac12,2\right)$, qui monte vers $+\infty$ le long des deux asymptotes $x=0$ et $x=1$. Quelques points : $g(0{,}1)=g(0{,}9)=\frac{1}{0{,}3}\approx3{,}33$ et $g\left(\frac14\right)=g\left(\frac34\right)=\frac{4}{\sqrt3}\approx2{,}31$.

### Q5

> [!INDICATION]
> a) Une primitive de $g$ est connue : l'intégrale impropre se calcule avec $G$, continue en $0$ et en $1$.

> [!INDICATION]
> b) Existence : comparer $t\,f(t)$ à $f(t)$ sur $]0,1[$. Calcul : après le changement de variable $u=1-t$, utiliser $f(1-u)=f(u)$ pour obtenir une équation vérifiée par $\mathbb{E}(X)$.

#### Solution

**a)** La fonction $f$ est positive sur $\mathbb{R}$ et continue sur $\mathbb{R}$ sauf peut-être en $0$ et en $1$. Elle est nulle hors de $]0,1[$. Pour $0<a<b<1$, comme $G$ est une primitive de $g$ sur $]0,1[$ :

$$
\int_a^b g(t)\,\mathrm{d}t=G(b)-G(a)
$$

$G$ est continue en $0$ et en $1$, avec $G(0)=2\arcsin(0)=0$ et $G(1)=2\arcsin(1)=\pi$. Quand $a$ tend vers $0$ et $b$ vers $1$, on obtient que $\int_0^1g(t)\,\mathrm{d}t$ converge et vaut $\pi$. Donc

$$
\int_{-\infty}^{+\infty}f(t)\,\mathrm{d}t=\frac1\pi\int_0^1g(t)\,\mathrm{d}t=1
$$

**$f$ est une densité de probabilité.**

**b)** $X$ admet une espérance si et seulement si $\int_{-\infty}^{+\infty}|t|f(t)\,\mathrm{d}t$ converge, c'est-à-dire si $\int_0^1t\,f(t)\,\mathrm{d}t$ converge. Or, pour tout $t\in\,]0,1[$, $0\le t\,f(t)\le f(t)$ et $\int_0^1f(t)\,\mathrm{d}t$ converge. Par comparaison de fonctions positives, **$X$ admet une espérance**.

Le changement de variable affine $u=1-t$ donne

$$
\mathbb{E}(X)=\int_0^1t\,f(t)\,\mathrm{d}t=\int_0^1(1-u)\,f(1-u)\,\mathrm{d}u
$$

Comme $g(1-u)=g(u)$, on a $f(1-u)=f(u)$ pour tout $u\in\,]0,1[$, donc

$$
\mathbb{E}(X)=\int_0^1f(u)\,\mathrm{d}u-\int_0^1u\,f(u)\,\mathrm{d}u=1-\mathbb{E}(X)
$$

$$
\boxed{\mathbb{E}(X)=\frac12}
$$

> [!METHODE]
> Quand une densité est symétrique par rapport à $c$ et que l'espérance existe, le changement de variable $u=2c-t$ donne directement $\mathbb{E}(X)=c$, sans calcul de primitive.

### Q6

> [!INDICATION]
> a) Calculer la fonction de répartition de $V$ : pour $x\in[0,1]$, ramener $[V\le x]$ à un événement sur $U$ grâce à la croissance de $\sin$ sur $\left[0,\frac\pi2\right]$ et à celle de $\arcsin$.

#### Solution

**a)** On peut supposer $U$ à valeurs dans $[0,1]$. Alors $\frac\pi2U$ est à valeurs dans $\left[0,\frac\pi2\right]$ et $V$ est à valeurs dans $[0,1]$. On note $F_V$ la fonction de répartition de $V$.

- Si $x<0$, $F_V(x)=0$. Si $x\ge1$, $F_V(x)=1$.
- Soit $x\in[0,1[$. Sur $\left[0,\frac\pi2\right]$, $\sin$ est positive et croissante, et $\arcsin$ est croissante avec $\arcsin(\sin y)=y$. Donc

$$
[V\le x]=\left[\sin\left(\tfrac\pi2U\right)\le\sqrt x\right]=\left[\tfrac\pi2U\le\arcsin(\sqrt x)\right]=\left[U\le\tfrac1\pi G(x)\right]
$$

Comme $\frac1\pi G(x)\in[0,1]$ et que $U$ suit la loi uniforme sur $[0,1]$, $F_V(x)=\frac1\pi G(x)$.

La fonction $F_V$ est continue sur $\mathbb{R}$ (car $G$ est continue sur $[0,1]$, $G(0)=0$ et $G(1)=\pi$) et de classe $C^1$ sauf peut-être en $0$ et en $1$ : $V$ est à densité. Sa dérivée vaut $0$ hors de $[0,1]$ et $\frac1\pi g(x)$ sur $]0,1[$. Donc $f$ est une densité de $V$ : **$V$ suit la loi arcsinus.**

**b)** `rd.random()` renvoie une réalisation de la loi uniforme sur $[0,1[$.

```python
import numpy as np
import numpy.random as rd

def arcsinus() :
    U=rd.random()
    V=np.sin(np.pi*U/2)**2
    return V
```

> [!METHODE]
> La fonction de répartition de la loi arcsinus est $x\mapsto\frac1\pi G(x)=\frac2\pi\arcsin(\sqrt x)$ sur $[0,1]$. C'est elle qui réapparaît à la question 25.

### Q7

> [!INDICATION]
> Écrire $\frac{1}{\sqrt{k(n-k)}}$ sous la forme $\frac1n\,g\left(\frac kn\right)$ et les différences de $G$ comme des intégrales de $g$ sur des segments de longueur $\frac1n$.

> [!INDICATION]
> Utiliser la monotonie de $g$ (question 4b) : selon la position de $k$, les trois points $\frac{k-1}{n}$, $\frac kn$, $\frac{k+1}{n}$ sont tous à gauche ou tous à droite de $\frac12$.

#### Solution

Pour $1\le k\le n-1$, on a $k(n-k)=n^2\,\frac kn\left(1-\frac kn\right)$, donc

$$
\frac{1}{\sqrt{k(n-k)}}=\frac1n\,g\left(\frac kn\right)
$$

De plus, pour $0\le a<b\le1$, $G(b)-G(a)=\int_a^bg(t)\,\mathrm{d}t$ : c'est vrai si $0<a<b<1$ puisque $G'=g$, et cela reste vrai si $a=0$ ou $b=1$ par continuité de $G$ (l'intégrale est alors impropre et convergente, comme à la question 5a).

**Cas $1\le k\le\frac n2-1$.** Alors $0\le\frac{k-1}{n}<\frac kn<\frac{k+1}{n}\le\frac12$, et $g$ est décroissante sur $\left]0,\frac12\right]$.

- Pour tout $t\in\left[\frac kn,\frac{k+1}{n}\right]$, $g(t)\le g\left(\frac kn\right)$. En intégrant sur ce segment de longueur $\frac1n$ :

$$
G\left(\frac{k+1}{n}\right)-G\left(\frac kn\right)\le\frac1n\,g\left(\frac kn\right)
$$

- Pour tout $t\in\left]\frac{k-1}{n},\frac kn\right]$, $g(t)\ge g\left(\frac kn\right)$. En intégrant :

$$
G\left(\frac kn\right)-G\left(\frac{k-1}{n}\right)\ge\frac1n\,g\left(\frac kn\right)
$$

D'où l'encadrement demandé :

$$
\boxed{G\left(\frac{k+1}{n}\right)-G\left(\frac kn\right)\le\frac{1}{\sqrt{k(n-k)}}\le G\left(\frac kn\right)-G\left(\frac{k-1}{n}\right)}
$$

**Cas $\frac n2+1\le k\le n-1$.** Alors $\frac12\le\frac{k-1}{n}<\frac kn<\frac{k+1}{n}\le1$, et $g$ est croissante sur $\left[\frac12,1\right[$. Les deux comparaisons de $g(t)$ avec $g\left(\frac kn\right)$ changent de sens, et le même calcul donne

$$
\boxed{G\left(\frac kn\right)-G\left(\frac{k-1}{n}\right)\le\frac{1}{\sqrt{k(n-k)}}\le G\left(\frac{k+1}{n}\right)-G\left(\frac kn\right)}
$$

> [!PIEGE]
> Pour $k=1$ (ou $k=n-1$), un des segments touche $0$ (ou $1$), où $g$ n'est pas définie. C'est la continuité de $G$ sur $[0,1]$ qui permet de conclure, pas une intégrale sur un segment.

### Q8

> [!INDICATION]
> Exemple : une suite d'entiers qui tend vers l'infini moins vite que $n$, par exemple construite avec $\sqrt n$.

> [!INDICATION]
> Limite : sommer l'encadrement de la question 7 pour $k$ allant de $a_n$ à $\lfloor nx\rfloor$ (les sommes sont télescopiques), après avoir vérifié que tous ces $k$ vérifient $k\le\frac n2-1$ pour $n$ assez grand. Conclure avec la question 1 et la continuité de $G$.

#### Solution

**Exemple.** La suite $a_n=\lfloor\sqrt n\rfloor$ convient. En effet $\sqrt n-1<a_n\le\sqrt n$, donc $a_n\ge1$, $a_n$ tend vers $+\infty$ et $0\le\frac{a_n}{n}\le\frac{1}{\sqrt n}$ tend vers $0$. Enfin $nx-1-\sqrt n$ tend vers $+\infty$, donc pour $n$ assez grand, $a_n\le\sqrt n<nx-1<\lfloor nx\rfloor$.

**Limite.** On note $N_n=\lfloor nx\rfloor$ et

$$
\Sigma_n=\sum_{k=a_n}^{N_n}\frac{1}{\sqrt{k(n-k)}}
$$

Comme $x<\frac12$, on a $n\left(\frac12-x\right)\ge1$ pour $n$ assez grand, donc $N_n\le nx\le\frac n2-1$. Pour $n$ assez grand, on a donc $n\ge4$ et tout entier $k$ de $[\![a_n,N_n]\!]$ vérifie $1\le k\le\frac n2-1$. On somme l'encadrement de la question 7 sur ces valeurs de $k$ ; les sommes de gauche et de droite sont télescopiques :

$$
G\left(\frac{N_n+1}{n}\right)-G\left(\frac{a_n}{n}\right)\le\Sigma_n\le G\left(\frac{N_n}{n}\right)-G\left(\frac{a_n-1}{n}\right)
$$

D'après la question 1, $\frac{N_n}{n}$ et $\frac{N_n+1}{n}$ tendent vers $x$. Par hypothèse, $\frac{a_n}{n}$ et $\frac{a_n-1}{n}$ tendent vers $0$. La fonction $G$ est continue sur $[0,1]$ et $G(0)=0$ : les deux membres extrêmes tendent vers $G(x)$. Par encadrement :

$$
\boxed{\lim_{n\to+\infty}\sum_{k=a_n}^{\lfloor nx\rfloor}\frac{1}{\sqrt{k(n-k)}}=G(x)}
$$

> [!METHODE]
> Comparaison somme-intégrale : une fonction monotone s'encadre sur chaque segment $\left[\frac kn,\frac{k+1}{n}\right]$ par ses valeurs aux bornes ; en sommant, on encadre la somme par des accroissements d'une primitive.

## Deuxième partie — Marche aléatoire sur $\mathbb{Z}$

**Fil de la partie.** On ramène $S_n$ à une loi binomiale (question 9), puis on découpe la trajectoire au dernier passage en $0$ : avant, un retour en $0$ à l'instant $2k$ ; après, une marche qui ne repasse plus par $0$ (questions 14 et 15). Les questions 16 à 20 calculent la probabilité $p_n$ de ne pas repasser par $0$ quand $\theta=\frac12$.

### Q9

> [!INDICATION]
> $Y_i$ ne prend que deux valeurs. Exprimer ensuite $\frac12(S_n+n)$ à l'aide des $Y_i$.

#### Solution

$Y_i$ vaut $1$ si $X_i=1$ et $0$ si $X_i=-1$, avec $\mathbb{P}(Y_i=1)=\theta$ : **$Y_i$ suit la loi de Bernoulli de paramètre $\theta$.**

Pour $n\in\mathbb{N}^*$ :

$$
\frac12(S_n+n)=\sum_{i=1}^n\frac{X_i+1}{2}=\sum_{i=1}^nY_i
$$

Les $X_i$ sont mutuellement indépendantes, donc les $Y_i$ aussi (lemme des coalitions), et elles suivent la même loi de Bernoulli de paramètre $\theta$. Donc **$\frac12(S_n+n)$ suit la loi binomiale $\mathcal{B}(n,\theta)$.**

### Q10

> [!INDICATION]
> Chercher un événement impossible portant sur $S_1$ et $S_2$ alors que chacun des deux événements a une probabilité non nulle.

#### Solution

**Non.** Comme $S_2=S_1+X_2\ge S_1-1$, l'événement $[S_1=1]\cap[S_2=-2]$ est impossible :

$$
\mathbb{P}\big([S_1=1]\cap[S_2=-2]\big)=0
$$

Or $\mathbb{P}(S_1=1)=\theta$ et $\mathbb{P}(S_2=-2)=(1-\theta)^2$, dont le produit est non nul. Les variables $S_1$ et $S_2$ ne sont pas indépendantes, donc les variables $(S_n)_{n\in\mathbb{N}^*}$ ne sont pas mutuellement indépendantes.

### Q11

> [!INDICATION]
> Travailler avec $\overline{Y_n}=\frac1n\sum Y_i=\frac12\left(1+\overline{S_n}\right)$, moyenne de variables de Bernoulli indépendantes, et lui appliquer le théorème limite central.

> [!INDICATION]
> La majoration $\sqrt{\theta(1-\theta)}\le\frac12$ fait disparaître le paramètre inconnu des bornes : elle donne une inclusion d'événements, donc une minoration de la probabilité de recouvrement.

#### Solution

On note $\overline{Y_n}=\frac1n\sum_{i=1}^nY_i=\frac12\left(1+\overline{S_n}\right)$. Les $Y_i$ sont indépendantes, de même loi de Bernoulli, d'espérance $\theta$ et de variance $\theta(1-\theta)\ne0$. D'après le théorème limite central, la suite

$$
Z_n=\sqrt n\,\frac{\overline{Y_n}-\theta}{\sqrt{\theta(1-\theta)}}
$$

converge en loi vers une variable de loi $\mathcal{N}(0,1)$. On note $F_n$ la fonction de répartition de $Z_n$ ; comme $\Phi$ est continue sur $\mathbb{R}$, $F_n(t)$ tend vers $\Phi(t)$ pour tout réel $t$. On pose

$$
\alpha_n=1-\big(F_n(t_\alpha)-F_n(-t_\alpha)\big)
$$

Alors $\alpha_n\in[0,1]$ et, comme $\Phi(-t_\alpha)=1-\Phi(t_\alpha)$ et $\Phi(t_\alpha)=1-\frac\alpha2$ :

$$
\lim_{n\to+\infty}\alpha_n=1-\big(2\Phi(t_\alpha)-1\big)=\alpha
$$

Par ailleurs $\theta(1-\theta)=\frac14-\left(\theta-\frac12\right)^2\le\frac14$, donc $\sqrt{\theta(1-\theta)}\le\frac12$. Par suite

$$
[-t_\alpha<Z_n\le t_\alpha]\subset\left[\left|\overline{Y_n}-\theta\right|\le\frac{t_\alpha\sqrt{\theta(1-\theta)}}{\sqrt n}\right]\subset\left[\left|\overline{Y_n}-\theta\right|\le\frac{t_\alpha}{2\sqrt n}\right]
$$

Le dernier événement s'écrit $\left[\overline{Y_n}-\frac{t_\alpha}{2\sqrt n}\le\theta\le\overline{Y_n}+\frac{t_\alpha}{2\sqrt n}\right]$, c'est-à-dire $[U_n\le\theta\le V_n]$ avec

$$
U_n=\frac12\left(1-\frac{t_\alpha}{\sqrt n}+\overline{S_n}\right)\qquad V_n=\frac12\left(1+\frac{t_\alpha}{\sqrt n}+\overline{S_n}\right)
$$

Donc, pour tout $n\in\mathbb{N}^*$ :

$$
\mathbb{P}(U_n\le\theta\le V_n)\ge F_n(t_\alpha)-F_n(-t_\alpha)=1-\alpha_n
$$

$U_n$ et $V_n$ ne dépendent que de $X_1,\dots,X_n$ et pas de $\theta$, et $(\alpha_n)$ tend vers $\alpha$ : **$[U_n,V_n]$ est un intervalle de confiance asymptotique de $\theta$ au niveau de confiance $1-\alpha$.**

> [!PIEGE]
> Les bornes d'un intervalle de confiance ne doivent pas contenir $\theta$. C'est la raison de la majoration par $\frac12$ : on ne peut pas garder $\sqrt{\theta(1-\theta)}$ dans les bornes.

### Q12

> [!INDICATION]
> a) Regarder la parité de $S_n$. b) Utiliser la loi de $\frac12(S_{2k}+2k)$ obtenue à la question 9.

#### Solution

**a)** Chaque $X_i$ vaut $1$ ou $-1$, donc $S_n$ est une somme de $n$ entiers impairs : $S_n$ a la parité de $n$. En particulier $S_{2k+1}$ est impair, donc ne s'annule jamais : **$\mathbb{P}(S_{2k+1}=0)=0$.**

**b)** Si $k=0$, $S_0=0$ et la formule donne bien $1$. Si $k\ge1$, la variable $\frac12(S_{2k}+2k)$ suit la loi $\mathcal{B}(2k,\theta)$ et $[S_{2k}=0]=\left[\frac12(S_{2k}+2k)=k\right]$, donc

$$
\boxed{\mathbb{P}(S_{2k}=0)=\binom{2k}{k}\theta^k(1-\theta)^k}
$$

### Q13

> [!INDICATION]
> Traduire $[L_n=n]$ par un événement portant sur une seule variable $S_j$.

#### Solution

$L_n$ est bien définie car $S_0=0$. Comme $n$ est le plus grand élément de $[\![0,n]\!]$, $[L_n=n]=[S_{2n}=0]$. D'après la question 12b :

$$
\boxed{\mathbb{P}(L_n=n)=\binom{2n}{n}\theta^n(1-\theta)^n}
$$

### Q14

> [!INDICATION]
> a) Traduire $[L_n=k]$ avec les seuls instants pairs, puis remarquer que les événements $[S_{2j+1}\ne0]$ sont certains.

> [!INDICATION]
> b) Sur $[S_{2k}=0]$, $S_{2k+j}$ est la somme $X_{2k+1}+\dots+X_{2k+j}$ : indépendance vis-à-vis du passé (lemme des coalitions), puis même loi que $(S_1,\dots,S_{2(n-k)})$.

#### Solution

**a)** Par définition du maximum, $L_n=k$ si et seulement si $S_{2k}=0$ et $S_{2j}\ne0$ pour tout $j\in[\![k+1,n]\!]$ :

$$
[L_n=k]=[S_{2k}=0]\cap\bigcap_{j=k+1}^{n}[S_{2j}\ne0]
$$

D'après la question 12a, $S_{2j+1}$ est impair, donc $[S_{2j+1}\ne0]=\Omega$ pour tout $j$. On peut donc ajouter à l'intersection les événements d'indices impairs $2k+1,\dots,2n-1$ sans la changer :

$$
[L_n=k]=[S_{2k}=0]\cap[S_{2k+1}\ne0]\cap\dots\cap[S_{2n}\ne0]
$$

**b)** La probabilité conditionnelle est bien définie car $\mathbb{P}(S_{2k}=0)>0$. Pour $j\in[\![1,2(n-k)]\!]$, on pose

$$
S'_j=S_{2k+j}-S_{2k}=X_{2k+1}+\dots+X_{2k+j}
$$

Sur l'événement $[S_{2k}=0]$, on a $S_{2k+j}=S'_j$, donc

$$
[S_{2k}=0]\cap\bigcap_{j=1}^{2(n-k)}[S_{2k+j}\ne0]=[S_{2k}=0]\cap\bigcap_{j=1}^{2(n-k)}[S'_j\ne0]
$$

L'événement $[S_{2k}=0]$ ne dépend que de $X_1,\dots,X_{2k}$, et le second ne dépend que de $X_{2k+1},\dots,X_{2n}$ : d'après le lemme des coalitions, ils sont indépendants. Donc

$$
\mathbb{P}_{[S_{2k}=0]}\big([S_{2k+1}\ne0]\cap\dots\cap[S_{2n}\ne0]\big)=\mathbb{P}\Big(\bigcap_{j=1}^{2(n-k)}[S'_j\ne0]\Big)
$$

Enfin, les variables $X_{2k+1},\dots,X_{2n}$ sont indépendantes et de même loi que $X_1,\dots,X_{2(n-k)}$ : le vecteur $(S'_1,\dots,S'_{2(n-k)})$ a la même loi que $(S_1,\dots,S_{2(n-k)})$. D'où

$$
\mathbb{P}_{[S_{2k}=0]}\big([S_{2k+1}\ne0]\cap\dots\cap[S_{2n}\ne0]\big)=\mathbb{P}\big([S_1\ne0]\cap\dots\cap[S_{2(n-k)}\ne0]\big)=p_{n-k}
$$

> [!METHODE]
> Après un instant où la marche vaut $0$, elle « repart de zéro » : les accroissements futurs sont indépendants du passé et de même loi qu'au départ. Rédiger cet argument en deux temps, indépendance puis égalité de lois.

### Q15

> [!INDICATION]
> Formule des probabilités composées à partir de l'égalité de la question 14a ; traiter à part $k=n$.

#### Solution

Si $k=n$, c'est la question 13, avec $p_0=1$. Si $k\in[\![0,n-1]\!]$, les questions 14a, 12b et 14b donnent

$$
\mathbb{P}(L_n=k)=\mathbb{P}(S_{2k}=0)\times\mathbb{P}_{[S_{2k}=0]}\big([S_{2k+1}\ne0]\cap\dots\cap[S_{2n}\ne0]\big)
$$

$$
\boxed{\mathbb{P}(L_n=k)=\binom{2k}{k}\theta^k(1-\theta)^k\,p_{n-k}}
$$

### Q16

> [!INDICATION]
> a) Deux valeurs consécutives de la marche diffèrent de $1$ exactement. Raisonner par récurrence sur $r$.

> [!INDICATION]
> b) Un intervalle d'entiers qui ne contient pas $0$ est tout entier d'un seul côté de $0$.

#### Solution

**a)** Soit $\omega\in\Omega$. On montre par récurrence sur $r\in\mathbb{N}^*$ que $E_r=\{S_1(\omega),\dots,S_r(\omega)\}$ est un intervalle d'entiers.

- $E_1=\{S_1(\omega)\}$ est un intervalle d'entiers réduit à un point.
- Si $E_r=[\![m,M]\!]$, alors $S_{r+1}(\omega)=S_r(\omega)\pm1$ avec $S_r(\omega)\in[\![m,M]\!]$, donc $S_{r+1}(\omega)\in[\![m-1,M+1]\!]$. L'ensemble $E_{r+1}=E_r\cup\{S_{r+1}(\omega)\}$ est alors $[\![m,M]\!]$, $[\![m-1,M]\!]$ ou $[\![m,M+1]\!]$ : c'est un intervalle d'entiers.

**b)** Les événements $\mathcal{D}_n^+$ et $\mathcal{D}_n^-$ sont inclus dans $\mathcal{D}_n$ et incompatibles (on ne peut avoir à la fois $S_1>0$ et $S_1<0$). Réciproquement, soit $\omega\in\mathcal{D}_n$. D'après la question 16a, $\{S_1(\omega),\dots,S_{2n}(\omega)\}$ est un intervalle d'entiers, et il ne contient pas $0$ : ses éléments sont donc tous strictement positifs ou tous strictement négatifs, c'est-à-dire $\omega\in\mathcal{D}_n^+\cup\mathcal{D}_n^-$. Ainsi $\mathcal{D}_n$ est la réunion disjointe de $\mathcal{D}_n^+$ et $\mathcal{D}_n^-$ :

$$
\boxed{\mathbb{P}(\mathcal{D}_n)=\mathbb{P}(\mathcal{D}_n^+)+\mathbb{P}(\mathcal{D}_n^-)}
$$

### Q17

> [!INDICATION]
> Sur $\mathcal{D}_n^+$, quelles valeurs peut prendre $S_{2n}$ ? Découper $\mathcal{D}_n^+$ selon cette valeur.

#### Solution

Sur $\mathcal{D}_n^+$, $S_{2n}$ est un entier pair (question 12a), strictement positif et inférieur ou égal à $2n$ : il vaut $2r$ avec $r\in[\![1,n]\!]$. De plus, pour $r\in[\![1,n]\!]$, $\mathcal{D}_n^+\cap[S_{2n}=2r]=A_{n,r}$ puisque $2r>0$. Donc $\mathcal{D}_n^+$ est la réunion des événements $A_{n,1},\dots,A_{n,n}$, deux à deux incompatibles :

$$
\boxed{\mathbb{P}(\mathcal{D}_n^+)=\sum_{r=1}^na_{n,r}}
$$

### Q18

> [!INDICATION]
> a) Sur $A_{n-1,q}\cap A_{n,r}$, que vaut $X_{2n-1}+X_{2n}$ ? En déduire les valeurs possibles de $r-q$, puis décrire l'intersection à l'aide de $A_{n-1,q}$ et des deux derniers pas. Ne pas oublier la condition $S_{2n-1}>0$.

> [!INDICATION]
> b) Découper $A_{n,r}$ selon la valeur de $S_{2n-2}$ (formule des probabilités totales), puis utiliser la question 18a.

#### Solution

**a)** Si $q\ge n$, alors $A_{n-1,q}=\varnothing$ : la probabilité est nulle, et $a_{n-1,q}=0$, donc la formule est vraie dans tous les cas. Si $r>n$, alors $A_{n,r}=\varnothing$ et la probabilité est nulle ; dans les cas $q\in\{r-1,r,r+1\}$ on a $q\ge n$, donc $a_{n-1,q}=0$ et la formule est encore vraie.

On suppose désormais $1\le q\le n-1$ et $1\le r\le n$. Sur $A_{n-1,q}\cap A_{n,r}$, on a $S_{2n-2}=2q$ et $S_{2n}=2r$, donc

$$
X_{2n-1}+X_{2n}=2(r-q)\in\{-2,0,2\}
$$

Si $r-q\notin\{-1,0,1\}$, l'intersection est vide et la probabilité est nulle. Dans les autres cas, on décrit l'intersection. L'événement $A_{n-1,q}$ ne dépend que de $X_1,\dots,X_{2n-2}$ : d'après le lemme des coalitions, il est indépendant de tout événement défini par $X_{2n-1}$ et $X_{2n}$.

- **$q=r-1$.** Il faut $X_{2n-1}=X_{2n}=1$. Réciproquement, sur $A_{n-1,q}\cap[X_{2n-1}=1]\cap[X_{2n}=1]$, on a $S_{2n-2}=2q>0$, $S_{2n-1}=2q+1>0$ et $S_{2n}=2q+2=2r$. Donc

$$
A_{n-1,q}\cap A_{n,r}=A_{n-1,q}\cap[X_{2n-1}=1]\cap[X_{2n}=1]
$$

et sa probabilité vaut $a_{n-1,q}\times\frac12\times\frac12=\frac14a_{n-1,q}$.

- **$q=r+1$.** Il faut $X_{2n-1}=X_{2n}=-1$. Réciproquement, $S_{2n-1}=2q-1>0$ car $q\ge2$, et $S_{2n}=2q-2=2r$. De même, la probabilité vaut $\frac14a_{n-1,q}$.

- **$q=r$.** Il faut $(X_{2n-1},X_{2n})=(1,-1)$ ou $(-1,1)$. Dans les deux cas $S_{2n-1}=2q\pm1>0$ car $q\ge1$, et $S_{2n}=2q=2r$. L'intersection est la réunion disjointe de deux événements de probabilité $\frac14a_{n-1,q}$ : sa probabilité vaut $\frac12a_{n-1,q}$.

$$
\boxed{\mathbb{P}(A_{n-1,q}\cap A_{n,r})=\begin{cases}\frac14a_{n-1,q}&\text{si }q=r-1\text{ ou }q=r+1\\[2pt]\frac12a_{n-1,q}&\text{si }q=r\\[2pt]0&\text{sinon}\end{cases}}
$$

**b)** Soit $r\in\mathbb{N}^*$. Sur $A_{n,r}$, on a $S_k>0$ pour tout $k\le2n-1$ ; en particulier $S_{2n-2}$ est un entier pair, strictement positif et inférieur ou égal à $2n-2$, donc $S_{2n-2}=2q$ avec $q\in[\![1,n-1]\!]$, et alors $\omega\in A_{n-1,q}$. Ainsi $A_{n,r}$ est la réunion disjointe des $A_{n-1,q}\cap A_{n,r}$ pour $q\in[\![1,n-1]\!]$ :

$$
a_{n,r}=\sum_{q=1}^{n-1}\mathbb{P}(A_{n-1,q}\cap A_{n,r})
$$

D'après la question 18a, seuls les indices $q\in\{r-1,r,r+1\}$ donnent un terme non nul ; les termes d'indice $q\ge n$ sont nuls et, si $r=1$, $a_{n-1,0}=0$ par convention. Donc

$$
\boxed{a_{n,r}=\frac14a_{n-1,r-1}+\frac12a_{n-1,r}+\frac14a_{n-1,r+1}}
$$

> [!PIEGE]
> Le cas $r=1$ : la marche ne peut pas venir de $S_{2n-2}=0$, puisqu'elle doit rester strictement positive. La convention $a_{n-1,0}=0$ rend la formule vraie sans cas particulier, mais il faut le dire.

### Q19

> [!INDICATION]
> Initialisation : décrire $A_{1,r}$ à la main. Hérédité : reporter l'hypothèse dans la relation de la question 18b ; vérifier d'abord que la formule donne aussi $0$ pour $r=0$.

> [!INDICATION]
> Appliquer deux fois la formule de Pascal à $\binom{2n-1}{j}$ et $\binom{2n-1}{j+1}$ pour les exprimer avec des coefficients $\binom{2n-3}{\cdot}$.

#### Solution

On note $\mathcal{H}_n$ : « pour tout $r\in\mathbb{N}^*$, $a_{n,r}=\frac{1}{4^n}\left(\binom{2n-1}{n+r-1}-\binom{2n-1}{n+r}\right)$ ».

**Initialisation.** $A_{1,1}=[S_1>0]\cap[S_2=2]=[X_1=1]\cap[X_2=1]$, donc $a_{1,1}=\frac14$, et la formule donne $\frac14\left(\binom11-\binom12\right)=\frac14$. Pour $r\ge2$, $a_{1,r}=0$ et la formule donne $\frac14\left(\binom1r-\binom1{r+1}\right)=0$. Donc $\mathcal{H}_1$ est vraie.

**Hérédité.** Soit $n\ge2$ tel que $\mathcal{H}_{n-1}$ soit vraie. On pose $m=2n-3$. La formule de $\mathcal{H}_{n-1}$ est encore vraie pour $r=0$ : $a_{n-1,0}=0$ et, par symétrie des coefficients binomiaux, $\binom{m}{n-2}-\binom{m}{n-1}=0$. Ainsi, pour tout entier $s\ge0$ :

$$
4^{n-1}a_{n-1,s}=\binom{m}{n+s-2}-\binom{m}{n+s-1}
$$

Soit $r\in\mathbb{N}^*$ et $j=n+r-1$. La question 18b donne

$$
\begin{aligned}
4^na_{n,r}&=4^{n-1}a_{n-1,r-1}+2\times4^{n-1}a_{n-1,r}+4^{n-1}a_{n-1,r+1}\\
&=\binom{m}{j-2}-\binom{m}{j-1}+2\binom{m}{j-1}-2\binom{m}{j}+\binom{m}{j}-\binom{m}{j+1}\\
&=\binom{m}{j-2}+\binom{m}{j-1}-\binom{m}{j}-\binom{m}{j+1}
\end{aligned}
$$

Avec la convention de l'énoncé, la formule de Pascal $\binom{N+1}{i}=\binom{N}{i}+\binom{N}{i-1}$ est vraie pour tous entiers $N\ge0$ et $i$. Appliquée deux fois :

$$
\begin{aligned}
\binom{m+2}{j}&=\binom{m}{j}+2\binom{m}{j-1}+\binom{m}{j-2}\\
\binom{m+2}{j+1}&=\binom{m}{j+1}+2\binom{m}{j}+\binom{m}{j-1}
\end{aligned}
$$

Par différence :

$$
\binom{m+2}{j}-\binom{m+2}{j+1}=\binom{m}{j-2}+\binom{m}{j-1}-\binom{m}{j}-\binom{m}{j+1}=4^na_{n,r}
$$

Comme $m+2=2n-1$ et $j=n+r-1$, $\mathcal{H}_n$ est vraie. Par récurrence, pour tout $(n,r)\in(\mathbb{N}^*)^2$ :

$$
\boxed{a_{n,r}=\frac{1}{4^n}\left(\binom{2n-1}{n+r-1}-\binom{2n-1}{n+r}\right)}
$$

### Q20

> [!INDICATION]
> Relier $p_n$ à $\mathbb{P}(\mathcal{D}_n)$, puis à $\mathbb{P}(\mathcal{D}_n^+)$ par un argument de symétrie (c'est ici que $\theta=\frac12$ sert). La somme des $a_{n,r}$ est télescopique.

#### Solution

Pour $n=0$, $p_0=1=\frac{1}{4^0}\binom00$. Soit $n\ge1$. Par définition, $p_n=\mathbb{P}(\mathcal{D}_n)$.

Comme $\theta=\frac12$, les variables $-X_i$ sont indépendantes et de même loi que les $X_i$, donc $(-S_1,\dots,-S_{2n})$ a la même loi que $(S_1,\dots,S_{2n})$, et $\mathbb{P}(\mathcal{D}_n^-)=\mathbb{P}(\mathcal{D}_n^+)$. Avec les questions 16b, 17 et 19 :

$$
p_n=2\,\mathbb{P}(\mathcal{D}_n^+)=\frac{2}{4^n}\sum_{r=1}^n\left(\binom{2n-1}{n+r-1}-\binom{2n-1}{n+r}\right)
$$

La somme est télescopique et $\binom{2n-1}{2n}=0$, donc $p_n=\frac{2}{4^n}\binom{2n-1}{n}$. Enfin, par symétrie puis formule de Pascal :

$$
2\binom{2n-1}{n}=\binom{2n-1}{n}+\binom{2n-1}{n-1}=\binom{2n}{n}
$$

$$
\boxed{p_n=\frac{1}{4^n}\binom{2n}{n}}
$$

> [!METHODE]
> Contrôle rapide pour $n=1$ : $p_1=\mathbb{P}(S_2\ne0)=\mathbb{P}(X_1=X_2)=\frac12$, et la formule donne $\frac14\binom21=\frac12$.

## Troisième partie — Comportement asymptotique

**Fil de la partie.** Avec $\theta=\frac12$, les questions 15 et 20 donnent $\mathbb{P}(L_n=k)=\frac{1}{4^n}\binom{2k}{k}\binom{2(n-k)}{n-k}$. L'équivalent $\frac{1}{4^m}\binom{2m}{m}\sim\frac{1}{\sqrt{\pi m}}$ ramène la fonction de répartition de $L_n/n$ à la somme étudiée à la question 8.

### Q21

> [!INDICATION]
> a) À chaque pas, ajouter à `S` un nombre valant $1$ ou $-1$ avec probabilité $\frac12$, et mettre `L` à jour quand `S` s'annule.

> [!INDICATION]
> b) Comparer la forme de l'histogramme au graphe d'une fonction déjà tracée.

#### Solution

**a)** D'après la question 9, $X_i=2Y_i-1$ où $Y_i$ suit la loi de Bernoulli de paramètre $\frac12$. La marche ne s'annule qu'à des instants pairs $i=2k$ ; le dernier instant où cela se produit donne $L_n=k$.

```python
import numpy.random as rd
def DernierPassage(n):
    L=0
    S=0
    for i in range(1,2*n+1):
        S=S+2*rd.binomial(1,1/2)-1
        if S==0:
            L=i//2
    return L
```

**b)** L'histogramme, d'aire totale $1$, approche la loi de $\frac{L_{100}}{100}$. Il est en forme de U, symétrique par rapport à $\frac12$, très haut près de $0$ et de $1$, avec un creux d'ordonnée voisine de $0{,}6$ au milieu : c'est l'allure du graphe de $f=\frac1\pi g$ sur $]0,1[$, dont le minimum vaut $\frac2\pi\approx0{,}64$.

**Conjecture : la suite $\left(\frac{L_n}{n}\right)_{n\in\mathbb{N}^*}$ converge en loi vers une variable aléatoire suivant la loi arcsinus.**

### Q22

> [!INDICATION]
> a) Calculer le quotient $\frac{C_{n+1}}{C_n}$, puis un développement limité à l'ordre $2$ de $u_{n+1}-u_n$.

> [!INDICATION]
> b) Les sommes partielles de la série sont télescopiques.

#### Solution

**a)** Pour $n\in\mathbb{N}^*$, comme $\binom{2n+2}{n+1}=\frac{(2n+2)(2n+1)}{(n+1)^2}\binom{2n}{n}$ :

$$
\frac{C_{n+1}}{C_n}=\sqrt{\frac{n+1}{n}}\times\frac14\times\frac{(2n+2)(2n+1)}{(n+1)^2}=\sqrt{1+\frac1n}\times\frac{2n+1}{2n+2}
$$

Or $\frac{2n+1}{2n+2}=\frac{1+\frac{1}{2n}}{1+\frac1n}$, donc

$$
u_{n+1}-u_n=\ln\left(1+\frac{1}{2n}\right)-\frac12\ln\left(1+\frac1n\right)
$$

Avec $\ln(1+h)=h-\frac{h^2}{2}+o(h^2)$ quand $h$ tend vers $0$ :

$$
\begin{aligned}
u_{n+1}-u_n&=\frac{1}{2n}-\frac{1}{8n^2}-\frac12\left(\frac1n-\frac{1}{2n^2}\right)+o\left(\frac{1}{n^2}\right)\\
&=\frac{1}{8n^2}+o\left(\frac{1}{n^2}\right)
\end{aligned}
$$

Donc $u_{n+1}-u_n\sim\frac{1}{8n^2}$. La série de Riemann de terme général $\frac{1}{n^2}$ converge ; par le critère d'équivalence pour les séries à termes positifs, **la série de terme général $u_{n+1}-u_n$ converge.**

**b)** Pour $n\ge2$, par télescopage :

$$
u_n=u_1+\sum_{k=1}^{n-1}(u_{k+1}-u_k)
$$

La série converge, donc la suite $(u_n)$ converge vers un réel $\ell$. Par continuité de l'exponentielle, **$C_n=\mathrm{e}^{u_n}$ converge vers $\mathrm{e}^{\ell}$.**

> [!METHODE]
> Pour montrer qu'une suite $(u_n)$ converge, étudier la série de terme général $u_{n+1}-u_n$ : un équivalent en $\frac{1}{n^2}$ suffit. Ici il faut pousser le développement à l'ordre $2$, car les termes en $\frac1n$ se compensent.

### Q23

> [!INDICATION]
> a) $L_n$ est à valeurs entières : $[L_n\le nx]=[L_n\le\lfloor nx\rfloor]$. Utiliser ensuite les questions 15 et 20.

> [!INDICATION]
> b) Écrire chaque terme de la somme à l'aide de $C_k$ et $C_{n-k}$. c) Revenir à la définition de la limite de $(C_k)$. d) Encadrer $m_n$ et $M_n$ en appliquant la question 23c à deux couples de suites, l'un pour $C_k$, l'autre pour $C_{n-k}$.

#### Solution

**a)** $L_n$ est à valeurs dans $[\![0,n]\!]$, donc $\left[\frac{L_n}{n}\le x\right]=[L_n\le nx]=[L_n\le\lfloor nx\rfloor]$, et $0\le\lfloor nx\rfloor\le nx<n$. Avec $\theta=\frac12$, les questions 15 et 20 donnent, pour $k\in[\![0,n]\!]$ :

$$
\mathbb{P}(L_n=k)=\binom{2k}{k}\frac{1}{4^k}\times\frac{1}{4^{n-k}}\binom{2(n-k)}{n-k}
$$

En sommant pour $k$ allant de $0$ à $\lfloor nx\rfloor$ :

$$
\boxed{\mathbb{P}\left(\frac{L_n}{n}\le x\right)=\frac{1}{4^n}\sum_{k=0}^{\lfloor nx\rfloor}\binom{2k}{k}\binom{2(n-k)}{n-k}}
$$

**b)** Soit $n$ assez grand pour que $1\le a_n<\lfloor nx\rfloor$. Pour $k\in[\![a_n,\lfloor nx\rfloor]\!]$, on a $k\ge1$ et $n-k\ge n-\lfloor nx\rfloor\ge1$. Par définition de $C_k$ et $C_{n-k}$ :

$$
\frac{1}{4^n}\binom{2k}{k}\binom{2(n-k)}{n-k}=\frac{C_k}{\sqrt k}\times\frac{C_{n-k}}{\sqrt{n-k}}=\frac{C_kC_{n-k}}{\sqrt{k(n-k)}}
$$

Comme $m_n\le C_kC_{n-k}\le M_n$ et $\frac{1}{\sqrt{k(n-k)}}>0$, on obtient l'encadrement demandé en sommant pour $k$ allant de $a_n$ à $\lfloor nx\rfloor$.

**c)** Les ensembles $[\![\alpha_n,\beta_n]\!]$ sont finis et non vides, donc le minimum et le maximum existent. Soit $\varepsilon>0$. Comme $(C_k)$ converge vers $\frac{1}{\sqrt\pi}$, il existe un entier $K$ tel que, pour tout $k\ge K$ :

$$
\frac{1}{\sqrt\pi}-\varepsilon\le C_k\le\frac{1}{\sqrt\pi}+\varepsilon
$$

Comme $\alpha_n$ tend vers $+\infty$, il existe un rang $N$ tel que $\alpha_n\ge K$ pour tout $n\ge N$. Pour $n\ge N$, tout $k\in[\![\alpha_n,\beta_n]\!]$ vérifie $k\ge K$, donc

$$
\frac{1}{\sqrt\pi}-\varepsilon\le\min_{k\in[\![\alpha_n,\beta_n]\!]}C_k\le\max_{k\in[\![\alpha_n,\beta_n]\!]}C_k\le\frac{1}{\sqrt\pi}+\varepsilon
$$

Par définition de la limite, **les deux suites convergent vers $\frac{1}{\sqrt\pi}$.**

**d)** Quand $k$ décrit $[\![a_n,\lfloor nx\rfloor]\!]$, l'entier $n-k$ décrit $[\![n-\lfloor nx\rfloor,n-a_n]\!]$. On note $\mu_n$ et $\nu_n$ le minimum et le maximum de $C_k$ sur $[\![a_n,\lfloor nx\rfloor]\!]$, et $\mu'_n$, $\nu'_n$ ceux de $C_j$ sur $[\![n-\lfloor nx\rfloor,n-a_n]\!]$. Les $C_k$ étant strictement positifs :

$$
\mu_n\mu'_n\le m_n\le M_n\le\nu_n\nu'_n
$$

La question 23c s'applique aux suites $(a_n)$ et $(\lfloor nx\rfloor)$, car $1\le a_n\le\lfloor nx\rfloor$ pour $n$ assez grand et $a_n$ tend vers $+\infty$. Elle s'applique aussi aux suites $(n-\lfloor nx\rfloor)$ et $(n-a_n)$, car $1\le n-\lfloor nx\rfloor\le n-a_n$ et $n-\lfloor nx\rfloor\ge n(1-x)$ tend vers $+\infty$. Les quatre suites $\mu_n$, $\nu_n$, $\mu'_n$, $\nu'_n$ tendent donc vers $\frac{1}{\sqrt\pi}$ et, par encadrement, $m_n$ et $M_n$ tendent vers $\frac1\pi$.

D'après le résultat admis après la question 8, $\sum_{k=a_n}^{\lfloor nx\rfloor}\frac{1}{\sqrt{k(n-k)}}$ tend vers $G(x)$. Les deux membres extrêmes de l'encadrement de la question 23b tendent donc vers $\frac{G(x)}{\pi}$, et par encadrement :

$$
\boxed{\lim_{n\to+\infty}\frac{1}{4^n}\sum_{k=a_n}^{\lfloor nx\rfloor}\binom{2k}{k}\binom{2(n-k)}{n-k}=\frac{G(x)}{\pi}}
$$

> [!PIEGE]
> $m_n$ n'est pas le produit des deux minimums : on ne dispose que de l'encadrement $\mu_n\mu'_n\le m_n$. Il suffit, puisque les deux bornes ont la même limite.

### Q24

> [!INDICATION]
> a) Une suite d'entiers qui tend vers l'infini moins vite que $\sqrt n$.

> [!INDICATION]
> b) La suite $(C_n)$ converge, donc elle est bornée. Majorer chacun des $a_n$ termes de la somme par une constante fois $\frac{1}{\sqrt n}$.

#### Solution

**a)** La suite $a_n=\lfloor n^{1/4}\rfloor$ convient : $n^{1/4}-1<a_n\le n^{1/4}$, donc $a_n\ge1$, $a_n$ tend vers $+\infty$ et $0\le\frac{a_n}{\sqrt n}\le n^{-1/4}$ tend vers $0$. Enfin, pour $n$ assez grand, $a_n\le n^{1/4}<nx-1<\lfloor nx\rfloor$.

**b)** On note

$$
R_n=\frac{1}{4^n}\sum_{k=0}^{a_n-1}\binom{2k}{k}\binom{2(n-k)}{n-k}
$$

La suite $(C_m)_{m\ge1}$ converge, donc elle est bornée : il existe $K>0$ tel que $0<C_m\le K$ pour tout $m\ge1$. Comme $\frac{a_n}{n}=\frac{a_n}{\sqrt n}\times\frac{1}{\sqrt n}$ tend vers $0$, on a $1\le a_n\le\frac n2$ pour $n$ assez grand ; on se place à un tel rang.

- Le terme d'indice $k=0$ vaut $\frac{1}{4^n}\binom{2n}{n}=\frac{C_n}{\sqrt n}\le\frac{K}{\sqrt n}$.
- Pour $1\le k\le a_n-1$, on a $n-k\ge\frac n2\ge1$, donc $k(n-k)\ge\frac n2$ et, comme à la question 23b :

$$
\frac{1}{4^n}\binom{2k}{k}\binom{2(n-k)}{n-k}=\frac{C_kC_{n-k}}{\sqrt{k(n-k)}}\le\frac{K^2\sqrt2}{\sqrt n}
$$

En sommant ces $a_n$ termes, et comme $a_n\ge1$ :

$$
0\le R_n\le\frac{K+(a_n-1)K^2\sqrt2}{\sqrt n}\le\left(K+K^2\sqrt2\right)\frac{a_n}{\sqrt n}
$$

Le majorant tend vers $0$ par hypothèse. Par encadrement :

$$
\boxed{\lim_{n\to+\infty}\frac{1}{4^n}\sum_{k=0}^{a_n-1}\binom{2k}{k}\binom{2(n-k)}{n-k}=0}
$$

### Q25

> [!INDICATION]
> Choisir une suite $(a_n)$ qui vérifie à la fois les hypothèses des questions 23 et 24, puis couper la somme de la question 23a en $k=a_n$.

> [!INDICATION]
> La fonction de répartition limite est continue sur $\mathbb{R}$ : il faut la limite en tout réel $x$, y compris $x\le0$ et $x\ge1$.

#### Solution

On note $F_n$ la fonction de répartition de $\frac{L_n}{n}$ et $F$ celle de la loi arcsinus. D'après la question 6a, $F(x)=0$ si $x<0$, $F(x)=\frac{G(x)}{\pi}$ si $x\in[0,1]$ et $F(x)=1$ si $x>1$ ; $F$ est continue sur $\mathbb{R}$.

- **Si $x<0$**, $F_n(x)=0=F(x)$ car $L_n\ge0$. **Si $x\ge1$**, $F_n(x)=1=F(x)$ car $L_n\le n$.
- **Si $x=0$**, $F_n(0)=\mathbb{P}(L_n=0)=p_n=\frac{C_n}{\sqrt n}$, qui tend vers $0=F(0)$ car $(C_n)$ est bornée.
- **Si $x\in\,]0,1[$**, on prend $a_n=\lfloor n^{1/4}\rfloor$. Cette suite vérifie les hypothèses de la question 24 (question 24a), donc aussi celles de la question 23, puisque $\frac{a_n}{n}\le\frac{a_n}{\sqrt n}$. Pour $n$ assez grand, la question 23a donne

$$
F_n(x)=\frac{1}{4^n}\sum_{k=0}^{a_n-1}\binom{2k}{k}\binom{2(n-k)}{n-k}+\frac{1}{4^n}\sum_{k=a_n}^{\lfloor nx\rfloor}\binom{2k}{k}\binom{2(n-k)}{n-k}
$$

Le premier terme tend vers $0$ (question 24b) et le second vers $\frac{G(x)}{\pi}$ (question 23d). Donc $F_n(x)$ tend vers $F(x)$.

Ainsi $F_n(x)$ tend vers $F(x)$ en tout réel $x$ :

$$
\boxed{\frac{L_n}{n}\ \text{converge en loi vers une variable de loi arcsinus, et }\lim_{n\to+\infty}\mathbb{P}\left(\frac{L_n}{n}\le x\right)=\frac2\pi\arcsin(\sqrt x)\ \text{pour }x\in[0,1]}
$$

La conjecture de la question 21b est démontrée.

> [!METHODE]
> Convergence en loi par les fonctions de répartition : on coupe la somme en un « début » négligeable (peu de termes, chacun petit) et un « cœur » où l'équivalent des termes est uniforme.

## Bilan

- **Première partie** : $G:x\mapsto2\arcsin(\sqrt x)$ est une primitive de $g$ sur $]0,1[$, $\int_0^1g(t)\,\mathrm{d}t=\pi$, $\mathbb{E}(X)=\frac12$, $\sin^2\left(\frac\pi2U\right)$ suit la loi arcsinus, et $\sum_{k=a_n}^{\lfloor nx\rfloor}\frac{1}{\sqrt{k(n-k)}}$ tend vers $G(x)$.
- **Deuxième partie** : $\frac12(S_n+n)$ suit la loi $\mathcal{B}(n,\theta)$ ; $\mathbb{P}(L_n=k)=\binom{2k}{k}\theta^k(1-\theta)^kp_{n-k}$ ; pour $\theta=\frac12$, $p_n=\frac{1}{4^n}\binom{2n}{n}$.
- **Troisième partie** : $(C_n)$ converge ; $\mathbb{P}\left(\frac{L_n}{n}\le x\right)$ tend vers $\frac2\pi\arcsin(\sqrt x)$ pour $x\in[0,1]$ : $\frac{L_n}{n}$ converge en loi vers la loi arcsinus.

**Méthodes à retenir.**
- Loi d'une fonction d'une variable à densité : passer par la fonction de répartition (question 6).
- Comparaison somme-intégrale pour une fonction monotone, avec sommes télescopiques d'une primitive (questions 7 et 8).
- Marche aléatoire : parité de $S_n$, indépendance des accroissements futurs vis-à-vis du passé, symétrie quand $\theta=\frac12$ (questions 12, 14 et 20).
- Convergence d'une suite par la série de ses différences (question 22).
- Convergence en loi : limite de la fonction de répartition en tout point de continuité de la limite (question 25).

**Prérequis à revoir.** Théorème de la bijection, intégrales impropres et changement de variable affine, théorème limite central et intervalle de confiance asymptotique, lemme des coalitions, formule de Pascal, développement limité de $\ln(1+h)$, séries de Riemann.

**Questions transposables.** L'intervalle de confiance de la question 11 est celui du paramètre d'une loi de Bernoulli. Le découpage au dernier passage en $0$ (questions 14 et 15) et la récurrence sur les trajectoires positives (questions 18 et 19) reviennent dans les sujets sur les marches aléatoires.

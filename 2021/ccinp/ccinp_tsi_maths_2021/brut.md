# CCINP TSI — Maths 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4df14a695c884ab4e04476ffad8cee88815a10a7#diff-c35515913c771e465aba4adac547535a5868b23f540bde540a44be5bbdd6e9e5) |

## Présentation du sujet

Épreuve spécifique de mathématiques de la filière TSI : 4 heures, calculatrices interdites, trois problèmes indépendants, 52 questions (Q1 à Q52).

- **Problème 1 (Q1–Q19)** : étude de la fonction $g : x \mapsto x^x$ sur $]0,+\infty[$ (dérivabilité, variations, tangente en 1, position relative, encadrement graphique de $\int_0^1 x^x\,\mathrm{d}x$) ; expression de $\int_0^1 x^x\,\mathrm{d}x$ comme somme d'une série, via les intégrales $\int_0^1 x^n(\ln x)^k\,\mathrm{d}x$ et une fonction Python d'approximation ; étude du point critique de la surface $z = x^y - x$.
- **Problème 2 (Q20–Q30)** : convergence et limite des intégrales $I_n = \int_0^{+\infty}\frac{\sin((2n+1)x)}{\sin x}e^{-x}\,\mathrm{d}x$, par découpage en intervalles de longueur $\pi$, identité géométrique finie et coefficients de Fourier de la fonction $2\pi$-périodique égale à $e^{-t/2}$ sur $[0,2\pi[$ ; théorème de Dirichlet.
- **Problème 3 (Q31–Q52)** : rotations du plan et racines $n$-ièmes de l'unité ; marche aléatoire de la boussole sur $\{1,i,-1,-i\}$ (matrice de transition $M$, spectre, diagonalisation) ; espace $V_f(\Omega)$ des variables aléatoires réelles discrètes à valeurs finies, muni du produit scalaire $\Phi(X,Y)=\mathrm{E}(XY)$, et orthonormalité de lois de Rademacher indépendantes.

Notions du programme mobilisées : dérivation et croissance comparée, développements limités et série entière de l'exponentielle, intégration par parties et majoration de restes de séries, fonctions de deux variables (point critique, plan tangent), séries de Fourier et théorème de Dirichlet, géométrie complexe (rotations, racines de l'unité), probabilités (loi binomiale, indépendance, espérance), réduction des matrices symétriques, produits scalaires sur des espaces de variables aléatoires.

## Problème 1 — Fonction $x^x$, somme d'une série et point critique d'une surface

### Partie I — Étude de la fonction $g$

### Q1

#### Solution

$g(1) = 1^1 = \boxed{1}$.

Sur $I = ]0,+\infty[$, $g = \exp \circ u$ avec $u : x \mapsto x\ln x$. La fonction $u$ est dérivable sur $I$ (produit de fonctions dérivables, $\ln$ étant définie sur $I$) et $\exp$ est dérivable sur $\mathbb{R}$ : $g$ est dérivable sur $I$, et

$$g'(x) = (1+\ln x)\,e^{x\ln x} = (1+\ln x)\,x^x.$$

### Q2

#### Solution

Pour $x \in I$, $x^x > 0$, donc $\operatorname{sgn} g'(x) = \operatorname{sgn}(1+\ln x)$ : $g'(x) < 0$ sur $]0,e^{-1}[$, $g'(e^{-1}) = 0$, $g'(x) > 0$ sur $]e^{-1},+\infty[$.

Limites : par croissance comparée, $\lim_{x\to 0^+} x\ln x = 0$, donc $\lim_{x\to 0^+} g(x) = e^0 = 1$ ; et $\lim_{x\to+\infty} x\ln x = +\infty$, donc $\lim_{x\to+\infty} g(x) = +\infty$.

Tableau de variations :

| $x$ | $0$ | | $e^{-1}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $+$ | |
| $g(x)$ | $1$ | $\searrow$ | $e^{-1/e}$ | $\nearrow$ | $+\infty$ |

avec $g(e^{-1}) = (e^{-1})^{e^{-1}} = e^{-1/e} \approx 0{,}69$ (minimum) et $g(1) = 1$.

### Q3

#### Solution

La tangente au point d'abscisse $1$ a pour équation $y = g(1) + g'(1)(x-1)$. Or $g(1) = 1$ et $g'(1) = (1+\ln 1)\cdot 1^1 = 1$, donc

$$\boxed{y = 1 + (x-1) = x.}$$

### Q4

#### Solution

L'écart entre la courbe et la tangente vaut, d'après le développement limité admis,

$$g(x) - \big(1+(x-1)\big) = (x-1)^2 + o\big((x-1)^2\big) \underset{x\to 1}{\sim} (x-1)^2 > 0 \text{ pour } x \neq 1.$$

**La courbe est strictement au-dessus de la tangente au voisinage de $1$**, avec contact au point $(1,1)$.

### Q5

#### Solution

Sur $]0,2]$ : la courbe part de la limite $1$ en $0^+$, décroît jusqu'au minimum $(e^{-1}, e^{-1/e}) \approx (0{,}37\,;\,0{,}69)$, croît en passant par $(1,1)$ où elle touche la tangente $y=x$, et atteint $g(2) = 2^2 = 4$. Pour étendre la conclusion locale de Q4, on remarque que, pour $x>0$ et $x\ne 1$,

$$\frac{g(x)}{x}=\exp\big((x-1)\ln x\big)>1,$$

car $x-1$ et $\ln x$ ont le même signe strict. La courbe est donc au-dessus de la tangente sur tout $]0,2]$, avec égalité seulement en $1$.

Les étoiles tracent la courbe et les points la tangente. Le cercle vide indique la limite en $0$. Les points $M$, $A$ et $B$ repèrent respectivement le minimum, le contact et l'extrémité droite.

```text
    y
  4 |                                                     B  y = x^x
    |                                                    *
    |                                                    *
    |                                                   *
    |                                                   *
    |                                                  *
    |                                                 *
  3 |                                                *
    |                                               *
    |                                               *
    |                                              *
    |                                             *
    |                                           **
    |                                          *
  2 |                                         *          ··  y = x
    |                                       **       ····
    |                                      *     ····
    |                                    **  ····
    |                                  **····
    |                               ***··
    |                            ***·
  1 o                        **A*
    |**                 *****·
    |  *******M*********··
    |             ····
    |         ····
    |     ····
    | ····
  0 +--------------------------+--------------------------+---> x
    0                          1                          2
```

### Q6

#### Solution

Sur $[0,1]$, le graphique (Q5) montre que la courbe reste entre les deux horizontales $y=e^{-1}$ et $y=1$ :

- le minimum de $g$ sur $[0,1]$ vaut $g(e^{-1}) = e^{-1/e} \approx 0{,}69 > e^{-1} \approx 0{,}37$, donc $g(x) > e^{-1}$ sur $[0,1]$ ;
- $g(x) < 1$ sur $]0,1[$ (la fonction décroît depuis la limite $1$ en $0^+$, puis croît vers $g(1)=1$).

Ces fonctions sont continues sur $[0,1]$ ($g$ étant prolongée par $g(0)=1$) et les inégalités sont strictes sur $]0,1[$, donc les intégrales vérifient les mêmes inégalités strictes :

$$e^{-1} = \int_0^1 e^{-1}\,\mathrm{d}x < \int_0^1 x^x\,\mathrm{d}x < \int_0^1 1\,\mathrm{d}x = 1,$$

d'où $\boxed{e^{-1} < \int_0^1 x^x\,\mathrm{d}x < 1}$.

### Partie II — Une approximation plus précise de $\int_0^1 x^x\,\mathrm{d}x$

### II.1 — Un calcul d'intégrales

### Q7

#### Solution

$$\int_0^1 x^n\,\mathrm{d}x = \left[\frac{x^{n+1}}{n+1}\right]_0^1 = \boxed{\frac{1}{n+1}}.$$

### Q8

#### Solution

Soit $(n,k)\in\mathbb{N}^*\times\mathbb{N}$ comme dans l'énoncé. Par croissance comparée, on obtient

$$\lim_{x\to 0^+} x^n (\ln x)^k = 0,$$

puisque $n \geq 1$ donne une puissance strictement positive de $x$, qui l'emporte sur toute puissance de $|\ln x|$. La fonction $x \mapsto x^n(\ln x)^k$ est donc prolongeable par continuité en $0$, la valeur du prolongement en $0$ étant $0$. Dans la suite, on note de la même façon la fonction prolongée.

### Q9

#### Solution

La relation demandée suppose $k\geq 1$, bien que l'énoncé autorise $k=0$. Pour $k=0$, l'intégrale de droite contiendrait $x^n/\ln x\sim 1/(x-1)$ en $1$ et divergerait. L'intégrale de gauche vaut alors $1/(n+1)$ par Q7.

Pour $n,k\geq 1$, on intègre par parties sur $[a,1]$ avec $0<a<1$. On pose $u = (\ln x)^k$ et $\mathrm{d}v = x^n\,\mathrm{d}x$, donc $\mathrm{d}u = k(\ln x)^{k-1}\frac{\mathrm{d}x}{x}$ et $v = \frac{x^{n+1}}{n+1}$.

$$\int_a^1 x^n(\ln x)^k\,\mathrm{d}x = \left[\frac{x^{n+1}}{n+1}(\ln x)^k\right]_a^1 - \frac{k}{n+1}\int_a^1 x^n(\ln x)^{k-1}\,\mathrm{d}x.$$

Le terme de bord est nul en $1$ et tend vers $0$ en $a$ quand $a\to0^+$, d'après Q8. Les deux intégrandes se prolongent continûment en $0$ par Q8. En passant à la limite, on obtient

$$\boxed{\int_0^1 x^n(\ln x)^k\,\mathrm{d}x = -\frac{k}{n+1}\int_0^1 x^n(\ln x)^{k-1}\,\mathrm{d}x.}$$

### Q10

#### Solution

Fixons $n \in \mathbb{N}^*$ et montrons par récurrence sur $k \in \mathbb{N}$ la propriété

$$\mathcal{P}(k) : \int_0^1 x^n(\ln x)^k\,\mathrm{d}x = \frac{(-1)^k k!}{(n+1)^{k+1}}.$$

- **Initialisation** ($k=0$) : Q7 donne $\int_0^1 x^n\,\mathrm{d}x = \frac{1}{n+1} = \frac{(-1)^0 0!}{(n+1)^1}$.
- **Hérédité** : si $\mathcal{P}(k-1)$ est vraie, Q9 donne

$$\int_0^1 x^n(\ln x)^k\,\mathrm{d}x = -\frac{k}{n+1}\cdot\frac{(-1)^{k-1}(k-1)!}{(n+1)^k} = \frac{(-1)^k k!}{(n+1)^{k+1}}.$$

Donc pour tout $k \in \mathbb{N}$ :

$$\boxed{\int_0^1 x^n(\ln x)^k\,\mathrm{d}x = \frac{(-1)^k k!}{(n+1)^{k+1}}.}$$

Pour $(n,k) = (0,0)$ : $\int_0^1 x^0(\ln x)^0\,\mathrm{d}x = \int_0^1 1\,\mathrm{d}x = 1 = \frac{(-1)^0 0!}{1^1}$.

### II.2 — Expression de $\int_0^1 x^x\,\mathrm{d}x$ à l'aide d'une série

### Q11

#### Solution

$$\boxed{e^z = \sum_{n=0}^{+\infty}\frac{z^n}{n!}, \quad \text{rayon de convergence } R = +\infty.}$$

### Q12

#### Solution

Pour $x \in ]0,1]$, $x^x = e^{x\ln x}$, donc d'après Q11 :

$$x^x = \sum_{n=0}^{+\infty}\frac{(x\ln x)^n}{n!}.$$

Posons $u_n(x) = \frac{(x\ln x)^n}{n!}$ sur $]0,1]$, avec $u_0(0)=1$ et $u_n(0)=0$ pour $n\geq 1$. Ces fonctions sont continues sur $[0,1]$ par Q8. D'après Q2, $x\ln x=\ln g(x)$ atteint son minimum $-1/e$ en $e^{-1}$ et son maximum $0$ aux bornes après prolongement.

Ainsi $|u_n(x)|\leq M_n$ avec $M_n=(1/e)^n/n!$. Par Q11, la série de ces majorants a pour somme $e^{1/e}$. En majorant le reste pour tout $x\in[0,1]$, on obtient

$$\begin{aligned}
\left|\int_0^1 x^x\,\mathrm{d}x-\sum_{n=0}^N\int_0^1 u_n(x)\,\mathrm{d}x\right|
&\leq \int_0^1\left|x^x-\sum_{n=0}^N u_n(x)\right|\,\mathrm{d}x\\
&\leq \sum_{n=N+1}^{+\infty} M_n.
\end{aligned}$$

Ce dernier reste tend vers $0$ quand $N\to+\infty$. On en déduit

$$\boxed{\int_0^1 x^x\,\mathrm{d}x = \sum_{n=0}^{+\infty}\frac{1}{n!}\int_0^1 (x\ln x)^n\,\mathrm{d}x = \sum_{n=0}^{+\infty}\frac{1}{n!}\int_0^1 x^n(\ln x)^n\,\mathrm{d}x.}$$

### Q13

#### Solution

D'après Q10 appliquée avec $k=n$ (pour $n=0$, c'est le cas $(n,k)=(0,0)$) : $\int_0^1 x^n(\ln x)^n\,\mathrm{d}x = \frac{(-1)^n n!}{(n+1)^{n+1}}$. En injectant dans Q12 :

$$\boxed{\int_0^1 x^x\,\mathrm{d}x = \sum_{n=0}^{+\infty}\frac{(-1)^n}{(n+1)^{n+1}}.}$$

### Q14

#### Solution

On approche $I = \int_0^1 x^x\,\mathrm{d}x$ par la somme partielle $S_p = \sum_{n=0}^{p}\frac{(-1)^n}{(n+1)^{n+1}}$. L'énoncé admet la majoration

$$|I-S_p| = |R_p| \leq \frac{1}{(p+2)^{p+2}}.$$

On utilise `Fraction(a, b)` pour représenter exactement le rationnel $a/b$ et éviter les erreurs d'arrondi dans la somme.

```python
from fractions import Fraction

def approximation(e):
    p = 0
    while Fraction(1, (p + 2) ** (p + 2)) > e:
        p = p + 1
    somme = Fraction(0)
    for n in range(p + 1):
        somme = somme + Fraction((-1) ** n, (n + 1) ** (n + 1))
    return somme
```

La borne tend vers $0$, donc la boucle s'arrête pour tout $e>0$ au premier entier $p$ tel que $\frac{1}{(p+2)^{p+2}} \leq e$. La fonction renvoie alors $S_p$ et $|I-S_p|\leq e$.

Pour $e=1/27$, la borne vaut $1/4$ au rang $0$ et $1/27$ au rang $1$. Il suffit donc de deux termes.

$$\boxed{S_1=1-\frac14=\frac34},\qquad \left|\int_0^1 x^x\,\mathrm{d}x-\frac34\right|\leq\frac1{27}.$$

### Partie III — Étude du point critique de la surface $z = x^y - x$

### Q15

#### Solution

$f(x,y) = x^y - x = e^{y\ln x} - x$ est définie si et seulement si $x > 0$ :

$$\boxed{D_f = \left]0,+\infty\right[\times\mathbb{R},}$$

représenté dans le plan par le demi-plan ouvert situé à droite de l'axe des ordonnées ($x>0$). La zone hachurée exclut l'axe en pointillés.

```text
          y
          ^
          :  / / / / / /
          : / / / / / /
          :  / / / / / /
  --------O--------------> x
          :  / / / / / /
          : / / / / / /
          :  / / / / / /
```

### Q16

#### Solution

$f$ est de classe $C^1$ sur $D_f$ et

$$\frac{\partial f}{\partial x}(x,y) = y\,x^{y-1} - 1, \qquad \frac{\partial f}{\partial y}(x,y) = \ln(x)\,x^y.$$

Un point critique annule les deux dérivées partielles. Comme $x^y > 0$, $\frac{\partial f}{\partial y}(x,y) = 0 \iff \ln x = 0 \iff x = 1$ ; alors $\frac{\partial f}{\partial x}(1,y) = y-1 = 0 \iff y = 1$. Réciproquement, $(1,1)$ annule bien le gradient. Donc

$$\boxed{\text{l'unique point critique de } f \text{ est } (1,1), \quad f(1,1) = 1^1 - 1 = 0.}$$

### Q17

#### Solution

$f(1+h,1-h) = (1+h)^{1-h} - (1+h)$. Or $(1+h)^{1-h} = \exp\big((1-h)\ln(1+h)\big)$ et, à l'ordre 2 au voisinage de $0$ :

$$(1-h)\ln(1+h) = (1-h)\left(h - \frac{h^2}{2} + o(h^2)\right) = h - \frac{3h^2}{2} + o(h^2).$$

Avec $u = h - \frac{3h^2}{2} + o(h^2)$ (donc $u^2 = h^2 + o(h^2)$), $\exp(u) = 1 + u + \frac{u^2}{2} + o(u^2)$ donne

$$(1+h)^{1-h} = 1 + h - h^2 + o(h^2),$$

d'où

$$\boxed{f(1+h,1-h) = -h^2 + o(h^2).}$$

### Q18

#### Solution

On a $f(1,1) = 0$. D'une part, Q4 appliquée à $g$ en $1+h$ donne $g(1+h) = 1+h+h^2+o(h^2)$, donc le long de la direction $(1,1)$ :

$$f(1+h,1+h) = g(1+h) - (1+h) = h^2 + o(h^2) > 0 \text{ pour } h\neq 0 \text{ assez petit}.$$

D'autre part, Q17 donne, le long de la direction $(1,-1)$ : $f(1+h,1-h) = -h^2 + o(h^2) < 0$ pour $h\neq 0$ assez petit. Dans tout voisinage de $(1,1)$, $f$ prend donc des valeurs strictement supérieures et strictement inférieures à $f(1,1)=0$ : **le point critique $(1,1)$ n'est pas un extremum local** (point col).

### Q19

#### Solution

Le plan tangent à la surface $z=f(x,y)$ au point $(1,1,0)$ a pour équation

$$z = f(1,1) + \frac{\partial f}{\partial x}(1,1)(x-1) + \frac{\partial f}{\partial y}(1,1)(y-1) = 0,$$

soit $\boxed{z = 0}$ (plan horizontal passant par $(1,1,0)$). D'après Q18, **la surface traverse son plan tangent** en $(1,1,0)$. Plus précisément,

$$f(x,y)=x\left(e^{(y-1)\ln x}-1\right).$$

Comme $x>0$ et que $\ln x$ a le signe de $x-1$, cette expression a le signe de $(x-1)(y-1)$. La surface est au-dessus du plan lorsque ce produit est positif et au-dessous lorsqu'il est négatif. Dans $D_f$, l'intersection avec le plan correspond à $x=1$ ou $y=1$.

## Problème 2 — Calcul d'une limite à l'aide d'une série de Fourier

### Partie I — Existence des $I_n$ et réécriture

### Q20

#### Solution

$I_0 = \int_0^{+\infty} e^{-x}\,\mathrm{d}x$ converge (intégrale de référence) et

$$\boxed{I_0 = \left[-e^{-x}\right]_0^{+\infty} = 1.}$$

### Q21

#### Solution

$\sum_{p\geq 0} e^{-p\pi}$ est une série géométrique de raison $e^{-\pi} \in \,]0,1[$, donc elle converge et

$$\boxed{\sum_{p=0}^{+\infty} e^{-p\pi} = \frac{1}{1-e^{-\pi}}.}$$

### Q22

#### Solution

$$1 - e^{2i\theta} = e^{i\theta}\left(e^{-i\theta} - e^{i\theta}\right) = e^{i\theta}\left(-2i\sin\theta\right),$$

d'où $\boxed{1 - e^{2i\theta} = -2i\,e^{i\theta}\sin\theta}$.

### Q23

#### Solution

Soit $x \in \mathbb{R}$ avec $\sin x \neq 0$. Par le changement d'indice $k \leftarrow k+n$ :

$$\sum_{k=-n}^{n} e^{2ikx} = \sum_{j=0}^{2n} e^{2i(j-n)x} = e^{-2inx}\sum_{j=0}^{2n}\left(e^{2ix}\right)^j = e^{-2inx}\,\frac{e^{2i(2n+1)x}-1}{e^{2ix}-1}.$$

D'après Q22, $e^{2i(2n+1)x}-1 = 2i\,e^{i(2n+1)x}\sin((2n+1)x)$ et $e^{2ix}-1 = 2i\,e^{ix}\sin x$, donc

$$\sum_{k=-n}^{n} e^{2ikx} = e^{-2inx}\cdot e^{2inx}\cdot\frac{\sin((2n+1)x)}{\sin x} = \boxed{\frac{\sin((2n+1)x)}{\sin x}}.$$

En $x=p\pi$ avec $p\in\mathbb Z$, le quotient n'est pas défini. La somme de gauche est continue et chacun de ses $2n+1$ termes vaut alors $1$. Le quotient admet donc en chacun de ces points un **prolongement continu de valeur $2n+1$**, que l'on utilise dans la suite.

### Q24

#### Solution

Pour $x\geq 0$, d'après Q23 et l'inégalité triangulaire :

$$\left|\frac{\sin((2n+1)x)}{\sin x}\right|e^{-x} = \left|\sum_{k=-n}^{n} e^{2ikx}\right|e^{-x} \leq \left(\sum_{k=-n}^{n}1\right)e^{-x},$$

d'où $\boxed{\left|\frac{\sin((2n+1)x)}{\sin x}\right|e^{-x} \leq (2n+1)\,e^{-x}}$ pour tout $x\geq 0$.

### Q25

#### Solution

**Convergence.** Avec le prolongement de Q23, la fonction $h_n(x) = \frac{\sin((2n+1)x)}{\sin x}e^{-x}$ est continue sur $[0,+\infty[$. Par Q24, $|h_n(x)| \leq (2n+1)e^{-x}$, dont l'intégrale est finie d'après Q20. L'intégrale $I_n$ converge donc absolument.

**Réécriture.** Par la relation de Chasles, pour tout $N\in\mathbb N$,

$$\sum_{p=0}^{N}\int_{p\pi}^{(p+1)\pi}h_n(x)\,\mathrm{d}x
=\int_0^{(N+1)\pi}h_n(x)\,\mathrm{d}x.$$

Le membre de droite tend vers $I_n$ quand $N\to+\infty$. En utilisant Q23 dans chaque intégrale, on obtient

$$\boxed{I_n = \sum_{p=0}^{+\infty}\int_{p\pi}^{(p+1)\pi}\left(\sum_{k=-n}^{n} e^{2ikx}\right)e^{-x}\,\mathrm{d}x.}$$

### Partie II — Étude de la convergence de $(I_n)$

### Q26

#### Solution

Pour $k \in \mathbb{N}^*$, $\cos(-kt) = \cos(kt)$ et $\sin(-kt) = -\sin(kt)$, donc

$$\boxed{a_k(f)+a_{-k}(f) = 2a_k(f), \qquad b_k(f)+b_{-k}(f) = 0.}$$

### Q27

#### Solution

Dans $\int_{p\pi}^{(p+1)\pi}$, posons $t = 2x-2p\pi$, c'est-à-dire $x = \frac{t+2p\pi}{2}$ et $\mathrm{d}x = \frac{\mathrm{d}t}{2}$ ; quand $x$ décrit $[p\pi,(p+1)\pi]$, $t$ décrit $[0,2\pi]$. Alors $e^{-x} = e^{-t/2}e^{-p\pi} = f(t)e^{-p\pi}$ sur $[0,2\pi[$ et $e^{2ikx} = e^{ik(t+2p\pi)} = e^{ikt}e^{2ikp\pi} = e^{ikt}$. Donc

$$\int_{p\pi}^{(p+1)\pi} e^{2ikx}e^{-x}\,\mathrm{d}x = \frac{e^{-p\pi}}{2}\int_0^{2\pi} e^{ikt}f(t)\,\mathrm{d}t.$$

En reportant dans Q25 :

$$\boxed{I_n = \frac{1}{2}\sum_{p=0}^{+\infty}\int_0^{2\pi}\left(\sum_{k=-n}^{n} e^{ikt}\right)e^{-t/2}e^{-p\pi}\,\mathrm{d}t.}$$

### Q28

#### Solution

D'après Q21, $\sum_{p\geq 0}e^{-p\pi} = \frac{1}{1-e^{-\pi}}$, et $\int_0^{2\pi} f(t)e^{ikt}\,\mathrm{d}t = \int_0^{2\pi}f(t)\cos(kt)\,\mathrm{d}t + i\int_0^{2\pi}f(t)\sin(kt)\,\mathrm{d}t = \pi\left(a_k(f)+i\,b_k(f)\right)$. Q27 donne alors

$$\boxed{I_n = \frac{\pi}{2(1-e^{-\pi})}\sum_{k=-n}^{n}\left(a_k(f)+i\,b_k(f)\right).}$$

### Q29

#### Solution

D'après Q26, $\sum_{k=-n}^{n}b_k(f) = b_0(f) + \sum_{k=1}^{n}(b_k+b_{-k}) = 0$ (car $b_0(f) = \frac{1}{\pi}\int_0^{2\pi}f(t)\sin 0\,\mathrm{d}t = 0$), et $\sum_{k=-n}^{n}a_k(f) = a_0(f) + 2\sum_{k=1}^{n}a_k(f)$. Q28 devient

$$\boxed{I_n = \frac{\pi}{1-e^{-\pi}}\left(\frac{a_0(f)}{2} + \sum_{k=1}^{n}a_k(f)\right).}$$

### Q30

#### Solution

La fonction $f$ (prolongement $2\pi$-périodique de $t \mapsto e^{-t/2}$) est $C^1$ par morceaux sur $\mathbb{R}$, avec en $0$ un saut : $f(0^+) = 1$ et $f(0^-) = f(2\pi^-) = e^{-\pi}$. Le théorème de Dirichlet appliqué en $0$ donne

$$\frac{a_0(f)}{2} + \sum_{k=1}^{+\infty}a_k(f) = \frac{f(0^+)+f(0^-)}{2} = \frac{1+e^{-\pi}}{2}.$$

Par Q29, quand $n\to+\infty$ :

$$\boxed{I_n \underset{n\to+\infty}{\longrightarrow} \frac{\pi}{1-e^{-\pi}}\cdot\frac{1+e^{-\pi}}{2} = \frac{\pi}{2}\cdot\frac{1+e^{-\pi}}{1-e^{-\pi}}.}$$

## Problème 3 — Variables aléatoires à valeurs dans $\{-1,1\}$

### Partie I — Marche aléatoire sur un carré

### I.1 — Rotations du plan

### Q31

#### Solution

$$\boxed{R_\theta = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}}$$

### Q32

#### Solution

$$\boxed{f_\theta(x,y) = (x\cos\theta - y\sin\theta,\; x\sin\theta + y\cos\theta).}$$

### Q33

#### Solution

L'affixe de $f_\theta(x,y)$ est

$$(x\cos\theta - y\sin\theta) + i(x\sin\theta + y\cos\theta) = x(\cos\theta+i\sin\theta) + iy(\cos\theta+i\sin\theta) = e^{i\theta}(x+iy),$$

d'où $\boxed{\text{affixe de } f_\theta(x,y) = e^{i\theta}(x+iy).}$

### I.2 — Racines $n$-ièmes de l'unité

### Q34

#### Solution

Pour $k \in \{0,\dots,n-1\}$ : $\omega_k^n = \left(e^{2k\pi i/n}\right)^n = e^{2k\pi i} = 1$, donc chaque $\omega_k$ est racine $n$-ième de l'unité. Les $\omega_k$ sont deux à deux distincts (leurs arguments $\frac{2k\pi}{n}$ sont distincts dans $[0,2\pi[$). Le polynôme $z^n-1$, de degré $n$, admet au plus $n$ racines : les $n$ nombres $\omega_0,\dots,\omega_{n-1}$ sont donc exactement toutes les racines $n$-ièmes de l'unité.

### Q35

#### Solution

$$r_{2\pi/n}(\omega_k) = e^{2\pi i/n}\omega_k = e^{2\pi i/n}e^{2k\pi i/n} = e^{2(k+1)\pi i/n} = \omega_{k+1} \text{ pour } k \in \{0,\dots,n-2\},$$

et pour $k=n-1$ : $r_{2\pi/n}(\omega_{n-1}) = e^{2n\pi i/n} = 1 = \omega_0$. Donc $\boxed{r_{2\pi/n}(\omega_k) = \omega_{k+1}}$ (indices pris modulo $n$).

### Q36

#### Solution

Pour $n=4$, $\omega_k = e^{k\pi i/2}$, donc

$$\boxed{\omega_0 = 1,\quad \omega_1 = i,\quad \omega_2 = -1,\quad \omega_3 = -i.}$$

### I.3 — Marche aléatoire sur un carré

### Q37

#### Solution

Si $D_n = 1$ (sens trigonométrique), $e^{i\pi D_n/2} = e^{i\pi/2} = i$ et $A_{n+1} = iA_n$ : quart de tour dans le sens direct. Si $D_n = -1$, $e^{i\pi D_n/2} = e^{-i\pi/2} = -i$ et $A_{n+1} = -iA_n$ : quart de tour dans le sens inverse. Dans les deux cas :

$$\boxed{A_{n+1} = e^{i\pi D_n/2}A_n.}$$

### Q38

#### Solution

Le système $\{(A_n=1),(A_n=i),(A_n=-1),(A_n=-i)\}$ est complet. Sachant $A_n = v$, on atteint $1$ à l'étape $n+1$ si et seulement si $(v,D_n) = (-i,1)$ ou $(v,D_n) = (i,-1)$, chaque cas se réalisant avec probabilité $\frac{1}{2}$ (sens équiprobable, quel que soit $v$). Par la formule des probabilités totales :

$$P(A_{n+1}=1) = \frac{1}{2}P(A_n=-i) + \frac{1}{2}P(A_n=i) = \boxed{\frac{1}{2}P(A_n=i) + \frac{1}{2}P(A_n=-i).}$$

### Q39

#### Solution

Par le même raisonnement (arriver en $i$ depuis $1$ avec $D_n=1$, ou depuis $-1$ avec $D_n=-1$, etc.) :

$$\boxed{P(A_{n+1}=i) = \frac{1}{2}P(A_n=1) + \frac{1}{2}P(A_n=-1),}$$

$$\boxed{P(A_{n+1}=-1) = \frac{1}{2}P(A_n=i) + \frac{1}{2}P(A_n=-i),}$$

$$\boxed{P(A_{n+1}=-i) = \frac{1}{2}P(A_n=1) + \frac{1}{2}P(A_n=-1).}$$

### Q40

#### Solution

$M$ est symétrique réelle ($M_{12}=M_{21}=\frac{1}{2}$, etc.) : d'après le théorème spectral, toute matrice symétrique réelle est diagonalisable dans une base orthonormée de $\mathbb{R}^4$. Donc $\boxed{M \text{ est diagonalisable dans } \mathbb{R}.}$

### Q41

#### Solution

Les première et troisième lignes de $M$ sont égales, donc $\det M = 0$ :

$$\boxed{M \text{ n'est pas inversible.}}$$

(Autre lecture : $\ker M \neq \{0\}$, par exemple $M(1,0,-1,0)^T = 0$.)

### Q42

#### Solution

$$M\begin{pmatrix}1\\-1\\1\\-1\end{pmatrix} = \begin{pmatrix} \frac{-1-1}{2} \\ \frac{1+1}{2} \\ \frac{-1-1}{2} \\ \frac{1+1}{2} \end{pmatrix} = \begin{pmatrix}-1\\1\\-1\\1\end{pmatrix} = -\begin{pmatrix}1\\-1\\1\\-1\end{pmatrix}.$$

Le vecteur non nul $(1,-1,1,-1)^T$ est donc vecteur propre de $M$ pour la valeur propre $\boxed{-1}$.

### Q43

#### Solution

$$M\begin{pmatrix}1\\1\\1\\1\end{pmatrix} = \begin{pmatrix}1\\1\\1\\1\end{pmatrix}.$$

Donc $\boxed{(1,1,1,1)^T \text{ est vecteur propre de } M \text{, associé à la valeur propre } 1.}$

### Q44

#### Solution

Les colonnes de $M$ sont $c_1 = c_3 = (0,\frac{1}{2},0,\frac{1}{2})^T$ et $c_2 = c_4 = (\frac{1}{2},0,\frac{1}{2},0)^T$, non colinéaires. Donc

$$\operatorname{Im} M = \operatorname{Vect}(c_1,c_2), \quad \boxed{\text{une base de } \operatorname{Im} M \text{ est } \left\{(0,\tfrac{1}{2},0,\tfrac{1}{2})^T,\;(\tfrac{1}{2},0,\tfrac{1}{2},0)^T\right\}, \quad \dim\operatorname{Im} M = 2.}$$

Sous-espaces propres : $E_0 = \ker M = \{v : v_2+v_4=0,\ v_1+v_3=0\} = \operatorname{Vect}((1,0,-1,0)^T,(0,1,0,-1)^T)$ est de dimension 2 (théorème du rang : $\dim\ker M = 4-\dim\operatorname{Im}M = 2$). D'après Q43 et Q42, $1$ et $-1$ sont valeurs propres, donc $\dim E_1 \geq 1$ et $\dim E_{-1} \geq 1$. Les sous-espaces propres étant en somme directe, la somme de leurs dimensions est au plus $4$, ce qui impose $\dim E_1 = \dim E_{-1} = 1$ : $E_1 = \operatorname{Vect}((1,1,1,1)^T)$ et $E_{-1} = \operatorname{Vect}((1,-1,1,-1)^T)$. Ainsi

$$\dim E_1 + \dim E_{-1} + \dim E_0 = 1+1+2 = 4 = \dim\mathbb{R}^4,$$

ce qui prouve que $\mathbb{R}^4$ est somme directe des sous-espaces propres de $M$, i.e. que $M$ est diagonalisable dans $\mathbb{R}$.

### Q45

#### Solution

D'après Q38–Q39, avec $U_n = \big(P(A_n=1),P(A_n=i),P(A_n=-1),P(A_n=-i)\big)^T$ :

$$U_{n+1} = M U_n, \quad \text{donc } U_n = M^n U_0, \quad U_0 = (1,0,0,0)^T.$$

**Démarche** : diagonaliser $M$ dans la base de vecteurs propres déterminée en Q43–Q44 — valeurs propres $1,-1,0,0$, vecteurs propres $(1,1,1,1)^T$, $(1,-1,1,-1)^T$, $(1,0,-1,0)^T$, $(0,1,0,-1)^T$ — écrire $M = PDP^{-1}$ avec $D = \operatorname{diag}(1,-1,0,0)$, d'où $M^n = P\operatorname{diag}(1,(-1)^n,0,0)P^{-1}$ pour $n\geq 1$, puis calculer $U_n = M^nU_0$ ; chaque probabilité s'obtient en lisant une composante de $U_n$, ce qui fournit une expression de la forme $\alpha+\beta(-1)^n$. (Les calculs menés jusqu'au bout donnent, pour $n\geq 1$ : $P(A_n=\pm1) = \frac{1+(-1)^n}{4}$ et $P(A_n=\pm i) = \frac{1-(-1)^n}{4}$.)

### Partie II — Orthonormalité des lois de Rademacher

### II.1 — Un produit scalaire

### Q46

#### Solution

Si $X$ suit une loi de Rademacher, $X(\Omega) = \{-1,1\}$ est fini, donc $\boxed{X \in V_f(\Omega)}$, et

$$E(X) = (-1)\cdot\frac{1}{2} + 1\cdot\frac{1}{2} = \boxed{0}.$$

### Q47

#### Solution

$V_f(\Omega)$ est une partie de l'espace vectoriel des fonctions de $\Omega$ dans $\mathbb{R}$. La fonction nulle appartient à $V_f(\Omega)$. Si $X,Y \in V_f(\Omega)$ et $\lambda \in \mathbb{R}$ : $(X+Y)(\Omega) \subset X(\Omega)+Y(\Omega)$ est fini, et $(\lambda X)(\Omega) = \lambda X(\Omega)$ est fini ; donc $X+Y \in V_f(\Omega)$ et $\lambda X \in V_f(\Omega)$. C'en est donc un sous-espace vectoriel, et $\boxed{V_f(\Omega) \text{ est un } \mathbb{R}\text{-espace vectoriel}.}$

### Q48

#### Solution

Pour $X,Y,Z \in V_f(\Omega)$ et $\lambda \in \mathbb{R}$, $\Phi(X,Y)=E(XY)$ vérifie :

- **bilinéarité** : linéarité de l'espérance, $E((\lambda X+Y)Z) = \lambda E(XZ)+E(YZ)$ ;
- **symétrie** : $XY = YX$ ;
- **positivité** : $\Phi(X,X) = E(X^2) = \sum_{x\in X(\Omega)}x^2P(X=x) \geq 0$ ;
- **caractère défini** : si $\Phi(X,X)=0$, alors $P(X=x)=0$ pour tout $x\neq 0$, donc $X=0$ presque sûrement ; en identifiant les variables égales presque sûrement, $X=0$.

Donc $\boxed{\Phi \text{ est un produit scalaire sur } V_f(\Omega).}$

### II.2 — Orthonormalité et projection

### Q49

#### Solution

Pour $i\neq j$, par indépendance de $X_i$ et $X_j$ puis Q46 : $\Phi(X_i,X_j) = E(X_iX_j) = E(X_i)E(X_j) = 0\cdot 0 = 0$. De plus $X_i^2 = 1$ (car $X_i$ vaut $\pm 1$), donc $\Phi(X_i,X_i) = E(X_i^2) = E(1) = 1$. Ainsi

$$\boxed{(X_1,\dots,X_n) \text{ est une famille orthonormale de } (V_f(\Omega),\Phi).}$$

### Q50

#### Solution

Une famille orthonormale est libre (Q49), et elle engendre $F$ par définition : c'est une base de $F$, donc

$$\boxed{\dim F = n.}$$

### Q51

#### Solution

Soit $X \in V_f(\Omega)$ indépendante de chaque $X_i$. Pour tout $i$, par indépendance puis Q46 : $\Phi(X,X_i) = E(XX_i) = E(X)E(X_i) = E(X)\cdot 0 = 0$. Donc $X$ est orthogonale à chaque $X_i$, et par bilinéarité à tout élément de $F = \operatorname{Vect}(X_1,\dots,X_n)$ :

$$\boxed{X \in F^\perp.}$$

### Q52

#### Solution

**Loi de $X$.** Pour tout $i$, posons $B_i = \frac{X_i+1}{2}$. Cette variable vaut $1$ si $X_i = 1$ et $0$ si $X_i = -1$ : elle suit la loi de Bernoulli de paramètre $\frac{1}{2}$. Les $B_i$ sont mutuellement indépendantes, car les $X_i$ le sont. Leur somme $X$ compte les indices $i$ tels que $X_i = 1$ et suit donc la loi binomiale $\mathcal{B}(n,\frac{1}{2})$. Ainsi $X(\Omega) = \{0,\dots,n\}$ et

$$\boxed{P(X = j) = \binom{n}{j}\frac{1}{2^n}, \quad j\in\{0,\dots,n\}.}$$

**Distance à $F$.** Notons $C$ la variable aléatoire constante égale à $1$, qui appartient à $V_f(\Omega)$, et $Y = \frac{1}{2}\sum_{i=1}^n X_i$, qui appartient à $F$. Alors

$$X = \sum_{i=1}^n \frac{X_i}{2} + \frac{n}{2} = Y + \frac{n}{2}\,C.$$

Pour tout $i$, $\Phi(C,X_i) = E(X_i) = 0$ d'après Q46 (c'est aussi Q51, une variable constante étant indépendante de chaque $X_i$). Par bilinéarité, $C \in F^\perp$. Comme $Y \in F$ et $X - Y = \frac{n}{2}C \in F^\perp$, $Y$ est le projeté orthogonal de $X$ sur $F$. Enfin $\lVert C\rVert^2 = E(C^2) = 1$, donc

$$\boxed{d(X,F) = \lVert X-Y\rVert = \frac{n}{2}\,\lVert C\rVert = \frac{n}{2}.}$$

## Bilan

- **Problème 1** : $g(x)=x^x$ a pour dérivée $(1+\ln x)x^x$, pour minimum $e^{-1/e}$ en $e^{-1}$, pour limites $1$ en $0^+$ et $+\infty$ en $+\infty$ ; tangente en 1 : $y=x$, courbe au-dessus (Q4–Q5) ; graphiquement $e^{-1}<\int_0^1 x^x\,\mathrm{d}x<1$, et exactement $\int_0^1 x^x\,\mathrm{d}x = \sum_{n\geq 0}\frac{(-1)^n}{(n+1)^{n+1}}$ (à $1/27$ près, $S_1=3/4$) ; $f(x,y)=x^y-x$ a pour unique point critique $(1,1)$ (valeur 0), qui est un point col : $f(1+h,1+h)\sim h^2$ (Q4) et $f(1+h,1-h)\sim -h^2$ (Q17) ; plan tangent $z=0$, traversé par la surface.
- **Problème 2** : $I_n = \int_0^{+\infty}\frac{\sin((2n+1)x)}{\sin x}e^{-x}\,\mathrm{d}x$ converge (domination par $(2n+1)e^{-x}$), se réécrit à l'aide des coefficients de Fourier de $f(t)=e^{-t/2}$ : $I_n = \frac{\pi}{1-e^{-\pi}}\left(\frac{a_0(f)}{2}+\sum_{k=1}^n a_k(f)\right)$, et $\lim I_n = \frac{\pi}{2}\frac{1+e^{-\pi}}{1-e^{-\pi}}$ par le théorème de Dirichlet en 0.
- **Problème 3** : $A_{n+1}=e^{i\pi D_n/2}A_n$ ; la matrice de transition $M$ (symétrique, non inversible) a pour spectre $\{1,-1,0,0\}$, avec $M(1,1,1,1)^T=(1,1,1,1)^T$ et $M(1,-1,1,-1)^T=-(1,-1,1,-1)^T$ ; $U_n=M^nU_0$ donne $P(A_n=\pm1)=\frac{1+(-1)^n}{4}$ et $P(A_n=\pm i)=\frac{1-(-1)^n}{4}$ pour $n\geq 1$ ; $\Phi(X,Y)=E(XY)$ est un produit scalaire sur $V_f(\Omega)$, une famille de lois de Rademacher indépendantes est orthonormale, et $X=\sum_{i=1}^n\frac{X_i+1}{2}$ suit la loi binomiale $\mathcal{B}(n,\frac{1}{2})$ ; son projeté orthogonal sur $F$ est $\frac{1}{2}\sum X_i$, d'où $d(X,F)=\frac{n}{2}$.

Méthodes à retenir : croissance comparée ($x\ln x\to 0$, $x^n(\ln x)^k\to 0$ pour $n\geq 1$), IPP à répétition puis récurrence (Q9–Q10), majoration du reste pour intégrer terme à terme (Q12) et choisir le rang de troncature (Q14), développements limités dans deux directions pour étudier le point critique (Q17–Q19), identité géométrique finie $\sum_{k=-n}^n e^{2ikx}=\frac{\sin((2n+1)x)}{\sin x}$ (Q23), découpage en paquets de longueur $\pi$ puis changement de variables (Q25, Q27), théorème spectral (Q40) et dimensions des sous-espaces propres (Q44), indépendance et factorisation $E(XY)=E(X)E(Y)$ (Q49, Q51), décomposition sur $F$ et $F^\perp$ pour calculer une distance (Q52).

# X TA — Deuxième épreuve de mathématiques 1988 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7067d0d6d1f82f34fd111b2c7e2c0461b1b6a251#diff-aef331bb3d32a6400ee7701924487bc4069a1164898fabbe00c58c9867fb7b3f) |

## Présentation du sujet

Cette épreuve de quatre heures utilise les séries de Fourier de deux prolongements périodiques pour sommer des séries numériques. Ces sommes permettent de calculer deux intégrales hyperboliques à l'aide de développements géométriques. La dernière partie donne deux autres intégrales par dérivation par rapport à un paramètre.

## Partie I

On fixe un réel $x$ strictement positif et non entier.

### Q1

#### Solution

**I.1 a)** Pour $t\in\mathbb R$, soit $s$ son représentant modulo $2\pi$. On le choisit dans $]-\pi,\pi]$ et on pose $u(t)=\cos(xs)$.

L'égalité des valeurs de $\cos(xt)$ aux deux bornes assure le prolongement sur $[-\pi,\pi]$. La parité du cosinus donne celle de $u$, y compris sur la classe de $\pi$, qui est invariante par changement de signe.

Pour $v$, l'imparité donne $v(-\pi)=-v(\pi)$ et la périodicité donne $v(-\pi)=v(\pi)$. On est donc conduit à poser

$$
\boxed{v((2k+1)\pi)=0}
$$

pour tout $k\in\mathbb Z$. Sur les autres classes on pose $v(t)=\sin(xs)$. Ce choix définit un prolongement impair et $2\pi$-périodique. **Les deux prolongements sont uniques**, puisque toutes leurs valeurs sont imposées sur un intervalle représentant les classes modulo $2\pi$.

### Q2

#### Solution

**I.1 b)** Fixons $x=2/3$. La courbe de $u$ est croissante sur $[-\pi,0]$ et décroissante sur $[0,\pi]$.

Aux deux bornes, $u$ vaut $-1/2$. Son maximum vaut $1$ en zéro.

Ses zéros sont $-3\pi/4$ et $3\pi/4$. Le raccord en chaque multiple impair de $\pi$ est anguleux.

La branche de $v$ part de la limite $-\sqrt3/2$ au bord gauche. Elle descend au minimum $-1$ en $-3\pi/4$. Il monte ensuite jusqu'au maximum $1$ en $3\pi/4$ en passant par l'origine.

Il redescend vers $\sqrt3/2$ au bord droit. En $\pm\pi$, la valeur de $v$ est zéro.

Croquis sur une période. Les cercles vides indiquent les extrémités exclues de l'arc.

```text
u
 1                ···●···
                ···  │  ····
              ··     │     ··
1/2         ···      │      ···
           ··        │        ··
          ··         │         ··
 0   ───·●·──────────┼───────────●·───
       ··            │            ··
      ··             │             ··
-1/2 ●·              │               ●
     −π    −3π/4     0      3π/4    π

v
 1                   │        ···●···
                     │      ···     ·○
                     │    ··
1/2                  │   ··
                     │ ··
                     │··
 0   ●───────────────●·──────────────●
                   ··│
                  ·· │
-1/2            ···  │
               ··    │
     ○·     ····     │
-1    ···●···        │
     −π    −3π/4     0      3π/4    π
```

**Les deux tracés se répètent par translations horizontales de $2k\pi$.**

### Q3

#### Solution

**I.1 c)** On transforme le produit des cosinus en demi-somme des cosinus de fréquences $x-n$ et $x+n$. Le produit des sinus donne la demi-différence des mêmes cosinus. Comme $x\pm n\ne 0$ et $\sin((x\pm n)\pi)=(-1)^n\sin(\pi x)$, il vient

$$
A_n=\frac{(-1)^n\sin(\pi x)}{\pi}\left(\frac1{x-n}+\frac1{x+n}\right).
$$

$$
B_n=\frac{(-1)^n\sin(\pi x)}{\pi}\left(\frac1{x-n}-\frac1{x+n}\right).
$$

Pour tout $n\in\mathbb N$, on a donc

$$
\boxed{A_n=\frac{2(-1)^n x\sin(\pi x)}{\pi(x^2-n^2)}}.
$$

$$
\boxed{B_n=\frac{2(-1)^n n\sin(\pi x)}{\pi(x^2-n^2)}}.
$$

### Q4

#### Solution

**I.1 d)** Par parité, la série de $u$ a pour coefficients de cosinus les $A_n$ et ses coefficients de sinus sont nuls. La série de $v$ a pour coefficients de sinus les $B_n$ et ses coefficients de cosinus sont nuls.

Pour justifier la convergence, soit $w$ l'une des deux fonctions, de classe $\mathcal C^1$ par morceaux (Q2). Posons $m_t=(w(t+)+w(t-))/2$ et notons $S_Nw$ la somme de Fourier jusqu'à l'ordre $N$. La somme finie des exponentielles donne le noyau

$$
D_N(s)=1+2\sum_{n=1}^N\cos(ns).
$$

Pour $0<s\le\pi$, il s'écrit

$$
D_N(s)=\frac{\sin((N+1/2)s)}{\sin(s/2)}.
$$

En intégrant les termes de la somme finie et en utilisant la périodicité, on obtient

$$
S_Nw(t)=\frac1{2\pi}\int_{-\pi}^{\pi}w(t-s)D_N(s)\,ds.
$$

Le noyau est pair et son intégrale sur $[-\pi,\pi]$ vaut $2\pi$. Par conséquent,

$$
S_Nw(t)-m_t=\frac1{2\pi}\int_0^\pi
\frac{w(t+s)+w(t-s)-2m_t}{\sin(s/2)}\sin((N+1/2)s)\,ds.
$$

Le quotient est borné au voisinage de zéro, puisque son numérateur est $O(s)$ pour les branches trigonométriques latérales. Sur $[\varepsilon,\pi]$, ce quotient est de classe $\mathcal C^1$ par morceaux. L'intégration par parties sur chacun de ces morceaux donne une intégrale qui tend vers zéro.

La contribution de $[0,\varepsilon]$ est de module au plus $C_t\varepsilon$, indépendamment de $N$. En laissant $\varepsilon$ tendre vers zéro, on obtient $S_Nw(t)\to m_t$.

Pour $u$, la continuité donne $m_t=u(t)$. Pour $v$, la même conclusion vaut aux points de continuité et, en $(2k+1)\pi$, les limites sont opposées et la valeur est zéro. On déduit de Q3, pour tout $t\in\mathbb R$,

$$
\boxed{u(t)=\frac{\sin(\pi x)}{\pi x}+
\frac{2\sin(\pi x)}{\pi}\sum_{n=1}^{\infty}\frac{(-1)^n x}{x^2-n^2}\cos(nt)}.
$$

$$
\boxed{v(t)=\frac{2\sin(\pi x)}{\pi}\sum_{n=1}^{\infty}\frac{(-1)^n n}{x^2-n^2}\sin(nt)}.
$$

### Q5

#### Solution

**I.2 a)** En prenant $t=0$ dans la série de $u$, on obtient $u(0)=1$.

En prenant $t=\pi$, on utilise $u(\pi)=\cos(\pi x)$ et $\cos(n\pi)=(-1)^n$. Comme $\sin(\pi x)\ne0$, on trouve respectivement

$$
\boxed{\frac1{\sin(\pi x)}=\frac1{\pi x}+
\frac2\pi\sum_{n=1}^\infty\frac{(-1)^n x}{x^2-n^2}}.
$$

$$
\boxed{\cot(\pi x)=\frac1{\pi x}+
\frac2\pi\sum_{n=1}^\infty\frac{x}{x^2-n^2}}.
$$

### Q6

#### Solution

**I.2 b)** Considérons la série de terme $x/(x^2-n^2)$ pour $n\ge1$. On note $O$ la somme de ses termes d'indice impair et $P$ celle de ses termes d'indice pair. La convergence absolue permet de séparer les deux familles. Les identités de Q5 donnent

$$
P+O=\frac{\pi}{2}\cot(\pi x)-\frac{1}{2x}.
$$

$$
P-O=\frac{\pi}{2\sin(\pi x)}-\frac{1}{2x}.
$$

En soustrayant puis en additionnant les deux égalités et en utilisant les formules d'angle moitié, on obtient

$$
\boxed{\sum_{n=0}^\infty\frac{x}{x^2-(2n+1)^2}=-\frac{\pi}{4}\tan\!\left(\frac{\pi x}{2}\right)}.
$$

$$
\boxed{\sum_{n=1}^\infty\frac{x}{x^2-4n^2}=\frac{\pi}{4}\cot\!\left(\frac{\pi x}{2}\right)-\frac{1}{2x}}.
$$

### Q7

#### Solution

**I.3** On évalue la série de $v$ en $t=\pi/2$. Les termes d'indice pair s'annulent, et pour les indices impairs $\sin((2n+1)\pi/2)=(-1)^n$. En appliquant cette sélection aux sommes partielles, Q4 donne

$$
\sin\!\left(\frac{\pi x}{2}\right)=\frac{2\sin(\pi x)}{\pi}
\sum_{n=0}^\infty\frac{(-1)^{n+1}(2n+1)}{x^2-(2n+1)^2}.
$$

La formule du sinus de l'angle double et l'hypothèse $x\notin\mathbb Z$ donnent

$$
\boxed{\sum_{n=0}^\infty\frac{(-1)^{n+1}(2n+1)}{x^2-(2n+1)^2}
=\frac{\pi}{4\cos(\pi x/2)}}.
$$

## Partie II

On fixe $x\in]-1,1[$. On note $F(x)$ et $G(x)$ les intégrales des fonctions introduites respectivement en Q8 et Q15. Dans les deux cas, le domaine d'intégration est $[0,+\infty[$.

### Q8

#### Solution

**II.1 a)** La fonction $f(t)=\cosh(xt)/\cosh t$ est continue sur $[0,+\infty[$. Comme $\cosh(xt)\le e^{|x|t}$ et $\cosh t\ge e^t/2$ pour $t\ge0$, on obtient

$$
|f(t)|\le 2e^{-(1-|x|)t}.
$$

L'exponentielle est intégrable, puisque $1-|x|>0$. **L'intégrale qui définit $F(x)$ converge.**

### Q9

#### Solution

**II.1 b)** Dans $F(0)$, on pose $u=\sinh t$, de sorte que $du=\cosh t\,dt$. Comme $\cosh^2t=1+u^2$, on en déduit

$$
F(0)=\int_0^\infty\frac{du}{1+u^2}.
$$

Dans $F(1/2)$, on pose $u=\sinh(t/2)$. Alors $2\,du=\cosh(t/2)\,dt$ et $\cosh t=1+2u^2$, d'où

$$
F(1/2)=2\int_0^\infty\frac{du}{1+2u^2}.
$$

La primitive $\arctan$, avec une remise à l'échelle pour la seconde intégrale, donne

$$
\boxed{F(0)=\frac{\pi}{2}}.
$$

$$
\boxed{F(1/2)=\frac{\pi}{\sqrt2}}.
$$

### Q10

#### Solution

**II.2 a)** Avec $f_n(t)=2(-1)^n\cosh(xt)e^{-(2n+1)t}$, le développement du cosinus hyperbolique fait apparaître deux exponentielles de taux $2n+1-x$ et $2n+1+x$. Les taux sont strictement positifs. L'intégrale de $f_n$ converge donc absolument et vaut

$$
J_n(x)=(-1)^n\left(\frac1{2n+1-x}+\frac1{2n+1+x}\right).
$$

Ainsi,

$$
\boxed{J_n(x)=\frac{2(-1)^{n+1}(2n+1)}{x^2-(2n+1)^2}}.
$$

### Q11

#### Solution

**II.2 b)** La somme $S_p=\sum_{n=0}^p f_n$ est obtenue par la formule de la somme géométrique finie de raison $-e^{-2t}$. Le facteur $2\cosh(xt)e^{-t}/(1+e^{-2t})$ vaut $f(t)$. On trouve, pour tout $t\ge0$,

$$
\boxed{S_p(t)=f(t)\bigl(1-(-e^{-2t})^{p+1}\bigr)}.
$$

$$
\boxed{R_p(t)=f(t)(-e^{-2t})^{p+1}}.
$$

### Q12

#### Solution

**II.2 c)** La fonction $\cosh$ est paire et croissante sur $[0,+\infty[$. Comme $|x|t\le t$, on a $0<f(t)\le1$. Il s'ensuit que

$$
|R_p(t)|\le e^{-2(p+1)t}.
$$

En intégrant la majoration,

$$
\int_0^\infty |R_p(t)|\,dt\le\frac1{2(p+1)}.
$$

Par conséquent, **l'intégrale de $R_p$ tend vers zéro quand $p$ tend vers l'infini**.

### Q13

#### Solution

**II.3 a)** En intégrant l'identité finie $f=S_p+R_p$, on obtient

$$
F(x)-\sum_{n=0}^p J_n(x)=\int_0^\infty R_p(t)\,dt.
$$

Q12 permet de passer à la limite, d'où

$$
\boxed{F(x)=\sum_{n=0}^\infty J_n(x)}.
$$

### Q14

#### Solution

**II.3 b)** Pour $0<x<1$, la formule de Q10 et la somme calculée en I.3 donnent

$$
F(x)=2\,\frac{\pi}{4\cos(\pi x/2)}.
$$

L'intégrale $F$ est paire. La valeur $F(0)$, obtenue en Q9, coïncide avec la formule en zéro. Ainsi, sur $]-1,1[$,

$$
\boxed{F(x)=\frac{\pi}{2\cos(\pi x/2)}}.
$$

En $x=1/2$, on retrouve bien $\pi/\sqrt2$.

### Q15

#### Solution

**II.4 a)** Pour $t>0$, on pose $g(t)=\sinh(xt)/\sinh t$, et l'énoncé fixe $g(0)=x$. Au voisinage de zéro, $\sinh(xt)=xt+o(t)$ et $\sinh t=t+o(t)$. Le quotient tend donc vers $x$, ce qui établit la continuité en zéro.

Pour $t\ge1$, le dénominateur est minoré par $(1-e^{-2})e^t/2$, tandis que $|\sinh(xt)|\le e^{|x|t}$. Ainsi,

$$
|g(t)|\le \frac{2}{1-e^{-2}}e^{-(1-|x|)t}.
$$

**La fonction $g$ est continue sur $[0,+\infty[$ et l'intégrale $G(x)$ converge absolument.**

### Q16

#### Solution

**II.4 b)** Le numérateur de $g$ est nul lorsque $x=0$, donc

$$
\boxed{G(0)=0}.
$$

Lorsque $x=1/2$, l'identité $\sinh t=2\sinh(t/2)\cosh(t/2)$ et le changement de variable $u=t/2$ donnent

$$
G(1/2)=\int_0^\infty\frac{du}{\cosh u}.
$$

D'après Q9,

$$
\boxed{G(1/2)=\frac{\pi}{2}}.
$$

### Q17

#### Solution

**II.5** Pour $n\ge0$, posons $g_n(t)=2\sinh(xt)e^{-(2n+1)t}$. Pour $t>0$, la somme géométrique finie de raison $e^{-2t}$ donne

$$
g(t)-\sum_{n=0}^p g_n(t)=g(t)e^{-2(p+1)t}.
$$

L'identité vaut aussi en $t=0$, puisque chaque $g_n(0)$ est nul. Par croissance et imparité de $\sinh$, on a $|g(t)|\le1$. L'intégrale du reste est donc de module au plus $1/(2p+2)$. Comme $2n+1\pm x>0$, l'intégration des deux exponentielles donne

$$
\int_0^\infty g_n(t)\,dt=\frac1{2n+1-x}-\frac1{2n+1+x}.
$$

En intégrant la somme finie puis en passant à la limite, on obtient

$$
G(x)=-2\sum_{n=0}^\infty\frac{x}{x^2-(2n+1)^2}.
$$

Pour $0<x<1$, la première somme de I.2 b) permet de conclure. L'imparité de $G$ et la valeur en zéro étendent le résultat à $]-1,1[$,

$$
\boxed{G(x)=\frac{\pi}{2}\tan\!\left(\frac{\pi x}{2}\right)}.
$$

En $x=1/2$, on retrouve $\pi/2$.

## Partie III

Pour $x\in]-1,1[$, on étudie les intégrales

$$
A(x)=\int_0^\infty\frac{t\sinh(xt)}{\cosh t}\,dt.
$$

$$
B(x)=\int_0^\infty\frac{t\cosh(xt)}{\sinh t}\,dt.
$$

### Q18

#### Solution

**III.1** En zéro, les deux intégrandes tendent respectivement vers $0$ et $1$ : pour $A$, $t\sinh(xt)/\cosh t\sim xt^2$ ; pour $B$, $t\cosh(xt)/\sinh t\to1$, car $\sinh t/t\to1$ et $\cosh(xt)\to1$.

Pour $t\ge1$, les estimations de Q8 et Q15 sur les fonctions hyperboliques majorent leurs modules par $C t e^{-(1-|x|)t}$, où $C=2/(1-e^{-2})$ convient pour les deux. Cette fonction est intégrable puisque $|x|<1$. **Les deux intégrales convergent absolument.**

### Q19

#### Solution

**III.2** Pour $n\ge1$, considérons les intégrales tronquées

$$
F_n(x)=\int_0^n\frac{\cosh(xt)}{\cosh t}\,dt.
$$

$$
G_n(x)=\int_{1/n}^n\frac{\sinh(xt)}{\sinh t}\,dt.
$$

Sur chaque segment tronqué, les dérivées secondes en $x$ des intégrandes sont bornées uniformément en $t$ au voisinage d'un paramètre fixé. La formule de Taylor donne donc un reste $O(h^2)$ uniforme en $t$ pour un accroissement $h$ du paramètre.

En intégrant le développement puis en faisant tendre $h$ vers zéro, on obtient

$$
F_n'(x)=\int_0^n\frac{t\sinh(xt)}{\cosh t}\,dt.
$$

$$
G_n'(x)=\int_{1/n}^n\frac{t\cosh(xt)}{\sinh t}\,dt.
$$

Fixons $0<r<1$ et $|x|\le r$. Les estimations de Q18 majorent les deux intégrandes en module par $Ct e^{-(1-r)t}$ pour $t\ge1$.

Pour $0<t\le1$, on a $t/\sinh t\le1$ et $\cosh(xt)\le\cosh r$. Il vient

$$
|A(x)-F_n'(x)|\le C\int_n^\infty t e^{-(1-r)t}\,dt.
$$

$$
|B(x)-G_n'(x)|\le \frac{\cosh r}{n}+C\int_n^\infty t e^{-(1-r)t}\,dt.
$$

Les dérivées convergent donc uniformément sur $[-r,r]$, et les limites $A$ et $B$ y sont continues.

Par convergence des intégrales, $F_n(x)\to F(x)$. Pour $G_n$, les morceaux omis vérifient $\left|\int_0^{1/n}\frac{\sinh(xt)}{\sinh t}\,dt\right|\le\frac1n$ (car $|g|\le1$ par Q17) et $\int_n^\infty$ tend vers zéro : $G_n(x)\to G(x)$. Le passage à la limite dans les identités de calcul intégral pour $F_n(x)-F_n(0)$ et $G_n(x)-G_n(0)$ donne

$$
F(x)-F(0)=\int_0^x A(s)\,ds.
$$

$$
G(x)-G(0)=\int_0^x B(s)\,ds.
$$

Le nombre $r$ peut être choisi aussi proche de $1$ qu'on veut. Les relations précédentes montrent que **$F$ et $G$ sont de classe $\mathcal C^1$ sur l'intervalle ouvert entier**, avec

$$
\boxed{F'=A}.
$$

$$
\boxed{G'=B}.
$$

### Q20

#### Solution

**III.3** La dérivation des expressions de Q14 et Q17 donne, pour tout $x\in]-1,1[$,

$$
\boxed{A(x)=\frac{\pi^2}{4}\frac{\sin(\pi x/2)}{\cos^2(\pi x/2)}}.
$$

$$
\boxed{B(x)=\frac{\pi^2}{4\cos^2(\pi x/2)}}.
$$

## Bilan

Les évaluations ponctuelles des séries de Fourier donnent les sommes de fractions rationnelles en $x$ nécessaires au calcul de $F$ et $G$. La majoration intégrable des restes géométriques justifie ces calculs. Les bornes uniformes sur les segments en $x$ donnent ensuite les intégrales $A$ et $B$ par dérivation.

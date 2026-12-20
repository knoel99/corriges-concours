# X TA — Première épreuve de mathématiques 1987 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/95ab0cae2da518b429592840528cfd3729a5d260#diff-b9cc2f2f926150e54651704124ceea4dff8d07119b7a17aa915a2efc99910668) |

## Présentation du sujet

Cette épreuve de quatre heures étudie la fonction thêta définie par une somme de gaussiennes. La première partie établit sa régularité, son équation fonctionnelle et ses asymptotes. La seconde démontre une formule sommatoire pour les fonctions régulières, l'étend au cas d'un raccord en zéro et l'applique au calcul de deux séries de cosinus.

## Partie I — Étude d'une fonction définie par une série

### Q1

**I.1 a) — Régularité et variations**

#### Solution

La série à étudier est

$$
\Theta(t)=\sum_{n\in\mathbb Z}e^{-\pi n^2t}.
$$

Pour $t>0$ et $n\in\mathbb Z$, on a $n^2\ge |n|$, d'où la majoration

$$
|e^{-\pi n^2t}|\le e^{-\pi |n|t}.
$$

Les deux queues de la série majorante sont géométriques de raison $e^{-\pi t}<1$. **La série définissant $\Theta(t)$ converge absolument pour tout $t>0$.**

### Q2

**I.1 b)**

#### Solution

Fixons $\alpha>0$. Sur $[\alpha,+\infty[$, chaque terme $t\mapsto e^{-\pi n^2t}$ est continu et majoré en valeur absolue par $e^{-\pi n^2\alpha}$. La série de ces majorants converge par Q1. La série converge donc normalement sur $[\alpha,+\infty[$. **Sa somme est continue sur $]0,+\infty[$.**

### Q3

**I.1 c)**

#### Solution

Pour tout entier $m\ge 0$, la dérivée d'ordre $m$ du terme général est $(-\pi n^2)^m e^{-\pi n^2t}$. Le facteur est pris égal à $1$ pour $m=0$.

Pour $t\ge\alpha>0$, cette dérivée est majorée en module par $C_{m,\alpha}e^{-\pi\alpha n^2/2}$. La constante $C_{m,\alpha}$ est la borne de $y\mapsto (\pi y)^m e^{-\pi\alpha y/2}$ sur $[0,+\infty[$.

La série majorante converge par Q1. On dérive donc terme à terme à tout ordre sur $]0,+\infty[$.

$$
\boxed{\Theta^{(m)}(t)=\sum_{n\in\mathbb Z}(-\pi n^2)^m e^{-\pi n^2t}}
$$

### Q4

**I.1 d)**

#### Solution

En groupant les indices opposés, on obtient

$$
\Theta'(t)=-2\pi\sum_{n=1}^{\infty}n^2 e^{-\pi n^2t}.
$$

$$
\Theta''(t)=2\pi^2\sum_{n=1}^{\infty}n^4 e^{-\pi n^2t}.
$$

Chaque somme est strictement positive. **$\Theta$ est strictement décroissante et strictement convexe sur $]0,+\infty[$.**

### Q5

**I.2 a) — Étude asymptotique au voisinage de $+\infty$**

#### Solution

Pour $k\ge 1$, le reste $R_k(t)=\sum_{n=k}^{\infty} e^{-\pi n^2t}$ est positif. Pour $j\ge 0$, on a $(k+j)^2\ge k^2+2kj$. En posant $n=k+j$ dans $R_k(t)$ et en sommant la majoration géométrique, on obtient

$$
\boxed{R_k(t)\le \frac{e^{-\pi k^2t}}{1-e^{-2\pi kt}}}.
$$

### Q6

**I.2 b)**

#### Solution

Le terme d'indice nul et les deux queues symétriques donnent

$$
\Theta(t)=1+2R_1(t).
$$

La majoration de Q5 avec $k=1$ tend vers zéro quand $t\to+\infty$. Ainsi

$$
\boxed{\lim_{t\to+\infty}\Theta(t)=1}.
$$

### Q7

**I.2 c)**

#### Solution

En isolant l'indice nul et les indices $\pm1$, on trouve

$$
\Theta(t)-(1+2e^{-\pi t})=2R_2(t).
$$

Pour $t\ge 1$, Q5 donne

$$
2R_2(t)\le \frac{2e^{-4\pi t}}{1-e^{-4\pi t}}.
$$

Le membre de droite est décroissant en $t$ et vaut moins de $7{,}0\times10^{-6}$ en $t=1$. La différence est positive par positivité de $R_2$, et

$$
\boxed{\Theta(t)-(1+2e^{-\pi t})\le 10^{-5}}.
$$

### Q8

**I.3 a) — Calcul d'une intégrale auxiliaire**

#### Solution

Fixons $t>0$ et posons $f(x)=e^{-\pi t x^2}$. On étudie l'intégrale (1).

$$
\widehat f(u)=\int_{\mathbb R}f(x)e^{-2i\pi ux}\,dx.
$$

Le module de $f(x)e^{-2i\pi ux}$ vaut $f(x)$. Avec $y=\sqrt{\pi t}\,x$, l'intégrale admise dans l'énoncé donne

$$
\int_{\mathbb R} f(x)\,dx=\frac{1}{\sqrt{\pi t}}\int_{\mathbb R}e^{-y^2}\,dy.
$$

Cette intégrale est finie, donc $\widehat f(u)$ converge absolument pour tout $u\in\mathbb R$. En particulier,

$$
\boxed{\widehat f(0)=\frac{1}{\sqrt t}}.
$$

### Q9

**I.3 b)**

#### Solution

On tronque l'intégrale en posant $\varphi_p(u)=\int_{-p}^p f(x)e^{-2i\pi ux}\,dx$. La dérivation sur le segment donne

$$
\varphi_p'(u)=-2i\pi\int_{-p}^{p} x f(x)e^{-2i\pi ux}\,dx.
$$

Les queues de $\varphi_p$ sont majorées par l'intégrale de $f$ sur $\{|x|>p\}$, indépendamment de la fréquence. Celles de $\varphi_p'$ sont majorées par l'intégrale de $2\pi |x|f(x)$ sur le même ensemble. Cette dernière fonction est intégrable, puisque $\int_0^\infty x e^{-\pi t x^2}\,dx=1/(2\pi t)$.

Les deux suites convergent donc uniformément. Le théorème de dérivation des suites de fonctions donne $\widehat f\in C^1(\mathbb R)$ et

$$
\boxed{(\widehat f)'(u)=-2i\pi\int_{\mathbb R} x f(x)e^{-2i\pi ux}\,dx}.
$$

### Q10

**I.3 c)**

#### Solution

Puisque $f'(x)=-2\pi t x f(x)$, Q9 entraîne

$$
(\widehat f)'(u)=\frac{i}{t}\int_{\mathbb R} f'(x)e^{-2i\pi ux}\,dx.
$$

L'intégration par parties sur un intervalle borné, suivie du passage aux bornes infinies, donne

$$
\int_{\mathbb R} f'(x)e^{-2i\pi ux}\,dx=2i\pi u\,\widehat f(u).
$$

Le terme de bord tend vers zéro car $f(x)$ tend vers zéro aux deux infinis. Il vient

$$
\boxed{(\widehat f)'(u)=-\frac{2\pi u}{t}\widehat f(u)}.
$$

### Q11

**I.3 d)**

#### Solution

D'après Q10, la dérivée de $u\mapsto e^{\pi u^2/t}\widehat f(u)$ est nulle. La constante est sa valeur en zéro, donnée par Q8. Ainsi

$$
\boxed{\widehat f(u)=\frac{1}{\sqrt t}\,e^{-\pi u^2/t}}.
$$

### Q12

**I.4 a) — Équation fonctionnelle**

#### Solution

Pour étudier la somme (2), on considère la série

$$
F(x)=\sum_{p\in\mathbb Z} f(x+p).
$$

Soit $M>0$. Pour $|x|\le M$ et $|p|\ge 2M$, on a $|x+p|\ge |p|/2$. Par suite,

$$
|f(x+p)|\le e^{-\pi t p^2/4}.
$$

Cela assure la convergence normale sur tout segment, donc la convergence absolue en chaque point et la continuité de $F$. L'absolue convergence autorise le changement d'indice $q=p+1$ dans $F(x+1)$, ce qui donne **$F(x+1)=F(x)$**.

### Q13

**I.4 b)**

#### Solution

Les deux premières dérivées de $f$ sont de la forme $P(x)e^{-\pi t x^2}$ avec $P$ polynomial. Leur module est donc majoré par une constante fois $e^{-\pi t x^2/2}$. L'estimation de Q12 s'applique aux séries des dérivées, d'où $F\in C^2(\mathbb R)$.

Pour $n\in\mathbb Z$, posons $c_n=\int_0^1F(s)e^{-2i\pi ns}\,ds$. Pour $n\ne0$, deux intégrations par parties, avec annulation des termes de bord par périodicité de $F$ et $F'$, donnent

$$
|c_n|\le\frac{1}{4\pi^2n^2}\int_0^1|F''(s)|\,ds.
$$

On justifie la représentation par une série avec le raisonnement suivant, valable pour toute fonction continue $1$-périodique dont les coefficients $c_n$ sont absolument sommables. Pour $0<r<1$, on somme les deux séries géométriques du noyau

$$
K_r(y)=\sum_{n\in\mathbb Z}r^{|n|}e^{2i\pi ny}.
$$

$$
K_r(y)=\frac{1-r^2}{1-2r\cos(2\pi y)+r^2}.
$$

Le noyau est positif et son intégrale sur $[-1/2,1/2]$ vaut $1$, par intégration terme à terme. Sur $\delta\le |y|\le 1/2$ pour $0<\delta<1/2$, il tend uniformément vers zéro quand $r\to 1^-$.

On soustrait $F(x)$ sous l'intégrale grâce à la masse $1$ du noyau. Sur $|y|<\delta$, la contribution est au plus $\sup_{|y|<\delta}|F(x-y)-F(x)|$.

Sur $|y|\ge\delta$, la contribution tend vers zéro pour $\delta$ fixé. En choisissant $\delta$ petit par continuité de $F$ en $x$, on obtient la limite $F(x)$.

L'intégration terme à terme et la périodicité donnent

$$
\int_{-1/2}^{1/2}F(x-y)K_r(y)\,dy =\sum_{n\in\mathbb Z}r^{|n|}c_ne^{2i\pi nx}.
$$

Dans la somme de droite on passe à la limite grâce à $\sum_{n\in\mathbb Z}|c_n|<\infty$. **La série de Fourier de $F$ représente donc $F$ et converge normalement.**

### Q14

**I.4 c)**

#### Solution

Par convergence normale sur $[0,1]$, on intègre la série définissant $F$ terme à terme. Pour le terme d'indice $p$, le changement $s=x+p$ laisse le facteur exponentiel inchangé puisque $e^{2i\pi np}=1$. Ainsi

$$
c_n=\sum_{p\in\mathbb Z}\int_p^{p+1}f(s)e^{-2i\pi ns}\,ds.
$$

Les intervalles recouvrent $\mathbb R$ avec seuls des recouvrements aux extrémités, et l'intégrande est absolument intégrable. On obtient $c_n=\widehat f(n)$, d'où, par Q11,

$$
\boxed{c_n=\frac{1}{\sqrt t}\,e^{-\pi n^2/t}}.
$$

### Q15

**I.4 d)**

#### Solution

La définition de $F$ donne $F(0)=\Theta(t)$. En $x=0$, son développement de Fourier et Q14 donnent

$$
F(0)=\frac{1}{\sqrt t}\sum_{n\in\mathbb Z}e^{-\pi n^2/t}.
$$

On obtient donc, pour $t>0$,

$$
\boxed{\Theta(t)=\frac{1}{\sqrt t}\Theta\!\left(\frac1t\right)}.
$$

### Q16

**I.5 a) — Application à l'étude de la fonction thêta**

#### Solution

Par Q15 et Q6, la différence $\Theta(t)-t^{-1/2}$ vaut $2t^{-1/2}R_1(1/t)$. Elle est positive. D'après Q5,

$$
\Theta(t)-\frac1{\sqrt t}\le\frac{2e^{-\pi/t}}{\sqrt t(1-e^{-2\pi/t})}.
$$

Ce majorant tend vers zéro par croissance comparée. Ainsi

$$
\boxed{\lim_{t\to0^+}\left(\Theta(t)-\frac1{\sqrt t}\right)=0}.
$$

Pour $0<t\le1$, posons $A(t)=t^{-1/2}(1+2e^{-\pi/t})$. En appliquant Q7 à $1/t$ et en multipliant par $t^{-1/2}$, il vient

$$
\boxed{A(t)\le \Theta(t)}.
$$

$$
\boxed{\Theta(t)\le A(t)+\frac{10^{-5}}{\sqrt t}}.
$$

Comme $A(t)-t^{-1/2}=2e^{-\pi/t}/\sqrt t$, on en déduit l'encadrement de $\Theta(t)-t^{-1/2}$ :

$$
\boxed{\frac{2e^{-\pi/t}}{\sqrt t}\le \Theta(t)-\frac{1}{\sqrt t}\le \frac{2e^{-\pi/t}+10^{-5}}{\sqrt t}}.
$$

### Q17

**I.5 b)**

#### Solution

On dérive l'équation fonctionnelle de Q15.

$$
\Theta'(t)=-\frac{\Theta(1/t)}{2t^{3/2}}-\frac{\Theta'(1/t)}{t^{5/2}}.
$$

En évaluant en $t=1$, les deux occurrences de $\Theta'(1)$ se regroupent et donnent

$$
\boxed{\Theta'(1)=-\frac14\Theta(1)}.
$$

On approche $\Theta(1)$ par $1+2e^{-\pi}+2e^{-4\pi}$. D'après Q5, l'erreur $2R_3(1)$ est au plus $2e^{-9\pi}/(1-e^{-6\pi})<1{,}1\times10^{-12}$. L'erreur transmise à $\Theta'(1)$ est quatre fois plus petite. Les valeurs arrondies à $10^{-5}$ sont

$$
\boxed{\Theta(1)\simeq 1{,}08643}.
$$

$$
\boxed{\Theta'(1)\simeq -0{,}27161}.
$$

### Q18

**I.5 c)**

#### Solution

Dans un repère orthonormal d'abscisse $t$, tracer les asymptotes $t=0$ et $y=1$.

La courbe descend de $+\infty$ vers $1$, reste au-dessus de $y=1$ et est strictement convexe. Près de $0$, elle s'approche de la courbe $y=t^{-1/2}$ par valeurs supérieures. La tangente à l'abscisse $1$ a pour équation

$$
\boxed{y=\Theta(1)\left(1-\frac{t-1}{4}\right)}.
$$

Placer les points suivants et les relier en respectant la décroissance, la convexité et la tangente. Les ordonnées sont obtenues avec les termes d'indices $0,\pm1,\pm2$ et la borne de Q5 avec $k=3$, en appliquant d'abord Q15 pour $t<1$.

| $t$ | 0,125 | 0,25 | 0,5 | 0,75 | 1 | 1,5 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\Theta(t)$ à $10^{-5}$ | 2,82843 | 2,00001 | 1,41950 | 1,18972 | 1,08643 | 1,01797 | 1,00373 | 1,00016 |

Croquis dans la fenêtre $1\le y\le3$. L'axe vertical porte l'asymptote $t=0$. À droite, la branche rejoint les pointillés à la résolution du croquis.

```text
    y
    ^
3,0 | *
2,8 | **
2,6 |  *
2,4 |  **
2,2 |   **
2,0 |    **
1,8 |     **
1,6 |      ***
1,4 |        ****
1,2 |           ********
1,0 +..................****************.  y = 1
    0         0,5       1,0       1,5   t
```

## Partie II — Étude d'une formule sommatoire

On suppose $f$ de classe $C^2$ sur $\mathbb R$. Les intégrales absolues de $f$, $f'$ et $f''$ sont supposées finies.

On reprend les définitions (1) de $\widehat f$ et (2) de $F$. On note $N_1(g)=\int_{\mathbb R}|g(s)|\,ds$ et $N_\infty(g)=\sup_{s\in\mathbb R}|g(s)|$ lorsque ces quantités sont finies.

### Q19

**II.1 a) — Étude de la fonction $\widehat f$**

#### Solution

L'intégrande dans (1) est majoré en module par $|f|$, donc $\widehat f$ est bien définie et

$$
\boxed{N_\infty(\widehat f)\le N_1(f)}.
$$

Pour la continuité, les intégrales tronquées sont continues en $u$. Elles convergent uniformément vers $\widehat f$ car l'erreur est majorée par $\int_{|x|>p}|f(x)|\,dx$, qui tend vers zéro. **$\widehat f$ est continue et bornée.**

### Q20

**II.1 b)**

#### Solution

Soit $g=f$ ou $g=f'$. La relation $g(x)=g(0)+\int_0^x g'(s)\,ds$ et l'intégrabilité de $|g'|$ donnent des limites finies aux deux infinis. L'intégrabilité de $|g|$ impose que ces limites soient nulles, car une limite non nulle minorerait $|g|$ par une constante positive sur une demi-droite.

L'intégration par parties donne alors

$$
\widehat{g'}(u)=2i\pi u\,\widehat g(u).
$$

En appliquant cette relation successivement à $f$ et à $f'$,

$$
\boxed{\widehat{f'}(u)=2i\pi u\,\widehat f(u)}.
$$

$$
\boxed{\widehat{f''}(u)=(2i\pi u)^2\widehat f(u)}.
$$

### Q21

**II.1 c)**

#### Solution

Pour $n\ne 0$, on combine Q20 et la majoration de la transformée de $f''$ par son intégrale absolue.

$$
|\widehat f(n)|\le\frac{N_1(f'')}{4\pi^2 n^2}.
$$

Le terme $\widehat f(0)$ est fini. **La série $\sum_{n\in\mathbb Z}\widehat f(n)$ converge absolument.**

### Q22

**II.2 a) — Étude de la fonction $F$**

#### Solution

Posons $b=x+p$. Pour $s\in[b,b+1]$, le théorème fondamental de l'analyse donne

$$
|f(b)-f(s)|\le\int_b^{b+1}|f'(v)|\,dv.
$$

En intégrant en $s$ sur cet intervalle de longueur $1$, on obtient l'inégalité demandée.

$$
\boxed{\left|f(b)-\int_b^{b+1}f(s)\,ds\right|\le \int_b^{b+1}|f'(s)|\,ds}.
$$

Il en résulte

$$
|f(x+p)|\le\int_{x+p}^{x+p+1}\bigl(|f(s)|+|f'(s)|\bigr)\,ds.
$$

Pour $x$ fixé, la somme des intégrales de droite sur $p\in\mathbb Z$ vaut $N_1(f)+N_1(f')$. **La série (2) converge donc absolument.**

### Q23

**II.2 b)**

#### Solution

Le changement d'indice dans la série absolument convergente donne $F(x+1)=F(x)$. Pour $x\in[m,m+1]$ avec $m\in\mathbb Z$, la dernière inégalité de Q22 donne

$$
|f(x+p)|\le\int_{m+p}^{m+p+2}\bigl(|f(s)|+|f'(s)|\bigr)\,ds.
$$

La somme des majorants est finie puisque chaque intervalle élémentaire entre deux entiers est compté deux fois. La convergence normale sur chaque $[m,m+1]$ donne la continuité sur $\mathbb R$. Enfin, en sommant l'estimation de Q22 à $x$ fixé, on obtient

$$
\boxed{N_\infty(F)\le N_1(f)+N_1(f')}.
$$

### Q24

**II.2 c)**

#### Solution

On reprend la majoration uniforme de Q23 en remplaçant $(f,f')$ par $(f',f'')$. La série des dérivées converge normalement sur chaque $[m,m+1]$, donc sur tout segment. La dérivation terme à terme donne **$F\in C^1(\mathbb R)$** et

$$
\boxed{F'(x)=\sum_{p\in\mathbb Z}f'(x+p)}.
$$

### Q25

**II.3 a) — Développement de $F$ en série de Fourier**

#### Solution

L'intégration terme à terme sur $[0,1]$ est permise par Q23. Comme en Q14, la translation $s=x+p$ et l'identité $e^{2i\pi np}=1$ donnent

$$
c_n(F)=\sum_{p\in\mathbb Z}\int_p^{p+1}f(s)e^{-2i\pi ns}\,ds.
$$

En regroupant les intégrales, on obtient $c_n(F)=\widehat f(n)$. Q21 assure la sommabilité absolue de ces coefficients, et la continuité de $F$ permet d'appliquer le raisonnement de Q13. La relation (3) est donc

$$
\boxed{F(x)=\sum_{n\in\mathbb Z}\widehat f(n)e^{2i\pi nx}}.
$$

En $x=0$, cela donne la formule sommatoire (4).

$$
\boxed{\sum_{p\in\mathbb Z}f(p)=\sum_{n\in\mathbb Z}\widehat f(n)}.
$$

### Q26

**II.3 b)**

#### Solution

Supposons $f$ continue sur $\mathbb R$. Ses restrictions aux demi-droites fermées d'origine $0$ sont de classe $C^2$. Les trois intégrales absolues sont toujours supposées finies. On intègre par parties sur chacune des deux demi-droites ouvertes, et on pose $J=f'(0^+)-f'(0^-)$.

**II.1 a).** La preuve de Q19 n'utilise que l'intégrabilité absolue de $f$ pour majorer les queues et contrôler $N_\infty(\widehat f)$. Elle s'applique.

**II.1 b) et c).** L'argument de Q20 s'applique sur chaque demi-droite et montre que $f$ et $f'$ tendent vers zéro aux infinis. En intégrant par parties séparément de part et d'autre de zéro, les contributions en $0$ de $f$ se compensent par continuité. Celles de $f'$ donnent $f'(0^-)-f'(0^+)$. Ainsi

$$
\widehat{f'}(u)=2i\pi u\,\widehat f(u).
$$

$$
\widehat{f''}(u)=(2i\pi u)^2\widehat f(u)-J.
$$

Pour $n\ne0$,

$$
|\widehat f(n)|\le \frac{N_1(f'')+|J|}{4\pi^2n^2}.
$$

La série des coefficients reste absolument convergente.

**II.2 a) et b).** Le théorème fondamental de l'analyse s'applique à $f$ sur un intervalle traversant zéro en le scindant en deux et en utilisant la continuité de $f$ au raccord. Les estimations de Q22 et Q23, ainsi que la périodicité et la continuité de $F$, restent valables.

**II.2 c).** Fixons une cellule $[m,m+1]$. Pour les indices $p$ tels que $0\notin[m+p,m+p+2]$, la majoration de Q23 avec $(f',f'')$ s'applique. Les termes correspondant aux indices restants sont en nombre fini. Leurs dérivées sont continues à l'intérieur et se prolongent du côté de la cellule à ses deux extrémités. La série des dérivées converge donc uniformément sur la cellule avec ces valeurs aux extrémités.

La dérivation terme à terme donne $F\in C^1(\mathbb R\setminus\mathbb Z)$ et des dérivées unilatérales aux entiers. À l'entier $m$, seul le terme $p=-m$ contribue au saut éventuel, d'où

$$
\boxed{F'(m^+)-F'(m^-)=J}.
$$

Si $J=0$, les dérivées se raccordent. La fonction $F$ est alors de classe $C^1(\mathbb R)$.

Le calcul des coefficients de Q25 utilise la convergence normale de la série (2). On obtient encore $c_n(F)=\widehat f(n)$. Par continuité de $F$ et sommabilité absolue de ces coefficients, Q13 donne **les relations (3) et (4) sous les hypothèses affaiblies**.

### Q27

**II.4 a) — Application**

#### Solution

Prenons $f(x)=e^{-2\pi a|x|}$ avec $a>0$. La fonction est continue et $C^2$ sur chacune des demi-droites fermées. Sur chacune des demi-droites ouvertes, ses dérivées sont des multiples de $f$, donc les trois intégrales absolues convergent. En séparant les demi-droites,

$$
\widehat f(u)=\frac{1}{2\pi(a+iu)}+\frac{1}{2\pi(a-iu)}.
$$

$$
\widehat f(u)=\frac{a}{\pi(a^2+u^2)}.
$$

La relation (3) s'écrit sur $\mathbb R$

$$
\boxed{\sum_{p\in\mathbb Z}e^{-2\pi a|x+p|} =\frac{a}{\pi}\sum_{n\in\mathbb Z}\frac{e^{2i\pi nx}}{n^2+a^2}}.
$$

Pour $0\le x<1$, les indices $p\ge0$ et $p\le -1$ donnent deux séries géométriques.

$$
F(x)=\frac{e^{-2\pi ax}+e^{-2\pi a(1-x)}}{1-e^{-2\pi a}}.
$$

$$
F(x)=\frac{\cosh\bigl(\pi a(1-2x)\bigr)}{\sinh(\pi a)}.
$$

Le terme $n=0$ dans (3) vaut $1/(\pi a)$. Le regroupement des indices opposés donne la somme cherchée.

$$
\boxed{\sum_{n=1}^{\infty}\frac{\cos(2\pi nx)}{n^2+a^2} =\frac{\pi}{2a}\frac{\cosh\bigl(\pi a(1-2x)\bigr)}{\sinh(\pi a)} -\frac{1}{2a^2}}.
$$

### Q28

**II.4 b)**

#### Solution

Lorsque $a\to0^+$, on passe à la limite dans la série de Q27 par domination par $\sum_{n\ge1}n^{-2}$. Pour calculer la limite de son expression fermée, posons $z=\pi a$ et $b=1-2x$. Les développements limités donnent

$$
\cosh(bz)=1+\frac{b^2z^2}{2}+O(z^4).
$$

$$
\frac{\sinh z}{z}=1+\frac{z^2}{6}+O(z^4).
$$

Le membre de droite de Q27 est $\frac1{2a^2}\bigl(\frac{\cosh(bz)}{\sinh z/z}-1\bigr)$. Sa limite est $\frac{\pi^2}{2}\bigl(\frac{b^2}{2}-\frac16\bigr)$. En développant $b^2$, on trouve, pour $0\le x<1$,

$$
\boxed{\sum_{n=1}^{\infty}\frac{\cos(2\pi nx)}{n^2} =\pi^2\left(x^2-x+\frac16\right)}.
$$

## Bilan

L'équation fonctionnelle transfère à $t\to0^+$ les estimations obtenues pour $t\to+\infty$. La formule sommatoire provient du calcul des coefficients de Fourier d'une période de la somme des translatées. En présence d'un raccord continu, le saut de la dérivée intervient dans la seconde intégration par parties, et la décroissance des coefficients en $O(n^{-2})$ subsiste.

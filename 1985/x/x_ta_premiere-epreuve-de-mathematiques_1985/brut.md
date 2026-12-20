# X TA — Première épreuve de mathématiques 1985 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2591516f464b4ed2e8c45b0dfd6b53079260d23b#diff-7d20d6b3df27079bf38d1470c44b7305cda685a65ea9f7e3b07a4f7e714afbdb) |

## Présentation du sujet

Cette épreuve de quatre heures comporte cinq parties. Elle étudie trois séries entières à coefficients binomiaux inverses, puis une équation différentielle linéaire dégénérée en deux points. Le développement en série de sa solution permet de calculer six sommes et d'étudier la courbe.

Les quatorze questions suivent la numérotation de l'énoncé, qui recommence dans chaque partie. On note $C_n=\binom{2n}{n}$.

## Première partie

### Q1
#### Solution

Pour $n\geq 1$, les trois termes généraux du sujet sont $u_n(x)=x^n/C_n$, $v_n(x)=x^n/(nC_n)$ et $w_n(x)=x^n/(n^2C_n)$.

Le quotient de deux coefficients binomiaux successifs vérifie

$$
\frac{C_{n+1}}{C_n}=\frac{(2n+2)(2n+1)}{(n+1)^2}.
$$

Pour chaque $k\in\{0,1,2\}$, le quotient de deux coefficients successifs de la série de terme $x^n/(n^k C_n)$ vaut

$$
\frac{1/((n+1)^k C_{n+1})}{1/(n^k C_n)} =\left(\frac{n}{n+1}\right)^k\frac{(n+1)^2}{(2n+2)(2n+1)}.
$$

Il tend vers $1/4$. Le critère de d'Alembert donne donc le rayon commun

$$
\boxed{R=4}.
$$

### Q2
#### Solution

La formule de Stirling, appliquée à $(2n)!$ et à $n!$, donne

$$
C_n\sim\frac{4^n}{\sqrt{\pi n}}.
$$

Pour $u_n$, on a $|u_n(\pm 4)|\sim\sqrt{\pi n}$. Les séries **divergent grossièrement** aux deux bornes.

Pour $v_n$, l'équivalent $v_n(4)\sim\sqrt{\pi}/\sqrt n$ entraîne la **divergence** en $4$ par comparaison à une série de Riemann. En $-4$, la série est alternée. Le module $b_n=4^n/(nC_n)$ tend vers zéro et vérifie

$$
\frac{b_{n+1}}{b_n}=\frac{2n}{2n+1}.
$$

Le critère des séries alternées donne la convergence en $-4$. Elle est **conditionnelle** puisque la série des modules diverge.

Pour $w_n$, on a $|w_n(\pm 4)|\sim\sqrt{\pi}/n^{3/2}$. Les séries **convergent absolument** aux deux bornes.

Les domaines de convergence des sommes $U$, $V$ et $W$ sont respectivement $]-4,4[$, $[-4,4[$ et $[-4,4]$.

## Deuxième partie

### Q1
#### Solution

Posons $p(x)=x(x+2)$ et $\mu(x)=\sqrt{|p(x)|}$. Sur chacun des intervalles $I_1=]-\infty,-2[$, $I_2=]-2,0[$ et $I_3=]0,+\infty[$,

$$
\frac{\mu'(x)}{\mu(x)}=\frac{x+1}{p(x)}.
$$

L'équation $(E)$ équivaut donc à

$$
(\mu y)'(x)=\frac{\operatorname{sgn}(p(x))}{\mu(x)}.
$$

Sur $I_1$ et $I_3$, une primitive de $1/\mu$ est $\ln|x+1+\sqrt{p(x)}|$. Sur $I_2$, une primitive de $-1/\mu$ est $\arccos(x+1)$. Les solutions sur $I_1$ et $I_3$ s'écrivent ainsi

$$
\boxed{y(x)=\frac{C+\ln|x+1+\sqrt{x(x+2)}|}{\sqrt{x(x+2)}}}.
$$

Sur $I_2$, elles sont données par

$$
\boxed{y(x)=\frac{C+\arccos(x+1)}{\sqrt{-x(x+2)}}}.
$$

La constante réelle $C$ se choisit indépendamment sur chaque intervalle. Les formules donnent des solutions de classe $\mathcal C^1$ par l'équivalence précédente.

### Q2
#### Solution

De chaque côté de zéro, $\mu(x)$ tend vers zéro, tandis que $\mu(x)y(x)$, égal à $C+\arccos(1+x)$ à gauche ou à $C+\ln(1+x+\sqrt{x(x+2)})$ à droite, tend vers $C$. Pour que $y$ reste bornée, il faut que $\mu(x)y(x)$ tende vers zéro, donc que $C=0$. Les seules candidates sont

$$
\boxed{u(x)=\frac{\arccos(1+x)}{\sqrt{-x(x+2)}}}.
$$

$$
\boxed{v(x)=\frac{\ln(1+x+\sqrt{x(x+2)})}{\sqrt{x(x+2)}}}.
$$

À gauche de zéro, posons $\theta=\arccos(1+x)$. Alors $u(x)=\theta/\sin\theta$, de limite $1$ lorsque $\theta$ tend vers zéro.

À droite, posons $s=\ln(1+x+\sqrt{x(x+2)})$. Le produit des deux expressions conjuguées vaut $1$, d'où $\exp(-s)=1+x-\sqrt{x(x+2)}$. On en tire $\sinh s=\sqrt{x(x+2)}$, puis $v(x)=s/\sinh s$, de limite $1$ lorsque $s$ tend vers zéro.

$$
\boxed{u(0)=1}.
$$

$$
\boxed{v(0)=1}.
$$

### Q3
#### Solution

Le raccord est continu et $f(0)=1$. À gauche de zéro, les développements de $\cos$ et de $\sin$ donnent

$$
x=-\frac{\theta^2}{2}+O(\theta^4).
$$

$$
u(x)=1+\frac{\theta^2}{6}+O(\theta^4).
$$

À droite, $1+x=\cosh s$ et les développements de $\cosh$ et de $\sinh$ donnent

$$
x=\frac{s^2}{2}+O(s^4).
$$

$$
v(x)=1-\frac{s^2}{6}+O(s^4).
$$

Dans chaque cas, le carré du paramètre est $O(|x|)$. En le remplaçant à l'aide de l'équation correspondante pour $x$, on obtient des deux côtés

$$
f(x)=1-\frac{x}{3}+O(x^2).
$$

Il en résulte que $f$ est dérivable en zéro et que

$$
\boxed{f'(0)=-\frac13}.
$$

Pour $x\ne 0$ au voisinage de zéro, l'équation donne

$$
f'(x)=\frac{1-(x+1)f(x)}{x(x+2)}.
$$

Le numérateur vaut $-2x/3+O(x^2)$, donc $f'(x)$ tend vers $-1/3$. La dérivée est continue en zéro et $f$ est de classe $\mathcal C^1$ sur $]-2,+\infty[$.

### Q4
#### Solution

Au point $0$, l'équation $(E)$ se réduit à $f(0)=1$, vérifié par le raccord. Toute solution continue sur $]-2,+\infty[$ a une limite finie en zéro de chaque côté. Par II.2, ses restrictions sont $u$ et $v$, et la continuité impose sa valeur en zéro. **La solution continue sur $]-2,+\infty[$ est unique.**

Quand $x\to-2^+$, le numérateur de $u$ tend vers $\pi$ et son dénominateur tend vers zéro par valeurs positives. Ainsi

$$
\lim_{x\to-2^+}f(x)=+\infty.
$$

Toute solution continue sur $\mathbb R$ coïnciderait avec $f$ à droite de $-2$, ce qui est incompatible avec une valeur finie en $-2$. **Il n'existe aucune solution continue sur $\mathbb R$.**

## Troisième partie

### Q1
#### Solution

On cherche $\phi(x)=\sum_{n\geq 0}a_nx^n$. Dans l'intervalle ouvert de convergence, la dérivation terme à terme et l'identification des coefficients dans $(E)$ donnent

$$
a_0=1.
$$

Pour $n\geq 1$, le terme $2xy'+y$ fournit $(2n+1)a_n$ et le terme $x^2y'+xy$ fournit $na_{n-1}$. On obtient

$$
(2n+1)a_n+na_{n-1}=0.
$$

Le produit des rapports successifs donne, pour tout $n\geq 0$,

$$
\boxed{a_n=\frac{(-2)^n(n!)^2}{(2n+1)!}}.
$$

En particulier, $a_n=(-2)^n/((2n+1)C_n)$. Le quotient $|a_{n+1}/a_n|$ vaut $(n+1)/(2n+3)$ et tend vers $1/2$. D'où

$$
\boxed{R_1=2}.
$$

Les coefficients ainsi construits définissent une série entière sur $]-2,2[$. En y substituant sa somme et sa dérivée dans $(E)$, la récurrence annule chaque coefficient du membre de gauche. Cela prouve l'existence de la solution cherchée.

Posons $d_n=2^n|a_n|$. Par Stirling,

$$
d_n\sim\frac{\sqrt{\pi}}{2\sqrt n}.
$$

La série de terme $a_n(-2)^n=d_n$ diverge vers $+\infty$. Le quotient $d_{n+1}/d_n=(2n+2)/(2n+3)$ est inférieur à $1$, et $d_n$ tend vers zéro. La série de terme $a_n2^n=(-1)^nd_n$ converge par le critère des séries alternées et sa série des modules diverge. **La convergence en $2$ est conditionnelle.**

### Q2
#### Solution

La fonction $\phi$ est continue en zéro et résout $(E)$ sur $]-2,2[$. Sur $]-2,0[$ et $]0,2[$, les constantes d'intégration de II.1 sont nulles, par le même argument qu'en II.2 ($\mu$ tend vers zéro et $\phi$ reste bornée près de zéro). Les restrictions de $\phi$ coïncident donc avec celles de $f$. Les deux fonctions valent $1$ en zéro, d'où

$$
\boxed{f=\phi\text{ sur }]-2,2[}.
$$

En prolongeant $\phi$ en $2$ par la somme de la série convergente, le théorème d'Abel admis dans l'énoncé donne aussi $\phi(2)=f(2)$.

## Quatrième partie

### Q1
#### Solution

Pour $|x|<4$, l'argument $-x/2$ est à l'intervalle ouvert de convergence de $\phi$. En dérivant terme à terme, puis en ajoutant, on trouve

$$
\phi(-x/2)-x\phi'(-x/2)=\sum_{n\geq 0}(2n+1)a_n(-x/2)^n.
$$

Le terme constant vaut $1$ et, pour $n\geq1$, le terme de rang $n$ vaut $x^n/C_n$. Ainsi

$$
\boxed{\phi(-x/2)-x\phi'(-x/2)=1+U(x)}.
$$

Posons $z=-x/2$. L'équation $(E)$ appliquée à $f$ donne

$$
f(z)+2zf'(z)=\frac{2-zf(z)}{z+2}.
$$

En utilisant III.2, on en déduit $U(x)=x(1+f(-x/2))/(4-x)$. Pour expliciter cette formule, posons

$$
q(x)=1-\frac{x}{2}.
$$

Pour $0<x<4$, on écrit $\theta(x)=\arccos(q(x))$. Pour $-4\leq x<0$, on écrit $L(x)=\ln(q(x)+\sqrt{q(x)^2-1})$. Les expressions de II.2 donnent

$$
\boxed{U(x)=\frac{x}{4-x}\left(1+\frac{\theta(x)}{\sqrt{1-q(x)^2}}\right)}
$$

pour $0<x<4$, et

$$
\boxed{U(x)=\frac{x}{4-x}\left(1+\frac{L(x)}{\sqrt{q(x)^2-1}}\right)}
$$

pour $-4<x<0$. On a $U(0)=0$. Les sommes $S_1$ et $S_2$ sont les valeurs de $U$ en $1$ et $-1$. On obtient

$$
\boxed{S_1=\frac13+\frac{2\pi}{9\sqrt 3}}.
$$

$$
\boxed{S_2=-\frac15-\frac{2}{5\sqrt 5}\ln\!\left(\frac{3+\sqrt 5}{2}\right)}.
$$

### Q2
#### Solution

Pour $|x|<4$, le coefficient de $x^n$ dans $(x/2)\phi(-x/2)$, pour $n\geq1$, vaut

$$
\frac{(-1)^{n-1}a_{n-1}}{2^n}=\frac{1}{nC_n}.
$$

La série obtenue a donc pour somme

$$
\boxed{V(x)=\frac{x}{2}\phi(-x/2)}.
$$

Avec les notations de IV.1 et l'identité de III.2, on en déduit

$$
\boxed{V(x)=\frac{x\,\theta(x)}{2\sqrt{1-q(x)^2}}}
$$

pour $0<x<4$, et

$$
\boxed{V(x)=\frac{x\,L(x)}{2\sqrt{q(x)^2-1}}}
$$

pour $-4<x<0$. On a $V(0)=0$. La série converge aussi en $-4$ d'après I.2. Le théorème d'Abel y prolonge la deuxième formule, dont le membre de droite est continu en $-4$. Les sommes $S_3$ et $S_4$ sont les valeurs de $V$ en $1$ et $-1$. On obtient

$$
\boxed{S_3=\frac{\pi}{3\sqrt 3}}.
$$

$$
\boxed{S_4=-\frac{1}{\sqrt 5}\ln\!\left(\frac{3+\sqrt 5}{2}\right)}.
$$

### Q3
#### Solution

Pour $0<|x|<4$, la dérivation terme à terme donne $W'(x)=V(x)/x$. Par IV.2 et par continuité en zéro de $W'$ et de $\phi(-x/2)$,

$$
W'(x)=\frac12\phi(-x/2)
$$

sur $]-4,4[$. En intégrant avec $W(0)=0$ puis en changeant de variable, il vient

$$
\boxed{W(x)=-\int_0^{-x/2}\phi(t)\,dt}.
$$

Pour $t<0$, la dérivée de $-\arccos^2(1+t)/2$ vaut $f(t)$. Pour $t>0$, celle de $\ln^2(1+t+\sqrt{t(t+2)})/2$ vaut $f(t)$. Les deux primitives tendent vers zéro en zéro. Avec III.2, cela donne

$$
\boxed{W(x)=\frac{\theta(x)^2}{2}}
$$

pour $0<x<4$, et

$$
\boxed{W(x)=-\frac{L(x)^2}{2}}
$$

pour $-4<x<0$. On a $W(0)=0$. La convergence aux deux bornes ayant été établie en I.2, le théorème d'Abel permet de calculer $S_5$ et $S_6$ en faisant tendre $x$ vers $4$ et $-4$ respectivement.

$$
\boxed{S_5=\frac{\pi^2}{2}}.
$$

$$
\boxed{S_6=-\frac12\ln^2(3+2\sqrt 2)}.
$$

## Cinquième partie

### Q1
#### Solution

Écrivons $a_n=(-1)^n c_n$ avec $c_n>0$. Pour $-2<x\leq 0$, le développement de III.1 et la dérivation terme à terme donnent

$$
f(x)=\sum_{n\geq 0}c_n(-x)^n.
$$

$$
-f'(x)=\sum_{n\geq 1}nc_n(-x)^{n-1}.
$$

$$
f''(x)=\sum_{n\geq 2}n(n-1)c_n(-x)^{n-2}.
$$

Dans chaque somme, tous les termes sont positifs ou nuls et le premier est strictement positif, même en zéro. **Sur $]-2,0]$, $f$ est positive, strictement décroissante et strictement convexe.** Le premier terme de la série dérivée seconde vaut $2c_2$. Ainsi

$$
f''(0)=\frac{4}{15}.
$$

La formule de $u$ donne, à droite de $-2$,

$$
f(x)\sim\frac{\pi}{\sqrt{2(x+2)}}.
$$

La branche a pour asymptote verticale $x=-2$ et descend de $+\infty$ jusqu'à $(0,1)$, où sa tangente a pour équation $y=1-x/3$. Son allure est la suivante.

    x = −2                    y
       ┆                      ↑
       ┆ •                    │
       ┆  •                   │
       ┆   •                  │
       ┆     •                │
       ┆        •             │
       ┆            •   •     │
       ┆                    • ● (0,1)
    ───┼──────────────────────┼────→ x

### Q2
#### Solution

Pour $x>1$, posons $D=\sqrt{x^2-1}$ et $A=\ln(x+D)$. Alors $g(x)=A/D$ et $A'=1/D$, donc

$$
g'(x)=\frac{1}{D^2}-\frac{xA}{D^3}.
$$

La fonction auxiliaire de l'énoncé, $t(x)=D^3g'(x)/x$, satisfait

$$
t(x)=\frac{D}{x}-A.
$$

Elle vaut $0$ en $1$, car $g'(1)=f'(0)$ est fini. En dérivant pour $x>1$, il vient

$$
t'(x)=-\frac{D}{x^2}.
$$

Ainsi $t(x)<0$ pour $x>1$, et $g'(x)$ a le même signe. Comme $g'(1)=-1/3$, **$f$ est strictement décroissante sur $[0,+\infty[$.** Enfin $D/x$ tend vers $1$ et $A-\ln(2x)$ tend vers zéro. Il en résulte

$$
g(x)\sim\frac{\ln(2x)}{x}.
$$

Donc $f$ décroît de $1$ vers $0$ et reste strictement positive.

### Q3
#### Solution

Pour $x>1$, en dérivant l'expression de $g'$,

$$
\boxed{g''(x)=\frac{(2x^2+1)A-3xD}{D^5}}.
$$

Posons $r(x)=A-3xD/(2x^2+1)$, avec $r(1)=0$ par continuité. On calcule

$$
r'(x)=\frac{4D^3}{(2x^2+1)^2}.
$$

Cette dérivée est strictement positive pour $x>1$. Donc $r(x)>0$ et $g''(x)>0$ sur $]1,+\infty[$. Au point $1$, la dérivée seconde vaut $4/15$ d'après V.1 et la translation des abscisses. **La branche de $f$ sur $[0,+\infty[$ est strictement convexe.** Elle descend depuis $(0,1)$ avec la tangente $y=1-x/3$ et s'approche par au-dessus de l'asymptote horizontale $y=0$.

    y
    ↑
    ● (0,1)
    │  •
    │     •
    │         •
    │              •
    │                     •     •        •
    ┼───────────────────────────────────────→ x
    0

## Bilan

Les trois séries ont pour rayon $4$ et la solution développée en série a pour rayon $2$. Le raccord en zéro sélectionne l'unique solution continue sur $]-2,+\infty[$. Ses expressions fournissent les sommes demandées et sa courbe est positive, strictement décroissante et strictement convexe, avec les asymptotes $x=-2$ et $y=0$.

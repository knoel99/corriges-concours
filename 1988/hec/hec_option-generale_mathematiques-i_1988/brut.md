# HEC Option générale — Mathématiques I 1988 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c91c78358ca2cb0c1160c8dd136f9b26132658f0#diff-d3aa4966962340d51eaf7c7fd7df31caae9e63cee11b9f8cb3c54309cc91ffb3) |

## Présentation du sujet

La partie I établit la formule d’interpolation de Lagrange. La partie II l’applique à deux fonctions rationnelles liées par un changement de variable. La partie III détermine pour quelles valeurs d’un paramètre positif, noté $\alpha$, la suite des valeurs en $1$ des polynômes d’interpolation de $x\mapsto 1/(x+\alpha^2)$ converge vers la valeur de la fonction en $1$.

## Partie I — Interpolation d’une fonction par un polynôme

### Q1
#### Solution
**I.1.** Les nœuds étant distincts, aucun dénominateur de $L_j$ n’est nul. Son numérateur est un produit de $n-1$ facteurs de degré un, de racines distinctes. Ainsi, **$L_j$ est de degré $n-1$ et ses racines sont exactement les $x_k$ d’indice $k\ne j$, toutes simples**. En $x_j$, chaque facteur du produit vaut $1$, donc
$$\boxed{L_j(x_j)=1}$$

Pour $n=1$, le produit vide donne $L_1=1$, sans racine.

### Q2
#### Solution
**I.2(a).** Dans la somme définissant $Q(x_k)$, les termes d’indice $j\ne k$ sont nuls et $L_k(x_k)=1$. Il vient
$$\boxed{Q(x_k)=P(x_k)}$$

### Q3
#### Solution
**I.2(b).** Le polynôme $P-Q$ est de degré au plus $n-1$ s’il n’est pas nul. Or il admet les $n$ racines distinctes $x_1,\ldots,x_n$. Il est donc nul :
$$\boxed{P=Q}$$

### Q4
#### Solution
**I.3.** Posons
$$\boxed{P_f(x)=\sum_{j=1}^n f(x_j)L_j(x)}$$

Ce polynôme est de degré strictement inférieur à $n$ et, en chaque $x_k$, la somme se réduit à $f(x_k)$. Si un second polynôme de degré strictement inférieur à $n$ vérifie les mêmes conditions, sa différence avec $P_f$ s’annule aux $n$ nœuds ; elle est nulle d’après le même argument qu’en I.2(b). **L’existence et l’unicité sont établies.**

## Partie II — Exemples

### Q5
#### Solution
**II.1(a).** Aux nœuds $1,9,25$, les produits de normalisation valent respectivement $192,-128,384$. Les trois polynômes sont donc
$$\begin{aligned}
L_1(x)&=\frac{(x-9)(x-25)}{192},\\
L_2(x)&=-\frac{(x-1)(x-25)}{128},\\
L_3(x)&=\frac{(x-1)(x-9)}{384}.
\end{aligned}$$

### Q6
#### Solution
**II.1(b).** Les valeurs de $f$ aux trois nœuds sont, dans l’ordre, $8,4,2$. Ainsi $P_f=8L_1+4L_2+2L_3$, d’où
$$\begin{aligned}
192P_f(x)&=8(x-9)(x-25)-6(x-1)(x-25)+(x-1)(x-9)\\
&=3x^2-126x+1659.
\end{aligned}$$

Par conséquent,
$$\boxed{P_f(x)=\frac{x^2-42x+553}{64}}$$

Le polynôme $64P_f$ est bien à coefficients entiers.

### Q7
#### Solution
**II.2(a).** On a $g(x)=f(x^2)$. Aux six nœuds $-5,-3,-1,1,3,5$, le carré de l’abscisse appartient à $\{1,9,25\}$. Le polynôme $x\mapsto P_f(x^2)$ prend donc les valeurs de $g$ aux six nœuds et son degré est $4<6$. Par unicité,
$$\boxed{P_g(x)=P_f(x^2)=\frac{x^4-42x^2+553}{64}}$$

### Q8
#### Solution
**II.2(b).** La dérivée est
$$P_g'(x)=\frac{x(x^2-21)}{16}.$$

Son signe donne les variations suivantes, avec les valeurs obtenues en substituant les abscisses dans $P_g$ :

| Intervalle | Variation de $P_g$ |
|---|---|
| $[-6,-\sqrt{21}]$ | $337/64\ \searrow\ 7/4$ |
| $[-\sqrt{21},0]$ | $7/4\ \nearrow\ 553/64$ |
| $[0,\sqrt{21}]$ | $553/64\ \searrow\ 7/4$ |
| $[\sqrt{21},6]$ | $7/4\ \nearrow\ 337/64$ |

### Q9
#### Solution
**II.2(c).** Les deux courbes sont symétriques par rapport à l’axe des ordonnées. Sur $[0,6]$, $g$ est strictement décroissante, puisque
$$g'(x)=-\frac{128x}{(x^2+7)^2}.$$

Dans un repère de même unité sur les deux axes, le tracé de la moitié droite est déterminé par les variations et les points suivants :

| Abscisse $x$ | $0$ | $1$ | $3$ | $\sqrt{21}$ | $5$ | $6$ |
|---|---:|---:|---:|---:|---:|---:|
| $g(x)$ | $64/7$ | $8$ | $4$ | $16/7$ | $2$ | $64/43$ |
| $P_g(x)$ | $553/64$ | $8$ | $4$ | $7/4$ | $2$ | $337/64$ |

Les deux tangentes sont horizontales en $0$ ; celle de $P_g$ l’est aussi au minimum d’abscisse $\sqrt{21}$. Pour placer les arcs entre les intersections, on a
$$P_g(x)-g(x)=\frac{(x^2-1)(x^2-9)(x^2-25)}{64(x^2+7)}.$$

La courbe de $P_g$ est **au-dessous** de celle de $g$ sur $[0,1[$ et $]3,5[$, **au-dessus** sur $]1,3[$ et $]5,6]$. La symétrie complète le tracé sur $[-6,0]$. Les six nœuds sont les seules abscisses d’intersection.

## Partie III — Étude d’une suite de polynômes d’interpolation

On pose $m_k=(2k-1)/(2n)$ et $x_k=m_k^2$ pour $1\le k\le n$. Dans cette partie, $f(x)=1/(x+\alpha^2)$ sur $[0,1]$, avec $\alpha>0$.

**1. Calcul de $f(x)-P_n(x)$**

### Q10
#### Solution
**III.1(a).** Le degré de $P_n$ est au plus $n-1$. Ainsi $A(x)=1-(x+\alpha^2)P_n(x)$ est un polynôme de degré au plus $n$. L’interpolation donne
$$A(x_k)=1-(x_k+\alpha^2)f(x_k)=0.$$

### Q11
#### Solution
**III.1(b).** Les $x_k$ étant distincts, le produit $Q_n(x)=\prod_{k=1}^n(x-x_k)$ divise $A(x)$. Comme $Q_n$ est de degré $n$ et $A$ de degré au plus $n$, il existe une constante réelle $c_n$ telle que
$$\boxed{A=c_nQ_n}$$

### Q12
#### Solution
**III.1(c).** L’identité polynomiale s’évalue en $-\alpha^2$. Son premier membre vaut $1$ ; au second membre,
$$Q_n(-\alpha^2)=(-1)^n\prod_{k=1}^n(\alpha^2+x_k).$$

On obtient $c_n=(-1)^n/\prod_{k=1}^n(\alpha^2+x_k)$. En divisant ensuite $A(x)$ par $x+\alpha^2$, il vient
$$\boxed{f(x)-P_n(x)=\frac{(-1)^nQ_n(x)}{(x+\alpha^2)\displaystyle\prod_{k=1}^n(\alpha^2+x_k)}}$$

La formule vaut sur $[0,1]$ et, pour le prolongement rationnel de $f$, en tout réel **sauf** $-\alpha^2$.

**2. Étude d’une fonction auxiliaire**

### Q13
#### Solution
**III.2(a).** Pour $x>0$, une intégration par parties en $u$ donne
$$\begin{aligned}
h(x)&=\big[u\ln(x^2+u^2)\big]_0^1-\int_0^1\frac{2u^2}{x^2+u^2}\,du\\
&=\ln(1+x^2)-2+2x^2\int_0^1\frac{du}{x^2+u^2}.
\end{aligned}$$

En utilisant la primitive $u\mapsto x^{-1}\arctan(u/x)$, on trouve
$$\boxed{h(x)=\ln(1+x^2)-2+2x\arctan(1/x)}$$

### Q14
#### Solution
**III.2(b).** En dérivant, les termes rationnels $2x/(1+x^2)$ et $-2x/(1+x^2)$ se compensent. Il reste $h'(x)=2\arctan(1/x)$. Comme $\arctan(1/x)=\pi/2-\arctan x$ pour $x>0$,
$$\boxed{h'(x)=\pi-2\arctan x}$$

### Q15
#### Solution
**III.2(c).** La dérivée $2\arctan(1/x)$ est strictement positive. La fonction $h$ est donc **strictement croissante**. L’expression
$$h(x)=\ln(1+x^2)-2+\pi x-2x\arctan x$$
fournit directement un prolongement de classe $C^1$ sur $[0,+\infty[$, avec
$$\boxed{h(0)=-2,\qquad h'(0)=\pi}$$

Enfin, l’intégrande est minoré par $2\ln x$ et l’intervalle d’intégration a pour longueur $1$. Ainsi $h(x)\to+\infty$ lorsque $x\to+\infty$.

### Q16
#### Solution
**III.2(d).** Notons $\ell=2\ln 2-2$. L’inégalité $0<\ln 2<1$ donne $-2<\ell<0$. Or $h(0)=-2$, tandis que $h(1)>0$ car $\ln(1+u^2)>0$ pour $u>0$. Par continuité et stricte croissance, il existe **un unique $\alpha_0\in]0,1[$ tel que**
$$\boxed{h(\alpha_0)=2\ln 2-2}$$

### Q17
#### Solution
**III.2(e).** La courbe du prolongement part de $(0,-2)$ avec pour tangente $y=-2+\pi x$. Elle est strictement croissante et strictement concave car
$$h''(x)=-\frac{2}{1+x^2}.$$

Elle passe par $(\alpha_0,\ell)$, puis coupe une seule fois l’axe des abscisses avant d’atteindre le point d’abscisse $1$ et d’ordonnée $\ln 2-2+\pi/2$. À droite, la pente tend vers zéro. Plus précisément,
$$h(x)-2\ln x=\int_0^1\ln\!\left(1+\frac{u^2}{x^2}\right)du.$$

Par $\ln(1+s)\le s$ pour $s\ge0$, cette différence est strictement positive et majorée par $1/(3x^2)$. **La branche infinie monte en se rapprochant par-dessus de la courbe $y=2\ln x$.**

**3. Détermination d’un équivalent de $c_n$**

### Q18
#### Solution
**III.3(a), i.** L’énoncé imprime $a+1$ comme borne supérieure ; c’est une coquille, car avec cette borne $F$ sortirait de $[0,1]$ dès que $a>0$, et $G(0)$ ne vaudrait pas $0$ en général. On lit donc $a+t$ pour la borne supérieure de l’intégrale définissant $G$, conformément à l’intervalle de longueur $t$. La dérivation de l’intégrale puis du produit $tF(a+t/2)$ donne
$$\boxed{G'(t)=F(a+t)-F(a+t/2)-\frac{t}{2}F'(a+t/2)}$$

### Q19
#### Solution
**III.3(a), ii.** Posons $m=a+x/2$, $b=a+x$ et $M=\sup_{[0,1]}|F''|$. Par la formule de Taylor avec reste intégral entre $m$ et $b$,
$$G'(x)=\int_m^b(b-u)F''(u)\,du.$$

En majorant la valeur absolue par $M\int_m^b(b-u)\,du$, on obtient $M(b-m)^2/2$, soit
$$\boxed{|G'(x)|\le \frac{Mx^2}{8}}$$

### Q20
#### Solution
**III.3(a), iii.** Comme $G(0)=0$, l’intégration de la majoration précédente entre $0$ et $x$ donne
$$\boxed{|G(x)|\le \int_0^x\frac{Mt^2}{8}\,dt=\frac{Mx^3}{24}}$$

### Q21
#### Solution
**III.3(b).** Prenons $F(u)=\ln(\alpha^2+u^2)$. Sa dérivée seconde est
$$F''(u)=\frac{2(\alpha^2-u^2)}{(\alpha^2+u^2)^2}.$$

Sur $[0,1]$, sa valeur absolue est majorée par $2(1+\alpha^2)/\alpha^4$. Pour $a=(k-1)/n$ et $x=1/n$, le milieu $a+x/2$ est $m_k$, donc $F(m_k)=\ln(\alpha^2+x_k)$. La borne de III.3(a), iii, multipliée par $n$, donne
$$\boxed{\left|\ln(\alpha^2+x_k)-n\int_{(k-1)/n}^{k/n}\ln(\alpha^2+u^2)\,du\right|\le\frac{1+\alpha^2}{12\alpha^4 n^2}}$$

### Q22
#### Solution
**III.3(c).** Pour $a_n=\prod_{k=1}^n(\alpha^2+x_k)$, la somme des logarithmes est $\ln a_n$. Par sommation des $n$ estimations et par additivité de l’intégrale,
$$|\ln a_n-nh(\alpha)|\le\frac{1+\alpha^2}{12\alpha^4 n}.$$

La différence **tend vers zéro** à $\alpha$ fixé. En l’exponentiant, on obtient
$$\boxed{a_n\sim e^{nh(\alpha)}}$$

En particulier, d’après III.1(c),
$$\boxed{c_n\sim(-1)^n e^{-nh(\alpha)}}$$

**4. Étude en $x=1$**

### Q23
#### Solution
**III.4(a).** La différence de deux carrés donne
$$1-x_k=\frac{(2n-2k+1)(2n+2k-1)}{(2n)^2}.$$

Le produit des numérateurs contient une fois chacun des entiers impairs de $1$ à $4n-1$. Il vaut $(4n)!/[2^{2n}(2n)!]$, en retirant les facteurs pairs de $(4n)!$. Après division par $(2n)^{2n}$,
$$\boxed{Q_n(1)=\frac{(4n)!}{2^{4n}n^{2n}(2n)!}}$$

### Q24
#### Solution
**III.4(b).** En appliquant la formule de Stirling aux deux factorielles,
$$Q_n(1)\sim\frac{\sqrt{8\pi n}}{\sqrt{4\pi n}}\,
\frac{(4n/e)^{4n}}{2^{4n}n^{2n}(2n/e)^{2n}}.$$

Les puissances de $n$ se simplifient, d’où
$$\boxed{Q_n(1)\sim\sqrt{2}\left(\frac{4}{e^2}\right)^n}$$

### Q25
#### Solution
**III.4(c).** Les deux produits $Q_n(1)$ et $a_n$ sont positifs. L’erreur en $1$ a le signe de $(-1)^n$ et, d’après les équivalents précédents,
$$|f(1)-P_n(1)|\sim\frac{\sqrt{2}}{1+\alpha^2}\exp\!\big(n[\ell-h(\alpha)]\big),\qquad \ell=2\ln 2-2.$$

Si $\alpha>\alpha_0$, la stricte croissance de $h$ rend l’exposant négatif et l’erreur tend vers zéro. Si $0<\alpha<\alpha_0$, le module de l’erreur tend vers l’infini. Enfin, si $\alpha=\alpha_0$, ce module tend vers $\sqrt{2}/(1+\alpha_0^2)$, qui n’est pas nul. **L’ensemble demandé est donc**
$$\boxed{]\alpha_0,+\infty[}$$

## Bilan

L’erreur en $1$ est gouvernée par le quotient de deux produits. L’estimation du point milieu fournit un équivalent du dénominateur ; la formule de Stirling donne celui du numérateur, constante comprise. Cette constante permet d’exclure le seuil $\alpha=\alpha_0$ aussi bien que les paramètres strictement inférieurs au seuil.

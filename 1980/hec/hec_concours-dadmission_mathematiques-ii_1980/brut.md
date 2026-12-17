# HEC Concours d’admission — Mathématiques II 1980 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Première partie

### Question 1.a

Pour $u(x)=x^3-2x^2-1$, on trouve $u'(x)=x(3x-4)$. La fonction **croît** de $-\infty$ à $u(0)=-1$ sur $]-\infty,0]$, **décroît** jusqu'à $u(4/3)=-59/27$ sur $[0,4/3]$, puis **croît** vers $+\infty$ sur $[4/3,+\infty[$.

### Question 1.b

Sur $]-\infty,4/3]$, $u$ est négative. Au-delà, la continuité et la stricte croissance de $u$, jointe à sa limite $+\infty$, donnent **un unique zéro réel $x_0>4/3$**.

### Question 1.c

On a $u(2)=-1$ et $u(3)=8$. La continuité et l’unicité du zéro donnent **$2<x_0<3$**.

### Question 2.a

Les milieux successifs sont $5/2$, $9/4$, $17/8$. Les valeurs correspondantes de $u$ sont $17/8$, $17/64$, $-223/512$. On obtient

$$
\boxed{(x_2,y_2)=(2,5/2),\quad (x_3,y_3)=(2,9/4),\quad (x_4,y_4)=(17/8,9/4).}
$$

### Question 2.b

L’intervalle de rang 1 contient $x_0$. Supposons $x_n\le x_0\le y_n$. Pour son milieu $c$, la croissance de $u$ sur $[2,3]$ donne $c\le x_0$ si $u(c)\le0$, et $c>x_0$ sinon. Le demi-intervalle conservé, $[c,y_n]$ ou $[x_n,c]$, contient donc $x_0$. Par récurrence, **$x_n\le x_0\le y_n$ à tout rang $n\ge1$**.

### Question 2.c

Les intervalles sont emboîtés. Ainsi $(x_n)$ est croissante au sens large et $(y_n)$ décroissante au sens large. La longueur initiale vaut 1 et chaque étape la divise par 2, donc $y_n-x_n=2^{1-n}\to0$. **Les suites sont adjacentes et leur limite commune est $x_0$**, qu’elles encadrent.

### Question 2.d

L’encadrement $2{,}125\le x_0\le2{,}25$ donne $|x_0-2{,}2|\le0{,}075$. **On peut prendre $x_0\simeq2{,}2$ à $10^{-1}$ près.**

### Question 3.a

Le radicand $x^2+1$ est strictement positif pour tout réel et le dénominateur s’annule en 1. **Le domaine est $\mathbb R\setminus\{1\}$.**

### Question 3.b

La dérivée du facteur $x/(x-1)$ vaut $-1/(x-1)^2$. Celle du radical vaut $x/\sqrt{x^2+1}$. On obtient

$$
y'(x)=\frac{-(x^2+1)+x^2(x-1)}{(x-1)^2\sqrt{x^2+1}}
=\boxed{\frac{u(x)}{(x-1)^2\sqrt{x^2+1}}}.
$$

### Question 3.c

Le signe de $y'$ est celui de $u$. À l’infini, $y(x)\sim|x|$. En 1, le numérateur tend vers $\sqrt2$, d’où des limites de signes opposés. Le tableau se lit ainsi.

| Intervalle parcouru | Départ | Variation de $y$ | Arrivée |
|---|---:|:---:|---:|
| $]-\infty,1[$ | $+\infty$ | décroît | $-\infty$ |
| $]1,x_0]$ | $+\infty$ | décroît | $y(x_0)$ |
| $[x_0,+\infty[$ | $y(x_0)$ | croît | $+\infty$ |

Le minimum de la branche droite vaut $y(x_0)=x_0\sqrt{x_0^2+1}/(x_0-1)$.

### Question 4.a

On a $x/(x-1)=-x-x^2+O(x^3)$ et $\sqrt{1+x^2}=1+x^2/2+O(x^4)$. Par multiplication,

$$
\boxed{y(x)=-x-x^2+o(x^2).}
$$

### Question 4.b

On a $y(0)=0$ et $y'(0)=-1$. **La tangente en l’origine a pour équation $Y=-x$.** Comme $y(x)+x\sim-x^2$, la courbe passe au-dessous de sa tangente des deux côtés de 0 au voisinage du point de contact.

### Question 5

Quand $x\to1^-$ ou $x\to1^+$, $y(x)\sim\sqrt2/(x-1)$. **La droite $x=1$ est asymptote verticale**, avec une branche à gauche qui descend vers $-\infty$ et une branche à droite qui monte vers $+\infty$ à l’approche du pôle.

À l’infini, le produit des développements de $(1-1/x)^{-1}$ et de $(1+1/x^2)^{1/2}$ donne

$$
y(x)=|x|\left(1+\frac1x+\frac{3}{2x^2}+O(|x|^{-3})\right).
$$

En $+\infty$, l’asymptote est **$Y=x+1$**. En $-\infty$, c’est **$Y=-x-1$**. Dans les deux cas l’écart de la courbe à son asymptote est équivalent à $3/(2|x|)>0$. La branche s’en approche par-dessus.

### Question 6

La branche gauche traverse l’origine avec la pente $-1$ et descend vers le pôle. La branche droite descend de $+\infty$ jusqu’au minimum, voisin de $(2{,}21\,;\,4{,}43)$, puis remonte vers l’asymptote oblique.

![Courbe de y, tangente à l’origine et trois asymptotes.](figures/variations-1980.svg)

## Deuxième partie

### Question 1.a

Posons $Q(t)=t^2-2t-1$. L’identité

$$
t^6+t^4-t^2-1=(t+2)t^3Q(t)+(6t^4+2t^3-t^2-1)
$$

donne $A(t)=t+2+B(t)$. Le reste a un degré inférieur à 5. **La partie entière de $A$ est $t+2$.**

### Question 1.b

Posons $r_-=1-\sqrt2$ et $r_+=1+\sqrt2$. On a $Q(t)=(t-r_-)(t-r_+)$ et le numérateur de $A$ se factorise en $(t^2-1)(t^2+1)^2$. Aucune simplification n’a lieu aux trois racines du dénominateur. **Le pôle 0 est triple, $r_-$ et $r_+$ sont simples.** La décomposition de $B$ a la forme

$$
B(t)=\frac{b_3}{t^3}+\frac{b_2}{t^2}+\frac{b_1}{t}
  +\frac{c_-}{t-r_-}+\frac{c_+}{t-r_+}.
$$

Celle de $A$ ajoute $t+2$ à cette même somme.

### Question 1.c

Une réduction au dénominateur $t^3Q(t)$ donne $B(t)-(1/t^3-2/t^2+6/t)=16/Q(t)$. Puisque $r_+-r_-=2\sqrt2$, on en déduit

$$
\boxed{B(t)=\frac{1}{t^3}-\frac2{t^2}+\frac6t
 +4\sqrt2\left(\frac1{t-r_+}-\frac1{t-r_-}\right),\qquad A(t)=t+2+B(t).}
$$

### Question 1.d

Une primitive sur chaque intervalle où $A$ est définie est

$$
\boxed{C(t)=\frac{t^2}{2}+2t-\frac1{2t^2}+\frac2t+6\ln|t|
+4\sqrt2\ln\left|\frac{t-r_+}{t-r_-}\right|.}
$$

### Question 2.a

La solution positive de $2z=t-1/t$ est $t=T(z)=z+\sqrt{z^2+1}$. L’application $t\mapsto z=(t^2-1)/(2t)$ est strictement croissante sur $]0,+\infty[$. On a $z-1=Q(t)/(2t)$, $\sqrt{z^2+1}=(t^2+1)/(2t)$ et $dz=(t^2+1)\,dt/(2t^2)$. Le produit transformé est donc

$$
\frac{z\sqrt{z^2+1}}{z-1}\,dz=
\frac{(t^2-1)(t^2+1)^2}{4t^3Q(t)}\,dt=\frac14 A(t)\,dt.
$$

Ainsi **$I(x)=\tfrac14\int_{T(a)}^{T(x)}A(t)\,dt$**. Les deux bornes sont supérieures à $T(1)=r_+$.

### Question 2.b

Sur $]r_+,+\infty[$, $C$ est dérivable et $C'=A$. Pour tout $a,x>1$,

$$
\boxed{I(x)=\tfrac14\left[C\bigl(x+\sqrt{x^2+1}\bigr)-C\bigl(a+\sqrt{a^2+1}\bigr)\right].}
$$

### Question 3

Pour $x\to1^+$, la fonction positive $y(x)$ est équivalente à $\sqrt2/(x-1)$. L’intégrale de ce dernier terme diverge logarithmiquement à la borne 1. Par comparaison, **$\int_1^2 y(x)\,dx$ diverge vers $+\infty$**.

### Question 4.a

Pour $x\ge x_0>2$, on a
$x\sqrt{x^2+1}>x^2>x^2-1=(x-1)(x+1)$, donc $y(x)>x+1$. On hachure la région comprise entre la droite et la courbe, depuis $x_0$ jusqu’à $m$. La figure donne le cas $m=4$.

![Région hachurée entre la courbe et son asymptote pour m égal à 4.](figures/aire-1980.svg)

On obtient **$J(m)=\int_{x_0}^m(y(x)-x-1)\,dx$**.

### Question 4.b

En $+\infty$, $y(x)-x-1\sim3/(2x)$. L’intégrande est positif, et $\int_{x_0}^{+\infty} dx/x$ diverge. **$J(m)\to+\infty$.**

### Question 4.c

Une primitive de $y(x)-x-1$ sur $]1,+\infty[$ est $H(x)=C(T(x))/4-x^2/2-x$. En utilisant $x_0\simeq2{,}2$ trouvé en I.2.d, on obtient $H(4)-H(2{,}2)\simeq1{,}3611$. Donc **$J(4)\simeq1{,}36$ unité d’aire** avec cette approximation de la borne.

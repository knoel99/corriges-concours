# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord jour 2 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b55d4dcd3e887818609a7ecfd17a9234f8ebba13#diff-31b6deeedcb98d1ecfc1d48fb9c71b77fc0426a41b700359c177c7ebff86e8a3) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices indépendants et obligatoires, chacun sur cinq points. La calculatrice en mode examen ou sans mémoire est autorisée. Les exercices portent, dans l’ordre, sur une fonction faisant intervenir l’exponentielle et un calcul d’aire, la géométrie dans l’espace, les probabilités et une suite récurrente.

## Exercice 1 — Partie A · Étude de la fonction $f$

### Q1

*1. Limites de $f$.*

#### Solution

Pour $x\leq 0$, le terme $x\mathrm{e}^{-x}$ est négatif ou nul, donc $f(x)\leq 2x-1$. Comme le majorant tend vers $-\infty$,

$$\boxed{\lim_{x\to-\infty} f(x)=-\infty}$$

Par croissance comparée,

$$\lim_{x\to+\infty}\frac{x}{\mathrm{e}^x}=0$$

Comme $x\mathrm{e}^{-x}$ est égal à ce quotient et que $2x-1$ tend vers $+\infty$,

$$\boxed{\lim_{x\to+\infty} f(x)=+\infty}$$

### Q2

*2. Calcul de $f'$.*

#### Solution

La dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$. La formule du produit donne, pour tout réel $x$,

$$f'(x)=\mathrm{e}^{-x}-x\mathrm{e}^{-x}+2$$

$$\boxed{f'(x)=2+(1-x)\mathrm{e}^{-x}}$$

### Q3

*3. Calcul de $f''$.*

#### Solution

En dérivant le produit $(1-x)\mathrm{e}^{-x}$, on obtient pour tout réel $x$

$$f''(x)=-\mathrm{e}^{-x}-(1-x)\mathrm{e}^{-x}$$

$$\boxed{f''(x)=(x-2)\mathrm{e}^{-x}}$$

### Q4

*4. Convexité de $f$.*

#### Solution

L’exponentielle est strictement positive, donc $f''(x)$ a le signe de $x-2$. La dérivée seconde est négative avant $2$, nulle en ce point et positive au-delà.

**La fonction $f$ est concave sur $]-\infty,2]$ et convexe sur $[2,+\infty[$.** Le changement de signe donne un point d’inflexion d’abscisse $2$ et d’ordonnée $3+2\mathrm{e}^{-2}$.

### Q5

*5. Variations de $f'$ et extremum.*

#### Solution

D’après le signe de $f''$, la fonction $f'$ décroît strictement jusqu’à $2$, puis croît strictement.

$$
\begin{array}{c|ccccc}
x & -\infty & & 2 & & +\infty \\
\hline
f''(x) & & - & 0 & + & \\
\hline
f'(x) & & \searrow & 2-\mathrm{e}^{-2} & \nearrow & {}
\end{array}
$$

En évaluant $f'$ en $2$, on obtient **le minimum $2-\mathrm{e}^{-2}$**.

### Q6

*6. Signe de $f'$ et variations de $f$.*

#### Solution

Le minimum de $f'$ est strictement positif puisque $\mathrm{e}^{-2}<1$. Ainsi, pour tout réel $x$, $f'(x)>0$. **La fonction $f$ est strictement croissante sur $\mathbb{R}$.**

### Q7

*7. Existence et encadrement du zéro de $f$.*

#### Solution

La fonction $f$ est continue sur $\mathbb{R}$. On a

$$f(0)=-1$$

$$f(1)=1+\mathrm{e}^{-1}$$

Ces valeurs étant de signes opposés, le théorème des valeurs intermédiaires assure l’existence d’un zéro $\alpha$ dans $]0,1[$. La stricte croissance de $f$ sur $\mathbb{R}$ assure son unicité.

À la calculatrice,

$$f(0{,}37)\approx -0{,}00443$$

$$f(0{,}38)\approx 0{,}01987$$

Les signes et la croissance de $f$ donnent **l’encadrement au centième**

$$\boxed{\alpha\in]0{,}37\,;0{,}38[}$$

### Q8

*8. Position de $C_f$ par rapport à $\Delta$.*

#### Solution

$$f(x)-(2x-1)=x\mathrm{e}^{-x}$$

Cette différence a le signe de $x$. **La courbe est en dessous de la droite pour $x<0$ et au-dessus pour $x>0$.** Elles se rencontrent **en $(0\,;-1)$**.

## Exercice 1 — Partie B · Calcul d’aire

### Q9

*1. Calcul de $I_n$ par intégration par parties.*

#### Solution

On dérive $x$ et on prend pour primitive de $\mathrm{e}^{-x}$ la fonction $x\mapsto-\mathrm{e}^{-x}$. L’intégration par parties donne

$$
\begin{aligned}
I_n&=\bigl[-x\mathrm{e}^{-x}\bigr]_1^n+\int_1^n\mathrm{e}^{-x}\,\mathrm{d}x\\
   &=\bigl[-(x+1)\mathrm{e}^{-x}\bigr]_1^n
\end{aligned}
$$

$$\boxed{I_n=2\mathrm{e}^{-1}-(n+1)\mathrm{e}^{-n}}$$

### Q10

*2. a. Aire de $D_n$.*

#### Solution

Pour $n>1$, sur $[1,n]$, la courbe $C_f$ est au-dessus de $\Delta$. L’aire vaut donc, en unités d’aire,

$$\operatorname{Aire}(D_n)=\int_1^n\bigl(f(x)-(2x-1)\bigr)\,\mathrm{d}x$$

L’intégrande est $x\mathrm{e}^{-x}$. Pour $n=1$, le domaine se réduit à un segment et les deux membres valent zéro. Dans tous les cas,

$$\boxed{\operatorname{Aire}(D_n)=I_n}$$

### Q11

*2. b. Limite de l’aire.*

#### Solution

Le terme $(n+1)\mathrm{e}^{-n}$ tend vers zéro, car $n\mathrm{e}^{-n}$ tend vers zéro par croissance comparée et $\mathrm{e}^{-n}$ tend vers zéro. Ainsi, en unités d’aire,

$$\boxed{\lim_{n\to+\infty}\operatorname{Aire}(D_n)=\frac{2}{\mathrm{e}}}$$

## Exercice 2

L’énoncé laisse ouverte la nature du repère. Les réponses aux affirmations 2 et 4, qui portent sur l’orthogonalité, supposent un repère orthonormé.

### Q12

*1. Parallélisme de $D$ et $D'$.*

#### Solution

La droite $D$ a pour vecteur directeur $\vec d$ et la droite $D'$ a pour vecteur directeur $\vec d'$ donnés par

$$\vec d=\begin{pmatrix}-1\\3\\4\end{pmatrix}$$

$$\vec d'=\begin{pmatrix}2\\-6\\-8\end{pmatrix}$$

On a $\vec d'=-2\vec d$. Les deux vecteurs directeurs sont colinéaires. Le point de $D'$ obtenu avec un paramètre nul a pour coordonnées $(2\,;4\,;9)$. Sur $D$, le point d’abscisse $2$ a pour ordonnée $1$, donc les deux droites sont distinctes. **L’affirmation est vraie.**

### Q13

*2. Orthogonalité de $D$ et du plan $(ABC)$.*

#### Solution

Les trois points, non alignés, ont tous pour ordonnée $3$. Leur plan a donc pour équation $y=3$. Dans le repère supposé orthonormé, $\vec{\jmath}$ est normal à ce plan. Le vecteur directeur $\vec d$ de $D$, dont la première coordonnée vaut $-1$, ne lui est pas colinéaire. **Sous cette hypothèse, l’affirmation est fausse.**

### Q14

*3. Intersection de $D$ et de $\Delta$.*

#### Solution

Pour un point commun, l’égalité des ordonnées impose $-2+3t=1-3t'$, d’où $t'=1-t$. L’égalité des abscisses devient

$$3-t=-4+2(1-t)$$

On en déduit $t=-5$, puis $t'=6$. Les cotes correspondantes sont

$$z_D(-5)=1+4(-5)$$

$$z_{\Delta}(6)=2+6$$

Elles valent respectivement $-19$ et $8$. Les trois égalités de coordonnées ne peuvent donc être satisfaites ensemble. **L’affirmation est fausse.**

### Q15

*4. Projection orthogonale de $E$ sur $P$.*

#### Solution

Les coordonnées de $F$ vérifient l’équation de $P$, car

$$2(-3)-3(-3)+3-6=0$$

La différence des coordonnées de $F$ et de $E$ donne

$$\overrightarrow{EF}=\begin{pmatrix}2\\-3\\1\end{pmatrix}$$

Dans le repère supposé orthonormé, les coefficients des variables dans l’équation de $P$ donnent les coordonnées d’un vecteur normal. Il s’agit précisément de $\overrightarrow{EF}$. Puisque $F\in P$ et que $(EF)$ est perpendiculaire à $P$, **l’affirmation est vraie sous cette hypothèse**.

### Q16

*5. Parallélisme de $P'$ et de $D$ selon $a$.*

#### Solution

On note $L_a(t)$ le membre de gauche de l’équation de $P'$ évalué au point de $D$ de paramètre $t$.

$$
\begin{aligned}
L_a(t)&=-3(3-t)+(-2+3t)-a^2(1+4t)+3\\
      &=(6-4a^2)t-8-a^2
\end{aligned}
$$

Si le coefficient de $t$ est non nul, l’expression s’annule pour exactement une valeur de $t$ et la droite coupe le plan. Si le coefficient est nul, la constante $-8-a^2$ étant non nulle, la droite et le plan sont strictement parallèles. La condition est donc $6-4a^2=0$, soit $a^2=\frac32$. **L’affirmation est fausse. Il y a deux valeurs distinctes.**

$$\boxed{a\in\left\{-\sqrt{\frac32},\,\sqrt{\frac32}\right\}}$$

## Exercice 3

On reprend les notations $C$ pour la contamination et $V$ pour la vaccination. Les probabilités sont données au dix-millième.

### Q17

*1. Probabilités données par l’énoncé.*

#### Solution

$$\boxed{P(C)=0{,}0200}$$

$$\boxed{P(V)=0{,}9000}$$

$$\boxed{P_C(V)=0{,}6200}$$

### Q18

*2. a. Probabilité de $C\cap V$.*

#### Solution

$$P(C\cap V)=P(C)P_C(V)$$

$$\boxed{P(C\cap V)=0{,}0124}$$

### Q19

*2. b. Probabilité de $\overline{C}\cap V$.*

#### Solution

Les événements $C\cap V$ et $\overline{C}\cap V$ sont disjoints et leur réunion est $V$. Donc

$$
\begin{aligned}
P(\overline{C}\cap V)&=P(V)-P(C\cap V)\\
                    &=0{,}9000-0{,}0124
\end{aligned}
$$

$$\boxed{P(\overline{C}\cap V)=0{,}8876}$$

### Q20

*3. Arbre des probabilités.*

#### Solution

Au premier niveau, $P(\overline{C})=1-P(C)$. Sous $C$, la branche de $\overline{V}$ porte le complément de $P_C(V)$ à $1$.

Pour la branche de $V$ sous $\overline{C}$,

$$P_{\overline{C}}(V)=\frac{P(\overline{C}\cap V)}{P(\overline{C})}$$

$$P_{\overline{C}}(V)=\frac{0{,}8876}{0{,}9800}$$

La dernière branche se calcule par complément à $1$. L’arbre complété est

```text
Tirage
|-- 0,0200 --> C
|   |-- 0,6200 --> V
|   `-- 0,3800 --> non V
`-- 0,9800 --> non C
    |-- 0,9057 --> V
    `-- 0,0943 --> non V
```

### Q21

*4. Calcul et interprétation de $P_V(C)$.*

#### Solution

$$
\begin{aligned}
P_V(C)&=\frac{P(C\cap V)}{P(V)}\\
      &=\frac{0{,}0124}{0{,}9000}
\end{aligned}
$$

$$\boxed{P_V(C)\approx 0{,}0138}$$

**Environ $1{,}38\,\%$ des personnes vaccinées ont été contaminées.**

### Q22

*5. a. Comparaison des effectifs parmi les personnes non contaminées.*

#### Solution

La part de la population à la fois non contaminée et non vaccinée est

$$
\begin{aligned}
P(\overline{C}\cap\overline{V})&=P(\overline{C})-P(\overline{C}\cap V)\\
                             &=0{,}0924
\end{aligned}
$$

Dans le groupe des personnes non contaminées, le rapport des effectifs des vaccinés aux non-vaccinés est celui des parts correspondantes dans la population.

$$\frac{P(\overline{C}\cap V)}{P(\overline{C}\cap\overline{V})}=\frac{0{,}8876}{0{,}0924}$$

Ce rapport vaut environ $9{,}6061$. **L’affirmation est fausse.**

### Q23

*5. b. Part de personnes non contaminées parmi les vaccinés.*

#### Solution

$$
\begin{aligned}
P_V(\overline{C})&=1-P_V(C)\\
                 &=1-\frac{0{,}0124}{0{,}9000}
\end{aligned}
$$

Cette probabilité s’arrondit à $0{,}9862$, soit $98{,}62\,\%$, au-delà de $98\,\%$. **L’affirmation est vraie.**

### Q24

*6. a. Loi de $X$.*

#### Solution

Chaque tirage constitue une épreuve de Bernoulli dont le succès est la contamination, de probabilité $0{,}02$. Le modèle avec remise rend les vingt tirages indépendants. Comme $X$ compte les succès,

$$\boxed{X\sim\mathcal{B}(20\,;0{,}02)}$$

### Q25

*6. b. Probabilité d’avoir exactement quatre personnes contaminées.*

#### Solution

Pour la loi binomiale de paramètres $20$ et $p=0{,}02$, la formule donne

$$
\begin{aligned}
P(X=4)&=\binom{20}{4}p^4(1-p)^{16}\\
      &=\binom{20}{4}(0{,}02)^4(0{,}98)^{16}
\end{aligned}
$$

$$\boxed{P(X=4)\approx 0{,}0006}$$

## Exercice 4 — Partie A · Conjecture

### Q26

*1. Tableau des premières valeurs de $u_n$.*

#### Solution

$$
\begin{array}{c|cccccc}
n & 0 & 1 & 2 & 3 & 4 & 5 \\
\hline
u_n & 0 & \frac12 & \frac12 & \frac38 & \frac14 & \frac{5}{32}
\end{array}
$$

### Q27

*2. Limite conjecturée.*

#### Solution

Les derniers termes calculés diminuent et restent positifs. **On conjecture que la limite de $(u_n)$ est $0$.**

## Exercice 4 — Partie B · Étude d’une suite auxiliaire

### Q28

*1. Calcul de $w_0$.*

#### Solution

$$w_0=u_1-\tfrac12 u_0$$

Comme $u_1=\frac12$ et $u_0=0$,

$$\boxed{w_0=\frac12}$$

### Q29

*2. Caractère géométrique de $(w_n)$.*

#### Solution

Pour tout entier naturel $n$, la récurrence définissant $(u_n)$ donne

$$
\begin{aligned}
w_{n+1}&=u_{n+2}-\tfrac12 u_{n+1}\\
       &=\tfrac12 u_{n+1}-\tfrac14 u_n\\
       &=\tfrac12\bigl(u_{n+1}-\tfrac12 u_n\bigr)\\
       &=\tfrac12 w_n
\end{aligned}
$$

**La suite $(w_n)$ est géométrique de raison $\frac12$.**

### Q30

*3. Expression de $w_n$ en fonction de $n$.*

#### Solution

Une suite géométrique de raison $\frac12$ et de premier terme $w_0$ vérifie

$$w_n=w_0\left(\frac12\right)^n$$

Avec la valeur de $w_0$, on obtient pour tout entier naturel $n$

$$\boxed{w_n=\left(\frac12\right)^{n+1}}$$

### Q31

*4. Relation entre $u_{n+1}$ et $u_n$.*

#### Solution

La définition de $w_n$ donne $u_{n+1}=w_n+\frac12u_n$. En remplaçant $w_n$, on obtient

$$\boxed{u_{n+1}=\left(\frac12\right)^{n+1}+\frac12u_n}$$

### Q32

*5. Expression de $u_n$ par récurrence.*

#### Solution

Au rang $0$, on a $u_0=0$ et $0\left(\frac12\right)^0=0$. La propriété est initialisée.

Soit $n$ un entier naturel et supposons que $u_n=n\left(\frac12\right)^n$. Par la relation précédente,

$$
\begin{aligned}
u_{n+1}&=\left(\frac12\right)^{n+1}+\frac12n\left(\frac12\right)^n\\
       &=(n+1)\left(\frac12\right)^{n+1}
\end{aligned}
$$

La propriété est donc héréditaire. Par récurrence, pour tout entier naturel $n$,

$$\boxed{u_n=n\left(\frac12\right)^n}$$

## Exercice 4 — Partie C · Étude de la suite $(u_n)$

### Q33

*1. Décroissance à partir du rang $1$.*

#### Solution

Pour tout $n\geq 1$,

$$
\begin{aligned}
u_{n+1}-u_n&=(n+1)\left(\frac12\right)^{n+1}-n\left(\frac12\right)^n\\
           &=(1-n)\left(\frac12\right)^{n+1}
\end{aligned}
$$

La puissance est positive et $1-n\leq 0$, donc $u_{n+1}\leq u_n$. **La suite est décroissante à partir du rang $1$.** L’égalité a lieu pour $n=1$.

### Q34

*2. Convergence de $(u_n)$.*

#### Solution

La formule de $u_n$ montre que $u_n\geq 0$ pour tout entier naturel $n$. La suite est décroissante à partir du rang $1$ et minorée par zéro. **Elle converge par le théorème de convergence des suites monotones.**

### Q35

*3. Calcul de la limite.*

#### Solution

La limite $\ell$ vérifie l’équation admise

$$\ell=\ell-\frac14\ell$$

Il vient $\frac14\ell=0$, donc

$$\boxed{\lim_{n\to+\infty}u_n=0}$$

## Bilan

Le signe de $x\mathrm{e}^{-x}$ détermine la position de la courbe et permet d’exprimer l’aire par une intégrale. En géométrie, les coordonnées permettent de distinguer appartenance et direction. L’arbre organise les conditionnements, tandis que la suite auxiliaire ramène la récurrence à une relation entre deux termes successifs.

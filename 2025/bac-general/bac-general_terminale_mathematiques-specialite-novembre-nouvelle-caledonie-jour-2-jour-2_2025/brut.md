# Bac général Terminale — Mathématiques (spécialité) — Nouvelle-Calédonie, novembre 2025, jour 2 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0cfb2a47db8acd9c1232b73aba53038c4b1bfe8f#diff-03fd362b950fffe5feaddc276643016655085c809d7fc16beea96defcd1c26d9) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices. Le premier porte sur la géométrie dans l’espace et le dénombrement. Le deuxième calcule des aires dans un carré, puis les utilise dans deux jeux de probabilités. Le troisième étudie une suite définie par récurrence. Le dernier utilise l’étude d’une fonction logarithmique pour minimiser une distance.

## Exercice 1 (4 points)

On adopte le repère orthonormé $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$.

### Q1

#### Solution

Avec $A(0\,;0\,;0)$, $C(1\,;1\,;0)$ et $H(0\,;1\,;1)$, on obtient

$$
\begin{aligned}
HA^2 &= 0^2+1^2+1^2 \\
AC^2 &= 1^2+1^2+0^2 \\
CH^2 &= (-1)^2+0^2+1^2
\end{aligned}
$$

Chaque côté a donc pour longueur $\sqrt{2}$. **L’affirmation 1 est fausse. Le triangle $HAC$ est équilatéral.**

### Q2

#### Solution

On a $D(0\,;1\,;0)$ et $F(1\,;0\,;1)$. Comme $\overrightarrow{FI}=\frac13\overrightarrow{FB}$, le point $I$ a pour coordonnées $\left(1\,;0\,;\frac23\right)$.

Un point de $(HF)$ a pour coordonnées $(t\,;1-t\,;1)$ pour un réel $t$. Un point de $(DI)$ a pour coordonnées $\left(s\,;1-s\,;\frac23s\right)$ pour un réel $s$.

L’égalité des abscisses impose $t=s$. L’égalité des cotes impose $\frac23s=1$, ce qui donne $s=\frac32$. Les ordonnées coïncident alors.

**L’affirmation 2 est vraie. Les droites se coupent en $\left(\frac32\,;-\frac12\,;1\right)$.**

### Q3

#### Solution

On a $\sin(\pi-\alpha)=\sin(\alpha)$ et $\sin(-\alpha)=-\sin(\alpha)$. Ainsi,

$$
\vec u=\sin(\alpha)\begin{pmatrix}1\\1\\-1\end{pmatrix}
$$

Le vecteur $\overrightarrow{AC}$, de coordonnées $(1\,;1\,;0)$, est une direction du plan $(FAC)$. On calcule

$$
\vec u\cdot\overrightarrow{AC}=2\sin(\alpha)
$$

Ce produit scalaire est strictement positif pour $\alpha\in]0\,;\pi[$. **L’affirmation 3 est fausse.**

### Q4

#### Solution

Un segment est déterminé par une paire non ordonnée de sommets distincts. Il y a huit choix pour le premier sommet et sept pour le second. Il faut diviser par deux puisque chaque segment est compté dans les deux sens.

$$
\begin{aligned}
N &= \frac{8\times 7}{2} \\
  &= \boxed{28}
\end{aligned}
$$

**L’affirmation 4 est fausse.**

## Exercice 2 (6 points) — Partie A

### Aires des trois zones

#### Solution

Sur $[0\,;1]$, la parabole $y=x^2$ est sous la diagonale $y=x$. On note $A_i$ l’aire de la zone $i$, en unités d’aire.

La zone 1 est le triangle situé au-dessus de la diagonale. Sa base et sa hauteur valent une unité.

$$
\boxed{A_1=\frac12}
$$

La zone 2 est la région comprise entre l’axe des abscisses et la parabole.

$$
\begin{aligned}
A_2 &= \int_0^1 x^2\,\mathrm{d}x \\
    &= \left[\frac{x^3}{3}\right]_0^1 \\
    &= \boxed{\frac13}
\end{aligned}
$$

La zone 3 est comprise entre la diagonale et la parabole.

$$
\begin{aligned}
A_3 &= \int_0^1 (x-x^2)\,\mathrm{d}x \\
    &= \left[\frac{x^2}{2}-\frac{x^3}{3}\right]_0^1 \\
    &= \boxed{\frac16}
\end{aligned}
$$

## Exercice 2 — Partie B — Un premier jeu

### Q1

#### Solution

L’arbre pondéré utilise les événements $T$ et $G$ et leurs complémentaires, notés « non T » et « non G ».

```text
Départ
├── T (1/6)
│   ├── G (1/2)
│   └── non G (1/2)
└── non T (5/6)
    ├── G (1/6)
    └── non G (5/6)
```

Les deux branches issues de $T$ correspondent à pile et face. Celles issues de $\overline T$ distinguent la face 6 des cinq autres faces du dé.

### Q2

#### Solution

Les événements $T$ et $\overline T$ forment une partition. D’après la formule des probabilités totales,

$$
\begin{aligned}
P(G) &= P(T)P_T(G)+P(\overline T)P_{\overline T}(G) \\
     &= \frac16\times\frac12+\frac56\times\frac16 \\
     &= \frac{1}{12}+\frac{5}{36} \\
     &= \boxed{\frac29}
\end{aligned}
$$

### Q3

#### Solution

L’arbre donne $P(T\cap G)=\frac16\times\frac12$. Puisque $P(G)>0$, on a

$$
\begin{aligned}
P_G(T) &= \frac{P(T\cap G)}{P(G)} \\
       &= \frac{1/12}{2/9} \\
       &= \boxed{\frac38}
\end{aligned}
$$

## Exercice 2 — Partie C — Un second jeu

### Q1.a

#### Solution

La loi du gain $X_1$ est donnée par les aires des zones.

| Gain $k$ en euros | $1$ | $2$ | $3$ |
| --- | --- | --- | --- |
| $P(X_1=k)$ | $\frac12$ | $\frac13$ | $\frac16$ |

L’espérance, en euros, vaut

$$
\begin{aligned}
E(X_1) &= 1\times\frac12+2\times\frac13+3\times\frac16 \\
       &= \boxed{\frac53}
\end{aligned}
$$

### Q1.b

#### Solution

On calcule

$$
\begin{aligned}
E(X_1^2) &= 1^2\times\frac12+2^2\times\frac13+3^2\times\frac16 \\
         &= \frac{10}{3}
\end{aligned}
$$

La variance vaut donc

$$
\begin{aligned}
V(X_1) &= E(X_1^2)-[E(X_1)]^2 \\
       &= \frac{10}{3}-\left(\frac53\right)^2 \\
       &= \boxed{\frac59}
\end{aligned}
$$

### Q2.a

#### Solution

Comme chaque gain est au plus égal à trois euros, le total vaut neuf euros exactement lorsque chaque joueur touche la zone 3. Les trois parties sont indépendantes, donc

$$
\begin{aligned}
P(Y=9) &= P(X_1=3)P(X_2=3)P(X_3=3) \\
       &= \left(\frac16\right)^3 \\
       &= \boxed{\frac{1}{216}}
\end{aligned}
$$

### Q2.b

#### Solution

Les trois gains ont la même loi. Par linéarité de l’espérance, la somme des gains a pour espérance, en euros,

$$
\begin{aligned}
E(Y) &= E(X_1)+E(X_2)+E(X_3) \\
     &= 3\times\frac53 \\
     &= \boxed{5}
\end{aligned}
$$

### Q2.c

#### Solution

Les gains sont indépendants et ont la même variance, donc

$$
\begin{aligned}
V(Y) &= V(X_1)+V(X_2)+V(X_3) \\
     &= 3\times\frac59 \\
     &= \boxed{\frac53}
\end{aligned}
$$

## Exercice 3 (5 points)

On utilise la fonction $f(x)=\ln(\mathrm{e}^{x/2}+2)$ et la suite définie par $u_0=\ln(9)$ et $u_{n+1}=f(u_n)$.

### Q1

#### Solution

Pour tout réel $x$, la dérivée est

$$
f'(x)=\frac{\mathrm{e}^{x/2}}{2(\mathrm{e}^{x/2}+2)}
$$

Le numérateur et le dénominateur sont strictement positifs. **La fonction $f$ est strictement croissante sur $\mathbb R$.**

### Q2

#### Solution

On a $\mathrm{e}^{\ln(2)}=2$ et $\ln(4)=2\ln(2)$. Par substitution,

$$
\begin{aligned}
f(2\ln(2)) &= \ln\bigl(\mathrm{e}^{\ln(2)}+2\bigr) \\
           &= \ln(4) \\
           &= \boxed{2\ln(2)}
\end{aligned}
$$

### Q3

#### Solution

Comme $\frac{\ln(9)}{2}=\ln(3)$, on a

$$
\begin{aligned}
u_1 &= f(u_0) \\
    &= \ln\bigl(\mathrm{e}^{\ln(3)}+2\bigr) \\
    &= \boxed{\ln(5)}
\end{aligned}
$$

### Q4

#### Solution

On démontre par récurrence les deux inégalités $2\ln(2)\le u_{n+1}$ et $u_{n+1}\le u_n$.

Au rang zéro, les quantités à comparer sont $\ln(4)$, $\ln(5)$ et $\ln(9)$ dans cet ordre. Les deux inégalités découlent de la croissance du logarithme.

Supposons les deux inégalités vraies au rang $n$. Comme $f$ est croissante,

$$
\begin{aligned}
f(2\ln(2)) &\le f(u_{n+1}) \\
f(u_{n+1}) &\le f(u_n)
\end{aligned}
$$

On sait que $f(2\ln(2))=2\ln(2)$. La relation de récurrence donne donc

$$
\begin{aligned}
2\ln(2) &\le u_{n+2} \\
u_{n+2} &\le u_{n+1}
\end{aligned}
$$

**La propriété est ainsi vraie pour tout entier naturel $n$.**

### Q5

#### Solution

D’après Q4, la suite est décroissante et tous les termes à partir de $u_1$ sont minorés par $2\ln(2)$. Comme $u_0\ge u_1$, le minorant vaut aussi pour $u_0$. **La suite $(u_n)$ converge, puisqu’elle est décroissante et minorée.**

### Q6.a

#### Solution

On factorise le trinôme.

$$
X^2-X-2=(X-2)(X+1)
$$

Les solutions réelles sont **$-1$ et $2$**.

### Q6.b

#### Solution

Avec $X=\mathrm{e}^{x/2}$, on a $X^2=\mathrm{e}^{x}$ et l’équation devient $X^2-X-2=0$. L’exponentielle est strictement positive, si bien que $X=2$ est la seule possibilité. En prenant le logarithme, on obtient $\frac{x}{2}=\ln(2)$.

$$
\boxed{\mathcal S=\{2\ln(2)\}}
$$

### Q6.c

#### Solution

Par injectivité de l’exponentielle, l’équation $f(x)=x$ équivaut à

$$
\mathrm{e}^{x/2}+2=\mathrm{e}^{x}
$$

Après transposition, on retrouve l’équation de Q6.b. **La seule solution est $2\ln(2)$.**

### Q6.d

#### Solution

Soit $\ell$ la limite de la suite. La suite décalée $(u_{n+1})$ a la même limite. Comme $f$ est continue, la relation $u_{n+1}=f(u_n)$ donne $\ell=f(\ell)$. En appliquant Q6.c,

$$
\boxed{\lim_{n\to+\infty}u_n=2\ln(2)}
$$

## Exercice 4 (5 points)

Dans cet exercice, $f(x)=1+\frac{\ln(x)}{x^2}$ pour $x>0$.

### Q1

#### Solution

À droite de zéro, $\ln(x)$ tend vers $-\infty$. Le facteur $\frac1{x^2}$ tend vers $+\infty$, donc leur produit tend vers $-\infty$.

$$
\boxed{\lim_{x\to0^+}f(x)=-\infty}
$$

Par croissance comparée, $\frac{\ln(x)}{x^2}$ tend vers $0$ en $+\infty$.

$$
\boxed{\lim_{x\to+\infty}f(x)=1}
$$

La courbe $\mathcal C_f$ admet **l’asymptote verticale $x=0$** et **l’asymptote horizontale $y=1$**.

### Q2

#### Solution

En dérivant le quotient, pour tout $x>0$ on trouve

$$
\begin{aligned}
f'(x) &= \frac{\frac{1}{x}\,x^2-2x\ln(x)}{x^4} \\
      &= \boxed{\frac{1-2\ln(x)}{x^3}}
\end{aligned}
$$

### Q3

#### Solution

Pour $x>0$, le signe de $f'(x)$ est celui de $1-2\ln(x)$. Ce numérateur s’annule en $\sqrt{\mathrm{e}}$. Par croissance du logarithme, il est positif avant ce point et négatif après.

$$
f\bigl(\sqrt{\mathrm{e}}\bigr)=1+\frac{1}{2\mathrm{e}}
$$

| $x$ | $0$ | | $\sqrt{\mathrm{e}}$ | | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $1+\frac{1}{2\mathrm{e}}$ | $\searrow$ | $1$ |

### Q4.a

#### Solution

Sur $]0\,;1]$, $f$ est continue et strictement croissante, puisque $1<\sqrt{\mathrm{e}}$.

La limite à droite de zéro assure l’existence de $a\in]0\,;1[$ tel que $f(a)<0$. Comme $f(1)=1$, le théorème des valeurs intermédiaires donne une solution dans $]a\,;1[$. La stricte croissance assure son unicité sur $]0\,;1]$.

Pour $x\ge1$, le logarithme est positif ou nul et $f(x)\ge1$. **L’équation $f(x)=0$ admet donc une unique solution $\alpha$ sur $]0\,;+\infty[$.**

### Q4.b

#### Solution

À la calculatrice,

$$
f(0{,}65)\approx -0{,}0196
$$

$$
f(0{,}66)\approx 0{,}0461
$$

Par continuité et unicité du zéro, $\alpha$ est entre ces deux abscisses, dont la différence vaut $0{,}01$. Ainsi,

$$
\boxed{\alpha\in]0{,}65\,;0{,}66[}
$$

### Q4.c

#### Solution

Sur $]0\,;1]$, la fonction est strictement croissante. Le signe de $f(x)$ y est donné par la position de $x$ par rapport à $\alpha$. Pour $x>1$, on a $f(x)\ge1$.

- **$f(x)<0$** sur $]0\,;\alpha[$.
- **$f(\alpha)=0$.**
- **$f(x)>0$** sur $]\alpha\,;+\infty[$.

### Q5.a

#### Solution

Le point $M$ a pour coordonnées $(x\,;\ln(x))$. Dans le repère orthonormé, la distance au carré vaut

$$
\boxed{OM^2=x^2+\bigl(\ln(x)\bigr)^2}
$$

### Q5.b

#### Solution

On pose $h(x)=x^2+(\ln(x))^2$ pour $x>0$. Alors

$$
\begin{aligned}
h'(x) &= 2x+\frac{2\ln(x)}{x} \\
      &= 2x\left(1+\frac{\ln(x)}{x^2}\right) \\
      &= 2xf(x)
\end{aligned}
$$

Comme $2x>0$, $h'$ a le signe de $f$. Ainsi, $h$ est strictement décroissante sur $]0\,;\alpha]$ et strictement croissante sur $[\alpha\,;+\infty[$.

**Le carré de la distance $OM$ atteint son minimum en $x=\alpha$.**

### Q5.c

#### Solution

La racine carrée est croissante sur $[0\,;+\infty[$. La distance $OM$ est donc minimale pour la même abscisse que $OM^2$. Comme $f(\alpha)=0$, on a $\ln(\alpha)=-\alpha^2$. Puisque $\alpha>0$,

$$
\begin{aligned}
d &= \sqrt{\alpha^2+\bigl(\ln(\alpha)\bigr)^2} \\
  &= \sqrt{\alpha^2+\alpha^4} \\
  &= \boxed{\alpha\sqrt{1+\alpha^2}}
\end{aligned}
$$

## Bilan

Dans l’exercice 3, la convergence établie par monotonie permet d’identifier la limite grâce à une équation de point fixe. Dans l’exercice 4, le signe de la dérivée du carré de la distance permet de passer de l’unique zéro de $f$ au minimum global.

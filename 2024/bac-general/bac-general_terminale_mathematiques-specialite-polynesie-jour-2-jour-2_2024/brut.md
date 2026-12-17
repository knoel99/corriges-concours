# Bac général Terminale — Mathématiques (spécialité) — Polynésie, jour 2, session 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5fafd0ffc7a7f006f42a120e7d28209cb456bf1c#diff-e40f76712019011ab425bccf5f4e8df6273285c831d5af311d64581e9aeb0bfd) |

## Présentation du sujet

Cette épreuve de quatre heures comporte quatre exercices indépendants. Le premier porte sur les probabilités conditionnelles et la loi binomiale. Le deuxième est un QCM sur les équations différentielles, les intégrales et le dénombrement. Le troisième étudie une suite définie par récurrence. Le quatrième applique la géométrie de l’espace à un spectacle de drones.

## Exercice 1 — 4 points

### Q1

#### Solution

Le sondage donne $P(J)=\frac35$ et $P_J(S)=\frac89$. Par la formule des probabilités conditionnelles,

$$
P(J\cap S)=\frac35\times\frac89
$$

$$
\boxed{P(J\cap S)=\frac{8}{15}}
$$

### Q2.a

#### Solution

Les événements $J$ et $\overline{J}$ partitionnent la population. La formule des probabilités totales donne $P(S)=P(J\cap S)+P(\overline{J}\cap S)$. Ainsi,

$$
P(\overline{J}\cap S)=\frac23-\frac{8}{15}
$$

$$
\boxed{P(\overline{J}\cap S)=\frac{2}{15}}
$$

### Q2.b

#### Solution

On a $P(\overline{J})=1-P(J)$, soit $\frac25$. D’où

$$
P_{\overline{J}}(S)=\frac{P(\overline{J}\cap S)}{P(\overline{J})}
$$

$$
\boxed{P_{\overline{J}}(S)=\frac13}
$$

### Q3.a

#### Solution

Le tirage avec remise donne 30 épreuves de Bernoulli indépendantes, de même probabilité de succès $\frac23$. Un succès correspond au choix d’une personne qui déclare pratiquer une activité sportive régulière. Comme $X$ compte les succès,

$$
\boxed{X\sim\mathcal{B}\left(30,\frac23\right)}
$$

### Q3.b

#### Solution

$$
P(X=16)=\binom{30}{16}\left(\frac23\right)^{16}\left(\frac13\right)^{14}
$$

$$
\boxed{P(X=16)\approx 0{,}046}
$$

### Q3.c

#### Solution

La dépense est de $380X$ euros. Acheter 26 places coûte $9\,880$ euros et en acheter 27 coûte $10\,260$ euros. Le budget de $10\,000$ euros est donc insuffisant à partir de 27 places.

$$
P(X\ge 27)=1-P(X\le 26)
$$

En calculant le cumul de la loi binomiale jusqu’à 26, on trouve

$$
\boxed{P(X\ge 27)\approx 0{,}003}
$$

## Exercice 2 — 5 points

### Q1

#### Solution

Les solutions de $y'=-3y+7$ s’écrivent $x\mapsto Ce^{-3x}+\frac73$, avec $C\in\mathbb R$. La condition initiale impose $C+\frac73=1$, d’où $C=-\frac43$. **Réponse B.**

### Q2

#### Solution

En lisant la courbe sur le quadrillage de la page 3, on peut encadrer $f$ sur quatre intervalles de longueur 1.

- Sur $[1;2]$, on lit $2{,}5\le f(x)\le 3{,}6$.
- Sur $[2;3]$, on lit $1{,}5\le f(x)\le 3{,}2$.
- Sur $[3;4]$, on lit $0{,}8\le f(x)\le 2$.
- Sur $[4;5]$, on lit $0{,}5\le f(x)\le 1{,}1$.

En intégrant ces bornes sur chaque intervalle et en additionnant, on obtient $5{,}3\le I\le 9{,}9$. **Réponse C ($5\le I\le 10$).**

### Q3

#### Solution

$$
\int_0^2 g'(x)\,\mathrm dx=g(2)-g(0)
$$

Or $g(0)=0$ et $g(2)=4\ln 8$. L’intégrale vaut donc environ $8{,}3$ au dixième. **Réponse B.**

### Q4

#### Solution

Un groupe est un ensemble de 5 élèves parmi 31. Il y a $\binom{31}{5}$ groupes possibles. **Réponse D.**

### Q5

#### Solution

On choisit 3 élèves parmi les 20 qui ont choisi la SES, puis 2 parmi les 11 autres. Le nombre de groupes est $\binom{20}{3}\binom{11}{2}$. **Réponse A.**

## Exercice 3 — 6 points

### Q1.a

#### Solution

La relation de récurrence donne $u_1=8-\ln 2$, puis $u_2=u_1-\ln(u_1/4)$. Au centième,

$$
\boxed{u_1\approx 7{,}31}
$$

$$
\boxed{u_2\approx 6{,}70}
$$

### Q1.b

#### Solution

À chaque passage dans la boucle, le terme courant est ajouté à `S` avant que `u` soit mis à jour. Pour `k = 10`, la fonction renvoie **la somme des dix premiers termes**, de $u_0$ à $u_9$.

### Q1.c

#### Solution

Pour un entier $k\ge 1$, la moyenne est obtenue en divisant la somme par $k$.

```python
from math import log


def mystere(k):
    u = 8
    S = 0
    for _ in range(k):
        S = S + u
        u = u - log(u / 4)
    return S / k
```

### Q2

#### Solution

Pour tout $x>0$, en dérivant le logarithme, on obtient

$$
f'(x)=\frac{x-1}{x}
$$

Le dénominateur est positif. Le signe de la dérivée est donc celui de $x-1$. Ainsi, $f$ est strictement décroissante sur $]0;1]$ et strictement croissante sur $[1;+\infty[$.

$$
\begin{array}{c|ccccc}
x & 0 & & 1 & & +\infty \\
\hline
f'(x) & & - & 0 & + & \\
\hline
f(x) & & \searrow & 1+\ln 4 & \nearrow &
\end{array}
$$

Le minimum est atteint en $1$. En évaluant $1-\ln(\frac14)$, on obtient

$$
\boxed{f(1)=1+\ln 4}
$$

### Q3.a

#### Solution

Pour l’initialisation, $u_1=f(8)$ est supérieur ou égal au minimum $1+\ln 4$, donc $u_1\ge 1$. Comme $\ln 2>0$, on a $u_1\le u_0$.

Supposons $1\le u_{n+1}\le u_n$ pour un entier $n$. Les deux termes appartiennent à $[1;+\infty[$, où $f$ est croissante. On a donc $f(u_{n+1})\le f(u_n)$, soit $u_{n+2}\le u_{n+1}$. De plus, $u_{n+2}=f(u_{n+1})$ est supérieur ou égal au minimum de $f$, qui est supérieur à $1$.

**Par récurrence, $1\le u_{n+1}\le u_n$ pour tout $n\in\mathbb N$.**

### Q3.b

#### Solution

L’encadrement précédent montre que $(u_n)$ est décroissante et que ses termes d’indice au moins $1$ sont minorés par $1$. Comme $u_0=8$, la suite entière est minorée par $1$. D’après le théorème de convergence des suites monotones, **$(u_n)$ converge vers une limite réelle $\ell$, avec $\ell\ge 1$.**

### Q3.c

#### Solution

Pour $x>0$, l’équation $f(x)=x$ équivaut à $\ln(x/4)=0$. Puisque le logarithme népérien s’annule uniquement en $1$, il faut et il suffit que $x/4=1$. **L’unique solution est $x=4$.**

### Q3.d

#### Solution

Comme $\ell\ge 1$, la fonction $f$ est continue en $\ell$. En passant à la limite dans $u_{n+1}=f(u_n)$, on obtient $\ell=f(\ell)$. D’après la question précédente,

$$
\boxed{\ell=4}
$$

## Exercice 4 — 5 points

### Q1

#### Solution

$$
\overrightarrow{AB}=\begin{pmatrix} 5 \\ -1 \\ -13 \end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix} 2 \\ -2 \\ -10 \end{pmatrix}
$$

Si $\overrightarrow{AC}=k\overrightarrow{AB}$, les premières coordonnées imposent $k=\frac25$ et les deuxièmes imposent $k=2$. Les vecteurs sont donc non colinéaires. **Les points $A$, $B$ et $C$ ne sont pas alignés.**

### Q2.a

#### Solution

Le produit scalaire $\vec n\cdot\overrightarrow{AB}$ vaut $10+3-13$, soit $0$. De même, $\vec n\cdot\overrightarrow{AC}$ vaut $4+6-10$, soit $0$. Comme $\vec n$ est non nul et orthogonal à ces deux vecteurs non colinéaires du plan, **$\vec n$ est normal à $\mathcal P$.**

### Q2.b

#### Solution

Un point $M(x;y;z)$ appartient à $\mathcal P$ si et seulement si $\vec n\cdot\overrightarrow{AM}=0$. Cette condition s’écrit

$$
2(x+1)-3(y+1)+(z-17)=0
$$

En développant, on obtient l’équation cartésienne

$$
\boxed{2x-3y+z-18=0}
$$

### Q3.a

#### Solution

Les coefficients de $t$ dans la représentation paramétrique donnent le vecteur directeur

$$
\boxed{\vec v=\begin{pmatrix} 3 \\ 1 \\ 4 \end{pmatrix}}
$$

### Q3.b

#### Solution

On remplace les coordonnées dans l’équation du plan.

$$
2(3t+2)-3(t+5)+(4t+1)-18=0
$$

Cette équation se réduit à $7t-28=0$, d’où $t=4$. La représentation paramétrique donne l’unique point d’intersection **$E(14;9;17)$**.

### Q4

#### Solution

Puisque $F$ est sur $\mathcal P$ et sur la perpendiculaire à $\mathcal P$ menée par $D$, c’est le projeté orthogonal de $D$ sur $\mathcal P$. La distance demandée est donc $DF$. Dans le repère orthonormé, les écarts de coordonnées sont $4$, $-6$ et $2$.

$$
DF=\sqrt{4^2+(-6)^2+2^2}
$$

Ainsi, **la distance de $D$ à $\mathcal P$ vaut $2\sqrt{14}$ centaines de mètres.**

### Q5

#### Solution

En $40\ \mathrm{s}$, le drone parcourt au plus $18{,}6\times40$ mètres, soit $744\ \mathrm{m}$. Or la distance à parcourir pour atteindre le plan est au minimum $200\sqrt{14}\ \mathrm{m}$, soit environ $748{,}33\ \mathrm{m}$. **Le drone ne peut pas arriver à temps.**

## Bilan

Dans l’exercice 1, la loi binomiale donne $0{,}046$ pour exactement 16 personnes déclarant pratiquer régulièrement un sport et $0{,}003$ pour le dépassement du budget. Les réponses au QCM sont **B, C, B, D, A** dans l’ordre. La suite de l’exercice 3 converge vers $4$. Dans l’exercice 4, le point du plan le plus proche du départ est encore à plus de 40 secondes de vol.

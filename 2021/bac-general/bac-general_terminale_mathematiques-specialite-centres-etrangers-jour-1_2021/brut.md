# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8d9cd1ddf0ca6851eed364229d2a165bef7a24d9#diff-91993bd8b3d91ef9f789dfaba8c19e706481fd46cf2402412b6938b0ceee1796) |

## Présentation du sujet

L’épreuve dure quatre heures. Les trois exercices communs portent sur un QCM, les probabilités et les suites. Le candidat traite aussi un seul des exercices A (géométrie dans l’espace) ou B (équations différentielles). Chaque exercice vaut cinq points. Les deux options sont corrigées ci-dessous.

## Exercice 1 — QCM

### Q1

#### Solution

La dérivation du produit donne

$$f'(x)=(1-2x)\mathrm e^{-2x}$$

En dérivant ce nouveau produit, on obtient

$$f''(x)=\bigl[-2-2(1-2x)\bigr]\mathrm e^{-2x}$$

$$\boxed{f''(x)=4(x-1)\mathrm e^{-2x}}$$

**Réponse b.**

### Q2

#### Solution

Le choix porte sur trois spécialités distinctes et leur ordre est indifférent. Le nombre de choix est donc

$$N=\binom{12}{3}$$

$$N=\frac{12\times11\times10}{3\times2\times1}$$

$$\boxed{N=220}$$

**Réponse c.**

### Q3

#### Solution

La courbe de $f'$ sur la page 2 du sujet coupe l’axe des abscisses en $2$ et $5$. Elle est sous l’axe sur $[0\,;2[$ et $]5\,;7]$, et au-dessus sur $]2\,;5[$.

La fonction décroît donc sur $[0\,;2]$, croît sur $[2\,;5]$ et décroît sur $[5\,;7]$.

**Réponse b.**

### Q4

#### Solution

La probabilité d’avoir au moins un défaut vaut

$$P(A\cup B)=1-0{,}954$$

$$P(A\cup B)=0{,}046$$

Par la formule de la réunion, on obtient

$$P(A\cap B)=0{,}028+0{,}022-0{,}046$$

$$\boxed{P(A\cap B)=0{,}004}$$

**Réponse b.**

### Q5

#### Solution

Le tableau de la page 3 du sujet montre que $f$ croît sur $]-\infty\,;-1]$ puis décroît sur $[-1\,;+\infty[$. Sa dérivée est donc positive ou nulle sur $]-\infty\,;-1[$ et négative ou nulle sur $]-1\,;+\infty[$.

Comme $f$ est dérivable et atteint un maximum en $-1$, on a $f'(-1)=0$.

**Réponse b.** La dérivée est positive au sens large sur $]-\infty\,;-1]$.

## Exercice 2 — Partie A

### Q1

#### Solution

On note $p=P(J\mid\overline R)$. Les données de départ et les probabilités complémentaires donnent l’arbre suivant.

```text
Personne interrogée
+-- 0,17 --> R
|   +-- 0,32 --> J
|   +-- 0,68 --> complémentaire de J
+-- 0,83 --> complémentaire de R
    +-- p --> J
    +-- 1 - p --> complémentaire de J
```

### Q2

#### Solution

On multiplie les deux probabilités du chemin passant par $R$ puis $J$.

$$P(R\cap J)=0{,}17\times0{,}32$$

$$P(R\cap J)=0{,}0544$$

$$\boxed{P(R\cap J)\approx0{,}054}$$

### Q3

#### Solution

Les événements $R\cap J$ et $\overline R\cap J$ partitionnent $J$. Par la formule des probabilités totales,

$$P(\overline R\cap J)=P(J)-P(R\cap J)$$

$$P(\overline R\cap J)=0{,}11-0{,}0544$$

$$P(\overline R\cap J)=0{,}0556$$

$$\boxed{P(\overline R\cap J)\approx0{,}056}$$

### Q4

#### Solution

La proportion cherchée est la probabilité conditionnelle sachant $\overline R$.

$$P(J\mid\overline R)=\frac{P(\overline R\cap J)}{P(\overline R)}$$

$$P(J\mid\overline R)=\frac{0{,}0556}{0{,}83}$$

$$\boxed{P(J\mid\overline R)\approx0{,}067}$$

**Environ 6,7 % des utilisateurs non réguliers ont entre 18 et 24 ans.**

## Exercice 2 — Partie B

### Q1

#### Solution

Chaque interrogation est une épreuve de Bernoulli dont le succès est l’usage régulier des transports en commun, de probabilité $0{,}17$. Le tirage avec remise rend indépendantes les cinquante épreuves et $X$ compte les succès. Ainsi,

$$\boxed{X\sim\mathcal B(50\,;0{,}17)}$$

### Q2

#### Solution

Par la formule de la loi binomiale,

$$P(X=5)=\binom{50}{5}(0{,}17)^5(0{,}83)^{45}$$

$$\boxed{P(X=5)\approx0{,}069}$$

**Il y a environ 6,9 % de chances que, parmi les 50 personnes interrogées, exactement cinq utilisent régulièrement les transports en commun.**

### Q3

#### Solution

Comme $X$ est entier, « moins de 13 » correspond à l’événement $X\leq12$.

$$P(X\leq12)=\sum_{k=0}^{12}\binom{50}{k}(0{,}17)^k(0{,}83)^{50-k}$$

$$P(X\leq12)\approx0{,}929$$

**L’affirmation est fausse**, car la probabilité est d’environ 92,9 %, inférieure à 95 %.

### Q4

#### Solution

L’espérance d’une loi binomiale de paramètres $n$ et $p$ vaut $np$.

$$\mathbb E(X)=50\times0{,}17$$

$$\boxed{\mathbb E(X)=8{,}5}$$

**On compte en moyenne 8,5 utilisateurs réguliers par groupe de 50 personnes interrogées.**

## Exercice 3 — Partie A

### Q1

#### Solution

En juin 2020, 85 % des 200 télétravailleurs de mai continuent et 450 collaborateurs les rejoignent.

$$a_1=0{,}85\times200+450$$

$$\boxed{a_1=620}$$

### Q2

#### Solution

Au mois $n+1$, le modèle compte $0{,}85a_n$ collaborateurs qui continuent le télétravail et 450 qui le commencent. Pour tout $n\in\mathbb N$,

$$\boxed{a_{n+1}=0{,}85a_n+450}$$

### Q3.a

#### Solution

Pour tout $n\in\mathbb N$,

$$v_{n+1}=0{,}85a_n+450-3\,000$$

Comme $3\,000-450=0{,}85\times3\,000$, on obtient

$$v_{n+1}=0{,}85(a_n-3\,000)$$

$$\boxed{v_{n+1}=0{,}85v_n}$$

**La suite $(v_n)$ est géométrique de raison $0{,}85$.**

### Q3.b

#### Solution

Le terme initial vaut $v_0=200-3\,000$, soit $-2\,800$. La formule du terme général d’une suite géométrique donne

$$\boxed{v_n=-2\,800\times(0{,}85)^n}$$

### Q3.c

#### Solution

Pour tout $n\in\mathbb N$, on a $a_n=v_n+3\,000$. Donc

$$\boxed{a_n=-2\,800\times(0{,}85)^n+3\,000}$$

### Q4

#### Solution

La condition $a_n>2\,500$ équivaut à

$$(0{,}85)^n<\frac{5}{28}$$

Le logarithme est croissant, donc cette condition équivaut à

$$n\ln(0{,}85)<\ln(5/28)$$

Comme $\ln(0{,}85)<0$, la division inverse l’inégalité.

$$n>\frac{\ln(5/28)}{\ln(0{,}85)}$$

Ce quotient vaut environ $10{,}60$. **Le premier mois où le seuil est dépassé est donc le onzième mois après mai 2020, soit avril 2021.**

## Exercice 3 — Partie B

### Q1

#### Solution

Pour $x\geq0$, le dénominateur $x+2$ est strictement positif. La dérivée de $f$ est donnée par

$$f'(x)=\frac{5(x+2)-(5x+4)}{(x+2)^2}$$

$$f'(x)=\frac{6}{(x+2)^2}$$

Cette dérivée est strictement positive sur $[0\,;+\infty[$. **La fonction $f$ y est strictement croissante.**

### Q2.a

#### Solution

Au rang initial, $u_0=1$. On calcule $f(1)$ et on obtient $u_1=3$. La propriété $0\leq u_0\leq u_1\leq4$ est vérifiée.

Supposons $0\leq u_n\leq u_{n+1}\leq4$ pour un entier $n$. Comme $u_{n+1}=f(u_n)$, $u_{n+2}=f(u_{n+1})$ et que $f$ est croissante sur $[0\,;+\infty[$, on applique $f$ à ces inégalités : $f(0)\leq u_{n+1}\leq u_{n+2}\leq f(4)$. Comme $f(0)=2$ et $f(4)=4$, on obtient

$$u_{n+1}\geq 2$$

$$u_{n+1}\leq u_{n+2}$$

$$u_{n+2}\leq 4$$

La première inégalité donne $u_{n+1}\geq0$. **Par récurrence, $0\leq u_n\leq u_{n+1}\leq4$ pour tout entier naturel $n$.**

### Q2.b

#### Solution

D’après la question précédente, $(u_n)$ est croissante et majorée par $4$. **Elle converge d’après le théorème de convergence des suites monotones.**

### Q3

#### Solution

On a $4-u_n\geq0$ et $4-u_n\leq3(1/2)^n$. Comme $3(1/2)^n$ tend vers $0$, le théorème des gendarmes donne

$$\lim_{n\to+\infty}(4-u_n)=0$$

$$\boxed{\lim_{n\to+\infty}u_n=4}$$

**Le modèle prévoit que le nombre de collaborateurs satisfaits tend vers 4 000.**

## Exercice A — Géométrie dans l’espace

### Q1

#### Solution

Les coordonnées de $\overrightarrow{AB}$ sont $(1\,;0\,;2)$ et celles de $\overrightarrow{AC}$ sont $(-2\,;5\,;1)$.

$$\overrightarrow{AB}\cdot\overrightarrow{AC}=1\times(-2)+0\times5+2\times1$$

$$\overrightarrow{AB}\cdot\overrightarrow{AC}=0$$

Les deux vecteurs sont non nuls et orthogonaux. **Le triangle $ABC$ est rectangle en $A$.**

### Q2.a

#### Solution

On calcule les produits scalaires avec $\vec n$.

$$\vec n\cdot\overrightarrow{AB}=2\times1+1\times0-1\times2$$

$$\vec n\cdot\overrightarrow{AC}=2\times(-2)+1\times5-1\times1$$

Les deux produits scalaires sont nuls. Comme $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont non colinéaires, **le vecteur $\vec n$ est orthogonal au plan $(ABC)$**.

### Q2.b

#### Solution

De vecteur normal $\vec n$, le plan a une équation de la forme $2x+y-z+d=0$. Comme il contient $A(2\,;-1\,;0)$, on a $4-1+d=0$, d’où $d=-3$.

$$\boxed{2x+y-z-3=0}$$

### Q2.c

#### Solution

Pour le point $S(0\,;1\,;4)$, le membre de gauche de l’équation du plan vaut $0+1-4-3$, soit $-6$. Ainsi, $S$ n’appartient pas au plan $(ABC)$. **Les quatre points ne sont pas coplanaires.**

### Q3.a

#### Solution

La droite $(d)$ passe par $S$ et a pour vecteur directeur $\vec n$. Elle admet la représentation paramétrique suivante, où $t$ parcourt $\mathbb R$.

$$\boxed{\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}0\\1\\4\end{pmatrix}+t\begin{pmatrix}2\\1\\-1\end{pmatrix}}$$

### Q3.b

#### Solution

On substitue les coordonnées d’un point de $(d)$ dans l’équation de $(ABC)$.

$$2(2t)+(1+t)-(4-t)-3=0$$

$$6t-6=0$$

La solution est $t=1$. La représentation paramétrique donne alors **$H(2\,;2\,;3)$**.

### Q4

#### Solution

La base $ABC$ est rectangle en $A$. Les longueurs $AB$ et $AC$ valent respectivement $\sqrt5$ et $\sqrt{30}$.

$$\mathcal A_{ABC}=\frac{\sqrt5\times\sqrt{30}}{2}$$

La hauteur est $SH$, puisque $(SH)$ est orthogonale au plan de la base. Le vecteur $\overrightarrow{SH}$ a pour coordonnées $(2\,;1\,;-1)$, d’où $SH=\sqrt6$.

$$V_{SABC}=\frac{\sqrt5\times\sqrt{30}\times\sqrt6}{6}$$

$$\boxed{V_{SABC}=5\ \text{unités de volume}}$$

### Q5.a

#### Solution

Le vecteur $\overrightarrow{SA}$ a pour coordonnées $(2\,;-2\,;-4)$.

$$SA=\sqrt{2^2+(-2)^2+(-4)^2}$$

$$\boxed{SA=2\sqrt6}$$

### Q5.b

#### Solution

Le vecteur $\overrightarrow{SB}$ a pour coordonnées $(3\,;-2\,;-2)$. Son produit scalaire avec $\overrightarrow{SA}$ vaut $6+4+8$, soit $18$. En utilisant $SB=\sqrt{17}$, on obtient

$$\cos(\widehat{ASB})=\frac{18}{2\sqrt6\times\sqrt{17}}$$

L’arccosinus en degrés donne

$$\boxed{\widehat{ASB}\approx27{,}0^\circ}$$

## Exercice B — Équations différentielles · Partie A

### Q1

#### Solution

La dérivée de $\mathrm e^{-x/3}$ est $-\tfrac13\mathrm e^{-x/3}$. En dérivant les trois termes de $g$, on obtient, pour tout $x\in\mathbb R$,

$$\boxed{g'(x)=-\frac23\mathrm e^{-x/3}+\frac23}$$

### Q2

#### Solution

On factorise la dérivée.

$$g'(x)=\frac23\bigl(1-\mathrm e^{-x/3}\bigr)$$

Pour $x<0$, l’exponentielle vaut plus de 1, donc $g'(x)<0$. Pour $x>0$, elle vaut moins de 1, donc $g'(x)>0$. En 0, la dérivée s’annule.

**La fonction $g$ est strictement décroissante sur $]-\infty\,;0]$ et strictement croissante sur $[0\,;+\infty[$.**

### Q3

#### Solution

Les variations de $g$ montrent qu’elle atteint son minimum en $0$. Or,

$$g(0)=2+0-2$$

**On a $g(0)=0$ et $g(x)>0$ pour tout $x\ne0$.**

## Exercice B — Équations différentielles · Partie B

### Q1

#### Solution

L’équation se réécrit $y'=-\tfrac13y$. Les solutions sur $\mathbb R$ sont les fonctions

$$\boxed{y(x)=C\mathrm e^{-x/3}}$$

où $C$ est une constante réelle.

### Q2

#### Solution

Le passage par $M(0\,;2)$ impose $y(0)=2$. Puisque $y(0)=C$, la solution cherchée est

$$\boxed{y(x)=2\mathrm e^{-x/3}}$$

### Q3.a

#### Solution

La tangente en $0$ a pour équation $y=f(0)+f'(0)x$. On a $f(0)=2$ et $f'(0)=-\tfrac23$. Ainsi, $(\Delta_0)$ a pour équation

$$\boxed{y=-\frac23x+2}$$

### Q3.b

#### Solution

À une abscisse $x$ donnée, l’écart d’ordonnées entre $\mathcal C_f$ et $(\Delta_0)$ vaut

$$f(x)-\left(-\frac23x+2\right)=g(x)$$

D’après la partie A, cet écart est positif pour $x\ne0$ et nul en $0$. **La courbe $\mathcal C_f$ est au-dessus de $(\Delta_0)$ et la rencontre uniquement en $M$.**

## Exercice B — Équations différentielles · Partie C

### Q1

#### Solution

La pente de $(\Delta_a)$ vaut $f'(a)=-\tfrac13f(a)$. L’équation de la tangente s’écrit donc

$$y=f(a)\left(1-\frac{x-a}{3}\right)$$

Sur l’axe des abscisses, $y=0$. Comme $f(a)>0$, l’équation se réduit à $x-a=3$. **Le point d’intersection est $P(a+3\,;0)$.**

### Q2

#### Solution

On place $B$ sur $\mathcal C_f$ à l’abscisse $-2$. Son ordonnée est $2\mathrm e^{2/3}$.

D’après la question précédente, on place aussi $P(1\,;0)$ sur l’axe des abscisses. **La droite $(BP)$ est la tangente $(\Delta_{-2})$.**

## Bilan

Le QCM mobilise la dérivation, le dénombrement et le lien entre signe de la dérivée et variations. Les deux autres exercices communs donnent un calcul de probabilité conditionnelle, une loi binomiale et deux études de suites, l’une par changement de variable et l’autre par récurrence et encadrement. Dans les exercices au choix, le vecteur normal détermine le plan et la hauteur du tétraèdre, et la formule de la tangente à l’exponentielle donne son intersection avec l’axe des abscisses.

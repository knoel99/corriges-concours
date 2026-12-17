# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers sujet 1, jour 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/61933cf4ab46c2f63e6213aee9538258320193e4#diff-816e087f3f7ef2b642bf58129346f47495222705bcbbcec119d77bdf5ca4da7a) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat traite trois des quatre exercices proposés, chacun noté sur 7 points. Le total est ramené à 20 points. L’usage d’une calculatrice en mode examen ou d’une calculatrice sans mémoire de type collège est autorisé.

Les quatre exercices portent sur le logarithme, la géométrie dans l’espace, l’exponentielle et les suites, puis les probabilités. Le corrigé traite les quatre exercices. La numérotation Q1 à Q33 suit l’ordre du sujet. Le repère de l’énoncé figure au début de chaque solution.

## Exercice 1 — Fonction logarithme

### Q1

#### Solution

**1. Réponse c.** En appliquant l’exponentielle à l’équation, on obtient la condition équivalente

$$
x^2=\mathrm e^{2022}-1
$$

Le membre de droite est strictement positif. Il y a donc exactement deux solutions, $-\sqrt{\mathrm e^{2022}-1}$ et $\sqrt{\mathrm e^{2022}-1}$.

### Q2

#### Solution

**2. Réponse c.** Pour $x>0$, on a $g'(x)=\ln x+1-2x$, puis

$$
g''(x)=\frac{1-2x}{x}
$$

Cette dérivée seconde est positive sur $]0\,;1/2[$ et négative sur $]1/2\,;+\infty[$. Le seul changement de signe se produit en $1/2$. La courbe admet donc un unique point d’inflexion, d’abscisse $1/2$.

### Q3

#### Solution

**3. Réponse a.** Pour $x\in]-1\,;1[$, on a $1-x^2>0$. La fonction proposée en a est donc dérivable sur cet intervalle et sa dérivée est

$$
\begin{aligned}
\left(-\frac12\ln(1-x^2)\right)'&=-\frac12\cdot\frac{-2x}{1-x^2}\\
&=\frac{x}{1-x^2}
\end{aligned}
$$

Il s’agit bien de $f(x)$.

### Q4

#### Solution

**4. Réponse a.** Le logarithme est défini quand son argument est strictement positif. Or

$$
-x^2-x+6=(x+3)(2-x)
$$

Ce produit est strictement positif exactement pour $-3<x<2$. Le domaine est donc $]-3\,;2[$.

### Q5

#### Solution

**5. Réponse a.** La valeur en $1$ est $f(1)=-3$. Sur le domaine de définition,

$$
f'(x)=2x-4+\frac{6}{2x-1}
$$

Ainsi $f'(1)=4$. L’équation de la tangente se déduit de la valeur et de la dérivée en $1$.

$$
\begin{aligned}
y&=f(1)+f'(1)(x-1)\\
&=-3+4(x-1)\\
&=4x-7
\end{aligned}
$$

### Q6

#### Solution

**6. Réponse b.** Les deux logarithmes sont définis pour $x>-1$. Sur ce domaine, $2\ln(x+1)=\ln((x+1)^2)$. Par stricte croissance de $\ln$, l’inéquation équivaut à $x+3<(x+1)^2$, puis à

$$
(x+2)(x-1)>0
$$

Le produit est positif pour $x<-2$ ou $x>1$. L’intersection avec le domaine $]-1\,;+\infty[$ donne **$\mathcal S=]1\,;+\infty[$**.

## Exercice 2 — Géométrie dans l’espace — 1. Calcul d’un angle

### Q7

#### Solution

**1.a.** Les coordonnées se calculent en soustrayant celles du point de départ à celles du point d’arrivée.

$$
\overrightarrow{AB}=\begin{pmatrix}-2\\2\\-2\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}-3\\-1\\-1\end{pmatrix}
$$

Si le second vecteur était proportionnel au premier, le coefficient serait $3/2$ d’après les abscisses et $-1/2$ d’après les ordonnées. Les vecteurs sont donc **non colinéaires** et les trois points **non alignés**.

### Q8

#### Solution

**1.b.** Dans le repère orthonormé, les longueurs sont données par les normes des deux vecteurs.

$$
\begin{aligned}
AB&=\sqrt{(-2)^2+2^2+(-2)^2}\\
&=\boxed{2\sqrt3}
\end{aligned}
$$

$$
\begin{aligned}
AC&=\sqrt{(-3)^2+(-1)^2+(-1)^2}\\
&=\boxed{\sqrt{11}}
\end{aligned}
$$

### Q9

#### Solution

**1.c.** On calcule le produit scalaire dans le repère orthonormé.

$$
\begin{aligned}
\overrightarrow{AB}\cdot\overrightarrow{AC}&=(-2)(-3)+2(-1)+(-2)(-1)\\
&=6
\end{aligned}
$$

La formule du produit scalaire donne

$$
\begin{aligned}
\cos\widehat{BAC}&=\frac{6}{AB\cdot AC}\\
&=\boxed{\frac{3}{\sqrt{33}}}
\end{aligned}
$$

À la calculatrice, en degrés, on obtient **$\widehat{BAC}\approx58{,}5^\circ$** au dixième de degré.

## Exercice 2 — Géométrie dans l’espace — 2. Calcul d’une aire

### Q10

#### Solution

**2.a.** Comme $P$ est perpendiculaire à $(AB)$, le vecteur $\vec n=-\frac12\overrightarrow{AB}$ lui est normal. Il a pour coordonnées $(1\,;-1\,;1)$.

Le plan passe par $C$. Ainsi $M(x\,;y\,;z)$ appartient à $P$ exactement quand $\vec n\cdot\overrightarrow{CM}=0$, d’où

$$
(x+1)-(y+1)+(z-2)=0
$$

Une équation de $P$ est donc **$x-y+z-2=0$**.

### Q11

#### Solution

**2.b.** La droite passe par $A(2\,;0\,;3)$ et a pour vecteur directeur $\overrightarrow{AB}$. Une représentation paramétrique de $(AB)$, avec $t\in\mathbb R$, est

$$
\begin{cases}
x=2-2t\\
y=2t\\
z=3-2t
\end{cases}
$$

### Q12

#### Solution

**2.c.** On impose aux coordonnées du point courant de $(AB)$ de vérifier l’équation de $P$.

$$
(2-2t)-2t+(3-2t)-2=0
$$

L’équation $3-6t=0$ admet pour unique solution $t=1/2$. L’intersection obtenue, **$E(1\,;1\,;2)$**, est le projeté orthogonal cherché.

### Q13

#### Solution

**2.d.** Le segment $[CE]$ est la hauteur relative à la base $[AB]$. Le vecteur $\overrightarrow{CE}$ a pour coordonnées $(2\,;2\,;0)$, donc $CE=2\sqrt2$. L’aire du triangle est

$$
\begin{aligned}
\mathcal A_{ABC}&=\frac{AB\cdot CE}{2}\\
&=\frac{(2\sqrt3)(2\sqrt2)}{2}\\
&=\boxed{2\sqrt6\ \text{unités d’aire}}
\end{aligned}
$$

## Exercice 2 — Géométrie dans l’espace — 3. Calcul d’un volume

### Q14

#### Solution

**3.a.** Le vecteur $\overrightarrow{AF}$ a pour coordonnées $(-1\,;-1\,;0)$. D’après les coordonnées de $\overrightarrow{AB}$ et $\overrightarrow{AC}$,

$$
\overrightarrow{AF}=-\frac14\overrightarrow{AB}+\frac12\overrightarrow{AC}
$$

La combinaison s’effectue avec deux vecteurs qui dirigent $(ABC)$. Donc $F$ appartient au plan et **les quatre points sont coplanaires**.

### Q15

#### Solution

**3.b.** Le vecteur $\overrightarrow{FD}$ a pour coordonnées $(2\,;-2\,;-4)$. On calcule

$$
\begin{aligned}
\overrightarrow{FD}\cdot\overrightarrow{AB}&=-4-4+8\\
&=0
\end{aligned}
$$

$$
\begin{aligned}
\overrightarrow{FD}\cdot\overrightarrow{AC}&=-6+2+4\\
&=0
\end{aligned}
$$

Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont non colinéaires et dirigent $(ABC)$. Les deux produits scalaires nuls montrent que **$(FD)$ est orthogonale à $(ABC)$**.

### Q16

#### Solution

**3.c.** Le projeté orthogonal de $D$ sur $(ABC)$ est $F$. La hauteur vaut

$$
\begin{aligned}
DF&=\sqrt{2^2+(-2)^2+(-4)^2}\\
&=2\sqrt6
\end{aligned}
$$

Avec le triangle $ABC$ comme base, le volume est

$$
\begin{aligned}
V_{ABCD}&=\frac13\mathcal A_{ABC}\,DF\\
&=\frac13(2\sqrt6)^2\\
&=\boxed{8\ \text{unités de volume}}
\end{aligned}
$$

## Exercice 3 — Fonction exponentielle et suite — Partie A

### Q17

#### Solution

**A.1.** En $-\infty$, l’exponentielle tend vers zéro. Le terme $-x$ tend vers $+\infty$. Par somme,

$$
\boxed{\lim_{x\to-\infty}h(x)=+\infty}
$$

Pour la limite en $+\infty$, on écrit

$$
h(x)=\mathrm e^x\left(1-\frac{x}{\mathrm e^x}\right)
$$

Par croissance comparée, $x/\mathrm e^x$ tend vers $0$. Le facteur entre parenthèses tend vers $1$ et $\mathrm e^x$ tend vers $+\infty$. Ainsi

$$
\boxed{\lim_{x\to+\infty}h(x)=+\infty}
$$

### Q18

#### Solution

**A.2.** Pour tout réel $x$,

$$
h'(x)=\mathrm e^x-1
$$

Comme l’exponentielle est strictement croissante et $\mathrm e^0=1$, $h'(x)$ a le signe de $x$. Le minimum vaut $h(0)=1$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
| --- | :---: | :---: | :---: | :---: | :---: |
| Signe de $h'(x)$ | | $-$ | $0$ | $+$ | |
| Variations de $h$ | $+\infty$ | $\searrow$ | $1$ | $\nearrow$ | $+\infty$ |

### Q19

#### Solution

**A.3.** La fonction $h$ est croissante sur $[0\,;+\infty[$. Comme $0\le a\le b$, on a $h(a)\le h(b)$. Il vient

$$
\boxed{h(a)-h(b)\le 0}
$$

## Exercice 3 — Fonction exponentielle et suite — Partie B

### Q20

#### Solution

**B.1.** On a $f(0)=1$ et $f'(0)=1$. L’équation de la tangente $T$ est

$$
\begin{aligned}
y&=f(0)+f'(0)(x-0)\\
&=\boxed{x+1}
\end{aligned}
$$

### Q21

#### Solution

**B.2.** Lorsque $n$ tend vers $+\infty$, on a $1/n\to0$. Par continuité de l’exponentielle, $\exp(1/n)\to1$. Par somme des limites,

$$
\boxed{\lim_{n\to+\infty}u_n=0}
$$

### Q22

#### Solution

**B.3.a.** Pour tout entier $n\ge 1$, la définition de $h$ donne $u_n=h(1/n)-1$. La différence de deux termes consécutifs s’écrit alors

$$
\begin{aligned}
u_{n+1}-u_n&=\left(h\!\left(\frac1{n+1}\right)-1\right)-\left(h\!\left(\frac1n\right)-1\right)\\
&=\boxed{h\!\left(\frac1{n+1}\right)-h\!\left(\frac1n\right)}
\end{aligned}
$$

### Q23

#### Solution

**B.3.b.** Pour $n\ge 1$, les abscisses $1/(n+1)$ et $1/n$ sont positives et la première est strictement inférieure à la seconde. La stricte croissance de $h$ sur $[0\,;+\infty[$ donne

$$
h\!\left(\frac1{n+1}\right)-h\!\left(\frac1n\right)<0
$$

D’après Q22, la suite $(u_n)$ est **strictement décroissante**.

### Q24

#### Solution

**B.4.** À l’abscisse $1/n$, la différence d’ordonnées $f(1/n)-(1+1/n)$ vaut $u_n$. Elle est positive puisque $h(1/n)>h(0)$ et $h(0)=1$. L’écart demandé est donc $u_n$.

Le tableau indique $u_7\approx0{,}010707852$, au-dessus de $10^{-2}$, et $u_8\approx0{,}008148453$, en dessous. Par décroissance de la suite, **le premier rang qui convient est $n=8$**.

## Exercice 4 — Probabilités — Partie A

### Q25

#### Solution

**A.1.** La case $\bar A\cap\bar B$ vaut $0{,}75$. Par complément, la deuxième colonne totalise $0{,}90$ et la deuxième ligne $0{,}80$.

Par différence, on obtient $0{,}15$ pour $\bar A\cap B$. La case $A\cap\bar B$ vaut $0{,}05$. La marge de $A$ donne la dernière case.

| | $A$ | $\bar A$ | Total |
| --- | ---: | ---: | ---: |
| $B$ | $0{,}05$ | $0{,}15$ | $0{,}20$ |
| $\bar B$ | $0{,}05$ | $0{,}75$ | $0{,}80$ |
| Total | $0{,}10$ | $0{,}90$ | $1$ |

### Q26

#### Solution

**A.2.a.** L’événement contraire de $A\cup B$ est $\bar A\cap\bar B$, qui correspond à l’absence des deux défauts. Donc

$$
\begin{aligned}
P(A\cup B)&=1-P(\bar A\cap\bar B)\\
&=\boxed{0{,}25}
\end{aligned}
$$

### Q27

#### Solution

**A.2.b.** Les deux défauts sont présents dans l’événement $A\cap B$. Le tableau donne **$P(A\cap B)=0{,}05$**.

### Q28

#### Solution

**A.2.c.** Le produit des probabilités des deux événements vaut

$$
\begin{aligned}
P(A)P(B)&=0{,}10\times0{,}20\\
&=0{,}02
\end{aligned}
$$

Ce produit diffère de $P(A\cap B)=0{,}05$. **Les événements $A$ et $B$ sont dépendants.**

### Q29

#### Solution

**A.3.** Un seul défaut correspond à la réunion des événements disjoints $A\cap\bar B$ et $\bar A\cap B$. On additionne leurs probabilités.

$$
\begin{aligned}
P\bigl((A\cap\bar B)\cup(\bar A\cap B)\bigr)&=0{,}05+0{,}15\\
&=\boxed{0{,}20}
\end{aligned}
$$

### Q30

#### Solution

**A.4.** Comme $P(A)>0$, la probabilité de $B$ sachant $A$ est

$$
\begin{aligned}
P_A(B)&=\frac{P(A\cap B)}{P(A)}\\
&=\frac{0{,}05}{0{,}10}\\
&=\boxed{0{,}50}
\end{aligned}
$$

## Exercice 4 — Probabilités — Partie B

### Q31

#### Solution

**B.1.** Les 50 prélèvements sont assimilés à des tirages avec remise. Ils constituent 50 épreuves de Bernoulli indépendantes de même probabilité de succès $0{,}1$, le succès étant la présence du défaut pour le traitement $T_1$. Comme $X$ compte ces succès, **$X$ suit la loi binomiale $\mathcal B(50\,;0{,}1)$**.

### Q32

#### Solution

**B.2.** La probabilité $p_{10}$ d’obtenir exactement dix paires présentant le défaut pour $T_1$ est

$$
p_{10}=\binom{50}{10}(0{,}1)^{10}(0{,}9)^{40}
$$

À $10^{-3}$ près, **$p_{10}\approx0{,}015$**.

### Q33

#### Solution

**B.3.** L’espérance d’une variable de loi binomiale de paramètres $n$ et $p$ vaut $np$. Ici,

$$
\begin{aligned}
\mathbb E(X)&=50\times0{,}1\\
&=5
\end{aligned}
$$

On trouve donc **en moyenne 5 paires** présentant le défaut pour $T_1$ dans un échantillon de 50 paires.

## Bilan

- **Logarithme.** Les réponses du QCM sont **c, c, a, a, a, b**.
- **Géométrie.** L’angle vaut environ **$58{,}5^\circ$**. Le triangle a une aire de **$2\sqrt6$ unités d’aire** et le tétraèdre un volume de **8 unités de volume**.
- **Suite.** Elle décroît strictement vers $0$. L’écart passe sous le seuil pour la première fois au rang **8**.
- **Probabilités.** Les deux défauts sont dépendants. Le défaut pour $T_1$ concerne en moyenne **5 paires sur 50** dans le modèle de la partie B.

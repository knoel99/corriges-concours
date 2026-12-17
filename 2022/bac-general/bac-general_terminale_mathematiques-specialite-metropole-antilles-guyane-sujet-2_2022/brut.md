# Bac général Terminale — Mathématiques (spécialité) — Métropole Antilles-Guyane sujet 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4528aaf722299bbba13d9fbf1cc75525fb118584#diff-a921fa5e776a342767e730213fab22ccebfa493483553be3875f0a508bff35e5) |

## Présentation du sujet

L’épreuve du 12 mai 2022 dure quatre heures. Le candidat traite trois des quatre exercices proposés. Chaque exercice vaut 7 points et le total est ramené sur 20. Les quatre exercices sont corrigés ci-dessous.

L’exercice 1 porte sur les probabilités conditionnelles et la loi binomiale. L’exercice 2 est un QCM sur les fonctions et les suites. L’exercice 3 utilise le produit scalaire et le volume d’un tétraèdre dans un cube. L’exercice 4 étudie deux fonctions pour comparer des modèles de trajectoire d’une balle de golf.

## Exercice 1 — Partie A

### Q1

#### Solution

Les poids manquants se déduisent des probabilités données par complément à $1$. L’arbre pondéré est le suivant.

- Coyote capturé
  - $M$ (poids $0{,}70$)
    - $T$ (poids $0{,}97$)
    - $\overline T$ (poids $0{,}03$)
  - $\overline M$ (poids $0{,}30$)
    - $T$ (poids $0{,}05$)
    - $\overline T$ (poids $0{,}95$)

### Q2

#### Solution

La probabilité du chemin qui passe par $M$ et aboutit à $T$ s’obtient en multipliant les deux poids.

$$
\begin{aligned}
P(M\cap T) &= P(M)P(T\mid M)\\
&=0{,}70\times0{,}97\\
&=\boxed{0{,}679}
\end{aligned}
$$

### Q3

#### Solution

Les événements $M$ et $\overline M$ forment une partition. La formule des probabilités totales donne

$$
\begin{aligned}
P(T) &= P(M)P(T\mid M)+P(\overline M)P(T\mid\overline M)\\
&=0{,}679+0{,}30\times0{,}05\\
&=\boxed{0{,}694}
\end{aligned}
$$

### Q4

#### Solution

La valeur prédictive positive est

$$
\begin{aligned}
P(M\mid T) &= \frac{P(M\cap T)}{P(T)}\\
&=\frac{0{,}679}{0{,}694}\\
&\approx\boxed{0{,}978}.
\end{aligned}
$$

### Q5.a

#### Solution

La valeur prédictive négative est la probabilité que le coyote soit sain sachant que son test est négatif.

$$
\begin{aligned}
P(\overline M\mid\overline T) &= \frac{P(\overline M)P(\overline T\mid\overline M)}{1-P(T)}\\
&=\frac{0{,}30\times 0{,}95}{0{,}306}\\
&\approx\boxed{0{,}931}.
\end{aligned}
$$

### Q5.b

#### Solution

**La valeur prédictive positive est supérieure à la valeur prédictive négative.** Parmi les coyotes testés positifs, environ $97{,}8\,\%$ sont malades. Parmi les coyotes testés négatifs, environ $93{,}1\,\%$ sont sains.

## Exercice 1 — Partie B

### Q1.a

#### Solution

Le tirage avec remise modélise cinq épreuves de Bernoulli indépendantes de même probabilité de succès $0{,}694$. Le succès correspond à un test positif. Comme $X$ compte les succès,

$$
\boxed{X\sim\mathcal B(5\,;0{,}694)}.
$$

### Q1.b

#### Solution

La loi binomiale donne

$$
\begin{aligned}
P(X=1) &= \binom{5}{1}(0{,}694)(0{,}306)^4\\
&\approx\boxed{0{,}03}
\end{aligned}
$$

au centième.

### Q1.c

#### Solution

Les cas $X=4$ et $X=5$ sont disjoints. Ainsi,

$$
\begin{aligned}
P(X\ge 4) &= P(X=4)+P(X=5)\\
&=5(0{,}694)^4(0{,}306)+(0{,}694)^5\\
&\approx 0{,}516.
\end{aligned}
$$

Cette probabilité dépasse $0{,}5$. **L’affirmation du vétérinaire est vraie.**

### Q2

#### Solution

Dans le même modèle, pour $n$ captures, l’événement contraire d’« au moins un test positif » est « tous les tests sont négatifs ». Par indépendance, la probabilité d’obtenir au moins un test positif est $1-(0{,}306)^n$.

Comme $0{,}306$ est strictement compris entre zéro et un, ses puissances décroissent quand $n$ augmente. La probabilité cherchée augmente donc avec $n$.

Pour trois captures, elle vaut environ $0{,}97135$. Pour quatre captures, elle vaut environ $0{,}99123$. **Le seuil de $0{,}99$ est donc dépassé à partir de quatre captures.**

## Exercice 2 — Fonctions numériques et suites

### Q1

#### Solution

**Réponse b.** La courbe de $f'$ traverse l’axe des abscisses du haut vers le bas en $-\frac12$. La fonction $f$ passe donc de la croissance à la décroissance et admet un maximum en $-\frac12$.

### Q2

#### Solution

**Réponse a.** La courbe montre que $f'$ est croissante sur $\left]-\infty\,;-\frac32\right[$. La fonction $f$ est donc convexe sur cet intervalle.

### Q3

#### Solution

**Réponse c.** La fonction $f'$ est dérivable sur $\mathbb R$ et admet un maximum en $-\frac32$. Sa dérivée s’y annule, d’où

$$
f''\!\left(-\frac32\right)=0.
$$

### Q4

#### Solution

**Réponse b.** Si $(u_n)$ est croissante, alors pour tout $n$, on a $u_n\ge u_0$. Comme $v_n\ge u_n$, la suite $(v_n)$ est minorée par $u_0$.

### Q5

#### Solution

**Réponse b.** Pour $n\ge 1$, l’inégalité $u_n\le u_{n+1}$ rend la suite croissante à partir du rang $1$. Comme $u_n\le 1/n$ et $1/n\le 1$, la suite est majorée par $1$ à partir de ce rang. Le théorème de convergence des suites monotones s’applique.

### Q6

#### Solution

**Réponse b.** Pour tout entier naturel $n$, on a $u_n<n+1$. Au rang suivant, l’hypothèse donne $n+1<u_{n+1}$. Ainsi $u_n<u_{n+1}$, ce qui prouve que la suite est strictement croissante.

## Exercice 3 — Géométrie dans l’espace

### Q1

#### Solution

Dans le repère du cube, les sommets cherchés sont **$E(0\,;0\,;1)$**, **$F(1\,;0\,;1)$** et **$G(1\,;1\,;1)$**.

Le point $K$ est le milieu de $[BC]$. Ses coordonnées sont les moyennes de celles de $B(1\,;0\,;0)$ et de $C(1\,;1\,;0)$. On obtient **$K(1\,;\frac12\,;0)$**.

### Q2

#### Solution

Les deux vecteurs du plan sont

$$
\overrightarrow{EG}=\begin{pmatrix}1\\1\\0\end{pmatrix}
$$

et

$$
\overrightarrow{EK}=\begin{pmatrix}1\\\frac12\\-1\end{pmatrix}.
$$

Ils sont non colinéaires d’après leurs composantes verticales. Dans le repère orthonormé du cube, les produits scalaires valent

$$
\begin{aligned}
\vec n\cdot\overrightarrow{EG}&=2-2\\
&=0\\
\vec n\cdot\overrightarrow{EK}&=2-1-1\\
&=0.
\end{aligned}
$$

**Le vecteur $\vec n$ est donc orthogonal au plan $(EGK)$.**

### Q3

#### Solution

Comme $\vec n$ est un vecteur normal à $(EGK)$, le plan admet une équation de la forme $2x-2y+z+c=0$. Le point $E(0\,;0\,;1)$ appartient au plan, d’où $c=-1$. Une équation cartésienne est donc

$$
\boxed{2x-2y+z-1=0}.
$$

### Q4

#### Solution

La droite $(d)$ passe par $F$ et admet $\vec n$ comme vecteur directeur. Une représentation paramétrique, avec $t$ réel, est

$$
\boxed{\begin{cases}
x=1+2t\\
y=-2t\\
z=1+t
\end{cases}}.
$$

### Q5

#### Solution

Le projeté $L$ est l’intersection de $(d)$ et de $(EGK)$. En substituant les coordonnées paramétrées dans l’équation du plan, on obtient

$$
2(1+2t)-2(-2t)+(1+t)-1=0.
$$

Cette équation se réduit à $9t+2=0$, d’où $t=-\frac29$. En reportant ce paramètre dans les trois coordonnées de la droite, on trouve **$L(\frac59\,;\frac49\,;\frac79)$**.

### Q6

#### Solution

Par la représentation paramétrique, $\overrightarrow{FL}=-\frac29\vec n$. Or la norme de $\vec n$ vaut $\sqrt{2^2+(-2)^2+1^2}$, soit $3$. Ainsi,

$$
\begin{aligned}
LF&=\frac29\|\vec n\|\\
&=\boxed{\frac23}.
\end{aligned}
$$

### Q7

#### Solution

Le triangle $EFG$ est rectangle en $F$ et les deux côtés de l’angle droit ont pour longueur $1$. Son aire vaut donc $\frac12$ unité d’aire.

Le plan $(EFG)$ a pour équation $z=1$. Comme la cote de $K$ est nulle, la hauteur issue de ce point vaut $1$. Le volume est

$$
\begin{aligned}
V_{EFGK}&=\frac13\times\frac12\times1\\
&=\boxed{\frac16}.
\end{aligned}
$$

### Q8

#### Solution

Pour la base $EGK$, la hauteur du même tétraèdre est $LF$. Par conséquent,

$$
\begin{aligned}
\mathcal A(EGK)&=\frac{3V_{EFGK}}{LF}\\
&=\frac{3\times\frac16}{\frac23}\\
&=\boxed{\frac34}.
\end{aligned}
$$

### Q9

#### Solution

Dans cette question, $L$ est le milieu de $[EG]$. D’après le théorème des milieux, les côtés de $LMN$ ont pour longueurs la moitié de celles des côtés correspondants de $EGK$. Les deux triangles sont donc semblables, de rapport $\frac12$.

Le rapport des aires est donc $\frac14$. Les deux tétraèdres ont la même hauteur issue de $F$, car les deux bases sont dans le plan $(EGK)$. Ainsi,

$$
\begin{aligned}
V_{FLMN}&=\frac14 V_{EFGK}\\
&=\frac14\times\frac16\\
&=\boxed{\frac1{24}}.
\end{aligned}
$$

## Exercice 4 — Partie A · Études de deux fonctions

### Q1.a

#### Solution

On factorise le polynôme.

$$
f(x)=0{,}06x(13{,}7-x).
$$

En $+\infty$, le facteur $0{,}06x$ tend vers $+\infty$. Le facteur $13{,}7-x$ tend vers $-\infty$. Par produit,

$$
\boxed{\lim_{x\to+\infty}f(x)=-\infty}.
$$

### Q1.b

#### Solution

La dérivée est

$$
f'(x)=0{,}06(13{,}7-2x).
$$

Elle s’annule en $6{,}85$, est strictement positive avant et strictement négative après. **La fonction $f$ est strictement croissante sur $[0\,;6{,}85]$, puis strictement décroissante sur $[6{,}85\,;+\infty[$.**

### Q1.c

#### Solution

La factorisation $f(x)=0{,}06x(13{,}7-x)$ ramène l’équation à un produit nul. **Les deux solutions sont $0$ et $13{,}7$.**

### Q2.a

#### Solution

Quand $x$ tend vers $+\infty$, le facteur affine tend vers $-\infty$. L’exponentielle $e^{0{,}2x}$ tend vers $+\infty$. Leur produit tend donc vers $-\infty$.

La soustraction de $2{,}2$ conserve cette limite.

$$
\boxed{\lim_{x\to+\infty}g(x)=-\infty}.
$$

### Q2.b

#### Solution

La formule de dérivation d’un produit donne

$$
\begin{aligned}
g'(x)&=-0{,}15e^{0{,}2x}+0{,}2(-0{,}15x+2{,}2)e^{0{,}2x}\\
&=\boxed{(-0{,}03x+0{,}29)e^{0{,}2x}}.
\end{aligned}
$$

### Q2.c

#### Solution

L’exponentielle étant positive, $g'$ a le signe de $-0{,}03x+0{,}29$. Cette expression s’annule en $\alpha=\frac{29}{3}$, est positive avant et négative après. En tenant compte de $g(0)=0$ et de la limite en $+\infty$, on obtient le tableau suivant.

| $x$ | $0$ | $]0\,;\alpha[$ | $\alpha$ | $]\alpha\,;+\infty[$ | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $g'$ | $+$ | $+$ | $0$ | $-$ | |
| Variations de $g$ | $0$ | $\nearrow$ | $g(\alpha)$ | $\searrow$ | $-\infty$ |

Le maximum est

$$
\begin{aligned}
g(\alpha)&=0{,}75e^{29/15}-2{,}2\\
&\approx\boxed{2{,}98}
\end{aligned}
$$

à $10^{-2}$ près.

### Q2.d

#### Solution

On a $g(0)=0$. Comme $g$ est strictement croissante sur $[0\,;\alpha]$, elle est strictement positive sur $]0\,;\alpha]$.

Sur $[\alpha\,;+\infty[$, elle est continue, strictement décroissante et tend vers $-\infty$. Le théorème des valeurs intermédiaires et cette stricte décroissance donnent une unique solution non nulle, notée $\beta$.

À la calculatrice, $g(13{,}72)\approx 0{,}00797$ est positif et $g(13{,}725)\approx -0{,}00150$ est négatif. La racine se situe entre ces deux abscisses. **Elle est égale à $13{,}72$ au centième près.**

## Exercice 4 — Partie B · Trajectoires d’une balle de golf

### Q1.a

#### Solution

Le maximum de $f$ est atteint en $6{,}85$, dans l’intervalle de la trajectoire. L’unité étant la dizaine de yards, la hauteur maximale $h_f$ vaut

$$
\begin{aligned}
h_f&=10f(6{,}85)\,\text{yards}\\
&=28{,}1535\,\text{yards}\\
&\approx\boxed{28{,}15\,\text{yards}}.
\end{aligned}
$$

### Q1.b

#### Solution

En évaluant la dérivée en $0$, on obtient

$$
\begin{aligned}
f'(0)&=0{,}06\times13{,}7\\
&=\boxed{0{,}822}.
\end{aligned}
$$

### Q1.c

#### Solution

L’angle de décollage $d$ vérifie $\tan(d)=0{,}822$. La calculatrice en mode degrés donne environ $39{,}42^\circ$. **L’angle arrondi au dixième est $39{,}4^\circ$.**

### Q1.d

#### Solution

La parabole $\mathcal C_f$ admet pour **axe de symétrie la droite d’équation $x=6{,}85$**, comme le montre l’écriture

$$
f(x)=0{,}06\bigl(6{,}85^2-(x-6{,}85)^2\bigr).
$$

Les points de départ et de chute, d’abscisses $0$ et $13{,}7$, sont symétriques par rapport à cet axe. Leurs tangentes sont donc symétriques aussi. **Elles font le même angle aigu avec l’horizontale.**

### Q2.a

#### Solution

Le maximum de $g$ est atteint en $\alpha=\frac{29}{3}$, dans l’intervalle de la trajectoire. En yards, la hauteur maximale est

$$
\begin{aligned}
h_g&=10g(\alpha)\,\text{yards}\\
&=(7{,}5e^{29/15}-22)\,\text{yards}\\
&\approx\boxed{29{,}84\,\text{yards}}.
\end{aligned}
$$

### Q2.b

#### Solution

L’angle de décollage $d$ vérifie $\tan(d)=0{,}29$. La calculatrice en mode degrés donne environ $16{,}17^\circ$. **L’angle arrondi au dixième est $16{,}2^\circ$.**

### Q2.c

#### Solution

Pour l’angle d’atterrissage $a$, la tangente est l’opposé de la pente à l’abscisse $13{,}7$.

$$
\begin{aligned}
\tan(a)&=-g'(13{,}7)\\
&\approx1{,}87.
\end{aligned}
$$

La calculatrice en mode degrés donne environ $61{,}9^\circ$. **L’angle arrondi à l’unité est $62^\circ$.**

## Exercice 4 — Partie C · Interrogation des modèles

### Q1

#### Solution

Avec l’abscisse de chute $13{,}7$ retenue dans la partie B, la distance horizontale est de $137$ yards dans les deux modèles.

| Grandeur | Moyenne observée | Modèle $f$ | Modèle $g$ |
| --- | ---: | ---: | ---: |
| Angle de décollage | $24^\circ$ | $39{,}4^\circ$ | $16{,}2^\circ$ |
| Hauteur maximale (yards) | $32$ | $28{,}15$ | $29{,}84$ |
| Angle d’atterrissage | $52^\circ$ | $39{,}4^\circ$ | $62^\circ$ |
| Distance horizontale (yards) | $137$ | $137$ | $137$ |

Pour chacun des deux angles et pour la hauteur maximale, la valeur du modèle $g$ est plus proche de la moyenne observée. La distance de chute est identique dans les deux modèles. **Le modèle $g$ est donc le plus adapté aux observations fournies.**

## Bilan

Le sujet mobilise les probabilités conditionnelles et la loi binomiale, la lecture de la dérivée et les théorèmes sur les suites, le calcul d’un volume avec deux choix de base, ainsi que l’étude de trajectoires à partir de dérivées et de tangentes.

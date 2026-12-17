# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord sujet 1, jour 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6ea6e50dbd024a963970811065e74d2dee00c1b0#diff-b1aa4f4de0601924a7b651581d712910c0413225b90615263c64ef4ae47f930a) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois des quatre exercices, chacun noté sur 7 points, puis le total est ramené sur 20. Le corrigé traite les quatre exercices, consacrés aux probabilités, aux suites, à la géométrie dans l’espace et à la fonction exponentielle.

## Exercice 1 — Probabilités

### Q1.a

#### Solution

On note $\overline{V}$ l’événement « Paul prend sa voiture » et $\overline{R}$ l’événement « Paul prend son train ». Les probabilités de deux branches issues d’un même nœud se complètent à 1.

```text
Départ
├── 2/3 → V
│   ├── 1/50  → R
│   └── 49/50 → contraire de R
└── 1/3 → contraire de V
    ├── 1/10 → R
    └── 9/10 → contraire de R
```

### Q1.b

#### Solution

Les événements $V$ et $\overline{V}$ forment une partition. Par la formule des probabilités totales,

$$
P(R)=P(V)P(R\mid V)+P(\overline{V})P(R\mid\overline{V})
$$

$$
P(R)=\frac23\times\frac1{50}+\frac13\times\frac1{10}
$$

$$
\boxed{P(R)=\frac7{150}}
$$

### Q1.c

#### Solution

Le chemin qui passe par $V$ puis par $R$ a pour probabilité $\frac23\times\frac1{50}$, soit $\frac1{75}$. Puisque $P(R)$ est strictement positive, on obtient

$$
P(V\mid R)=\frac{P(V\cap R)}{P(R)}
$$

$$
\boxed{P(V\mid R)=\frac27}
$$

### Q2.a

#### Solution

Chaque jour est une épreuve de Bernoulli dont le succès est « Paul prend son vélo », de probabilité $\frac23$. Les 20 épreuves sont indépendantes et $X$ compte les succès. **La loi de $X$ est la loi binomiale de paramètres $20$ et $\frac23$.**

### Q2.b

#### Solution

Par la loi binomiale,

$$
P(X=10)=\binom{20}{10}\left(\frac23\right)^{10}\left(\frac13\right)^{10}
$$

$$
\boxed{P(X=10)\approx 0{,}054}
$$

### Q2.c

#### Solution

L’événement contraire de « au moins 10 jours » correspond aux valeurs de $X$ de 0 à 9. Par la loi binomiale,

$$
P(X\geq 10)=1-\sum_{k=0}^{9}\binom{20}{k}\left(\frac23\right)^k\left(\frac13\right)^{20-k}
$$

$$
\boxed{P(X\geq 10)\approx 0{,}962}
$$

### Q2.d

#### Solution

L’espérance d’une loi binomiale est le produit du nombre d’épreuves par la probabilité de succès.

$$
\mathbb E(X)=20\times\frac23
$$

$$
\mathbb E(X)=\frac{40}{3}
$$

**Paul prend son vélo environ 13 jours sur 20 en moyenne.**

### Q3

#### Solution

On pondère chaque durée par sa probabilité.

$$
\mathbb E(T)=\sum_{k=10}^{18} k\,P(T=k)
$$

Les contributions pour les durées de 10 à 14 minutes totalisent $7{,}63$ minutes. Celles pour les durées de 15 à 18 minutes totalisent $5{,}87$ minutes. On obtient

$$
\boxed{\mathbb E(T)=13{,}5\,\mathrm{min}}
$$

**Le trajet de Paul jusqu’à la gare dure en moyenne 13,5 minutes lorsqu’il prend sa voiture.**

## Exercice 2 — Suites

### Q1.a

#### Solution

On démontre par récurrence que $T_n$ est strictement supérieur à $20$. L’initialisation est vérifiée puisque $T_0$ vaut $180$.

Supposons $T_n>20$ pour un entier naturel $n$. La relation de récurrence donne

$$
T_{n+1}-20=0{,}955(T_n-20)
$$

Les deux facteurs du membre de droite sont strictement positifs, donc $T_{n+1}>20$. La propriété est héréditaire. Par récurrence, $T_n>20$ pour tout entier naturel $n$. En particulier,

$$
\boxed{T_n\geq 20}
$$

### Q1.b

#### Solution

En retranchant $T_n$ dans la relation de récurrence, on obtient

$$
T_{n+1}-T_n=-0{,}045T_n+0{,}9
$$

$$
\boxed{T_{n+1}-T_n=-0{,}045(T_n-20)}
$$

D’après la question précédente, $T_n-20$ est strictement positif. La différence est strictement négative. **La suite $(T_n)$ est strictement décroissante.**

### Q1.c

#### Solution

La suite $(T_n)$ est décroissante et minorée par $20$. Le théorème de convergence des suites monotones permet de conclure que **la suite $(T_n)$ converge**.

### Q2.a

#### Solution

L’identité établie en Q1.a donne

$$
u_{n+1}=0{,}955(T_n-20)
$$

$$
\boxed{u_{n+1}=0{,}955u_n}
$$

**La suite $(u_n)$ est géométrique de raison $0{,}955$.**

### Q2.b

#### Solution

Le premier terme $u_0$ vaut $180-20$, soit $160$. La formule du terme général d’une suite géométrique donne

$$
u_n=160\times 0{,}955^n
$$

En ajoutant $20$, on obtient, pour tout entier naturel $n$,

$$
\boxed{T_n=20+160\times 0{,}955^n}
$$

### Q2.c

#### Solution

La raison $0{,}955$ est strictement comprise entre $0$ et $1$, donc $0{,}955^n$ tend vers $0$. Par conséquent,

$$
\boxed{\lim_{n\to+\infty} T_n=20}
$$

### Q2.d

#### Solution

En soustrayant $20$ et en divisant par $160$, l’inéquation $T_n\leq 120$ équivaut à

$$
0{,}955^n\leq \frac58
$$

La croissance stricte du logarithme donne l’inéquation équivalente

$$
n\ln(0{,}955)\leq \ln\left(\frac58\right)
$$

On divise par $\ln(0{,}955)$, qui est négatif, et on inverse le sens de l’inégalité.

$$
n\geq \frac{\ln(5/8)}{\ln(0{,}955)}
$$

Ce quotient vaut environ $10{,}208$. Comme $n$ est entier, l’ensemble des solutions est donné par

$$
\boxed{n\geq 11}
$$

### Q3.a

#### Solution

À sa sortie du four, le gâteau est plus chaud que l’air qui l’entoure. Il se refroidit au contact de cet air à température constante. À long terme, **la température au centre du gâteau se rapproche de la température ambiante, $20\,^\circ\mathrm{C}$.**

### Q3.b

#### Solution

La fonction part de $T_0$ avec `n` égal à 0. Chaque passage dans la boucle calcule la température suivante et ajoute 1 à `n`. La boucle s’arrête au premier rang pour lequel la température est inférieure ou égale à $120\,^\circ\mathrm{C}$. D’après Q2.d, **`temp(120)` renvoie `11`**. Le premier relevé à $120\,^\circ\mathrm{C}$ ou moins correspond donc à la **onzième minute**.

## Exercice 3 — Géométrie dans l’espace

### Q1.a

#### Solution

On lit $J(2,0,1)$, $K(1,2,1)$ et $L(-2,-2,-2)$. Les vecteurs issus de $J$ sont

$$
\overrightarrow{JK}=\begin{pmatrix}-1\\2\\0\end{pmatrix}
$$

$$
\overrightarrow{JL}=\begin{pmatrix}-4\\-2\\-3\end{pmatrix}
$$

Le produit scalaire est nul, car $(-1)(-4)+2(-2)+0(-3)$ vaut $0$. Les deux vecteurs sont non nuls, donc **le triangle $JKL$ est rectangle en $J$.**

### Q1.b

#### Solution

Dans le repère orthonormé, les normes des vecteurs $\overrightarrow{JK}$ et $\overrightarrow{JL}$ donnent les longueurs $\sqrt5\,\mathrm{cm}$ et $\sqrt{29}\,\mathrm{cm}$. L’aire du triangle rectangle en $J$ vaut

$$
\mathcal A_{JKL}=\frac{JK\times JL}{2}
$$

$$
\boxed{\mathcal A_{JKL}=\frac{\sqrt{145}}{2}\,\mathrm{cm}^2}
$$

### Q1.c

#### Solution

Dans le triangle rectangle en $J$, le côté opposé à l’angle $\widehat{JKL}$ est $JL$ et le côté adjacent est $JK$.

$$
\tan\bigl(\widehat{JKL}\bigr)=\frac{\sqrt{29}}{\sqrt5}
$$

La calculatrice en degrés donne, au dixième près,

$$
\boxed{\widehat{JKL}\approx 67{,}5^\circ}
$$

### Q2.a

#### Solution

Avec $\vec n$ de coordonnées $(6,3,-10)$, on obtient

$$
\vec n\cdot\overrightarrow{JK}=6(-1)+3(2)+(-10)(0)
$$

$$
\vec n\cdot\overrightarrow{JL}=6(-4)+3(-2)+(-10)(-3)
$$

Les deux sommes valent $0$. Les vecteurs $\overrightarrow{JK}$ et $\overrightarrow{JL}$, orthogonaux et non nuls, sont non colinéaires. **Le vecteur $\vec n$ est donc normal au plan $(JKL)$.**

### Q2.b

#### Solution

Le vecteur normal donne une équation de la forme $6x+3y-10z+d=0$. Le plan passe par $J$, donc

$$
6\times 2+3\times 0-10\times 1+d=0
$$

On en déduit que $d$ vaut $-2$. Une équation du plan est

$$
\boxed{6x+3y-10z-2=0}
$$

### Q3.a

#### Solution

La droite $\Delta$ passe par $T(10,9,-6)$ et a pour vecteur directeur $\vec n$, normal au plan. Une représentation paramétrique, pour $t$ réel, est

$$
\boxed{\begin{cases}
x=10+6t\\
y=9+3t\\
z=-6-10t
\end{cases}}
$$

### Q3.b

#### Solution

Le projeté orthogonal $H$ est l’intersection de $\Delta$ et du plan $(JKL)$. On remplace les coordonnées dans l’équation du plan.

$$
6(10+6t)+3(9+3t)-10(-6-10t)-2=0
$$

$$
145+145t=0
$$

Pour $t=-1$, la représentation de $\Delta$ donne **$H(4,6,4)$.**

### Q3.c

#### Solution

On prend $JKL$ pour base du tétraèdre et $TH$ pour hauteur. Le vecteur $\overrightarrow{TH}$ a pour coordonnées $(-6,-3,10)$, d’où

$$
TH=\sqrt{145}\,\mathrm{cm}
$$

$$
V_{JKLT}=\frac13\,\mathcal A_{JKL}\times TH
$$

$$
\boxed{V_{JKLT}=\frac{145}{6}\,\mathrm{cm}^3}
$$

## Exercice 4 — Fonction exponentielle

### Q1

#### Solution

Pour tout réel $x$, l’exponentielle est strictement positive. La mise au même dénominateur donne

$$
1-\frac{1-e^x}{1+e^x}=\frac{2e^x}{1+e^x}
$$

On divise le numérateur et le dénominateur par $e^x$.

$$
\frac{2e^x}{1+e^x}=\frac{2}{1+e^{-x}}
$$

**L’affirmation 1 est vraie.**

### Q2

#### Solution

Le dénominateur $e^x+1$ est strictement positif. Multiplier l’équation $g(x)=\frac12$ par $2(e^x+1)$ donne l’équation équivalente

$$
2e^x=e^x+1
$$

Elle revient à $e^x=1$. La fonction exponentielle est strictement croissante et vaut $1$ en $0$. **L’affirmation 2 est vraie et l’unique solution est $x=0$.**

### Q3

#### Solution

Puisque $e^{-x}$ est strictement positif, $f(x)$ s’annule uniquement pour $x=0$. D’autre part,

$$
f'(x)=(2x-x^2)e^{-x}
$$

Ainsi, $f'(0)=0$. La tangente à l’origine est donc d’équation $y=0$. C’est le seul point où la courbe rencontre l’axe des abscisses. **L’affirmation 3 est vraie.**

### Q4

#### Solution

En dérivant deux fois le produit,

$$
h'(x)=e^x(1-2x-x^2)
$$

$$
h''(x)=e^x\bigl(3-(x+2)^2\bigr)
$$

Comme $e^x$ est strictement positif, $h''$ a le signe de $3-(x+2)^2$. Ce facteur est positif entre ses deux racines et négatif à l’extérieur. La courbe change donc de convexité en chacune des deux abscisses $-2-\sqrt3$ et $-2+\sqrt3$. **L’affirmation 4 est fausse. La courbe admet deux points d’inflexion.**

### Q5

#### Solution

Pour $x\geq 0$, on peut diviser le numérateur et le dénominateur par $e^x$.

$$
\frac{e^x}{e^x+x}=\frac{1}{1+x/e^x}
$$

Par croissance comparée, $x/e^x$ tend vers $0$ quand $x$ tend vers $+\infty$. On en déduit

$$
\boxed{\lim_{x\to+\infty}\frac{e^x}{e^x+x}=1}
$$

**L’affirmation 5 est fausse.**

### Q6

#### Solution

L’écart entre les deux membres s’écrit

$$
1+e^{2x}-2e^x=(e^x-1)^2
$$

Ce carré est positif ou nul pour tout réel $x$. **L’affirmation 6 est vraie.**

## Bilan

- Paul rate son train avec une probabilité de $\frac7{150}$. Sachant qu’il l’a raté, la probabilité qu’il soit venu à vélo est $\frac27$.
- La température converge vers $20\,^\circ\mathrm{C}$. Le premier relevé à $120\,^\circ\mathrm{C}$ ou moins correspond à la onzième minute.
- Le triangle $JKL$ est rectangle en $J$. La hauteur issue de $T$ donne un volume de $\frac{145}{6}\,\mathrm{cm}^3$.
- Les affirmations 1, 2, 3 et 6 sont vraies. Les affirmations 4 et 5 sont fausses.

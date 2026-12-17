# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 2 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ba9e9fcd32d9e8edd427541a93d6153ad5128ab6#diff-c7fa32d5b9fe64564244fa778d42f2c93fafb9e8f5f2e633bd55a362c27e9c76) |

## Présentation du sujet

L’épreuve dure quatre heures et l’usage d’une calculatrice dans les conditions prévues par le sujet est autorisé. Les quatre exercices indépendants portent sur la géométrie dans l’espace (4 points), les probabilités (4 points), une suite définie à l’aide du logarithme (6 points) et l’étude d’une fonction associée à une équation différentielle (6 points).

## Exercice 1

### Q1

#### Solution

Les coordonnées des deux vecteurs issus de $A$ sont

$$
\overrightarrow{AB}=\begin{pmatrix}1\\1\\-4\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}0\\1\\-2\end{pmatrix}
$$

Ces vecteurs non nuls sont non colinéaires puisque leurs premières coordonnées sont respectivement $1$ et $0$. **Les points $A$, $B$ et $C$ définissent donc un plan.**

### Q2

#### Solution

Dans le repère orthonormé, les produits scalaires donnent

$$
\vec n\cdot\overrightarrow{AB}=4+4-8
$$

$$
\vec n\cdot\overrightarrow{AC}=4-4
$$

Les deux produits sont nuls. **Le vecteur non nul $\vec n$ est normal au plan $(ABC)$**, car il est orthogonal à deux vecteurs non colinéaires de ce plan.

### Q3

#### Solution

Pour un point $M(x;y;z)$, l’appartenance à $(ABC)$ équivaut à $\vec n\cdot\overrightarrow{AM}=0$. On a

$$
\vec n\cdot\overrightarrow{AM}=4(x-1)+4y+2(z-3)
$$

Après simplification, une équation cartésienne du plan est

$$
\boxed{2x+2y+z-5=0}
$$

### Q4

#### Solution

En substituant les coordonnées de $H$, on obtient

$$
2\times0+2\times2+1-5=0
$$

**Le point $H$ appartient au plan $(ABC)$.**

### Q5

#### Solution

Le vecteur $\overrightarrow{AH}$ a pour coordonnées $(-1;2;-2)$. Le produit scalaire vaut

$$
\overrightarrow{AB}\cdot\overrightarrow{AH}=-1+2+8
$$

Il vaut donc $9$. Les normes sont $\lVert\overrightarrow{AB}\rVert=3\sqrt{2}$ et $\lVert\overrightarrow{AH}\rVert=3$. La formule du produit scalaire donne

$$
\cos(\widehat{BAH})=\frac{9}{3\sqrt{2}\times3}
$$

Comme ce cosinus vaut $1/\sqrt{2}$, **la mesure de l’angle $\widehat{BAH}$ est $45^\circ$**.

### Q6

#### Solution

La droite $(d)$ passe par $H(0;2;1)$ et admet $\vec n$ pour vecteur directeur. Pour $t\in\mathbb R$, une représentation paramétrique est

$$
\begin{cases}
x=4t\\
y=2+4t\\
z=1+2t
\end{cases}
$$

### Q7

#### Solution

Le point $H$ est à l’intersection de la droite $(d)$ et du plan $(ABC)$. Il est donc le projeté orthogonal de $S$ sur ce plan, et la distance demandée est $HS$.

Comme $\overrightarrow{HS}=t\vec n$ et $\lVert\vec n\rVert=6$, on obtient

$$
HS=6|t|
$$

La condition $HS=6$ donne $t\in\{-1;1\}$. L’abscisse $4t$ est positive pour $t=1$. **Le point cherché est $S(4;6;3)$.**

## Exercice 2 — Partie A

### Q1

#### Solution

Les événements $J$, $M$ et $S$ forment une partition. Pour chacune de ces classes d’âge, la probabilité de $\overline R$ s’obtient en retranchant de $1$ la probabilité de $R$.

```text
Départ
├─ 0,21 → J
│  ├─ 0,70 → R
│  └─ 0,30 → R̄
├─ 0,46 → M
│  ├─ 0,46 → R
│  └─ 0,54 → R̄
└─ 0,33 → S
   ├─ 0,15 → R
   └─ 0,85 → R̄
```

### Q2

#### Solution

$$
P(M\cap R)=P(M)P_M(R)
$$

$$
\boxed{P(M\cap R)=0{,}2116}
$$

Les deux facteurs valent $0{,}46$, d’où $0{,}212$ au millième. Parmi les habitants âgés d’au moins 15 ans vivant en France, **$21{,}16\,\%$ ont entre 30 et 59 ans et ont déjà publié sur ce réseau social**.

### Q3.a

#### Solution

Par la formule des probabilités totales associée à la partition $J,M,S$,

$$
P(R)=0{,}21\times0{,}70+0{,}46\times0{,}46+0{,}33\times0{,}15
$$

$$
P(R)=0{,}4081
$$

**La probabilité demandée est $0{,}408$ au millième.**

### Q3.b

#### Solution

On cherche la probabilité de $S$ sachant $R$. On a $P(S\cap R)=0{,}33\times0{,}15$, d’où

$$
P_R(S)=\frac{0{,}33\times0{,}15}{0{,}4081}
$$

$$
\boxed{P_R(S)\approx0{,}121}
$$

## Exercice 2 — Partie B

### Q1

#### Solution

Il y a 100 tirages indépendants et le succès consiste à interroger une personne qui a déjà publié, avec la probabilité $0{,}41$ donnée pour cette partie. Ainsi

$$
\boxed{X\sim\mathcal B(100\,;0{,}41)}
$$

### Q2

#### Solution

Soit $A$ l’événement $\{X\geq 50\}$. La loi binomiale donne

$$
P(A)=\sum_{k=50}^{100}\binom{100}{k}(0{,}41)^k(0{,}59)^{100-k}
$$

À la calculatrice, on obtient au millième

$$
\boxed{P(A)\approx0{,}043}
$$

### Q3

#### Solution

L’espérance d’une loi binomiale de paramètres $n$ et $p$ vaut $np$. Ici

$$
\mathbb E(X)=100\times0{,}41
$$

$$
\boxed{\mathbb E(X)=41}
$$

**Sur un grand nombre de sondages de 100 personnes, on compte en moyenne 41 personnes par sondage ayant déjà publié sur ce réseau social.**

## Exercice 2 — Partie C

### Q1

#### Solution

Les sondages sont réalisés avec les mêmes conditions de tirages indépendants dans les 150 villes. Les $X_i$ sont ainsi indépendantes dans ce modèle et chacune suit la loi $\mathcal B(100\,;0{,}41)$. La variance de chacune vaut

$$
\operatorname{Var}(X_i)=100\times0{,}41\times0{,}59
$$

Par linéarité de l’espérance et par additivité des variances des variables indépendantes,

$$
\mathbb E(Y)=41
$$

$$
\operatorname{Var}(Y)=\frac{150\times24{,}19}{150^2}
$$

Soit $D$ l’événement $\{37<Y<45\}$. Son complémentaire est $\{|Y-41|\geq4\}$. L’inégalité de Bienaymé-Tchebychev donne

$$
P(\overline D)\leq\frac{24{,}19}{150\times4^2}
$$

Cette borne est strictement inférieure à $0{,}02$. Par passage à l’événement contraire,

$$
\boxed{P(D)>0{,}98}
$$

## Exercice 3 — Partie A

### Q1

#### Solution

Pour $x\geq2$, on a

$$
f'(x)=\frac{6x+2}{3x^2+2x}
$$

Le numérateur et le dénominateur sont strictement positifs sur l’intervalle étudié. **La fonction $f$ est strictement croissante sur $[2;+\infty[$.**

### Q2.a

#### Solution

La fonction $g$, différence de $f$ et de la fonction identité, est continue sur $[2;+\infty[$. De plus,

$$
g(2)=\ln(16)-2
$$

Cette valeur est positive, environ $0{,}773$. La limite en $+\infty$ vaut $-\infty$. On peut donc choisir $b>2$ tel que $g(b)<0$.

Le théorème des valeurs intermédiaires sur $[2;b]$ donne une solution à l’équation $g(x)=0$. La stricte décroissance de $g$ sur $[2;+\infty[$ assure son unicité. **On note $\alpha$ cette unique solution.**

### Q2.b

#### Solution

À la calculatrice, $g(4{,}047)>0$ et $g(4{,}048)<0$. La stricte décroissance de $g$ place $\alpha$ entre $4{,}047$ et $4{,}048$. On en déduit au centième

$$
\boxed{\alpha\approx4{,}05}
$$

### Q2.c

#### Solution

Par stricte décroissance, $g(x)$ est positive avant son zéro $\alpha$ et négative après.

$$
\begin{array}{c|ccc}
x & [2;\alpha[ & \alpha & ]\alpha;+\infty[\\ \hline
g(x) & + & 0 & -
\end{array}
$$

## Exercice 3 — Partie B

### Q1

#### Solution

L’encadrement est donné au rang zéro. Supposons $a_n\in[2;\alpha]$ pour un entier naturel $n$. Par croissance, l’image de $a_n$ est comprise entre $f(2)$ et $f(\alpha)$.

Le signe de $g(2)$ donne $f(2)>2$. Comme $g(\alpha)=0$, on a $f(\alpha)=\alpha$.

Ainsi $a_{n+1}=f(a_n)$ appartient à $[2;\alpha]$. Par récurrence, pour tout entier naturel $n$,

$$
\boxed{a_n\in[2;\alpha]}
$$

### Q2

#### Solution

Pour tout $n\in\mathbb N$,

$$
a_{n+1}-a_n=g(a_n)
$$

Comme $a_n\in[2;\alpha]$, le tableau de signes donne $g(a_n)\geq0$. **La suite $(a_n)$ est croissante.**

### Q3

#### Solution

La suite $(a_n)$ est croissante et majorée par $\alpha$. **Elle converge** par le théorème de convergence des suites monotones.

### Q4

#### Solution

Soit $\ell\in[2;\alpha]$ la limite de $(a_n)$. Par continuité de $f$ sur cet intervalle, l’égalité $a_{n+1}=f(a_n)$ donne, par passage à la limite,

$$
\ell=f(\ell)
$$

Ainsi $g(\ell)=0$. L’unicité de la solution de cette équation sur $[2;+\infty[$ donne

$$
\boxed{\lim_{n\to+\infty}a_n=\alpha}
$$

## Exercice 3 — Partie C

### Q1

#### Solution

La partie B donne $a_n\leq\alpha$. Par décroissance, pour tout $k\geq n$, on a $b_k\leq b_n$. En passant à la limite sur $k$, on obtient $\alpha\leq b_n$. Ainsi, pour tout entier naturel $n$,

$$
\boxed{a_n\leq b_n}
$$

### Q2.a

#### Solution

Après $n$ tours de boucle, les variables `a` et `b` contiennent $a_n$ et $b_n$. Pour `p = 2`, la boucle se poursuit tant que $b_n-a_n>0{,}01$.

Les deux derniers rangs examinés donnent les valeurs approchées suivantes.

$$
\begin{array}{c|rr}
n & a_n & b_n-a_n\\ \hline
8 & 4{,}039450 & 0{,}013135\\
9 & 4{,}043584 & 0{,}006033
\end{array}
$$

Comme $b_n-a_n$ décroît, le programme atteint le seuil pour la première fois au rang $9$. **`algo(2)` renvoie $9$ et $4{,}044$ au millième pour la seconde valeur.**

### Q2.b

#### Solution

Le nombre $9$ est le premier rang où l’intervalle $[a_n;b_n]$ a une longueur inférieure ou égale à $10^{-2}$.

La seconde valeur renvoyée, avant arrondi, est $a_9$, la borne inférieure de l’intervalle obtenu. Puisque $\alpha$ se trouve dans cet intervalle,

$$
\boxed{|\alpha-a_9|\leq10^{-2}}
$$

**Le terme $a_9$ fournit une approximation de $\alpha$ par défaut à $10^{-2}$ près.**

## Exercice 4 — Partie A

### Q1

#### Solution

- La courbe de $f$ est **$C_1$**.
- La courbe de $f'$ est **$C_3$**.
- La courbe de $f''$ est **$C_2$**.

## Exercice 4 — Partie B

### Q1

#### Solution

La dérivée de $g(x)=(x^2-3x)\mathrm e^{-x}$ est donnée par

$$
g'(x)=(2x-3)\mathrm e^{-x}-(x^2-3x)\mathrm e^{-x}
$$

En ajoutant $g(x)$, on obtient

$$
g'(x)+g(x)=(2x-3)\mathrm e^{-x}
$$

**La fonction $g$ est une solution particulière de $(E)$.**

### Q2

#### Solution

L’équation $y'+y=0$ s’écrit $y'=-y$. Sur $\mathbb R$, ses solutions sont les fonctions de la forme

$$
\boxed{y(x)=\lambda\mathrm e^{-x}}
$$

où $\lambda\in\mathbb R$.

### Q3

#### Solution

Si $y$ résout $(E)$, on soustrait les deux équations. La différence $y-g$ vérifie alors l’équation homogène $(y-g)'=-(y-g)$.

Réciproquement, la somme de $g$ et d’une solution de l’équation homogène résout $(E)$, par linéarité de l’expression $y'+y$. Les solutions sur $\mathbb R$ sont donc les fonctions

$$
\boxed{y(x)=(x^2-3x+\lambda)\mathrm e^{-x}}
$$

où $\lambda\in\mathbb R$.

### Q4

#### Solution

Dans la famille précédente, la valeur en $0$ est $\lambda$. La condition $f(0)=2$ impose $\lambda=2$. L’unique solution cherchée est

$$
\boxed{f(x)=(x^2-3x+2)\mathrm e^{-x}}
$$

## Exercice 4 — Partie C

### Q1

#### Solution

On factorise

$$
x^2-3x+2=(x-1)(x-2)
$$

Comme l’exponentielle est strictement positive, le signe de $f$ est celui du produit des deux facteurs.

$$
\begin{array}{c|ccccc}
x & ]-\infty;1[ & 1 & ]1;2[ & 2 & ]2;+\infty[\\ \hline
f(x) & + & 0 & - & 0 & +
\end{array}
$$

### Q2.a

#### Solution

Lorsque $x$ tend vers $-\infty$, les deux facteurs $\mathrm e^{-x}$ et $x^2-3x+2$ tendent vers $+\infty$. Par produit,

$$
\boxed{\lim_{x\to-\infty}f(x)=+\infty}
$$

### Q2.b

#### Solution

On écrit

$$
f(x)=\frac{x^2}{\mathrm e^x}-3\frac{x}{\mathrm e^x}+\frac{2}{\mathrm e^x}
$$

Par croissance comparée de l’exponentielle et des puissances, chaque terme tend vers $0$ en $+\infty$. Donc

$$
\boxed{\lim_{x\to+\infty}f(x)=0}
$$

### Q3.a

#### Solution

En posant $P(x)=x^2-3x+2$, on intègre par parties une première fois avec la primitive $-\mathrm e^{-x}$ de $\mathrm e^{-x}$.

$$
I=\big[-P(x)\mathrm e^{-x}\big]_0^1+\int_0^1(2x-3)\mathrm e^{-x}\,\mathrm dx
$$

La seconde intégration par parties, avec la même primitive, donne

$$
\int_0^1(2x-3)\mathrm e^{-x}\,\mathrm dx
=\big[-(2x-3)\mathrm e^{-x}\big]_0^1+2\int_0^1\mathrm e^{-x}\,\mathrm dx
$$

En évaluant les termes aux bornes, on obtient

$$
I=2+\frac{1}{\mathrm e}-3+2\left(1-\frac{1}{\mathrm e}\right)
$$

$$
\boxed{I=1-\frac{1}{\mathrm e}}
$$

### Q3.b

#### Solution

La fonction $f$ est positive ou nulle sur $[0;1]$. **$I$ est l’aire, en unités d’aire, du domaine délimité par $\mathcal C_f$, l’axe des abscisses et les droites d’équations $x=0$ et $x=1$.**

## Exercice 4 — Partie D

### Q1

#### Solution

L’équation de la tangente $(T_a)$ est

$$
y=f'(a)(x-a)+f(a)
$$

L’ordonnée à l’origine est donc $h(a)=f(a)-af'(a)$. La dérivée de $f$ vaut

$$
f'(x)=(-x^2+5x-5)\mathrm e^{-x}
$$

En remplaçant $f(a)$ et $f'(a)$ dans $h(a)$, on obtient

$$
\boxed{h(a)=(a^3-4a^2+2a+2)\mathrm e^{-a}}
$$

### Q2

#### Solution

La tangente $(T_a)$ passe par l’origine exactement lorsque $h(a)=0$. En dérivant $h(a)=f(a)-af'(a)$, on trouve $h'(a)=-af''(a)$. Or

$$
f''(a)=(a-2)(a-5)\mathrm e^{-a}
$$

Ainsi $h$ est strictement croissante sur $]-\infty;0]$, strictement décroissante sur $[0;2]$ et strictement croissante sur $[2;4]$. Les valeurs suivantes donnent les changements de signe.

$$
\begin{array}{c|ccccc}
a & -1 & 0 & 1 & 2 & 4\\ \hline
h(a) & -5\mathrm e & 2 & \mathrm e^{-1} & -2\mathrm e^{-2} & 10\mathrm e^{-4}
\end{array}
$$

Par continuité et stricte monotonie sur les intervalles indiqués, il existe une racine dans chacun des intervalles $]-1;0[$, $]1;2[$ et $]2;4[$, et chacune est unique sur son intervalle de monotonie. Pour $a\geq4$, le polynôme s’écrit $a^2(a-4)+2a+2$, strictement positif. Il reste donc exactement trois abscisses de tangence.

À chacune de ces abscisses, la pente vaut $f(a)/a$. D’après le signe de $f$, les deux premières pentes sont négatives et la troisième est positive. Les deux premières diffèrent puisque $f''$ est strictement positive sur $]-\infty;2[$ et que $f'$ y est donc strictement croissante. **Il y a exactement trois tangentes distinctes passant par l’origine.**

## Bilan

La perpendiculaire au plan donne le projeté nécessaire au calcul de distance. En probabilités, les calculs changent d’échelle entre un tirage, un sondage et la moyenne de 150 sondages. L’étude du signe de $f(x)-x$ et la continuité de $f$ permettent d’établir la convergence de la suite et d’en identifier la limite. Enfin, le nombre de tangentes par l’origine se déduit des zéros de leur ordonnée à l’origine et de la comparaison de leurs pentes.

# Bac général Terminale — Mathématiques (spécialité) — Métropole jour 1 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c290abfddbb7e5ec1a0e3e39061efa5a7fb4b74f#diff-fc5996454121ad92e67e4dc9a4100ae7bd87a8423fc642cb6f39986956b7301d) |

## Présentation du sujet

L’épreuve du 16 juin 2026 dure quatre heures. La calculatrice est autorisée dans les conditions de l’énoncé. Les quatre exercices sont obligatoires.

- L’exercice 1 (5 points) étudie les réservations d’une famille, puis le montant payé après une remise et la concentration de sa moyenne sur un échantillon.
- L’exercice 2 (4 points) demande de justifier trois affirmations de géométrie dans l’espace et une affirmation de dénombrement.
- L’exercice 3 (6 points) modélise le chauffage par une équation différentielle et le refroidissement par une suite récurrente.
- L’exercice 4 (5 points) exploite un graphique, puis étudie une fonction logarithmique et calcule une aire.

## Exercice 1 — Partie A

### Q1.a

#### Solution

L’énoncé indique que 75 % des familles réservent une cabine.

$$\boxed{P(C)=0{,}75}$$

### Q1.b

#### Solution

L’énoncé donne $P(V)=0{,}30$ et $P_V(C)=0{,}80$. Les deux autres pointillés s’obtiennent en prenant le complément à 1 sur les branches de même origine.

```text
Départ
├── 0,30 → V
│   ├── 0,80 → C
│   └── 0,20 → C contraire
└── 0,70 → V contraire
    ├───────→ C
    └───────→ C contraire
```

### Q2

#### Solution

Le produit des probabilités sur le chemin passant par $V$ puis par $C$ donne

$$P(V\cap C)=0{,}30\times0{,}80$$

$$\boxed{P(V\cap C)=0{,}24}$$

### Q3

#### Solution

La famille a réservé une cabine, donc on conditionne par $C$.

$$P_C(V)=\frac{P(V\cap C)}{P(C)}$$

$P_C(V)=\frac{0{,}24}{0{,}75}$

$\boxed{P_C(V)=0{,}32}$

### Q4

#### Solution

Par la formule des probabilités totales sur la partition formée par $V$ et $\overline V$,

$$P(\overline V\cap C)=P(C)-P(V\cap C)$$

$$P(\overline V\cap C)=0{,}51$$

On divise par la probabilité de $\overline V$.

$$P_{\overline V}(C)=\frac{0{,}51}{0{,}70}$$

$$\boxed{P_{\overline V}(C)\approx0{,}73}$$

**Parmi les familles sans réservation d’emplacement pour un véhicule, environ 73 % réservent une cabine.**

## Exercice 1 — Partie B

### Q1

#### Solution

D’après la loi de $X$,

$$E(X)=0\times0{,}19+70\times0{,}06+100\times0{,}51+170\times0{,}24$$

$$\boxed{E(X)=96}$$

L’espérance du carré de $X$ vaut

$$E(X^2)=0^2\times0{,}19+70^2\times0{,}06+100^2\times0{,}51+170^2\times0{,}24$$

$$E(X^2)=12\,330$$

En développant le carré dans $V(X)=E((X-E(X))^2)$ et en appliquant la linéarité de l’espérance, on obtient $V(X)=E(X^2)-E(X)^2$.

$$V(X)=12\,330-96^2$$

$$\boxed{V(X)=3\,114}$$

### Q2.a

#### Solution

Le total avant remise vaut $X+Y$. La remise de 40 % laisse à payer 60 % de ce montant.

$$\boxed{Z=0{,}6(X+Y)}$$

### Q2.b

#### Solution

Par linéarité de l’espérance,

$$E(Z)=0{,}6\bigl(E(X)+E(Y)\bigr)$$

$$E(Z)=0{,}6(96+104)$$

$$\boxed{E(Z)=120}$$

Les variables $X$ et $Y$ sont indépendantes, donc leurs variances s’ajoutent. Le facteur $0{,}6$ intervient au carré dans la variance.

$$V(Z)=0{,}6^2\bigl(V(X)+V(Y)\bigr)$$

$$V(Z)=0{,}36(3\,114+1\,686)$$

$$\boxed{V(Z)=1\,728}$$

### Q3.a

#### Solution

Par linéarité de l’espérance et puisque chaque $Z_k$ suit la loi de $Z$,

$$E(M_n)=\frac{E(Z_1)+\dots+E(Z_n)}{n}$$

$$E(M_n)=\frac{n\times120}{n}$$

$$\boxed{E(M_n)=120}$$

Comme les $Z_k$ sont indépendantes,

$$V(M_n)=\frac{V(Z_1)+\dots+V(Z_n)}{n^2}$$

$$V(M_n)=\frac{n\times1\,728}{n^2}$$

$$\boxed{V(M_n)=\frac{1\,728}{n}}$$

### Q3.b

#### Solution

Notons $A_n$ l’événement $114<M_n<126$. Son complément est l’événement où l’écart de $M_n$ à son espérance 120 vaut au moins 6. L’inégalité de Bienaymé-Tchebychev donne

$$P(\overline{A_n})\le\frac{V(M_n)}{6^2}$$

On obtient donc

$$P(A_n)\ge 1-\frac{48}{n}$$

Pour que ce minorant atteigne au moins $0{,}85$, il faut et il suffit que

$$\frac{48}{n}\le 0{,}15$$

Cela équivaut à

$$\boxed{n\ge320}$$

**À partir de 320 familles, la probabilité que le montant moyen payé après remise pour les suppléments et les extras soit strictement compris entre 114 € et 126 € est d’au moins 85 % d’après cette inégalité.**

## Exercice 2

### Q1.a

#### Solution

Un vecteur normal au plan $(P)$ est $\vec n=(-1\,;1\,;-5)$. Or

$$\overrightarrow{AB}=\begin{pmatrix}-1\\1\\-5\end{pmatrix}$$

La droite $(AB)$ est donc orthogonale au plan $(P)$. Le milieu de $[AB]$ est $I(2{,}5\,;0{,}5\,;-0{,}5)$. Ses coordonnées vérifient l’équation du plan.

$$-2{,}5+0{,}5-5(-0{,}5)-0{,}5=0$$

**L’affirmation 1 est vraie.**

### Q1.b

#### Solution

Tout point de $(AB)$ a pour coordonnées $(3-s\,;s\,;2-5s)$ pour un réel $s$. Il vérifie donc $x+y=3$. En additionnant les deux premières coordonnées de la représentation paramétrique de $(d)$, on obtient $x+y=-1{,}5$ pour tout point de $(d)$. Ces deux conditions sont incompatibles.

**L’affirmation 2 est fausse.**

### Q1.c

#### Solution

On calcule les vecteurs issus de $C$.

$$\overrightarrow{CA}=\begin{pmatrix}1{,}5\\3\\3\end{pmatrix}$$

$$\overrightarrow{CB}=\begin{pmatrix}0{,}5\\4\\-2\end{pmatrix}$$

Le produit scalaire vaut

$$\overrightarrow{CA}\cdot\overrightarrow{CB}=1{,}5\times0{,}5+3\times4+3\times(-2)$$

$$\overrightarrow{CA}\cdot\overrightarrow{CB}=6{,}75$$

Les longueurs sont $CA=\sqrt{1{,}5^2+3^2+3^2}$ et $CB=\sqrt{0{,}5^2+4^2+(-2)^2}$. Chacune vaut $4{,}5$. On divise le produit scalaire par le produit des longueurs pour obtenir le cosinus.

$$\cos(\widehat{ACB})=\frac{6{,}75}{4{,}5^2}$$

$$\cos(\widehat{ACB})=\frac{1}{3}$$

L’angle de cosinus $1/3$ mesure environ $70{,}5288^\circ$, soit $70{,}5^\circ$ au dixième de degré.

**L’affirmation 3 est vraie.**

### Q2

#### Solution

Sur la porte A, l’ordre compte. Il y a $8\times7\times6$ codes possibles, soit 336. Sur la porte B, un code est un choix de quatre symboles parmi huit. Il y a donc $\binom{8}{4}$ codes possibles, soit 70. L’équiprobabilité donne à Titouan une probabilité de succès de $1/70$ et à Clotilde une probabilité de $1/336$.

$$\frac{1}{70}>\frac{1}{336}$$

**L’affirmation 4 est vraie.**

## Exercice 3 — Partie A — Phase de chauffage

### Q1

#### Solution

La fonction constante égale à 26 est une solution particulière, car $0{,}035\times26=0{,}91$. Pour toute solution $y$, la fonction $y-26$ vérifie l’équation homogène $w'=-0{,}035w$. Les solutions sur $[0\,;+\infty[$ sont donc les fonctions suivantes, où $k$ est un réel quelconque.

$$\boxed{y(t)=26+ke^{-0{,}035t}}$$

### Q2

#### Solution

L’expression générale donne $T(0)=26+k$. Comme $T(0)=18$, on obtient $k=-8$. Ainsi, pour tout $t$ de $[0\,;+\infty[$,

$$\boxed{T(t)=26-8e^{-0{,}035t}}$$

### Q3

#### Solution

L’équation $T(t)=20$ équivaut à

$$e^{-0{,}035t}=\frac34$$

En prenant le logarithme népérien,

$$-0{,}035t=\ln\!\left(\frac34\right)$$

L’unique solution est positive et vaut

$$t=\frac{\ln(4/3)}{0{,}035}$$

Cette durée représente environ $82{,}19$ minutes, puisque l’unité de $t$ est la dizaine de minutes. **La pièce atteint 20 °C au bout d’environ 1 h 22 min, à la minute près.**

### Q4

#### Solution

L’exponentielle est strictement positive, donc $T(t)<26$ pour tout $t\ge0$. **Même en cas de panne, le modèle maintient la température sous 28 °C.**

## Exercice 3 — Partie B — Phase de refroidissement

### Q1

#### Solution

Au rang $n=0$, on a $u_0=20$ et $e^{-0{,}1\times0}=1$.

$$u_1=0{,}965\times20+0{,}35+0{,}07$$

$$\boxed{u_1=19{,}72}$$

### Q2

#### Solution

Au rang 0, $u_0$ vaut 20 et dépasse 10. Supposons que $u_n>10$ pour un entier naturel $n$. La relation de récurrence donne

$$u_{n+1}-10=0{,}965(u_n-10)+0{,}07e^{-0{,}1n}$$

Les deux termes de droite sont strictement positifs d’après l’hypothèse de récurrence et la positivité de l’exponentielle. Ainsi $u_{n+1}>10$. Par récurrence, **$u_n>10$ pour tout entier naturel $n$.**

### Q3

#### Solution

La suite $(u_n)$ est décroissante d’après l’énoncé et minorée par 10 d’après la question précédente. **Elle converge par le théorème de convergence des suites monotones.**

### Q4.a

#### Solution

Les suites $(u_n)$ et $(u_{n+1})$ ont la même limite $\ell$. Comme $-0{,}1n$ tend vers $-\infty$, le terme exponentiel tend vers 0. En passant à la limite dans la relation de récurrence, on obtient

$$\boxed{\ell=0{,}965\ell+0{,}35}$$

### Q4.b

#### Solution

L’équation obtenue donne

$$0{,}035\ell=0{,}35$$

$$\boxed{\ell=10}$$

**Si la phase de refroidissement se prolongeait indéfiniment, la température de la pièce tendrait vers 10 °C.**

### Q5.a

#### Solution

On poursuit tant que la température est strictement supérieure à 18 °C. La valeur de $u_{n+1}$ se calcule à partir de $u_n$ et du rang $n$, avant d’incrémenter ce rang.

```python
from math import exp

def marche():
    n = 0
    u = 20
    while u > 18:
        u = 0.965 * u + 0.35 + 0.07 * exp(-0.1 * n)
        n = n + 1
    return n
```

La convergence vers 10 assure l’arrêt de la boucle. La fonction renvoie **le premier rang auquel la température est inférieure ou égale à 18 °C**.

### Q5.b

#### Solution

En itérant la relation de récurrence, on obtient

$$u_7\approx18{,}122$$

$$u_8\approx17{,}872$$

La suite étant décroissante, le rang 8 est le premier pour lequel la température est inférieure ou égale à 18 °C. **Le chauffage redémarre au bout de 8 dizaines de minutes, soit 80 minutes.**

## Exercice 4 — Partie A

### Q1

#### Solution

Le point $A(0\,;1)$ appartient à la courbe, donc $f(0)=1$. L’expression de $f$ en 0 donne $f(0)=a$, car $\ln 1=0$.

$$\boxed{a=1}$$

### Q2.a

#### Solution

Le nombre $f'(0)$ est le coefficient directeur de la tangente $T_A$. Sur le graphique, $T_A$ passe par $A(0\,;1)$ et par le point de coordonnées $(1\,;5)$.

$$f'(0)=\frac{5-1}{1-0}$$

$$\boxed{f'(0)=4}$$

### Q2.b

#### Solution

Au voisinage de l’abscisse 1, la courbe est concave. Les pentes des tangentes diminuent quand on se déplace vers la droite dans ce voisinage. On en déduit $f''(1)\le 0$.

Pour vérifier que l’inégalité est stricte, on peut dériver l’expression de $f'$ obtenue en Q3.a avec la valeur de $b$ trouvée en Q3.b.

$$f''(x)=\frac{4(2\ln(x+1)-3)}{(x+1)^3}$$

Ainsi $f''(1)=\ln 2-\frac32$. Comme $\ln 2<1$, on a bien

$$\boxed{f''(1)<0}$$

### Q3.a

#### Solution

Pour $x>-1$, la dérivée de $b\ln(x+1)$ est $\frac{b}{x+1}$ et celle de $x+1$ vaut 1. La dérivation du quotient donne

$$f'(x)=\frac{\dfrac{b}{x+1}(x+1)-b\ln(x+1)}{(x+1)^2}$$

$$\boxed{f'(x)=\frac{b(1-\ln(x+1))}{(x+1)^2}}$$

### Q3.b

#### Solution

La formule précédente donne $f'(0)=b$. La lecture de la tangente en Q2.a donne $f'(0)=4$.

$$\boxed{b=4}$$

## Exercice 4 — Partie B

### Q1

#### Solution

Par croissance comparée, $\frac{\ln u}{u}$ tend vers 0 quand $u$ tend vers $+\infty$. En prenant $u=x+1$ dans l’expression de $f$,

$$\lim_{x\to+\infty}f(x)=1$$

**La droite d’équation $y=1$ est une asymptote horizontale en $+\infty$.**

### Q2

#### Solution

Pour $x>-1$, l’inéquation $1-\ln(x+1)>0$ équivaut à $\ln(x+1)<1$. Par stricte croissance de l’exponentielle, cette condition équivaut à $x+1<e$. **L’ensemble des solutions est $]-1\,;e-1[$.**

### Q3

#### Solution

Le signe de $f'$ est celui de $1-\ln(x+1)$ puisque le facteur $\frac{4}{(x+1)^2}$ est strictement positif. La dérivée est strictement positive avant $e-1$, nulle en $e-1$ et strictement négative après. Avec la limite admise en $-1$ et celle de Q1, on obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
x & -1 & & e-1 & & +\infty \\ \hline
f'(x) & & + & 0 & - & \\ \hline
f(x) & -\infty & \nearrow & 1+\dfrac{4}{e} & \searrow & 1
\end{array}
$$

**Le maximum est atteint en $e-1$.** Comme $\ln e=1$, sa valeur exacte est

$$\boxed{f(e-1)=1+\frac4e}$$

### Q4

#### Solution

Comme $e-1<2$, la fonction $f$ est continue et strictement décroissante sur $[2\,;+\infty[$. On a $f(2)=1+\frac43\ln3$. Or $3>e$, donc $\ln3>1$ et $f(2)>1{,}5$. La limite de $f$ en $+\infty$ vaut 1, donc il existe un réel $R>2$ tel que $f(R)<1{,}5$.

Par le théorème des valeurs intermédiaires sur $[2\,;R]$, il existe une solution. La stricte décroissance garantit son unicité sur $[2\,;+\infty[$. La calculatrice donne $f(25{,}09)>1{,}5$ et $f(25{,}10)<1{,}5$. La solution est donc comprise entre $25{,}09$ et $25{,}10$. **Son arrondi au dixième est $25{,}1$.**

### Q5.a

#### Solution

La fonction $F$ définie par $F(x)=\frac12(\ln(x+1))^2$ est une primitive de $x\mapsto\frac{\ln(x+1)}{x+1}$ sur $[0\,;2]$, par dérivation d’un carré. Comme $\ln 1=0$, l’évaluation aux bornes donne

$$\boxed{\int_0^2\frac{\ln(x+1)}{x+1}\,dx=\frac12(\ln 3)^2}$$

### Q5.b

#### Solution

Pour $x$ dans $[0\,;2]$, on a $x+1\ge1$ et $\ln(x+1)\ge0$. Ainsi $f(x)\ge1$ sur cet intervalle. L’aire $\mathcal A$ entre la courbe et l’axe des abscisses vaut donc $\int_0^2 f(x)\,dx$. Par linéarité de l’intégrale,

$$\mathcal A=2+4\int_0^2\frac{\ln(x+1)}{x+1}\,dx$$

On obtient **$2+2(\ln 3)^2$ unités d’aire**.

## Bilan

L’inégalité de Bienaymé-Tchebychev garantit le seuil de 85 % à partir de 320 familles. Les affirmations 1, 3 et 4 de l’exercice 2 sont vraies, et la deuxième est fausse. Dans le modèle thermique, le chauffage atteint 20 °C en 1 h 22 min environ et redémarre au bout de 80 min de refroidissement. La fonction de l’exercice 4 atteint son maximum $1+4/e$ en $e-1$ et délimite sur $[0\,;2]$ une aire de $2+2(\ln 3)^2$ unités d’aire.

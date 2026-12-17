# Bac général Terminale — Mathématiques (spécialité) — Polynésie, septembre 2025, jour 1 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/204da465f361be35eece1c0c00e5457f9374c456#diff-c7c6859844907a00288516ced121c51fa83b989f4d94c99c1dc568b1e144956e) |

## Présentation du sujet

L’épreuve dure quatre heures et comprend quatre exercices de cinq points. Elle porte successivement sur les probabilités, la modélisation d’une population par des équations différentielles, l’étude d’une suite récurrente avec Python, puis cinq affirmations d’intégration, de dénombrement et de géométrie dans l’espace.

## Exercice 1 · Partie A

### Q1

#### Solution

Dans l’arbre, « non A » désigne le choix de la formation classique et « non R » l’échec à la première tentative.

```text
Départ
├── 0,16 → A
│   ├── 0,747 → R
│   └── 0,253 → non R
└── 0,84 → non A
    ├── 0,568 → R
    └── 0,432 → non R
```

### Q2

#### Solution

**a.** Les événements $A$ et $\overline A$ forment une partition. Par la formule des probabilités totales,

$$P(R)=P(A)P_A(R)+P(\overline A)P_{\overline A}(R)$$

$$P(R)=0{,}16\times0{,}747+0{,}84\times0{,}568$$

$$\boxed{P(R)=0{,}59664}$$

**b.** La probabilité arrondie $0{,}597$ indique qu’environ **59,7 % des jeunes considérés obtiennent le permis à la première tentative**, toutes formations confondues.

### Q3

#### Solution

La probabilité cherchée est $P_R(A)$. Par définition,

$$P_R(A)=\frac{P(A)P_A(R)}{P(R)}$$

Avec la valeur de $P(R)$ retenue par l’énoncé,

$$P_R(A)\approx\frac{0{,}16\times0{,}747}{0{,}597}$$

$$\boxed{P_R(A)\approx0{,}200}$$

### Q4

#### Solution

Notons $p$ la proportion de jeunes qui suivent la conduite accompagnée, les taux de réussite par formation étant maintenus. La formule des probabilités totales donne

$$P(R)=0{,}747p+0{,}568(1-p)$$

$$P(R)=0{,}568+0{,}179p$$

Comme $0{,}179$ est positif, la condition $P(R)>0{,}70$ équivaut à

$$\boxed{p>\frac{0{,}132}{0{,}179}}$$

La proportion doit être strictement supérieure à $\frac{132}{179}$, soit un seuil d’environ **73,743 %**.

## Exercice 1 · Partie B

### Q1

#### Solution

Chaque candidat donne lieu à une épreuve de Bernoulli dont le succès est l’obtention du permis à la première tentative, de probabilité $0{,}747$. Les dix épreuves sont indépendantes et $X$ compte leurs succès. Ainsi,

$$\boxed{X\sim\mathcal B(10\,;0{,}747)}$$

### Q2

#### Solution

Soit $S$ l’événement où au moins six des dix candidats réussissent. Son complément correspond à $X\le5$. En posant $p=0{,}747$, on obtient

$$P(S)=1-\sum_{k=0}^{5}\binom{10}{k}p^k(1-p)^{10-k}$$

$$\boxed{P(S)\approx0{,}918}$$

Il y a donc environ **91,8 % de chances qu’au moins six des dix candidats obtiennent leur permis à la première tentative**.

### Q3

#### Solution

Pour une loi binomiale $\mathcal B(n\,;p)$, on a $E(X)=np$ et $V(X)=np(1-p)$. Ici,

$$E(X)=10\times0{,}747$$

$$\boxed{E(X)=7{,}47}$$

$$V(X)=10\times0{,}747\times0{,}253$$

$$\boxed{V(X)=1{,}88991}$$

Au millième, $V(X)\approx1{,}890$.

### Q4

#### Solution

**a.** Les deux groupes de candidats sont disjoints, donc **$Z=X+Y$**. Par linéarité de l’espérance,

$$E(Z)=E(X)+E(Y)$$

$$\boxed{E(Z)=30}$$

Les variables $X$ et $Y$ sont indépendantes. Ainsi,

$$V(Z)=V(X)+V(Y)$$

$$\boxed{V(Z)=11{,}69991}$$

Au millième, $V(Z)\approx11{,}700$.

**b.** Obtenir moins de $20$ ou plus de $40$ réussites revient à avoir $\lvert Z-30\rvert>10$. Cet événement est inclus dans $D=\{\lvert Z-30\rvert\ge10\}$. L’inégalité de Bienaymé–Tchebychev donne

$$P(D)\le\frac{V(Z)}{10^2}$$

Le majorant vaut $0{,}1169991$. **La probabilité demandée est strictement inférieure à $0{,}12$.**

## Exercice 2 · Partie A — Modèle 1

### Q1

#### Solution

Les solutions de $(E_1)$ sont de la forme $y(x)=10+Ce^{0{,}05x}$, avec $C\in\mathbb R$, car $10$ est la solution constante et l’équation homogène associée est $y'=0{,}05y$. La condition initiale impose $10+C=50$, d’où

$$\boxed{y(x)=10+40e^{0{,}05x}}$$

### Q2

#### Solution

On évalue $10+40e^{0{,}05x}$ en prenant pour $x$ le nombre d’années écoulées depuis 2000.

$$
\begin{array}{c|r|r|r}
\text{Année} & x\ \text{(ans)} & \text{Effectif recensé} & \text{Effectif modélisé au centième}\\
\hline
2000 & 0 & 50 & 50{,}00\\
2005 & 5 & 64 & 61{,}36\\
2010 & 10 & 80 & 75{,}95\\
2015 & 15 & 100 & 94{,}68
\end{array}
$$

**Le modèle coïncide avec le recensement initial et sous-estime l’effectif lors des trois recensements suivants.**

## Exercice 2 · Partie B — Modèle 2

### Q1

#### Solution

La formule de $f$ donne $f(0)=\frac{800}{1+15}$, donc **$f(0)=50$**. Le dénominateur est strictement positif pour tout réel $x$, ce qui permet d’étendre la formule à $\mathbb R$. Puisque $0{,}00125\times800=1$,

$$1-0{,}00125 f(x)=\frac{15e^{-0{,}05x}}{1+15e^{-0{,}05x}}$$

Il vient

$$0{,}05 f(x)\bigl(1-0{,}00125 f(x)\bigr)=\frac{600e^{-0{,}05x}}{(1+15e^{-0{,}05x})^2}$$

La ligne 2 du calcul formel donne cette même expression pour $f'(x)$. **La fonction $f$ vérifie $(E_2)$ et la condition initiale.**

### Q2

#### Solution

L’année $2050$ correspond à $x=50$. On calcule

$$f(50)=\frac{800}{1+15e^{-2{,}5}}$$

$$f(50)\approx358{,}54$$

Le modèle prévoit **359 individus en 2050** à l’unité près.

### Q3

#### Solution

Comme $e^{-0{,}05x}$ tend vers $0$ quand $x$ tend vers $+\infty$, le dénominateur de $f$ tend vers $1$. Ainsi,

$$\boxed{\lim_{x\to+\infty} f(x)=800}$$

La courbe $C$ admet la droite **$y=800$ comme asymptote horizontale** en $+\infty$. Selon le modèle, **l’effectif de la population tend vers 800 individus** à long terme.

### Q4

#### Solution

La formule donnée pour $f'$ a un numérateur strictement positif et un dénominateur strictement positif sur $[0\,;+\infty[$. Ainsi, **$f$ est strictement croissante sur $[0\,;+\infty[$**.

### Q5

#### Solution

La condition $15e^{-0{,}05x}-1\ge0$ équivaut à

$$e^{-0{,}05x}\ge\frac1{15}$$

Par croissance du logarithme sur $]0\,;+\infty[$, cela équivaut à

$$-0{,}05x\ge-\ln(15)$$

La division par $-0{,}05$ inverse le sens de l’inégalité. On obtient bien

$$\boxed{x\le20\ln(15)}$$

### Q6

#### Solution

**a.** Posons $a=20\ln(15)$. Le facteur $\frac{30e^{-0{,}05x}}{(1+15e^{-0{,}05x})^3}$ dans $f''$ est positif.

D’après la question 5, $f''$ est strictement positive pour $0\le x<a$, nulle en $a$ et strictement négative pour $x>a$.

Ainsi, **$f$ est convexe sur $[0\,;a]$ et concave sur $[a\,;+\infty[$**. Le changement de signe de $f''$ en $a$ donne un unique point d’inflexion.

Comme $15e^{-0{,}05a}=1$, on obtient $f(a)=400$. Le point d’inflexion est **$I\bigl(20\ln(15)\,;400\bigr)$**.

**b.** La vitesse de croissance est $f'$. Le signe de $f''$ montre que $f'$ croît jusqu’à $a$ puis décroît. Comme $20\ln(15)\approx54{,}16$, **la direction a raison**. La vitesse augmente pendant environ **54,16 ans après 2000**, puis diminue.

## Exercice 3 · Partie A — Exploitation de programmes Python

### Q1

#### Solution

```python
from math import log


def suite(k):
    L = []
    u = 5
    for i in range(k):
        L.append(u)
        u = 2 + log(u**2 - 3)
    return L
```

À chaque passage, le terme courant est ajouté à la liste avant le calcul du terme suivant. La fonction renvoie donc **la liste des termes de $u_0$ à $u_{k-1}$**, vide pour $k=0$.

### Q2

#### Solution

Les valeurs affichées augmentent avec des écarts de plus en plus petits. On conjecture que **la suite est croissante et converge vers une valeur voisine de $5{,}164$**.

### Q3

#### Solution

La fonction commence avec $c=1$ et le met à $0$ dès qu’une valeur calculée est strictement supérieure à la suivante. Le résultat $1$ indique que les $10\,000$ valeurs calculées sont rangées dans l’ordre croissant au sens large. **L’affichage est donc compatible avec la conjecture de croissance.** Il porte sur un nombre fini de valeurs.

## Exercice 3 · Partie B — Étude de la convergence de la suite $(u_n)$

### Q1

#### Solution

Pour $x\ge2$, on a $x^2-3>0$ et

$$g'(x)=\frac{2x}{x^2-3}$$

Le numérateur et le dénominateur sont positifs. **La fonction $g$ est strictement croissante sur $[2\,;+\infty[$.**

### Q2

#### Solution

**a.** On montre par récurrence la propriété $4\le u_n\le u_{n+1}\le6$.

À l’initialisation, $u_0=5$ et $u_1=2+\ln(22)$. Comme $e^3<22$ et $22<e^4$, on obtient $5<u_1<6$. La propriété est donc vraie au rang $0$.

Supposons la propriété vraie au rang $n$. Par croissance de $g$, l’inégalité $u_n\le u_{n+1}$ donne

$$u_{n+1}\le u_{n+2}$$

De plus, à partir de $u_{n+1}\le6$, on trouve

$$u_{n+2}\le g(6)$$

Or $g(6)=2+\ln(33)$ et $33<e^4$, donc $g(6)<6$. Comme $u_{n+1}\ge4$ par hypothèse de récurrence, la propriété est vraie au rang $n+1$. On conclut que pour tout entier naturel $n$,

$$
\begin{aligned}
4 &\le u_n\\
u_n &\le u_{n+1}\\
u_{n+1} &\le 6
\end{aligned}
$$

**b.** La suite est croissante et majorée par $6$. Par le théorème de convergence des suites monotones, **$(u_n)$ converge**.

## Exercice 3 · Partie C — Étude de la valeur de la limite

### Q1

#### Solution

**a.** En dérivant $f(x)=g(x)-x$, on obtient pour $x\ge2$

$$f'(x)=\frac{(3-x)(x+1)}{x^2-3}$$

Les facteurs $x+1$ et $x^2-3$ sont positifs. Ainsi, $f$ est strictement croissante sur $[2\,;3]$ et strictement décroissante sur $[3\,;+\infty[$.

Comme $f(2)=0$, il y a une unique racine sur $[2\,;3]$ et $f(3)>0$. De plus, $f(6)=\ln(33)-4$ est négatif. Par continuité et stricte décroissance, il existe une unique racine sur $[3\,;+\infty[$, située dans $]3\,;6[$. L’équation **admet exactement deux solutions**.

**b.** La première racine est $\alpha=2$. À la calculatrice, $f(5{,}1641)\approx2{,}09\times10^{-5}$ et $f(5{,}1642)\approx-3{,}54\times10^{-5}$. La seconde racine est donc comprise entre $5{,}1641$ et $5{,}1642$. À $10^{-3}$ près,

$$\boxed{\beta\approx5{,}164}$$

### Q2

#### Solution

La limite $\ell$ appartient à $[4\,;6]$ d’après la partie B. Par continuité de $g$, on passe à la limite dans $u_{n+1}=g(u_n)$ et on obtient $\ell=g(\ell)$. Ainsi $f(\ell)=0$.

Parmi les deux solutions, seule $\beta$ appartient à $[4\,;6]$. D’où

$$\boxed{\ell=\beta}$$

La limite vaut environ **$5{,}164$** à $10^{-3}$ près.

## Exercice 4

### Q1

#### Solution

Par intégration par parties, en dérivant $\ln(x)$ et en intégrant $x$,

$$\int_1^e x\ln(x)\,\mathrm{d}x=\left[\frac{x^2}{2}\ln(x)\right]_1^e-\frac12\int_1^e x\,\mathrm{d}x$$

$$\int_1^e x\ln(x)\,\mathrm{d}x=\left[\frac{x^2}{2}\ln(x)-\frac{x^2}{4}\right]_1^e$$

Avec $\ln(1)=0$ et $\ln(e)=1$, il vient

$$\boxed{\int_1^e x\ln(x)\,\mathrm{d}x=\frac{e^2+1}{4}}$$

**L’affirmation 1 est vraie.**

### Q2

#### Solution

La formule des coefficients binomiaux donne

$$n\binom{n-1}{k-1}=\frac{n!}{(k-1)!(n-k)!}$$

Puisque $k!=k(k-1)!$, on a également

$$k\binom nk=\frac{n!}{(k-1)!(n-k)!}$$

**L’affirmation 2 est vraie.**

### Q3

#### Solution

Pour $t=-2$, les trois coordonnées données par la représentation de $d$ sont $(-1\,;-3\,;2)$. Ce sont celles de $A$, donc **l’affirmation 3 est vraie**.

### Q4

#### Solution

Un point commun doit vérifier les trois égalités de coordonnées. L’égalité des abscisses donne $t=2t'-2$. En substituant dans l’égalité des ordonnées, on trouve

$$4t'-3=-t'+2$$

On en déduit $t'=1$ et $t=0$. Or les cotes correspondantes valent $0$ sur $d$ et $2$ sur $d'$. L’intersection est vide et **l’affirmation 4 est fausse**.

### Q5

#### Solution

Le milieu $M$ de $[AB]$ a pour coordonnées $(-3\,;-4\,;4)$. En les substituant dans l’équation de $P$, on obtient

$$2(-3)-4-2(4)+18=0$$

Ainsi $M\in P$. Un vecteur normal à $P$ est $\vec n=(2\,;1\,;-2)$. Les coordonnées de $\overrightarrow{AB}$ sont $(-4\,;-2\,;4)$, d’où

$$\overrightarrow{AB}=-2\vec n$$

Le plan $P$ passe par $M$ et est orthogonal à $(AB)$. **L’affirmation 5 est vraie.**

## Bilan

- Le taux de réussite au premier essai est de 59,7 %. Dans l’auto-école, la probabilité de compter moins de 20 ou plus de 40 réussites est inférieure à $0{,}12$.
- Le second modèle de population prévoit 359 individus en 2050 et tend vers 800 à long terme.
- La suite converge vers la racine $\beta$, approchée par $5{,}164$.
- Les cinq affirmations finales sont dans l’ordre **vraie, vraie, vraie, fausse, vraie**.

# Bac général Terminale — Mathématiques (spécialité) — Polynésie, jour 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9c55cf06d5b2291a5028cd93414c0454d70d12d9#diff-bda0b0beb3628f44eb626fec53e3a6edca1dcb732ef40deb2e60ad5688a58dc9) |

## Présentation du sujet

L’épreuve dure quatre heures. La calculatrice en mode examen actif ou la calculatrice sans mémoire de type collège est autorisée. Les quatre exercices sont indépendants et les réponses doivent être justifiées.

Le sujet porte sur la géométrie dans l’espace, le refroidissement d’un matériau, un jeu de pile ou face avec relance et l’étude d’une suite définie par récurrence.

## Exercice 1 (4 points)

### Q1

#### Solution

Pour le vecteur $\vec n$ proposé, le produit scalaire avec $\overrightarrow{OC}$ vaut

$$
\vec n\cdot\overrightarrow{OC}=1\times 5+0\times 0+2\times(-3).
$$

Ce produit vaut $-1$. Or $\overrightarrow{OC}$ est un vecteur du plan $(OAC)$. **L’affirmation 1 est fausse.**

### Q2

#### Solution

Le paramètre $t=-2$ donne le point $C(5\,;0\,;-3)$ sur $\mathcal D$. Par ailleurs,

$$
\overrightarrow{AB}=\begin{pmatrix}-3\\1\\2\end{pmatrix}.
$$

$$
\overrightarrow{AC}=\begin{pmatrix}3\\-1\\-2\end{pmatrix}.
$$

On a donc $\overrightarrow{AC}=-\overrightarrow{AB}$ et $C$ appartient à $(AB)$. Un vecteur directeur de $\mathcal D$ est

$$
\vec d=\begin{pmatrix}-1\\1\\2\end{pmatrix}.
$$

Si $\vec d$ était proportionnel à $\overrightarrow{AB}$, leur deuxième coordonnée imposerait un coefficient de proportionnalité égal à $1$, ce que contredit leur première coordonnée. Les droites sont distinctes et ont $C$ en commun. **L’affirmation 2 est vraie.**

### Q3

#### Solution

Un vecteur normal à $\mathcal P$ est $\vec n_{\mathcal P}(1\,;5\,;-2)$. La droite $\mathcal D$ a pour vecteur directeur $\vec d(-1\,;1\,;2)$. Or

$$
\vec d\cdot\vec n_{\mathcal P}=-1+5-4.
$$

Le produit scalaire est nul. Pour $t=0$, le point de $\mathcal D$ a pour coordonnées $(3\,;2\,;1)$ et vérifie

$$
3+5\times 2-2\times 1+3=14.
$$

Cette valeur non nulle établit que ce point est extérieur au plan. La droite est donc strictement parallèle à $\mathcal P$. **L’affirmation 3 est vraie.**

### Q4

#### Solution

La moyenne des coordonnées de $B$ et de $C$ donne le point $A(2\,;1\,;-1)$ comme milieu du segment.

Le plan médiateur est perpendiculaire à $\overrightarrow{BC}$, de coordonnées $(6\,;-2\,;-4)$. Il admet donc le vecteur normal de coordonnées $(3\,;-1\,;-2)$ et son équation s’écrit

$$
3(x-2)-(y-1)-2(z+1)=0.
$$

En développant, on obtient $3x-y-2z-7=0$. **L’affirmation 4 est vraie.**

## Exercice 2 (5 points)

## Partie A

### Q1

#### Solution

L’équation $\left(\mathrm E\right)$ s’écrit $y'=-0{,}02y+m$. D’après la forme générale des solutions de $y'=ay+b$, pour $a\ne 0$, on a ici

$$
\boxed{y(t)=k\mathrm e^{-0{,}02t}+50m}.
$$

En effet, le terme constant $-b/a$ de la solution vaut $m/0{,}02$, soit $50m$. Le paramètre $k$ parcourt $\mathbb R$, ce qui justifie l’affichage.

### Q2

#### Solution

L’exponentielle $\mathrm e^{-0{,}02t}$ tend vers zéro lorsque le temps tend vers l’infini. La limite de $f$ vaut donc $50m$.

La température limite de 30 °C impose $50m=30$. Ainsi,

$$
\boxed{m=0{,}6}.
$$

### Q3

#### Solution

La condition $f(0)=210$ impose $k+30=210$, d’où $k=180$. Pour tout $t\ge 0$,

$$
\boxed{f(t)=180\mathrm e^{-0{,}02t}+30}.
$$

## Partie B

### Q1a

#### Solution

On repère l’intersection de la courbe avec l’horizontale d’ordonnée $50$, puis on projette ce point sur l’axe des temps. On lit une abscisse d’environ **110 secondes**.

### Q1b

#### Solution

La fonction $f$ est strictement décroissante, car sa dérivée vérifie

$$
f'(t)=-3{,}6\mathrm e^{-0{,}02t}
$$

et l’exponentielle est strictement positive. Le seuil $T$ est donc donné par $f(T)=50$, soit

$$
\mathrm e^{-0{,}02T}=\frac{50-30}{180}.
$$

En prenant le logarithme, on obtient

$$
-0{,}02T=\ln\left(\frac{1}{9}\right).
$$

Il vient

$$
\boxed{T=50\ln 9}.
$$

Cela donne $T\approx 109{,}86$ s. Le démoulage est possible pour $t>T$.

### Q2

#### Solution

Une primitive de $f$ est donnée par

$$
F(t)=-9000\mathrm e^{-0{,}02t}+30t.
$$

La valeur moyenne sur les $100$ premières secondes s’obtient par

$$
\overline f=\frac{1}{100}\int_0^{100} f(t)\,\mathrm dt.
$$

On évalue l’intégrale avec la primitive.

$$
\overline f=\frac{F(100)-F(0)}{100}.
$$

$$
\boxed{\overline f=30+90(1-\mathrm e^{-2})}.
$$

La température moyenne est d’environ **107,8 °C**.

## Exercice 3 (5 points)

## Partie A

### Q1

#### Solution

Les trois lancers sont des épreuves de Bernoulli indépendantes, de même probabilité $\frac12$ d’obtenir Face. La variable $X$ compte les succès. Ainsi,

$$
\boxed{X\sim\mathcal B\left(3,\frac12\right)}.
$$

### Q2

#### Solution

En notant $p_k$ la probabilité d’obtenir $k$ faces, la formule binomiale donne

$$
p_k=\binom{3}{k}\left(\frac12\right)^3.
$$

On obtient la loi suivante.

$$
\begin{array}{c|cccc}
k & 0 & 1 & 2 & 3 \\
\hline
P(X=k) & \frac18 & \frac38 & \frac38 & \frac18
\end{array}
$$

## Partie B

### Q1

#### Solution

Sur l’événement $A_1$, deux pièces sont relancées. La partie est gagnée si chacune donne Face lors de cette relance. Les deux résultats étant indépendants, la probabilité cherchée vaut $(\frac12)^2$. Ainsi,

$$
\boxed{P_{A_1}(G)=\frac14}.
$$

### Q2

#### Solution

Les poids des branches issues de la racine sont les probabilités de la partie A. Sachant $A_k$, il faut obtenir Face sur les $3-k$ pièces relancées. On a donc

$$
P_{A_k}(G)=\left(\frac12\right)^{3-k}.
$$

Le poids de la branche complémentaire, quand elle figure dans l’arbre, est $1-P_{A_k}(G)$. Pour $k=3$, la partie est déjà gagnée. Voici l’arbre complété, où « non G » désigne $\overline G$.

```text
Racine
|-- 1/8 --> A0
|           |-- 1/8 --> G
|           `-- 7/8 --> non G
|-- 3/8 --> A1
|           |-- 1/4 --> G
|           `-- 3/4 --> non G
|-- 3/8 --> A2
|           |-- 1/2 --> G
|           `-- 1/2 --> non G
`-- 1/8 --> A3
            `-- 1 --> G
```

### Q3

#### Solution

Les événements $A_k$, pour $k$ de 0 à 3, forment une partition. La formule des probabilités totales donne

$$
p=\sum_{k=0}^3 P(A_k)P_{A_k}(G).
$$

$$
p=\frac18\times\frac18+\frac38\times\frac14+\frac38\times\frac12+\frac18\times1.
$$

$$
\boxed{p=\frac{27}{64}}.
$$

### Q4

#### Solution

La probabilité demandée est celle de $A_1$ sachant $G$. On a

$$
P_G(A_1)=\frac{P(A_1\cap G)}{P(G)}.
$$

Le chemin passant par $A_1$ puis $G$ donne $P(A_1\cap G)=\frac38\times\frac14$. Ainsi,

$$
P_G(A_1)=\frac{\frac38\times\frac14}{\frac{27}{64}}.
$$

$$
\boxed{P_G(A_1)=\frac29}.
$$

### Q5

#### Solution

Pour $n$ parties indépendantes, la probabilité de perdre toutes les parties est $(\frac{37}{64})^n$. La probabilité d’en gagner au moins une dépasse $0{,}95$ si et seulement si

$$
\left(\frac{37}{64}\right)^n<0{,}05.
$$

Le logarithme népérien est croissant et $\ln(\frac{37}{64})$ est négatif, donc cette condition équivaut à

$$
n>\frac{\ln(0{,}05)}{\ln(\frac{37}{64})}.
$$

Le quotient vaut environ $5{,}467$. **Il faut jouer au minimum six parties.**

## Exercice 4 (6 points)

## Partie A

### Q1

#### Solution

```python
def suite(n):
    u = 3
    for i in range(n):
        u = 4 / (5 - u)
    return u
```

La variable `u` est initialisée à $u_0$. Chaque passage dans la boucle remplace le terme courant par le suivant. Après $n$ passages, la fonction renvoie donc $u_n$ aux erreurs d’arrondi près.

### Q2

#### Solution

En appliquant la relation de récurrence, on obtient

$$
u_1=\frac{4}{5-3}.
$$

Ce premier terme calculé vaut $2$. Au rang suivant,

$$
u_2=\frac{4}{5-2}.
$$

$$
\boxed{u_2=\frac43}.
$$

Le développement décimal de $\frac43$ a une infinité de chiffres $3$ après la virgule. L’affichage `1.3333333333333333` est la représentation décimale approchée du résultat flottant calculé par Python.

### Q3

#### Solution

Les valeurs affichées diminuent et se rapprochent de $1$. On conjecture que **la suite est décroissante et converge vers $1$**.

## Partie B

### Q1

#### Solution

Pour tout $x<5$, on a

$$
f'(x)=\frac{4}{(5-x)^2}.
$$

Cette dérivée est strictement positive. Donc **$f$ est strictement croissante sur $]-\infty\,;5[$**.

### Q2

#### Solution

On cherche à établir que $1\le u_{n+1}\le u_n\le 4$ pour tout entier naturel $n$.

**Initialisation.** On a $u_0=3$ et $u_1=2$, ce qui donne l’encadrement au rang $0$.

**Hérédité.** Supposons l’encadrement vrai au rang $n$. Il place les nombres $1$, $u_{n+1}$ et $u_n$ dans le domaine de la fonction et les range dans cet ordre.

Par croissance de $f$, leurs images sont aussi rangées dans cet ordre. On utilise $f(1)=1$ et $u_{n+1}\le 4$ pour obtenir

$$
\begin{aligned}
1&\le u_{n+2}\\
u_{n+2}&\le u_{n+1}\\
u_{n+1}&\le 4
\end{aligned}
$$

L’encadrement est vrai au rang $n+1$. **Par récurrence, il est vrai pour tout entier naturel $n$.**

### Q3a

#### Solution

Pour $x<5$, le dénominateur $5-x$ est strictement positif. Multiplier par ce dénominateur transforme l’équation $f(x)=x$ en

$$
4=x(5-x).
$$

En développant puis en ramenant les termes d’un côté, on obtient

$$
\boxed{x^2-5x+4=0}.
$$

Ces transformations sont réversibles, ce qui établit l’équivalence.

### Q3b

#### Solution

D’après la factorisation du trinôme, l’équation s’écrit

$$
(x-1)(x-4)=0.
$$

Les deux racines appartiennent à $]-\infty\,;5[$. **Les solutions sont $1$ et $4$.**

### Q4

#### Solution

La récurrence montre que la suite est décroissante et minorée par $1$. Elle converge donc vers une limite $\ell$. Comme elle est décroissante et part de $u_0=3$, on a $1\le\ell\le 3$.

La fonction $f$ est continue sur $]-\infty\,;5[$, donc le passage à la limite dans $u_{n+1}=f(u_n)$ donne

$$
\ell=f(\ell).
$$

Les points fixes sont $1$ et $4$. L’encadrement de $\ell$ ne retient que $1$.

$$
\boxed{\lim_{n\to+\infty}u_n=1}.
$$

### Q5

#### Solution

Avec $u_0=4$, on a $f(4)=4$. Si un terme vaut $4$, le suivant vaut donc $4$ également. Tous les termes sont égaux à $4$ par récurrence.

**Avec ce terme initial, la suite est constante et sa limite vaut $4$.**

## Bilan

En géométrie, les produits scalaires donnent les critères de normalité et de parallélisme. Les exercices 2 et 3 utilisent le logarithme pour déterminer un seuil. Dans le premier cas, le temps varie continûment. Dans le second, il faut retenir le plus petit entier strictement au-dessus du seuil calculé. Dans l’étude de la suite, l’encadrement des termes permet de choisir entre les deux points fixes.

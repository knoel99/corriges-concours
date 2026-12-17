# Bac général Terminale — Mathématiques (spécialité) (septembre) — Amérique du Sud sujet 1, jour 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/64a5ece0090dea715b7967e6468a3340ae00f91e#diff-228720f3efdd9f1559430b6436cfc27661e9fefba28a23b846e536cb04123352) |

## Présentation du sujet

L’épreuve dure quatre heures et autorise la calculatrice dans les conditions précisées en première page. Le candidat traite trois des quatre exercices proposés, chacun sur 7 points. Le total est ramené sur 20. Le corrigé couvre les quatre exercices, qui portent sur les probabilités, les suites, le logarithme et la géométrie dans l’espace.

## Exercice 1 — Probabilités · Partie A

### Q1

#### Solution

On pose $q=P_{\overline D}(A)$. Dans l’arbre, « non D » et « non A » désignent les événements contraires de $D$ et $A$. Les poids des branches issues d’un même nœud se complètent à $1$.

```text
Situation
├── 0,01 → D
│   ├── 0,97 → A
│   └── 0,03 → non A
└── 0,99 → non D
    ├── q → A
    └── 1 − q → non A
```

### Q2

#### Solution

**a.** Le chemin qui passe par $D$ puis $A$ donne

$$
P(D\cap A)=P(D)P_D(A)
$$

$$
P(D\cap A)=0{,}01\times 0{,}97
$$

$$
\boxed{P(D\cap A)=0{,}0097}
$$

**b.** On conditionne par $A$, de probabilité strictement positive.

$$
P_A(D)=\frac{P(D\cap A)}{P(A)}
$$

$$
P_A(D)=\frac{0{,}0097}{0{,}01465}
$$

$$
\boxed{P_A(D)\approx 0{,}662}
$$

### Q3

#### Solution

La formule des probabilités totales appliquée à la partition formée par $D$ et $\overline D$ donne

$$
P(A)=P(D)P_D(A)+P(\overline D)P_{\overline D}(A)
$$

$$
0{,}01465=0{,}0097+0{,}99q
$$

$$
q=\frac{0{,}01465-0{,}0097}{0{,}99}
$$

$$
\boxed{P_{\overline D}(A)=0{,}005}
$$

Le poids de l’autre branche issue de $\overline D$ est **$0{,}995$**.

### Q4

#### Solution

Le dysfonctionnement correspond à la réunion des événements disjoints $D\cap\overline A$ et $\overline D\cap A$. En notant $S$ cette réunion, on obtient

$$
P(S)=P(D)P_D(\overline A)+P(\overline D)P_{\overline D}(A)
$$

$$
P(S)=0{,}01\times 0{,}03+0{,}99\times 0{,}005
$$

$$
\boxed{P(S)=0{,}00525}
$$

Cette probabilité est **strictement inférieure à $0{,}01$**.

## Exercice 1 — Probabilités · Partie B

### Q1

#### Solution

Chaque prélèvement est une épreuve de Bernoulli dont le succès est le dysfonctionnement, de probabilité $p=0{,}00525$. Le tirage avec remise rend les cinq épreuves indépendantes et de même probabilité de succès. Puisque $X$ compte les succès,

$$
\boxed{X\sim\mathcal B(5\,;0{,}00525)}
$$

### Q2

#### Solution

La probabilité d’avoir exactement un système défaillant vaut

$$
P(X=1)=\binom{5}{1}p(1-p)^4
$$

$$
P(X=1)=5\times 0{,}00525\times (0{,}99475)^4
$$

$$
\boxed{P(X=1)\approx 0{,}0257}
$$

### Q3

#### Solution

L’événement contraire d’« au moins un dysfonctionnement » est « aucun dysfonctionnement ». Par indépendance des prélèvements,

$$
P(X\ge 1)=1-(1-p)^5
$$

$$
P(X\ge 1)=1-(0{,}99475)^5
$$

$$
\boxed{P(X\ge 1)\approx 0{,}0260}
$$

## Exercice 1 — Probabilités · Partie C

### Q1

#### Solution

Pour $n$ prélèvements indépendants, la probabilité de n’avoir aucun système défaillant est $(0{,}99475)^n$. On cherche donc

$$
1-(0{,}99475)^n>0{,}07
$$

ce qui équivaut à

$$
(0{,}99475)^n<0{,}93
$$

Par croissance du logarithme, la condition devient

$$
n\ln(0{,}99475)<\ln(0{,}93)
$$

Comme $\ln(0{,}99475)$ est strictement négatif, la division inverse le sens de l’inégalité.

$$
n>\frac{\ln(0{,}93)}{\ln(0{,}99475)}
$$

Le quotient vaut environ $13{,}7867$. Le plus petit entier qui convient est **$n=14$**.

## Exercice 2 — Suites

### Q1

#### Solution

**a.** La relation de récurrence donne successivement

$$
u_1=\frac{4^2}{5}
$$

$$
\boxed{u_1=3{,}2}
$$

$$
u_2=\frac{(3{,}2)^2}{5}
$$

$$
\boxed{u_2=2{,}048}
$$

**b.** La variable est initialisée au rang $0$. La boucle applique la récurrence $p$ fois.

```python
def suite_u(p):
    u = 4
    for i in range(1, p + 1):
        u = u**2 / 5
    return u
```

### Q2

#### Solution

**a.** On a $u_0=4$, donc $u_0\in]0\,;4]$. Supposons qu’à un rang $n$ on ait $u_n\in]0\,;4]$. Le carré est strictement positif et majoré par $16$, d’où

$$
u_{n+1}\in\left]0\,;\frac{16}{5}\right]
$$

Comme $\frac{16}{5}<4$, la propriété est héréditaire. Par récurrence, **$0<u_n\le 4$ pour tout entier naturel $n$**.

**b.** Pour tout entier naturel $n$,

$$
u_{n+1}-u_n=\frac{u_n}{5}(u_n-5)
$$

Le premier facteur est strictement positif et le second est strictement négatif. **La suite $(u_n)$ est strictement décroissante.**

**c.** La suite est décroissante et minorée par $0$. Le théorème de convergence des suites monotones assure que **$(u_n)$ converge**.

### Q3

#### Solution

**a.** Notons $\ell$ la limite de la suite. La suite décalée $(u_{n+1})$ tend aussi vers $\ell$. Par continuité de la fonction $x\mapsto x^2/5$, le passage à la limite dans la relation de récurrence donne

$$
\boxed{\ell=\frac{\ell^2}{5}}
$$

**b.** Cette égalité équivaut à

$$
\ell(\ell-5)=0
$$

Les valeurs possibles sont $0$ et $5$. L’encadrement des termes donne $\ell\in[0\,;4]$, d’où **$\ell=0$**.

### Q4

#### Solution

**a.** Les termes $u_n$ sont strictement positifs. D’après les règles de calcul sur le logarithme,

$$
v_{n+1}=\ln\left(\frac{u_n^2}{5}\right)
$$

$$
\boxed{v_{n+1}=2v_n-\ln(5)}
$$

**b.** En soustrayant $\ln(5)$ à la relation précédente,

$$
w_{n+1}=2v_n-2\ln(5)
$$

$$
w_{n+1}=2w_n
$$

**La suite $(w_n)$ est géométrique de raison $2$.**

**c.** L’écart initial $w_0$ vaut $\ln(4)-\ln(5)$, soit $\ln(4/5)$. Ainsi, pour tout $n\in\mathbb N$,

$$
\boxed{w_n=2^n\ln\left(\frac45\right)}
$$

Puisque $v_n=w_n+\ln(5)$, on en déduit

$$
\boxed{v_n=2^n\ln\left(\frac45\right)+\ln(5)}
$$

### Q5

#### Solution

Le coefficient $\ln(4/5)$ est strictement négatif et $2^n$ tend vers $+\infty$. Par conséquent,

$$
\boxed{\lim_{n\to+\infty}v_n=-\infty}
$$

Or $u_n=\exp(v_n)$ et l’exponentielle tend vers $0$ en $-\infty$. Ainsi,

$$
\boxed{\lim_{n\to+\infty}u_n=0}
$$

## Exercice 3 — Fonctions, fonction logarithme · Partie A

### Q1

#### Solution

Comme $\ln(e)=1$, on obtient

$$
g(e)=1-e^2
$$

Puisque $e>1$, **$g(e)<0$**.

### Q2

#### Solution

En $+\infty$, le facteur $x^2$ tend vers $+\infty$. Le facteur $1-2\ln(x)$ tend vers $-\infty$. Par produit des limites puis addition de $1$,

$$
\boxed{\lim_{x\to+\infty}g(x)=-\infty}
$$

### Q3

#### Solution

**a.** Pour $x>0$, on dérive le produit dans l’expression de $g$.

$$
g'(x)=2x(1-2\ln(x))-2x^2\frac{1}{x}
$$

$$
\boxed{g'(x)=-4x\ln(x)}
$$

**b.** Sur $]0\,;1[$, le logarithme est négatif et $g'$ est strictement positive. Sur $]1\,;+\infty[$, le logarithme est positif et $g'$ est strictement négative. On a $g'(1)=0$. **La fonction $g$ est strictement croissante sur $]0\,;1]$ et strictement décroissante sur $[1\,;+\infty[$.**

**c.** La fonction $g$ est continue sur $[1\,;e]$. Comme $g(1)=2$ et $g(e)<0$, le théorème des valeurs intermédiaires donne une solution $\alpha\in]1\,;e[$. La stricte décroissance de $g$ sur $[1\,;+\infty[$ assure **l’unicité de cette solution sur cet intervalle**.

**d.** La calculatrice donne $g(1{,}89)\approx 0{,}02427$ et $g(1{,}90)\approx -0{,}02419$. Les signes opposés encadrent l’unique zéro avec un écart de $0{,}01$ entre les bornes.

$$
\boxed{\alpha\in]1{,}89\,;1{,}90[}
$$

### Q4

#### Solution

La fonction $g$ est strictement décroissante sur $[1\,;+\infty[$ et s’annule en $\alpha$. **Elle est strictement positive sur $[1\,;\alpha[$, nulle en $\alpha$ et strictement négative sur $]\alpha\,;+\infty[$**.

## Exercice 3 — Fonctions, fonction logarithme · Partie B

### Q1

#### Solution

Sur $[1\,;\alpha]$, on a $\ln(x)\ge 0$. L’expression admise pour la dérivée seconde donne

$$
g''(x)\le -4
$$

La dérivée seconde est négative sur tout l’intervalle. **La fonction $g$ est concave sur $[1\,;\alpha]$.**

### Q2

#### Solution

**a.** Les points de la courbe sont $A(1\,;2)$ et $B(\alpha\,;0)$. La pente $m$ de $(AB)$ vaut

$$
m=\frac{0-2}{\alpha-1}
$$

La droite passe par $A$, donc son équation s’écrit $y=2+m(x-1)$. En développant,

$$
\boxed{y=-\frac{2}{\alpha-1}x+\frac{2\alpha}{\alpha-1}}
$$

**b.** Par concavité, l’arc de la courbe d’abscisses comprises entre $1$ et $\alpha$ se trouve au-dessus de la corde $[AB]$. Pour tout $x\in[1\,;\alpha]$,

$$
\boxed{g(x)\ge -\frac{2}{\alpha-1}x+\frac{2\alpha}{\alpha-1}}
$$

## Exercice 4 — Géométrie dans l’espace

### Q1

#### Solution

**a.** Les arêtes du parallélépipède donnent $\overrightarrow{DH}=\overrightarrow{AE}$ et $\overrightarrow{HG}=\overrightarrow{AB}$. En partant de $D$, on obtient **$H(0\,;3\,;2)$** puis **$G(5\,;3\,;2)$**.

**b.** La droite passe par $H$ et a pour vecteur directeur $\overrightarrow{HG}$, de coordonnées $(5\,;0\,;0)$. Une représentation paramétrique de $(GH)$, avec $t\in\mathbb R$, est

$$
\boxed{\begin{cases}
x=5t \\
y=3 \\
z=2
\end{cases}}
$$

### Q2

#### Solution

**a.** Puisque $\overrightarrow{HM}=k\overrightarrow{HG}$, on ajoute $(5k\,;0\,;0)$ aux coordonnées de $H$. On obtient **$M(5k\,;3\,;2)$**.

**b.** La face $ABCD$ est un rectangle, donc $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}$ et $C(5\,;3\,;0)$. Le vecteur $\overrightarrow{AM}$ a pour coordonnées $(5k\,;3\,;2)$. Le vecteur $\overrightarrow{CM}$ a pour coordonnées $(5k-5\,;0\,;2)$. Le repère étant orthonormé,

$$
\overrightarrow{AM}\cdot\overrightarrow{CM}=5k(5k-5)+2\times 2
$$

$$
\boxed{\overrightarrow{AM}\cdot\overrightarrow{CM}=25k^2-25k+4}
$$

**c.** Le point $M$ est de cote $2$ et la droite $(AC)$ est de cote nulle. Le triangle est donc bien formé. Il est rectangle en $M$ si et seulement si $\overrightarrow{MA}\cdot\overrightarrow{MC}=0$. Ces deux vecteurs sont les opposés des deux vecteurs du produit calculé en b. On factorise

$$
25k^2-25k+4=(5k-1)(5k-4)
$$

Les deux racines appartiennent à $[0\,;1]$. **Le triangle est rectangle en $M$ exactement pour $k=\frac15$ ou $k=\frac45$.**

### Q3

#### Solution

**a.** Les points $A$, $C$ et $D$ sont non alignés dans le plan de cote nulle. **Une équation cartésienne de $(ACD)$ est $z=0$.**

**b.** Le point $K(1\,;3\,;0)$ appartient à $(ACD)$. Le vecteur $\overrightarrow{MK}$ a pour coordonnées $(0\,;0\,;-2)$ et est normal à ce plan. **$K$ est donc le projeté orthogonal de $M$ sur $(ACD)$**. On a $MK=2$.

**c.** Le triangle $ACD$ est rectangle en $D$. On a $AD=3$ et $DC=5$.

$$
\operatorname{Aire}(ACD)=\frac{AD\times DC}{2}
$$

$$
\operatorname{Aire}(ACD)=\frac{15}{2}
$$

La hauteur associée à cette base est $MK$.

$$
V_{MACD}=\frac13\times\frac{15}{2}\times 2
$$

**Le volume du tétraèdre $MACD$ vaut $5$ unités de volume.**

### Q4

#### Solution

On prend $AMC$ comme base du même tétraèdre. Le triangle est rectangle en $M$. Avec $M(1\,;3\,;2)$, les distances vérifient

$$
AM^2=1^2+3^2+2^2
$$

$$
CM^2=4^2+2^2
$$

On obtient $AM=\sqrt{14}$ et $CM=\sqrt{20}$. Ainsi,

$$
\operatorname{Aire}(AMC)=\frac{\sqrt{14}\sqrt{20}}{2}
$$

$$
\operatorname{Aire}(AMC)=\sqrt{70}
$$

Dans cette configuration, $DP$ est la hauteur, d’où

$$
5=\frac13\sqrt{70}\,DP
$$

$$
DP=\frac{15}{\sqrt{70}}
$$

La distance $DP$ vaut **$1{,}8$ unité de longueur au dixième près**.

## Bilan

L’arbre donne la probabilité de dysfonctionnement, puis la loi binomiale et le passage au logarithme donnent le seuil de 14 systèmes. La récurrence fournit les bornes et la convergence de la suite, tandis que le logarithme donne une expression explicite de $v_n$. En analyse, les deux dérivées donnent respectivement les variations de $g$ et sa position par rapport à la corde. En géométrie, les deux choix de base du même tétraèdre donnent le volume et la distance demandée.

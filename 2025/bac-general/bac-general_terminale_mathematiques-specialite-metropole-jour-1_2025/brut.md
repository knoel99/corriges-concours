# Bac général Terminale — Mathématiques (spécialité) — Métropole jour 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/eb7f3406f7b78bcdc9583e90a7703f796618c644#diff-f4e1610deec821f5f3953c81f6feb369415e9aa697ad099c80ab1212eea7b234) |

## Présentation du sujet

L’épreuve du 17 juin 2025 dure 4 heures. La calculatrice en mode examen et la calculatrice sans mémoire de type collège sont autorisées. Les quatre exercices sont obligatoires.

L’exercice 1 (5 points) porte sur les probabilités conditionnelles, la loi binomiale et l’inégalité de Bienaymé–Tchebychev. L’exercice 2 (6 points) combine lectures graphiques, étude d’une fonction logarithmique et calcul d’aire. L’exercice 3 (4 points) traite de géométrie dans l’espace par quatre affirmations à justifier. L’exercice 4 (5 points) compare deux modèles d’évolution d’une superficie, l’un par une suite et l’autre par une équation différentielle.

## Exercice 1

### Q1

#### Solution

Les quatre groupes forment une partition de la population. On obtient

$$
P(O)=1-(0{,}45+0{,}10+0{,}03)
$$

$$
P(O)=0{,}42
$$

Pour chaque groupe, les probabilités conditionnelles des deux rhésus sont complémentaires. Voici les dix valeurs à placer dans l’arbre. Les tirets repèrent les deux branches sans pointillés.

$$
\begin{array}{c|c|cc}
\text{Groupe }G & P(G) & P_G(R) & P_G(\overline R)\\
\hline
A & 0{,}45 & 0{,}85 & 0{,}15\\
B & 0{,}10 & 0{,}84 & 0{,}16\\
AB & 0{,}03 & 0{,}82 & 0{,}18\\
O & 0{,}42 & \text{—} & \text{—}
\end{array}
$$

### Q2

#### Solution

$$
\begin{aligned}
P(B\cap R)&=P(B)P_B(R)\\
&=0{,}10\times0{,}84\\
&=\boxed{0{,}084}
\end{aligned}
$$

**8,4 % de la population française est de groupe B et de rhésus positif.**

### Q3

#### Solution

La formule des probabilités totales donne

$$
P(R)=P(A)P_A(R)+P(B)P_B(R)+P(AB)P_{AB}(R)+P(O)P_O(R)
$$

$$
0{,}8397=0{,}45\times0{,}85+0{,}084+0{,}03\times0{,}82+0{,}42P_O(R)
$$

$$
\begin{aligned}
P_O(R)&=\frac{0{,}8397-0{,}4911}{0{,}42}\\
&=\boxed{0{,}83}
\end{aligned}
$$

### Q4

#### Solution

Dans le modèle de l’énoncé, un donneur universel est de groupe O et de rhésus négatif. On a

$$
\begin{aligned}
P(O\cap\overline R)&=P(O)\bigl(1-P_O(R)\bigr)\\
&=0{,}42\times(1-0{,}83)\\
&=\boxed{0{,}0714}
\end{aligned}
$$

### Q5.a

#### Solution

Les 100 choix sont assimilés à des tirages avec remise. Ils sont donc indépendants, avec la même probabilité de tirer un donneur universel, prise égale à $0{,}0714$ dans le modèle de l’exercice. Comme $X$ compte les succès de ces épreuves de Bernoulli,

$$
\boxed{X\sim\mathcal{B}(100\,;0{,}0714)}
$$

### Q5.b

#### Solution

En posant $p=0{,}0714$, on additionne les probabilités binomiales de zéro à sept succès.

$$
P(X\le 7)=\sum_{k\in\{0,\ldots,7\}}\binom{100}{k}p^k(1-p)^{100-k}
$$

La calculatrice donne, à $10^{-3}$ près,

$$
\boxed{P(X\le 7)\approx0{,}577}
$$

### Q5.c

#### Solution

En notant $p$ la probabilité de succès, on a

$$
\begin{aligned}
E(X)&=100p\\
&=100\times0{,}0714\\
&=\boxed{7{,}14}
\end{aligned}
$$

$$
\begin{aligned}
V(X)&=100p(1-p)\\
&=100\times0{,}0714\times0{,}9286\\
&=6{,}630204
\end{aligned}
$$

**La variance est de $6{,}63$ à $10^{-2}$ près.**

### Q6.a

#### Solution

$M_N$ représente **le nombre moyen de donneurs universels par échantillon de 100 personnes**, calculé sur les échantillons des $N$ villes.

### Q6.b

#### Solution

Par linéarité de l’espérance et puisque chaque $X_i$ a pour espérance $7{,}14$,

$$
\begin{aligned}
E(M_N)&=\frac{1}{N}\sum_{i=1}^{N}E(X_i)\\
&=\frac{N\times7{,}14}{N}\\
&=\boxed{7{,}14}
\end{aligned}
$$

### Q6.c

#### Solution

Les variables $X_i$ sont indépendantes, donc leurs variances s’additionnent. La multiplication par $1/N$ multiplie la variance par $1/N^2$. Ainsi,

$$
\begin{aligned}
V(M_N)&=\frac{1}{N^2}\sum_{i=1}^{N}V(X_i)\\
&=\frac{N\times 6{,}63}{N^2}\\
&=\boxed{\frac{6{,}63}{N}}
\end{aligned}
$$

### Q6.d

#### Solution

L’intervalle $]7\,;7{,}28[$ a pour centre $7{,}14$ et pour demi-largeur $0{,}14$. Être hors de cet intervalle signifie que $|M_N-7{,}14|\ge 0{,}14$. Par l’inégalité de Bienaymé–Tchebychev,

$$
P\bigl(|M_N-7{,}14|\ge 0{,}14\bigr)\le\frac{6{,}63}{N(0{,}14)^2}
$$

Ainsi,

$$
P(7<M_N<7{,}28)\ge 1-\frac{6{,}63}{N(0{,}14)^2}
$$

La borne de droite atteint ou dépasse $0{,}95$ lorsque le quotient est au plus $0{,}05$, c’est-à-dire lorsque

$$
N\ge \frac{6{,}63}{0{,}05(0{,}14)^2}
$$

Le membre de droite vaut environ $6\,765{,}306$. **Le plus petit effectif pour lequel l’inégalité donne la garantie demandée est de $6\,766$ villes.**

## Exercice 2 — Partie A — Lectures graphiques

### Q1

#### Solution

Le nombre dérivé $f'(1)$ est la pente de $T_A$. Comme $A(1\,;2)$ et $C(3\,;0)$ appartiennent à $T_A$, on a

$$
\begin{aligned}
f'(1)&=\frac{0-2}{3-1}\\
&=\boxed{-1}
\end{aligned}
$$

### Q2

#### Solution

Sur $]0\,;3]$, la courbe présente deux tangentes horizontales, au sommet du premier arc et au fond du creux. **L’équation $f'(x)=0$ a donc deux solutions.**

La formule donnée en partie B confirme le compte par la factorisation

$$
f'(x)=(2\ln x-1)(\ln x+1)
$$

Les deux solutions sont $\mathrm e^{-1}$ et $\mathrm e^{1/2}$, toutes deux dans l’intervalle.

### Q3

#### Solution

Le tracé est concave au voisinage de $0{,}2$ et les pentes des tangentes y décroissent. La lecture graphique indique un signe négatif. La formule de la partie B le confirme, puisque $0{,}2$ est inférieur à $\mathrm e^{-1/4}$, abscisse du changement de signe de $f''$.

$$
\boxed{f''(0{,}2)<0}
$$

## Exercice 2 — Partie B — Étude de la fonction $f$

### Q1

#### Solution

Le discriminant du trinôme $2X^2-3X+2$ est

$$
\Delta=(-3)^2-4\times2\times2
$$

$$
\Delta=-7
$$

Il est négatif, donc **l’ensemble des solutions réelles est vide**. Comme $x>0$, un zéro de $f$ donnerait une racine du trinôme avec $X=\ln x$. **La courbe $\mathcal{C}_f$ ne coupe donc pas l’axe des abscisses.**

### Q2

#### Solution

Quand $x$ tend vers l’infini, $\ln x$ tend vers $+\infty$. En $+\infty$, le trinôme $2X^2-3X+2$ tend lui aussi vers $+\infty$, par son terme dominant.

Par composition puis par produit avec $x$,

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}
$$

### Q3.a

#### Solution

On dérive l’expression de $f'$ donnée par l’énoncé. Pour tout $x>0$,

$$
\begin{aligned}
f''(x)&=4\ln x\cdot\frac{1}{x}+\frac{1}{x}\\
&=\boxed{\frac{4\ln x+1}{x}}
\end{aligned}
$$

### Q3.b

#### Solution

Comme $x>0$, le signe de $f''(x)$ est celui de $4\ln x+1$. Cette expression est strictement croissante et s’annule pour $x=\mathrm e^{-1/4}$.

Elle est négative avant cette valeur et positive après. Ainsi, **$f$ est concave sur $]0\,;\mathrm e^{-1/4}]$ et convexe sur $[\mathrm e^{-1/4}\,;+\infty[$**. Le changement de convexité donne un **point d’inflexion d’abscisse $\mathrm e^{-1/4}$**.

### Q3.c

#### Solution

Puisque $1>\mathrm e^{-1/4}$, $f$ est convexe sur $[1\,;+\infty[$. Le point de tangence $B$ a pour abscisse $\mathrm e$, qui appartient à cet intervalle.

La courbe d’une fonction dérivable convexe est au-dessus de ses tangentes sur l’intervalle de convexité. **$\mathcal{C}_f$ est donc au-dessus de $T_B$ sur $[1\,;+\infty[$.**

## Exercice 2 — Partie C — Calcul d’aire

### Q1

#### Solution

Puisque $\ln \mathrm e=1$, la pente en $B$ est

$$
\begin{aligned}
f'(\mathrm e)&=2+1-1\\
&=2
\end{aligned}
$$

La tangente passe par $B(\mathrm e\,;\mathrm e)$. Son équation s’écrit $y=\mathrm e+2(x-\mathrm e)$, d’où

$$
\boxed{y=2x-\mathrm e}
$$

### Q2

#### Solution

Sur $[1\,;\mathrm e]$, on choisit $u(x)=\ln x$ et $v(x)=x^2/2$. Ces deux fonctions sont dérivables et leurs dérivées $u'(x)=1/x$ et $v'(x)=x$ sont continues sur cet intervalle. Par intégration par parties,

$$
\begin{aligned}
\int_1^{\mathrm e}x\ln x\,\mathrm dx
&=\left[\frac{x^2}{2}\ln x\right]_1^{\mathrm e}
-\frac12\int_1^{\mathrm e}x\,\mathrm dx\\
&=\frac{\mathrm e^2}{2}-\frac{\mathrm e^2-1}{4}\\
&=\boxed{\frac{\mathrm e^2+1}{4}}
\end{aligned}
$$

### Q3

#### Solution

Sur $[1\,;\mathrm e]$, la partie B place $\mathcal C_f$ au-dessus de $T_B$. On intègre la différence de leurs ordonnées. Le terme $2x$ de $f(x)$ se simplifie avec celui de l’équation de $T_B$.

$$
\begin{aligned}
\mathcal A&=\int_1^{\mathrm e}\bigl(f(x)-(2x-\mathrm e)\bigr)\,\mathrm dx\\
&=\int_1^{\mathrm e}\bigl(2x(\ln x)^2-3x\ln x+\mathrm e\bigr)\,\mathrm dx\\
&=2\frac{\mathrm e^2-1}{4}-3\frac{\mathrm e^2+1}{4}+\mathrm e(\mathrm e-1)\\
&=\boxed{\frac{3\mathrm e^2-4\mathrm e-5}{4}}
\end{aligned}
$$

Le résultat est exprimé en unités d’aire.

## Exercice 3

### Q1 — Affirmation 1

#### Solution

**Affirmation 1 vraie.** La représentation proposée définit une droite de vecteur directeur non nul $(-2\,;-1\,;3)$. Pour $t=0$, elle donne $B(3\,;2\,;-1)$. Pour $t=2$, elle donne $A(-1\,;0\,;5)$. C’est donc la droite $(AB)$.

### Q1 — Affirmation 2

#### Solution

Un vecteur normal au plan $(OAB)$ est orthogonal à $\overrightarrow{OB}$. Or

$$
\begin{aligned}
\vec n\cdot\overrightarrow{OB}&=5\times3-2\times2+1\times(-1)\\
&=10
\end{aligned}
$$

Ce produit scalaire est non nul. **L’affirmation 2 est fausse.**

### Q2 — Affirmation 3

#### Solution

En prenant $k=-4$ pour $d$, on obtient le point $I(11\,;12\,;-14)$. Avec $s=5/2$ pour $d'$, on obtient également $I$.

Les vecteurs directeurs $(1\,;-1\,;2)$ et $(4\,;4\,;-6)$ ne sont pas colinéaires. Les droites sont donc sécantes en $I$, et par conséquent coplanaires. **L’affirmation 3 est fausse.**

### Q3 — Affirmation 4

#### Solution

Un vecteur normal à $\mathcal P$ est $\vec n_{\mathcal P}(1\,;-1\,;1)$. La perpendiculaire au plan issue de $C$ a donc pour direction $\vec n_{\mathcal P}$. Sur cette droite, le point courant a pour coordonnées $(2+t\,;-1-t\,;2+t)$.

Pour obtenir le projeté orthogonal $H$ de $C$, on impose l’équation du plan.

$$
(2+t)-(-1-t)+(2+t)+1=0
$$

On obtient $t=-2$, d’où $H(0\,;1\,;0)$. La distance cherchée est

$$
\begin{aligned}
CH&=\sqrt{(-2)^2+2^2+(-2)^2}\\
&=2\sqrt{3}
\end{aligned}
$$

**L’affirmation 4 est vraie.**

## Exercice 4 — Partie A — Étude d’un modèle discret

### Q1

#### Solution

Le 1er juillet 2025 correspond à $n=1$. Comme $u_0=1$,

$$
\begin{aligned}
u_1&=-0{,}02\times 1^2+1{,}3\times1\\
&=1{,}28
\end{aligned}
$$

**La superficie prévue le 1er juillet 2025 est de 1,28 ha.**

### Q2.a

#### Solution

On démontre par récurrence que $1\le u_n\le u_{n+1}\le 20$. La propriété est vraie au rang $0$ puisque $u_0=1$ et $u_1=1{,}28$.

Supposons la propriété vraie au rang $n$. Tous les termes de l’encadrement appartiennent donc à $[0\,;20]$, où $h$ est croissante. On a

$$
\begin{aligned}
h(1)&\le h(u_n)\\
h(u_n)&\le h(u_{n+1})\\
h(u_{n+1})&\le h(20)
\end{aligned}
$$

Comme $h(1)=1{,}28$ et $h(20)=18$, on obtient $1\le u_{n+1}\le u_{n+2}\le20$. **Par récurrence, l’encadrement demandé est vrai à tout rang.**

### Q2.b

#### Solution

D’après l’encadrement, la suite $(u_n)$ est croissante et majorée par $20$. **Elle converge donc vers une limite $L$ appartenant à $[1\,;20]$.**

### Q2.c

#### Solution

La fonction $h$ est continue, car c’est une fonction polynomiale. En passant à la limite dans $u_{n+1}=h(u_n)$, on obtient $L=h(L)$, ce qui donne

$$
0{,}02L(15-L)=0
$$

Les solutions sont $0$ et $15$. Puisque $L\ge1$, **la superficie limite est de 15 ha**.

### Q3.a

#### Solution

La suite converge vers $15$, qui est strictement supérieur à $14$. À partir d’un certain rang, tous ses termes appartiennent donc à $]14\,;+\infty[$. **Le seuil de 14 ha sera dépassé.**

### Q3.b

#### Solution

```python
def seuil():
    n = 0
    u = 1
    while u <= 14:
        n = n + 1
        u = -0.02 * u**2 + 1.3 * u
    return n

print(seuil())
```

À chaque test, `u` vaut $u_n$. La boucle parcourt les rangs successifs jusqu’au premier pour lequel $u_n>14$. L’appel `print(seuil())` affiche **18**, soit le nombre d’années au bout duquel le seuil est franchi au relevé annuel.

## Exercice 4 — Partie B — Étude d’un modèle continu

### Q1

#### Solution

Comme $f$ est dérivable et ne s’annule pas, $g=1/f$ est dérivable. En utilisant $(E_1)$, on trouve, pour tout $t\ge0$,

$$
\begin{aligned}
g'(t)&=-\frac{f'(t)}{f(t)^2}\\
&=-\frac{0{,}02f(t)(15-f(t))}{f(t)^2}\\
&=-\frac{0{,}3}{f(t)}+0{,}02\\
&=-0{,}3g(t)+0{,}02
\end{aligned}
$$

**La fonction $g$ est solution de $(E_2)$.**

### Q2

#### Solution

Une solution constante de $(E_2)$ a pour valeur $0{,}02/0{,}3$, soit $1/15$. On y ajoute les solutions de l’équation homogène $y'=-0{,}3y$. **Les solutions de $(E_2)$ sont les fonctions suivantes, avec $K$ réel**.

$$
\boxed{y(t)=K\mathrm e^{-0{,}3t}+\frac{1}{15}}
$$

### Q3

#### Solution

Comme $f(0)=1$, on a $g(0)=1$. En évaluant l’expression générale au temps $0$, on obtient $K+1/15=1$, donc $K=14/15$. Ainsi,

$$
g(t)=\frac{14\mathrm e^{-0{,}3t}+1}{15}
$$

Pour tout $t\ge0$, on en déduit

$$
\boxed{f(t)=\frac{15}{14\mathrm e^{-0{,}3t}+1}}
$$

### Q4

#### Solution

Lorsque $t$ tend vers l’infini, $\mathrm e^{-0{,}3t}$ tend vers $0$. Le dénominateur de $f(t)$ tend vers $1$.

$$
\boxed{\lim_{t\to+\infty} f(t)=15}
$$

La superficie tend vers 15 ha.

### Q5

#### Solution

Pour $t\ge0$, le dénominateur de $f(t)$ est strictement positif. L’inéquation revient à demander que

$$
15>14\bigl(14\mathrm e^{-0{,}3t}+1\bigr)
$$

En isolant l’exponentielle, on obtient

$$
\mathrm e^{-0{,}3t}<\frac{1}{196}
$$

Puis, par croissance de $\ln$,

$$
-0{,}3t<-\ln(196)
$$

La division par $-0{,}3$ inverse le sens de l’inégalité. **L’ensemble des solutions est**

$$
\boxed{\left]\frac{\ln(196)}{0{,}3}\,;+\infty\right[}
$$

Dans ce modèle, la superficie atteint 14 ha au temps $\ln(196)/0{,}3$, soit environ 17,6 ans après le 1er juillet 2024. **Elle dépasse 14 ha à tout instant ultérieur.**

## Bilan

L’exercice 1 applique la formule des probabilités totales puis l’inégalité de Bienaymé–Tchebychev à une moyenne. L’exercice 2 relie le signe de $f''$ à la position de la courbe par rapport à une tangente, ce qui fixe l’ordre des fonctions dans le calcul d’aire. En géométrie, le projeté orthogonal donne la distance au plan. Les deux modèles de l’exercice 4 prévoient une superficie limite de 15 ha. Le modèle continu situe le franchissement de 14 ha après environ 17,6 ans. Le modèle discret constate le premier dépassement au relevé annuel du 1er juillet 2042.

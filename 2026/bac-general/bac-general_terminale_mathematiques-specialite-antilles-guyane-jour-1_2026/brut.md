# Bac général Terminale — Mathématiques (spécialité) — Antilles, Guyane jour 1 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1a90439b3d2ec08aa71aba60830c9b3eef87ef06#diff-5cfc4826f3421be1ebd3f346998e48ce7cbaa1a51a878ed3b56ada9607b7b0cf) |

## Présentation du sujet

L’épreuve dure quatre heures. Les quatre exercices sont obligatoires et valent respectivement 4, 6, 4 et 6 points. Ils portent sur les probabilités et la concentration, deux modèles d’évolution d’une quantité, la géométrie dans l’espace et l’étude d’une fonction logarithmique.

## Exercice 1 (4 points)

## Partie A

### Q1

#### Solution

Les événements $A$, $R$ et $N$ forment une partition. La probabilité de $N$ s’obtient en retranchant les probabilités $0{,}20$ et $0{,}05$ à 1. Pour chaque état, les probabilités des branches qui mènent à $C$ et à son complémentaire s’additionnent à $1$.

```text
Départ
|-- 0,20 --> A
|   |-- 0,85 --> C
|   \-- 0,15 --> non-C
|-- 0,05 --> R
|   |-- 0,60 --> C
|   \-- 0,40 --> non-C
\-- 0,75 --> N
    |-- x --> C
    \-- 1 - x --> non-C
```

### Q2

#### Solution

On multiplie les probabilités des deux branches du chemin qui passe par $A$ et aboutit à $C$.

$$
P(A\cap C)=P(A)P_A(C)
$$

$$
P(A\cap C)=0{,}20\times 0{,}85
$$

$$
\boxed{P(A\cap C)=0{,}17}
$$

### Q3

#### Solution

La formule des probabilités totales sur la partition constituée de $A$, $R$ et $N$ donne

$$
P(C)=P(A)P_A(C)+P(R)P_R(C)+P(N)P_N(C)
$$

On obtient avec les probabilités de l’arbre

$$
0{,}35=0{,}17+0{,}03+0{,}75x
$$

$$
0{,}75x=0{,}15
$$

$$
\boxed{x=0{,}2}
$$

### Q4

#### Solution

On cherche la probabilité de $N$ sachant $C$.

$$
P_C(N)=\frac{P(N\cap C)}{P(C)}
$$

$$
P_C(N)=\frac{0{,}75\times 0{,}2}{0{,}35}
$$

$$
\boxed{P_C(N)=\frac{3}{7}}
$$

## Partie B

### Q1a

#### Solution

Les états $A$, $R$ et $N$ correspondent respectivement à des productions de 0, 10 et 16 GWh. Ils donnent la loi suivante.

$$
\begin{array}{c|ccc}
k\ \text{(en GWh)} & 0 & 10 & 16 \\
\hline
p_k & 0{,}20 & 0{,}05 & 0{,}75
\end{array}
$$

### Q1b

#### Solution

Par définition de l’espérance,

$$
E(X)=0\times 0{,}20+10\times 0{,}05+16\times 0{,}75
$$

$$
\boxed{E(X)=12{,}5}
$$

Pour la variance, on calcule d’abord l’espérance du carré.

$$
E(X^2)=0^2\times 0{,}20+10^2\times 0{,}05+16^2\times 0{,}75
$$

$$
E(X^2)=197
$$

On applique $V(X)=E(X^2)-[E(X)]^2$.

$$
V(X)=197-12{,}5^2
$$

$$
\boxed{V(X)=40{,}75}
$$

L’espérance est exprimée en GWh et la variance en $\mathrm{GWh}^2$.

### Q2a

#### Solution

Les douze variables suivent la loi de $X$. Par linéarité de l’espérance,

$$
E(S)=12E(X)
$$

$$
\boxed{E(S)=150}
$$

Les variables sont indépendantes, donc leurs variances s’additionnent.

$$
V(S)=12V(X)
$$

$$
\boxed{V(S)=489}
$$

### Q2b

#### Solution

On note $D$ l’événement $100<S<200$. Son complémentaire est $\lvert S-150\rvert\geq 50$, bornes comprises. L’inégalité de Bienaymé-Tchebychev donne

$$
P(\overline D)\leq \frac{V(S)}{50^2}
$$

Par passage à l’événement complémentaire,

$$
P(D)\geq 1-\frac{489}{50^2}
$$

$$
P(D)\geq 0{,}8044
$$

**Oui, la probabilité recherchée est strictement supérieure à $0{,}80$.**

## Exercice 2 (6 points)

## Partie A — Étude du premier protocole

### Q1

#### Solution

La fonction constante de valeur $\frac{10}{3}$ est une solution particulière. En la soustrayant à une solution de $(E)$, on obtient une solution de l’équation homogène $z'=-\frac{3}{10}z$. Pour $K\in\mathbb R$, les solutions de $(E)$ sur $[0\,;+\infty[$ sont données par

$$
\boxed{y(t)=\frac{10}{3}+K\mathrm e^{-3t/10}}
$$

### Q2

#### Solution

La condition $q(0)=1$ impose

$$
\frac{10}{3}+K=1
$$

Ainsi $K=-\frac{7}{3}$ et, pour tout $t\geq 0$,

$$
\boxed{q(t)=\frac{10}{3}-\frac{7}{3}\mathrm e^{-3t/10}}
$$

### Q3

#### Solution

Le terme $\mathrm e^{-3t/10}$ tend vers zéro quand $t$ tend vers $+\infty$. Il en résulte

$$
\boxed{\lim_{t\to+\infty}q(t)=\frac{10}{3}}
$$

**Si la perfusion se poursuit, la quantité de médicament dans le sang tend vers $\frac{10}{3}$ mg.**

### Q4

#### Solution

On dérive l’expression de $q$.

$$
q'(t)=\frac{7}{10}\mathrm e^{-3t/10}
$$

L’exponentielle est strictement positive. **La fonction $q$ est strictement croissante sur $[0\,;+\infty[$.**

### Q5

#### Solution

Le risque apparaît pour $q(t)\geq 3$. En isolant l’exponentielle, cette condition équivaut à

$$
\mathrm e^{-3t/10}\leq \frac{1}{7}
$$

La fonction logarithme népérien est strictement croissante. On obtient l’inéquation équivalente

$$
-\frac{3t}{10}\leq -\ln(7)
$$

La division par $-\frac{3}{10}$ renverse le sens de l’inégalité.

$$
t\geq \frac{10}{3}\ln(7)
$$

**Le risque apparaît dès $\frac{10}{3}\ln(7)$ heures après l’injection initiale, soit environ $6{,}5$ h au dixième.**

### Q6

#### Solution

Le premier instant à risque est strictement antérieur à $7$ h. La perfusion doit durer au moins $7$ h et $q$ est croissante. **Le premier protocole présente donc un risque de toxicité d’après le modèle.**

## Partie B — Étude du second protocole

### Q1

#### Solution

Après une heure, il reste $70\,\%$ de la quantité $u_n$. L’injection supplémentaire ajoute alors $0{,}75$ mg. Pour tout $n\in\mathbb N$,

$$
\boxed{u_{n+1}=0{,}7u_n+0{,}75}
$$

### Q2a

#### Solution

Pour $n=0$, on a $u_0=1$ et $u_1=1{,}45$. L’inégalité $u_0\leq u_1\leq 4$ est vérifiée.

Supposons $u_n\leq u_{n+1}\leq 4$ pour un entier naturel $n$. La fonction $g$ définie par $g(s)=0{,}7s+0{,}75$ est croissante. Appliquée à $u_n\leq u_{n+1}$, elle donne $u_{n+1}\leq u_{n+2}$. Appliquée à $u_{n+1}\leq 4$, elle donne

$$
u_{n+2}\leq g(4)
$$

Comme $g(4)=3{,}55$, on a $u_{n+2}\leq 4$. La propriété est héréditaire. **Pour tout entier naturel $n$, on a $u_n\leq u_{n+1}\leq 4$.**

### Q2b

#### Solution

La suite $(u_n)$ est croissante et majorée par $4$. **D’après le théorème de convergence monotone, elle converge.**

### Q2c

#### Solution

Les suites $(u_n)$ et $(u_{n+1})$ ont la même limite $\ell$. Par passage à la limite dans la relation de récurrence,

$$
\ell=0{,}7\ell+0{,}75
$$

$$
0{,}3\ell=0{,}75
$$

$$
\boxed{\ell=2{,}5}
$$

### Q2d

#### Solution

La suite est croissante et converge vers $2{,}5$. Chacun de ses termes est donc inférieur ou égal à $2{,}5$, valeur strictement inférieure à $3$. **Le second protocole maintient, dans le modèle, la quantité sous le seuil de toxicité.**

### Q3a

#### Solution

Pour tout entier naturel $n$, la relation de récurrence donne

$$
v_{n+1}=0{,}7u_n+0{,}75-2{,}5
$$

$$
v_{n+1}=0{,}7(u_n-2{,}5)
$$

$$
v_{n+1}=0{,}7v_n
$$

**La suite $(v_n)$ est géométrique de raison $0{,}7$.** Comme $u_0$ vaut 1, **son terme initial est $v_0=-1{,}5$.**

### Q3b

#### Solution

Le terme général de la suite géométrique est $v_n=-1{,}5\times 0{,}7^n$. Comme $u_n=v_n+2{,}5$, il vient pour tout $n\in\mathbb N$

$$
\boxed{u_n=2{,}5-1{,}5\times 0{,}7^n}
$$

### Q4

#### Solution

La condition $u_n>2{,}4$ équivaut, après avoir isolé la puissance, à

$$
0{,}7^n<\frac{1}{15}
$$

En prenant le logarithme puis en divisant par $\ln(0{,}7)$, qui est négatif, on obtient

$$
n>\frac{\ln(1/15)}{\ln(0{,}7)}
$$

Le membre de droite vaut environ $7{,}59$. **La quantité dépasse $2{,}4$ mg à partir de la huitième injection supplémentaire.**

## Exercice 3 (4 points)

### Q1

#### Solution

On calcule les vecteurs utiles.

$$
\overrightarrow{SA}=(3\,;0\,;3)
$$

$$
\overrightarrow{AB}=(-1\,;0\,;1)
$$

$$
\overrightarrow{AC}=(0\,;-\sqrt{2}\,;0)
$$

Dans le repère orthonormé, les deux produits scalaires sont nuls.

$$
\overrightarrow{SA}\cdot\overrightarrow{AB}=3\times(-1)+3\times 1
$$

$$
\overrightarrow{SA}\cdot\overrightarrow{AC}=0
$$

Le vecteur $\overrightarrow{SA}$ est non nul et orthogonal à $\overrightarrow{AB}$ et à $\overrightarrow{AC}$. Ces deux vecteurs du plan $(ABC)$ sont non colinéaires. **L’affirmation 1 est vraie.**

### Q2

#### Solution

On calcule $\overrightarrow{SB}=(2\,;0\,;4)$. Les points de $(SB)$ ont pour coordonnées $(-1+2t\,;\sqrt{2}\,;-4+4t)$, avec $t\in\mathbb R$.

Un point commun avec $d$ devrait avoir pour ordonnée $\sqrt{2}$. L’égalité $\sqrt{2}k=\sqrt{2}$ impose $k=1$ sur $d$. Le point correspondant a pour coordonnées $(1\,;\sqrt{2}\,;-2)$.

Sur $(SB)$, l’abscisse 1 impose $t=1$, ce qui donne une cote nulle. Les cotes diffèrent, donc l’intersection est vide. **L’affirmation 2 est fausse.**

### Q3

#### Solution

Pour tout point de $d$, on a

$$
x-z+1=(2-k)-(-1-k)+1
$$

$$
x-z+1=4
$$

Tous les points de $d$ appartiennent ainsi au plan $x-z-3=0$, qui a même vecteur normal que $P$ et qui en est distinct. **L’affirmation 3 est vraie. La droite $d$ est strictement parallèle à $P$.**

### Q4

#### Solution

Le point $H$ appartient à $P$, puisque

$$
-3-(-2)+1=0
$$

Le vecteur normal $\vec n=(1\,;0\,;-1)$ est colinéaire à $\overrightarrow{SH}$.

$$
\overrightarrow{SH}=-2\vec n
$$

La droite $(SH)$ est donc perpendiculaire à $P$. **L’affirmation 4 est vraie. Le point $H$ est le projeté orthogonal de $S$ sur $P$.**

## Exercice 4 (6 points)

## Partie A — Lecture graphique

### Q1

#### Solution

Le nombre dérivé $f'(1)$ est le coefficient directeur de la tangente $T$. Celle-ci passe par $A(1\,;0)$ et $B(0\,;-2)$.

$$
f'(1)=\frac{0-(-2)}{1-0}
$$

$$
\boxed{f'(1)=2}
$$

### Q2

#### Solution

Sur le graphique, la courbe $\mathcal C$ passe au-dessus de la tangente $T$ à droite du point $A$. La courbe d’une fonction dérivable concave reste au-dessous de chacune de ses tangentes. **La concavité sur $]\frac12\,;+\infty[$ est donc exclue.**

Le calcul de $f''$ en partie B confirme que la courbe est convexe à droite de $A$.

### Q3

#### Solution

Au voisinage de $A$, la courbe passe du dessous au-dessus de sa tangente. Le tracé indique un changement de concavité en $A$. La dérivée $f'$ y passe de décroissante à croissante, donc elle y atteint un minimum. Comme $f'$ est dérivable en $1$, sa dérivée s’y annule.

$$
\boxed{f''(1)=0}
$$

La formule établie à la question 3a de la partie B donne aussi cette valeur en substituant $x=1$.

## Partie B — Étude de fonction

### Q1

#### Solution

Quand $x$ tend vers $\frac12$ par valeurs supérieures, $2x-1$ tend vers zéro par valeurs positives. Ainsi le logarithme tend vers $-\infty$. Comme $x$ tend vers un réel strictement positif, la limite du produit est

$$
\boxed{\lim_{x\to(1/2)^+} f(x)=-\infty}
$$

**La droite d’équation $x=\frac12$ est une asymptote verticale à $\mathcal C$.**

### Q2

#### Solution

Sur le domaine, $x$ est strictement positif. L’équation $f(x)=0$ équivaut donc à $\ln(2x-1)=0$. Cela revient à $2x-1=1$. **L’unique solution est $x=1$.**

### Q3a

#### Solution

On dérive les deux termes de $f'$. Pour tout $x>\frac12$,

$$
f''(x)=\frac{2}{2x-1}+\frac{2(2x-1)-4x}{(2x-1)^2}
$$

$$
f''(x)=\frac{2(2x-1)-2}{(2x-1)^2}
$$

$$
\boxed{f''(x)=\frac{4(x-1)}{(2x-1)^2}}
$$

### Q3b

#### Solution

Le dénominateur de $f''$ est strictement positif sur le domaine. Ainsi $f''$ est strictement négative sur $]\frac12\,;1[$ et strictement positive sur $]1\,;+\infty[$. La concavité change uniquement en $x=1$.

Comme $f(1)=0$, **l’unique point d’inflexion est $A(1\,;0)$, qui est aussi l’unique intersection de $\mathcal C$ avec l’axe des abscisses** d’après la question 2.

### Q4a

#### Solution

Pour $x\in[1\,;2]$, on a $2x-1\geq 1$. Par croissance du logarithme, $\ln(2x-1)\geq 0$. Comme $x$ est positif, **$f(x)\geq 0$ sur $[1\,;2]$.**

### Q4b

#### Solution

D’après la décomposition donnée, on peut intégrer terme à terme. La dérivée de $\ln(2x-1)$ est $\frac{2}{2x-1}$, donc

$$
\int_1^2\frac{x^2}{2x-1}\,\mathrm dx=\left[\frac{x^2}{4}+\frac{x}{4}+\frac18\ln(2x-1)\right]_1^2
$$

La partie polynomiale passe de $\frac12$ à $\frac32$ entre les bornes. Le terme logarithmique s’annule à la borne inférieure. On obtient

$$
\boxed{\int_1^2\frac{x^2}{2x-1}\,\mathrm dx=1+\frac18\ln(3)}
$$

### Q4c

#### Solution

La fonction $f$ est positive sur $[1\,;2]$. L’aire en unités d’aire vaut donc $\int_1^2 f(x)\,\mathrm dx$. On intègre par parties avec $u(x)=\ln(2x-1)$ et $v(x)=\frac{x^2}{2}$. Ces deux fonctions sont dérivables sur l’intervalle d’intégration et leurs dérivées y sont continues.

$$
\mathcal A=\left[\frac{x^2}{2}\ln(2x-1)\right]_1^2-\int_1^2\frac{x^2}{2x-1}\,\mathrm dx
$$

Le crochet vaut $2\ln(3)$. En utilisant la question précédente,

$$
\mathcal A=2\ln(3)-\left(1+\frac18\ln(3)\right)
$$

$$
\boxed{\mathcal A=\frac{15}{8}\ln(3)-1}
$$

## Partie C — Généralisation

### Q1

#### Solution

Pour $a>0$ et $x>\frac1a$, le dénominateur de $f_a''(x)$ est strictement positif. Puisque $a$ est positif, le signe de $f_a''(x)$ est celui de $ax-2$. Il est négatif sur $]\frac1a\,;\frac2a[$ et positif sur $]\frac2a\,;+\infty[$.

**La courbe $\mathcal C_a$ admet un unique point d’inflexion $A_a$, d’abscisse $\frac2a$.**

### Q2

#### Solution

On calcule l’ordonnée de $A_a$.

$$
f_a\left(\frac2a\right)=\frac2a\ln(1)
$$

$$
f_a\left(\frac2a\right)=0
$$

**Pour tout $a>0$, le point $A_a(\frac2a\,;0)$ appartient à l’axe des abscisses. Les points $A_a$ sont donc alignés.**

## Bilan

- La probabilité de fonctionnement normal sachant qu’il y a contrôle vaut $\frac37$. La probabilité de produire strictement entre $100$ et $200$ GWh est au moins $0{,}8044$.
- Le premier protocole atteint le seuil de toxicité après environ $6{,}5$ h. Le second reste sous ce seuil et franchit $2{,}4$ mg à la huitième injection supplémentaire.
- Les quatre affirmations de géométrie sont respectivement vraie, fausse, vraie et vraie.
- Le point $A(1\,;0)$ est l’unique point d’inflexion de $\mathcal C$. L’aire demandée vaut $\frac{15}{8}\ln(3)-1$ unité d’aire. Les points d’inflexion de la famille généralisée appartiennent à l’axe des abscisses.

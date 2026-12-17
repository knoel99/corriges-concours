# Bac général Terminale — Mathématiques (spécialité) (mars) — Métropole, Antilles-Guyane sujet 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2f475b539cebff15dddfb0121a44c4f8c5112278#diff-db8682ffe0c4208a28be2941a15270ae0ed2749ef78107d541e9e66fba80254f) |

## Présentation du sujet

L'épreuve du lundi 20 mars 2023 dure quatre heures. Les quatre exercices, obligatoires et notés chacun sur cinq points, portent sur les probabilités, l'étude d'une fonction logarithmique, la comparaison de deux modèles par des suites et la géométrie dans l'espace. Le QCM demande seulement le choix d'une réponse. Les calculs ci-dessous justifient les choix du corrigé.

## Exercice 1 (5 points)

### Q1

#### Solution

Par définition d'une probabilité conditionnelle,

$$
p_G(D)=\frac{p(G\cap D)}{p(G)}.
$$

Le numérateur vaut $0{,}002$ et le dénominateur $0{,}20$. **Réponse b.** $p_G(D)=0{,}01$.

### Q2

#### Solution

Les événements $G\cap D$ et $\overline{G}\cap D$ forment une partition de $D$. Ainsi,

$$
p(\overline{G}\cap D)=p(D)-p(G\cap D).
$$

**Réponse b.** La différence $0{,}082-0{,}002$ vaut $0{,}08$.

### Q3

#### Solution

On conditionne par l'événement $D$, de probabilité $0{,}082$. On obtient

$$
p_D(G)=\frac{0{,}002}{0{,}082}.
$$

**Réponse b.** La probabilité arrondie au millième vaut $0{,}024$.

### Q4

#### Solution

Pour $X$ de loi binomiale de paramètres $50$ et $0{,}082$, la probabilité cherchée est

$$
p(X>2)=1-\sum_{k=0}^{2}\binom{50}{k}0{,}082^k\,0{,}918^{50-k}.
$$

**Réponse b.** L'arrondi au millième donne $p(X>2)\approx 0{,}789$.

### Q5

#### Solution

Toutes les machines fonctionnent correctement si $X=0$. On a

$$
p(X=0)=0{,}918^n.
$$

Le logarithme népérien étant strictement croissant, la condition $p(X=0)>0{,}4$ équivaut à

$$
n\ln(0{,}918)>\ln(0{,}4).
$$

Comme $\ln(0{,}918)<0$, la division inverse le sens de l'inégalité. Il faut et il suffit que

$$
n<\frac{\ln(0{,}4)}{\ln(0{,}918)}.
$$

Ce quotient vaut environ $10{,}71$. **Réponse c.** Le plus grand entier possible est $10$.

## Exercice 2 (5 points)

### Q1

#### Solution

Quand $x\to0^+$, le logarithme tend vers $-\infty$. Ainsi $-8\ln(x)$ tend vers $+\infty$, tandis que $x^2$ tend vers zéro. Par somme,

$$
\boxed{\lim_{x\to0^+} f(x)=+\infty}.
$$

### Q2

#### Solution

Par croissance comparée, $\ln(x)/x$ tend vers zéro en $+\infty$. En multipliant par $1/x$, on voit que $\ln(x)/x^2$ tend aussi vers zéro.

Le facteur $1-8\ln(x)/x^2$ tend donc vers $1$. Comme $x^2$ tend vers $+\infty$, la forme factorisée donne

$$
\boxed{\lim_{x\to+\infty} f(x)=+\infty}.
$$

### Q3

#### Solution

La dérivée de $x^2$ vaut $2x$. Celle de $\ln(x)$ vaut $1/x$. Ainsi, pour $x>0$,

$$
f'(x)=2x-\frac{8}{x}.
$$

Avec le dénominateur commun $x$, on obtient

$$
\boxed{f'(x)=\frac{2(x^2-4)}{x}}.
$$

### Q4

#### Solution

Pour $x>0$, le signe de $f'(x)$ est celui de $x^2-4$. Puisque $x+2>0$, la factorisation $(x-2)(x+2)$ donne le signe de $x-2$.

La fonction $f$ décroît strictement sur $]0\,;2]$ et croît strictement sur $[2\,;+\infty[$.

| $x$ | $0^+$ | $]0\,;2[$ | $2$ | $]2\,;+\infty[$ | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $f'(x)$ | | $-$ | $0$ | $+$ | |
| Variations de $f$ | $+\infty$ | $\searrow$ | $4-8\ln(2)$ | $\nearrow$ | $+\infty$ |

Le minimum est atteint en $2$ et vaut exactement **$4-8\ln(2)$**.

### Q5

#### Solution

On a $f(1)=1$. Pour établir le signe de $f(2)$, posons $h(x)=\ln(x)-(x-1)/2$ sur $[1\,;2]$.

La dérivée $1/x-1/2$ de $h$ est strictement positive sur $]1\,;2[$.
Comme $h(1)=0$, on a $h(2)>0$, d'où $\ln(2)>1/2$. Ainsi $f(2)<0$.

La fonction $f$ est continue sur $[1\,;2]$ et y prend des valeurs de signes opposés. Le théorème des valeurs intermédiaires donne une solution $\alpha$ dans $]1\,;2[$.
La stricte décroissance sur $]0\,;2]$ fait de $\alpha$ **l'unique solution sur cet intervalle**.

### Q6

#### Solution

Comme $f(2)<0$, la racine $\beta$ vérifie $\beta>2$.

Sur $]0\,;2]$, la stricte décroissance permet de comparer $f(x)$ à $f(\alpha)=0$. Sur $[2\,;+\infty[$, la stricte croissance permet de comparer $f(x)$ à $f(\beta)=0$. On obtient le tableau suivant.

| $x$ | $]0\,;\alpha[$ | $\alpha$ | $]\alpha\,;\beta[$ | $\beta$ | $]\beta\,;+\infty[$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $f(x)$ | $+$ | $0$ | $-$ | $0$ | $+$ |

### Q7

#### Solution

Pour tout $x>0$, on a $g_k(x)=f(x)+k$. Le minimum de $g_k$ est donc atteint en $2$ et vaut $4-8\ln(2)+k$. La condition souhaitée équivaut à

$$
4-8\ln(2)+k\ge 0.
$$

La plus petite valeur possible est

$$
\boxed{k_{\min}=8\ln(2)-4}.
$$

## Exercice 3 (5 points)

## Partie A — Première modélisation

### Q1

#### Solution

La récurrence donne $u_2=0{,}9\times3+1{,}3$ puis $u_3=0{,}9\times4+1{,}3$.

$$
u_2=4
$$

$$
u_3=4{,}9
$$

Selon le modèle, **400 questions** sont présentes sur la FAQ le deuxième mois et **490 questions** le troisième mois.

### Q2

#### Solution

Pour $n=1$, on calcule

$$
13-\frac{100}{9}\times0{,}9=3.
$$

C'est bien $u_1$. Supposons que la formule soit vraie à un rang $n\ge 1$. La relation de récurrence donne

$$
\begin{aligned}
u_{n+1}&=0{,}9\left(13-\frac{100}{9}\times0{,}9^n\right)+1{,}3\\
&=13-\frac{100}{9}\times0{,}9^{n+1}.
\end{aligned}
$$

La formule est héréditaire. Par récurrence, pour tout entier $n\ge 1$,

$$
\boxed{u_n=13-\frac{100}{9}\times0{,}9^n}.
$$

### Q3

#### Solution

Pour tout entier $n\ge 1$, la formule précédente donne

$$
u_{n+1}-u_n=\frac{100}{9}\times0{,}9^n(1-0{,}9).
$$

Tous les facteurs du produit sont strictement positifs. **La suite $(u_n)$ est strictement croissante.**

### Q4

#### Solution

La boucle avance tant que $u_n\le 8{,}5$. Elle s'arrête au premier rang où $u_n>8{,}5$. La formule explicite donne

$$
u_8=8{,}217031.
$$

$$
u_9=8{,}6953279.
$$

La suite étant croissante, **le programme renvoie $9$**. Selon ce modèle, le **neuvième mois** est le premier où la FAQ contient plus de $850$ questions.

## Partie B — Une autre modélisation

### Q1

#### Solution

Pour $n=1$, l'exposant est nul, d'où $v_1=9-6$. Au deuxième mois, $v_2=9-6\mathrm{e}^{-0{,}19}$. Au centième,

$$
\boxed{v_1=3{,}00}.
$$

$$
\boxed{v_2\approx 4{,}04}.
$$

### Q2

#### Solution

En isolant l'exponentielle dans l'inégalité $v_n>8{,}5$, on obtient

$$
\mathrm{e}^{-0{,}19(n-1)}<\frac{1}{12}.
$$

Par croissance stricte du logarithme népérien, cette condition équivaut à

$$
-0{,}19(n-1)<-\ln(12).
$$

La division par $-0{,}19$ donne

$$
n-1>\frac{\ln(12)}{0{,}19}.
$$

Le quotient vaut environ $13{,}078$. Le plus petit entier $n-1$ admissible est $14$. **Le premier rang est donc $n=15$.**

## Partie C — Comparaison des deux modèles

### Q1

#### Solution

Le seuil de $850$ questions correspond à $8{,}5$ centaines. Le premier modèle le dépasse au neuvième mois et le second au quinzième. **Le premier modèle conduit à modifier le site le plus tôt, au neuvième mois.**

### Q2

#### Solution

La puissance $0{,}9^n$ tend vers zéro, car $0{,}9\in]0\,;1[$. L'expression $\mathrm{e}^{-0{,}19(n-1)}$ tend aussi vers zéro, puisque son exposant tend vers $-\infty$. Ainsi,

$$
\lim_{n\to+\infty}u_n=13.
$$

$$
\lim_{n\to+\infty}v_n=9.
$$

Cela représente respectivement $1\,300$ et $900$ questions. **Le premier modèle prévoit le plus grand nombre de questions à long terme.**

## Exercice 4 (5 points)

### Q1

#### Solution

Dans le repère donné, $\overrightarrow{AE}$ est le troisième vecteur de base. Par la règle du parallélogramme dans la face $ABCD$,

$$
\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}.
$$

Dans le cube, $\overrightarrow{CG}=\overrightarrow{AE}$. Par la relation de Chasles,

$$
\overrightarrow{AG}=\overrightarrow{AC}+\overrightarrow{AE}.
$$

On obtient **$E(0\,;0\,;1)$**, **$C(1\,;1\,;0)$** et **$G(1\,;1\,;1)$**.

### Q2

#### Solution

La droite $(EC)$ passe par $E$ et a pour vecteur directeur $\overrightarrow{EC}(1\,;1\,;-1)$. Pour $t\in\mathbb R$, une représentation paramétrique est

$$
\boxed{\begin{cases}
x=t\\
y=t\\
z=1-t
\end{cases}}.
$$

### Q3

#### Solution

On a $B(1\,;0\,;0)$ et $D(0\,;1\,;0)$. Dans le plan $(GBD)$, les vecteurs $\overrightarrow{BD}(-1\,;1\,;0)$ et $\overrightarrow{BG}(0\,;1\,;1)$ sont non colinéaires.

Dans le repère orthonormé, leurs produits scalaires avec $\overrightarrow{EC}$ valent respectivement $-1+1+0$ et $0+1-1$. Les deux sont nuls. **La droite $(EC)$ est donc orthogonale au plan $(GBD)$.**

### Q4a

#### Solution

Le vecteur $\overrightarrow{EC}(1\,;1\,;-1)$ est normal au plan d'après la question précédente. Une équation cartésienne de $(GBD)$ est donc de la forme $x+y-z+d=0$. Comme le plan passe par $B(1\,;0\,;0)$, on a $d=-1$. L'équation cherchée est

$$
\boxed{x+y-z-1=0}.
$$

### Q4b

#### Solution

En reportant les coordonnées du point courant de $(EC)$ dans l'équation du plan, on obtient

$$
t+t-(1-t)-1=0.
$$

Cette équation se réduit à $3t-2=0$, d'où $t=2/3$. Ainsi, **$I\left(\frac23\,;\frac23\,;\frac13\right)$**.

### Q4c

#### Solution

La droite $(EC)$ est orthogonale au plan $(GBD)$. Le point $I$ est donc le projeté orthogonal de $E$ et la distance cherchée est $EI$.

Le paramètre de $I$ donne $\overrightarrow{EI}=\frac23\overrightarrow{EC}$. Or $EC=\sqrt{1^2+1^2+(-1)^2}$, d'où

$$
\boxed{EI=\frac{2\sqrt{3}}{3}}.
$$

### Q5a

#### Solution

Le segment $[BD]$ est une diagonale de la face carrée $ABCD$. Les segments $[BG]$ et $[DG]$ sont des diagonales des faces carrées $BCGF$ et $DCGH$ respectivement.

Par Pythagore, chacune mesure $\sqrt{1^2+1^2}$, soit $\sqrt{2}$. **Le triangle $BDG$ est équilatéral.**

### Q5b

#### Solution

Soit $J$ le milieu de $[BD]$. Comme $GB=GD$, la droite $(GJ)$ est la médiatrice du segment $[BD]$ dans le plan du triangle.

Dans le triangle $BGJ$ rectangle en $J$,

$$
GJ^2=GB^2-BJ^2.
$$

Avec $GB=\sqrt{2}$ et $BJ=\sqrt{2}/2$, on obtient $GJ=\sqrt{6}/2$. L'aire de $BDG$ vaut $\frac12 BD\cdot GJ$, soit

$$
\boxed{\mathcal A_{BDG}=\frac{\sqrt 3}{2}}.
$$

### Q6

#### Solution

Prenons la face $BDG$ comme base. La hauteur issue de $E$ est la distance au plan $(GBD)$, soit $EI$. D'où

$$
V=\frac13\times\frac{\sqrt 3}{2}\times\frac{2\sqrt 3}{3}.
$$

$$
\boxed{V=\frac13}.
$$

## Bilan

Les réponses du QCM sont **b, b, b, b, c**. La fonction de l'exercice 2 atteint son minimum $4-8\ln(2)$ en $2$.

Le premier modèle de FAQ dépasse $850$ questions au neuvième mois et tend vers $1\,300$ questions. Le second franchit ce seuil au quinzième mois et tend vers $900$ questions. Le volume du tétraèdre $EGBD$ est $\frac13$.

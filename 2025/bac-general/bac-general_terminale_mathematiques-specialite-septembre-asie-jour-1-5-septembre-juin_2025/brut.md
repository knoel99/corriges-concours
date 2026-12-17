# Bac général Terminale — Mathématiques (spécialité) — Asie, jour 1, 5 septembre 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/43b9ee78d3c79a3e75dbe1e30a13f82bfd487eed#diff-9acd45d35411e285a1a3bde37db2de99f66abc31ee245e2ee0640dca5982b3cf) |

## Présentation du sujet

L’épreuve 25-MATPE4 dure quatre heures et a un coefficient de 16. La calculatrice en mode examen ou la calculatrice sans mémoire est autorisée. Les quatre exercices indépendants sont obligatoires.

- L’exercice 1 (5 points) demande de justifier cinq affirmations sur la fonction $f$ définie par $f(x)=x\mathrm e^{-2x}$.
- L’exercice 2 (5 points) établit l’alignement des trois centres du triangle $ABG$ dans un cube.
- L’exercice 3 (4,75 points) étudie le nombre de bonnes réponses à un QCM et la note obtenue.
- L’exercice 4 (5,25 points) utilise des arbres de probabilités pour établir et résoudre des récurrences.

## Exercice 1

### Q1

#### Solution

**Vraie.** Par la règle de dérivation d’un produit, pour tout réel $x$,

$$
f'(x)=\mathrm e^{-2x}-2x\mathrm e^{-2x}.
$$

On obtient donc

$$
\boxed{f'(x)=(1-2x)\mathrm e^{-2x}}.
$$

### Q2

#### Solution

**Vraie.** Pour tout réel $x$,

$$
\begin{aligned}
f'(x)+2f(x)&=(1-2x)\mathrm e^{-2x}+2x\mathrm e^{-2x}\\
&=\mathrm e^{-2x}.
\end{aligned}
$$

Ainsi $f$ satisfait l’équation différentielle sur $\mathbb R$.

### Q3

#### Solution

**Fausse.** En dérivant $f'$,

$$
\begin{aligned}
f''(x)&=-2\mathrm e^{-2x}-2(1-2x)\mathrm e^{-2x}\\
&=4(x-1)\mathrm e^{-2x}.
\end{aligned}
$$

Comme l’exponentielle est strictement positive, $f''$ est strictement négative sur $]-\infty\,;1[$. La fonction $f$ est concave sur $]-\infty\,;1]$ et strictement concave à l’intérieur de cet intervalle.

### Q4

#### Solution

**Vraie.** Pour $x\ge 0$, on a $f(x)\ge 0$. Sur $]-\infty\,;0]$, la dérivée $f'$ est strictement positive, donc $f$ est strictement croissante.

La fonction est continue sur $[-1\,;0]$. On a $f(-1)=-\mathrm e^2<-1$ et $f(0)=0$. Le théorème des valeurs intermédiaires donne donc une solution dans $]-1\,;0[$. La stricte croissance sur $]-\infty\,;0]$ assure son unicité sur cet intervalle, donc **sur $\mathbb R$**.

### Q5

#### Solution

**Vraie.** La fonction $f$ est positive ou nulle sur $[0\,;1]$. Une primitive de $f$ sur cet intervalle est

$$
F(x)=-\frac{2x+1}{4}\mathrm e^{-2x}.
$$

En effet,

$$
\begin{aligned}
F'(x)&=\left(-\frac12+\frac{2x+1}{2}\right)\mathrm e^{-2x}\\
&=x\mathrm e^{-2x}.
\end{aligned}
$$

L’aire du domaine vérifie

$$
\begin{aligned}
\mathcal A&=\int_0^1 f(x)\,\mathrm dx\\
&=F(1)-F(0).
\end{aligned}
$$

On trouve, en unités d’aire,

$$
\boxed{\mathcal A=\frac14-\frac{3\mathrm e^{-2}}4}.
$$

## Exercice 2

### Q1

#### Solution

$$
\begin{array}{c|c}
\text{Point} & \text{Coordonnées}\\ \hline
A & (0\,;0\,;0)\\
B & (1\,;0\,;0)\\
G & (1\,;1\,;1)\\
I & \left(\frac12\,;0\,;0\right)\\
J & \left(1\,;\frac12\,;\frac12\right)
\end{array}
$$

### Q2.a

#### Solution

La droite $(AJ)$ passe par $A$. Elle admet pour vecteur directeur $2\overrightarrow{AJ}$, de coordonnées $(2\,;1\,;1)$. Une représentation paramétrique, pour $s\in\mathbb R$, est

$$
\begin{cases}
x=2s\\
y=s\\
z=s.
\end{cases}
$$

### Q2.b

#### Solution

La droite $(IG)$ passe par $I$. Elle est dirigée par $\overrightarrow{IG}$, de coordonnées $\left(\frac12\,;1\,;1\right)$. On obtient, pour $t\in\mathbb R$,

$$
\begin{cases}
x=\frac12+\frac12 t\\
y=t\\
z=t.
\end{cases}
$$

### Q2.c

#### Solution

L’égalité des ordonnées impose $s=t$, ce qui assure aussi l’égalité des cotes. L’égalité des abscisses devient

$$
2t=\frac12+\frac12t.
$$

Cette équation a pour unique solution $t=\frac13$. Avec cette valeur commune des paramètres, les deux représentations donnent le même point. Les droites sont donc sécantes en **$S\left(\frac23\,;\frac13\,;\frac13\right)$**.

### Q3.a

#### Solution

On a $\overrightarrow{AB}=(1\,;0\,;0)$ et $\overrightarrow{AG}=(1\,;1\,;1)$. Ces vecteurs sont non colinéaires et dirigent le plan $(ABG)$. Pour $\vec n=(0\,;-1\,;1)$,

$$
\vec n\cdot\overrightarrow{AB}=0.
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AG}&=-1+1\\
&=0.
\end{aligned}
$$

Le vecteur $\vec n$, non nul, est donc **normal au plan $(ABG)$**.

### Q3.b

#### Solution

Comme $\vec n$ est normal à $(ABG)$, une équation cartésienne de ce plan est de la forme $-y+z+d=0$. Le point $A(0\,;0\,;0)$ appartient au plan, donc $d=0$. Une équation cherchée est

$$
\boxed{-y+z=0}.
$$

### Q3.c

#### Solution

Pour un point de la droite $(d)$, on a $y=-t$ et $z=1+t$. La condition d’appartenance au plan $(ABG)$ devient

$$
1+2t=0.
$$

L’unique solution est $t=-\frac12$. L’abscisse sur $(d)$ vaut toujours $\frac12$, et les deux autres coordonnées valent $\frac12$ pour ce paramètre. La droite coupe donc le plan en **$L\left(\frac12\,;\frac12\,;\frac12\right)$**.

### Q3.d

#### Solution

Dans le repère orthonormé, chaque différence de coordonnées entre $L$ et l’un des trois sommets vaut $\frac12$ ou $-\frac12$. Le carré de chaque distance est donc $3\left(\frac12\right)^2$.

**Les trois sommets sont à la même distance de $L$, égale à $\frac{\sqrt3}{2}$.**

### Q4

#### Solution

On a $\overrightarrow{BA}=(-1\,;0\,;0)$ et $\overrightarrow{BG}=(0\,;1\,;1)$. Leur produit scalaire vérifie

$$
\overrightarrow{BA}\cdot\overrightarrow{BG}=0.
$$

Le triangle $ABG$ est donc **rectangle en $B$**.

### Q5.a

#### Solution

Le centre du cercle circonscrit est **$L$**, le centre de gravité est **$S$** et l’orthocentre est **$B$**.

### Q5.b

#### Solution

On calcule

$$
\overrightarrow{BL}=\left(-\frac12\,;\frac12\,;\frac12\right).
$$

$$
\overrightarrow{BS}=\left(-\frac13\,;\frac13\,;\frac13\right).
$$

Il en résulte

$$
\overrightarrow{BS}=\frac23\overrightarrow{BL}.
$$

Les vecteurs sont colinéaires et $\overrightarrow{BL}$ est non nul. **Les trois points sont alignés sur la droite $(BL)$.**

## Exercice 3

### Q1

#### Solution

On modélise les dix réponses au hasard par dix choix indépendants. Chacun est une épreuve de Bernoulli dont le succès est une bonne réponse et a pour probabilité $\frac14$. Le nombre de succès $X$ suit donc **la loi binomiale de paramètres $10$ et $\frac14$**.

### Q2

#### Solution

La formule de la loi binomiale donne

$$
P(X=5)=\binom{10}{5}\left(\frac14\right)^5\left(\frac34\right)^5.
$$

À $10^{-4}$ près, on trouve

$$
\boxed{P(X=5)\approx 0{,}0584}.
$$

### Q3

#### Solution

L’espérance d’une loi binomiale de paramètres $n$ et $p$ vaut $np$. Ici,

$$
\begin{aligned}
\mathbb E(X)&=10\times\frac14\\
&=2{,}5.
\end{aligned}
$$

Sur un grand nombre de QCM de ce type, Dominique obtiendrait **en moyenne $2{,}5$ bonnes réponses par QCM**.

### Q4.a

#### Solution

Pour obtenir dix points, les dix réponses doivent être correctes. Par indépendance des choix,

$$
\boxed{P(Y=10)=\left(\frac14\right)^{10}}.
$$

### Q4.b

#### Solution

Avec trois bonnes réponses, Dominique obtient $3-7\times 0{,}5=-0{,}5$ point. Avec quatre bonnes réponses, Dominique obtient $4-6\times 0{,}5=1$ point. Chaque bonne réponse supplémentaire remplace une mauvaise réponse et augmente la note de $1{,}5$ point. La note est donc positive **à partir de quatre bonnes réponses**.

### Q4.c

#### Solution

D’après la question précédente, $Y\le 0$ exactement lorsque $X\le 3$. En additionnant les probabilités de zéro, une, deux et trois bonnes réponses, on obtient

$$
P(Y\le 0)=\frac{3^{10}+10\times 3^9+45\times 3^8+120\times 3^7}{4^{10}}.
$$

Au centième,

$$
\boxed{P(Y\le 0)\approx 0{,}78}.
$$

### Q4.d

#### Solution

Il y a $X$ bonnes réponses et $10-X$ mauvaises réponses. En appliquant le barème,

$$
Y=X-\frac12(10-X).
$$

Après développement,

$$
\boxed{Y=1{,}5X-5}.
$$

### Q4.e

#### Solution

Par linéarité de l’espérance,

$$
\begin{aligned}
\mathbb E(Y)&=1{,}5\,\mathbb E(X)-5\\
&=1{,}5\times 2{,}5-5.
\end{aligned}
$$

La note moyenne vaut donc **$-1{,}25$ point**.

## Exercice 4 — Partie A

### Q1

#### Solution

L’arbre part de $A_1$, événement de probabilité 1. Pour chaque nœud, la branche conduisant à l’événement contraire porte le complément à 1 de l’autre probabilité.

$$
A_1
\begin{cases}
\xrightarrow{0{,}3} A_2
  \begin{cases}
  \xrightarrow{0{,}3} A_3\\
  \xrightarrow{0{,}7} \overline{A_3}
  \end{cases}\\[1em]
\xrightarrow{0{,}7} \overline{A_2}
  \begin{cases}
  \xrightarrow{0{,}7} A_3\\
  \xrightarrow{0{,}3} \overline{A_3}
  \end{cases}
\end{cases}
$$

### Q2

#### Solution

Comme $A_1$ est certain, $P(A_2)=0{,}3$. En appliquant la formule des probabilités totales à $A_2$ et $\overline{A_2}$,

$$
\begin{aligned}
p_3&=P(A_2)\,P_{A_2}(A_3)+P(\overline{A_2})\,P_{\overline{A_2}}(A_3)\\
&=0{,}3\times 0{,}3+0{,}7\times 0{,}7.
\end{aligned}
$$

Ainsi,

$$
\boxed{p_3=0{,}58}.
$$

### Q3

#### Solution

Le chemin qui passe par $A_2$ puis $A_3$ a pour probabilité $0{,}3\times 0{,}3$. Comme $P(A_3)=0{,}58$,

$$
\begin{aligned}
P_{A_3}(A_2)&=\frac{P(A_2\cap A_3)}{P(A_3)}\\
&=\frac{0{,}09}{0{,}58}.
\end{aligned}
$$

À $10^{-2}$ près,

$$
\boxed{P_{A_3}(A_2)\approx 0{,}16}.
$$

## Exercice 4 — Partie B

### Q1

#### Solution

Les probabilités du premier niveau sont $p_n$ et son complément. Pour $n\ge 2$, on applique ensuite les deux règles de transition de l’énoncé.

$$
\text{Racine}
\begin{cases}
\xrightarrow{p_n} A_n
  \begin{cases}
  \xrightarrow{0{,}3} A_{n+1}\\
  \xrightarrow{0{,}7} \overline{A_{n+1}}
  \end{cases}\\[1em]
\xrightarrow{1-p_n} \overline{A_n}
  \begin{cases}
  \xrightarrow{0{,}7} A_{n+1}\\
  \xrightarrow{0{,}3} \overline{A_{n+1}}
  \end{cases}
\end{cases}
$$

Pour $n=1$, la branche vers $\overline{A_1}$ a un poids nul. On ne peut donc pas conditionner par $\overline{A_1}$. Seules les branches issues de $A_1$ interviennent, comme en partie A.

### Q2.a

#### Solution

On additionne les probabilités des deux chemins menant à $A_{n+1}$. Le chemin issu de $\overline{A_1}$ contribue pour zéro lorsque $n=1$. Pour tout $n\ge 1$,

$$
p_{n+1}=0{,}3p_n+0{,}7(1-p_n).
$$

On développe pour obtenir

$$
\boxed{p_{n+1}=-0{,}4p_n+0{,}7}.
$$

### Q2.b

#### Solution

En retranchant $0{,}5$ aux deux membres de la relation précédente,

$$
\begin{aligned}
u_{n+1}&=-0{,}4p_n+0{,}2\\
&=-0{,}4(p_n-0{,}5)\\
&=-0{,}4u_n.
\end{aligned}
$$

La valeur initiale est

$$
\begin{aligned}
u_1&=p_1-0{,}5\\
&=0{,}5.
\end{aligned}
$$

La suite $(u_n)$ est **géométrique de raison $-0{,}4$ et de premier terme $0{,}5$**.

### Q2.c

#### Solution

À partir de $u_1$, on multiplie $n-1$ fois par la raison pour obtenir le terme de rang $n$. Ainsi, pour tout $n\ge 1$,

$$
\boxed{u_n=\frac12(-0{,}4)^{n-1}}.
$$

Comme $p_n=u_n+0{,}5$,

$$
\boxed{p_n=\frac12+\frac12(-0{,}4)^{n-1}}.
$$

### Q2.d

#### Solution

La raison $-0{,}4$ est de valeur absolue strictement inférieure à 1. Ses puissances tendent vers zéro et l’expression de $p_n$ donne

$$
\boxed{\lim_{n\to+\infty}p_n=\frac12}.
$$

## Exercice 4 — Partie C

### Q1

#### Solution

Depuis $A_n$, la probabilité de passer à $\overline{A_{n+1}}$ vaut $x$. La branche complémentaire porte donc $1-x$.

Au premier rang, $A_1$ est certain, donc $p_2=1-x$. Le conditionnement par $\overline{A_1}$ n’est pas défini.

Pour $n\ge 2$, la branche de $\overline{A_n}$ vers $A_{n+1}$ porte $x$. La somme des probabilités des deux chemins donne la relation suivante, qui reste valable pour $n=1$.

$$
p_{n+1}=(1-x)p_n+x(1-p_n).
$$

On obtient, pour tout $n\ge 1$,

$$
\boxed{p_{n+1}=(1-2x)p_n+x}.
$$

### Q2

#### Solution

Posons $q=1-2x$. Dans la formule au rang initial, la puissance d’exposant zéro vaut 1 par convention, y compris si $q=0$.

**Initialisation.** Au rang 1, la formule donne $\frac12q^0+\frac12=1$. On retrouve $p_1$.

**Hérédité.** Supposons que $p_n=\frac12q^{n-1}+\frac12$ à un rang $n\ge 1$. D’après la relation de récurrence,

$$
\begin{aligned}
p_{n+1}&=q\left(\frac12q^{n-1}+\frac12\right)+x\\
&=\frac12q^n+\frac q2+x.
\end{aligned}
$$

Or $\frac q2+x=\frac12$ par définition de $q$. On a donc $p_{n+1}=\frac12q^n+\frac12$, ce qui établit l’hérédité.

Par récurrence, pour tout $n\ge 1$,

$$
\boxed{p_n=\frac12(1-2x)^{n-1}+\frac12}.
$$

### Q3

#### Solution

Comme $0<x<1$, on a $\lvert 1-2x\rvert<1$. La puissance $(1-2x)^{n-1}$ tend donc vers zéro. La suite $(p_n)$ converge et

$$
\boxed{\lim_{n\to+\infty}p_n=\frac12}.
$$

## Bilan

L’étude de l’exponentielle mobilise la dérivation d’un produit, le signe de la dérivée seconde, le théorème des valeurs intermédiaires et l’évaluation d’une primitive. Dans le cube, les représentations paramétriques donnent le point $S$, tandis que le vecteur normal au plan permet de déterminer $L$. La colinéarité des vecteurs issus de $B$ établit l’alignement.

Le nombre de bonnes réponses suit une loi binomiale et la note dépend de ce nombre par une relation affine. Dans l’exercice 4, la somme des probabilités des chemins donne la récurrence. L’écart à $\frac12$ évolue géométriquement dans les parties B et C, ce qui donne la même limite dans les deux modèles.

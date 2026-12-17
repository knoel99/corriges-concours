# Bac général Terminale — Mathématiques (spécialité) — Asie (2) 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f3f46a3c5e4523c77c2cffc583a79e64297d9723#diff-b52993c4437076a48a07d2c7b53e5da895cc01a067a97bdaf73659c2e7460963) |

## Présentation du sujet

L’épreuve de quatre heures comprend trois exercices communs de cinq points chacun et un exercice de cinq points à choisir entre A et B. Les trois exercices communs portent sur l’analyse et les suites, la géométrie dans l’espace, puis le dénombrement et les probabilités. Le corrigé traite aussi les deux options, sur la croissance d’un bambou (A) et sur une suite définie à l’aide du logarithme (B).

## Exercice 1 — QCM

### Q1

#### Solution

**Réponse C.** Par croissance comparée en $-\infty$, $x^2e^x$ et $xe^x$ tendent vers zéro. Comme $e^x$ tend aussi vers zéro, on obtient

$$
\boxed{\lim_{x\to-\infty}(x^2-2x-1)e^x=0}
$$

La dérivation du produit donne

$$
f'(x)=(x^2-3)e^x
$$

Cette formule écarte A. De plus, $f'(-2)$ vaut $e^{-2}$, qui est strictement positif. La décroissance proposée en B est donc impossible.

### Q2

#### Solution

**Réponse C.** L’exponentielle tend vers zéro en $-\infty$ et vers $+\infty$ en $+\infty$. Il en résulte

$$
\lim_{x\to-\infty}\frac{3}{5+e^x}=\frac35
$$

$$
\lim_{x\to+\infty}\frac{3}{5+e^x}=0
$$

La courbe admet deux asymptotes horizontales, d’équations $y=\frac35$ et $y=0$. Le dénominateur est strictement positif sur $\mathbb R$ et la fonction y est continue.

### Q3

#### Solution

**Réponse B.** La courbe du sujet coupe l’axe des abscisses en $-3$, $2$ et $5$. À chacune de ces abscisses, $f''$ change de signe et la courbe de $f$ change de convexité. Elle présente donc **trois points d’inflexion**.

La dérivée seconde est négative sur $]2\,;\,3]$, ce qui écarte A. Elle est positive sur $[0\,;\,2[$, donc $f'$ est croissante sur $[0\,;\,2]$, ce qui écarte C.

### Q4

#### Solution

**Réponse A.** Pour tout $n\in\mathbb N$,

$$
u_{n+1}-u_n=2n-16
$$

La suite décroît jusqu’au rang $8$, vérifie $u_9=u_8$ et croît strictement à partir du rang $9$. Son minimum vaut $u_8=-52$.

On a $u_0=20$ et $u_{54}=2018$. Vu les variations, tous les termes jusqu’au rang 54 sont au plus égaux à 2018. À partir du rang 55, ils sont au moins égaux à $u_{55}=2110$. Aucun terme ne vaut donc 2021.

### Q5

#### Solution

**Aucune proposition n’est exacte.** Le terme initial $u_0=2$ est inférieur à $20$. Si $u_n<20$, la relation de récurrence donne

$$
u_{n+1}<0{,}75\times20+5
$$

Le membre de droite vaut $20$. Par récurrence, $u_n<20$ pour tout $n$. Le test `u < 45` reste donc vrai à chaque passage dans la boucle. **La fonction ne renvoie aucune valeur.**

## Exercice 2 — Géométrie dans l’espace

### Q1

#### Solution

Dans le repère choisi, $D(0\,;\,1\,;\,0)$ et $C(1\,;\,1\,;\,0)$. Le milieu de $[DC]$ est donc $K(\frac12\,;\,1\,;\,0)$. Comme $A$ est l’origine, les coordonnées des vecteurs cherchés sont celles de leurs extrémités.

$$
\boxed{\overrightarrow{AK}=\begin{pmatrix}\tfrac12\\1\\0\end{pmatrix}}
$$

$$
\boxed{\overrightarrow{AL}=\begin{pmatrix}0\\1\\\tfrac32\end{pmatrix}}
$$

### Q2.a

#### Solution

Dans le repère orthonormé,

$$
\vec n\cdot\overrightarrow{AK}=6\times\frac12-3
$$

$$
\vec n\cdot\overrightarrow{AL}=-3+2\times\frac32
$$

Ces deux produits sont nuls. Les vecteurs $\overrightarrow{AK}$ et $\overrightarrow{AL}$ sont non colinéaires, car le premier a une abscisse non nulle et le second une abscisse nulle. Le vecteur $\vec n$ est non nul et orthogonal à ces deux directions du plan. **Il est donc normal à $(AKL)$.**

### Q2.b

#### Solution

Avec le vecteur normal $\vec n$, une équation du plan s’écrit $6x-3y+2z+d=0$. Comme $A(0\,;\,0\,;\,0)$ appartient au plan, $d=0$. D’où

$$
\boxed{6x-3y+2z=0}
$$

### Q2.c

#### Solution

La droite $\Delta$ passe par $D(0\,;\,1\,;\,0)$ et a pour vecteur directeur $\vec n$. Elle a pour système d’équations paramétriques, avec $t\in\mathbb R$,

$$
\boxed{\begin{cases}
x=6t\\
y=1-3t\\
z=2t
\end{cases}}
$$

### Q2.d

#### Solution

Le projeté orthogonal de $D$ sur $(AKL)$ est le point d’intersection de $\Delta$ avec ce plan. En substituant les coordonnées du point de paramètre $t$ dans l’équation du plan, on obtient

$$
6(6t)-3(1-3t)+2(2t)=0
$$

Après réduction,

$$
49t-3=0
$$

L’unique paramètre de l’intersection vaut $\frac3{49}$. Les équations de $\Delta$ donnent alors **$N(\frac{18}{49}\,;\,\frac{40}{49}\,;\,\frac{6}{49})$**.

### Q3.a

#### Solution

Le triangle $ADK$ est rectangle en $D$. Avec $AD=1$ et $DK=\frac12$, son aire vaut $\frac14$.

Le plan $(ADK)$ est le plan de cote nulle et $\overrightarrow{DL}$ est dirigé selon $\overrightarrow{AI}$. La hauteur issue de $L$ vaut donc $DL=\frac32$.

$$
V_{ADKL}=\frac13\times\frac14\times\frac32
$$

Le volume du tétraèdre est **$\frac18$ d’unité de volume**.

### Q3.b

#### Solution

La distance cherchée est $DN$. Le paramètre trouvé en Q2.d donne

$$
\overrightarrow{DN}=\frac3{49}\vec n
$$

La norme de $\vec n$ est $\sqrt{6^2+(-3)^2+2^2}$, soit $7$. Il vient

$$
\boxed{DN=\frac37}
$$

### Q3.c

#### Solution

En prenant $AKL$ pour base, le tétraèdre a pour hauteur $DN$. L’aire de $AKL$ s’obtient donc par

$$
\mathcal A_{AKL}=\frac{3V_{ADKL}}{DN}
$$

En remplaçant le volume par $\frac18$ et la hauteur par $\frac37$, on trouve **$\frac78$ d’unité d’aire**.

## Exercice 3 — Tickets cœurs

### Q1

#### Solution

Les trois cœurs occupent trois cases distinctes et leur ordre de placement ne distingue pas les tickets. Le nombre de placements est le nombre de choix de trois cases parmi neuf.

$$
\binom93=\frac{9\times8\times7}{3\times2\times1}
$$

Il y a **84 placements possibles**.

### Q2

#### Solution

Les placements sont équiprobables. Les configurations gagnantes sont les trois lignes, les trois colonnes et les deux grandes diagonales de la grille, soit huit placements distincts. En notant $G$ l’événement « le ticket est gagnant », on a $\mathbb P(G)=\frac8{84}$, d’où

$$
\boxed{\mathbb P(G)=\frac2{21}}
$$

### Q3

#### Solution

Le gain net $Y$ vaut $4$ euros en cas de succès, après déduction du prix du ticket, et $-1$ euro en cas d’échec. L’espérance du gain net, en euros, est

$$
\mathbb E(Y)=4\times\frac2{21}-\frac{19}{21}
$$

$$
\boxed{\mathbb E(Y)=-\frac{11}{21}}
$$

**Le jeu est défavorable au joueur**, qui perd en moyenne environ $0{,}52$ euro par ticket.

### Q4.a

#### Solution

Les vingt générations sont indépendantes. Chacune est une épreuve de Bernoulli de probabilité de succès $\frac2{21}$. La variable $X$ compte le nombre de succès, donc

$$
\boxed{X\sim\mathcal B\left(20\,;\,\frac2{21}\right)}
$$

### Q4.b

#### Solution

Par la formule de la loi binomiale,

$$
\mathbb P(X=5)=\binom{20}{5}\left(\frac2{21}\right)^5\left(\frac{19}{21}\right)^{15}
$$

$$
\boxed{\mathbb P(X=5)\approx 0{,}027}
$$

### Q4.c

#### Solution

L’événement contraire de « au moins un ticket gagnant » est « les vingt tickets sont perdants ». Par indépendance,

$$
\mathbb P(X\ge 1)=1-\left(\frac{19}{21}\right)^{20}
$$

$$
\boxed{\mathbb P(X\ge 1)\approx 0{,}865}
$$

En générant vingt tickets, le joueur a **environ $86{,}5\,\%$ de chances d’obtenir au moins un ticket gagnant**.

## Exercice A — Partie I — Modèle discret

### Q1

#### Solution

Pour $u_0=1$, la relation de récurrence donne

$$
u_1=1+0{,}05(20-1)
$$

$$
\boxed{u_1=1{,}95}
$$

Le bambou mesure $1{,}95$ m après un jour.

### Q2.a

#### Solution

Dans $u_{n+1}=u_n+0{,}05(20-u_n)$, le coefficient de $u_n$ après développement vaut $1-0{,}05$ et le terme constant vaut $0{,}05\times20$. Pour tout $n$,

$$
\boxed{u_{n+1}=0{,}95u_n+1}
$$

### Q2.b

#### Solution

On a $v_0=20-u_0$, soit $19$. Pour tout $n$,

$$
v_{n+1}=20-(0{,}95u_n+1)
$$

Le membre de droite se factorise en $0{,}95(20-u_n)$. Ainsi,

$$
v_{n+1}=0{,}95v_n
$$

**La suite $(v_n)$ est géométrique de terme initial $19$ et de raison $0{,}95$.**

### Q2.c

#### Solution

Pour tout $n$, la formule du terme général d’une suite géométrique donne

$$
v_n=19\times0{,}95^n
$$

Comme $u_n=20-v_n$, on obtient

$$
\boxed{u_n=20-19\times0{,}95^n}
$$

### Q3

#### Solution

Puisque $0{,}95$ est strictement compris entre zéro et un, $0{,}95^n$ tend vers zéro. D’où

$$
\boxed{\lim_{n\to+\infty}u_n=20}
$$

La taille du bambou tend vers **20 m**.

## Exercice A — Partie II — Modèle continu

### Q1

#### Solution

La fonction $L$ est dérivable et, pour tout $t\ge 0$,

$$
L'(t)=0{,}95e^{-0{,}05t}
$$

D’autre part, $20-L(t)=19e^{-0{,}05t}$. Multiplier cet écart par $0{,}05$ redonne $L'(t)$. **La fonction $L$ est donc solution de $(E)$.**

Enfin, comme $e^0=1$,

$$
\boxed{L(0)=1}
$$

### Q2.a

#### Solution

En mètres par jour, la vitesse initiale vaut $L'(0)=0{,}95$. Au bout de cinq jours, elle vaut

$$
L'(5)=0{,}95e^{-0{,}25}
$$

Comme $e^{-0{,}25}<1$, **$L'(5)<L'(0)$**. La vitesse est passée de $0{,}95$ m/jour à environ $0{,}740$ m/jour.

### Q2.b

#### Solution

L’exposant $-0{,}05t$ tend vers $-\infty$ quand $t$ tend vers $+\infty$, donc

$$
\boxed{\lim_{t\to+\infty}L'(t)=0}
$$

**Ce résultat est cohérent avec le modèle.** La taille se rapproche de $20$ m, donc l’écart à la taille maximale tend vers zéro. La vitesse, proportionnelle à cet écart, tend également vers zéro.

## Exercice B — Partie I

### Q1

#### Solution

La cellule B2 contient $u_0$. Pour que B3 calcule $f(u_0)$ et que la référence s’ajuste lors de la recopie, on saisit **`=B2-LN(B2-1)`**.

### Q2

#### Solution

Les valeurs affichées diminuent de $10$ à environ $2{,}0000009$. On conjecture que **la suite $(u_n)$ est décroissante et converge vers $2$**.

## Exercice B — Partie II

### Q1

#### Solution

Au voisinage de $1$ à droite, le terme $x-1$ tend vers $0^+$. Son logarithme tend vers $-\infty$ et $x$ a une limite finie. D’où

$$
\boxed{\lim_{x\to1^+}f(x)=+\infty}
$$

### Q2.a

#### Solution

Sur $]1\,;\,+\infty[$, la dérivée de $\ln(x-1)$ vaut $\frac1{x-1}$, donc

$$
f'(x)=1-\frac1{x-1}
$$

En réduisant au même dénominateur,

$$
\boxed{f'(x)=\frac{x-2}{x-1}}
$$

### Q2.b

#### Solution

Le dénominateur $x-1$ est positif sur le domaine. Le signe de $f'$ est celui de $x-2$. Comme $\ln 1=0$, le minimum est $f(2)=2$.

En utilisant la limite obtenue en $1$ et celle admise en $+\infty$, on obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
x & 1 & & 2 & & +\infty \\
\hline
f'(x) & & - & 0 & + & \\
\hline
f(x) & +\infty & \searrow & 2 & \nearrow & +\infty
\end{array}
$$

### Q2.c

#### Solution

La fonction $f$ est croissante sur $[2\,;\,+\infty[$ et $f(2)=2$. Par conséquent, pour tout $x\ge 2$,

$$
\boxed{f(x)\ge 2}
$$

## Exercice B — Partie III

### Q1

#### Solution

Au rang initial, $u_0$ vaut $10$ et est donc supérieur à $2$.

Supposons $u_n\ge 2$ pour un certain entier $n$. Alors $f(u_n)$ est défini et la Q2.c de la partie II donne $f(u_n)\ge 2$. Le terme suivant est donc défini et vérifie la propriété. Par récurrence,

$$
\boxed{u_n\ge 2\text{ pour tout }n\in\mathbb N}
$$

### Q2

#### Solution

Pour tout $n$,

$$
u_{n+1}-u_n=-\ln(u_n-1)
$$

D’après Q1, $u_n-1\ge 1$. Le logarithme est croissant et $\ln 1=0$, donc $\ln(u_n-1)\ge 0$. La différence $u_{n+1}-u_n$ est négative ou nulle. **La suite $(u_n)$ est décroissante.**

### Q3

#### Solution

La suite $(u_n)$ est décroissante et minorée par $2$. Par le théorème de convergence des suites monotones, **elle converge vers une limite finie $L$, avec $L\ge 2$**.

### Q4

#### Solution

L’égalité admise $f(L)=L$ donne

$$
L-\ln(L-1)=L
$$

On en déduit $\ln(L-1)=0$, donc $L-1=1$. Ainsi,

$$
\boxed{L=2}
$$

## Bilan

Le calcul du volume avec deux bases relie l’aire de $AKL$ à la distance de $D$ au plan. La loi binomiale décrit le nombre de succès sur vingt essais, tandis que l’espérance du gain net mesure le résultat financier moyen par ticket.

Dans les deux exercices au choix, la limite correspond à une valeur d’équilibre. Pour le bambou, l’écart à $20$ s’annule à la limite dans les deux modèles. Pour la suite de l’exercice B, la borne $2$ devient la limite après identification du point fixe.

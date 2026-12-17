# Bac général Terminale — Mathématiques (spécialité) (mars) — Asie sujet 2, jour 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/915b04d86bf8c7e7ed9661c38f54e0499abf4244#diff-79c185e38947ba760a338bf12326d5ce77fb01129bed6b97eb8605c1a8fccf50) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices indépendants, tous obligatoires. La calculatrice est autorisée en mode examen, ou sans mémoire. Le sujet porte sur la géométrie dans l’espace, l’étude d’une fonction logarithmique, une suite modélisant l’évolution d’un nombre de noyaux de polonium, puis un QCM de dénombrement et de probabilités.

## Exercice 1 (5 points)

### Q1

#### Solution

Le triangle $FIG$ est rectangle en $F$, car ses côtés issus de ce sommet sont portés par deux arêtes perpendiculaires du cube. On a $FI=\frac12$ et $FG=1$. Son aire vaut donc $\frac14$ en unité d’aire.

La droite $(BF)$ est perpendiculaire au plan de la face $EFGH$, qui contient $FIG$. La hauteur issue de $B$ vaut donc $BF=1$. Le volume du tétraèdre est donné par

$$
V_{FIGB}=\frac13\times\frac14\times 1
$$

$$
\boxed{V_{FIGB}=\frac{1}{12}\ \text{d’unité de volume}}
$$

### Q2

#### Solution

Le point $I$ est le milieu du segment reliant $E(0\,;0\,;1)$ à $F(1\,;0\,;1)$. En prenant la moyenne des coordonnées, on obtient

$$
\boxed{I\left(\frac12\,;0\,;1\right)}
$$

### Q3

#### Solution

On a $D(0\,;1\,;0)$ et $J(2\,;0\,;1)$. Le vecteur $\overrightarrow{DJ}$ a pour coordonnées $(2\,;-1\,;1)$.

Le vecteur $\overrightarrow{BI}$ a pour coordonnées $\left(-\frac12\,;0\,;1\right)$. Le vecteur $\overrightarrow{BG}$ a pour coordonnées $(0\,;1\,;1)$. Ces vecteurs sont non colinéaires, car le premier a une abscisse non nulle et le second est non nul d’abscisse nulle. Leurs produits scalaires avec $\overrightarrow{DJ}$ sont

$$
\overrightarrow{DJ}\cdot\overrightarrow{BI}=2\left(-\frac12\right)+1
$$

$$
\overrightarrow{DJ}\cdot\overrightarrow{BG}=-1+1
$$

Ils sont tous deux nuls. **Le vecteur $\overrightarrow{DJ}$ est donc normal au plan $(BIG)$.**

### Q4

#### Solution

Le plan $(BIG)$ a pour vecteur normal $\overrightarrow{DJ}$ de coordonnées $(2\,;-1\,;1)$. Une équation de ce plan s’écrit $2x-y+z+c=0$. Le point $B(1\,;0\,;0)$ appartient au plan, d’où $c=-2$. On obtient

$$
\boxed{2x-y+z-2=0}
$$

### Q5

#### Solution

La droite $d$ passe par $F(1\,;0\,;1)$ et est dirigée par $\overrightarrow{DJ}$. Pour $t\in\mathbb R$, une représentation paramétrique est

$$
\boxed{\begin{cases}
x=1+2t\\
y=-t\\
z=1+t
\end{cases}}
$$

### Q6

#### Solution

**(a)** Le point $L$ désigne ici l’intersection de $d$ et de $(BIG)$. En remplaçant les coordonnées dans l’équation du plan, on obtient

$$
2(1+2t)+t+(1+t)-2=0
$$

Cette équation se réduit à $1+6t=0$, d’où $t=-\frac16$. On en déduit

$$
\boxed{L\left(\frac23\,;\frac16\,;\frac56\right)}
$$

**(b)** Le vecteur $\overrightarrow{FL}$ est le produit de $\overrightarrow{DJ}$ par $-\frac16$. Dans le repère orthonormé,

$$
FL=\frac16\sqrt{2^2+(-1)^2+1^2}
$$

$$
\boxed{FL=\frac{\sqrt6}{6}\ \text{d’unité de longueur}}
$$

**(c)** En prenant $IGB$ pour base du tétraèdre, la hauteur issue de $F$ est $FL$. L’aire de $IGB$ est donc

$$
\mathcal A(IGB)=\frac{3V_{FIGB}}{FL}
$$

$$
\mathcal A(IGB)=\frac{3\times \frac{1}{12}}{\frac{\sqrt6}{6}}
$$

$$
\boxed{\mathcal A(IGB)=\frac{\sqrt6}{4}\ \text{d’unité d’aire}}
$$

## Exercice 2 (6 points) — Partie A — Étude d’une fonction auxiliaire

### Q1

#### Solution

En $-\infty$, les termes $e^{2x}$ et $e^x$ tendent tous deux vers zéro. Il vient

$$
\boxed{\lim_{x\to-\infty}g(x)=1}
$$

### Q2

#### Solution

On écrit

$$
g(x)=e^x(e^x-1)+1
$$

Quand $x$ tend vers $+\infty$, chacun des deux facteurs tend vers $+\infty$. On en déduit

$$
\boxed{\lim_{x\to+\infty}g(x)=+\infty}
$$

### Q3

#### Solution

Pour tout réel $x$, on dérive l’expression de $g$.

$$
g'(x)=2e^{2x}-e^x
$$

En factorisant par $e^x$, on trouve

$$
\boxed{g'(x)=e^x(2e^x-1)}
$$

### Q4

#### Solution

Puisque $e^x>0$, le signe de $g'(x)$ est celui de $2e^x-1$. Ce facteur s’annule en $-\ln 2$, est négatif avant cette valeur et positif après.

La fonction $g$ est strictement décroissante sur $]-\infty\,;-\ln 2]$, puis strictement croissante sur $[-\ln 2\,;+\infty[$.

En remplaçant $e^x$ par $\frac12$ dans $g$ au point critique, on obtient

$$
g(-\ln 2)=\frac14-\frac12+1
$$

$$
\begin{array}{c|ccccc}
x & -\infty & & -\ln 2 & & +\infty \\
\hline
\text{Signe de }g'(x) & & - & 0 & + & \\
\hline
\text{Variations de }g & 1 & \searrow & \frac34 & \nearrow & +\infty
\end{array}
$$

**Le minimum de $g$ vaut $\frac34$.**

### Q5

#### Solution

Le tableau de variations donne $g(x)\geq\frac34$ pour tout réel $x$. **La fonction $g$ est donc strictement positive sur $\mathbb R$.**

### Q6

#### Solution

Avec $X=e^x$, l’expression de $g(x)$ devient $X^2-X+1$. La forme canonique donne

$$
X^2-X+1=\left(X-\frac12\right)^2+\frac34
$$

Le carré est positif ou nul et $\frac34$ est strictement positif. **On retrouve $g(x)>0$ pour tout réel $x$.**

## Exercice 2 — Partie B

### Q1

#### Solution

D’après la partie A, l’argument $g(x)$ du logarithme est strictement positif pour tout réel $x$. **La fonction $f=\ln(g)$ est donc définie sur $\mathbb R$.**

### Q2

#### Solution

La fonction $g$ est dérivable et strictement positive sur $\mathbb R$. Le logarithme est dérivable sur $]0\,;+\infty[$, de dérivée $t\mapsto 1/t$. La dérivée d’une composée donne, pour tout réel $x$,

$$
\boxed{f'(x)=\frac{g'(x)}{g(x)}}
$$

### Q3

#### Solution

On a $g(0)=1$ et $g'(0)=1$. On en déduit $f(0)=0$ et $f'(0)=1$. La tangente au point d’abscisse zéro a pour équation $y=f(0)+f'(0)(x-0)$, soit

$$
\boxed{y=x}
$$

### Q4

#### Solution

La dérivée $f'$ a le signe de $g'$ puisque $g(x)>0$. Elle s’annule en $-\ln 2$ et est strictement positive pour $x>-\ln 2$.

**La fonction $f$ est strictement croissante sur $[-\ln 2\,;+\infty[$.**

### Q5

#### Solution

La fonction $f$ est continue et strictement croissante sur $[-\ln 2\,;+\infty[$. On a $f(-\ln 2)=\ln(\frac34)$, qui est inférieur à $2$. Puisque $g$ tend vers $+\infty$, on a

$$
\lim_{x\to+\infty} f(x)=+\infty
$$

Il existe donc $b>-\ln 2$ tel que $f(b)>2$. Le théorème des valeurs intermédiaires sur $[-\ln 2\,;b]$ donne l’existence d’une solution $\alpha$. La stricte croissance garantit son unicité sur $[-\ln 2\,;+\infty[$.

À la calculatrice, $f(1{,}12)\approx 1{,}992$ et $f(1{,}13)\approx 2{,}013$. Par stricte croissance, $\alpha$ est compris entre $1{,}12$ et $1{,}13$. Une valeur approchée à $10^{-2}$ près est

$$
\boxed{\alpha\approx 1{,}12}
$$

## Exercice 2 — Partie C

Les repères de cette partie correspondent aux trois conjectures de l’élève.

### Q1

#### Solution

**La conjecture 1 est vraie.** La partie B établit l’existence d’une solution de $f(x)=2$ sur $[-\ln 2\,;+\infty[$.

### Q2

#### Solution

**La conjecture 2 est fausse.** La fonction $f$ est strictement croissante sur $[-\ln 2\,;+\infty[$, avec $-\ln 2<-0{,}5$. Cet intervalle est maximal, car $f'$ est strictement négative à gauche de $-\ln 2$.

### Q3

#### Solution

**La conjecture 3 est fausse.** La tangente au point d’abscisse zéro a pour équation $y=x$, comme établi en partie B.

## Exercice 3 (4 points)

### Q1

#### Solution

**(a)** La masse initiale est de deux grammes. Comme un gramme contient $3\times10^{21}$ noyaux, on a

$$
\boxed{v_0=6\times10^{21}\ \text{noyaux}}
$$

**(b)** En un jour, $0{,}5\,\%$ des noyaux se désintègrent. Il reste $99{,}5\,\%$ des $v_n$ noyaux. L’ajout quotidien apporte un nombre de noyaux égal à

$$
0{,}005\times 3\times10^{21}=1{,}5\times10^{19}
$$

Pour tout entier naturel $n$, on obtient

$$
\boxed{v_{n+1}=0{,}995\,v_n+1{,}5\times10^{19}}
$$

### Q2

#### Solution

**(a)** Pour l’initialisation, la relation de récurrence donne

$$
v_1=5{,}985\times10^{21}
$$

On a bien $v_1\geq 0$ et $v_1\leq v_0$.

Pour l’hérédité, supposons que $0\leq v_{n+1}\leq v_n$ pour un entier naturel $n$. Comme $v_{n+1}\geq0$ et $0{,}995>0$, la relation de récurrence donne $v_{n+2}\geq1{,}5\times10^{19}$. On a donc $v_{n+2}\geq0$.

En multipliant $v_{n+1}\leq v_n$ par $0{,}995$ et en ajoutant $1{,}5\times10^{19}$, on obtient

$$
0{,}995\,v_{n+1}+1{,}5\times10^{19}\leq 0{,}995\,v_n+1{,}5\times10^{19}
$$

Il en résulte $v_{n+2}\leq v_{n+1}$. **Par récurrence, $0\leq v_{n+1}\leq v_n$ pour tout $n\in\mathbb N$.**

**(b)** La suite $(v_n)$ est décroissante et minorée par zéro. **Elle converge d’après le théorème de convergence des suites monotones.**

### Q3

#### Solution

**(a)** Comme $1{,}5\times10^{19}=0{,}005\times 3\times10^{21}$, la relation de récurrence donne

$$
u_{n+1}=0{,}995\bigl(v_n-3\times10^{21}\bigr)
$$

$$
u_{n+1}=0{,}995\,u_n
$$

**La suite $(u_n)$ est géométrique de raison $0{,}995$.**

**(b)** Le terme initial vaut $u_0=v_0-3\times10^{21}$, soit $3\times10^{21}$. La formule d’une suite géométrique donne $u_n=3\times10^{21}(0{,}995)^n$. En ajoutant $3\times10^{21}$, on obtient, pour tout entier naturel $n$,

$$
\boxed{v_n=3\times10^{21}\bigl((0{,}995)^n+1\bigr)}
$$

**(c)** La raison $0{,}995$ est strictement comprise entre zéro et un. Ainsi $(0{,}995)^n$ tend vers zéro et

$$
\boxed{\lim_{n\to+\infty}v_n=3\times10^{21}}
$$

**Dans le modèle, le nombre de noyaux relevé chaque jour après l’ajout se rapproche de $3\times10^{21}$.**

### Q4

#### Solution

D’après l’expression de $v_n$, l’inégalité $v_n<4{,}5\times10^{21}$ revient à

$$
(0{,}995)^n<\frac12
$$

Par stricte croissance du logarithme, cela équivaut à $n\ln(0{,}995)<\ln(\frac12)$. On divise par $\ln(0{,}995)$, qui est négatif, et l’on obtient

$$
n>\frac{\ln(\frac12)}{\ln(0{,}995)}
$$

Ce quotient vaut environ $138{,}28$. **Le seuil est franchi pour la première fois au bout de 139 jours.**

### Q5

#### Solution

**(a)** On peut compléter la ligne 5 en utilisant la récurrence.

```python
V = 0.995 * V + 1.5 * 10**19
```

On peut aussi calculer directement le terme $v_{k+1}$ au tour d’indice $k$.

```python
V = 3 * 10**21 * (0.995 ** (k + 1) + 1)
```

**(b)** La fonction renvoie les termes de $v_0$ à $v_n$. Avec sept jours par semaine, $52\times 7=364$. **La commande à utiliser est `noyaux(364)`.**

## Exercice 4 (5 points)

### Q1

#### Solution

En numérotant les termes à partir de zéro, le rang du dernier terme est

$$
\frac{2023-7}{3}=672
$$

Le premier terme est de rang zéro. La liste a donc **673 termes, réponse B**.

### Q2

#### Solution

Le premier terme est impair et l’ajout de $3$ change la parité. Les $672$ premiers termes se regroupent en $336$ paires comprenant chacune un nombre pair. Le dernier terme, $2023$, est impair. Par équiprobabilité, le résultat est **$\frac{336}{673}$, réponse C**.

### Q3

#### Solution

L’événement demandé est $A\cap B$. L’énoncé donne sa probabilité. La bonne réponse est **B, $\frac{34}{673}$**.

### Q4

#### Solution

Les termes dont le chiffre des unités est 6 vont de 16 à 1996 par pas de 30. En effet, l’écart entre deux tels termes est un multiple de 3 et de 10, et le plus petit de ces multiples communs strictement positifs est 30. Leur nombre est

$$
\frac{1996-16}{30}+1=67
$$

Donc $P(B)=\frac{67}{673}$. Par la formule des probabilités conditionnelles,

$$
P_B(A)=\frac{P(A\cap B)}{P(B)}
$$

$$
\boxed{P_B(A)=\frac{34}{67}}
$$

**Réponse D.**

### Q5

#### Solution

Les multiples de 4 dans la liste vont de 16 à 2020 par pas de 12. Le plus petit écart positif qui soit un multiple à la fois de 3 et de 4 est en effet 12. Le nombre de multiples de 4 est

$$
\frac{2020-16}{12}+1=168
$$

Il y a donc $505$ termes favorables à $\overline A$. Les dix tirages avec remise sont indépendants. La probabilité cherchée est

$$
\boxed{\left(\frac{505}{673}\right)^{10}}
$$

**Réponse A.**

## Bilan

- **Exercice 1.** Le volume du tétraèdre vaut $\frac{1}{12}$ et la distance $FL$ vaut $\frac{\sqrt6}{6}$. L’aire de $IGB$ vaut $\frac{\sqrt6}{4}$.
- **Exercice 2.** La solution recherchée vaut environ $1{,}12$. Le plus grand intervalle de croissance est $[-\ln 2\,;+\infty[$ et la tangente en zéro a pour équation $y=x$.
- **Exercice 3.** Le nombre de noyaux tend vers $3\times10^{21}$. Il passe sous le seuil demandé au bout de $139$ jours.
- **Exercice 4.** Les réponses sont **B, C, B, D, A**.

# Bac général Terminale — Mathématiques (spécialité) (mars) — Polynésie sujet 2, jour 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5fc1a9198cdc9e1c8d8326fc3398a6aace573e00#diff-83f6831f199a7c1780440efc2a2b98530d1d1af1ce0787a91295bc0196f4b5fd) |

## Présentation du sujet

L’épreuve dure quatre heures. Elle comprend quatre exercices de cinq points sur les probabilités et les suites, la géométrie dans l’espace, l’étude de fonctions, puis les suites, le logarithme et l’algorithmique sous forme de vrai ou faux. La calculatrice en mode examen actif ou sans mémoire de type collège est autorisée. Toute réponse doit être justifiée, sauf mention contraire.

## Exercice 1 — Partie A

### Q1

#### Solution

Après une réussite, la probabilité d’un échec vaut $1-0{,}90$. Après un échec, la probabilité d’une réussite vaut $1-0{,}70$. L’arbre complété est le suivant.

```text
Départ
├─ p_n → R_n
│  ├─ 0,90 → R_{n+1}
│  └─ 0,10 → contraire de R_{n+1}
└─ 1 − p_n → contraire de R_n
   ├─ 0,30 → R_{n+1}
   └─ 0,70 → contraire de R_{n+1}
```

### Q2

#### Solution

Les événements $R_n$ et $\overline{R_n}$ forment une partition. La formule des probabilités totales donne

$$
p_{n+1}=0{,}9p_n+0{,}3(1-p_n).
$$

En développant, on obtient, pour tout entier naturel $n$,

$$
\boxed{p_{n+1}=0{,}6p_n+0{,}3}.
$$

### Q3

#### Solution

**a.** D’après la relation précédente et la définition de $u_n$,

$$
u_{n+1}=0{,}6p_n+0{,}3-0{,}75.
$$

$$
u_{n+1}=0{,}6(p_n-0{,}75).
$$

Ainsi $u_{n+1}=0{,}6u_n$. **La suite $(u_n)$ est géométrique de raison $0{,}6$.** Son premier terme s’obtient en retranchant $0{,}75$ à $p_0$.

$$
\boxed{u_0=-0{,}15}.
$$

**b.** Pour tout entier naturel $n$, l’expression du terme général d’une suite géométrique donne

$$
u_n=-0{,}15\times (0{,}6)^n.
$$

Puisque $p_n=u_n+0{,}75$, on en déduit

$$
\boxed{p_n=0{,}75-0{,}15\times (0{,}6)^n}.
$$

**c.** La raison $0{,}6$ appartient à $]0,1[$, donc $(0{,}6)^n$ tend vers $0$. La suite $(p_n)$ converge et

$$
\boxed{\ell=0{,}75}.
$$

**d.** Lorsque le nombre de séances augmente, **la probabilité que l’athlète franchisse la haie lors de la séance considérée se rapproche de $75\,\%$**.

## Exercice 1 — Partie B

### Q1

#### Solution

Les dix franchissements sont modélisés par dix épreuves de Bernoulli indépendantes de même probabilité de succès $0{,}75$. Comme $X$ compte les succès, **$X$ suit la loi binomiale $\mathcal B(10,0{,}75)$**.

### Q2

#### Solution

Franchir les dix haies exige dix succès indépendants. La probabilité cherchée est

$$
\boxed{(0{,}75)^{10}\approx 0{,}056}.
$$

### Q3

#### Solution

L’événement $\{X\geq 9\}$ est la réunion disjointe des cas $X=9$ et $X=10$. Il y a $\binom{10}{9}$ façons de placer les neuf succès. La probabilité demandée vaut donc, au millième,

$$
\boxed{\binom{10}{9}(0{,}75)^9(0{,}25)+(0{,}75)^{10}\approx 0{,}244}.
$$

## Exercice 2 — Géométrie dans l’espace

### Q1

#### Solution

Les vecteurs $\vec n_1=(5,2,4)$ et $\vec n_2=(10,14,3)$ sont normaux au premier et au second plan respectivement.

S’ils étaient colinéaires, les premières coordonnées imposeraient un facteur égal à $2$. Le double de la deuxième coordonnée du premier vecteur vaut $4$, alors que celle du second vaut $14$. **Les plans ne sont donc pas parallèles.**

### Q2

#### Solution

Un point de $\mathcal D$ a pour coordonnées $(1+2t,-t,3-2t)$ pour un réel $t$. Pour tout $t$, ces coordonnées vérifient

$$
5(1+2t)+2(-t)+4(3-2t)=17.
$$

$$
10(1+2t)+14(-t)+3(3-2t)=19.
$$

La droite $\mathcal D$ est donc incluse dans les deux plans. Puisque deux plans non parallèles se coupent suivant une droite, **$\mathcal D$ est la droite d’intersection de $\mathcal P_1$ et $\mathcal P_2$**.

### Q3

#### Solution

**a.** En remplaçant $(x,y,z)$ par les coordonnées de $A$ dans le premier membre de l’équation de $\mathcal P_1$, on obtient

$$
5\times 1+2\times(-1)+4\times(-1)=-1.
$$

Cette valeur diffère de $17$, donc **$A\notin\mathcal P_1$**.

**b.** Tout point de $\mathcal D$ appartient à $\mathcal P_1$ d’après la question 2. On en déduit **$A\notin\mathcal D$**.

### Q4

#### Solution

**a.** On soustrait les coordonnées de $A$ à celles de $M$.

$$
\overrightarrow{AM}=(2t,1-t,4-2t).
$$

Le repère étant orthonormé, le carré de la distance s’écrit

$$
f(t)=(2t)^2+(1-t)^2+(4-2t)^2.
$$

En développant, on trouve

$$
\boxed{f(t)=9t^2-18t+17}.
$$

**b.** La forme canonique est

$$
f(t)=9(t-1)^2+8.
$$

Le carré s’annule uniquement pour $t=1$, où $f$ atteint donc son minimum. La racine carrée étant strictement croissante sur $[0,+\infty[$, la distance $AM$ est minimale pour cette même valeur de $t$, **au point $M(3,-1,1)$**.

### Q5

#### Solution

La droite $\mathcal D$ a pour vecteur directeur $\vec d=(2,-1,-2)$. On a $\overrightarrow{AH}=(2,0,2)$, d’où

$$
\vec d\cdot\overrightarrow{AH}=2\times 2+(-1)\times 0+(-2)\times 2.
$$

$$
\vec d\cdot\overrightarrow{AH}=0.
$$

Les deux droites ont des vecteurs directeurs orthogonaux et se coupent en $H$, obtenu pour $t=1$. **La droite $(AH)$ est perpendiculaire à $\mathcal D$.**

## Exercice 3 — Partie A

### Q1

#### Solution

Juste à droite de l’abscisse 4, seule $C_1$ est sous l’axe des abscisses. Elle y descend. Si elle représentait $f$ ou $f'$, sa dérivée devrait donc être représentée par un autre tracé situé sous l’axe dans cette zone.

C’est donc la courbe de $f''$. Sa négativité dans cette zone impose une décroissance à $f'$. Parmi les deux autres courbes, $C_3$ descend à cet endroit, tandis que $C_2$ monte.

**$C_2$ représente $f$. $C_3$ représente $f'$. $C_1$ représente $f''$.**

### Q2

#### Solution

Le coefficient directeur de la tangente à $C_2$ en $4$ est $f'(4)$. On lit l’ordonnée de $C_3$ à l’abscisse $4$.

$$
\boxed{f'(4)\approx 3}.
$$

### Q3

#### Solution

Sur le graphique, $C_1$ est successivement convexe, concave, convexe puis concave. Les changements de convexité se lisent **aux abscisses $3{,}2$, $4$ et $4{,}8$ environ**.

## Exercice 3 — Partie B

### Q1

#### Solution

En $+\infty$, $\mathrm e^{-kx}$ tend vers $0$, car le paramètre est strictement positif. Le dénominateur de $g$ tend alors vers $1$, d’où

$$
\boxed{\lim_{x\to+\infty}g(x)=4}.
$$

Quand $x$ tend vers $-\infty$, $\mathrm e^{-kx}$ tend vers $+\infty$. Le dénominateur tend ainsi vers $+\infty$, d’où

$$
\boxed{\lim_{x\to-\infty}g(x)=0}.
$$

### Q2

#### Solution

La dérivée de $x\mapsto \mathrm e^{-kx}$ est $x\mapsto -k\mathrm e^{-kx}$. Le dénominateur de $g$ est strictement positif. En dérivant l’inverse, on obtient

$$
g'(x)=\frac{4k\mathrm e^{-kx}}{(1+\mathrm e^{-kx})^2}.
$$

Comme $\mathrm e^0=1$, on trouve $g'(0)=\frac{4k}{(1+1)^2}$, d’où

$$
\boxed{g'(0)=k}.
$$

### Q3

#### Solution

Le calcul formel fourni dans l’énoncé donne

$$
g''(x)=-\frac{4k^2\mathrm e^{kx}(\mathrm e^{kx}-1)}{(\mathrm e^{kx}+1)^3}.
$$

Le signe de $g''(x)$ est celui de $1-\mathrm e^{kx}$. Comme $k>0$, l’exponentielle $\mathrm e^{kx}$ est croissante et vaut $1$ en zéro.

Ainsi $g''$ est strictement positive sur $]-\infty,0[$ et strictement négative sur $]0,+\infty[$.

La courbe passe donc de la convexité à la concavité en $0$. Puisque $g(0)=2$, **le point $(0,2)$ est un point d’inflexion**.

## Exercice 4 — Suites, fonction logarithme, algorithmique

### Q1

#### Solution

Pour tout entier naturel $n$, on a

$$
|u_n|=\frac{1}{n+1}.
$$

Cette quantité est au plus $1$. La suite est minorée par $-1$ et majorée par $1$. **L’affirmation est vraie.**

### Q2

#### Solution

La suite $v_n=(-1)^n$ est bornée par $-1$ et $1$. Elle prend chacune de ces deux valeurs à des rangs arbitrairement grands. Un intervalle de longueur $1$ centré sur une éventuelle limite ne pourrait contenir les deux valeurs et donc tous les termes à partir d’un certain rang. La suite diverge. **L’affirmation est fausse.**

### Q3

#### Solution

La suite définie par $w_n=1-\frac{1}{n+1}$ est strictement croissante, puisque le terme soustrait décroît strictement. Ce terme tend vers $0$, donc la suite tend vers $1$. **L’affirmation est fausse.**

### Q4

#### Solution

Pour tout réel $x$, posons $h(x)=(x+1)^2+1$. C’est la quantité strictement positive sous le logarithme. La dérivée de $f$ est

$$
f'(x)=\frac{2(x+1)}{h(x)}.
$$

En dérivant le quotient, on obtient

$$
f''(x)=\frac{2h(x)-4(x+1)^2}{h(x)^2}.
$$

$$
f''(x)=\frac{2\bigl(1-(x+1)^2\bigr)}{h(x)^2}.
$$

Pour $-3<x<-2$, on a $(x+1)^2>1$, donc $f''$ est strictement négative sur $]-3,-2[$. La fonction est strictement concave sur ce sous-intervalle de $[-3,1]$. **L’affirmation est fausse.**

### Q5

#### Solution

Initialisée à $2$, la variable `M` passe à $3$ pour `i = 1`, puis à $7$ pour `i = 2`. Tous les éléments lus ensuite sont inférieurs à $7$, donc `M` vaut encore $7$ à la fin. **L’affirmation est vraie.**

## Bilan

Le premier exercice combine deux modèles probabilistes, la réussite au fil des séances et le comptage des succès indépendants. Dans le deuxième, le minimum de distance donne le projeté orthogonal de $A$ sur $\mathcal D$. Le signe d’une dérivée seconde relie l’étude du point d’inflexion de $g$ au test de convexité de la dernière partie.

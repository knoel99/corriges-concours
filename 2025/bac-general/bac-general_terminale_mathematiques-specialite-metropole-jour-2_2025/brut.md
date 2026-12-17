# Bac général Terminale — Mathématiques (spécialité) — Métropole jour 2 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2923a54b3de658d85a60ea934d9525a5d0092421#diff-f1f43775df291951680d67d9b1910b6cebdd25807bf8187c6ba9854e6f035d37) |

## Présentation du sujet

L’épreuve du 18 juin 2025 dure quatre heures. La calculatrice est autorisée dans les conditions de l’énoncé. Les quatre exercices sont obligatoires.

- **Exercice 1 (5 points)** — Probabilités conditionnelles, loi binomiale, espérance, variance et inégalité de Bienaymé-Tchebychev.
- **Exercice 2 (5 points)** — Droites et plan dans l’espace, projection orthogonale et recherche d’un triangle rectangle.
- **Exercice 3 (4 points)** — Quatre affirmations à justifier sur les suites, la convexité et le logarithme.
- **Exercice 4 (6 points)** — Lecture graphique, équation différentielle, étude de la vitesse et calcul de la distance de freinage.

## Exercice 1 — Partie A

### Q1

#### Solution

On note $\overline A$ et $\overline B$ les événements contraires de $A$ et $B$. Les poids manquants s’obtiennent par complément à $1$.

```text
Départ
├─ (0,6) ─ A
│          ├─ (0,3) ─ B
│          └─ (0,7) ─ non B
└─ (0,4) ─ non A
           ├─ (0,4) ─ B
           └─ (0,6) ─ non B
```

### Q2

#### Solution

En suivant le chemin qui passe par $A$ puis par $B$, on obtient

$$
P(A\cap B)=P(A)P(B\mid A)
$$

$$
P(A\cap B)=0{,}6\times 0{,}3
$$

**La probabilité que la personne chute pendant chacune des deux séances est de $0{,}18$.**

### Q3

#### Solution

La formule des probabilités totales appliquée aux événements $A$ et $\overline A$ donne

$$
P(B)=P(A\cap B)+P(\overline A\cap B)
$$

$$
P(B)=0{,}18+0{,}4\times 0{,}4
$$

$$
\boxed{P(B)=0{,}34}
$$

### Q4

#### Solution

La probabilité demandée est $P(\overline A\mid\overline B)$. La probabilité de $\overline B$ vaut $0{,}66$ par complément à $1$.

$$
P(\overline A\mid\overline B)=\frac{P(\overline A\cap\overline B)}{P(\overline B)}
$$

$$
P(\overline A\mid\overline B)=\frac{0{,}4\times 0{,}6}{0{,}66}
$$

$$
\boxed{P(\overline A\mid\overline B)\approx 0{,}364}
$$

### Q5a

#### Solution

Chaque tirage est une épreuve de Bernoulli dont le succès est « ne chuter à aucune des deux séances », de probabilité $0{,}24$. Les $100$ tirages avec remise sont indépendants et $X$ compte leurs succès. Par conséquent,

$$
\boxed{X\sim\mathcal B(100\,;\,0{,}24)}
$$

### Q5b

#### Solution

L’événement contraire de « au moins $20$ succès » est « au plus $19$ succès ».

$$
P(X\geq 20)=1-P(X\leq 19)
$$

$$
P(X\geq 20)=1-\sum_{j=0}^{19}\binom{100}{j}(0{,}24)^j(0{,}76)^{100-j}
$$

La calculatrice donne, au millième,

$$
\boxed{P(X\geq 20)\approx 0{,}855}
$$

### Q5c

#### Solution

Pour cette loi binomiale, l’espérance est le produit du nombre d’essais par la probabilité de succès.

$$
E(X)=100\times 0{,}24
$$

**Sur des échantillons répétés de $100$ personnes, $24$ en moyenne ne chutent à aucune des deux séances.**

## Exercice 1 — Partie B

### Q1

#### Solution

Par linéarité de l’espérance,

$$
E(T)=E(T_1)+E(T_2)
$$

Les durées moyennes de $40$ et de $60$ minutes s’additionnent. **Le temps total d’attente moyen d’une personne sur le week-end est de $100$ minutes.**

### Q2

#### Solution

Comme $T_1$ et $T_2$ sont indépendantes, leurs variances s’additionnent. La variance de chaque variable est le carré de son écart-type.

$$
V(T)=V(T_1)+V(T_2)
$$

$$
V(T)=10^2+16^2
$$

$$
\boxed{V(T)=356\ \mathrm{min}^2}
$$

### Q3

#### Solution

Le temps $T$ est strictement compris entre $60$ et $140$ minutes exactement quand $|T-100|<40$. L’inégalité de Bienaymé-Tchebychev donne

$$
P(|T-100|\geq 40)\leq \frac{356}{40^2}
$$

En passant à l’événement contraire,

$$
P(T\in]60\,;\,140[)\geq 1-\frac{356}{40^2}
$$

La borne inférieure vaut $0{,}7775$. **La probabilité demandée est donc strictement supérieure à $0{,}77$.**

## Exercice 2 — Partie A

### Q1

#### Solution

Pour $t=-1$, la représentation de $d$ donne le point de coordonnées $\left(\frac32-2\,;\,2-1\,;\,3+1\right)$, soit $S$.

Pour $s=-\frac12$, la représentation de $d'$ donne le point de coordonnées $\left(-\frac12\,;\,\frac32-\frac12\,;\,3+1\right)$, soit encore $S$.

Les vecteurs directeurs de $d$ et $d'$ ont tous deux pour deuxième coordonnée $1$ et ont des premières coordonnées différentes, respectivement $2$ et $1$. Ils ne sont donc pas colinéaires. **Les droites sont sécantes en $S\left(-\frac12\,;\,1\,;\,4\right)$.**

### Q2a

#### Solution

$$
\overrightarrow{AB}=\begin{pmatrix}2\\-3\\1\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}2\\-1\\0\end{pmatrix}
$$

Ces vecteurs sont non colinéaires puisque $\overrightarrow{AC}$ est non nul et que leurs dernières coordonnées sont $1$ et $0$. Les produits scalaires avec $\vec n$ valent respectivement $2-6+4$ et $2-2$, donc sont nuls. **Le vecteur non nul $\vec n$ est normal au plan $(ABC)$.**

### Q2b

#### Solution

Comme $\vec n$ est normal au plan, celui-ci a une équation de la forme $x+2y+4z+c=0$. Le point $A$ appartient au plan, ce qui donne $-1+2\times 2+4+c=0$, d’où $c=-7$. Une équation cartésienne du plan $(ABC)$ est

$$
\boxed{x+2y+4z-7=0}
$$

### Q2c

#### Solution

En substituant les coordonnées de $S$ dans le membre de gauche de l’équation du plan, on obtient

$$
-\frac12+2+16-7=\frac{21}{2}
$$

Cette valeur est non nulle. **Le point $S$ est extérieur au plan $(ABC)$, donc $A$, $B$, $C$ et $S$ ne sont pas coplanaires.**

### Q3a

#### Solution

Le point $H$ appartient au plan $(ABC)$ car $-1+2\times 0+4\times 2-7=0$. De plus,

$$
\overrightarrow{HS}=\begin{pmatrix}\frac12\\1\\2\end{pmatrix}
$$

Ce vecteur vaut $\frac12\vec n$. La droite $(SH)$ est donc perpendiculaire au plan en $H$. **Le point $H$ est le projeté orthogonal de $S$ sur $(ABC)$.**

### Q3b

#### Solution

La longueur $SH$ est la norme de $\overrightarrow{HS}$.

$$
SH=\sqrt{\left(\frac12\right)^2+1^2+2^2}
$$

$$
SH=\frac{\sqrt{21}}{2}
$$

Pour un point $M$ du plan distinct de $H$, le triangle $SHM$ est rectangle en $H$. Le théorème de Pythagore donne

$$
SM^2=SH^2+HM^2
$$

Ainsi $SM\geq SH$, avec égalité pour $M=H$. **Il n’existe aucun point $M$ du plan à une distance de $S$ strictement inférieure à $\frac{\sqrt{21}}{2}$.**

## Exercice 2 — Partie B

### Q1

#### Solution

$$
\overrightarrow{CS}=\begin{pmatrix}-\frac32\\0\\3\end{pmatrix}
$$

La relation $\overrightarrow{CM}=k\overrightarrow{CS}$ donne $\overrightarrow{OM}=\overrightarrow{OC}+k\overrightarrow{CS}$. On en déduit

$$
\boxed{M\left(1-\frac32k\,;\,1\,;\,1+3k\right)}
$$

### Q2

#### Solution

$$
\overrightarrow{MA}=\begin{pmatrix}-2+\frac32k\\1\\-3k\end{pmatrix}
$$

$$
\overrightarrow{MB}=\begin{pmatrix}\frac32k\\-2\\1-3k\end{pmatrix}
$$

Ces deux vecteurs sont non nuls. Le triangle $MAB$ est rectangle en $M$ si et seulement si leur produit scalaire est nul.

$$
\overrightarrow{MA}\cdot\overrightarrow{MB}=\left(-2+\frac32k\right)\frac32k-2-3k(1-3k)
$$

Il faut donc résoudre

$$
\frac{45}{4}k^2-6k-2=0
$$

Le discriminant vaut $126$. Les racines sont

$$
k_\pm=\frac{4\pm 2\sqrt{14}}{15}
$$

Comme $3<\sqrt{14}<4$, la racine $k_-$ est négative et $k_+$ est dans $[0\,;\,1]$. **Il existe un unique point du segment qui convient**, obtenu pour

$$
\boxed{k=\frac{4+2\sqrt{14}}{15}}
$$

## Exercice 3

### Q1

#### Solution

**Affirmation 1 fausse.** On divise le numérateur et le dénominateur de $\frac{1+5^n}{2+3^n}$ par $3^n$.

$$
u_n=\frac{\frac{1}{3^n}+\left(\frac53\right)^n}{\frac{2}{3^n}+1}
$$

Comme $\frac53>1$, la suite $\left(\frac53\right)^n$ tend vers $+\infty$. Le dénominateur tend vers $1$, donc

$$
\boxed{\lim_{n\to+\infty}u_n=+\infty}
$$

### Q2

#### Solution

**Affirmation 2 vraie.** On montre par récurrence que $w_n\geq n$. L’initialisation est vérifiée puisque $w_0=0$.

Soit $n$ un entier naturel. Si $w_n\geq n$, alors

$$
w_{n+1}\geq 3n-2n+3
$$

Le membre de droite vaut $n+3$, donc $w_{n+1}\geq n+1$. La propriété est vraie pour tout entier naturel $n$.

### Q3

#### Solution

**Affirmation 3 fausse.** Si $f$ était convexe, sa courbe serait située au-dessus de chacune de ses tangentes. Sur la figure 1, à l’abscisse $1$, la courbe est sur l’axe des abscisses et la tangente $T$ au point d’abscisse $8$ passe au-dessus de la courbe. La condition de convexité est donc contredite.

### Q4

#### Solution

**Affirmation 4 vraie.** Pour $x>0$, posons $h(x)=\ln(x)-x+1$. La fonction $h$ est dérivable et

$$
h'(x)=\frac{1-x}{x}
$$

Ainsi $h$ croît sur $]0\,;\,1]$ et décroît sur $[1\,;\,+\infty[$. Son maximum est $h(1)=0$. Par conséquent, pour tout $x>0$,

$$
\boxed{\ln(x)-x+1\leq 0}
$$

## Exercice 4 — Partie A

### Q1

#### Solution

La droite d’ordonnée $15$ coupe la courbe $C_d$ pour une abscisse d’environ $2$. **Le chariot parcourt $15$ m en environ $2$ s.**

### Q2

#### Solution

L’ordonnée de l’asymptote horizontale $\Delta$ donne la distance limite. **La zone de freinage doit mesurer environ $22{,}8$ m au minimum, soit environ $23$ m au mètre près.**

### Q3

#### Solution

Le coefficient directeur de la tangente $T$ à $C_d$ au point d’abscisse $4{,}7$ se lit sur le quadrillage.

$$
\boxed{d'(4{,}7)\approx 1\ \mathrm{m\,s^{-1}}}
$$

Le chariot roule à environ $1\ \mathrm{m\,s^{-1}}$ à l’instant $4{,}7$ s.

## Exercice 4 — Partie B

### Q1a

#### Solution

L’équation $(E')$ s’écrit $y'=-0{,}6y$. Ses solutions sont les fonctions suivantes, où $C$ parcourt $\mathbb R$.

$$
\boxed{y(t)=Ce^{-0{,}6t}}
$$

### Q1b

#### Solution

La règle de dérivation d’un produit donne

$$
g'(t)=e^{-0{,}6t}-0{,}6te^{-0{,}6t}
$$

En ajoutant $0{,}6g(t)$, on obtient

$$
g'(t)+0{,}6g(t)=e^{-0{,}6t}
$$

**La fonction $g$ est donc solution de $(E)$.**

### Q1c

#### Solution

Si $y$ est solution de $(E)$, la différence $y-g$ est solution de $(E')$ par soustraction des deux équations satisfaites par $y$ et $g$. Réciproquement, ajouter à $g$ une solution de $(E')$ donne une solution de $(E)$. Les solutions de $(E)$ sont donc les fonctions ci-dessous, où $C$ parcourt $\mathbb R$.

$$
\boxed{y(t)=(C+t)e^{-0{,}6t}}
$$

### Q1d

#### Solution

La famille précédente donne $v(0)=C$. La condition initiale fixe donc $C=12$. Pour tout $t\geq 0$,

$$
\boxed{v(t)=(12+t)e^{-0{,}6t}}
$$

### Q2a

#### Solution

Pour tout $t\geq 0$, la dérivation du produit donne

$$
v'(t)=e^{-0{,}6t}-0{,}6(12+t)e^{-0{,}6t}
$$

En factorisant par l’exponentielle,

$$
\boxed{v'(t)=(-6{,}2-0{,}6t)e^{-0{,}6t}}
$$

### Q2b

#### Solution

Quand $t$ tend vers $+\infty$, $e^{-0{,}6t}$ tend vers $0$. Par croissance comparée, $\frac{u}{e^u}$ tend vers $0$ quand $u$ tend vers $+\infty$. En prenant $u=0{,}6t$ dans l’expression donnée, les deux termes de la somme tendent donc vers $0$.

$$
\boxed{\lim_{t\to+\infty}v(t)=0}
$$

### Q2c

#### Solution

Pour $t\geq 0$, l’exponentielle est strictement positive et $-6{,}2-0{,}6t$ est strictement négatif. Ainsi $v'(t)<0$ et **$v$ est strictement décroissante sur $[0\,;\,+\infty[$**.

$$
\begin{array}{c|ccc}
t & 0 & & +\infty \\ \hline
v'(t) & & - & \\ \hline
v(t) & 12 & \searrow & 0
\end{array}
$$

### Q2d

#### Solution

À la calculatrice, $v(4{,}69)\approx 1{,}00081$ et $v(4{,}70)\approx 0{,}99542$. La fonction $v$ est continue, donc le théorème des valeurs intermédiaires donne une solution $\alpha$ entre $4{,}69$ et $4{,}70$. Sa stricte décroissance sur $[0\,;\,+\infty[$ garantit l’unicité de la solution.

$$
\boxed{\alpha\approx 4{,}7\ \mathrm{s}}
$$

### Q3

#### Solution

Comme $v$ est strictement décroissante et que $v(\alpha)=1$, la vitesse est supérieure à $1\ \mathrm{m\,s^{-1}}$ avant $\alpha$ et inférieure ou égale à ce seuil à partir de $\alpha$. **Le dispositif entre en action environ $4{,}7$ s après l’entrée en zone de freinage.**

## Exercice 4 — Partie C

### Q1

#### Solution

On intègre par parties en dérivant $x\mapsto 12+x$ et en utilisant la primitive $x\mapsto-\frac53e^{-0{,}6x}$ de l’exponentielle.

$$
d(t)=\left[-\frac53(12+x)e^{-0{,}6x}\right]_0^t+\frac53\int_0^t e^{-0{,}6x}\,\mathrm dx
$$

$$
d(t)=\left[-\frac53(12+x)e^{-0{,}6x}-\frac{25}{9}e^{-0{,}6x}\right]_0^t
$$

En évaluant le crochet aux bornes, on obtient

$$
\boxed{d(t)=e^{-0{,}6t}\left(-\frac53t-\frac{205}{9}\right)+\frac{205}{9}}
$$

### Q2

#### Solution

La distance cherchée est $d(\alpha)$. En affinant la résolution de $v(t)=1$ à la calculatrice, on trouve $\alpha\approx 4{,}69149927\ \mathrm{s}$.

$$
d(\alpha)=\frac{205}{9}-\left(\frac53\alpha+\frac{205}{9}\right)e^{-0{,}6\alpha}
$$

$$
d(\alpha)\approx 20{,}9446924\ \mathrm{m}
$$

**Le chariot a parcouru $20{,}94$ m au centième près lorsque le dispositif se déclenche.**

## Bilan

L’arbre permet de passer des probabilités conditionnelles aux probabilités de chemins. L’indépendance intervient dans le modèle binomial et dans le calcul de la variance du temps total. En géométrie, le produit scalaire établit les orthogonalités et la projection fournit la distance minimale au plan. Dans le modèle du chariot, la décroissance de la vitesse fixe l’instant de déclenchement et l’intégrale de la vitesse donne la distance à cet instant.

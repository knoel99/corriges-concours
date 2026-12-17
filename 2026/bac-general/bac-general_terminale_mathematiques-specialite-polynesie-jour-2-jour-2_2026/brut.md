# Bac général Terminale — Mathématiques (spécialité) — Polynésie, jour 2, session 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a418113d0a3b73d82ad29418bbaca3dfd6d3790#diff-dbe03e3cbf4d4aae1eea87688af80da07f2d394f519a66157676e133db50d3f7) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices de cinq points. La calculatrice avec mode examen actif ou de type collège sans mémoire est autorisée. Le premier exercice traite des probabilités conditionnelles, de la loi binomiale et de l’inégalité de Bienaymé-Tchebychev. Le deuxième étudie une fonction logarithmique et une suite définie par récurrence. Le troisième porte sur la géométrie dans l’espace. Le dernier propose cinq affirmations à justifier en analyse et en dénombrement.

## Exercice 1 — Partie A

### Q1

#### Solution

On reprend les événements $F$ et $I$ de l’énoncé. Les probabilités des branches menant à $\overline I$ s’obtiennent par complément à 1. On obtient l’**arbre pondéré** suivant.

```text
Élève interrogé
├── F (0,40)
│   ├── I (0,3375)
│   └── I contraire (0,6625)
└── F contraire (0,60)
    ├── I (0,5425)
    └── I contraire (0,4575)
```

### Q2

#### Solution

Le produit des probabilités du chemin passant par $F$ puis $I$ donne

$$
P(F\cap I)=P(F)P_F(I).
$$

$$
P(F\cap I)=0{,}40\times 0{,}3375.
$$

$$
\boxed{P(F\cap I)=0{,}135}
$$

### Q3

#### Solution

Les événements $F$ et $\overline F$ forment une partition. D’après la formule des probabilités totales,

$$
P(I)=P(F)P_F(I)+P(\overline F)P_{\overline F}(I).
$$

$$
P(I)=0{,}135+0{,}60\times 0{,}5425.
$$

$$
\boxed{P(I)=0{,}4605}
$$

### Q4

#### Solution

On cherche la probabilité conditionnelle $P_I(F)$. Comme $P(I)>0$, on a

$$
P_I(F)=\frac{P(F\cap I)}{P(I)}.
$$

$$
P_I(F)=\frac{0{,}135}{0{,}4605}.
$$

$$
\boxed{P_I(F)\approx 0{,}293}
$$

## Exercice 1 — Partie B

### Q1.a

#### Solution

Chaque interrogation est une épreuve de Bernoulli dont le succès est « la lycéenne souhaite devenir ingénieure », de probabilité $0{,}15$. Les $n$ épreuves sont identiques et indépendantes selon le modèle de tirages avec remise. Comme $X$ compte les succès, **$X$ suit la loi binomiale $\mathcal B(n\,;0{,}15)$.**

### Q1.b

#### Solution

L’espérance d’une variable de loi $\mathcal B(n\,;p)$ vaut $np$. Ici,

$$
\boxed{\mathbb E(X)=0{,}15n}
$$

### Q2

#### Solution

L’événement contraire est « aucune lycéenne interrogée ne souhaite devenir ingénieure », de probabilité $0{,}85^n$. Il faut donc résoudre

$$
1-0{,}85^n\ge 0{,}99.
$$

Cela revient à

$$
0{,}85^n\le 0{,}01.
$$

Le logarithme étant croissant, on obtient $n\ln(0{,}85)\le\ln(0{,}01)$. Comme $\ln(0{,}85)<0$, cette dernière inégalité équivaut à

$$
n\ge \frac{\ln(0{,}01)}{\ln(0{,}85)}.
$$

Le quotient vaut environ $28{,}3362$. Le plus petit entier qui convient est donc **29 lycéennes**.

### Q3

#### Solution

Le quart de 29 vaut $7{,}25$. Comme $X$ est entier, l’événement cherché $E$ s’écrit $X\ge 8$. Pour $X$ de loi $\mathcal B(29\,;0{,}15)$, on obtient

$$
P(E)=\sum_{k=8}^{29}\binom{29}{k}(0{,}15)^k(0{,}85)^{29-k}.
$$

La calculatrice donne

$$
\boxed{P(E)\approx 0{,}059}
$$

## Exercice 1 — Partie C

### Q1

#### Solution

**$S$ compte le nombre total de lycéennes qui envisagent de devenir ingénieures parmi les 15 000 interrogées dans les dix académies.**

### Q2

#### Solution

Par linéarité de l’espérance,

$$
\mathbb E(S)=10\times 225.
$$

$$
\boxed{\mathbb E(S)=2\,250}
$$

Les dix variables étant indépendantes entre elles, leurs variances s’additionnent.

$$
\operatorname{Var}(S)=10\times 191{,}25.
$$

$$
\boxed{\operatorname{Var}(S)=1\,912{,}5}
$$

### Q3

#### Solution

Les bornes 2 000 et 2 500 sont à 250 de l’espérance 2 250. L’événement contraire de l’événement demandé est donc $|S-2\,250|\ge 250$. L’inégalité de Bienaymé-Tchebychev donne

$$
P\bigl(|S-2\,250|\ge 250\bigr)\le \frac{1\,912{,}5}{250^2}.
$$

Le membre de droite vaut $0{,}0306$, d’où

$$
P\bigl(S\in ]2\,000\,;2\,500[\bigr)\ge 0{,}9694.
$$

Cette borne est supérieure à $0{,}95$. **L’affirmation est vraie.**

## Exercice 2 — Partie A

### Q1

#### Solution

Sur $[4\,;10]$, l’expression $8x^3-1$ est strictement positive. La dérivée de $\ln(u)$ est $u'/u$, donc

$$
f'(x)=\frac{24x^2}{8x^3-1}.
$$

La différence de cubes $(2x)^3-1$ se factorise en $(2x-1)(4x^2+2x+1)$. Ainsi,

$$
\boxed{f'(x)=\frac{24x^2}{(2x-1)(4x^2+2x+1)}}
$$

### Q2.a

#### Solution

Sur $[4\,;10]$, le numérateur $24x^2$ est strictement positif. Les facteurs $2x-1$ et $4x^2+2x+1$ du dénominateur sont aussi strictement positifs. Donc $f'$ est strictement positive sur cet intervalle et **$f$ y est strictement croissante.**

### Q2.b

#### Solution

Aux bornes de l’intervalle, on obtient $f(4)=\ln(511)$ et $f(10)=\ln(7\,999)$. La calculatrice donne

$$
f(4)\approx 6{,}236.
$$

$$
f(10)\approx 8{,}987.
$$

Ainsi $f(4)>4$ et $f(10)<10$. Comme $f$ est croissante, ses valeurs sont comprises entre $f(4)$ et $f(10)$. Pour tout $x\in[4\,;10]$, on a donc

$$
\boxed{f(x)\in[4\,;10]}.
$$

### Q3.a

#### Solution

$g$ est continue sur $[4\,;10]$ comme différence de fonctions continues. D’après la question précédente, elle vérifie $g(4)>0$ et $g(10)<0$.

Le théorème des valeurs intermédiaires donne l’existence d’une solution. La stricte décroissance de $g$, admise dans l’énoncé, assure l’unicité. **L’équation $g(x)=0$ admet une unique solution $\alpha$ sur $[4\,;10]$.**

### Q3.b

#### Solution

La calculatrice donne

$$
g(8{,}499)\approx 8{,}34\times 10^{-5}.
$$

$$
g(8{,}500)\approx -5{,}64\times 10^{-4}.
$$

Les signes sont opposés. Par continuité et unicité de la solution, on obtient l’encadrement d’amplitude $10^{-3}$

$$
\boxed{\alpha\in ]8{,}499\,;8{,}500[}.
$$

## Exercice 2 — Partie B

### Q1

#### Solution

On applique $f$ à la valeur initiale 5.

$$
u_1=\ln(8\times 5^3-1).
$$

$$
\boxed{u_1\approx 6{,}9}
$$

### Q2.a

#### Solution

Soit $\mathcal P(n)$ la propriété à établir au rang $n$. Elle combine l’appartenance des deux termes à $[4\,;10]$ et l’inégalité $u_n\le u_{n+1}$.

**Initialisation.** On a $u_0=5$ et $u_1=\ln(999)$, soit environ 6,907 pour le deuxième terme. La propriété $\mathcal P(0)$ est vérifiée.

**Hérédité.** Soit $n\in\mathbb N$ tel que $\mathcal P(n)$ est vraie. Puisque $f$ est croissante sur $[4\,;10]$,

$$
f(u_n)\le f(u_{n+1}).
$$

La relation de récurrence donne $u_{n+1}\le u_{n+2}$. De plus, $u_{n+1}\in[4\,;10]$ par hypothèse et son image $u_{n+2}$ appartient à $[4\,;10]$ d’après la partie A. Ainsi $\mathcal P(n+1)$ est vraie.

**Conclusion.** Par récurrence, **$\mathcal P(n)$ est vraie pour tout $n\in\mathbb N$.**

### Q2.b

#### Solution

La suite $(u_n)$ est croissante et majorée par 10. D’après le théorème de convergence des suites monotones, **elle converge**.

### Q3

#### Solution

Soit $\ell$ la limite de $(u_n)$. Tous les termes sont dans l’intervalle fermé $[4\,;10]$, donc $\ell$ y appartient.

La suite décalée $(u_{n+1})$ a elle aussi pour limite $\ell$. Par continuité de $f$, le passage à la limite dans $u_{n+1}=f(u_n)$ donne

$$
\ell=f(\ell).
$$

Ainsi $g(\ell)=0$. L’unicité établie dans la partie A donne

$$
\boxed{\lim_{n\to+\infty}u_n=\alpha}.
$$

## Exercice 2 — Partie C

### Q1

#### Solution

La variable `u` contient $u_0$ au départ. Après $n$ passages dans la boucle, `u` contient $u_n$ et le compteur vaut $n$. La boucle s’arrête dès que `u` est supérieur ou égal à `a`.

**Le rang 11 est le premier auquel le terme de la suite atteint ou dépasse $8{,}499$.** En particulier, $u_{10}<8{,}499$ et $u_{11}\ge 8{,}499$.

### Q2

#### Solution

La suite croît vers $\alpha$, donc $u_n\le\alpha$ pour tout $n$. En effet, un terme strictement supérieur à $\alpha$ minorerait tous les termes suivants et obligerait la limite à lui être au moins égale. Or $\alpha\le 8{,}5$ et $8{,}5<8{,}6$. La condition `u < a` reste vraie à chaque passage, donc **la boucle se poursuit indéfiniment et l’instruction `return n` est hors d’atteinte.**

## Exercice 3

### Q1.a

#### Solution

$$
\overrightarrow{AB}=\begin{pmatrix}2\\-7\\-2\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}-4\\1\\2\end{pmatrix}
$$

Si $\overrightarrow{AC}$ était un multiple de $\overrightarrow{AB}$, la première coordonnée imposerait le coefficient $-2$. L’ordonnée de $-2\overrightarrow{AB}$ vaut 14 alors que celle de $\overrightarrow{AC}$ vaut 1.

Les vecteurs sont donc non colinéaires. **Les points $A$, $B$ et $C$ ne sont pas alignés.**

### Q1.b

#### Solution

Pour le vecteur $\vec n$ de coordonnées $(6\,;-2\,;13)$, on calcule

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AB}&=12+14-26\\
&=0
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AC}&=-24-2+26\\
&=0
\end{aligned}
$$

Le vecteur $\vec n$ est non nul et orthogonal à deux vecteurs non colinéaires du plan. **Il est donc normal au plan $(ABC)$.**

### Q1.c

#### Solution

Avec le vecteur normal $\vec n$, le plan $(ABC)$ a une équation de la forme $6x-2y+13z+c=0$. En y substituant les coordonnées de $A$, on obtient

$$
-6-2+13+c=0.
$$

Ainsi $c=-5$ et l’équation cherchée est

$$
\boxed{6x-2y+13z-5=0}.
$$

### Q2

#### Solution

Un vecteur normal à $(P)$ est le vecteur $\vec m$ de coordonnées $(8\,;-2\,;-4)$. On a

$$
\begin{aligned}
\vec n\cdot\vec m&=48+4-52\\
&=0
\end{aligned}
$$

Les vecteurs normaux sont orthogonaux, donc **les plans $(ABC)$ et $(P)$ sont perpendiculaires.**

### Q3

#### Solution

Un point de $(d)$ est dans $(ABC)$ si et seulement si son paramètre $t$ vérifie

$$
6(-4+t)-2(-11+6t)+13(2-t)-5=0.
$$

Après réduction, on obtient

$$
19-19t=0.
$$

Cette équation a pour unique solution $t=1$. En reportant cette valeur dans la représentation paramétrique, on obtient l’unique point d’intersection **$E(-3\,;-5\,;1)$**.

### Q4.a

#### Solution

Le point $H(-2\,;1\,;0)$ correspond à $t=2$, donc il appartient à $(d)$.

Le vecteur $\vec v$ de coordonnées $(1\,;6\,;-1)$ dirige cette droite. Le vecteur $\overrightarrow{AH}$ a pour coordonnées $(-1\,;0\,;-1)$, d’où

$$
\begin{aligned}
\overrightarrow{AH}\cdot\vec v&=-1+0+1\\
&=0
\end{aligned}
$$

La droite $(AH)$ est perpendiculaire à $(d)$ en $H$. **$H$ est le projeté orthogonal de $A$ sur $(d)$.**

### Q4.b

#### Solution

La distance cherchée est $AH$, puisque $H$ est le projeté orthogonal de $A$. On calcule

$$
AH=\sqrt{(-1)^2+0^2+(-1)^2}.
$$

La distance de $A$ à $(d)$ est **$\sqrt 2$ unités de longueur**.

### Q4.c

#### Solution

$H$ et $E$ sont deux points distincts de $(d)$. La droite $(AH)$ est perpendiculaire à cette droite. **Le triangle $AHE$ est donc rectangle en $H$.**

Le vecteur $\overrightarrow{HE}$ a pour coordonnées $(-1\,;-6\,;1)$. On obtient

$$
HE=\sqrt{(-1)^2+(-6)^2+1^2}.
$$

Ainsi $HE=\sqrt{38}$ et l’aire du triangle vaut

$$
\mathcal A_{AHE}=\frac{AH\times HE}{2}.
$$

$$
\mathcal A_{AHE}=\frac{\sqrt 2\,\sqrt{38}}{2}.
$$

On obtient **$\sqrt{19}$ unités d’aire**.

## Exercice 4

### Q1

#### Solution

Pour $f(x)=x e^{x^2}$, les règles de dérivation d’un produit et d’une composée donnent

$$
f'(x)=(1+2x^2)e^{x^2}.
$$

$$
f''(x)=2x(3+2x^2)e^{x^2}.
$$

Sur $]-\infty\,;0]$, le facteur $2x$ est négatif ou nul et les deux autres facteurs sont positifs. Ainsi $f''\le 0$ sur cet intervalle, donc $f$ y est concave. **L’affirmation 1 est vraie.**

### Q2

#### Solution

On choisit les 8 rapaces du groupe 1 parmi les 24, puis les 8 du groupe 2 parmi les 16 restants. Le groupe 3 est alors déterminé. Le nombre $N$ de répartitions vaut donc

$$
N=\binom{24}{8}\binom{16}{8}.
$$

$$
N=\frac{24!}{8!\,16!}\times\frac{16!}{8!\,8!}.
$$

$$
\boxed{N=\frac{24!}{(8!)^3}}
$$

**L’affirmation 2 est vraie.**

### Q3

#### Solution

Comme $g=f-1$, la dérivée de $g$ est $f'$. L’équation vérifiée par $f$ donne, pour tout réel $x$,

$$
\begin{aligned}
g'(x)&=f'(x)\\
&=-f(x)+1\\
&=-g(x).
\end{aligned}
$$

**L’affirmation 3 est vraie.**

### Q4

#### Solution

La valeur absolue du sinus est au plus égale à 1. En divisant l’encadrement de $\sin(n)$ par $n>0$, on obtient

$$
\begin{aligned}
-\frac1n &\le u_n\\
u_n &\le \frac1n.
\end{aligned}
$$

Les deux bornes tendent vers 0. Le théorème des gendarmes donne

$$
\boxed{\lim_{n\to+\infty}u_n=0}.
$$

**L’affirmation 4 est fausse.**

### Q5

#### Solution

Notons $p(x)$ et $\ell(x)$ les ordonnées de la parabole et de la droite. Leur différence est

$$
p(x)-\ell(x)=x(3-x).
$$

Les courbes se coupent aux abscisses 0 et 3. La figure de la page 7 montre que le domaine grisé est la région comprise entre les deux courbes sur cet intervalle. Sur $[0\,;3]$, la différence $p(x)-\ell(x)$ est positive ou nulle. La parabole délimite donc le haut de la région. Son aire est

$$
\begin{aligned}
\mathcal A&=\int_0^3 x(3-x)\,\mathrm dx\\
&=\left[\frac{3x^2}{2}-\frac{x^3}{3}\right]_0^3\\
&=\frac{27}{2}-9\\
&=4{,}5.
\end{aligned}
$$

L’aire vaut **$4{,}5$ unités d’aire**. **L’affirmation 5 est fausse.**

## Bilan

Dans l’exercice 1, l’événement contraire ramène la recherche d’un seuil binomial à une inéquation logarithmique et l’inégalité de Bienaymé-Tchebychev donne la borne demandée. Dans l’exercice 2, la suite converge car elle est croissante et majorée par 10. La continuité de $f$ et l’unicité de son point fixe permettent ensuite d’identifier la limite. Dans l’exercice 3, le projeté orthogonal donne à la fois la distance à la droite et la hauteur du triangle. Dans l’exercice 4, les trois premières affirmations sont vraies et les deux dernières sont fausses.

# Bac général Terminale — Mathématiques (spécialité) — Polynésie 2025, jour 1 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9b8042f3d8b99edca4cc730bfdddb0a81f273bd6#diff-3ca1755b965c0119e1507b0438f1a7ccb94a397b057189e893d9fe748557c541) |

## Présentation du sujet

Le sujet 25-MATJ1PO1 comporte quatre exercices de 5 points à traiter en 4 heures. L’exercice 1 porte sur les probabilités conditionnelles, la loi binomiale et la concentration d’une moyenne. L’exercice 2 étudie deux trajectoires dans l’espace. L’exercice 3 relie l’étude de fonctions à la convergence d’une suite d’intégrales. L’exercice 4 propose cinq affirmations indépendantes à justifier.

## Exercice 1 — Partie A

### Q1

#### Solution

On applique aux enfants interrogés les proportions géographiques données pour la population. La zone urbaine correspond à $\overline R$. En posant $p=P(A\mid\overline R)$, on obtient l’arbre suivant.

```text
Départ
├─ 0,17 → R
│  ├─ 0,062 → A
│  └─ 0,938 → non A
└─ 0,83 → non R
   ├─ p → A
   └─ 1 − p → non A
```

### Q2.a

#### Solution

$$
P(R\cap A)=P(R)\,P(A\mid R)
$$

$$
P(R\cap A)=0{,}17\times 0{,}062
$$

$$
\boxed{P(R\cap A)=0{,}01054}
$$

### Q2.b

#### Solution

D’après la partie B, $P(A)=0{,}09$. Comme $R$ et $\overline R$ forment une partition, la formule des probabilités totales donne

$$
P(A)=P(R\cap A)+P(\overline R\cap A)
$$

$$
P(\overline R\cap A)=0{,}09-0{,}01054
$$

$$
\boxed{P(\overline R\cap A)=0{,}07946}
$$

### Q2.c

#### Solution

Puisque $P(\overline R)>0$, on a

$$
P(A\mid\overline R)=\frac{P(A\cap\overline R)}{P(\overline R)}
$$

$$
P(A\mid\overline R)=\frac{0{,}07946}{0{,}83}
$$

$$
\boxed{P(A\mid\overline R)\approx 0{,}0957}
$$

## Exercice 1 — Partie B

### Q1

#### Solution

Chaque tirage est une épreuve de Bernoulli dont le succès est « l’enfant interrogé est atteint d’allergie alimentaire », de probabilité $0{,}09$. Les 100 épreuves sont indépendantes et $X$ compte les succès.

$$
\boxed{X\sim\mathcal B(100\,;0{,}09)}
$$

### Q2

#### Solution

L’événement contraire de $\{X\geqslant 10\}$ est $\{X\leqslant 9\}$.

$$
P(X\geqslant 10)=1-P(X\leqslant 9)
$$

$$
P(X\geqslant 10)=1-\sum_{k=0}^{9}\binom{100}{k}(0{,}09)^k(0{,}91)^{100-k}
$$

$$
\boxed{P(X\geqslant 10)\approx 0{,}4125}
$$

## Exercice 1 — Partie C

### Q1

#### Solution

**$M_{20}$ représente la moyenne des âges d’apparition des premiers symptômes allergiques chez les 20 enfants de l’échantillon.**

### Q2

#### Solution

Par linéarité de l’espérance,

$$
\mathbb E(M_{20})=\frac{20\times 4}{20}
$$

$$
\boxed{\mathbb E(M_{20})=4}
$$

L’indépendance des $A_i$ permet d’additionner leurs variances. Le facteur $1/20$ est mis au carré dans le calcul de la variance.

$$
\operatorname{Var}(M_{20})=\frac{20\times 2{,}25}{20^2}
$$

$$
\boxed{\operatorname{Var}(M_{20})=0{,}1125}
$$

### Q3

#### Solution

L’événement $\{2<M_{20}<6\}$ est $\{|M_{20}-4|<2\}$. L’inégalité de concentration donne

$$
P\bigl(|M_{20}-4|\geqslant 2\bigr)\leqslant \frac{0{,}1125}{2^2}
$$

$$
P\bigl(|M_{20}-4|\geqslant 2\bigr)\leqslant 0{,}028125
$$

Par passage à l’événement contraire,

$$
P(2<M_{20}<6)\geqslant 0{,}971875
$$

$$
\boxed{P(2<M_{20}<6)>0{,}97}
$$

**La probabilité que l’âge moyen d’apparition des symptômes dans cet échantillon soit strictement compris entre 2 et 6 ans dépasse 97 %.**

## Exercice 2

### Q1

#### Solution

Au point $S$, la cote est nulle. L’équation $11-4t=0$ donne $t=11/4$. On le reporte dans la représentation de $d_B$.

$$
x_S=-11+5\times\frac{11}{4}
$$

$$
y_S=-5+\frac{11}{4}
$$

$$
\boxed{S\left(\frac{11}{4}\,;\,-\frac94\,;\,0\right)}
$$

### Q2.a

#### Solution

La droite $d_A$ passe par $A(-7\,;1\,;7)$. Son vecteur directeur $\vec u$ a pour coordonnées $(2\,;-1\,;-3)$. Une représentation paramétrique, avec $s\in\mathbb R$, est

$$
\boxed{
\begin{cases}
x=-7+2s\\
y=1-s\\
z=7-3s
\end{cases}
}
$$

### Q2.b

#### Solution

Pour un point commun, l’égalité des abscisses et des ordonnées impose

$$
\begin{cases}
2s-5t=-4\\
s+t=6
\end{cases}
$$

En substituant $s=6-t$ dans la première équation, on obtient $7t=16$. Il vient $t=16/7$ et $s=26/7$.

Notons $M$ et $N$ les points correspondants de $d_A$ et $d_B$ respectivement. Leurs cotes valent

$$
z_M=7-3\times\frac{26}{7}
$$

$$
z_M=-\frac{29}{7}
$$

$$
z_N=11-4\times\frac{16}{7}
$$

$$
z_N=\frac{13}{7}
$$

Les cotes diffèrent. **Les droites n’ont aucun point commun, donc les avions ne peuvent pas entrer en collision sur ces trajectoires.**

### Q3.a

#### Solution

Pour $s=2$, le point de $d_A$ a pour coordonnées $(-7+4\,;1-2\,;7-6)$, soit celles de $E(-3\,;-1\,;1)$. **L’avion Alpha passe donc par $E$.**

### Q3.b

#### Solution

Le vecteur directeur $\vec u$ de $d_A$ est normal à $P_E$. Un point $M(x\,;y\,;z)$ appartient à $P_E$ si et seulement si

$$
\overrightarrow{EM}\cdot\vec u=0
$$

Cette condition s’écrit

$$
2(x+3)-(y+1)-3(z-1)=0
$$

D’où l’équation cartésienne

$$
\boxed{2x-y-3z+8=0}
$$

### Q3.c

#### Solution

On substitue les coordonnées du point de paramètre $t$ de $d_B$ dans l’équation de $P_E$.

$$
2(-11+5t)-(-5+t)-3(11-4t)+8=0
$$

$$
21t-42=0
$$

L’unique solution est $t=2$. Le point correspondant sur $d_B$ est **$F(-1\,;-3\,;3)$**, l’unique point d’intersection.

### Q3.d

#### Solution

Le vecteur $\overrightarrow{EF}$ a pour coordonnées $(2\,;-2\,;2)$. Le repère est orthonormé et l’unité est le kilomètre.

$$
EF=\sqrt{2^2+(-2)^2+2^2}\ \mathrm{km}
$$

$$
\boxed{EF=2\sqrt 3\ \mathrm{km}}
$$

$$
EF=2000\sqrt 3\ \mathrm{m}
$$

$$
\boxed{EF\approx 3464\ \mathrm{m}}
$$

### Q4

#### Solution

La distance minimale imposée vaut

$$
d_{\min}=3\times 1852\ \mathrm{m}
$$

$$
d_{\min}=5556\ \mathrm{m}
$$

Comme $EF<d_{\min}$, **la séparation des avions est inférieure à la distance de sécurité exigée lorsqu’ils occupent simultanément $E$ et $F$.**

## Exercice 3 — Partie A — Étude des fonctions $f_n$ pour $n\geqslant 1$

### Q1.a

#### Solution

Pour $x\geqslant 0$, la dérivation du produit $x^n\mathrm{e}^{-x}$ donne

$$
f_n'(x)=nx^{n-1}\mathrm{e}^{-x}-x^n\mathrm{e}^{-x}
$$

$$
\boxed{f_n'(x)=(n-x)x^{n-1}\mathrm{e}^{-x}}
$$

Pour $n=1$, $x^{n-1}$ désigne le polynôme constant $1$.

### Q1.b

#### Solution

Pour $x>0$, le produit $x^{n-1}\mathrm{e}^{-x}$ est strictement positif. Le signe de $f_n'(x)$ est donc celui de $n-x$. On a $f_n(0)=0$ et

$$
f_n(n)=\left(\frac{n}{\mathrm{e}}\right)^n
$$

Pour $n$ fixé, la croissance comparée d’une puissance et de l’exponentielle donne

$$
\lim_{x\to+\infty}\frac{x^n}{\mathrm{e}^x}=0
$$

On retrouve le tableau de variations.

$$
\begin{array}{c|ccccc}
x & 0 & & n & & +\infty \\
\hline
f_n'(x) & & + & 0 & - & \\
\hline
f_n(x) & 0 & \nearrow & \left(\dfrac{n}{\mathrm{e}}\right)^n & \searrow & 0
\end{array}
$$

### Q2

#### Solution

$$
f_n(1)=1^n\mathrm{e}^{-1}
$$

$$
f_n(1)=\mathrm{e}^{-1}
$$

Ainsi, **le point $A(1\,;\mathrm{e}^{-1})$ appartient à $\mathcal C_n$.**

## Exercice 3 — Partie B — Étude des intégrales $\int_0^1 f_n(x)\,\mathrm{d}x$ pour $n\geqslant 0$

### Q1.a

#### Solution

La fonction $f_n$ est continue et positive ou nulle sur $[0\,;1]$. **$I_n$ est l’aire, en unités d’aire, comprise entre $\mathcal C_n$ et l’axe des abscisses, de $x=0$ à $x=1$.**

### Q1.b

#### Solution

Les aires sous les courbes représentées diminuent lorsque l’indice augmente. La courbe $\mathcal C_{100}$ longe l’axe des abscisses sur la majeure partie de $[0\,;1]$ et remonte près de $x=1$. **On conjecture que $I_n$ tend vers $0$.**

### Q2

#### Solution

Une primitive de $f_0$ est $x\mapsto-\mathrm{e}^{-x}$. Ainsi,

$$
I_0=\bigl[-\mathrm{e}^{-x}\bigr]_0^1
$$

$$
\boxed{I_0=1-\frac1{\mathrm{e}}}
$$

### Q3.a

#### Solution

Pour $x\in[0\,;1]$, la quantité $x^n$ est positive ou nulle, avec $x^0$ pris comme le polynôme constant $1$. En multipliant $0\leqslant x\leqslant 1$ par $x^n$, on obtient

$$
\boxed{x^{n+1}\geqslant 0}
$$

$$
\boxed{x^{n+1}\leqslant x^n}
$$

### Q3.b

#### Solution

On multiplie les inégalités précédentes par $\mathrm{e}^{-x}$, qui est strictement positif. Par positivité et comparaison des intégrales sur $[0\,;1]$,

$$
\boxed{I_{n+1}\geqslant 0}
$$

$$
\boxed{I_{n+1}\leqslant I_n}
$$

### Q4

#### Solution

La suite $(I_n)$ est décroissante et minorée par $0$, y compris au rang $0$ puisque $I_0$ est l’intégrale d’une fonction positive. D’après le théorème de convergence des suites monotones, **$(I_n)$ converge vers une limite $\ell\geqslant 0$.**

### Q5

#### Solution

On effectue une intégration par parties sur $[0\,;1]$ avec $u(x)=x^{n+1}$ et $v(x)=-\mathrm{e}^{-x}$. Leurs dérivées $u'(x)=(n+1)x^n$ et $v'(x)=\mathrm{e}^{-x}$ sont continues.

$$
I_{n+1}=\bigl[-x^{n+1}\mathrm{e}^{-x}\bigr]_0^1+(n+1)\int_0^1 x^n\mathrm{e}^{-x}\,\mathrm{d}x
$$

Le terme aux bornes vaut $-1/\mathrm{e}$ car $n+1\geqslant 1$. On obtient

$$
\boxed{I_{n+1}=(n+1)I_n-\frac1{\mathrm{e}}}
$$

### Q6.a

#### Solution

Si $\ell>0$, la convergence donne $I_n\geqslant \ell/2$ à partir d’un certain rang. La relation de la Q5 entraîne alors

$$
I_{n+1}\geqslant(n+1)\frac{\ell}{2}-\frac1{\mathrm{e}}
$$

Le minorant tend vers $+\infty$. **Le terme $I_{n+1}$ tendrait donc vers $+\infty$, ce qui contredit sa convergence vers $\ell$.**

### Q6.b

#### Solution

La Q4 donne $\ell\geqslant 0$ et la Q6.a exclut $\ell>0$. Donc

$$
\boxed{\ell=0}
$$

### Q7

#### Solution

La liste contient d’abord $I_0$. À l’itération d’indice $i$, la variable `I` contient $I_i$ avant la mise à jour. La récurrence donne $I_{i+1}$, que `append` ajoute à la liste. La dernière itération correspond à $i=99$.

**En calcul exact, `mystere(100)` renvoie la liste $[I_0,I_1,\ldots,I_{100}]$, qui contient 101 termes.** Les valeurs produites par Python sont calculées en virgule flottante.

## Exercice 4

### Q1

#### Solution

Posons $g=y+8$. L’équation donnée équivaut à $g'=\frac12g$, dont toutes les solutions sont les fonctions $x\mapsto k\mathrm{e}^{x/2}$, avec $k\in\mathbb R$. En retranchant $8$, on retrouve les fonctions annoncées. **L’affirmation 1 est vraie.**

### Q2

#### Solution

L’ordre des personnes choisies n’intervient pas. Il y a $\binom{18}{3}$ choix pour les filles et, pour chacun, $\binom{14}{3}$ choix pour les garçons. Le nombre total d’équipes est

$$
N=\binom{18}{3}\binom{14}{3}
$$

$$
N=816\times 364
$$

$$
N=297\,024
$$

**L’affirmation 2 est vraie.**

### Q3

#### Solution

Pour tout $n$, le dénominateur $2+\cos(n)$ appartient à $[1\,;3]$. Comme $n\geqslant 0$,

$$
v_n\geqslant\frac n3
$$

Le minorant tend vers $+\infty$. Par comparaison, $v_n$ tend vers $+\infty$. **L’affirmation 3 est vraie.**

### Q4

#### Solution

On a $\overrightarrow{AB}=(4\,;-2\,;6)$ et $\overrightarrow{AC}=(1\,;0\,;1)$. Dans le repère orthonormé,

$$
\overrightarrow{AB}\cdot\overrightarrow{AC}=4\times 1+(-2)\times 0+6\times 1
$$

$$
\overrightarrow{AB}\cdot\overrightarrow{AC}=10
$$

Les normes sont $\sqrt{56}$ et $\sqrt{2}$. Pour $\theta=\widehat{BAC}$, on obtient

$$
\cos\theta=\frac{10}{\sqrt{56}\sqrt 2}
$$

$$
\cos^2\theta=\frac{25}{28}
$$

Or $\cos^2(30^\circ)=3/4$, qui diffère de $25/28$. L’angle est donc différent de $30^\circ$. **L’affirmation 4 est fausse.**

### Q5

#### Solution

$$
h''(x)=x(\ln x-3)
$$

Pour $x\geqslant\mathrm{e}^3$, on a $x>0$ et $\ln x\geqslant 3$ par croissance du logarithme. Ainsi $h''(x)\geqslant 0$ sur $[\mathrm{e}^3\,;+\infty[$. **La fonction $h$ y est convexe. L’affirmation 5 est vraie.**

## Bilan

- **Exercice 1.** La probabilité conditionnelle en zone urbaine vaut environ $0{,}0957$ et la probabilité binomiale demandée, environ $0{,}4125$. La concentration donne un minorant de $0{,}971875$ pour la probabilité que la moyenne soit dans l’intervalle prescrit.
- **Exercice 2.** Les trajectoires sont disjointes et la séparation en $E$ et $F$ est insuffisante.
- **Exercice 3.** La suite $(I_n)$ décroît vers $0$.
- **Exercice 4.** Les affirmations sont, dans l’ordre, **vraie, vraie, vraie, fausse, vraie**.

# Bac général Terminale — Mathématiques (spécialité) — Nouvelle-Calédonie, novembre 2025, jour 1 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4ee2b7d9721d6eaf1670d7f9ec1f65f842ad8e9c#diff-2b91806c18715b45b3399f1b531be5bda617f7e510e905f5c234bf2dbdece454) |

## Présentation du sujet

L’épreuve dure quatre heures. Les quatre exercices portent sur les probabilités et les sommes de gains (5 points), la géométrie dans l’espace (4 points), une famille de fonctions et une suite d’intégrales (6 points), puis cinq affirmations à justifier (5 points).

## Exercice 1 (5 points)

L’évènement $\overline A$ correspond au tirage de la lettre B et l’évènement $\overline C$ à l’obtention d’un billet de 10 euros.

### Q1

#### Solution

Les branches du premier niveau sont pondérées par les proportions de boules dans le sac. Au second niveau, les probabilités sont les proportions de billets de chaque montant dans l’urne sélectionnée. Voici l’arbre complété, avec « non A » et « non C » pour les évènements contraires.

```text
Départ
├─ 1/4 → A
│        ├─ 3/5 → C
│        └─ 2/5 → non C
└─ 3/4 → non A
         ├─ 1/4 → C
         └─ 3/4 → non C
```

### Q2

#### Solution

On multiplie les probabilités des branches du chemin qui passe par $A$ puis $C$.

$$
\begin{aligned}
P(A\cap C) &= \frac14\times\frac35 \\
           &= \boxed{\frac3{20}}
\end{aligned}
$$

### Q3

#### Solution

Les évènements $A$ et $\overline A$ forment une partition. La formule des probabilités totales donne

$$
\begin{aligned}
P(C) &= P(A\cap C)+P(\overline A\cap C) \\
     &= \frac3{20}+\frac34\times\frac14 \\
     &= \frac{27}{80} \\
     &= \boxed{0{,}3375}
\end{aligned}
$$

### Q4

#### Solution

On cherche $P_{\overline C}(\overline A)$. La probabilité de $\overline C$ vaut $\frac{53}{80}$ par complémentarité avec $C$. Ainsi,

$$
\begin{aligned}
P_{\overline C}(\overline A) &= \frac{P(\overline A\cap\overline C)}{P(\overline C)} \\
                             &= \frac{\frac34\times\frac34}{\frac{53}{80}} \\
                             &= \frac{45}{53}
\end{aligned}
$$

La probabilité $\frac{45}{53}$ est supérieure à $\frac45$, qui vaut $80\,\%$. **L’affirmation est vraie.**

### Q5

#### Solution

Les valeurs $50$ et $10$ de $X_1$ ont pour probabilités respectives $\frac{27}{80}$ et $\frac{53}{80}$. On calcule

$$
\begin{aligned}
E(X_1) &= 50\times\frac{27}{80}+10\times\frac{53}{80} \\
       &= \boxed{23{,}5}
\end{aligned}
$$

$$
\begin{aligned}
E(X_1^2) &= 50^2\times\frac{27}{80}+10^2\times\frac{53}{80} \\
         &= 910
\end{aligned}
$$

$$
\begin{aligned}
V(X_1) &= E(X_1^2)-\bigl(E(X_1)\bigr)^2 \\
       &= 910-23{,}5^2 \\
       &= \boxed{357{,}75}
\end{aligned}
$$

### Q6.a

#### Solution

La remise rétablit la composition du sac et des urnes. Les variables $X_1$ et $X_2$ ont donc la même loi. Par linéarité de l’espérance,

$$
\begin{aligned}
E(Y) &= E(X_1)+E(X_2) \\
     &= 2\times23{,}5 \\
     &= \boxed{47}
\end{aligned}
$$

### Q6.b

#### Solution

Chaque partie est un nouveau tirage après remise, de sorte que les deux gains sont indépendants. La variance est donc additive.

$$
\boxed{V(Y)=V(X_1)+V(X_2)}
$$

### Q7

#### Solution

Les cent gains, obtenus dans les mêmes conditions après remise, sont mutuellement indépendants et de même loi. L’espérance et la variance de leur somme valent

$$
E(Z)=100\times23{,}5
$$

$$
E(Z)=2\,350
$$

$$
V(Z)=100\times357{,}75
$$

$$
V(Z)=35\,775
$$

L’intervalle $]1\,950\,;2\,750[$ est centré sur $2\,350$ et ses bornes sont à distance $400$ de ce centre. Soit $F$ l’évènement $|Z-2\,350|\ge 400$. Par l’inégalité de Bienaymé-Tchebychev,

$$
P(F)\le \frac{35\,775}{400^2}
$$

L’évènement recherché est $\overline F$. Sa probabilité est donc minorée par $1-\frac{35\,775}{160\,000}$, soit $0{,}77640625$.

$$
\boxed{P\bigl(Z\in\left]1\,950\,;2\,750\right[\bigr)\ge 0{,}75}
$$

## Exercice 2 (4 points)

### Q1

#### Solution

Les vecteurs $\overrightarrow{BA}$ et $\overrightarrow{BC}$ ont pour coordonnées respectives $(-1\,;-1\,;2)$ et $(1\,;1\,;1)$. Dans le repère orthonormé,

$$
\begin{aligned}
\overrightarrow{BA}\cdot\overrightarrow{BC} &= -1-1+2 \\
                                            &= 0
\end{aligned}
$$

Ces vecteurs sont non nuls et orthogonaux, donc **le triangle $ABC$ est rectangle en $B$**.

### Q2

#### Solution

L’équation $x-y-8=0$ définit un plan de vecteur normal $\vec n=(1\,;-1\,;0)$. Les points A, B et C vérifient tous $x-y=8$. Comme ils sont non alignés d’après la Q1, ce plan est $(ABC)$.

$$
\boxed{x-y-8=0}
$$

### Q3.a

#### Solution

La droite $d$ passe par $D(5\,;1\,;1)$ et a pour vecteur directeur $\vec n$. Avec $t\in\mathbb R$, une représentation paramétrique de $d$ est

$$
\boxed{\begin{cases}
x = 5+t \\
y = 1-t \\
z = 1
\end{cases}}
$$

### Q3.b

#### Solution

Le projeté orthogonal $H$ est l’intersection de $d$ et de $(ABC)$. En substituant les coordonnées d’un point de $d$ dans l’équation du plan, on obtient

$$
(5+t)-(1-t)-8=0
$$

$$
2t-4=0
$$

D’où $t=2$ et **$H(7\,;-1\,;1)$**.

### Q3.c

#### Solution

Le vecteur $\overrightarrow{DH}$ a pour coordonnées $(2\,;-2\,;0)$. Dans le repère orthonormé,

$$
\begin{aligned}
DH &= \sqrt{2^2+(-2)^2+0^2} \\
   &= \boxed{2\sqrt2}
\end{aligned}
$$

### Q4.a

#### Solution

D’après les coordonnées des vecteurs de la Q1, $AB=\sqrt6$ et $BC=\sqrt3$. Comme le triangle $ABC$ est rectangle en $B$, son aire vaut

$$
\begin{aligned}
\mathcal A(ABC) &= \frac{AB\times BC}{2} \\
                &= \frac{3\sqrt2}{2}
\end{aligned}
$$

La hauteur correspondant à la base $ABC$ est $DH$. Le volume vaut

$$
\begin{aligned}
V &= \frac13\,\mathcal A(ABC)\,DH \\
  &= \frac13\times\frac{3\sqrt2}{2}\times2\sqrt2 \\
  &= \boxed{2}
\end{aligned}
$$

### Q4.b

#### Solution

Avec la base $BCD$, la hauteur $h$ est la distance de $A$ au plan $(BCD)$. Le volume vaut toujours $2$ et l’aire de cette base vaut $\frac{\sqrt{42}}2$. On en déduit

$$
\begin{aligned}
h &= \frac{3V}{\mathcal A(BCD)} \\
  &= \frac{3\times2}{\sqrt{42}/2} \\
  &= \boxed{\frac{12}{\sqrt{42}}}
\end{aligned}
$$

## Exercice 3 — Partie A

Pour tout entier $n\ge 1$, on considère $f_n(x)=x^n\mathrm e^{1-x}$ sur $[0\,;1]$. Cette partie étudie $f_1$.

### Q1

#### Solution

La dérivée de $x\mapsto\mathrm e^{1-x}$ est $x\mapsto-\mathrm e^{1-x}$. En dérivant le produit, on obtient

$$
\begin{aligned}
f'_1(x) &= \mathrm e^{1-x}-x\mathrm e^{1-x} \\
        &= (1-x)\mathrm e^{1-x}
\end{aligned}
$$

Sur $[0\,;1[$, le facteur $1-x$ est strictement positif, de même que l’exponentielle. Donc **$f'_1(x)>0$ sur $[0\,;1[$**.

### Q2

#### Solution

La fonction $f_1$ est strictement croissante sur $[0\,;1]$. On a $f_1(0)=0$ et $f_1(1)=1$. La dérivée s’annule en $1$.

$$
\begin{array}{c|ccc}
x & 0 & ]0\,;1[ & 1 \\
\hline
\text{Signe de }f'_1(x) & + & + & 0 \\
\text{Variations de }f_1 & 0 & \nearrow & 1
\end{array}
$$

### Q3

#### Solution

La fonction $f_1$ est continue sur $[0\,;1]$ car elle y est dérivable. Comme $0{,}1$ est compris strictement entre $f_1(0)$ et $f_1(1)$, le théorème des valeurs intermédiaires fournit une solution. La stricte croissance donne son unicité. **L’équation admet donc une unique solution sur $[0\,;1]$.**

## Exercice 3 — Partie B

Pour tout entier $n\ge 1$, la suite est définie par

$$
u_n=\int_0^1 x^n\mathrm e^{1-x}\,\mathrm dx
$$

### Q1.a

#### Solution

Pour $x\in[0\,;1]$, on multiplie l’encadrement $0\le x\le 1$ par $x^n$, qui est positif ou nul. Il vient

$$
\begin{aligned}
0 &\le x^{n+1} \\
x^{n+1} &\le x^n
\end{aligned}
$$

### Q1.b

#### Solution

On multiplie l’encadrement précédent par $\mathrm e^{1-x}>0$. Par croissance de l’intégrale sur $[0\,;1]$,

$$
\begin{aligned}
0 &\le u_{n+1} \\
u_{n+1} &\le u_n
\end{aligned}
$$

### Q1.c

#### Solution

La suite $(u_n)$ est décroissante et minorée par $0$ d’après la Q1.b. **Elle converge** par le théorème de convergence des suites monotones.

### Q2.a

#### Solution

On dérive $x^{n+1}$ en $(n+1)x^n$ et on prend $-\mathrm e^{1-x}$ comme primitive de $\mathrm e^{1-x}$. L’intégration par parties donne

$$
u_{n+1}=\left[-x^{n+1}\mathrm e^{1-x}\right]_0^1+(n+1)\int_0^1 x^n\mathrm e^{1-x}\,\mathrm dx
$$

Le produit évalué entre crochets vaut $-1$ en $1$ et $0$ en $0$. On obtient

$$
\boxed{u_{n+1}=(n+1)u_n-1}
$$

### Q2.b

#### Solution

L’intégrale demandée vaut $u_8$. On initialise `u` avec $u_1$ et on applique la relation de récurrence pour $n$ allant de $1$ à $7$.

```python
from math import exp


def suite():
    u = exp(1) - 2
    for n in range(1, 8):
        u = (n + 1) * u - 1
    return u
```

### Q3.a

#### Solution

Pour $x\in[0\,;1]$, la croissance de l’exponentielle donne $\mathrm e^{1-x}\le\mathrm e$. Puisque $x^n\ge0$, l’intégration donne

$$
u_n\le\mathrm e\int_0^1 x^n\,\mathrm dx
$$

En évaluant la primitive $x\mapsto\frac{x^{n+1}}{n+1}$ aux bornes, il vient

$$
\boxed{u_n\le\frac{\mathrm e}{n+1}}
$$

### Q3.b

#### Solution

La suite $(u_n)$ est comprise entre $0$ et $\frac{\mathrm e}{n+1}$, qui tend vers $0$. Le théorème des gendarmes donne

$$
\boxed{\lim_{n\to+\infty}u_n=0}
$$

## Exercice 4 (5 points)

### Q1

#### Solution

En factorisant par $x^2$, on trouve

$$
f(x)=x^2\left(\frac{\ln x}{x^2}-1\right)
$$

Par croissance comparée, $\frac{\ln x}{x}$ tend vers $0$ en $+\infty$. En multipliant par $\frac1x$, on obtient que $\frac{\ln x}{x^2}$ tend vers $0$.

La parenthèse tend donc vers $-1$ et $x^2$ tend vers $+\infty$.

$$
\boxed{\lim_{x\to+\infty}f(x)=-\infty}
$$

**Affirmation 1 vraie.**

### Q2

#### Solution

La fonction proposée a pour dérivée

$$
f'(x)=-2\sin(x)-\cos(x)
$$

En substituant $f$ et $f'$ dans le membre de gauche de $(E)$,

$$
\begin{aligned}
-2f'(x)+3f(x) &= 4\sin(x)+2\cos(x)+6\cos(x)-3\sin(x) \\
              &= \sin(x)+8\cos(x)
\end{aligned}
$$

L’égalité vaut pour tout réel $x$. **Affirmation 2 vraie.**

### Q3

#### Solution

Pour $x>0$, la dérivée $g'(x)=\frac{3}{3x+1}$ est strictement positive, donc $g$ est strictement croissante.

On a $u_1=\ln(76)+8$. Puisque $\mathrm e>2$, on a $76<\mathrm e^7$. Par croissance du logarithme, $\ln(76)<7$. Il vient $u_1<15<u_0$.

Supposons $u_{n+1}<u_n$ pour un entier naturel $n$. Les termes sont strictement positifs. La croissance stricte de $g$ donne

$$
g(u_{n+1})<g(u_n)
$$

C’est-à-dire $u_{n+2}<u_{n+1}$. Par récurrence, **la suite est strictement décroissante. Affirmation 3 vraie.**

### Q4

#### Solution

On écrit $h(x)=ax+b$ avec $a,b\in\mathbb R$. Alors $k(x)=x^4+x^2+ax+b$ et

$$
k''(x)=12x^2+2
$$

La dérivée seconde est strictement positive sur $\mathbb R$. La fonction $k$ y est donc convexe. **Affirmation 4 vraie.**

### Q5

#### Solution

Les deux E occupent deux places parmi cinq, ce qui donne $\binom52$ choix. Les lettres U, L et R occupent les trois autres places dans l’un des $3!$ ordres possibles. Le nombre d’anagrammes est

$$
\begin{aligned}
\binom52\times 3! &= 10\times6 \\
                 &= \boxed{60}
\end{aligned}
$$

**Affirmation 5 fausse.**

## Bilan

La partition par urne donne la loi d’un gain, puis l’indépendance des parties permet de calculer la variance du total. En géométrie, le choix de la face opposée comme base relie le volume à la distance d’un sommet au plan de cette face. La comparaison des intégrandes établit la décroissance de la suite et fournit un encadrement pour déterminer sa limite.

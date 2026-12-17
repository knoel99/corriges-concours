# Bac général Terminale — Mathématiques (spécialité) — Asie, jour 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2aa70159daf01fb08702bb3b84ee016f1f7eda95#diff-f1db6f92352153a75fb37b0aa7a4538caaad976c9d72b5340b5132fe0709710a) |

## Présentation du sujet

Cette épreuve de quatre heures, de coefficient 16, comporte quatre exercices indépendants, obligatoires et notés chacun sur cinq points. La calculatrice est autorisée en mode examen actif ou sans mémoire, de type collège. Les exercices portent sur la géométrie dans l’espace, les probabilités, les suites et l’étude d’une fonction.

## Exercice 1 — Géométrie dans l’espace

### Q1

#### Solution

$$\overrightarrow{AB}=\begin{pmatrix}1\\0\\0\end{pmatrix}$$

$$\overrightarrow{AC}=\begin{pmatrix}\alpha-1\\2\\\alpha\end{pmatrix}$$

La deuxième coordonnée de $\overrightarrow{AC}$ vaut $2$, tandis que celle de $\overrightarrow{AB}$ est nulle. Ces deux vecteurs sont donc non colinéaires pour tout $\alpha$, ce qui assure que les trois points définissent un plan. Cependant,

$$\vec{\jmath}\cdot\overrightarrow{AC}=2$$

Le vecteur $\vec{\jmath}$ ne peut donc être normal à ce plan. **L’affirmation 1 est fausse.**

### Q2

#### Solution

Un vecteur directeur de $d$ est

$$\vec v=\begin{pmatrix}1\\2\\-1\end{pmatrix}$$

Si les droites étaient parallèles, il existerait un réel $\lambda$ tel que $\overrightarrow{AC}=\lambda\vec v$. Les deuxièmes coordonnées imposent $\lambda=1$. Les premières imposent alors $\alpha=2$ et les troisièmes $\alpha=-1$. Ces conditions sont incompatibles. **L’affirmation 2 est fausse.**

### Q3

#### Solution

$$\overrightarrow{AO}=\begin{pmatrix}-1\\-1\\0\end{pmatrix}$$

$$\overrightarrow{AO}\cdot\overrightarrow{AB}=-1$$

Comme $\lVert\overrightarrow{AO}\rVert=\sqrt{2}$ et $\lVert\overrightarrow{AB}\rVert=1$, on obtient

$$\cos\bigl(\widehat{OAB}\bigr)=\frac{-1}{\sqrt{2}}$$

L’angle géométrique correspondant est $135^\circ$. **L’affirmation 3 est vraie.**

### Q4

#### Solution

Un point de $d$ d’abscisse $1$ correspond nécessairement à $t=0$. Son ordonnée vaut alors $0$, tandis que celle de $H$ vaut $2$. Ainsi, $H\notin d$ et ne peut être le projeté orthogonal de $A$ sur $d$. **L’affirmation 4 est fausse.**

### Q5

#### Solution

Soit $M(t)$ le point de $d$ de coordonnées $(1+t,2t,-t)$. Il appartient à la sphère si et seulement si

$$(1+t)^2+(2t)^2+(-t)^2=1$$

Après développement, cette équation s’écrit

$$2t(3t+1)=0$$

Elle a deux solutions, $0$ et $-\frac13$. Les points associés sont $(1,0,0)$ et $\left(\frac23,-\frac23,\frac13\right)$, d’abscisses distinctes. **L’affirmation 5 est vraie.**

## Exercice 2 · Partie A — Tests de conformité

### Q1

#### Solution

Les deux premières données donnent

$$\boxed{P(F)=0{,}95}$$

$$\boxed{P_F(S)=0{,}98}$$

### Q2

#### Solution

**a)** On note $p=P_{\overline F}(\overline S)$. La donnée $P(\overline F\cap\overline S)=0{,}01$ correspond à la feuille du chemin « non F, non S ». L’arbre pondéré s’écrit ainsi.

```text
Racine
|-- 0,95 --> F
|   |-- 0,98 --> S
|   \-- 0,02 --> non S
\-- 0,05 --> non F
    |-- 1 - p --> S
    \-- p -----> non S
```

**b)** Par la formule des probabilités conditionnelles,

$$P_{\overline F}(\overline S)=\frac{P(\overline F\cap\overline S)}{P(\overline F)}$$

$$P_{\overline F}(\overline S)=\frac{0{,}01}{0{,}05}$$

$$\boxed{P_{\overline F}(\overline S)=0{,}2}$$

### Q3

#### Solution

$$P(F\cap S)=P(F)P_F(S)$$

$$P(F\cap S)=0{,}95\times0{,}98$$

$$\boxed{P(F\cap S)=0{,}931}$$

### Q4

#### Solution

L’arbre complété donne $P_{\overline F}(S)=0{,}8$. Par la formule des probabilités totales,

$$P(S)=P(F\cap S)+P(\overline F)P_{\overline F}(S)$$

$$P(S)=0{,}931+0{,}05\times0{,}8$$

On obtient $P(S)=0{,}971$, soit **$0{,}97$ au centième**.

### Q5

#### Solution

$$P_S(F)=\frac{P(F\cap S)}{P(S)}$$

$$P_S(F)=\frac{0{,}931}{0{,}971}$$

La probabilité demandée vaut **$0{,}96$ au centième**.

## Exercice 2 · Partie B — Loi binomiale

### Q1

#### Solution

Pour la loi binomiale de paramètres $n$ et $p$, l’espérance vaut $np$ et la variance vaut $np(1-p)$. Ici, $p=0{,}95$, donc

$$\boxed{E(S_n)=0{,}95n}$$

$$\boxed{V(S_n)=0{,}0475n}$$

### Q2

#### Solution

**a)** La formule de la loi binomiale donne

$$P(S_{150}=145)=\binom{150}{145}(0{,}95)^{145}(0{,}05)^5$$

$$\boxed{P(S_{150}=145)\approx0{,}109}$$

La probabilité qu’exactement $145$ jouets du lot réussissent le test de fabrication est d’environ **$10{,}9\,\%$**.

**b)** Puisque $150\times0{,}94=141$, le nombre de réussites doit être au moins $141$.

$$P(S_{150}\ge141)=\sum_{k=141}^{150}\binom{150}{k}(0{,}95)^k(0{,}05)^{150-k}$$

$$\boxed{P(S_{150}\ge141)\approx0{,}781}$$

### Q3

#### Solution

**a)** Comme $F_n=\frac{S_n}{n}$,

$$E(F_n)=\frac{E(S_n)}{n}$$

$$\boxed{E(F_n)=0{,}95}$$

$$V(F_n)=\frac{V(S_n)}{n^2}$$

$$\boxed{V(F_n)=\frac{0{,}0475}{n}}$$

**b)** L’évènement $I$ correspond à un écart de $F_n$ à son espérance strictement inférieur à $0{,}02$. L’inégalité de Bienaymé-Tchebychev donne

$$P(\overline I)=P\bigl(\lvert F_n-0{,}95\rvert\ge0{,}02\bigr)$$

$$P(\overline I)\le\frac{0{,}0475}{n(0{,}02)^2}$$

Il suffit de rendre ce majorant inférieur ou égal à $0{,}04$. Cela revient à imposer

$$n\ge\frac{0{,}0475}{(0{,}02)^2\times0{,}04}$$

Le membre de droite vaut $2\,968{,}75$. **Dès $2\,969$ jouets, l’inégalité garantit que $P(I)\ge0{,}96$.**

## Exercice 3 · Partie A — Quantité après une prise

### Q1

#### Solution

$$u_2=2+0{,}8\times2$$

$$\boxed{u_2=3{,}6\ \mathrm{mL}}$$

### Q2

#### Solution

Au rang $1$, on a $10-8(0{,}8)^0=2$, valeur de $u_1$. Supposons que $u_n=10-8(0{,}8)^{n-1}$ pour un entier $n\ge1$. Alors

$$u_{n+1}=2+0{,}8\bigl(10-8(0{,}8)^{n-1}\bigr)$$

$$u_{n+1}=10-8(0{,}8)^n$$

La propriété est donc héréditaire. Par récurrence, pour tout entier $n\ge1$,

$$\boxed{u_n=10-8(0{,}8)^{n-1}}$$

### Q3

#### Solution

Puisque $0{,}8$ appartient à $]0,1[$, la puissance $(0{,}8)^{n-1}$ tend vers $0$. On en déduit

$$\boxed{\lim_{n\to+\infty}u_n=10}$$

**La quantité mesurée immédiatement après une prise se rapproche de $10\ \mathrm{mL}$.**

### Q4

#### Solution

Pour chaque entier $N\ge1$, le terme $8(0{,}8)^{N-1}$ est strictement positif. Il en découle

$$u_N<10$$

**L’inéquation n’a aucune solution.** Dans ce modèle, la quantité immédiatement après une prise reste strictement inférieure à $10\ \mathrm{mL}$.

### Q5

#### Solution

La condition $u_N>9$ revient à écrire

$$(0{,}8)^{N-1}<\frac18$$

Par croissance du logarithme,

$$(N-1)\ln(0{,}8)<\ln(1/8)$$

Comme $\ln(0{,}8)$ est négatif, la condition équivaut à

$$N>1+\frac{\ln(1/8)}{\ln(0{,}8)}$$

Le membre de droite vaut environ $10{,}319$. La quantité dépasse donc $9\ \mathrm{mL}$ **dès la onzième prise**.

## Exercice 3 · Partie B — Moyenne après les prises

### Q1

#### Solution

$$S_2=\frac{2+3{,}6}{2}$$

$$\boxed{S_2=2{,}8\ \mathrm{mL}}$$

### Q2

#### Solution

D’après l’expression de $u_k$ obtenue en partie A,

$$\sum_{k=1}^{n}u_k=10n-8\sum_{k=0}^{n-1}(0{,}8)^k$$

La somme géométrique vaut

$$\sum_{k=0}^{n-1}(0{,}8)^k=\frac{1-(0{,}8)^n}{1-0{,}8}$$

On en déduit

$$\boxed{\sum_{k=1}^n u_k=10n-40+40(0{,}8)^n}$$

### Q3

#### Solution

$$S_n=10-\frac{40\bigl(1-(0{,}8)^n\bigr)}{n}$$

Le numérateur de la fraction tend vers $40$ et le dénominateur tend vers $+\infty$. Ainsi,

$$\boxed{\lim_{n\to+\infty}S_n=10}$$

### Q4

#### Solution

La valeur initiale de `s` est $S_1$ et chaque tour incrémente `n` puis actualise `s` en $S_n$. La limite de $S_n$ assure qu’un terme atteint ou dépasse $9$. La boucle s’arrête au premier rang correspondant. **La valeur renvoyée par `mystere(9)` est le plus petit nombre de prises pour lequel la moyenne des quantités mesurées juste après chacune de ces prises atteint ou dépasse $9\ \mathrm{mL}$.**

### Q5

#### Solution

$$S_{10}=6+4(0{,}8)^{10}$$

$$S_{10}\approx6{,}4295\ \mathrm{mL}$$

La suite $(S_n)$ étant croissante, pour $n$ de $1$ à $10$, la moyenne est au plus $S_{10}$, donc inférieure à $9\ \mathrm{mL}$. **La valeur renvoyée par `mystere(9)` est strictement supérieure à $10$.**

## Exercice 4 — Étude d’une fonction

### Q1

#### Solution

**a)** Par dérivation de l’exponentielle composée avec la racine carrée, pour tout $x>0$,

$$g'(x)=\frac{1}{2\sqrt{x}}\mathrm e^{\sqrt{x}}$$

$$\boxed{g'(x)=f(x)}$$

**b)** Pour tout $x>0$, la dérivée de $x\mapsto\frac{1}{2\sqrt{x}}$ vaut $-\frac{1}{4x\sqrt{x}}$. En dérivant le produit qui définit $f$, on obtient

$$f'(x)=\frac{\mathrm e^{\sqrt{x}}}{4x}-\frac{\mathrm e^{\sqrt{x}}}{4x\sqrt{x}}$$

$$\boxed{f'(x)=\frac{\mathrm e^{\sqrt{x}}(\sqrt{x}-1)}{4x\sqrt{x}}}$$

### Q2

#### Solution

**a)** Quand $x$ tend vers $0$ par valeurs positives, $\mathrm e^{\sqrt{x}}$ tend vers $1$ et $2\sqrt{x}$ tend vers $0$ par valeurs positives. Par quotient,

$$\boxed{\lim_{x\to0^+}f(x)=+\infty}$$

**b)** **La droite d’équation $x=0$, c’est-à-dire l’axe des ordonnées, est une asymptote verticale à $\mathcal C_f$.**

### Q3

#### Solution

**a)** On pose $t=\sqrt{x}$. Alors

$$f(x)=\frac12\frac{\mathrm e^t}{t}$$

Quand $x$ tend vers $+\infty$, $t$ tend aussi vers $+\infty$. Par croissance comparée de l’exponentielle et de la fonction identité,

$$\boxed{\lim_{x\to+\infty} f(x)=+\infty}$$

**b)** Le signe de $f'(x)$ est celui de $\sqrt{x}-1$. La dérivée est négative sur $]0,1[$, nulle en $1$ et positive sur $]1,+\infty[$.

$$
\begin{array}{c|ccccc}
x & 0^+ & & 1 & & +\infty \\
\hline
f'(x) & & - & 0 & + & \\
\hline
f(x) & +\infty & \searrow & \dfrac{\mathrm e}{2} & \nearrow & +\infty
\end{array}
$$

**La fonction est strictement décroissante sur $]0,1]$ et strictement croissante sur $[1,+\infty[$.**

**c)** La fonction $f$ est continue et strictement croissante sur $[1,+\infty[$. On a $f(1)=\frac{\mathrm e}{2}$, valeur inférieure à $2$. Comme la limite à l’infini vaut $+\infty$, il existe un réel $b>1$ tel que $f(b)>2$. Le théorème des valeurs intermédiaires sur $[1,b]$ donne l’existence d’une solution à $f(x)=2$, et la stricte croissance sur $[1,+\infty[$ assure son unicité.

À la calculatrice, $f(4{,}6)\approx1{,}9909$ et $f(4{,}65)\approx2{,}0033$. La solution est donc comprise entre $4{,}6$ et $4{,}65$. **Elle s’arrondit à $4{,}6$ au dixième.**

### Q4

#### Solution

**a)** Comme $g$ est une primitive de $f$ sur $]0,+\infty[$,

$$I=g(2)-g(1)$$

$$\boxed{I=\mathrm e^{\sqrt 2}-\mathrm e}$$

**b)** La fonction $f$ étant positive sur $[1,2]$, **$I$ est l’aire, en unités d’aire, du domaine délimité par $\mathcal C_f$, l’axe des abscisses et les droites $x=1$ et $x=2$.**

### Q5

#### Solution

**a)** Pour $x>0$, on pose $X=\sqrt{x}$. Alors

$$x-3\sqrt{x}+3=X^2-3X+3$$

$$X^2-3X+3=\left(X-\frac32\right)^2+\frac34$$

Le carré est positif ou nul et $\frac34$ est strictement positif, donc

$$\boxed{x-3\sqrt{x}+3>0}$$

**b)** Dans l’expression donnée de $f''$, l’exponentielle et le dénominateur sont strictement positifs pour $x>0$. D’après a), le facteur restant l’est aussi. Ainsi, $f''(x)>0$ sur $]0,+\infty[$, donc **$f$ est convexe sur $]0,+\infty[$**.

## Bilan

Les quatre exercices mobilisent le produit scalaire et les équations paramétriques, les probabilités conditionnelles et la concentration binomiale, la récurrence et les sommes géométriques, puis la dérivation et l’intégration. Les conclusions géométriques et probabilistes découlent des conditions d’appartenance ou des évènements exacts écrits avant les calculs.

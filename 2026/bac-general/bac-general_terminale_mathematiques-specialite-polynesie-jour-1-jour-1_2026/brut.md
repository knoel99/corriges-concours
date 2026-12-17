# Bac général Terminale — Mathématiques (spécialité) — Polynésie 2026, jour 1 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9eb4aa356c95b21f8fc674154ba70b9b500b5c60#diff-652e324bcd51e17e25c37a345a84822e15ec6aa1b231034acab3d06576327b18) |

## Présentation du sujet

L’épreuve dure quatre heures et comprend quatre exercices de cinq points. Elle mobilise, dans l’ordre, les probabilités et le dénombrement, l’analyse et la lecture d’un programme Python, l’étude d’une suite définie par récurrence et la géométrie dans l’espace.

## Exercice 1 (5 points)

## Partie A

### Q1

#### Solution

La branche menant à $\overline M$, l’événement « la planche est en résine », a pour poids $1-0{,}80$. Parmi les planches en mousse, celles qui sont en mauvais état sont toutes recyclées. La branche de $M$ à $R$ a donc pour poids $1-0{,}75$.

```text
Départ
|-- 0,80 --> M
|   |-- 0,75 --> B
|   \-- 0,25 --> R
\-- 0,20 --> non M
    |-- 0,60 --> B
    |--    ? --> R
    \--    ? --> C
```

Les deux poids restants sont déterminés en Q2b.

### Q2a

#### Solution

L’égalité $P(\overline M\cap R)=0{,}05$ signifie que **5 % de l’ensemble des planches sont à la fois en résine et destinées au recyclage**.

### Q2b

#### Solution

La probabilité conditionnelle de recyclage d’une planche en résine vaut

$$
P_{\overline M}(R)=\frac{P(\overline M\cap R)}{P(\overline M)}.
$$

$$
P_{\overline M}(R)=\frac{0{,}05}{0{,}20}.
$$

Elle vaut donc $0{,}25$. Comme les trois branches issues de $\overline M$ ont des poids de somme $1$,

$$
P_{\overline M}(C)=1-0{,}60-0{,}25.
$$

$$
\boxed{P_{\overline M}(C)=0{,}15}
$$

```text
non M
|-- 0,60 --> B
|-- 0,25 --> R
\-- 0,15 --> C
```

### Q3

#### Solution

La formule des probabilités totales sur la partition formée par $M$ et $\overline M$ donne

$$
P(B)=P(M)P_M(B)+P(\overline M)P_{\overline M}(B).
$$

$$
P(B)=0{,}80\times 0{,}75+0{,}20\times 0{,}60.
$$

$$
\boxed{P(B)=0{,}72}
$$

**La gérante a tort**, car $0{,}72$ est inférieur à $\frac34$.

## Partie B

### Q1

#### Solution

Un tirage simultané donne une paire non ordonnée de boules distinctes. Les $\binom{n+5}{2}$ paires sont équiprobables. Les paires gagnantes sont les $\binom{5}{2}$ paires de boules noires et les $\binom{n}{2}$ paires de boules rouges. Ce dernier nombre vaut zéro lorsque $n$ est inférieur à $2$.

$$
\boxed{p=\frac{\binom{5}{2}+\binom{n}{2}}{\binom{n+5}{2}}}
$$

### Q2

#### Solution

Le nombre de paires d’un ensemble de $m$ éléments est $\frac{m(m-1)}{2}$. En l’appliquant au numérateur et au dénominateur,

$$
p=\frac{\frac{5\cdot 4}{2}+\frac{n(n-1)}{2}}{\frac{(n+5)(n+4)}{2}}.
$$

Après simplification,

$$
\boxed{p=\frac{20+n(n-1)}{(n+5)(n+4)}}
$$

### Q3

#### Solution

Comme $n\ge 0$, le dénominateur $(n+5)(n+4)$ est strictement positif. La condition $p<\frac12$ équivaut donc à

$$
2\bigl(20+n(n-1)\bigr)<(n+5)(n+4).
$$

Après développement, elle s’écrit

$$
n^2-11n+20<0.
$$

Le discriminant du trinôme est $41$. Ses racines sont $r_-=\frac{11-\sqrt{41}}2$ et $r_+=\frac{11+\sqrt{41}}2$. Le coefficient de $n^2$ est positif, donc le trinôme est strictement négatif entre ses racines.

Comme $6<\sqrt{41}<7$, on a $2<r_-<3$ et $8<r_+<9$. En retenant les entiers entre les deux racines, on obtient

$$
\boxed{n\in\{3,4,5,6,7,8\}}.
$$

## Exercice 2 (5 points)

### Q1

#### Solution

On écrit

$$
f(x)=xe^{-x}+e^{-x}.
$$

Par croissance comparée, $xe^{-x}$ tend vers $0$ en $+\infty$. Le terme $e^{-x}$ tend également vers $0$. Ainsi

$$
\boxed{\lim_{x\to+\infty}f(x)=0}.
$$

**L’affirmation 1 est fausse.**

### Q2

#### Solution

En dérivant deux fois le produit $xe^x$, on obtient

$$
g'(x)=(x+1)e^x.
$$

$$
g''(x)=(x+2)e^x.
$$

Comme $e^x>0$ et que $x+2\ge 0$ pour $x\ge -2$, la dérivée seconde est positive ou nulle sur $[-2\,;+\infty[$. La fonction $g$ est donc convexe sur cet intervalle. **L’affirmation 2 est vraie.**

### Q3

#### Solution

En prenant $x$ comme facteur à dériver et $-\cos x$ comme primitive de $\sin x$, l’intégration par parties donne

$$
\int_0^\pi x\sin x\,\mathrm dx
=\left[-x\cos x\right]_0^\pi+\int_0^\pi\cos x\,\mathrm dx.
$$

Le crochet vaut $\pi$, puisque $\cos\pi=-1$. L’intégrale restante vaut zéro, car le sinus s’annule aux deux bornes.

$$
\boxed{\int_0^\pi x\sin x\,\mathrm dx=\pi}
$$

**L’affirmation 3 est fausse.**

### Q4

#### Solution

Les solutions de $y'=2y-5$ sur $\mathbb R$ sont les fonctions

$$
y(x)=K e^{2x}+\frac52
$$

avec $K\in\mathbb R$. La condition $y(0)=1$ équivaut à $K+\frac52=1$, d’où $K=-\frac32$. On obtient ainsi l’unique solution demandée, qui est bien $h$. **L’affirmation 4 est vraie.**

### Q5

#### Solution

Pour `n = 5`, la boucle parcourt les entiers de $1$ à $5$. La variable `f` est initialisée à $1$ et multipliée successivement par chacun de ces entiers.

$$
\operatorname{mystere}(5)=1\times 2\times 3\times 4\times 5.
$$

$$
\boxed{\operatorname{mystere}(5)=120}
$$

**L’affirmation 5 est vraie.**

## Exercice 3 (5 points)

## Partie A

### Q1

#### Solution

$$
u_1=\ln(3\times 2^2+1).
$$

$$
\boxed{u_1=\ln(13)}
$$

### Q2

#### Solution

Les ordonnées des points augmentent et semblent se rapprocher d’une même valeur, près de $3{,}8$. On conjecture que **la suite est croissante et converge vers une limite voisine de $3{,}8$**.

### Q3

#### Solution

**Initialisation.** On a $u_0=2$ et $u_1=\ln(13)\approx 2{,}565$. Ainsi $2\le u_0\le u_1\le 4$.

**Hérédité.** Soit $n$ un entier naturel tel que $2\le u_n\le u_{n+1}\le 4$. La croissance de $f$ sur $[0\,;+\infty[$ donne

$$
\begin{aligned}
f(2)&\le f(u_n)\\
f(u_n)&\le f(u_{n+1})\\
f(u_{n+1})&\le f(4).
\end{aligned}
$$

Avec la relation de récurrence, on obtient $\ln(13)\le u_{n+1}\le u_{n+2}\le\ln(49)$. Or $\ln(13)>2$ et $\ln(49)\approx 3{,}892<4$. Donc $2\le u_{n+1}\le u_{n+2}\le 4$.

**Conclusion.** Pour tout entier naturel $n$, on a **$2\le u_n\le u_{n+1}\le 4$**.

### Q4

#### Solution

D’après Q3, la suite $(u_n)$ est croissante et majorée par $4$. **Elle converge** par le théorème de convergence des suites monotones. Tous ses termes appartenant à $[2\,;4]$, sa limite appartient aussi à cet intervalle.

## Partie B

### Q1

#### Solution

Comme $3x^2+1>0$, la dérivée de $\ln(3x^2+1)-x$ est

$$
g'(x)=\frac{6x}{3x^2+1}-1.
$$

La mise au même dénominateur donne

$$
\boxed{g'(x)=\frac{-3x^2+6x-1}{3x^2+1}}.
$$

### Q2

#### Solution

Le numérateur de $g'$ se réécrit

$$
-3x^2+6x-1=2-3(x-1)^2.
$$

Sur $[2\,;4]$, on a $x-1\ge 1$, donc $(x-1)^2\ge 1$. Le numérateur est ainsi inférieur ou égal à $-1$.

Le dénominateur est strictement positif, d’où $g'<0$ sur $[2\,;4]$. **La fonction $g$ est strictement décroissante sur cet intervalle.**

### Q3

#### Solution

La fonction $g$ est continue et strictement décroissante sur $[2\,;4]$. Le nombre $g(2)=\ln(13)-2$ est strictement positif. Le nombre $g(4)=\ln(49)-4$ est strictement négatif.

Par le théorème des valeurs intermédiaires, il existe une solution $\alpha$ de l’équation $g(x)=0$ dans $]2\,;4[$. La stricte décroissance assure son unicité.

La calculatrice donne $g(3{,}782)\approx 1{,}55\times 10^{-4}$ et $g(3{,}783)\approx -3{,}28\times 10^{-4}$. Ainsi $\alpha$ est compris entre $3{,}782$ et $3{,}783$. Son arrondi au centième est

$$
\boxed{\alpha\approx 3{,}78}.
$$

### Q4

#### Solution

La limite $\ell$ appartient à $[2\,;4]$. Comme $f$ est continue sur cet intervalle et que $u_{n+1}=f(u_n)$, le passage à la limite donne

$$
\ell=f(\ell).
$$

Il en résulte que $g(\ell)=0$. Par unicité de la solution dans $[2\,;4]$,

$$
\boxed{\ell=\alpha}.
$$

## Exercice 4 (5 points)

### Q1a

#### Solution

Les coordonnées donnent

$$
\overrightarrow{AB}=\begin{pmatrix}-1\\1\\3\end{pmatrix}.
$$

$$
\overrightarrow{AC}=\begin{pmatrix}-3\\2\\1\end{pmatrix}.
$$

Si $\overrightarrow{AC}=\lambda\overrightarrow{AB}$, la première coordonnée impose $\lambda=3$ et la deuxième impose $\lambda=2$. Les deux vecteurs sont donc non colinéaires. **Les points $A$, $B$ et $C$ définissent un unique plan.**

### Q1b

#### Solution

Pour le vecteur $\vec n$ de coordonnées $(5\,;8\,;-1)$, on calcule

$$
\overrightarrow{AB}\cdot\vec n=-5+8-3.
$$

$$
\overrightarrow{AC}\cdot\vec n=-15+16-1.
$$

Les deux produits scalaires sont nuls. **Le vecteur $\vec n$, non nul, est normal au plan $(ABC)$**, car il est orthogonal à deux vecteurs non colinéaires de ce plan.

### Q1c

#### Solution

Comme $\vec n$ est un vecteur normal à $(ABC)$, le plan a une équation de la forme $5x+8y-z+d=0$. Puisqu’il contient $A(1\,;2\,;-1)$, on obtient

$$
5+16+1+d=0.
$$

Ainsi $d=-22$, d’où l’équation

$$
\boxed{5x+8y-z-22=0}.
$$

### Q1d

#### Solution

En substituant les coordonnées de $D$ dans le membre de gauche de l’équation, on trouve

$$
5\cdot 8+8\cdot 2-(-11)-22=45.
$$

Cette valeur est non nulle. **Donc $D$ n’appartient pas à $(ABC)$.**

### Q2a

#### Solution

Puisque $\Delta$ est orthogonale au plan, elle admet $\vec n$ pour vecteur directeur. En prenant $D(8\,;2\,;-11)$ comme point de la droite, on obtient la représentation suivante pour $t\in\mathbb R$.

$$
\boxed{\begin{cases}
x=8+5t\\
y=2+8t\\
z=-11-t
\end{cases}}
$$

### Q2b

#### Solution

Un point de $\Delta$ appartient à $(ABC)$ si et seulement si son paramètre $t$ vérifie

$$
5(8+5t)+8(2+8t)-(-11-t)-22=0.
$$

Cette équation se réduit à

$$
45+90t=0.
$$

Elle admet pour unique solution $t=-\frac12$. En reportant cette valeur dans la représentation de $\Delta$, on obtient **$E\left(\frac{11}{2}\,;-2\,;-\frac{21}{2}\right)$**.

### Q2c

#### Solution

Le point $E$ est le projeté orthogonal de $D$ sur $(ABC)$ et vérifie $\overrightarrow{DE}=-\frac12\vec n$. On prend la norme.

$$
DE=\frac12\sqrt{5^2+8^2+(-1)^2}.
$$

$$
\boxed{DE=\frac{3\sqrt{10}}{2}}
$$

### Q3a

#### Solution

La sortie 1 donne $\overrightarrow{AH}\cdot\overrightarrow{BC}=0$, car l’entrée correspond au produit scalaire de ces deux vecteurs.

La sortie 2 comporte une erreur de signe. Dans le système affiché, l’équation $-2k=-\frac23$ impose $k=\frac13$, valeur qui vérifie aussi les deux autres équations. Le point paramétré est alors $H\left(-\frac23\,;\frac{10}{3}\,;\frac43\right)$, donc $H\in(BC)$.

**Le point $H$ appartient à $(BC)$ et $(AH)$ est perpendiculaire à $(BC)$. C’est le projeté orthogonal de $A$ sur $(BC)$.**

### Q3b

#### Solution

Les sorties 3 et 4 donnent $AH=\sqrt{10}$ et $BC=3$. La hauteur du triangle $ABC$ relative à $[BC]$ est $AH$, donc

$$
\mathcal B=\frac{BC\times AH}{2}.
$$

$$
\mathcal B=\frac{3\sqrt{10}}2.
$$

La hauteur du tétraèdre relative à cette base est $DE$. On a donc

$$
\mathcal V=\frac13\,\mathcal B\,DE.
$$

$$
\mathcal V=\frac13\times\frac{3\sqrt{10}}2\times\frac{3\sqrt{10}}2.
$$

$$
\boxed{\mathcal V=\frac{15}{2}\ \text{unités de volume}}
$$

## Bilan

La proportion de planches en bon état est de $72\,\%$. Le jeu satisfait la condition de la gérante avec trois à huit boules rouges. Les verdicts de l’exercice 2 sont, dans l’ordre, faux, vrai, faux, vrai et vrai. La limite de la suite de l’exercice 3 s’arrondit à $3{,}78$. Dans l’exercice 4, les deux projections orthogonales donnent la hauteur du triangle de base et celle du tétraèdre, dont le volume est $\frac{15}{2}$ unités de volume.

# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord, jour 2 — 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9b37145bfc6a75a13a226b98722e0711a4e58372#diff-dc5be92191770631a1f1b75120104d435c58247f65049c22c26c3360116b212c) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices indépendants. La calculatrice en mode examen actif et la calculatrice sans mémoire de type collège sont autorisées.

- **Exercice 1 (4 points)**. Probabilités conditionnelles, loi binomiale et concentration d’une fréquence.
- **Exercice 2 (6 points)**. Étude d’une suite récurrente par monotonie et par changement de suite, puis sommes de carrés.
- **Exercice 3 (5 points)**. Droites, plans, projections orthogonales et volume d’un tétraèdre.
- **Exercice 4 (5 points)**. Limites et variations d’une fonction logarithmique, résolution d’une équation et calcul d’une aire par intégrations par parties.

## Exercice 1 — Partie A

### Q1

#### Solution

La branche vers $A$ porte $0{,}60$. Depuis $A$, la branche vers $C$ porte $0{,}95$. À chacun de ces deux nœuds, on complète l’autre branche en prenant la probabilité complémentaire.

```text
Départ
├── A (0,60)
│   ├── C (0,95)
│   └── non C (0,05)
└── B (0,40)
    ├── C
    └── non C
```

### Q2.a

#### Solution

On multiplie les probabilités le long du chemin qui passe par $A$ puis $C$.

$$
\begin{aligned}
P(A\cap C) &= 0{,}60\times 0{,}95 \\
&= \boxed{0{,}57}
\end{aligned}
$$

### Q2.b

#### Solution

Les événements $A$ et $B$ forment une partition. La formule des probabilités totales donne

$$
0{,}91 = 0{,}57 + 0{,}40\,P_B(C).
$$

On en déduit

$$
\begin{aligned}
P_B(C) &= \frac{0{,}91-0{,}57}{0{,}40} \\
&= \boxed{0{,}85}.
\end{aligned}
$$

### Q2.c

#### Solution

Comme $P_B(\overline C)=0{,}15$, les deux chemins menant à $\overline C$ donnent

$$
\begin{aligned}
P(A\cap\overline C) &= 0{,}60\times 0{,}05 \\
&= 0{,}03, \\
P(B\cap\overline C) &= 0{,}40\times 0{,}15 \\
&= 0{,}06.
\end{aligned}
$$

On divise chacune de ces probabilités par $P(\overline C)=0{,}09$.

$$
\begin{aligned}
P_{\overline C}(A) &= \frac{0{,}03}{0{,}09} \\
&= \frac13, \\
P_{\overline C}(B) &= \frac{0{,}06}{0{,}09} \\
&= \frac23.
\end{aligned}
$$

**Oui, le responsable a raison.** Parmi les tomates non commercialisables, la probabilité d’une provenance de $A$ vaut la moitié de celle d’une provenance de $B$.

## Exercice 1 — Partie B

### Q1.a

#### Solution

Chaque tirage est une épreuve de Bernoulli dont le succès est d’obtenir une tomate non commercialisable. On répète cette épreuve 15 fois indépendamment, avec la même probabilité de succès $0{,}09$. Ainsi,

$$
\boxed{X\sim\mathcal B(15\,;0{,}09)}.
$$

### Q1.b

#### Solution

D’après la loi binomiale,

$$
\begin{aligned}
P(X=2) &= \binom{15}{2}(0{,}09)^2(0{,}91)^{13} \\
&\approx \boxed{0{,}250}.
\end{aligned}
$$

### Q1.c

#### Solution

On additionne les probabilités des trois valeurs possibles $0$, $1$ et $2$.

$$
\begin{aligned}
P(X\le 2) &= \sum_{k=0}^{2}\binom{15}{k}(0{,}09)^k(0{,}91)^{15-k} \\
&\approx \boxed{0{,}853}.
\end{aligned}
$$

### Q2.a

#### Solution

La loi binomiale de $X_n$ donne $E(X_n)=0{,}09n$ et $V(X_n)=n\times 0{,}09\times 0{,}91$. Comme $F_n=X_n/n$, on obtient

$$
\begin{aligned}
E(F_n) &= \frac{0{,}09n}{n} \\
&= \boxed{0{,}09}, \\
V(F_n) &= \frac{n\times 0{,}09\times 0{,}91}{n^2} \\
&= \boxed{\frac{0{,}0819}{n}}.
\end{aligned}
$$

### Q2.b

#### Solution

L’intervalle $]0{,}04\,;0{,}14[$ est centré en $0{,}09$ et a pour demi-largeur $0{,}05$. L’inégalité de Bienaymé–Tchebychev donne

$$
\begin{aligned}
P(|F_n-0{,}09|\ge 0{,}05) &\le \frac{V(F_n)}{(0{,}05)^2} \\
&= \frac{32{,}76}{n}.
\end{aligned}
$$

En passant à l’événement complémentaire, on en déduit

$$
\boxed{P(F_n\in ]0{,}04\,;0{,}14[)\ge 1-\frac{32{,}76}{n}}.
$$

### Q2.c

#### Solution

La fréquence observée vaut $55/500$, soit $0{,}11$. Elle appartient à $]0{,}04\,;0{,}14[$. D’après la question précédente,

$$
\begin{aligned}
P(F_{500}\in ]0{,}04\,;0{,}14[) &\ge 1-\frac{32{,}76}{500} \\
&= 0{,}93448.
\end{aligned}
$$

**L’observation est conforme à ce que le responsable pouvait attendre** selon cet encadrement, qui contient la fréquence observée et auquel le modèle attribue une probabilité d’au moins $93{,}448\,\%$.

## Exercice 2 — Partie A — Étude du sens de variation d’une fonction

### Q1

#### Solution

L’équation $f(x)=x$ se réécrit

$$
x\left(\frac{2}{\sqrt{1+x^2}}-1\right)=0.
$$

Le premier facteur s’annule pour $x=0$. Le second s’annule si $\sqrt{1+x^2}=2$. Comme les deux membres sont positifs, cette dernière égalité équivaut à $x^2=3$.

$$
\boxed{\mathcal S=\{-\sqrt{3}\,;0\,;\sqrt{3}\}}.
$$

### Q2.a

#### Solution

La dérivée de $x\mapsto\sqrt{1+x^2}$ vaut $x/\sqrt{1+x^2}$. En dérivant le quotient, on obtient, pour tout réel $x$,

$$
\begin{aligned}
f'(x) &= \frac{2\sqrt{1+x^2}-2x\cdot\frac{x}{\sqrt{1+x^2}}}{1+x^2} \\
&= \frac{2(1+x^2)-2x^2}{(1+x^2)\sqrt{1+x^2}} \\
&= \boxed{\frac{2}{(1+x^2)\sqrt{1+x^2}}}.
\end{aligned}
$$

### Q2.b

#### Solution

Le numérateur et le dénominateur de $f'(x)$ sont strictement positifs pour tout réel $x$. Donc **$f$ est strictement croissante sur $\mathbb R$**.

## Exercice 2 — Partie B — Étude de la convergence d’une suite récurrente

### Q1

#### Solution

On prouve par récurrence les trois inégalités demandées.

**Initialisation.** On a $u_0=1$. Le calcul de $f(1)$ donne

$$
\begin{aligned}
u_1 &= \frac{2}{\sqrt{2}} \\
&= \sqrt{2}.
\end{aligned}
$$

Ces deux valeurs vérifient les trois inégalités au rang zéro.

**Hérédité.** Supposons la propriété vraie au rang $n$. Elle donne $1\le u_{n+1}$. La croissance stricte de $f$ assure que

$$
\begin{aligned}
f(u_n) &\le f(u_{n+1}) \\
f(u_{n+1}) &< f(\sqrt{3}).
\end{aligned}
$$

La relation de récurrence traduit la première comparaison en $u_{n+1}\le u_{n+2}$. Comme $\sqrt{3}$ est un point fixe de $f$, la seconde donne $u_{n+2}<\sqrt{3}$. La propriété est vraie au rang suivant.

**Conclusion.** Pour tout $n\in\mathbb N$, on a

$$
\begin{aligned}
1 &\le u_n \\
u_n &\le u_{n+1} \\
u_{n+1} &< \sqrt{3}.
\end{aligned}
$$

### Q2

#### Solution

La suite est croissante et majorée par $\sqrt{3}$. Elle converge donc vers une limite $\ell$ dans $[1\,;\sqrt{3}]$.

La continuité de $f$ permet de passer à la limite dans $u_{n+1}=f(u_n)$, ce qui donne $\ell=f(\ell)$. D’après la partie A, le seul point fixe de l’intervalle est $\sqrt{3}$.

$$
\boxed{\lim_{n\to+\infty}u_n=\sqrt{3}}.
$$

### Q3.a

#### Solution

La relation de récurrence donne

$$
u_{n+1}^2=\frac{4u_n^2}{1+u_n^2}.
$$

En mettant au même dénominateur, on trouve

$$
3-u_{n+1}^2=\frac{3-u_n^2}{1+u_n^2}.
$$

Le quotient de ces deux expressions donne

$$
\begin{aligned}
v_{n+1} &= \frac{4u_n^2}{3-u_n^2} \\
&= 4v_n.
\end{aligned}
$$

Comme $u_0=1$, le premier terme vaut $v_0=1/2$. **La suite $(v_n)$ est géométrique de raison $4$ et de premier terme $1/2$.**

### Q3.b

#### Solution

La formule du terme général d’une suite géométrique donne

$$
\boxed{v_n=0{,}5\times 4^n}.
$$

En multipliant la relation qui définit $v_n$ par $3-u_n^2$, puis en regroupant les termes contenant $u_n^2$, on obtient

$$
u_n^2(1+v_n)=3v_n.
$$

Comme $u_n$ est positif d’après la partie B, Q1, il vient

$$
\boxed{u_n=\sqrt{\frac{1{,}5\times 4^n}{1+0{,}5\times 4^n}}}.
$$

### Q3.c

#### Solution

On divise le numérateur et le dénominateur sous la racine par $4^n$.

$$
u_n=\sqrt{\frac{1{,}5}{4^{-n}+0{,}5}}.
$$

Comme $4^{-n}$ tend vers $0$, le quotient tend vers $3$. Par continuité de la racine carrée,

$$
\boxed{\lim_{n\to+\infty}u_n=\sqrt{3}}.
$$

## Exercice 2 — Partie C — Étude de la convergence de la somme de termes

### Q1

#### Solution

Au début du passage d’indice `i`, la variable `u` contient $u_i$ et `S` contient la somme des carrés des termes précédents. On ajoute le carré de $u_i$ avant de calculer $u_{i+1}$. La liste contient ainsi $S_1,\ldots,S_p$.

```python
from math import *

def termes(p):
    u = 1
    S = 0
    L = []
    for i in range(p):
        S = S + u**2
        u = 2 * u / sqrt(1 + u**2)
        L.append(S)
    return L
```

### Q2

#### Solution

Comme $u_k\in [1\,;\sqrt{3}]$, la croissance de la fonction carré sur les réels positifs donne $u_k^2\in[1\,;3]$. La somme a $n$ termes, du rang zéro au rang $n-1$. En additionnant les encadrements, on trouve

$$
\begin{aligned}
n &\le S_n \\
S_n &\le 3n.
\end{aligned}
$$

### Q3

#### Solution

Comme $S_n\ge n$, le théorème de comparaison donne

$$
\boxed{\lim_{n\to+\infty} S_n=+\infty}.
$$

En divisant l’encadrement par $n^2$, qui est strictement positif, on trouve

$$
\frac{S_n}{n^2}\in\left[\frac1n\,;\frac3n\right].
$$

Les deux bornes tendent vers zéro. Le théorème des gendarmes donne

$$
\boxed{\lim_{n\to+\infty}\frac{S_n}{n^2}=0}.
$$

## Exercice 3

### Q1

#### Solution

Le paramètre $t=0$ donne le point $C(1\,;1\,;1)$. Donc **$C$ appartient à $\Delta$**.

Sur $\Delta$, l’abscisse et la cote sont égales. Comme $A$ a pour abscisse $4$ et pour cote $2$, **ce point n’appartient pas à la droite**.

### Q2.a

#### Solution

Le vecteur directeur $\vec n=(2\,;1\,;2)$ de $\Delta$ est un vecteur normal de $\mathcal P$. Un point $M(x\,;y\,;z)$ appartient au plan si et seulement si le produit scalaire $\vec n\cdot\overrightarrow{AM}$ est nul, ce qui équivaut à

$$
2(x-4)+(y-2)+2(z-2)=0.
$$

Une équation cartésienne de $\mathcal P$ est donc

$$
\boxed{2x+y+2z-14=0}.
$$

### Q2.b

#### Solution

En substituant les coordonnées de $B(5\,;-2\,;3)$ dans le membre de gauche de l’équation, on obtient

$$
2\times 5-2+2\times 3-14=0.
$$

Avec les coordonnées de $C$, on obtient

$$
2\times 1+1+2\times 1-14=-9.
$$

Ainsi **$B$ appartient à $\mathcal P$ et $C$ n’y appartient pas**.

### Q3.a

#### Solution

Le point $D(3\,;2\,;3)$ appartient à $\Delta$ pour $t=1$. Il appartient aussi à $\mathcal P$, car

$$
2\times 3+2+2\times 3-14=0.
$$

La droite $\Delta$ passe par $C$ et est perpendiculaire à $\mathcal P$. Le point $D$ est donc **le projeté orthogonal de $C$ sur $\mathcal P$**.

### Q3.b

#### Solution

Les vecteurs $\overrightarrow{AB}=(1\,;-4\,;1)$ et $\overrightarrow{AD}=(-1\,;0\,;1)$ sont non nuls et non colinéaires, comme le montrent leurs deuxièmes coordonnées. Les points $A$, $B$ et $D$ déterminent donc un seul plan.

Ce plan est $\mathcal P$. Puisque $C$ n’y appartient pas, **les quatre points ne sont pas coplanaires**.

### Q3.c

#### Solution

Dans le repère orthonormé, le produit scalaire se calcule à partir des coordonnées.

$$
\begin{aligned}
\overrightarrow{AB}\cdot\overrightarrow{AD} &= 1\times(-1)+(-4)\times 0+1\times 1 \\
&= \boxed{0}.
\end{aligned}
$$

### Q3.d

#### Solution

Le triangle $ABD$ est rectangle en $A$ d’après le produit scalaire. Avec $AB=3\sqrt{2}$ et $AD=\sqrt{2}$, son aire vaut

$$
\begin{aligned}
\mathcal A_{ABD} &= \frac{AB\times AD}{2} \\
&= 3.
\end{aligned}
$$

D’après Q3.a, la hauteur issue de $C$ relative à la base $ABD$ est $CD$. Le vecteur $\overrightarrow{CD}$ a pour coordonnées $(2\,;1\,;2)$, d’où $CD=3$. On en déduit

$$
\begin{aligned}
V_{ABCD} &= \frac13\mathcal A_{ABD}\,CD \\
&= \boxed{3\ \text{unités de volume}}.
\end{aligned}
$$

### Q4.a

#### Solution

Le point $H_0$ de coordonnées $\left(\frac{73}{29}\,;-\frac4{29}\,;\frac{51}{29}\right)$ vérifie

$$
\overrightarrow{BH_0}=\frac{18}{29}\overrightarrow{BC}.
$$

Cette relation se vérifie avec $\overrightarrow{BC}=(-4\,;3\,;-2)$ et $\overrightarrow{BH_0}=\frac1{29}(-72\,;54\,;-36)$. Donc $H_0$ appartient à $(BC)$.

D’autre part, $\overrightarrow{AH_0}=\frac1{29}(-43\,;-62\,;-7)$, d’où

$$
\begin{aligned}
\overrightarrow{AH_0}\cdot\overrightarrow{BC} &= \frac{172-186+14}{29} \\
&=0.
\end{aligned}
$$

On a donc $H_0=H$, par unicité du projeté orthogonal de $A$ sur $(BC)$.

$$
\boxed{H\left(\frac{73}{29}\,;-\frac4{29}\,;\frac{51}{29}\right)}.
$$

### Q4.b

#### Solution

On a $BC=\sqrt{29}$. La relation entre $\overrightarrow{BH}$ et $\overrightarrow{BC}$ donne $BH=18/\sqrt{29}$. Dans le triangle $ABH$ rectangle en $H$, le théorème de Pythagore donne

$$
\begin{aligned}
AH^2 &= AB^2-BH^2 \\
&= 18-\frac{324}{29} \\
&= \frac{198}{29}.
\end{aligned}
$$

La hauteur relative à la base $[BC]$ vaut donc $3\sqrt{22}/\sqrt{29}$. On en déduit

$$
\begin{aligned}
\mathcal A_{ABC} &= \frac{BC\times AH}{2} \\
&= \boxed{\frac{3\sqrt{22}}{2}}.
\end{aligned}
$$

### Q4.c

#### Solution

On reprend le volume du tétraèdre avec le triangle $ABC$ pour base. La hauteur relative à cette base est la distance $d$ de $D$ au plan $(ABC)$. La formule du volume donne

$$
\begin{aligned}
d &= \frac{3V_{ABCD}}{\mathcal A_{ABC}} \\
&= \boxed{\frac{6}{\sqrt{22}}}.
\end{aligned}
$$

## Exercice 4

### Q1

#### Solution

Le logarithme tend vers $+\infty$ lorsque $x$ tend vers $+\infty$. Son carré et le facteur $x$ tendent donc tous deux vers $+\infty$. Par produit,

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}.
$$

### Q2.a

#### Solution

Pour $x>0$, on a $\ln(\sqrt{x})=\frac12\ln x$. Comme le carré de $\sqrt{x}$ vaut $x$, on obtient

$$
\left(g(\sqrt{x})\right)^2=\frac{x}{4}(\ln x)^2.
$$

Donc

$$
\boxed{f(x)=4\left(g(\sqrt{x})\right)^2}.
$$

### Q2.b

#### Solution

Par croissance comparée, $t\ln t$ tend vers zéro lorsque $t$ tend vers $0^+$. Comme $\sqrt{x}$ tend vers zéro par valeurs positives dans la limite considérée, l’identité de Q2.a donne

$$
\boxed{\lim_{x\to0^+}f(x)=0}.
$$

### Q3.a

#### Solution

On dérive le produit de $x$ par $(\ln x)^2$. Pour $x>0$,

$$
\begin{aligned}
f'(x) &= (\ln x)^2+x\cdot 2\ln x\cdot\frac1x \\
&= \boxed{(\ln x)(2+\ln x)}.
\end{aligned}
$$

### Q3.b

#### Solution

Le facteur $\ln x$ s’annule en $1$. Le facteur $2+\ln x$ s’annule en $e^{-2}$. Chacun est strictement croissant et change de signe en son zéro.

$$
\begin{array}{c|ccc}
\text{Intervalle} & ]0\,;e^{-2}[ & ]e^{-2}\,;1[ & ]1\,;+\infty[ \\
\hline
\text{Signe de }\ln x & - & - & + \\
\text{Signe de }2+\ln x & - & + & + \\
\hline
\text{Signe de }f'(x) & + & - & +
\end{array}
$$

**La fonction est strictement croissante sur $]0\,;e^{-2}]$, strictement décroissante sur $[e^{-2}\,;1]$, puis strictement croissante sur $[1\,;+\infty[$.**

### Q3.c

#### Solution

Sur $]0\,;1]$, les variations montrent que le maximum est atteint en $e^{-2}$. Sa valeur est

$$
\begin{aligned}
f(e^{-2}) &= e^{-2}(-2)^2 \\
&= \boxed{4e^{-2}}.
\end{aligned}
$$

### Q4.a

#### Solution

Sur $]0\,;1]$, le maximum $4e^{-2}$ est strictement inférieur à $2$. Sur $[1\,;+\infty[$, $f$ est continue et strictement croissante. Sa valeur en $1$ est nulle.

La limite de $f$ à l’infini vaut $+\infty$. On peut donc choisir un réel $M>1$ tel que $f(M)>2$. Le théorème des valeurs intermédiaires sur $[1\,;M]$ donne une solution. La stricte croissance assure son unicité.

**L’unique solution $\alpha$ appartient à $]1\,;+\infty[$.**

### Q4.b

#### Solution

La calculatrice donne les valeurs suivantes.

$$
\begin{aligned}
f(2{,}4) &\approx 1{,}839 \\
f(2{,}5) &\approx 2{,}099.
\end{aligned}
$$

Le niveau $2$ se situe entre ces deux valeurs. Par stricte croissance, on obtient l’encadrement d’amplitude $0{,}1$ suivant.

$$
\boxed{\alpha\in ]2{,}4\,;2{,}5[}.
$$

### Q5.a

#### Solution

La fonction $f$ est continue et positive ou nulle sur $[a\,;1]$. L’intégrale demandée représente **l’aire, en unités d’aire, comprise entre la courbe, l’axe des abscisses et les droites d’équations $x=a$ et $x=1$**. Cette aire est nulle si $a=1$.

### Q5.b

#### Solution

On intègre par parties en dérivant $(\ln x)^2$ et en prenant $x^2/2$ comme primitive de $x$. On obtient

$$
\begin{aligned}
\int_a^1 f(x)\,\mathrm{d}x &= \left[\frac{x^2}{2}(\ln x)^2\right]_a^1-\int_a^1 x\ln x\,\mathrm{d}x \\
&= -\frac{a^2}{2}(\ln a)^2-\int_a^1 x\ln x\,\mathrm{d}x.
\end{aligned}
$$

En inversant les bornes de la dernière intégrale, on trouve

$$
\boxed{\int_a^1 f(x)\,\mathrm{d}x=-\frac{a^2}{2}(\ln a)^2+\int_1^a x\ln x\,\mathrm{d}x}.
$$

**Le signe imprimé devant $\int_1^a x\ln x\,\mathrm{d}x$ est une coquille.** Pour $a\in ]0\,;1[$, cette intégrale est strictement positive. Le signe imprimé donne alors un membre de droite négatif, impossible pour l’intégrale d’une fonction positive.

### Q5.c

#### Solution

On intègre à nouveau par parties en dérivant $\ln x$ et en prenant $x^2/2$ comme primitive de $x$.

$$
\begin{aligned}
\int_1^a x\ln x\,\mathrm{d}x &= \left[\frac{x^2}{2}\ln x\right]_1^a-\frac12\int_1^a x\,\mathrm{d}x \\
&= \frac{a^2}{2}\ln a-\frac{a^2-1}{4}.
\end{aligned}
$$

En reportant dans l’identité corrigée de Q5.b, on obtient

$$
\boxed{\int_a^1 f(x)\,\mathrm{d}x=-\frac{a^2}{2}(\ln a)^2+\frac{a^2}{2}\ln a+\frac14-\frac{a^2}{4}}.
$$

### Q5.d

#### Solution

Par croissance comparée, $a\ln a$ tend vers zéro lorsque $a$ tend vers $0^+$. On écrit alors

$$
\begin{aligned}
a^2(\ln a)^2 &= (a\ln a)^2 \\
a^2\ln a &= a(a\ln a).
\end{aligned}
$$

Les deux termes ainsi que $a^2$ tendent vers zéro. Il reste

$$
\boxed{\lim_{a\to0^+}\int_a^1 f(x)\,\mathrm{d}x=\frac14}.
$$

## Bilan

- La fréquence de tomates non commercialisables a pour espérance $0{,}09$. Pour $500$ tomates, la fréquence observée $0{,}11$ appartient à l’intervalle de concentration demandé.
- La suite $(u_n)$ converge vers $\sqrt{3}$ par les deux méthodes. La somme $S_n$ tend vers $+\infty$. Le quotient $S_n/n^2$ tend vers $0$.
- Le tétraèdre $ABCD$ a un volume de $3$ unités de volume. En changeant de base, on obtient la distance $6/\sqrt{22}$ du point $D$ au plan $(ABC)$.
- L’équation logarithmique étudiée a une unique solution dans $]2{,}4\,;2{,}5[$. L’intégrale étudiée tend vers $1/4$ quand $a$ tend vers $0^+$.

# Bac général Terminale — Mathématiques (spécialité) (septembre) — Métropole, Antilles-Guyane jour 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ed8d6b7f96f2d66c811d7d4791c21f90c4987859#diff-3f93e559c4fbec39b1f3696d9e9ba1748044305d0c82d5a4181386f7bda0c8ec) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices obligatoires de cinq points. Ils portent sur le volume d’un tétraèdre, les déplacements aléatoires d’un robot, l’étude d’une fonction et d’une équation différentielle, puis cinq affirmations à justifier. Les repères en gras reprennent la numérotation de l’énoncé.

## Exercice 1 (5 points)

### Q1

**1.a — Coordonnées de $I$, $J$ et $N$**

#### Solution

Dans le repère du cube, $A(0,0,0)$ et $B(1,0,0)$. On a aussi $C(1,1,0)$ et $G(1,1,1)$. En prenant les moyennes des coordonnées des extrémités de $[AB]$ et de $[CG]$, on obtient

$$
\boxed{I\left(\frac12,0,0\right)}
$$

$$
\boxed{J\left(1,1,\frac12\right)}
$$

Le milieu de $[IJ]$ a donc pour coordonnées

$$
\boxed{N\left(\frac34,\frac12,\frac14\right)}
$$

### Q2

**1.b — Coordonnées de $\overrightarrow{IJ}$ et $\overrightarrow{NF}$**

#### Solution

Comme $F(1,0,1)$, les différences des coordonnées donnent

$$
\overrightarrow{IJ}=\begin{pmatrix}1-\frac12\\1-0\\\frac12-0\end{pmatrix}
$$

$$
\overrightarrow{NF}=\begin{pmatrix}1-\frac34\\0-\frac12\\1-\frac14\end{pmatrix}
$$

On trouve ainsi les coordonnées demandées.

$$
\boxed{\overrightarrow{IJ}=\begin{pmatrix}0{,}5\\1\\0{,}5\end{pmatrix}}
$$

$$
\boxed{\overrightarrow{NF}=\begin{pmatrix}0{,}25\\-0{,}5\\0{,}75\end{pmatrix}}
$$

### Q3

**1.c — Orthogonalité**

#### Solution

Le repère est orthonormé, donc

$$
\overrightarrow{IJ}\cdot\overrightarrow{NF}=\frac18-\frac12+\frac38
$$

Le produit scalaire est nul. **Les vecteurs $\overrightarrow{IJ}$ et $\overrightarrow{NF}$ sont orthogonaux.**

### Q4

**1.d — Aire du triangle $FIJ$**

#### Solution

Comme $N$ appartient à $[IJ]$ et que $\overrightarrow{NF}$ est orthogonal à $\overrightarrow{IJ}$, la hauteur issue de $F$ a pour longueur $NF$. La norme de $\overrightarrow{IJ}$ donne la longueur de la base.

$$
IJ^2=\left(\frac12\right)^2+1^2+\left(\frac12\right)^2
$$

$$
IJ=\frac{\sqrt 6}{2}
$$

Avec $NF=\frac{\sqrt{14}}4$, l’aire, en unités d’aire, vaut

$$
\mathcal A_{FIJ}=\frac12\times\frac{\sqrt 6}{2}\times\frac{\sqrt{14}}4
$$

$$
\boxed{\mathcal A_{FIJ}=\frac{\sqrt{21}}8}
$$

### Q5

**2.a — Vecteur normal au plan $(FIJ)$**

#### Solution

Les vecteurs $\overrightarrow{IJ}$ et $\overrightarrow{NF}$ dirigent le plan $(FIJ)$, car ils sont non nuls, orthogonaux et définis par des couples de points de ce plan. Pour le vecteur $\vec u$ de coordonnées $(4,-1,-2)$, on calcule

$$
\vec u\cdot\overrightarrow{IJ}=2-1-1
$$

$$
\vec u\cdot\overrightarrow{NF}=1+\frac12-\frac32
$$

Les deux produits sont nuls. **Le vecteur $\vec u$ est normal au plan $(FIJ)$.**

### Q6

**2.b — Équation cartésienne du plan $(FIJ)$**

#### Solution

Avec le vecteur normal trouvé, le plan a une équation de la forme $4x-y-2z+c=0$. Comme $I\left(\frac12,0,0\right)$ appartient au plan, on a $2+c=0$. Il vient

$$
\boxed{4x-y-2z-2=0}
$$

### Q7

**2.c — Représentation paramétrique de $d$**

#### Solution

La droite $d$ passe par $H(0,1,1)$ et admet $\vec u$ pour vecteur directeur. Pour $t$ réel, une représentation paramétrique est

$$
\boxed{\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}0\\1\\1\end{pmatrix}+t\begin{pmatrix}4\\-1\\-2\end{pmatrix}}
$$

### Q8

**2.d — Distance de $H$ au plan $(FIJ)$**

#### Solution

Le projeté orthogonal $K$ de $H$ sur le plan $(FIJ)$ est le point d’intersection de $d$ avec le plan. On remplace les coordonnées du point courant de $d$ dans l’équation du plan.

$$
4(4t)-(1-t)-2(1-2t)-2=0
$$

Cette équation se réduit à $21t-5=0$, d’où $t=\frac5{21}$. Comme $\overrightarrow{HK}=\frac5{21}\vec u$ et que $\|\vec u\|=\sqrt{21}$, la distance vaut

$$
\boxed{HK=\frac{5\sqrt{21}}{21}}
$$

### Q9

**2.e — Volume du tétraèdre $HFIJ$**

#### Solution

On prend $FIJ$ pour base. La hauteur correspondante est la distance de $H$ au plan $(FIJ)$.

$$
\mathcal V_{HFIJ}=\frac13\times\frac{\sqrt{21}}8\times\frac{5\sqrt{21}}{21}
$$

Le volume, en unités de volume, est donné par la fraction irréductible

$$
\boxed{\mathcal V_{HFIJ}=\frac5{24}}
$$

## Exercice 2 (5 points)

## Partie A — Étude du cas particulier où $n=2$

### Q10

**1 — Arbre pondéré**

#### Solution

Dans l’arbre, $G_i$ désigne l’événement $\overline{D_i}$. Les probabilités des branches issues d’un même nœud se complètent à $1$.

```text
Départ
|-- 1/3 --> D1
|   |-- 3/4 --> D2
|   +-- 1/4 --> G2
+-- 2/3 --> G1
    |-- 1/2 --> D2
    +-- 1/2 --> G2
```

### Q11

**2 — Deux déplacements à droite**

#### Solution

On multiplie les probabilités le long du chemin qui passe par $D_1$ et $D_2$.

$$
\mathbb P(D_1\cap D_2)=\frac13\times\frac34
$$

$$
\boxed{\mathbb P(D_1\cap D_2)=\frac14}
$$

### Q12

**3 — Probabilité du deuxième déplacement à droite**

#### Solution

Les événements $D_1$ et $\overline{D_1}$ forment une partition. La formule des probabilités totales donne

$$
p_2=\mathbb P(D_1\cap D_2)+\mathbb P(\overline{D_1}\cap D_2)
$$

$$
p_2=\frac14+\frac23\times\frac12
$$

$$
\boxed{p_2=\frac7{12}}
$$

### Q13

**4 — Premier déplacement à droite sachant que le deuxième est à gauche**

#### Solution

Le chemin $D_1$ puis $\overline{D_2}$ a pour probabilité $\frac13\times\frac14$, soit $\frac1{12}$. La probabilité de $\overline{D_2}$ est $1-p_2$, soit $\frac5{12}$. Par définition de la probabilité conditionnelle,

$$
\mathbb P(D_1\mid\overline{D_2})=\frac{\mathbb P(D_1\cap\overline{D_2})}{\mathbb P(\overline{D_2})}
$$

$$
\boxed{\mathbb P(D_1\mid\overline{D_2})=\frac15}
$$

## Partie B — Étude de la suite $(p_n)$

### Q14

**1 — Relation de récurrence**

#### Solution

Pour $n\ge 1$, on applique la formule des probabilités totales aux événements $D_n$ et $\overline{D_n}$. D’après les probabilités des deux transitions menant à droite,

$$
p_{n+1}=\frac34p_n+\frac12(1-p_n)
$$

$$
\boxed{p_{n+1}=\frac14p_n+\frac12}
$$

### Q15

**2.a — Croissance et majoration par récurrence**

#### Solution

On note $T(x)=\frac14x+\frac12$. La fonction $T$ est strictement croissante et $T\left(\frac23\right)=\frac23$.

Au rang $1$, on a $p_1=\frac13$ et $p_2=\frac7{12}$. On vérifie bien $p_1\le p_2$ et $p_2<\frac23$.

Supposons ces deux inégalités vérifiées au rang $n$. Appliquée à $p_n\le p_{n+1}$, la fonction $T$ donne $p_{n+1}\le p_{n+2}$. Appliquée à $p_{n+1}<\frac23$, elle donne $p_{n+2}<\frac23$. La propriété est donc héréditaire.

**Par récurrence, pour tout entier $n\ge 1$, on a $p_n\le p_{n+1}$ et $p_{n+1}<\frac23$.**

### Q16

**2.b — Convergence de $(p_n)$**

#### Solution

D’après la question précédente, la suite est croissante et majorée par $\frac23$. Le théorème de convergence monotone assure que **la suite $(p_n)$ converge**.

### Q17

**3.a — Nature de la suite $(u_n)$**

#### Solution

Pour tout $n\ge 1$, on obtient à l’aide de la récurrence

$$
u_{n+1}=\frac14p_n+\frac12-\frac23
$$

Le membre de droite est $\frac14\left(p_n-\frac23\right)$, soit $\frac14u_n$. Le premier terme vaut $p_1-\frac23$, soit $-\frac13$. **La suite $(u_n)$ est géométrique de raison $\frac14$ et de premier terme $u_1=-\frac13$.**

### Q18

**3.b — Limite et interprétation**

#### Solution

En utilisant l’expression du terme général de la suite géométrique, on a

$$
p_n=\frac23-\frac13\left(\frac14\right)^{n-1}
$$

La puissance $\left(\frac14\right)^{n-1}$ tend vers $0$.

$$
\boxed{\lim_{n\to+\infty}p_n=\frac23}
$$

Lorsque $n$ devient grand, la probabilité que le robot aille à droite au $n$-ième déplacement devient proche de $\frac23$.

## Partie C

### Q19

**Probabilité d’un retour au point de départ**

#### Solution

Soit $X$ le nombre de déplacements vers la droite. Les dix déplacements sont indépendants et la probabilité d’aller à droite est toujours $\frac34$. Ainsi, $X$ suit la loi binomiale $\mathcal B\left(10,\frac34\right)$.

Le robot revient au départ lorsque les déplacements à droite et à gauche se compensent, soit lorsqu’il y en a cinq de chaque. La probabilité cherchée est donc

$$
\mathbb P(X=5)=\binom{10}{5}\left(\frac34\right)^5\left(\frac14\right)^5
$$

$$
\boxed{\mathbb P(X=5)\approx 0{,}058}
$$

## Exercice 3 (5 points)

## Partie A

### Q20

**1 — Appartenance du point $A$ à $\mathcal C_f$**

#### Solution

Comme $e^{-\ln 5}=\frac15$, le dénominateur de $f(\ln 5)$ vaut $2$. Ainsi $f(\ln 5)=3$. **Le point $A(\ln 5,3)$ appartient à $\mathcal C_f$.**

### Q21

**2 — Asymptote horizontale**

#### Solution

Lorsque $x$ tend vers $+\infty$, $e^{-x}$ tend vers $0$, donc

$$
\lim_{x\to+\infty}f(x)=6
$$

**La droite d’équation $y=6$ est une asymptote horizontale à $\mathcal C_f$ en $+\infty$.**

### Q22

**3.a — Dérivée**

#### Solution

On pose $v(x)=1+5e^{-x}$. On a $v'(x)=-5e^{-x}$ et $v(x)>0$. En dérivant $f=\frac6v$, on obtient, pour tout réel $x$,

$$
f'(x)=-\frac{6v'(x)}{v(x)^2}
$$

$$
\boxed{f'(x)=\frac{30e^{-x}}{(1+5e^{-x})^2}}
$$

### Q23

**3.b — Tableau de variation**

#### Solution

La dérivée est strictement positive sur $\mathbb R$, donc $f$ est strictement croissante. Quand $x$ tend vers $-\infty$, $1+5e^{-x}$ tend vers $+\infty$, donc $f(x)$ tend vers $0$. Sa limite en $+\infty$ vaut $6$.

$$
\begin{array}{c|ccc}
x & -\infty & & +\infty \\
\hline
f'(x) & & + & \\
\hline
f(x) & 0 & \nearrow & 6
\end{array}
$$

### Q24

**4.a — Convexité et point d’inflexion**

#### Solution

Dans l’expression donnée de $f''(x)$, le facteur $\frac{30e^{-x}}{(1+5e^{-x})^3}$ est strictement positif. Le signe de $f''(x)$ est celui de $5e^{-x}-1$. Ce facteur s’annule pour $x=\ln 5$ et décroît strictement puisque $e^{-x}$ décroît strictement. Il est donc positif avant $\ln 5$ et négatif après.

**La fonction $f$ est convexe sur $]-\infty,\ln 5]$ et concave sur $[\ln 5,+\infty[$.** Comme $f''$ change de signe en $\ln 5$ et que $f(\ln 5)=3$, **le point $A(\ln 5,3)$ est un point d’inflexion**.

### Q25

**4.b — Position par rapport à la tangente**

#### Solution

On calcule $f(0)=1$ et $f'(0)=\frac56$. La tangente à $\mathcal C_f$ au point d’abscisse $0$ a donc pour équation $y=1+\frac56x$. La fonction $f$ est convexe sur $]-\infty,\ln 5]$, qui contient $0$. Sur cet intervalle, la courbe est au-dessus de cette tangente. Ainsi, pour tout $x\in]-\infty,\ln 5]$,

$$
\boxed{f(x)\ge\frac56x+1}
$$

### Q26

**5.a — Choix d’une primitive**

#### Solution

Comme $e^x+5$ est strictement positif, on peut dériver $F_k$ sur $\mathbb R$.

$$
F_k'(x)=\frac{k e^x}{e^x+5}
$$

En multipliant le numérateur et le dénominateur de l’expression de $f(x)$ par $e^x$, on obtient

$$
f(x)=\frac{6e^x}{e^x+5}
$$

Le facteur $\frac{e^x}{e^x+5}$ ne s’annule pas. Ainsi, $F_k$ est une primitive de $f$ si et seulement si **$k=6$**.

### Q27

**5.b — Aire du domaine**

#### Solution

La fonction $f$ est positive sur $[0,\ln 5]$. L’aire demandée est donc l’intégrale de $f$ entre ces deux bornes.

$$
\mathcal A=\int_0^{\ln 5} f(x)\,dx
$$

Avec la primitive $F_6$, l’intégrale vaut $F_6(\ln 5)-F_6(0)$, d’où

$$
\mathcal A=6\ln(10)-6\ln(6)
$$

En unités d’aire, il vient

$$
\boxed{\mathcal A=6\ln\left(\frac53\right)}
$$

## Partie B

### Q28

**1 — Vérification de l’équation différentielle $(E)$**

#### Solution

Pour tout réel $x$, on a

$$
f(x)-\frac16f(x)^2=\frac{6(1+5e^{-x})-6}{(1+5e^{-x})^2}
$$

Le numérateur se réduit à $30e^{-x}$, donc le quotient vaut $f'(x)$ d’après la partie A. La fonction étant dérivable sur $\mathbb R$, **$f$ est solution de $(E)$**.

### Q29

**2 — Résolution de l’équation linéaire**

#### Solution

La fonction constante $\frac16$ est une solution de $y'=-y+\frac16$. En posant $z=y-\frac16$, on obtient l’équation équivalente $z'=-z$, dont les solutions sont les fonctions $x\mapsto C e^{-x}$ pour $C\in\mathbb R$. Les solutions cherchées sont donc les fonctions

$$
\boxed{y(x)=\frac16+C e^{-x}}
$$

où $C$ parcourt $\mathbb R$.

### Q30

**3.a — Passage de $h$ à $g$**

#### Solution

Comme $g$ ne s’annule pas et que $h=\frac1g$, la dérivation de l’inverse donne $h'=-\frac{g'}{g^2}$. Si $h$ vérifie l’équation linéaire, alors, pour tout réel $x$,

$$
-\frac{g'(x)}{g(x)^2}=-\frac{1}{g(x)}+\frac16
$$

On multiplie cette égalité par $-g(x)^2$.

$$
\boxed{g'(x)=g(x)-\frac16g(x)^2}
$$

Ainsi, $g$ est solution de $(E)$.

### Q31

**3.b — Vérification pour la famille $(g_m)$**

#### Solution

Pour $m\ge 0$, le dénominateur $1+6me^{-x}$ est supérieur ou égal à $1$. La fonction $g_m$ est donc dérivable sur $\mathbb R$ et ne s’annule pas. Son inverse vérifie

$$
\frac{1}{g_m(x)}=\frac16+me^{-x}
$$

C’est une solution de l’équation linéaire de la question 2, avec $C=m$. Par la question 3.a, **$g_m$ est solution de $(E)$ pour tout $m\ge0$**.

## Exercice 4 (5 points)

### Q32

**Affirmation 1 — Seuil renvoyé par le script**

#### Solution

Le script part de $u_0=7$ et calcule les termes de la suite définie par $u_{n+1}=1{,}05u_n+3$. Il renvoie le premier rang où $u_n\ge100$. On a

$$
u_{n+1}+60=1{,}05(u_n+60)
$$

La suite $(u_n+60)$ est géométrique de premier terme $67$ et de raison $1{,}05$. Ainsi,

$$
u_n=67(1{,}05)^n-60
$$

La suite $(u_n)$ est strictement croissante. On calcule

$$
u_{17}\approx93{,}57
$$

$$
u_{18}\approx101{,}24
$$

Le premier rang où le seuil est atteint est $18$. **L’affirmation 1 est vraie.**

### Q33

**Affirmation 2 — Limite de la somme géométrique**

#### Solution

La somme $S_n$ contient les $n+1$ premiers termes d’une suite géométrique de premier terme $1$ et de raison $\frac15$.

$$
S_n=\frac{1-(\frac15)^{n+1}}{1-\frac15}
$$

Puisque la raison est comprise strictement entre $0$ et $1$, la puissance au numérateur tend vers $0$. On en déduit

$$
\boxed{\lim_{n\to+\infty}S_n=\frac54}
$$

**L’affirmation 2 est vraie.**

### Q34

**Affirmation 3 — Nombre de binômes**

#### Solution

Un binôme est un ensemble de deux élèves. En choisissant successivement deux élèves distincts, chaque binôme est compté deux fois. Le nombre de binômes est

$$
\binom{30}{2}=\frac{30\times29}{2}
$$

Il y a **$435$ binômes**. **L’affirmation 3 est fausse.**

### Q35

**Affirmation 4 — Existence et unicité d’une solution**

#### Solution

La fonction $f$ est continue sur $[1,+\infty[$ et sa dérivée vérifie

$$
f'(x)=\ln x\,(\ln x+2)
$$

Pour $x>1$, les deux facteurs sont strictement positifs. Ainsi, $f$ est strictement croissante sur $[1,+\infty[$. On a $f(1)=0$ et $f(e)=e$, donc $1$ est strictement compris entre ces deux valeurs. Par le théorème des valeurs intermédiaires, l’équation $f(x)=1$ admet une solution dans $]1,e[$. La stricte croissance assure son unicité sur $[1,+\infty[$. **L’affirmation 4 est vraie.**

### Q36

**Affirmation 5 — Calcul d’une intégrale**

#### Solution

On note $I=\int_0^1 xe^{-x}\,dx$. Par intégration par parties, en dérivant $x$ et en prenant $-e^{-x}$ comme primitive de $e^{-x}$, on obtient

$$
I=\left[-xe^{-x}\right]_0^1+\int_0^1 e^{-x}\,dx
$$

$$
I=-e^{-1}+(1-e^{-1})
$$

$$
\boxed{I=\frac{e-2}{e}}
$$

**L’affirmation 5 est vraie.**

## Bilan

Dans le calcul du volume, une première hauteur est perpendiculaire à un côté du triangle et la seconde est perpendiculaire au plan de la base. Les récurrences affines des exercices 2 et 4 et l’équation différentielle linéaire de l’exercice 3 se simplifient toutes en soustrayant une valeur d’équilibre. La dérivée de la partie A de l’exercice 3 fournit à la fois les variations, la pente d’une tangente et la vérification de l’équation différentielle de la partie B.

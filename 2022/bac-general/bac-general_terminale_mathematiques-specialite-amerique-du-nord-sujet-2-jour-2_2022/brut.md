# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord sujet 2, jour 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0ee227522bdef8b4104152e817ce2f371192d33e#diff-f687130964dc02d2f0d02d51ceb9c932776287cc85fcdacaef5d6acb5612a4da) |

## Présentation du sujet

L’épreuve 22-MATJ2AN1 dure quatre heures. Le candidat choisit trois exercices parmi les quatre proposés. Chaque exercice est sur 7 points et le total est ramené sur 20. La calculatrice en mode examen et la calculatrice sans mémoire de type collège sont autorisées.

Les quatre exercices portent sur une suite de probabilités liée à la location de vélos, l’étude de la convexité d’un profil de toboggan, la géométrie d’une installation dans l’espace et un QCM sur le logarithme népérien et la loi binomiale.

## Exercice 1

### Q1

#### Solution

Le premier matin, les événements $A_1$ et $B_1$ sont équiprobables. Chaque matin, le vélo se trouve à l’un des deux points, donc les deux poids issus d’un même nœud ont pour somme $1$.

```text
Départ
├── 0,5 → A_1
│   ├── 0,84 → A_2
│   └── 0,16 → B_2
└── 0,5 → B_1
    ├── 0,24 → A_2
    └── 0,76 → B_2
```

### Q2.a

#### Solution

Les événements $A_1$ et $B_1$ forment une partition. La formule des probabilités totales donne

$$
\begin{aligned}
a_2 &= \mathbb P(A_1)\mathbb P(A_2\mid A_1)+\mathbb P(B_1)\mathbb P(A_2\mid B_1) \\
    &= 0{,}5\times0{,}84+0{,}5\times0{,}24 \\
    &= \boxed{0{,}54}.
\end{aligned}
$$

### Q2.b

#### Solution

La probabilité du chemin passant par $B_1$ puis $A_2$ vaut $0{,}5\times0{,}24$. Ainsi,

$$
\begin{aligned}
\mathbb P(B_1\mid A_2) &= \frac{\mathbb P(B_1\cap A_2)}{\mathbb P(A_2)} \\
                      &= \frac{0{,}5\times0{,}24}{0{,}54} \\
                      &= \frac29 \\
                      &\approx \boxed{0{,}222}.
\end{aligned}
$$

### Q3.a

#### Solution

Pour tout $n\geqslant 1$, le vélo est en A ou en B le $n$-ième matin. Le poids de la branche qui mène à $B_n$ est donc $1-a_n$. Les probabilités de transition restent celles de l’énoncé.

```text
Départ
├── a_n → A_n
│   ├── 0,84 → A_(n+1)
│   └── 0,16 → B_(n+1)
└── 1 − a_n → B_n
    ├── 0,24 → A_(n+1)
    └── 0,76 → B_(n+1)
```

### Q3.b

#### Solution

On applique la formule des probabilités totales à $A_{n+1}$ avec la partition formée par $A_n$ et $B_n$.

$$
\begin{aligned}
a_{n+1} &= a_n\mathbb P(A_{n+1}\mid A_n)+(1-a_n)\mathbb P(A_{n+1}\mid B_n) \\
        &= 0{,}84a_n+0{,}24(1-a_n) \\
        &= \boxed{0{,}6a_n+0{,}24}.
\end{aligned}
$$

### Q4

#### Solution

Au rang $1$, l’expression proposée donne $0{,}6-0{,}1\times 0{,}6^0$, soit $0{,}5$, qui est bien $a_1$.

Supposons que $a_n=0{,}6-0{,}1\times0{,}6^{n-1}$ pour un entier $n\geqslant1$. Alors

$$
\begin{aligned}
a_{n+1} &= 0{,}6\left(0{,}6-0{,}1\times0{,}6^{n-1}\right)+0{,}24 \\
        &= 0{,}6-0{,}1\times0{,}6^n.
\end{aligned}
$$

La propriété est donc héréditaire. Par récurrence, pour tout entier $n\geqslant1$,

$$
\boxed{a_n=0{,}6-0{,}1\times0{,}6^{n-1}}.
$$

### Q5

#### Solution

La raison $0{,}6$ appartient à $]0\,;1[$, donc $0{,}6^{n-1}$ tend vers $0$. Par conséquent,

$$
\boxed{\lim_{n\to+\infty}a_n=0{,}6}.
$$

À long terme, **la probabilité que le vélo choisi se trouve au point A à l’ouverture tend vers 60 %**.

### Q6

#### Solution

L’inégalité $a_n\geqslant 0{,}599$ équivaut à

$$
0{,}6^{n-1}\leqslant 0{,}01.
$$

On prend le logarithme népérien, puis on divise par $\ln(0{,}6)$, qui est négatif. On obtient

$$
n-1\geqslant \frac{\ln(0{,}01)}{\ln(0{,}6)}.
$$

Le quotient vaut environ $9{,}015$. Le plus petit rang est donc $\boxed{11}$. **À partir du onzième matin**, la probabilité que le vélo se trouve au point A atteint ou dépasse 59,9 %.

## Exercice 2 — Partie A

### Q1

#### Solution

La fonction $p$ est dérivable sur $[-3\,;4]$ et

$$
\begin{aligned}
p'(x) &= 3x^2-6x+5 \\
      &= 3(x-1)^2+2.
\end{aligned}
$$

Le carré étant positif ou nul, $p'(x)$ est strictement positif. **La fonction $p$ est strictement croissante sur $[-3\,;4]$.**

### Q2

#### Solution

Le polynôme $p$ est continu sur $[-3\,;4]$. Comme $p(-3)=-68$ et $p(4)=37$, le théorème des valeurs intermédiaires assure l’existence d’une racine dans $]-3\,;4[$.

La croissance stricte de $p$ assure que **cette racine $\alpha$ est unique**.

### Q3

#### Solution

On obtient $p(-0{,}18)=-0{,}003032$ et $p(-0{,}17)=0{,}058387$. Comme $p$ est strictement croissante et s’annule en $\alpha$, on a $\alpha\in ]-0{,}18\,;-0{,}17[$. Au dixième près,

$$
\boxed{\alpha\approx -0{,}2}.
$$

### Q4

#### Solution

La croissance stricte de $p$ et l’égalité $p(\alpha)=0$ donnent le tableau suivant.

| $x$ | $[-3\,;\alpha[$ | $\alpha$ | $]\alpha\,;4]$ |
| --- | --- | --- | --- |
| Signe de $p(x)$ | $-$ | $0$ | $+$ |

## Exercice 2 — Partie B

### Q1.a

#### Solution

Le dénominateur $1+x^2$ est strictement positif. La dérivée du quotient est

$$
\begin{aligned}
f'(x) &= \frac{\mathrm e^x(1+x^2)-2x\mathrm e^x}{(1+x^2)^2} \\
      &= \boxed{\frac{\mathrm e^x(x-1)^2}{(1+x^2)^2}}.
\end{aligned}
$$

### Q1.b

#### Solution

Le facteur $(x-1)^2$ donne $f'(1)=0$. La tangente à $\mathcal C_f$ au point d’abscisse $1$ est donc horizontale et son équation est

$$
\boxed{y=\frac{\mathrm e}{2}}.
$$

### Q2.a

#### Solution

De gauche à droite, la pente semble d’abord augmenter, puis diminuer à l’approche du replat, puis augmenter de nouveau après celui-ci. La courbe semble passer de convexe à concave près de l’origine, puis redevenir convexe au voisinage du replat. **Le graphique suggère deux points d’inflexion et le toboggan semble assurer de bonnes sensations.**

### Q2.b

#### Solution

L’exponentielle et le dénominateur de $f''$ sont strictement positifs. Le signe de $f''(x)$ est donc celui de $p(x)(x-1)$. Comme $\alpha$ est inférieur à $1$, on obtient

| $x$ | $[-3\,;\alpha[$ | $\alpha$ | $]\alpha\,;1[$ | $1$ | $]1\,;4]$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $f''(x)$ | $+$ | $0$ | $-$ | $0$ | $+$ |

La convexité change aux abscisses $\alpha$ et $1$. **Le profil possède exactement deux points d’inflexion et satisfait le critère des concepteurs.**

## Exercice 3

### Q1.a

#### Solution

Les coordonnées des deux vecteurs sont

$$
\overrightarrow{AR}=\begin{pmatrix}0\\3\\2\end{pmatrix}.
$$

$$
\overrightarrow{AT}=\begin{pmatrix}-3\\0\\2\end{pmatrix}.
$$

Dans le repère orthonormé, les deux côtés ont pour longueur $\sqrt{3^2+2^2}$, soit $\sqrt{13}\,\mathrm m$. **Le triangle $ART$ est isocèle en $A$.**

### Q1.b

#### Solution

Le repère étant orthonormé,

$$
\begin{aligned}
\overrightarrow{AR}\cdot\overrightarrow{AT} &= 0\times(-3)+3\times 0+2\times2 \\
                                           &= \boxed{4}.
\end{aligned}
$$

### Q1.c

#### Solution

Par la formule du produit scalaire,

$$
\begin{aligned}
\cos\bigl(\widehat{RAT}\bigr) &= \frac{\overrightarrow{AR}\cdot\overrightarrow{AT}}{AR\times AT} \\
                             &= \frac{4}{13}.
\end{aligned}
$$

L’angle vaut $\arccos(4/13)$, soit **$72{,}1^\circ$** au dixième de degré près.

### Q2.a

#### Solution

Avec $\vec n=\begin{pmatrix}2\\-2\\3\end{pmatrix}$, les produits scalaires donnent

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AR} &= 2\times0-2\times3+3\times2 \\
                               &= 0.
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AT} &= 2\times(-3)-2\times0+3\times2 \\
                               &= 0.
\end{aligned}
$$

Les vecteurs $\overrightarrow{AR}$ et $\overrightarrow{AT}$ sont non colinéaires, car le premier est non nul et seul le second a une première coordonnée non nulle. **Le vecteur non nul $\vec n$ est donc normal au plan $(ART)$.**

### Q2.b

#### Solution

Le plan de vecteur normal $\vec n$ passant par $A$ a pour équation $2(x-6)-2y+3(z-2)=0$. En développant, on obtient

$$
\boxed{2x-2y+3z-18=0}.
$$

### Q3.a

#### Solution

La droite $\Delta$ passe par $S(3,\frac52,0)$ et est dirigée par le vecteur normal $\vec n$. Elle est formée des points $M$ tels que $\overrightarrow{SM}=k\vec n$ pour un réel $k$.

L’identification des coordonnées donne le système proposé.

$$
\begin{cases}
x=3+2k \\
y=\dfrac52-2k \\
z=3k
\end{cases}
$$

### Q3.b

#### Solution

En substituant les coordonnées d’un point de $\Delta$ dans l’équation du plan, on obtient

$$
2(3+2k)-2\left(\frac52-2k\right)+3(3k)-18=0.
$$

Cette équation se réduit à $17k-17=0$, d’unique solution $k=1$. En reportant cette valeur dans la représentation de $\Delta$, on trouve

$$
\boxed{L\left(5,\frac12,3\right)}.
$$

### Q4.a

#### Solution

On a $D(0,8,0)$, $E(0,0,4)$ et $H(0,8,4)$. Le milieu de $[EH]$ est donc $K(0,4,4)$.

Pour le point $N(0,8-4t,4t)$, la différence des coordonnées de $N$ et de $D$ donne

$$
\overrightarrow{DN}=t\begin{pmatrix}0\\-4\\4\end{pmatrix}.
$$

Ainsi, $\overrightarrow{DN}=t\overrightarrow{DK}$. Lorsque $t$ parcourt $[0\,;1]$, **$N$ parcourt le segment $[DK]$**.

### Q4.b

#### Solution

Les vecteurs $\overrightarrow{SL}$ et $\overrightarrow{SN}$ ont pour coordonnées respectives $(2,-2,3)$ et $(-3,\frac{11}{2}-4t,4t)$. Les rayons sont perpendiculaires si et seulement si leur produit scalaire est nul. Or

$$
\begin{aligned}
\overrightarrow{SL}\cdot\overrightarrow{SN} &= 2\times(-3)-2\left(\frac{11}{2}-4t\right)+3\times4t \\
                                           &= 20t-17.
\end{aligned}
$$

L’unique solution est $t=\frac{17}{20}$, qui appartient à $[0\,;1]$. Le point cherché est donc

$$
\boxed{N\left(0,\frac{23}{5},\frac{17}{5}\right)}.
$$

## Exercice 4

### Q1

#### Solution

**Réponse d).** La somme de $\ln(9)$ et $\ln(1/9)$ est nulle. Comme $\sqrt{3}/3=3^{-1/2}$, il reste

$$
a=-\frac12\ln(3).
$$

### Q2

#### Solution

**Réponse c).** L’équation est définie pour $x>10$. Sur ce domaine, elle équivaut à $x(x-10)=21$, puis à $(x-5)^2=46$. Parmi les deux valeurs $5-\sqrt{46}$ et $5+\sqrt{46}$, seule la seconde appartient au domaine.

### Q3

#### Solution

**Réponse d).** En dérivant le produit, on obtient

$$
f'(x)=x(2\ln x-1).
$$

Comme $\ln(\sqrt{\mathrm e})=\tfrac12$, la dérivée s’annule en $\sqrt{\mathrm e}$. L’ordonnée du point de contact est $f(\sqrt{\mathrm e})=\mathrm e(-1+\tfrac12)$, soit $-\mathrm e/2$. La tangente a donc pour équation

$$
y=-\frac{\mathrm e}{2}.
$$

### Q4

#### Solution

**Réponse b).** Les cinq tirages avec remise sont indépendants. La probabilité de tirer jaune à chaque tirage est $20/50$, soit $0{,}4$. Le nombre $X$ de jetons jaunes tirés suit donc la loi binomiale de paramètres $5$ et $0{,}4$.

$$
\begin{aligned}
\mathbb P(X=2) &= \binom52 (0{,}4)^2(0{,}6)^3 \\
               &= 0{,}3456 \\
               &\approx 0{,}346.
\end{aligned}
$$

### Q5

#### Solution

**Réponse d).** Si $X$ désigne le nombre de jetons jaunes, l’événement contraire de « au moins un jaune » est « cinq bleus ». Les cinq tirages sont indépendants et la probabilité d’un bleu est $30/50$.

$$
\begin{aligned}
\mathbb P(X\geqslant 1) &= 1-(0{,}6)^5 \\
                       &= 0{,}92224 \\
                       &\approx 0{,}922.
\end{aligned}
$$

### Q6

#### Solution

**Réponse c).** Les cinq tirages avec remise sont indépendants, avec une probabilité de succès égale à $20/50$. Le nombre $X$ de jetons jaunes suit donc la loi binomiale $\mathcal B(5,0{,}4)$. Le nombre moyen de jaunes par série est donné par l’espérance de $X$.

$$
\begin{aligned}
\mathbb E(X) &= 5\times0{,}4 \\
             &= 2.
\end{aligned}
$$

## Bilan

La formule des probabilités totales donne une récurrence. L’expression explicite de la suite permet de déterminer le premier matin où le seuil est atteint. Le signe de la dérivée seconde précise les changements de convexité observés sur le profil. En géométrie, le vecteur normal fournit à la fois l’équation du plan et la direction de la droite perpendiculaire. Le QCM mobilise les conditions d’existence des logarithmes et les calculs de probabilité et d’espérance d’une loi binomiale.

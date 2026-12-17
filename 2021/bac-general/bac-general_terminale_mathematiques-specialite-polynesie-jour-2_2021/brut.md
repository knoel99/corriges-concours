# Bac général Terminale — Mathématiques (spécialité) — Polynésie, jour 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/998f770af1cb366e1ba6bd53091c19ea48d29ac9#diff-7fea150e4974c443626a591fbe802d35a47a505f77cae8e3e14d08c35566b5e4) |

## Présentation du sujet

L’épreuve dure quatre heures. L’exercice 1 porte sur une suite et son interprétation démographique, l’exercice 2 sur les probabilités d’un test et l’exercice 3 sur le volume d’une pyramide dans un cube. Les trois exercices sont obligatoires. Le candidat indique ensuite lequel des exercices A (exponentielle, équations différentielles et convexité) ou B (logarithme et optimisation) il traite. Chaque exercice vaut cinq points. Les deux options sont corrigées ci-dessous.

## Exercice 1 — Commun à tous les candidats (5 points)

### Q1

#### Solution

La relation de récurrence donne

$$
u_1=0{,}95\times 10\,000+200
$$

$$
\boxed{u_1=9\,700}
$$

Au rang suivant,

$$
u_2=0{,}95\times 9\,700+200
$$

$$
\boxed{u_2=9\,415}
$$

### Q2

#### Solution

**a.** Au rang $0$, la valeur initiale $10\,000$ est strictement supérieure à $4\,000$. Supposons qu’à un rang $n$ on ait $u_n>4\,000$. Puisque $0{,}95$ est positif, la relation de récurrence entraîne

$$
u_{n+1}>0{,}95\times 4\,000+200
$$

Or $0{,}95\times4\,000+200$ vaut $4\,000$. L’inégalité est donc vraie au rang $n+1$. Par récurrence,

$$
\boxed{u_n>4\,000\quad\text{pour tout }n\in\mathbb N}
$$

**b.** La suite est décroissante d’après l’énoncé et minorée par $4\,000$ d’après la question précédente. **Elle converge.**

### Q3

#### Solution

**a.** Par définition de $v_n$,

$$
v_0=10\,000-4\,000
$$

$$
\boxed{v_0=6\,000}
$$

**b.** Pour tout entier naturel $n$,

$$
v_{n+1}=0{,}95u_n+200-4\,000
$$

$$
v_{n+1}=0{,}95(u_n-4\,000)
$$

On a donc $v_{n+1}=0{,}95v_n$. **La suite $(v_n)$ est géométrique de raison $0{,}95$.**

**c.** Il en résulte $v_n=6\,000\times 0{,}95^n$. En revenant à $u_n$, on obtient, pour tout $n\in\mathbb N$,

$$
\boxed{u_n=4\,000+6\,000\times0{,}95^n}
$$

**d.** La raison $0{,}95$ est strictement comprise entre $0$ et $1$. Ainsi $0{,}95^n$ tend vers $0$ et

$$
\boxed{\lim_{n\to+\infty}u_n=4\,000}
$$

### Q4

#### Solution

Le modèle donne $u_n$ individus à la fin de l’année $2020+n$. La baisse de début d’année multiplie cet effectif par $0{,}95$, puis la réintroduction ajoute $200$ individus. L’effectif reste supérieur à $4\,000$ en fin d’année et à $3\,800$ juste après chaque baisse. La limite de $4\,000$ est inférieure à la moitié de l’effectif initial, qui vaut $5\,000$. L’effectif passe donc sous $5\,000$ à partir d’un certain rang. La perte à long terme est de $6\,000$ individus, soit $60\,\%$ de l’effectif initial.

**L’affirmation est justifiée dans le cadre du modèle.**

## Exercice 2 — Commun à tous les candidats (5 points)

### Q1

#### Solution

L’événement $\overline M$ signifie que la personne est saine et $\overline T$ que son test est négatif. Les probabilités des branches issues d’un même nœud ont pour somme $1$.

```text
Départ
├── M (0,07)
│   ├── T (0,80)
│   └── non T (0,20)
└── non M (0,93)
    ├── T (0,01)
    └── non T (0,99)
```

### Q2

#### Solution

**a.** La probabilité du chemin passant par $M$ puis $T$ est

$$
P(M\cap T)=P(M)P(T\mid M)
$$

$$
P(M\cap T)=0{,}07\times 0{,}80
$$

$$
\boxed{P(M\cap T)=0{,}056}
$$

**b.** D’après la formule des probabilités totales,

$$
P(T)=P(M\cap T)+P(\overline M\cap T)
$$

$$
P(T)=0{,}056+0{,}93\times0{,}01
$$

$$
\boxed{P(T)=0{,}0653}
$$

### Q3

#### Solution

Comme $P(T)$ est strictement positive, on a

$$
P(M\mid T)=\frac{P(M\cap T)}{P(T)}
$$

$$
P(M\mid T)=\frac{0{,}056}{0{,}0653}
$$

$$
\boxed{P(M\mid T)\approx 0{,}86}
$$

### Q4

#### Solution

**a.** Les dix tests sont assimilés à des épreuves de Bernoulli indépendantes, chacune de probabilité de succès $0{,}0653$, le succès étant un test positif. Puisque $X$ compte les succès,

$$
\boxed{X\sim\mathcal B(10\,;\,0{,}0653)}
$$

**b.** Pour $p=0{,}0653$, la loi binomiale donne

$$
P(X=2)=\binom{10}{2}p^2(1-p)^8
$$

$$
P(X=2)=45\times 0{,}0653^2\times 0{,}9347^8
$$

$$
\boxed{P(X=2)\approx 0{,}11}
$$

### Q5

#### Solution

Soit $X_n$ le nombre de tests positifs parmi $n$ personnes testées selon le même modèle de tirages indépendants. L’événement contraire de « au moins un test positif » est « tous les tests sont négatifs ». Par indépendance,

$$
P(X_n\geq 1)=1-0{,}9347^n
$$

La condition demandée équivaut à

$$
0{,}9347^n<0{,}01
$$

Par croissance du logarithme, elle équivaut à

$$
n\ln(0{,}9347)<\ln(0{,}01)
$$

La division par $\ln(0{,}9347)$, qui est négatif, donne

$$
n>\frac{\ln(0{,}01)}{\ln(0{,}9347)}
$$

Le quotient vaut environ $68{,}195$. **Le nombre minimal de personnes à tester est $69$.**

## Exercice 3 — Commun à tous les candidats (5 points)

### Q1

#### Solution

Les points B, D et E sont sur les axes du repère à une unité de A. Le point G est au-dessus de C et le point H au-dessus de D, chacun à une unité selon $\overrightarrow{AE}$. On lit les coordonnées suivantes.

$$
\begin{array}{c|c}
\text{Point} & \text{Coordonnées} \\ \hline
B & (1\,;\,0\,;\,0) \\
D & (0\,;\,1\,;\,0) \\
E & (0\,;\,0\,;\,1) \\
G & (1\,;\,1\,;\,1) \\
H & (0\,;\,1\,;\,1)
\end{array}
$$

### Q2

#### Solution

**a.** Les côtés du triangle sont des diagonales de faces carrées. Le segment $[EG]$ est dans la face EFGH, $[GD]$ dans DCGH et $[DE]$ dans ADHE. Le théorème de Pythagore donne une longueur de $\sqrt{1^2+1^2}$ pour chacune. **Le triangle $EGD$ est équilatéral de côté $\sqrt2$.**

**b.** En appliquant la formule de l’énoncé, on obtient

$$
\mathcal A_{EGD}=\frac{\sqrt3}{4}(\sqrt2)^2
$$

$$
\boxed{\mathcal A_{EGD}=\frac{\sqrt3}{2}}
$$

### Q3

#### Solution

Le vecteur $\overrightarrow{BH}$ a pour coordonnées $(-1\,;\,1\,;\,1)$. La relation de Chasles donne

$$
\overrightarrow{AM}=\overrightarrow{AB}+\frac13\overrightarrow{BH}
$$

En additionnant les coordonnées,

$$
\overrightarrow{AM}=
\begin{pmatrix}
1-\frac13\\
\frac13\\
\frac13
\end{pmatrix}
$$

**Le point $M$ a donc pour coordonnées $\left(\frac23\,;\,\frac13\,;\,\frac13\right)$.**

### Q4

#### Solution

**a.** En soustrayant les coordonnées des sommets, on obtient $\overrightarrow{EG}(1\,;\,1\,;\,0)$ et $\overrightarrow{ED}(0\,;\,1\,;\,-1)$. Les produits scalaires avec $\vec n$ sont

$$
\vec n\cdot\overrightarrow{EG}=-1+1+0
$$

$$
\vec n\cdot\overrightarrow{ED}=0+1-1
$$

Ces deux produits sont nuls. Les vecteurs $\overrightarrow{EG}$ et $\overrightarrow{ED}$ sont non colinéaires et dirigent le plan. **Ainsi, $\vec n$ est normal à $(EGD)$.**

**b.** Une équation du plan s’écrit $-x+y+z+d=0$. Le point $E(0\,;\,0\,;\,1)$ est dans ce plan, ce qui donne $1+d=0$. Ainsi, une équation cartésienne de $(EGD)$ est

$$
\boxed{-x+y+z-1=0}
$$

**c.** La droite $\mathcal D$ est orthogonale à $(EGD)$, donc $\vec n$ est un vecteur directeur. Comme elle passe par $M$, on obtient la représentation suivante pour $t\in\mathbb R$.

$$
\begin{cases}
x=\dfrac23-t\\
y=\dfrac13+t\\
z=\dfrac13+t
\end{cases}
$$

### Q5

#### Solution

**a.** Le pied $K$ de la hauteur est à l’intersection de $\mathcal D$ et du plan $(EGD)$. On substitue les coordonnées paramétrées dans l’équation du plan.

$$
-\left(\frac23-t\right)+\left(\frac13+t\right)+\left(\frac13+t\right)-1=0
$$

$$
3t-1=0
$$

On obtient $t=\frac13$. **Ainsi, $K$ a pour coordonnées $\left(\frac13\,;\,\frac23\,;\,\frac23\right)$.**

**b.** On a $\overrightarrow{MK}=\frac13\vec n$. La hauteur vaut donc

$$
MK=\frac13\sqrt{(-1)^2+1^2+1^2}
$$

$$
MK=\frac{\sqrt3}{3}
$$

Avec la base $EGD$ et la hauteur $MK$, le volume de la pyramide, exprimé en unités de volume, est

$$
V=\frac13\times\frac{\sqrt3}{2}\times\frac{\sqrt3}{3}
$$

$$
\boxed{V=\frac16}
$$

## Exercice A — Partie 1

### Q1

#### Solution

Le point $A$ appartient à la courbe, donc son ordonnée donne

$$
\boxed{f(0)=2}
$$

La dérivée en $0$ est le coefficient directeur de la tangente $(AB)$.

$$
f'(0)=\frac{y_B-y_A}{x_B-x_A}
$$

$$
f'(0)=\frac{0-2}{2-0}
$$

$$
\boxed{f'(0)=-1}
$$

### Q2

#### Solution

Sur le tracé, entre les abscisses $0$ et $3$, les pentes des tangentes paraissent augmenter quand on avance vers la droite. **La fonction $f$ semble convexe sur $[0\,;\,3]$.**

## Exercice A — Partie 2

### Q1

#### Solution

Les solutions de l’équation homogène $y'=-y$ sur $\mathbb R$ sont les fonctions de la forme

$$
\boxed{y(x)=C\mathrm{e}^{-x}}
$$

où $C$ est une constante réelle quelconque.

### Q2

#### Solution

Soit $y$ une solution de $(E)$. On soustrait les équations vérifiées par $y$ et $g$. La différence $h=y-g$ vérifie donc $h'=-h$. Réciproquement, en ajoutant à $g$ une solution de $(H)$, on obtient une solution de $(E)$. Toutes les solutions de $(E)$ sont données, pour $C\in\mathbb R$, par

$$
\boxed{y(x)=(x+C)\mathrm{e}^{-x}}
$$

### Q3

#### Solution

Dans l’expression générale, la valeur en $0$ est $C$. La condition $f(0)=2$ impose donc $C=2$. On obtient

$$
\boxed{f(x)=(x+2)\mathrm{e}^{-x}}
$$

## Exercice A — Partie 3

### Q1

#### Solution

**a.** La dérivée du produit s’écrit, pour tout réel $x$,

$$
f'(x)=\mathrm{e}^{-x}-(x+2)\mathrm{e}^{-x}
$$

$$
\boxed{f'(x)=(-x-1)\mathrm{e}^{-x}}
$$

**b.** L’exponentielle est strictement positive, donc $f'$ a le signe de $-x-1$. De plus,

$$
f(-1)=(-1+2)\mathrm{e}^{1}
$$

$$
f(-1)=\mathrm{e}
$$

$$
\begin{array}{c|ccccc}
x & -\infty & & -1 & & +\infty \\ \hline
\text{Signe de }f'(x) & & + & 0 & - & \\ \hline
\text{Variations de }f & & \nearrow & \mathrm{e} & \searrow &
\end{array}
$$

**Le maximum sur $\mathbb R$ vaut $\mathrm e$ et est atteint en $-1$.**

### Q2

#### Solution

**a.** Pour tout réel $x$,

$$
f''(x)=-\mathrm{e}^{-x}+(x+1)\mathrm{e}^{-x}
$$

$$
\boxed{f''(x)=x\mathrm{e}^{-x}}
$$

**b.** Pour $x\in[0\,;\,+\infty[$, le produit $x\mathrm{e}^{-x}$ est positif ou nul. **La fonction $f$ est donc convexe sur $[0\,;\,+\infty[$.**

## Exercice B — Partie 1 · Étude d’une fonction auxiliaire

### Q1

#### Solution

**a.** Pour tout $x\in[1\,;\,4]$, on dérive et on réduit au même dénominateur.

$$
f'(x)=-30+\frac{35}{x}
$$

$$
\boxed{f'(x)=\frac{35-30x}{x}}
$$

**b.** Le dénominateur est positif sur $[1\,;\,4]$. Le numérateur, affine de coefficient directeur négatif, s’annule en $\frac76$. On obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
x & 1 & & \frac76 & & 4 \\ \hline
\text{Signe de }f'(x) & & + & 0 & - &
\end{array}
$$

**c.** **La fonction $f$ est strictement croissante sur $\left[1\,;\,\frac76\right]$, puis strictement décroissante sur $\left[\frac76\,;\,4\right]$.**

### Q2

#### Solution

On a $f(1)=20$. La croissance de $f$ sur $\left[1\,;\,\frac76\right]$ assure que $f$ y est strictement positive. À l’autre extrémité,

$$
f(4)=-70+35\ln 4
$$

$$
f(4)\approx -21{,}480
$$

Le théorème des valeurs intermédiaires donne une solution sur $\left]\frac76\,;\,4\right[$, puisque $f$ est continue et prend des valeurs de signes opposés aux deux bornes. La stricte décroissance sur cet intervalle assure l’unicité. Comme $f(2{,}9147)>0$ et $f(2{,}9148)<0$, on obtient

$$
\boxed{\alpha\approx 2{,}915\ \text{à }10^{-3}\text{ près}}
$$

### Q3

#### Solution

La fonction $f$ est strictement positive sur $\left[1\,;\,\frac76\right]$. Sur $\left[\frac76\,;\,4\right]$, elle est strictement décroissante et s’annule en $\alpha$. D’où son tableau de signe.

$$
\begin{array}{c|ccccc}
x & 1 & & \alpha & & 4 \\ \hline
\text{Signe de }f(x) & & + & 0 & - &
\end{array}
$$

## Exercice B — Partie 2 · Optimisation

### Q1

#### Solution

Une vente de $2\,500$ litres correspond à $x=2{,}5$. Le bénéfice en milliers d’euros est

$$
B(2{,}5)=-15(2{,}5)^2+15(2{,}5)+35(2{,}5)\ln(2{,}5)
$$

On trouve $B(2{,}5)\approx23{,}925439$. Après conversion en euros et arrondi, **le bénéfice est d’environ $23\,925$ euros.**

### Q2

#### Solution

Pour tout $x\in[1\,;\,4]$, la dérivée du produit $x\ln x$ vaut $\ln x+x\frac1x$. Ainsi,

$$
B'(x)=-30x+15+35(\ln x+1)
$$

$$
B'(x)=-30x+50+35\ln x
$$

$$
\boxed{B'(x)=f(x)}
$$

### Q3

#### Solution

**a.** Le signe de $B'$ est celui de $f$. Le tableau de signe de la partie 1 montre que **$B$ est strictement croissante sur $[1\,;\,\alpha]$ et strictement décroissante sur $[\alpha\,;\,4]$.**

**b.** Le maximum de $B$ est atteint en $\alpha$ milliers de litres. La quantité correspondante est $1\,000\alpha$ litres, soit **$2\,915$ litres au litre près.**

## Bilan

La population modélisée tend vers $4\,000$ individus. Il faut tester au moins $69$ personnes pour dépasser $99\,\%$ de probabilité d’obtenir un résultat positif. La pyramide $GEDM$ a un volume de $\frac16$ unité de volume. Dans l’exercice A, la fonction atteint son maximum $\mathrm e$ en $-1$ et est convexe sur $[0\,;\,+\infty[$. Dans l’exercice B, la vente optimale est de $2\,915$ litres au litre près.

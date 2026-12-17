# Bac général Terminale — Mathématiques (spécialité) — Métropole, 10 septembre 2025, jour 2 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bd095bcb11cddb0268bd1f7d84559a6cb965302e#diff-b410ffc37ff4c78071db587a4f34e6bd51029e0a38d5674212714272412db167) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices obligatoires. L’exercice 1 (6 points) compare deux modèles probabilistes de la dominance d’El Niño, avec une loi binomiale puis une suite récurrente. L’exercice 2 (5 points) demande de justifier cinq réponses vrai ou faux. L’exercice 3 (4 points) étudie l’aire d’un rectangle et sa comparaison à un seuil en Python. L’exercice 4 (5 points) détermine un point équidistant de quatre points à l’aide de plans médiateurs.

## Exercice 1 · Partie A — Premier modèle

### Q1

#### Solution

Les dix années forment dix épreuves de Bernoulli indépendantes, chacune de probabilité de succès $0{,}4$, le succès étant une année où El Niño est dominant. La variable $X$ compte les succès, donc

$$
\boxed{X\sim\mathcal{B}(10\,;0{,}4)}
$$

### Q2

#### Solution

**a.** On choisit les deux années de dominance parmi les dix. Chaque choix correspond à deux succès et huit échecs.

$$
P(X=2)=\binom{10}{2}(0{,}4)^2(0{,}6)^8
$$

$$
\boxed{P(X=2)=0{,}120932352}
$$

**b.** Les événements correspondant à zéro, une ou deux années de dominance sont disjoints.

$$
P(X\leq 2)=\sum_{j=0}^{2}\binom{10}{j}(0{,}4)^j(0{,}6)^{10-j}
$$

$$
\boxed{P(X\leq 2)=0{,}1672897536}
$$

Sur une période de dix ans, la probabilité qu’El Niño soit dominant au plus deux années est donc d’environ **16,7 %**.

### Q3

#### Solution

L’espérance d’une variable binomiale de paramètres $n$ et $p$ vaut $np$. Le produit $10\times 0{,}4$ donne

$$
\boxed{E(X)=4}
$$

**Sur une période de dix ans, le modèle prévoit en moyenne quatre années où El Niño est dominant.**

## Exercice 1 · Partie B — Second modèle

### Q1

#### Solution

Les poids de deux branches issues d’un même nœud ont pour somme $1$. L’arbre complété se lit ainsi.

$$
\left\{
\begin{array}{rl}
\xrightarrow{p_n} E_n &
\left\{\begin{array}{l}
\xrightarrow{0{,}5} E_{n+1}\\
\xrightarrow{0{,}5} \overline{E_{n+1}}
\end{array}\right.\\[6pt]
\xrightarrow{1-p_n} \overline{E_n} &
\left\{\begin{array}{l}
\xrightarrow{0{,}3} E_{n+1}\\
\xrightarrow{0{,}7} \overline{E_{n+1}}
\end{array}\right.
\end{array}
\right.
$$

### Q2

#### Solution

En 2023, l’état $\overline{E_0}$ est certain. La transition de cet état vers $E_1$ a pour probabilité $0{,}3$. Ainsi, **$p_1=0{,}3$**.

### Q3

#### Solution

Les deux chemins menant à $E_{n+1}$ passent respectivement par $E_n$ et par $\overline{E_n}$. Leur poids vaut le produit des poids de leurs branches, avec une contribution nulle pour un état de probabilité nulle. En additionnant les deux poids, on obtient

$$
p_{n+1}=0{,}5p_n+0{,}3(1-p_n)
$$

$$
\boxed{p_{n+1}=0{,}2p_n+0{,}3}
$$

### Q4

#### Solution

**a.** Les premiers termes calculés par récurrence sont les suivants.

$$
\begin{array}{c|cccccc}
n & 0 & 1 & 2 & 3 & 4 & 5\\
\hline
p_n & 0 & 0{,}3 & 0{,}36 & 0{,}372 & 0{,}3744 & 0{,}37488
\end{array}
$$

On conjecture que **la suite est strictement croissante et tend vers $0{,}375$**.

**b.** Montrons la majoration stricte par récurrence. On a $p_0=0$, donc $p_0<\frac38$. Supposons que $p_n<\frac38$ pour un entier naturel $n$. Comme $0{,}2>0$,

$$
p_{n+1}<0{,}2\times\frac38+0{,}3
$$

Or $0{,}2\times\frac38+0{,}3=\frac38$. La récurrence donne $p_n<\frac38$ pour tout entier naturel $n$, d’où la majoration demandée **$p_n\leq\frac38$**.

**c.** La relation de récurrence donne

$$
p_{n+1}-p_n=0{,}8\left(\frac38-p_n\right)
$$

Cette différence est strictement positive d’après b. **La suite $(p_n)$ est strictement croissante.**

**d.** La suite est croissante et majorée par $\frac38$. **Elle converge.**

### Q5

#### Solution

**a.** En remplaçant $p_{n+1}$ par son expression, on obtient

$$
u_{n+1}=0{,}2p_n+0{,}3-\frac38
$$

Le terme constant vaut $-0{,}2\times\frac38$. Ainsi,

$$
\boxed{u_{n+1}=0{,}2u_n}
$$

**La suite $(u_n)$ est géométrique de raison $0{,}2$ et de premier terme $u_0=-\frac38$.**

**b.** La formule du terme général donne

$$
u_n=-\frac38(0{,}2)^n
$$

En ajoutant $\frac38$, on trouve

$$
\boxed{p_n=\frac38\bigl(1-(0{,}2)^n\bigr)}
$$

**c.** Comme $0<0{,}2<1$, la suite $((0{,}2)^n)$ tend vers $0$. Par conséquent,

$$
\boxed{\lim_{n\to+\infty}p_n=\frac38}
$$

**d.** Dans ce second modèle, plus l’année considérée est éloignée de 2023, plus la probabilité qu’El Niño soit dominant cette année-là se rapproche de **37,5 %**.

## Exercice 2

### Q1

#### Solution

Une paire de filles et une paire de garçons déterminent un groupe unique. Les deux paires sont choisies sans tenir compte de l’ordre. Le nombre de groupes est donc

$$
\binom{14}{2}\binom{10}{2}=4\,095
$$

**L’affirmation 1 est fausse.**

### Q2

#### Solution

Par dérivation,

$$
f'(x)=6\cos(2x+\pi)
$$

En $x=\frac\pi2$, l’argument du sinus et du cosinus vaut $2\pi$. La tangente passe donc par le point $\left(\frac\pi2\,;0\right)$ et a pour coefficient directeur $6$. Son équation est

$$
y=6x-3\pi
$$

**L’affirmation 2 est juste.**

### Q3

#### Solution

La dérivée du produit est, pour $x>0$,

$$
F'(x)=2\ln(x)+\frac{2x+1}{x}
$$

En $1$, on a $F'(1)=3$ et $f(1)=2$. La dérivée $F'$ diffère donc de $f$. **L’affirmation 3 est fausse.**

### Q4

#### Solution

La valeur initiale est bien $g(0)=65$. La dérivée vaut $g'(t)=2{,}7e^{0{,}06t}$, d’où

$$
g'(t)+0{,}06g(t)=5{,}4e^{0{,}06t}+1{,}2
$$

Cette expression est strictement supérieure à $1{,}2$. La fonction $g$ ne satisfait pas l’équation différentielle. **L’affirmation 4 est fausse.**

### Q5

#### Solution

Pour toute solution positive $y$ au sens de l’énoncé, l’équation s’écrit

$$
y'(x)=y(x)+3e^{0{,}4x}
$$

Le membre de droite est dérivable, donc $y$ est deux fois dérivable. En dérivant puis en remplaçant $y'$ à l’aide de l’équation, on obtient

$$
y''(x)=y(x)+4{,}2e^{0{,}4x}
$$

Cette expression est strictement positive par l’hypothèse sur $y$. Toute solution vérifiant cette hypothèse est convexe sur $\mathbb R$. **L’affirmation 5 est juste sous l’hypothèse de l’énoncé.**

En fait, **aucune solution de $(E_2)$ n’est positive sur tout $\mathbb R$**. Pour toute solution, posons $v(x)=y(x)+5e^{0{,}4x}$. L’équation donne $v'=v$, donc $v(x)=Ce^x$ pour une constante réelle $C$. Ainsi,

$$
\frac{y(x)}{e^{0{,}4x}}=Ce^{0{,}6x}-5
$$

Ce quotient tend vers $-5$ quand $x$ tend vers $-\infty$. Son dénominateur étant positif, $y(x)$ est alors strictement négatif pour tout $x$ suffisamment petit.

## Exercice 3 · Partie A

### Q1

#### Solution

On factorise le trinôme.

$$
-x^2+7x+8=(8-x)(x+1)
$$

Le produit est positif entre $-1$ et $8$, nul aux bornes et négatif à l’extérieur. **L’ensemble des solutions est $[-1\,;8]$.**

### Q2

#### Solution

Sur $]0\,;8]$, la question précédente donne

$$
-x^2+7x+9\geq 1
$$

Le logarithme est croissant et $\ln(1)=0$. Comme $10/x$ est strictement positif sur cet intervalle, **$f(x)\geq 0$ pour tout $x\in]0\,;8]$**.

### Q3

#### Solution

La courbe **se situe au-dessus de l’axe des abscisses** pour $0<x<8$, car l’argument du logarithme y est strictement supérieur à $1$. Elle rencontre l’axe en $(8\,;0)$, puisque cet argument vaut $1$ en $8$.

## Exercice 3 · Partie B

### Q1

#### Solution

Le projeté $N$ conserve l’abscisse de $M$ et le projeté $P$ conserve son ordonnée. Les points sont **$N(x\,;0)$ et $P(0\,;f(x))$**.

### Q2

#### Solution

Les longueurs $ON$ et $OP$ valent respectivement $x$ et $f(x)$, qui sont toutes deux positives ou nulles. En multipliant ces longueurs et en simplifiant par $x$, on obtient

$$
\boxed{A(x)=10\ln(-x^2+7x+9)}
$$

En $x=8$, le rectangle est aplati et cette formule donne bien une aire nulle.

### Q3

#### Solution

La forme canonique du trinôme est

$$
-x^2+7x+9=\frac{85}{4}-\left(x-\frac72\right)^2
$$

Il atteint son maximum unique en $x=\frac72$, qui appartient à $]0\,;8]$. Comme le logarithme est strictement croissant, l’aire est maximale à cette même abscisse. **La position cherchée est $M\left(\frac72\,;\frac{20}{7}\ln\left(\frac{85}{4}\right)\right)$**. L’aire maximale vaut $10\ln\left(\frac{85}{4}\right)$.

## Exercice 3 · Partie C

### Q1

#### Solution

L’algorithme doit avancer tant que l’aire dépasse $k$, puis renvoyer l’abscisse atteinte. Voici le programme complété aux lignes 8 et 10.

```python
from math import *

def A(x):
    return 10*log(-1 * x**2 + 7*x + 9)

def pluspetitevaleur(k):
    x = 3.5
    while A(x) > k:
        x = x + 0.1
    return x
```

Ce balayage suppose des dixièmes exacts. En Python, le cumul des erreurs d’arrondi peut faire dépasser $8$ pour $k=10^{-14}$. Pour éviter ce décalage, on peut utiliser `while A(round(x, 1)) > k:` à la ligne 8 et `return round(x, 1)` à la ligne 10.

### Q2

#### Solution

D’après la forme canonique, le trinôme décroît strictement sur $[3{,}5\,;8]$. L’aire décroît donc strictement sur cet intervalle. On calcule

$$
A(4{,}5)\approx 30{,}0815
$$

$$
A(4{,}6)\approx 29{,}9773
$$

Le seuil de $30$ est encore dépassé en $4{,}5$ et il est franchi au pas suivant. **La fonction renvoie $4{,}6$ au dixième.**

### Q3

#### Solution

À l’initialisation,

$$
A(3{,}5)\approx 30{,}5636
$$

Cette aire est déjà inférieure à $35$. La condition de la boucle est fausse dès le départ. **La fonction renvoie $3{,}5$ sans exécuter le corps de la boucle.**

## Exercice 4

### Q1

#### Solution

**a.** On calcule les vecteurs

$$
\overrightarrow{AB}=\begin{pmatrix}-5\\2\\-5\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}-4\\5\\2\end{pmatrix}
$$

Tout multiple de $\overrightarrow{AB}$ a sa première et sa troisième coordonnées égales. Ce n’est pas le cas de $\overrightarrow{AC}$. Ces vecteurs ne sont donc pas colinéaires et **les points $A$, $B$ et $C$ ne sont pas alignés**.

**b.** En substituant les coordonnées de $D$ dans le membre de gauche de l’équation de $(ABC)$, on obtient

$$
29(-3)+30(-4)-17\times 6=-309
$$

Ce résultat diffère de $35$. Comme $A$, $B$ et $C$ déterminent le plan $(ABC)$, **les quatre points ne sont pas coplanaires**.

### Q2

#### Solution

**a.** En prenant la moyenne des coordonnées de $A$ et de $B$, on obtient le milieu **$I\left(\frac32\,;0\,;\frac12\right)$**.

**b.** Le plan $P_1$ passe par $I$ et admet $\overrightarrow{BA}$ pour vecteur normal. Une équation s’obtient donc par

$$
5\left(x-\frac32\right)-2y+5\left(z-\frac12\right)=0
$$

Après simplification, on obtient

$$
\boxed{5x-2y+5z=10}
$$

### Q3

#### Solution

**a.** Pour un point $M(x\,;y\,;z)$ dans le repère orthonormé,

$$
MC^2=x^2+(y-4)^2+(z-5)^2
$$

$$
MD^2=(x+3)^2+(y+4)^2+(z-6)^2
$$

En développant et en soustrayant, on trouve

$$
MC^2-MD^2=-6x-16y+2z-20
$$

L’appartenance à $P_2$ équivaut à l’égalité des distances $MC$ et $MD$. En annulant la différence des carrés, puis en divisant par $2$, on obtient

$$
\boxed{-3x-8y+z=10}
$$

**b.** On prend le vecteur normal $(5\,;-2\,;5)$ pour $P_1$ et le vecteur de coordonnées $(-3\,;-8\,;1)$ pour l’autre plan. Ces vecteurs ne sont pas colinéaires puisque la première et la troisième coordonnées coïncident pour le premier et diffèrent pour le second. **Les plans sont sécants suivant une droite.**

### Q4

#### Solution

Pour un point de $\Delta$ de paramètre $t$, les membres de gauche des équations des deux plans donnent

$$
5(-2-1{,}9t)-2t+5(4+2{,}3t)=10
$$

$$
-3(-2-1{,}9t)-8t+(4+2{,}3t)=10
$$

Ces égalités valent pour tout $t\in\mathbb R$. La droite $\Delta$ est donc incluse dans $P_1\cap P_2$. Cette intersection étant une droite, **$\Delta=P_1\cap P_2$**.

### Q5

#### Solution

En substituant les coordonnées du point de paramètre $t$ de $\Delta$ dans le membre de gauche de l’équation de $P_3$, on obtient

$$
8(-2-1{,}9t)-10t-4(4+2{,}3t)=-32-34{,}4t
$$

L’équation $-32-34{,}4t=-15$ admet une unique solution puisque le coefficient de $t$ est non nul.

$$
t=-\frac{85}{172}
$$

**La droite $\Delta$ coupe donc le plan $P_3$ en un unique point.**

### Q6

#### Solution

Soit $K$ le point d’intersection. Son appartenance aux trois plans médiateurs donne respectivement $KA=KB$, $KC=KD$ et $KA=KC$. Les quatre distances sont égales. Par l’unicité admise dans l’énoncé, $K$ est le point $H$. En reportant $t=-\frac{85}{172}$ dans la représentation paramétrique de $\Delta$, on trouve **$H\left(-\frac{365}{344}\,;-\frac{85}{172}\,;\frac{985}{344}\right)$**.

## Bilan

Le modèle binomial donne une espérance de quatre années de dominance d’El Niño sur dix. Dans le second modèle, la probabilité annuelle de dominance tend vers 37,5 % quand on s’éloigne de 2023. Les cinq affirmations de l’exercice 2 sont, dans l’ordre, fausse, juste, fausse, fausse et juste sous l’hypothèse donnée. L’aire du rectangle est maximale pour une abscisse de $3{,}5$ et le premier dixième qui vérifie le seuil de $30$ est $4{,}6$. Dans l’espace, trois égalités de distances obtenues par les plans médiateurs déterminent le point $H$.

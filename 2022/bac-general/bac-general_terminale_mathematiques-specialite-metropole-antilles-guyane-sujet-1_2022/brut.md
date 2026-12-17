# Bac général Terminale — Mathématiques (spécialité) — Métropole Antilles-Guyane sujet 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0e83e39a986fde5d5b0a8dc138beee520392e268#diff-749d9b7ee7691d440de274e8577ee2e472c6e9959ab4821b439c3512f4125280) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois exercices parmi les quatre proposés, chacun sur 7 points, puis le total est ramené sur 20. Les quatre exercices sont traités ci-dessous. Ils portent sur l’exponentielle et les suites, la géométrie dans l’espace, les probabilités et l’analyse de fonctions. Les repères Q1 à Q39 suivent l’ordre des sous-questions, dont la numérotation d’origine est indiquée sous chaque titre.

## Exercice 1 — Fonction exponentielle, suites

Les parties A et B sont indépendantes.

## Partie A — Étude du premier protocole

### Q1

**1.a — Dérivée de $f$**

#### Solution

Sur $[0\,;10]$, on dérive le produit de $3t$ par $\mathrm e^{1-0{,}5t}$. La dérivée de l’exposant vaut $-0{,}5$, d’où

$$
f'(t)=3\mathrm e^{1-0{,}5t}-1{,}5t\,\mathrm e^{1-0{,}5t}
$$

$$
\boxed{f'(t)=3(-0{,}5t+1)\mathrm e^{1-0{,}5t}}
$$

### Q2

**1.b — Tableau de variations**

#### Solution

Comme l’exponentielle est strictement positive, le signe de $f'(t)$ est celui de $1-0{,}5t$. Cette expression s’annule en $2$, est positive avant $2$ et négative après. On obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
t & 0 & & 2 & & 10 \\
\hline
f'(t) & & + & 0 & - & \\
\hline
f(t) & 0 & \nearrow & 6 & \searrow & 30\mathrm e^{-4}
\end{array}
$$

### Q3

**1.c — Quantité maximale**

#### Solution

Le tableau donne le maximum de $f$ en $t=2$.

$$
\boxed{f(2)=6\ \mathrm{mg}}
$$

La quantité est donc **maximale deux heures après la prise**.

### Q4

**2.a — Seuil sur l’intervalle $[0\,;2]$**

#### Solution

La fonction $f$ est continue et strictement croissante sur $[0\,;2]$. Ses valeurs aux bornes sont $0$ et $6$. Le théorème des valeurs intermédiaires donne l’existence d’un antécédent de $5$, et la stricte croissance garantit son unicité.

À la calculatrice, $f(1{,}022)<5$ et $f(1{,}023)>5$. Ainsi $\alpha$ est compris entre $1{,}022$ et $1{,}023$.

$$
\boxed{\alpha\approx 1{,}02}
$$

### Q5

**2.b — Durée d’efficacité**

#### Solution

La fonction croît jusqu’à $t=2$, puis décroît. À la montée, la quantité atteint $5$ mg au temps $\alpha$. À la descente, elle repasse sous le seuil après $\beta$. Le traitement est donc efficace sur $[\alpha\,;\beta]$.

La durée $d$ en minutes s’écrit

$$
d=60(\beta-\alpha)
$$

À la calculatrice, $f(3{,}462)>5$ et $f(3{,}463)<5$. Par décroissance, $\beta$ est compris entre $3{,}462$ et $3{,}463$. Avec l’encadrement de $\alpha$, on obtient

$$
d\in]146{,}34\,;146{,}46[
$$

**La durée d’efficacité, à la minute près, est de 146 minutes, soit 2 h 26 min.**

## Partie B — Étude du deuxième protocole

### Q6

**1 — Quantité après l’injection de la première heure**

#### Solution

Il reste $70\,\%$ de la dose initiale de $2$ mg avant l’injection de $1{,}8$ mg.

$$
u_1=0{,}7\times 2+1{,}8
$$

$$
\boxed{u_1=3{,}2\ \mathrm{mg}}
$$

### Q7

**2 — Relation de récurrence**

#### Solution

Il reste $0{,}7u_n$ mg à l’issue de l’heure qui suit l’injection de rang $n$. La dose suivante ajoute $1{,}8$ mg. Pour tout entier naturel $n$, on a donc

$$
\boxed{u_{n+1}=0{,}7u_n+1{,}8}
$$

### Q8

**3.a — Croissance et majoration par récurrence**

#### Solution

Au rang $0$, on a $u_0=2$ et $u_1=3{,}2$. Ainsi $u_0\le u_1$ et $u_1<6$.

Supposons qu’au rang $n$ on ait $u_n\le u_{n+1}$ et $u_{n+1}<6$. En multipliant ces deux inégalités par $0{,}7$, puis en ajoutant $1{,}8$, on obtient

$$
0{,}7u_n+1{,}8\le 0{,}7u_{n+1}+1{,}8
$$

$$
0{,}7u_{n+1}+1{,}8<0{,}7\times 6+1{,}8
$$

Le membre de droite de la seconde inégalité vaut $6$. La relation de récurrence donne donc $u_{n+1}\le u_{n+2}$ et $u_{n+2}<6$. **La propriété est établie par récurrence pour tout entier naturel $n$.**

### Q9

**3.b — Convergence**

#### Solution

La suite $(u_n)$ est croissante et majorée par $6$ d’après la question précédente. **Elle converge** d’après le théorème de convergence des suites monotones.

### Q10

**3.c — Limite et interprétation**

#### Solution

Les suites $(u_n)$ et $(u_{n+1})$ ont la même limite $\ell$. Par passage à la limite dans la relation de récurrence, on a

$$
\ell=0{,}7\ell+1{,}8
$$

On en déduit $0{,}3\ell=1{,}8$, puis

$$
\boxed{\ell=6}
$$

Si l’on poursuit les injections, **la quantité présente immédiatement après une injection tend vers 6 mg**.

### Q11

**4.a — Suite géométrique**

#### Solution

Pour tout entier naturel $n$, la relation de récurrence donne

$$
v_{n+1}=6-(0{,}7u_n+1{,}8)
$$

$$
v_{n+1}=0{,}7(6-u_n)
$$

Ainsi, **$(v_n)$ est géométrique de raison $0{,}7$**. Comme $v_0=6-u_0$, son premier terme est

$$
\boxed{v_0=4}
$$

### Q12

**4.b — Expressions de $v_n$ et de $u_n$**

#### Solution

La formule du terme général d’une suite géométrique donne, pour tout entier naturel $n$,

$$
\boxed{v_n=4\times 0{,}7^n}
$$

Comme $u_n=6-v_n$, il vient

$$
\boxed{u_n=6-4\times 0{,}7^n}
$$

### Q13

**4.c — Nombre d’injections**

#### Solution

On cherche le plus petit entier naturel $n$ tel que

$$
6-4\times 0{,}7^n\ge 5{,}5
$$

Cette inégalité équivaut à

$$
0{,}7^n\le \frac18
$$

Par croissance du logarithme, elle équivaut à

$$
n\ln(0{,}7)\le \ln(1/8)
$$

Comme $\ln(0{,}7)$ est négatif, la division donne

$$
n\ge \frac{\ln(1/8)}{\ln(0{,}7)}
$$

Le quotient vaut environ $5{,}83$. Le seuil est donc atteint pour la première fois au rang $6$. En comptant l’injection initiale et celles des heures $1$ à $6$, **sept injections sont réalisées**.

## Exercice 2 — Géométrie dans l’espace

### Q14

**1.a — Vecteur directeur de $\mathcal D$**

#### Solution

Les coefficients de $t$ dans la représentation paramétrique donnent le vecteur directeur

$$
\boxed{\vec u=\begin{pmatrix}2\\-1\\2\end{pmatrix}}
$$

### Q15

**1.b — Appartenance de $B$ à la droite**

#### Solution

Le paramètre $t=-1$ donne le triplet $(-1\,;3\,;0)$ dans la représentation paramétrique. Ce sont les coordonnées de $B$, donc **$B$ appartient à $\mathcal D$**.

### Q16

**1.c — Produit scalaire**

#### Solution

On soustrait les coordonnées de $A$ à celles de $B$.

$$
\overrightarrow{AB}=\begin{pmatrix}0\\2\\-3\end{pmatrix}
$$

Le repère étant orthonormé, on a

$$
\overrightarrow{AB}\cdot\vec u=0\times 2+2\times(-1)+(-3)\times 2
$$

$$
\boxed{\overrightarrow{AB}\cdot\vec u=-8}
$$

### Q17

**2.a — Équation cartésienne de $\mathcal P$**

#### Solution

Par orthogonalité de la droite et du plan, $\vec u$ est normal à $\mathcal P$. Une équation du plan est de la forme $2x-y+2z+d=0$.

Puisque $A$ appartient au plan, ses coordonnées vérifient

$$
2(-1)-1+2\times 3+d=0
$$

On trouve $d=-3$. L’équation du plan est donc

$$
\boxed{2x-y+2z-3=0}
$$

### Q18

**2.b — Coordonnées du projeté $H$**

#### Solution

En substituant les coordonnées paramétrées dans l’équation de $\mathcal P$, on obtient

$$
2(1+2t)-(2-t)+2(2+2t)-3=0
$$

Cette équation se réduit à $9t+1=0$, donc $t=-1/9$. En reportant ce paramètre dans les trois coordonnées, on trouve **$H\left(\frac79\,;\frac{19}9\,;\frac{16}9\right)$**.

### Q19

**2.c — Distance $AH$**

#### Solution

On calcule d’abord les coordonnées du vecteur $\overrightarrow{AH}$.

$$
\overrightarrow{AH}=\frac19\begin{pmatrix}16\\10\\-11\end{pmatrix}
$$

Dans le repère orthonormé, sa norme vaut

$$
AH=\frac{\sqrt{16^2+10^2+(-11)^2}}9
$$

Le radicand vaut $9\times 53$, d’où

$$
\boxed{AH=\frac{\sqrt{53}}3}
$$

### Q20

**3.a — Colinéarité de $\overrightarrow{HB}$ et de $\vec u$**

#### Solution

Les points $H$ et $B$ appartiennent à $\mathcal D$, qui est dirigée par le vecteur non nul $\vec u$. Ainsi, **il existe un réel $k$** tel que

$$
\boxed{\overrightarrow{HB}=k\vec u}
$$

### Q21

**3.b — Expression de $k$**

#### Solution

Par la relation de Chasles,

$$
\overrightarrow{AB}=\overrightarrow{AH}+\overrightarrow{HB}
$$

Comme $\overrightarrow{AH}$ est orthogonal à $\vec u$, le produit scalaire avec $\vec u$ donne

$$
\overrightarrow{AB}\cdot\vec u=k\lVert\vec u\rVert^2
$$

La norme de $\vec u$ est non nulle. On obtient donc

$$
\boxed{k=\frac{\overrightarrow{AB}\cdot\vec u}{\lVert\vec u\rVert^2}}
$$

### Q22

**3.c — Calcul de $k$ et de $H$**

#### Solution

On a $\lVert\vec u\rVert^2=2^2+(-1)^2+2^2$. Le dénominateur vaut donc $9$ et le numérateur vaut $-8$ d’après la question 1.c.

$$
\boxed{k=-\frac89}
$$

En retournant le vecteur $\overrightarrow{HB}$, on obtient $\overrightarrow{BH}=\frac89\vec u$. On ajoute ses coordonnées à celles de $B$.

$$
\begin{pmatrix}x_H\\y_H\\z_H\end{pmatrix}=\begin{pmatrix}-1\\3\\0\end{pmatrix}+\frac89\begin{pmatrix}2\\-1\\2\end{pmatrix}
$$

On retrouve **$H\left(\frac79\,;\frac{19}9\,;\frac{16}9\right)$**.

### Q23

**4 — Aire du triangle $ACH$**

#### Solution

Le volume est strictement positif, donc les trois sommets de la face $ACH$ définissent le plan $\mathcal P$. On prend cette face pour base.

La droite $\mathcal D$ est perpendiculaire à la base en $H$. La hauteur issue de $B$ vaut donc $BH$.

$$
BH=|k|\lVert\vec u\rVert
$$

$$
BH=\frac89\times 3
$$

La hauteur vaut donc $8/3$. En notant $\mathcal A_{ACH}$ l’aire de la base et $V$ le volume, on a

$$
\mathcal A_{ACH}=\frac{3V}{BH}
$$

$$
\mathcal A_{ACH}=\frac{3\times \frac89}{\frac83}
$$

**L’aire du triangle $ACH$ vaut une unité d’aire.**

## Exercice 3 — Probabilités

### Q24

**1.a — Probabilité de $S$**

#### Solution

Le stage a été suivi par $25\,\%$ des salariés, donc

$$
\boxed{P(S)=0{,}25}
$$

### Q25

**1.b — Arbre pondéré**

#### Solution

Les données donnent $P(F)=0{,}52$ et $P_F(S)=0{,}40$. On calcule les poids des deux branches complémentaires par différence avec $1$. L’arbre complété aux quatre emplacements demandés est le suivant.

```text
Départ
├── 0,52 → F
│   ├── 0,40 → S
│   └── 0,60 → S̄
└── 0,48 → F̄
    ├────────→ S
    └────────→ S̄
```

### Q26

**1.c — Probabilité de l’intersection**

#### Solution

On multiplie les probabilités sur le chemin qui passe par $F$ puis par $S$.

$$
P(F\cap S)=P(F)P_F(S)
$$

$$
P(F\cap S)=0{,}52\times 0{,}40
$$

$$
\boxed{P(F\cap S)=0{,}208}
$$

### Q27

**1.d — Probabilité conditionnelle sachant $S$**

#### Solution

Comme $P(S)>0$, on peut écrire

$$
P_S(F)=\frac{P(F\cap S)}{P(S)}
$$

$$
P_S(F)=\frac{0{,}208}{0{,}25}
$$

$$
\boxed{P_S(F)=0{,}832}
$$

### Q28

**1.e — Proportion d’hommes ayant suivi le stage**

#### Solution

Les événements $F\cap S$ et $\overline F\cap S$ forment une partition de $S$. On obtient

$$
P(\overline F\cap S)=P(S)-P(F\cap S)
$$

Cette différence vaut $0{,}042$. Comme $P(\overline F)=0{,}48$, il vient

$$
P_{\overline F}(S)=\frac{P(\overline F\cap S)}{P(\overline F)}
$$

$$
P_{\overline F}(S)=\frac{0{,}042}{0{,}48}
$$

$$
\boxed{P_{\overline F}(S)=0{,}0875}
$$

Cela représente $8{,}75\,\%$ des hommes, ce qui est inférieur à $10\,\%$. **L’affirmation du directeur est justifiée.**

### Q29

**2.a — Loi de $X$**

#### Solution

On assimile la constitution de l’échantillon à $20$ tirages avec remise. Les tirages sont donc indépendants et le succès « le salarié a suivi le stage » a, à chaque tirage, la probabilité $0{,}25$. La variable $X$ compte le nombre de succès.

$$
\boxed{X\sim\mathcal B(20\,;0{,}25)}
$$

### Q30

**2.b — Probabilité que cinq salariés aient suivi le stage**

#### Solution

Pour exactement cinq succès, la loi binomiale donne

$$
P(X=5)=\binom{20}{5}(0{,}25)^5(0{,}75)^{15}
$$

À $10^{-3}$ près, on obtient

$$
\boxed{P(X=5)\approx 0{,}202}
$$

### Q31

**2.c — Valeur renvoyée par `proba(5)`**

#### Solution

La boucle additionne les probabilités des valeurs de $X$ de zéro à cinq inclus. Elle calcule ainsi $P(X\le 5)$. À $10^{-3}$ près, on obtient

$$
\boxed{\sum_{i=0}^{5}\binom{20}{i}(0{,}25)^i(0{,}75)^{20-i}\approx 0{,}617}
$$

C’est la probabilité qu’au plus cinq salariés de l’échantillon aient suivi le stage.

### Q32

**2.d — Probabilité d’au moins six salariés formés**

#### Solution

Comme $X$ est à valeurs entières, les événements $\{X\ge 6\}$ et $\{X\le 5\}$ sont contraires. On soustrait donc la probabilité cumulée précédente à $1$, avant de procéder à l’arrondi à $10^{-3}$ près.

$$
\boxed{P(X\ge 6)\approx 0{,}383}
$$

### Q33

**3 — Taux moyen d’augmentation**

#### Solution

On pondère les deux taux d’augmentation par les proportions de salariés concernés.

$$
\overline r=0{,}25\times 5\,\%+0{,}75\times 2\,\%
$$

$$
\boxed{\overline r=2{,}75\,\%}
$$

## Exercice 4 — Fonctions numériques

Pour chaque question du QCM, l’énoncé demande d’indiquer son numéro et la lettre de la réponse choisie.

### Q34

**1 — Asymptote**

#### Solution

En divisant le numérateur et le dénominateur par $x^2$ pour $x\ne 0$, on obtient

$$
f(x)=\frac{-2+3/x-1/x^2}{1+1/x^2}
$$

Cette expression tend vers $-2$ quand $x$ tend vers $+\infty$. **Réponse c.** La droite $y=-2$ est une asymptote horizontale.

### Q35

**2 — Primitive vérifiant $F(0)=1$**

#### Solution

En dérivant $\tfrac12\mathrm e^{x^2}$, on obtient $x\mathrm e^{x^2}$. L’ajout de $\tfrac12$ à cette primitive impose la valeur $1$ en $0$. **Réponse d.**

$$
\boxed{F(x)=\tfrac12\mathrm e^{x^2}+\tfrac12}
$$

### Q36

**3 — Convexité déduite du graphe de $f'$**

#### Solution

Sur le graphique du sujet, $f'$ est croissante entre les abscisses $0$ et $2$. La croissance de la dérivée implique la convexité de $f$ sur cet intervalle. **Réponse c. La fonction $f$ est convexe sur $[0\,;2]$.**

### Q37

**4 — Sens de variation des primitives**

#### Solution

Pour toute primitive $F$, on a $F'(x)=3\mathrm e^{-x^2}+2$ pour tout réel $x$. Cette expression est strictement positive. **Réponse a. Toutes les primitives sont croissantes sur $\mathbb R$.**

### Q38

**5 — Limite en $+\infty$**

#### Solution

Pour $x>0$, on écrit

$$
f(x)=\frac{2}{3+1/x^2}\cdot\frac{\ln x}{x^2}
$$

Le premier facteur tend vers $2/3$. Par croissance comparée des puissances et du logarithme, le second tend vers $0$. **Réponse d. La limite vaut $0$.**

### Q39

**6 — Nombre de solutions de l’équation exponentielle**

#### Solution

Posons $y=\mathrm e^x$, qui est strictement positif. Comme $\mathrm e^{2x}=(\mathrm e^x)^2$, l’équation devient

$$
y^2+y-12=0
$$

$$
(y-3)(y+4)=0
$$

Seule la racine $3$ est strictement positive. L’équation $\mathrm e^x=3$ donne $x=\ln 3$. **Réponse c. L’équation a une seule solution.**

## Bilan

- **Exercice 1.** Le premier protocole atteint $6$ mg au bout de deux heures et son efficacité dure 146 minutes. Le second atteint le seuil fixé à la septième injection.
- **Exercice 2.** Les deux méthodes donnent le même projeté $H$. La distance $AH$ vaut $\sqrt{53}/3$ et l’aire de $ACH$ vaut une unité d’aire.
- **Exercice 3.** Les probabilités binomiales d’exactement cinq et d’au plus cinq salariés formés valent respectivement environ $0{,}202$ et $0{,}617$. Le taux moyen d’augmentation est $2{,}75\,\%$.
- **Exercice 4.** Les réponses dans l’ordre sont **c, d, c, a, d, c**.

# Bac général Terminale — Mathématiques (spécialité) — Nouvelle-Calédonie, novembre 2025, jour 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4ee2b7d9721d6eaf1670d7f9ec1f65f842ad8e9c#diff-30527c1b068ccf8729fb2b85fa4af8364c74ed257237496a9458f6ac6b979204) |

## Présentation du sujet

Cette épreuve de spécialité dure quatre heures. Elle compte quatre exercices indépendants, pour un total de 20 points.

- L’exercice 1 (5 points) part d’un arbre de probabilités et d’une loi de gain. Les dernières questions mobilisent l’indépendance et l’inégalité de Bienaymé-Tchebychev pour étudier le gain cumulé.
- L’exercice 2 (4 points) utilise les produits scalaires et les équations de plans pour calculer un projeté orthogonal. Le volume d’une pyramide permet ensuite de calculer une autre hauteur.
- L’exercice 3 (6 points) étudie les variations d’une fonction, puis une suite d’intégrales. L’intégration par parties fournit la récurrence utilisée dans le script Python. La comparaison d’intégrales donne la limite de la suite.
- L’exercice 4 (5 points) réunit cinq affirmations indépendantes. Les justifications demandent un calcul de limite, une substitution dans une équation différentielle, une récurrence, une dérivée seconde et un dénombrement.

L’arbre de l’exercice 1, l’angle droit de l’exercice 2 et les variations de l’exercice 3 constituent des entrées directes. Garder du temps pour la probabilité finale et l’intégration par parties, puis réserver une trentaine de minutes à la relecture des justifications.

## Exercice 1 (5 points)

L’évènement $\overline A$ correspond au tirage d’une boule B. L’évènement $\overline C$ signifie que le billet vaut 10 euros. Dans un arbre, on multiplie les probabilités le long d’un chemin et on additionne les probabilités de chemins incompatibles pour calculer celle de leur réunion.

### Q1

> [!INDICATION]
> Séparer les deux étapes. La lettre tirée dans le sac détermine quels billets sont disponibles.

> [!INDICATION]
> À chaque embranchement, diviser le nombre d’objets favorables par le nombre total d’objets disponibles à cette étape.

#### Solution

Au départ, les quatre boules sont équiprobables et une seule porte A.

Depuis $A$, on dispose de cinq billets, dont trois de 50 euros. Depuis $\overline A$, on dispose de quatre billets, dont un de 50 euros. On complète les branches par les proportions de billets de 10 euros dans chaque urne. Dans l’arbre, « non A » et « non C » désignent les évènements contraires.

```text
Départ
├─ 1/4 → A
│        ├─ 3/5 → C
│        └─ 2/5 → non C
└─ 3/4 → non A
         ├─ 1/4 → C
         └─ 3/4 → non C
```

Les probabilités des branches issues d’un même nœud ont pour somme $1$. Cette propriété permet de contrôler les trois embranchements.

### Q2

> [!INDICATION]
> Repérer le chemin qui réalise les deux conditions. Appliquer la règle du produit des poids de ses branches.

#### Solution

Le chemin qui passe par $A$ puis $C$ réalise $A\cap C$. Le poids de la seconde branche est la probabilité de tirer 50 euros sachant que l’urne A est choisie.

$$
\begin{aligned}
P(A\cap C) &= P(A)\,P_A(C) \\
           &= \frac14\times\frac35 \\
           &= \boxed{\frac3{20}}
\end{aligned}
$$

### Q3

> [!INDICATION]
> Repérer toutes les feuilles de l’arbre qui correspondent à l’évènement $C$.

> [!INDICATION]
> Additionner les probabilités des chemins repérés après avoir calculé chacune par un produit.

#### Solution

Les deux chemins qui aboutissent à $C$ sont incompatibles. La formule des probabilités totales donne

$$
P(C)=P(A\cap C)+P(\overline A\cap C)
$$

Le premier terme a été calculé à la Q2. Le chemin qui passe par l’urne B et se termine sur un billet de 50 euros a pour probabilité

$$
P(\overline A\cap C)=\frac34\times\frac14
$$

On additionne alors les deux probabilités.

$$
\begin{aligned}
P(C) &= \frac3{20}+\frac3{16} \\
     &= \frac{27}{80} \\
     &= \boxed{0{,}3375}
\end{aligned}
$$

### Q4

> [!INDICATION]
> Identifier l’évènement déjà observé et celui dont on cherche la probabilité.

> [!INDICATION]
> Au dénominateur, prendre la probabilité de l’observation. Au numérateur, utiliser le chemin qui réalise les deux évènements.

#### Solution

L’observation est $\overline C$ puisque le billet vaut 10 euros. On cherche la probabilité que l’urne choisie soit B, donc $P_{\overline C}(\overline A)$. La probabilité de l’observation s’obtient à partir de la Q3.

$$
\begin{aligned}
P(\overline C) &= 1-P(C) \\
               &= \frac{53}{80}
\end{aligned}
$$

Au numérateur, on multiplie les poids du chemin passant par $\overline A$ puis $\overline C$.

$$
\begin{aligned}
P_{\overline C}(\overline A) &= \frac{P(\overline A\cap\overline C)}{P(\overline C)} \\
                             &= \frac{\frac34\times\frac34}{\frac{53}{80}} \\
                             &= \frac{45}{53}
\end{aligned}
$$

Ce résultat vaut environ $84{,}9\,\%$. La comparaison exacte avec $\frac45$ donne le même verdict puisque $45\times5>53\times4$. **L’affirmation est vraie.**

> [!PIEGE]
> Dans la notation $P_{\overline C}(\overline A)$, l’indice désigne l’information connue. La probabilité lue sur la branche de l’urne B vers le billet de 10 euros conditionne dans l’autre sens.

### Q5

> [!INDICATION]
> Former le tableau de la loi du gain. Pour calculer la variance, commencer par l’espérance des carrés des gains.

#### Solution

L’évènement $\{X_1=50\}$ correspond à $C$ et l’évènement $\{X_1=10\}$ à $\overline C$.

$$
\begin{array}{c|cc}
x\ \text{(euros)} & 10 & 50 \\
\hline
P(X_1=x) & \dfrac{53}{80} & \dfrac{27}{80}
\end{array}
$$

L’espérance est la moyenne pondérée par ces probabilités.

$$
\begin{aligned}
E(X_1) &= 10\times\frac{53}{80}+50\times\frac{27}{80} \\
       &= \boxed{23{,}5}
\end{aligned}
$$

Pour $E(X_1^2)$, on élève au carré les gains possibles et on conserve leurs poids.

$$
\begin{aligned}
E(X_1^2) &= 10^2\times\frac{53}{80}+50^2\times\frac{27}{80} \\
         &= 910
\end{aligned}
$$

On applique la formule de la variance.

$$
\begin{aligned}
V(X_1) &= E(X_1^2)-\bigl(E(X_1)\bigr)^2 \\
       &= 910-23{,}5^2 \\
       &= \boxed{357{,}75}
\end{aligned}
$$

### Q6.a

> [!INDICATION]
> Regarder l’effet de la remise sur la loi du deuxième gain, puis utiliser la linéarité de l’espérance.

#### Solution

Après remise, la composition du sac et des urnes est la même qu’au premier jeu. La loi du gain est donc identique et $E(X_2)=23{,}5$.

L’espérance de la somme des deux gains est la somme de leurs espérances.

$$
\begin{aligned}
E(Y) &= E(X_1)+E(X_2) \\
     &= 23{,}5+23{,}5 \\
     &= \boxed{47}
\end{aligned}
$$

### Q6.b

> [!INDICATION]
> Rechercher la condition du cours qui permet d’additionner les variances. La relier à la remise avant les nouveaux tirages.

#### Solution

Après remise, le sac et les urnes ont la même composition quel que soit le premier gain. La loi du second gain est donc la même conditionnellement à chaque premier résultat. Les gains $X_1$ et $X_2$ sont indépendants, ce qui donne

$$
\boxed{V(Y)=V(X_1)+V(X_2)}
$$

> [!METHODE]
> La linéarité de l’espérance s’applique à toute somme de variables aléatoires. Pour additionner leurs variances, justifier l’indépendance comme ici.

### Q7

> [!INDICATION]
> Déterminer le centre et la demi-largeur de l’intervalle, puis comparer ce centre à l’espérance du total.

> [!INDICATION]
> Calculer la variance du total et appliquer l’inégalité de Bienaymé-Tchebychev à l’évènement extérieur à l’intervalle.

#### Solution

Les cent gains ont la même loi et sont indépendants, comme à la Q6. On additionne donc leurs espérances et leurs variances.

$$
\begin{aligned}
E(Z) &= 100\times23{,}5 \\
     &= 2\,350
\end{aligned}
$$

$$
\begin{aligned}
V(Z) &= 100\times357{,}75 \\
     &= 35\,775
\end{aligned}
$$

Les deux bornes de l’intervalle sont à distance $400$ de l’espérance. Soit $F$ l’évènement $|Z-E(Z)|\ge 400$. L’inégalité de Bienaymé-Tchebychev majore sa probabilité par la variance divisée par le carré du seuil.

$$
P(F)\le \frac{35\,775}{400^2}
$$

L’évènement $\overline F$ est celui où l’écart à $2\,350$ est strictement inférieur à $400$. Sa probabilité satisfait

$$
P(\overline F)=1-P(F)
$$

$$
P(\overline F)\ge 1-\frac{35\,775}{160\,000}
$$

Le membre de droite vaut $0{,}77640625$, qui est supérieur à $0{,}75$. On obtient la borne demandée.

$$
\boxed{P\bigl(Z\in\left]1\,950\,;2\,750\right[\bigr)\ge 0{,}75}
$$

> [!PIEGE]
> L’intervalle demandé est ouvert. Les deux valeurs extrêmes appartiennent donc à son complémentaire, ce qui explique l’inégalité large dans la définition de $F$.

## Exercice 2 (4 points)

Dans un repère orthonormé, on calcule un produit scalaire en additionnant les produits des coordonnées de même rang. Pour un plan d’équation $ax+by+cz+d=0$, les trois coefficients $a$, $b$ et $c$ donnent les coordonnées d’un vecteur normal au plan.

### Q1

> [!INDICATION]
> Former les deux vecteurs issus de $B$. Traduire la perpendicularité par un produit scalaire.

#### Solution

Dans les coordonnées de chaque vecteur, on soustrait les coordonnées de $B$ à celles de son extrémité. On obtient

$$
\overrightarrow{BA}=(-1\,;-1\,;2)
$$

$$
\overrightarrow{BC}=(1\,;1\,;1)
$$

Les deux vecteurs sont non nuls. Leur produit scalaire vaut

$$
\begin{aligned}
\overrightarrow{BA}\cdot\overrightarrow{BC} &= (-1)\times 1+(-1)\times 1+2\times 1 \\
                                            &= 0
\end{aligned}
$$

Ils sont donc orthogonaux et **l’angle du triangle en $B$ est droit**.

### Q2

> [!INDICATION]
> Vérifier l’appartenance des trois points au plan proposé. Utiliser la Q1 pour établir que ces points déterminent à eux seuls un plan.

#### Solution

Les coefficients de $x$, $y$ et $z$ sont les coordonnées d’un vecteur normal au plan proposé. On lit $\vec n=(1\,;-1\,;0)$, qui est non nul.

On calcule la différence $x-y$. Elle vaut $4-(-4)=8$ pour A, $5-(-3)=8$ pour B et $6-(-2)=8$ pour C.

Les trois points appartiennent donc au plan proposé. L’angle droit établi à la Q1 assure qu’ils sont non alignés et déterminent un unique plan. Une équation de $(ABC)$ est donc

$$
\boxed{x-y-8=0}
$$

### Q3.a

> [!INDICATION]
> Réutiliser le vecteur normal lu à la Q2. Déplacer un point à partir de $D$ dans cette direction en faisant varier un paramètre réel.

#### Solution

Le vecteur $\vec n=(1\,;-1\,;0)$ est orthogonal au plan $(ABC)$. C’est donc un vecteur directeur de $d$. Un point de la droite s’obtient en ajoutant aux coordonnées de $D$ celles de $t\vec n$, pour un même paramètre $t\in\mathbb R$ dans les trois coordonnées.

$$
\boxed{\begin{cases}
x = 5+t \\
y = 1-t \\
z = 1
\end{cases}}
$$

### Q3.b

> [!INDICATION]
> Le point cherché est sur la droite de projection et sur le plan. Injecter les coordonnées paramétriques dans l’équation du plan.

#### Solution

La droite $d$ est la perpendiculaire au plan menée par $D$. Le projeté $H$ est donc le point de $d$ dont les coordonnées vérifient $x-y-8=0$. La substitution donne

$$
(5+t)-(1-t)-8=0
$$

En développant, on obtient

$$
2t-4=0
$$

L’unique solution est $t=2$. En la reportant dans les trois coordonnées du système, on trouve **$H(7\,;-1\,;1)$**.

### Q3.c

> [!INDICATION]
> Calculer les écarts entre les coordonnées de $H$ et celles de $D$, puis utiliser la formule de la norme.

#### Solution

La différence des coordonnées donne le vecteur $\overrightarrow{DH}=(2\,;-2\,;0)$. Le repère étant orthonormé, le carré de la longueur est la somme des carrés de ces trois nombres.

$$
DH^2 = 2^2+(-2)^2+0^2
$$

$$
DH^2=8
$$

La longueur est positive. En prenant la racine carrée, on obtient

$$
\boxed{DH=2\sqrt 2}
$$

### Q4.a

> [!INDICATION]
> Prendre $ABC$ comme base. L’angle droit donne les deux côtés à utiliser pour calculer son aire.

> [!INDICATION]
> Pour la hauteur, identifier le sommet opposé à la base et retrouver sa distance au plan $(ABC)$.

#### Solution

Les normes des vecteurs de la Q1 donnent les longueurs $AB=\sqrt6$ et $BC=\sqrt3$. Les segments $[BA]$ et $[BC]$ sont perpendiculaires. L’aire de la base est donc la moitié du produit de leurs longueurs.

$$
\begin{aligned}
\mathcal A(ABC) &= \frac{\sqrt6\times\sqrt3}{2} \\
                &= \frac{3\sqrt2}{2}
\end{aligned}
$$

Le sommet opposé à la base $ABC$ est $D$. La hauteur est la distance de $D$ au plan de cette base, déjà calculée à la Q3.c. Le volume est alors

$$
\begin{aligned}
V &= \frac13\,\mathcal A(ABC)\,DH \\
  &= \frac13\times\frac{3\sqrt2}{2}\times2\sqrt2 \\
  &= \boxed{2}
\end{aligned}
$$

### Q4.b

> [!INDICATION]
> Changer de base en utilisant l’aire donnée. Isoler la hauteur correspondante dans la formule du volume.

#### Solution

Avec $BCD$ comme base, le sommet opposé est $A$. La hauteur $h$ est la distance demandée au plan $(BCD)$. Le volume de la pyramide conserve sa valeur et l’énoncé donne l’aire de la nouvelle base.

$$
2=\frac13\times\frac{\sqrt{42}}{2}\times h
$$

En multipliant par $3$ et en divisant par l’aire de $BCD$, on obtient

$$
\begin{aligned}
h &= \frac{3\times2}{\sqrt{42}/2} \\
  &= \boxed{\frac{12}{\sqrt{42}}}
\end{aligned}
$$

> [!METHODE]
> Dans un tétraèdre, chaque face peut servir de base. Choisir une face dont l’aire est connue permet de retrouver la distance du sommet opposé à son plan à partir du volume.

## Exercice 3 — Partie A

On étudie la famille $f_n(x)=x^n\mathrm e^{1-x}$ sur $[0\,;1]$ pour des entiers $n\ge1$. Dans cette partie, on fixe $n=1$. Pour obtenir les variations, on dérive le produit, puis on factorise la dérivée afin d’en lire le signe.

### Q1

> [!INDICATION]
> Appliquer la règle du produit. Pour l’exponentielle composée, penser au facteur donné par la dérivée de l’exposant.

> [!INDICATION]
> Mettre l’exponentielle en facteur avant d’étudier le signe.

#### Solution

La dérivée de $x\mapsto x$ vaut $1$. Pour $x\mapsto\mathrm e^{1-x}$, la dérivée de l’exposant vaut $-1$, d’où la dérivée $x\mapsto-\mathrm e^{1-x}$. En appliquant la règle du produit,

$$
\begin{aligned}
f'_1(x) &= \mathrm e^{1-x}-x\mathrm e^{1-x} \\
        &= (1-x)\mathrm e^{1-x}
\end{aligned}
$$

L’exponentielle est toujours strictement positive. Si $x$ appartient à $[0\,;1[$, alors $1-x$ est strictement positif aussi. Ainsi, **$f'_1(x)>0$ sur $[0\,;1[$**.

### Q2

> [!INDICATION]
> Utiliser le signe de la dérivée à l’intérieur de l’intervalle. Évaluer la fonction aux deux extrémités pour compléter le tableau.

#### Solution

La dérivée strictement positive sur $]0\,;1[$ donne la stricte croissance de $f_1$ sur $[0\,;1]$. La dérivée s’annule en $1$.

En évaluant la fonction aux bornes, on trouve

$$
f_1(0)=0
$$

$$
f_1(1)=1
$$

$$
\begin{array}{c|ccc}
x & 0 & ]0\,;1[ & 1 \\
\hline
\text{Signe de }f'_1(x) & + & + & 0 \\
\text{Variations de }f_1 & 0 & \nearrow & 1
\end{array}
$$

### Q3

> [!INDICATION]
> Comparer la valeur cible aux images des deux bornes. Repérer quelle propriété de la fonction donne l’existence et quelle propriété donne l’unicité.

#### Solution

La dérivabilité de $f_1$ entraîne sa continuité sur $[0\,;1]$. D’après le tableau de variations, le nombre $0{,}1$ se situe strictement entre $f_1(0)$ et $f_1(1)$.

Le théorème des valeurs intermédiaires garantit donc l’existence d’une solution. La stricte croissance entraîne que deux réels distincts de l’intervalle ont des images distinctes. **L’équation $f_1(x)=0{,}1$ admet exactement une solution dans $[0\,;1]$.**

## Exercice 3 — Partie B

On considère maintenant, pour tout entier $n\ge1$, la suite définie par

$$
u_n=\int_0^1 x^n\mathrm e^{1-x}\,\mathrm dx
$$

La comparaison point par point de deux fonctions continues sur un intervalle s’étend à leurs intégrales sur cet intervalle, avec les bornes dans l’ordre croissant. On s’en sert d’abord pour déterminer les variations de la suite, puis pour obtenir un majorant.

### Q1.a

> [!INDICATION]
> Écrire la puissance d’exposant $n+1$ comme un produit où apparaît la puissance d’exposant $n$.

#### Solution

Pour $x\in[0\,;1]$, on a $0\le x\le1$ et $x^n\ge0$. On peut donc multiplier l’inégalité $x\le1$ par $x^n$ en conservant son sens. Le produit $x\cdot x^n$ est également positif ou nul. Ainsi,

$$
\begin{aligned}
0 &\le x^{n+1} \\
x^{n+1} &\le x^n
\end{aligned}
$$

### Q1.b

> [!INDICATION]
> Faire apparaître le facteur exponentiel dans la comparaison des puissances. Vérifier son signe avant d’intégrer.

#### Solution

Comme $\mathrm e^{1-x}$ est strictement positif, la multiplication préserve l’ordre. Pour tout $x\in[0\,;1]$,

$$
\begin{aligned}
0 &\le x^{n+1}\mathrm e^{1-x} \\
x^{n+1}\mathrm e^{1-x} &\le x^n\mathrm e^{1-x}
\end{aligned}
$$

On intègre sur $[0\,;1]$. Les intégrales des deux puissances pondérées sont $u_{n+1}$ et $u_n$. L’intégrale de la fonction nulle vaut $0$. On obtient

$$
\begin{aligned}
0 &\le u_{n+1} \\
u_{n+1} &\le u_n
\end{aligned}
$$

### Q1.c

> [!INDICATION]
> Relever le sens de variation et une borne valable pour tous les termes. Appliquer le théorème de convergence adapté.

#### Solution

La comparaison de $u_{n+1}$ avec $u_n$ montre que la suite est décroissante. De plus, d’après l’encadrement, $u_n$ est supérieur ou égal à $u_{n+1}$, lui-même positif ou nul. La suite est donc minorée par $0$. Toute suite décroissante et minorée converge, d’où **la convergence de $(u_n)$**.

### Q2.a

> [!INDICATION]
> Partir de l’intégrale qui définit $u_{n+1}$. Choisir de dériver le facteur dont on souhaite réduire l’exposant.

> [!INDICATION]
> Chercher une primitive du facteur exponentiel et évaluer le produit aux deux bornes.

#### Solution

Pour appliquer la formule d’intégration par parties, on prend $a(x)=x^{n+1}$ et $b(x)=-\mathrm e^{1-x}$. On a $a'(x)=(n+1)x^n$ et $b'(x)=\mathrm e^{1-x}$. La formule s’écrit

$$
\int_0^1 a(x)b'(x)\,\mathrm dx=[a(x)b(x)]_0^1-\int_0^1 a'(x)b(x)\,\mathrm dx
$$

Le signe négatif de $b(x)$ transforme la soustraction de l’intégrale en addition.

$$
u_{n+1}=\left[-x^{n+1}\mathrm e^{1-x}\right]_0^1+(n+1)\int_0^1 x^n\mathrm e^{1-x}\,\mathrm dx
$$

Le produit vaut $-1$ à la borne supérieure et $0$ à la borne inférieure. L’intégrale qui reste est $u_n$. Pour tout entier $n\ge1$,

$$
\boxed{u_{n+1}=(n+1)u_n-1}
$$

### Q2.b

> [!INDICATION]
> Lire l’indice visé dans l’exposant de l’intégrale. Au début d’une itération d’indice `n`, supposer que `u` contient $u_n$.

> [!INDICATION]
> Repérer le dernier indice de mise à jour en tenant compte de la borne supérieure exclue dans `range`.

#### Solution

L’exposant $8$ indique que la valeur cherchée est $u_8$. Le premier terme $u_1=\mathrm e-2$ initialise la variable `u`. Si celle-ci contient $u_n$ à l’entrée de l’itération d’indice `n`, l’instruction `u = (n + 1) * u - 1` y place $u_{n+1}$.

Le dernier passage doit porter l’indice $7$ pour calculer $u_8$. La boucle utilise donc les sept entiers de $1$ à $7$.

```python
from math import exp


def suite():
    u = exp(1) - 2
    for n in range(1, 8):
        u = (n + 1) * u - 1
    return u
```

### Q3.a

> [!INDICATION]
> Majorer l’exponentielle sur $[0\,;1]$ par une constante. L’intégrale restante se calcule à partir d’une primitive de la puissance.

#### Solution

Sur $[0\,;1]$, l’exposant $1-x$ est au plus égal à $1$. La croissance de l’exponentielle donne $\mathrm e^{1-x}\le\mathrm e$. Comme $x^n$ est positif ou nul, on obtient par multiplication

$$
x^n\mathrm e^{1-x}\le\mathrm e\,x^n
$$

Par comparaison des intégrales,

$$
u_n\le\mathrm e\int_0^1 x^n\,\mathrm dx
$$

On calcule l’intégrale du majorant.

$$
\begin{aligned}
\int_0^1 x^n\,\mathrm dx &= \left[\frac{x^{n+1}}{n+1}\right]_0^1 \\
                         &= \frac{1}{n+1}
\end{aligned}
$$

D’où

$$
\boxed{u_n\le\frac{\mathrm e}{n+1}}
$$

### Q3.b

> [!INDICATION]
> Associer le majorant obtenu à la minoration de la Q1.b. Comparer les limites des deux bornes.

#### Solution

Pour chaque $n\ge1$, on a $0\le u_n$ et $u_n\le\frac{\mathrm e}{n+1}$. La borne inférieure est constante. Au dénominateur de la borne supérieure, $n+1$ tend vers $+\infty$, donc

$$
\lim_{n\to+\infty}\frac{\mathrm e}{n+1}=0
$$

Comme les deux bornes tendent vers la même valeur, le théorème des gendarmes donne

$$
\boxed{\lim_{n\to+\infty}u_n=0}
$$

## Exercice 4 (5 points)

Chaque affirmation se traite séparément. Une justification doit relier la propriété invoquée aux hypothèses données, par exemple en indiquant le signe de la dérivée seconde pour établir la convexité.

### Q1

> [!INDICATION]
> Factoriser par la puissance de $x$ qui croît le plus vite. Utiliser la croissance comparée du logarithme et d’une puissance de $x$.

#### Solution

Sur $]0\,;+\infty[$, on peut écrire

$$
f(x)=x^2\left(\frac{\ln x}{x^2}-1\right)
$$

Par croissance comparée, $\frac{\ln x}{x}$ tend vers $0$ en $+\infty$. Le facteur $\frac1x$ tend aussi vers zéro. Leur produit $\frac{\ln x}{x^2}$ tend donc vers zéro et la parenthèse tend vers $-1$.

Pour $x$ assez grand, le facteur entre parenthèses est inférieur à $-\frac12$. On a donc

$$
f(x)\le -\frac{x^2}{2}
$$

Puisque ce majorant tend vers $-\infty$, on obtient

$$
\boxed{\lim_{x\to+\infty} f(x)=-\infty}
$$

**Affirmation 1 vraie.**

### Q2

> [!INDICATION]
> Dériver la fonction proposée. Calculer le membre de gauche de l’équation avec cette fonction, puis regrouper les sinus et les cosinus.

#### Solution

La dérivée du cosinus est l’opposé du sinus et celle du sinus est le cosinus. On a donc

$$
f'(x)=-2\sin(x)-\cos(x)
$$

Pour tout réel $x$, substituons $f'$ à $y'$ et $f$ à $y$.

$$
\begin{aligned}
-2f'(x)+3f(x) &= 4\sin(x)+2\cos(x)+6\cos(x)-3\sin(x) \\
              &= \sin(x)+8\cos(x)
\end{aligned}
$$

On retrouve le membre de droite de l’équation pour tout réel $x$. La fonction est donc solution de $(E)$. **Affirmation 2 vraie.**

### Q3

> [!INDICATION]
> Comparer les deux premiers termes. Étudier ensuite la monotonie de la fonction qui fait passer d’un terme au suivant.

> [!INDICATION]
> Dans l’hérédité, appliquer $g$ aux deux membres de l’inégalité supposée et reconnaître les deux termes suivants.

#### Solution

Calculons d’abord la dérivée de $g$ sur $]0\,;+\infty[$.

$$
g'(x)=\frac{3}{3x+1}
$$

Elle est strictement positive sur cet intervalle. La fonction $g$ conserve donc le sens strict des comparaisons entre deux arguments du domaine.

Pour initialiser la récurrence, calculons le terme qui suit $u_0$.

$$
u_1=8+\ln(76)
$$

Comme $\mathrm e>2$, on a $\mathrm e^7>128$ et donc $\mathrm e^7>76$. Par croissance du logarithme, $\ln(76)<7$. Ainsi $u_1<15<u_0$.

Supposons maintenant $u_{n+1}<u_n$ pour un entier naturel $n$. Comme les deux termes sont positifs d’après l’énoncé, on peut leur appliquer la fonction strictement croissante $g$.

$$
g(u_{n+1})<g(u_n)
$$

Par définition de la suite, cela signifie

$$
u_{n+2}<u_{n+1}
$$

La propriété est ainsi vraie à chaque rang par récurrence. **La suite est strictement décroissante. Affirmation 3 vraie.**

> [!METHODE]
> Pour une suite définie par $u_{n+1}=g(u_n)$ avec $g$ croissante sur un intervalle contenant ses termes, comparer $u_0$ et $u_1$. Une inégalité large se transmet par récurrence. Si $g$ est strictement croissante, une inégalité stricte au départ reste stricte à chaque rang.

### Q4

> [!INDICATION]
> Écrire $h$ sous la forme générale d’une fonction affine. Étudier le signe de la dérivée seconde de $k$.

#### Solution

On pose $h(x)=ax+b$ avec $a,b\in\mathbb R$. En dérivant le polynôme $k$,

$$
k'(x)=4x^3+2x+a
$$

$$
k''(x)=12x^2+2
$$

Pour tout réel $x$, le terme $12x^2$ est positif ou nul, donc $k''(x)\ge2$. Une fonction deux fois dérivable dont la dérivée seconde est positive ou nulle sur un intervalle y est convexe. On conclut que $k$ est convexe sur $\mathbb R$. **Affirmation 4 vraie.**

### Q5

> [!INDICATION]
> Choisir les places des lettres identiques, puis ordonner les lettres restantes.

#### Solution

Les deux E sont indiscernables. Leurs places forment une paire de positions parmi cinq, soit $\binom52$ choix. Une fois les deux places fixées, les trois autres positions sont remplies par U, L et R dans l’un des $3!$ ordres possibles.

Chaque anagramme correspond à un unique choix de la paire et de l’ordre des trois lettres distinctes. Par le principe multiplicatif,

$$
\begin{aligned}
N &= \binom52\times 3! \\
  &= 10\times6 \\
  &= \boxed{60}
\end{aligned}
$$

**Affirmation 5 fausse.**

## Bilan

- **Probabilités.** Pour une question de conditionnement, nommer l’évènement observé avant de choisir le dénominateur. Pour encadrer un gain cumulé, vérifier l’indépendance des gains et repérer le seuil d’écart à l’espérance.
- **Géométrie.** Enchaîner équation de plan, vecteur normal, droite de projection et intersection. Dans les exercices de volume, relier chaque face choisie à la hauteur qui lui correspond.
- **Analyse.** Une fonction continue sur un segment prend toute valeur comprise entre les images des bornes. Si elle est strictement monotone, elle prend chacune de ces valeurs une seule fois. Pour une suite d’intégrales, revoir la comparaison des intégrandes et l’intégration par parties. Dans une boucle, suivre l’indice du terme stocké avant et après chaque affectation.
- **Vrai ou faux.** Justifier l’affirmation sur tout le domaine indiqué lorsqu’elle est vraie. Pour un dénombrement avec répétitions, vérifier que chaque résultat est compté une seule fois.

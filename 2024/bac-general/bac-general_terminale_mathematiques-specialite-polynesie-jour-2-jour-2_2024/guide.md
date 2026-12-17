# Bac général Terminale — Mathématiques (spécialité) — Polynésie, jour 2, session 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5fafd0ffc7a7f006f42a120e7d28209cb456bf1c#diff-5c1138b1c6943cdb72d8c706231d35b9fcf4237b14b358211ba0c8c8452ce917) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices indépendants. La calculatrice en mode examen ou une calculatrice sans mémoire de type collège est autorisée.

- L’exercice 1 (4 points) commence par un sondage sur les Jeux olympiques et paralympiques. Les probabilités conditionnelles servent à compléter les données du sondage. Le tirage avec remise conduit ensuite à une loi binomiale et à un calcul de risque budgétaire.
- L’exercice 2 (5 points) est un QCM sur une équation différentielle, deux intégrales et deux situations de dénombrement. Sur la copie, on indique une seule lettre pour chacune des cinq questions.
- L’exercice 3 (6 points) relie un programme Python, l’étude d’une fonction avec logarithme et la convergence d’une suite définie par récurrence.
- L’exercice 4 (5 points) établit l’équation d’un plan et calcule son intersection avec une droite. La projection orthogonale donne ensuite la distance minimale à parcourir pour atteindre le plan.

Les calculs de l’exercice 1, le QCM et les premiers vecteurs de l’exercice 4 offrent des points d’entrée rapides. Garder du temps pour rédiger l’hérédité dans l’exercice 3 et pour expliquer le choix du trajet le plus court dans l’exercice 4. À la relecture, contrôler les fractions des premières questions, les arrondis demandés et la conversion des distances en mètres.

## Exercice 1 — 4 points

**Rappels de cours.** Si $P(A)>0$, le produit $P(A)P_A(B)$ donne la probabilité que $A$ et $B$ se réalisent ensemble. Pour calculer une probabilité totale, on peut répartir les cas étudiés entre un événement et son contraire, puis additionner les probabilités des cas disjoints. Dans un schéma de Bernoulli, le nombre de succès suit une loi binomiale lorsque les épreuves sont indépendantes et que la probabilité de succès est la même à chaque épreuve.

### Q1

> [!INDICATION]
> Repérer la proportion donnée dans la population entière, puis celle donnée parmi les personnes qui comptent regarder les JOP. Sur un arbre, suivre le chemin qui réalise successivement les deux événements.

#### Solution

Les $60\,\%$ de personnes qui comptent regarder les JOP donnent $P(J)=\frac35$. Les huit personnes sur neuf sont comptées à l’intérieur de ce groupe, donc $P_J(S)=\frac89$. En multipliant les deux probabilités le long du chemin qui passe par $J$ puis par $S$, on obtient

$$
P(J\cap S)=\frac35\times\frac89
$$

Après simplification de la fraction,

$$
\boxed{P(J\cap S)=\frac{8}{15}}
$$

### Q2.a

> [!INDICATION]
> Parmi les personnes qui déclarent pratiquer un sport régulièrement, séparer celles qui ont l’intention de regarder les JOP et celles qui n’en ont pas l’intention.

#### Solution

Le cas où $S$ se réalise se partage entre les événements disjoints $J\cap S$ et $\overline{J}\cap S$. Le sondage donne $P(S)=\frac23$ et la question 1 fournit la probabilité du premier cas. On déduit du total la probabilité du second.

$$
P(\overline{J}\cap S)=P(S)-P(J\cap S)
$$

$$
P(\overline{J}\cap S)=\frac23-\frac{8}{15}
$$

$$
\boxed{P(\overline{J}\cap S)=\frac{2}{15}}
$$

### Q2.b

> [!INDICATION]
> Pour former la probabilité conditionnelle, déterminer la taille relative du groupe de personnes qui ne comptent pas regarder les JOP.

#### Solution

Le groupe de référence est celui des personnes réalisant $\overline{J}$. Sa proportion vaut $1-\frac35$, soit $\frac25$. Dans ce groupe, la proportion de personnes qui déclarent pratiquer une activité sportive régulière est le rapport

$$
P_{\overline{J}}(S)=\frac{P(\overline{J}\cap S)}{P(\overline{J})}
$$

$$
P_{\overline{J}}(S)=\frac{\frac{2}{15}}{\frac25}
$$

$$
\boxed{P_{\overline{J}}(S)=\frac13}
$$

### Q3.a

> [!INDICATION]
> Définir le succès pour un tirage. Utiliser l’hypothèse de remise pour vérifier la répétition des mêmes conditions de tirage.

#### Solution

Chaque tirage constitue une épreuve de Bernoulli. Le succès est l’événement $S$, de probabilité $\frac23$. La remise permet de retrouver la même population à chaque tirage et justifie l’indépendance des 30 épreuves. Comme $X$ compte le nombre de succès,

$$
\boxed{X\sim\mathcal{B}\left(30,\frac23\right)}
$$

### Q3.b

> [!INDICATION]
> Dans la formule de la loi binomiale, attribuer un exposant au nombre de succès demandé et l’autre au nombre d’échecs correspondant.

#### Solution

Un résultat comportant 16 succès comporte aussi 14 échecs. Pour un ordre fixé de ces résultats, l’indépendance donne un produit de 16 facteurs $\frac23$ et de 14 facteurs $\frac13$. Le coefficient $\binom{30}{16}$ compte les choix des places des 16 succès parmi les 30 tirages.

$$
P(X=16)=\binom{30}{16}\left(\frac23\right)^{16}\left(\frac13\right)^{14}
$$

La valeur est d’environ $0{,}046289$. Arrondie au millième, elle donne

$$
\boxed{P(X=16)\approx 0{,}046}
$$

### Q3.c

> [!INDICATION]
> Exprimer la dépense en fonction du nombre de bénéficiaires, puis trouver le premier entier pour lequel elle dépasse le budget.

> [!INDICATION]
> Pour calculer la probabilité d’un dépassement, on peut utiliser le cumul binomial jusqu’au dernier effectif finançable.

#### Solution

La dépense en euros est $380X$. Pour 26 places, elle vaut $9\,880$ euros. Pour 27 places, elle passe à $10\,260$ euros. Elle est croissante avec $X$. L’événement « budget insuffisant » est donc $\{X\ge 27\}$, dont le complémentaire est $\{X\le 26\}$.

$$
P(X\ge 27)=1-P(X\le 26)
$$

On peut aussi additionner directement les probabilités des quatre effectifs qui dépassent le budget.

$$
P(X\ge 27)=\sum_{k=27}^{30}\binom{30}{k}\left(\frac23\right)^k\left(\frac13\right)^{30-k}
$$

Les deux calculs donnent environ $0{,}003297$. Au millième,

$$
\boxed{P(X\ge 27)\approx 0{,}003}
$$

> [!METHODE]
> Pour traduire un seuil exprimé en euros, tester les deux effectifs entiers qui l’encadrent. On obtient ainsi directement l’effectif maximal finançable et le premier effectif pour lequel le budget est insuffisant.

## Exercice 2 — 5 points

**Rappels de cours.** Une solution de $y'=ay+b$ avec $a$ non nul s’obtient en ajoutant une constante particulière à une solution de $y'=ay$. En calcul intégral, on peut encadrer une fonction pour estimer son intégrale ou utiliser une primitive pour obtenir une valeur exacte. Le coefficient $\binom{n}{k}$ compte les sous-ensembles de $k$ éléments d’un ensemble à $n$ éléments.

### Q1

> [!INDICATION]
> Chercher d’abord une solution constante de l’équation. Retrancher cette constante à une solution quelconque ramène à une équation différentielle de la forme $z'=az$.

#### Solution

Une solution constante a une dérivée nulle. Elle doit donc vérifier $-3y+7=0$, ce qui donne la constante $\frac73$. Pour une solution quelconque $y$, posons $z=y-\frac73$. L’équation devient $z'=-3z$. Ainsi, toutes les solutions de l’équation de départ sont de la forme

$$
y(x)=Ce^{-3x}+\frac73
$$

La condition $y(0)=1$ fixe la constante, car $e^0=1$. On obtient $C=-\frac43$. La solution cherchée est donc

$$
f(x)=-\frac43e^{-3x}+\frac73
$$

**Réponse B.**

### Q2

> [!INDICATION]
> Interpréter l’intégrale comme une aire. Découper l’intervalle à chaque graduation entière et chercher, sur chacun des morceaux, une hauteur qui reste sous la courbe et une hauteur qui reste au-dessus.

#### Solution

La courbe de la page 3 est au-dessus de l’axe des abscisses entre les deux bornes. L’intégrale est donc l’aire sous la courbe entre $x=1$ et $x=5$. On lit sur le quadrillage les bornes suivantes pour les hauteurs, en prenant une marge par rapport au tracé.

- Sur $[1;2]$, on lit $2{,}5\le f(x)\le 3{,}6$.
- Sur $[2;3]$, on lit $1{,}5\le f(x)\le 3{,}2$.
- Sur $[3;4]$, on lit $0{,}8\le f(x)\le 2$.
- Sur $[4;5]$, on lit $0{,}5\le f(x)\le 1{,}1$.

Les rectangles associés ont tous une largeur de 1. En additionnant les hauteurs inférieures, on minore l’aire par $5{,}3$. En additionnant les hauteurs supérieures, on la majore par $9{,}9$. Cet encadrement sélectionne **la réponse C ($5\le I\le 10$)**.

> [!METHODE]
> Utiliser les graduations pour choisir des bornes faciles à lire avec une marge. La comparaison des intégrales s’applique sur chaque sous-intervalle. La relation de Chasles permet ensuite d’additionner ces estimations.

### Q3

> [!INDICATION]
> Identifier une primitive de l’intégrande en lisant la notation $g'$. Évaluer cette primitive aux deux bornes.

#### Solution

La fonction $g$ est une primitive de $g'$ sur $[0;2]$. En effet, $x^2+4$ est strictement positif, ce qui assure la dérivabilité de $g$ et la continuité de sa dérivée.

$$
\int_0^2 g'(x)\,\mathrm dx=g(2)-g(0)
$$

Le facteur $x^2$ donne $g(0)=0$. À l’autre borne, l’argument du logarithme est $2^2+4$, soit $8$. On obtient

$$
\int_0^2 g'(x)\,\mathrm dx=4\ln 8
$$

Au dixième, la valeur est $8{,}3$. **Réponse B.**

### Q4

> [!INDICATION]
> Déterminer si changer l’ordre dans lequel les élèves d’un groupe sont énumérés modifie le groupe obtenu.

#### Solution

Le groupe est déterminé par les 5 élèves qui le composent. Si on énumère successivement cinq élèves distincts, on compte $31\times30\times29\times28\times27$ listes. Chaque groupe apparaît dans $5!$ ordres. Le nombre de groupes est donc

$$
\binom{31}{5}=\frac{31\times30\times29\times28\times27}{5!}
$$

**Réponse D.**

### Q5

> [!INDICATION]
> Séparer les élèves qui ont choisi la SES des autres. Compter les deux choix de sous-groupes dont la réunion forme un groupe admissible.

#### Solution

On choisit d’abord 3 élèves parmi les 20 qui ont choisi la SES. Chaque choix peut être complété par n’importe quel choix de 2 élèves parmi les 11 autres, soit les 10 élèves de physique-chimie et l’élève de LLCE espagnol. Chaque groupe admissible correspond à un unique couple de choix. D’après le principe multiplicatif, le nombre de groupes est $\binom{20}{3}\binom{11}{2}$. **Réponse A.**

## Exercice 3 — 6 points

Le programme effectue les premiers calculs sur la suite. L’étude de $f$ permet ensuite de comprendre ce que produit sa répétition, puisque chaque terme s’obtient en appliquant $f$ au précédent.

**Rappels de cours.** La dérivée de $\ln(v(x))$ est $\frac{v'(x)}{v(x)}$ lorsque $v$ est dérivable et strictement positive. Une suite décroissante et minorée converge. Pour une suite définie par itération d’une fonction, la continuité de cette fonction au point limite permet de déterminer l’équation vérifiée par la limite.

### Q1.a

> [!INDICATION]
> Appliquer la relation de récurrence deux fois en partant de $u_0$. Garder la valeur exacte du premier résultat pour calculer le second.

#### Solution

Pour le premier terme calculé, l’argument du logarithme vaut $\frac84$, soit $2$.

$$
u_1=8-\ln 2
$$

On remplace ensuite $u_1$ par cette expression dans la relation de récurrence.

$$
u_2=8-\ln 2-\ln\left(\frac{8-\ln 2}{4}\right)
$$

Au centième,

$$
\boxed{u_1\approx 7{,}31}
$$

$$
\boxed{u_2\approx 6{,}70}
$$

### Q1.b

> [!INDICATION]
> Suivre les deux variables pendant les deux premiers tours. Repérer à quel moment le terme courant est ajouté à l’accumulateur.

#### Solution

Lors du premier tour, `S` reçoit $u_0$ et `u` prend ensuite la valeur $u_1$. Au début du tour d’indice $i$, `u` contient $u_i$ et `S` contient la somme des $i$ termes précédents. L’addition complète la somme jusqu’à $u_i$, puis la mise à jour calcule $u_{i+1}$.

Avec `range(10)`, la boucle effectue dix passages, pour les indices allant de 0 à 9. Le nombre renvoyé est **$u_0+u_1+\cdots+u_9$, la somme des dix premiers termes de la suite**.

### Q1.c

> [!INDICATION]
> Partir de ce que renvoie la fonction actuelle, puis utiliser la définition de la moyenne arithmétique.

#### Solution

Pour tout entier $k\ge 1$, la boucle accumule les $k$ termes voulus. Il suffit de diviser le total par $k$ après la boucle.

```python
from math import log


def mystere(k):
    u = 8
    S = 0
    for _ in range(k):
        S = S + u
        u = u - log(u / 4)
    return S / k
```

Par exemple, pour `k = 1`, la boucle ajoute seulement $u_0$ et la fonction renvoie $8$.

### Q2

> [!INDICATION]
> Dériver le logarithme avec $x/4$ comme fonction intérieure. Écrire ensuite la dérivée de $f$ sous forme d’un quotient dont le dénominateur a un signe connu.

#### Solution

Pour $x>0$, le logarithme est défini et la fonction intérieure $x\mapsto x/4$ a pour dérivée $\frac14$. On obtient

$$
f'(x)=1-\frac{\frac14}{\frac{x}{4}}
$$

$$
f'(x)=\frac{x-1}{x}
$$

Comme $x>0$, le signe de $f'(x)$ est celui de $x-1$. La dérivée est négative avant $1$, nulle en $1$ et positive après $1$. La fonction $f$ décroît strictement sur $]0;1]$, puis croît strictement sur $[1;+\infty[$. Elle atteint donc son minimum en $1$. La valeur $1-\ln(\frac14)$ se simplifie en $1+\ln 4$.

$$
\begin{array}{c|ccccc}
x & 0 & & 1 & & +\infty \\
\hline
f'(x) & & - & 0 & + & \\
\hline
f(x) & & \searrow & 1+\ln 4 & \nearrow &
\end{array}
$$

$$
\boxed{f(1)=1+\ln 4}
$$

### Q3.a

> [!INDICATION]
> Pour l’initialisation, utiliser la valeur du premier terme calculé et le minimum de $f$.

> [!INDICATION]
> Pour propager l’ordre entre deux termes consécutifs, appliquer $f$ aux deux termes. Vérifier d’abord qu’ils se trouvent dans l’intervalle où $f$ est croissante.

#### Solution

On démontre la propriété $1\le u_{n+1}\le u_n$ par récurrence sur $n$.

**Initialisation.** Comme $u_1=f(8)$, le minimum de $f$ minore $u_1$. Ce minimum vaut $1+\ln 4$ et dépasse $1$. De plus, $u_1=8-\ln 2$ et $\ln 2>0$, donc $u_1<u_0$. La propriété est vraie au rang $0$.

**Hérédité.** Supposons la propriété vraie au rang $n$. Les termes $u_{n+1}$ et $u_n$ appartiennent à $[1;+\infty[$. Comme $f$ est croissante sur cet intervalle, on applique $f$ à l’inégalité entre ces deux termes.

$$
f(u_{n+1})\le f(u_n)
$$

Par la définition de la suite, il s’agit de $u_{n+2}\le u_{n+1}$. D’autre part, $u_{n+2}=f(u_{n+1})$ est minoré par $1+\ln 4$, donc $1\le u_{n+2}$. Les deux inégalités donnent la propriété au rang $n+1$.

**Conclusion. Pour tout $n\in\mathbb N$, on a $1\le u_{n+1}\le u_n$.**

> [!METHODE]
> L’initialisation fixe l’ordre des deux premiers termes. La croissance de la fonction itérée propage cet ordre dès lors que les deux termes restent dans son intervalle de croissance.

### Q3.b

> [!INDICATION]
> Dans l’encadrement obtenu, une inégalité compare deux termes consécutifs et l’autre compare la suite à une constante. Associer chacune à une hypothèse du théorème de convergence des suites monotones.

#### Solution

La relation $u_{n+1}\le u_n$ montre que la suite est décroissante. La borne $1\le u_{n+1}$ donne un minorant de tous les termes d’indice au moins 1. Ce minorant vaut aussi pour $u_0$, qui vaut $8$. Le théorème de convergence des suites monotones donne donc **une limite réelle $\ell$ pour $(u_n)$**. En passant à la limite dans la minoration, on a $\ell\ge 1$.

### Q3.c

> [!INDICATION]
> Développer l’équation avec la définition de $f$ et ramener le problème à la recherche d’un zéro du logarithme.

#### Solution

Pour $x>0$, soustraire $x$ de part et d’autre de l’équation $f(x)=x$ donne $\ln(x/4)=0$. Sur $]0;+\infty[$, le logarithme est strictement croissant et $\ln 1=0$. Ainsi, il faut et il suffit que $x/4=1$. Le résultat appartient au domaine de définition.

$$
\boxed{x=4}
$$

### Q3.d

> [!INDICATION]
> Passer à la limite dans l’égalité de récurrence. Vérifier que la limite appartient au domaine où $f$ est continue, puis réutiliser l’équation résolue.

#### Solution

Comme $\ell\ge 1$, le point $\ell$ appartient à $]0;+\infty[$. La fonction $f$ est dérivable sur cet intervalle et donc continue en $\ell$. Par continuité, $f(u_n)$ tend vers $f(\ell)$. La suite décalée $(u_{n+1})$ tend elle aussi vers $\ell$. Par l’égalité $u_{n+1}=f(u_n)$ et l’unicité de la limite, on en déduit

$$
\ell=f(\ell)
$$

L’équation admet une seule solution, établie à la question précédente. Ainsi,

$$
\boxed{\ell=4}
$$

## Exercice 4 — 5 points

On établit l’équation du plan à partir de deux directions qu’il contient. Cette équation permet de localiser l’intersection avec la trajectoire du quatrième drone, puis la dernière question porte sur le trajet de longueur minimale.

**Rappels de cours.** En repère orthonormé, le produit scalaire se calcule en multipliant les coordonnées correspondantes puis en additionnant. Un vecteur normal à un plan est orthogonal à deux vecteurs non colinéaires de ce plan. La distance d’un point au plan est la distance du point à son projeté orthogonal.

### Q1

> [!INDICATION]
> Former deux vecteurs ayant le même point de départ. Tester le même coefficient de proportionnalité sur deux coordonnées.

#### Solution

Pour obtenir les coordonnées de $\overrightarrow{AB}$ et $\overrightarrow{AC}$, on soustrait à chaque fois les coordonnées de $A$ à celles de l’extrémité.

$$
\overrightarrow{AB}=\begin{pmatrix} 5 \\ -1 \\ -13 \end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix} 2 \\ -2 \\ -10 \end{pmatrix}
$$

Dans une égalité $\overrightarrow{AC}=k\overrightarrow{AB}$, la première coordonnée donnerait $k=\frac25$. La deuxième donnerait $k=2$. Ces valeurs incompatibles montrent que les vecteurs sont non colinéaires. **Les trois points $A$, $B$ et $C$ ne sont pas alignés.**

### Q2.a

> [!INDICATION]
> Calculer les produits scalaires de $\vec n$ avec les deux directions trouvées à la question 1.

#### Solution

On utilise les coordonnées $(2;-3;1)$ de $\vec n$. Le produit scalaire avec la première direction vaut

$$
\vec n\cdot\overrightarrow{AB}=2\times5+(-3)\times(-1)+1\times(-13)
$$

Le produit scalaire avec la deuxième direction vaut

$$
\vec n\cdot\overrightarrow{AC}=2\times2+(-3)\times(-2)+1\times(-10)
$$

Les deux produits sont nuls. Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ donnent deux directions non colinéaires de $\mathcal P$ et $\vec n$ est non nul. **Le vecteur $\vec n$ est donc normal à $\mathcal P$.**

### Q2.b

> [!INDICATION]
> Pour un point $M$ de coordonnées quelconques, utiliser l’orthogonalité de $\overrightarrow{AM}$ avec le vecteur normal.

#### Solution

Le plan passant par $A$ et de vecteur normal $\vec n$ est l’ensemble des points $M(x;y;z)$ qui vérifient $\vec n\cdot\overrightarrow{AM}=0$. Les coordonnées de $\overrightarrow{AM}$ sont $x+1$, $y+1$ et $z-17$. La condition s’écrit donc

$$
2(x+1)-3(y+1)+(z-17)=0
$$

On développe et on regroupe les constantes. Une équation cartésienne du plan $\mathcal P$ est

$$
\boxed{2x-3y+z-18=0}
$$

### Q3.a

> [!INDICATION]
> Dans la représentation paramétrique, repérer les coefficients qui indiquent comment les coordonnées changent quand le paramètre augmente d’une unité.

#### Solution

Pour $t=0$, la représentation paramétrique donne le point $D(2;5;1)$. Quand $t$ augmente de $1$, l’abscisse augmente de 3, l’ordonnée de 1 et la cote de 4. Le déplacement correspondant est un vecteur directeur de la droite.

$$
\boxed{\vec v=\begin{pmatrix} 3 \\ 1 \\ 4 \end{pmatrix}}
$$

### Q3.b

> [!INDICATION]
> Un point à la fois sur la droite et dans le plan doit satisfaire l’équation cartésienne du plan avec les trois coordonnées données par un même paramètre.

#### Solution

Un point de la droite a pour coordonnées $(3t+2;t+5;4t+1)$. En les remplaçant dans l’équation du plan, on obtient

$$
2(3t+2)-3(t+5)+(4t+1)-18=0
$$

$$
7t-28=0
$$

Le coefficient de $t$ est non nul, donc l’équation admet une unique solution, $t=4$. En reportant cette valeur dans les trois coordonnées, on obtient **$E(14;9;17)$**, l’unique point d’intersection.

### Q4

> [!INDICATION]
> Identifier ce que représente $F$ par rapport à $D$ et au plan. Calculer ensuite la norme du vecteur qui relie les deux points.

#### Solution

Le point $F$ est l’intersection de $\mathcal P$ avec la perpendiculaire au plan passant par $D$. C’est le projeté orthogonal de $D$ sur $\mathcal P$. En effet, pour tout autre point $M$ du plan, le triangle $DFM$ est rectangle en $F$. Le théorème de Pythagore donne

$$
DM^2=DF^2+FM^2
$$

La distance $DM$ est donc minimale lorsque $M$ est en $F$. Les écarts de coordonnées entre $D$ et $F$ valent $4$, $-6$ et $2$. On calcule la norme dans le repère orthonormé.

$$
DF=\sqrt{4^2+(-6)^2+2^2}
$$

Le nombre sous la racine vaut $56$. Chaque unité du repère représente une centaine de mètres, ce qui donne

$$
\boxed{DF=2\sqrt{14}\ \text{centaines de mètres}}
$$

### Q5

> [!INDICATION]
> Comparer la distance parcourue pendant le temps disponible avec le plus court trajet vers le plan. Exprimer les deux longueurs dans la même unité.

#### Solution

Le point d’arrivée peut être n’importe quel point de $\mathcal P$. Le trajet le plus court relie $D$ à son projeté $F$. En multipliant la valeur numérique de $DF$ par 100, on obtient la distance minimale en mètres.

$$
d_{\min}=200\sqrt{14}\ \mathrm m
$$

Cette distance est d’environ $748{,}33\ \mathrm m$. À $18{,}6\ \mathrm{m\,s^{-1}}$, en $40\ \mathrm s$, la distance maximale atteignable vaut

$$
d_{\max}=18{,}6\times 40\ \mathrm m
$$

On trouve $744\ \mathrm m$, ce qui est inférieur à la distance minimale. Même le trajet jusqu’à $F$ prend environ $40{,}23\ \mathrm s$. **Le drone ne peut pas arriver à temps.**

## Bilan

- Dans un sondage, repérer le groupe de référence de chaque proportion avant d’utiliser l’arbre ou une formule conditionnelle. Pour une loi binomiale, traduire la situation par un événement sur le nombre de succès avant de lancer le calcul.
- Devant une intégrale, chercher une primitive déjà visible dans l’énoncé. Lorsqu’une courbe est donnée, encadrer l’aire à l’aide de rectangles. En dénombrement, identifier les choix qui définissent un groupe et justifier leur combinaison.
- Pour une suite itérée, étudier les variations de la fonction, puis prouver l’encadrement qui assure la monotonie et la minoration de la suite. Une fois la convergence acquise, la continuité donne l’équation du point fixe.
- En géométrie de l’espace, utiliser le vecteur normal pour écrire l’équation du plan. Identifier le projeté orthogonal pour calculer la distance minimale et convertir l’unité du repère avant de faire intervenir la vitesse.

# Bac général Terminale — Mathématiques (spécialité) (mars) — La Réunion sujet 2, jour 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3e5cad1ef233cb8f5102c7390ed29cbd5d866755#diff-9151f70a1cc57b3f4e89d0f99a33921eb30f2edf0267db2d3069d1ea2f59742b) |

## Présentation du sujet

L’épreuve dure quatre heures. Les quatre exercices valent chacun cinq points et la calculatrice en mode examen ou sans mémoire de type collège est autorisée. Les deux parties de l’exercice 1 peuvent se traiter indépendamment.

- L’exercice 1 passe d’un arbre pondéré et de probabilités conditionnelles au dénombrement de succès par une loi binomiale, puis à un seuil calculé avec le logarithme.
- L’exercice 2 demande de justifier des propriétés d’une suite récurrente avant d’identifier sa limite avec une suite géométrique. La dernière question en donne une interprétation algorithmique.
- L’exercice 3 construit une pyramide à partir de coordonnées. Le calcul de son volume s’appuie sur une intersection, une aire et une perpendicularité.
- L’exercice 4 vérifie en cinq QCM des techniques de dérivation, de calcul de limite et de résolution d’équation.

Les calculs de coordonnées et les premières questions de probabilités donnent des points d’entrée courts. La récurrence, la transformation de la suite et le comptage des solutions du premier QCM demandent davantage de rédaction au brouillon. Consacrer environ 50 à 55 minutes par exercice laisse un temps de relecture.

## Exercice 1 — Partie A

L’arbre distingue d’abord le type de matelas, puis la satisfaction. Le poids d’une branche au second niveau est conditionné par l’événement situé au nœud de départ.

### Q1

> [!INDICATION]
> Repérer à quel embranchement correspond chaque donnée. Pour les branches issues d’un même nœud, utiliser la somme des probabilités.

#### Solution

On note $R$ l’événement « le client achète un matelas à ressorts » et $S$ l’événement « le client est satisfait ». Comme chaque client achète un seul matelas, $\overline{R}$ désigne l’achat d’un matelas en mousse. Le poids de la branche qui va de $\overline{R}$ à $S$ est $x=P_{\overline{R}}(S)$.

La première bifurcation est pondérée par $P(R)$ et par son complément à 1. Après $R$, la probabilité de satisfaction est $0{,}9$, donc celle d’insatisfaction est $0{,}1$. Après $\overline{R}$, on complète le poids $x$ de la même façon.

- Du départ vers $R$ avec le poids $0{,}2$.
  - Puis vers $S$ avec le poids $0{,}9$.
  - Puis vers $\overline{S}$ avec le poids $0{,}1$.
- Du départ vers $\overline{R}$ avec le poids $0{,}8$.
  - Puis vers $S$ avec le poids $x$.
  - Puis vers $\overline{S}$ avec le poids $1-x$.

### Q2

> [!INDICATION]
> Recenser les chemins de l’arbre qui se terminent en $S$.

> [!INDICATION]
> Pour chacun de ces chemins, multiplier les poids rencontrés. Relier ensuite leur somme à la proportion de clients satisfaits.

#### Solution

Un client satisfait a acheté soit un matelas à ressorts, soit un matelas en mousse. Les événements $R\cap S$ et $\overline{R}\cap S$ sont disjoints et leur réunion est $S$. La formule des probabilités totales s’écrit

$$
P(S)=P(R)P_R(S)+P(\overline{R})P_{\overline{R}}(S).
$$

Avec les poids de l’arbre, on obtient

$$
0{,}82=0{,}2\times 0{,}9+0{,}8x.
$$

Les clients à la fois satisfaits et acheteurs d’un matelas à ressorts représentent $18\,\%$ de tous les clients. On soustrait cette contribution, puis on divise par la proportion d’acheteurs de matelas en mousse.

$$
x=\frac{0{,}82-0{,}18}{0{,}8}.
$$

Ainsi,

$$
\boxed{x=0{,}8}.
$$

### Q3

> [!INDICATION]
> Identifier l’événement qui est déjà réalisé dans la population où le client est choisi.

> [!INDICATION]
> Pour calculer le numérateur de la probabilité conditionnelle, lire le chemin qui réalise les deux événements à la fois.

#### Solution

Le choix porte sur les clients satisfaits. La probabilité demandée est donc $P_S(R)$. Comme $P(S)>0$, la définition donne

$$
P_S(R)=\frac{P(R\cap S)}{P(S)}.
$$

L’intersection correspond au chemin passant par $R$ puis $S$. On utilise le produit des poids de ce chemin.

$$
P_S(R)=\frac{0{,}2\times 0{,}9}{0{,}82}.
$$

Le quotient vaut environ $0{,}219512$. Au centième près, la réponse est

$$
\boxed{P_S(R)\approx 0{,}22}.
$$

> [!PIEGE]
> Dans $P_S(R)$, l’indice $S$ indique la population de référence. Dans $P_R(S)$, la population de référence est celle des acheteurs de matelas à ressorts.

## Exercice 1 — Partie B

Dans un schéma de Bernoulli, on répète des essais indépendants qui ont la même probabilité de succès. Le coefficient binomial compte le nombre de façons de placer les succès parmi les essais.

### Q1

> [!INDICATION]
> **a.** Identifier un essai, l’événement qui constitue un succès et le nombre de répétitions.

> [!INDICATION]
> **b.** Traduire « au plus trois » par une inégalité. Regarder combien de valeurs de $X$ restent dans l’événement contraire.

#### Solution

**a.** Un essai correspond au choix d’un client, et un succès correspond à sa satisfaction. La loi binomiale est admise par l’énoncé. Ses paramètres sont le nombre de clients choisis, soit 5, et la probabilité de succès pour chacun, soit $0{,}82$.

$$
\boxed{X\sim\mathcal B(5\,;\,0{,}82)}.
$$

**b.** On cherche $p=P(X\le 3)$. L’événement complémentaire regroupe les cas où quatre ou cinq clients sont satisfaits. Pour quatre clients satisfaits, le coefficient $\binom{5}{4}$ compte les positions des quatre succès. La probabilité d’insatisfaction, qui intervient une fois dans ce cas, est $0{,}18$. Pour cinq clients satisfaits, les cinq essais sont des succès.

$$
p=1-\binom{5}{4}(0{,}82)^4(0{,}18)-(0{,}82)^5.
$$

Le calcul donne $0{,}2223505728$. Au millième près,

$$
\boxed{p\approx 0{,}222}.
$$

> [!PIEGE]
> Le cas de trois clients satisfaits est inclus dans « au plus trois ». L’événement contraire commence donc à quatre.

### Q2

> [!INDICATION]
> **a.** Utiliser ce que le modèle avec remise implique pour les événements de satisfaction des différents clients.

> [!INDICATION]
> **b.** Appliquer le logarithme aux deux membres de l’inégalité. Examiner le signe du coefficient de $n$ avant de diviser.

#### Solution

**a.** Pour chaque client choisi, la probabilité de satisfaction vaut $0{,}82$. Le modèle avec remise rend les événements de satisfaction indépendants. La probabilité que les $n$ clients soient tous satisfaits s’obtient en multipliant $n$ fois la même probabilité.

$$
\boxed{p_n=(0{,}82)^n}.
$$

**b.** Les deux membres de l’inégalité $p_n<0{,}01$ sont positifs. Comme le logarithme est strictement croissant et transforme une puissance en produit, la condition équivaut à

$$
n\ln(0{,}82)<\ln(0{,}01).
$$

On divise par le nombre négatif $\ln(0{,}82)$, ce qui inverse le sens de l’inégalité.

$$
n>\frac{\ln(0{,}01)}{\ln(0{,}82)}.
$$

Le quotient vaut environ $23{,}206$, entre 23 et 24. Les effectifs cherchés vérifient donc

$$
\boxed{n\ge 24}.
$$

On vérifie de part et d’autre du seuil que $p_{23}\approx 0{,}010416$ et $p_{24}\approx 0{,}008541$. **Dès que le groupe compte au moins 24 clients, la probabilité qu’ils soient tous satisfaits est strictement inférieure à $1\,\%$.**

## Exercice 2

On étudie une suite donnée par itération d’une fonction. Une minoration et un sens de variation établissent la convergence. La suite auxiliaire permet ensuite de calculer la limite.

### Q1

> [!INDICATION]
> Dans la relation qui donne le terme suivant, prendre l’indice du terme initial.

#### Solution

La donnée initiale est $u_0=8$. La relation de récurrence donne

$$
u_1=\frac{6\times 8+2}{8+5}.
$$

Le numérateur vaut 50 et le dénominateur vaut 13. On obtient

$$
\boxed{u_1=\frac{50}{13}}.
$$

### Q2

> [!INDICATION]
> **a.** Dériver le quotient. Une fois le sens de variation établi, comparer les images de $x$ et de 2.

> [!INDICATION]
> **b.** Dans l’étape d’hérédité, appliquer à $u_n$ l’implication obtenue en a.

#### Solution

**a.** Pour tout $x$ de $[0\,;\,+\infty[$, le dénominateur $x+5$ est strictement positif. La fonction est dérivable et la règle de dérivation d’un quotient donne

$$
f'(x)=\frac{6(x+5)-(6x+2)}{(x+5)^2}.
$$

Les termes en $x$ du numérateur se simplifient.

$$
f'(x)=\frac{28}{(x+5)^2}.
$$

La dérivée est strictement positive. **La fonction $f$ est donc strictement croissante sur $[0\,;\,+\infty[$**. En 2, le numérateur et le dénominateur valent respectivement 14 et 7. Ainsi $f(2)=2$, donc **pour $x>2$, on a $f(x)>2$**.

**b.** On démontre par récurrence que $u_n>2$.

- **Initialisation.** On a $u_0=8$, donc la propriété est vraie au rang 0.
- **Hérédité.** Supposons qu’à un rang $n$, on ait $u_n>2$. Alors $f(u_n)>2$ d’après a. La relation $u_{n+1}=f(u_n)$ donne la propriété au rang suivant.

La propriété est initialisée et héréditaire. Ainsi **$u_n>2$ pour tout $n\in\mathbb N$**.

### Q3

> [!INDICATION]
> **a.** Donner le signe de chacun des facteurs de l’expression de $u_{n+1}-u_n$.

> [!INDICATION]
> **b.** Associer le sens de variation à la borne obtenue dans la preuve par récurrence.

#### Solution

**a.** L’énoncé donne

$$
u_{n+1}-u_n=\frac{(2-u_n)(u_n+1)}{u_n+5}.
$$

D’après la Q2b, le facteur $2-u_n$ est strictement négatif. Les termes $u_n+1$ et $u_n+5$ sont strictement positifs. On en déduit

$$
u_{n+1}-u_n<0.
$$

Ainsi **$(u_n)$ est strictement décroissante**.

**b.** Le théorème de convergence monotone assure qu’une suite décroissante et minorée converge. Ici, 2 est un minorant de tous les termes. **La suite $(u_n)$ converge** vers un réel $\ell$ supérieur ou égal à 2.

### Q4

> [!INDICATION]
> **a.** Utiliser la définition de $v_n$ au rang initial.

> [!INDICATION]
> **b.** Dans $v_{n+1}$, remplacer $u_{n+1}$ par l’expression de l’énoncé. Simplifier le numérateur et le dénominateur du quotient avant de les diviser.

> [!INDICATION]
> **c.** Utiliser l’expression d’un terme général de suite géométrique. Pour retrouver $u_n$, isoler ce terme dans la définition de $v_n$.

#### Solution

**a.** La définition de $v_n$ au rang 0 donne

$$
v_0=\frac{8-2}{8+1}.
$$

Après simplification,

$$
\boxed{v_0=\frac{2}{3}}.
$$

**b.** Écrivons séparément les deux expressions qui entrent dans le calcul de $v_{n+1}$. Leur dénominateur commun est $u_n+5$.

$$
u_{n+1}-2=\frac{(6u_n+2)-2(u_n+5)}{u_n+5}.
$$

Le numérateur se factorise en $4(u_n-2)$. Pour l’autre expression, on obtient

$$
u_{n+1}+1=\frac{(6u_n+2)+(u_n+5)}{u_n+5}.
$$

Son numérateur vaut $7(u_n+1)$. En prenant le quotient, les facteurs $u_n+5$ se simplifient.

$$
v_{n+1}=\frac{4(u_n-2)}{7(u_n+1)}.
$$

D’après la définition de $v_n$, ceci donne

$$
\boxed{v_{n+1}=\frac{4}{7}v_n}.
$$

**La suite $(v_n)$ est géométrique de raison $\frac{4}{7}$.**

**c.** Le terme de rang $n$ d’une suite géométrique est le premier terme multiplié par la raison à la puissance $n$. Ici,

$$
v_n=\frac{2}{3}\left(\frac{4}{7}\right)^n.
$$

La raison est strictement comprise entre 0 et 1. Ses puissances tendent vers 0, donc **$v_n$ tend vers 0**. De plus, chaque terme $v_n$ est au plus égal à $\frac23$, de sorte que $1-v_n$ est positif.

En multipliant la définition de $v_n$ par $u_n+1$, puis en regroupant les termes en $u_n$, on trouve

$$
u_n=\frac{2+v_n}{1-v_n}.
$$

Le numérateur tend vers 2 et le dénominateur vers 1, ce qui donne

$$
\boxed{\lim_{n\to+\infty}u_n=2}.
$$

### Q5

> [!INDICATION]
> Identifier le terme stocké dans la variable `u` pour une valeur donnée de `n`. Repérer ensuite à partir de quelle comparaison la boucle s’arrête.

#### Solution

**La commande `seuil(2.001)` renvoie 14.** La variable `n` est le rang du terme stocké dans `u`. La boucle part de $u_0$ et calcule un terme suivant à chaque passage. Elle s’arrête au premier rang où la condition `u > A` est fausse.

Pour retrouver ce rang, on peut itérer la relation à la calculatrice. Les deux termes qui encadrent le seuil sont

$$
u_{13}\approx 2{,}001386
$$

et

$$
u_{14}\approx 2{,}000792.
$$

La suite est décroissante et $u_{13}$ est encore supérieur à $2{,}001$. **Le rang 14 est le premier pour lequel $u_n\le 2{,}001$.**

> [!METHODE]
> Pour interpréter une boucle de seuil, lire le test de poursuite et sa négation. Le signe strict dans le test `u > A` signifie qu’un terme exactement égal à $A$ déclenche l’arrêt.

## Exercice 3

Le repère est orthonormé, ce qui permet de calculer longueurs et produits scalaires à partir des coordonnées. Les réponses sur le plan et le triangle $ABC$ serviront au calcul du volume.

### Q1

> [!INDICATION]
> Pour un point mobile $M$ de la droite, exprimer $\overrightarrow{AM}$ à l’aide du vecteur directeur et d’un paramètre réel.

#### Solution

Un point $M$ appartient à la droite $(d)$ si et seulement si $\overrightarrow{AM}=t\vec u$ pour un réel $t$.

En ajoutant chaque coordonnée de $t\vec u$ à celle de $A$, on obtient **une représentation paramétrique**

$$
\begin{cases}
x=1\\
y=1+2t\\
z=-t
\end{cases}.
$$

### Q2

> [!INDICATION]
> Introduire les trois expressions en $t$ dans l’équation du plan. Le nombre de solutions de l’équation obtenue donne le nombre de points communs.

#### Solution

Les points de $(d)$ ont les coordonnées obtenues à la Q1. Pour trouver ceux qui appartiennent aussi à $\mathcal P$, on impose l’équation du plan.

$$
1+4(1+2t)+2(-t)+1=0.
$$

Après regroupement, on obtient

$$
6+6t=0.
$$

Le coefficient de $t$ est non nul. Il y a donc une unique solution, $t=-1$. Le point de la droite correspondant à ce paramètre est **$B(1\,;\,-1\,;\,1)$, l’unique point d’intersection**.

### Q3

> [!INDICATION]
> **a.** Former deux vecteurs de même origine à partir des trois points. Tester si l’un est un multiple de l’autre.

> [!INDICATION]
> **b.** Calculer les produits scalaires de $\vec n$ avec les deux vecteurs utilisés en a.

> [!INDICATION]
> **c.** Utiliser le vecteur normal pour fixer les coefficients des variables dans l’équation du plan. Il restera à exploiter les coordonnées d’un point du plan.

#### Solution

**a.** On soustrait les coordonnées de $A$ à celles de $B$.

$$
\overrightarrow{AB}=\begin{pmatrix}
0\\
-2\\
1
\end{pmatrix}.
$$

Avec $C$, on obtient de même

$$
\overrightarrow{AC}=\begin{pmatrix}
0\\
-2\\
-1
\end{pmatrix}.
$$

Pour que $\overrightarrow{AC}$ soit un multiple de $\overrightarrow{AB}$, leurs deuxièmes coordonnées imposeraient un coefficient multiplicateur égal à 1. Les troisièmes coordonnées sont différentes. Les deux vecteurs sont donc non colinéaires. **Les points $A$, $B$ et $C$ déterminent un plan.**

**b.** Le vecteur $\vec n$ est non nul et seule sa première coordonnée est non nulle. Les premières coordonnées des deux vecteurs du plan sont nulles. Le produit scalaire avec chacun donne

$$
\vec n\cdot\overrightarrow{AB}=0
$$

et

$$
\vec n\cdot\overrightarrow{AC}=0.
$$

Les deux directions étant non colinéaires, **$\vec n$ est normal au plan $(ABC)$**.

**c.** Si un plan a un vecteur normal de coordonnées $(a\,;\,b\,;\,c)$, il admet une équation de la forme $ax+by+cz+d=0$. Pour $\vec n$, cela donne $x+d=0$.

En remplaçant $x$ par l’abscisse de $A$, on trouve $d=-1$. On en déduit **une équation de $(ABC)$**

$$
\boxed{x-1=0}.
$$

### Q4

> [!INDICATION]
> **a.** Comparer les carrés des longueurs des deux côtés issus de $A$.

> [!INDICATION]
> **b.** Calculer les coordonnées du milieu de $[BC]$. Utiliser la nature du triangle pour reconnaître la hauteur associée à cette base.

#### Solution

**a.** Dans le repère orthonormé, le carré de la norme d’un vecteur est la somme des carrés de ses coordonnées. Pour les deux côtés issus de $A$, on trouve

$$
AB^2=0^2+(-2)^2+1^2
$$

et

$$
AC^2=0^2+(-2)^2+(-1)^2.
$$

Les deux sommes valent 5, donc les côtés $[AB]$ et $[AC]$ ont même longueur. **Le triangle $ABC$ est isocèle en $A$.**

**b.** La moyenne des coordonnées de $B$ et de $C$ donne $H(1\,;\,-1\,;\,0)$.

Entre $A$ et $H$, seule la deuxième coordonnée varie. Entre $B$ et $C$, seule la troisième coordonnée varie. Ainsi $BC=2$ et

$$
\boxed{AH=2}.
$$

Dans le triangle isocèle en $A$, la médiane $[AH]$ issue du sommet principal est aussi une hauteur. L’aire du triangle de base $[BC]$ se calcule par

$$
\mathcal A_{ABC}=\frac{BC\times AH}{2}.
$$

On obtient **2 unités d’aire**.

### Q5

> [!INDICATION]
> **a.** Comparer le vecteur directeur de $(BD)$ au vecteur normal de $(ABC)$. Repérer le sommet et le pied de la hauteur.

> [!INDICATION]
> **b.** Associer l’aire de la base $ABC$ à la distance de $D$ à ce plan.

#### Solution

**a.** Le point $D$ est en dehors du plan $(ABC)$, car son abscisse est 0 et le plan est d’équation $x-1=0$. De $B$ à $D$, seule la première coordonnée change, de 1 à 0. On a donc

$$
\overrightarrow{BD}=-\vec n.
$$

La droite $(BD)$ est ainsi perpendiculaire à $(ABC)$. Elle passe par $D$ et rencontre la base en $B$. **Elle porte la hauteur de la pyramide issue du sommet $D$.**

**b.** La longueur de la hauteur est $BD=1$. La formule du volume donnée dans l’énoncé devient

$$
V=\frac{1}{3}\mathcal A_{ABC}\times BD.
$$

L’aire de la base vaut 2. Le volume est donc

$$
\boxed{V=\frac{2}{3}}
$$

en unités de volume.

## Exercice 4

Sur la copie, chaque réponse se donne par une lettre. Les justifications qui suivent permettent de retrouver les choix à partir des fonctions et des équations du sujet.

### Q1

> [!INDICATION]
> Étudier les variations de $f$ avant de compter les intersections de sa courbe avec la droite horizontale donnée par le second membre.

> [!INDICATION]
> Comparer le niveau demandé au minimum de $f$. Chercher une valeur au-dessus du niveau de chaque côté du minimum pour appliquer le théorème des valeurs intermédiaires.

#### Solution

La fonction est $f(x)=2x\mathrm e^x$. Par dérivation d’un produit,

$$
f'(x)=2(x+1)\mathrm e^x.
$$

L’exponentielle est strictement positive, donc $f$ est strictement décroissante sur $]-\infty\,;\,-1]$ et strictement croissante sur $[-1\,;\,+\infty[$. Son minimum est atteint en $-1$.

$$
f(-1)=-\frac{2}{\mathrm e}.
$$

Ce minimum vaut environ $-0{,}73576$ et se situe sous le niveau $-\frac{73}{100}$. À gauche du minimum, on a $f(-2)\approx -0{,}54134$, au-dessus de ce niveau. À droite, on a $f(0)=0$, également au-dessus.

La fonction est continue. Le théorème des valeurs intermédiaires donne une solution dans $]-2\,;\,-1[$ et une autre dans $]-1\,;\,0[$. Chacun des deux intervalles de stricte monotonie contient au plus une solution. **Réponse c. L’équation a deux solutions.**

### Q2

> [!INDICATION]
> Écrire l’inverse de l’exponentielle comme une exponentielle. Étudier les deux facteurs du produit quand $x$ tend vers $-\infty$.

#### Solution

En utilisant l’identité $\frac{1}{\mathrm e^x}=\mathrm e^{-x}$, on réécrit

$$
g(x)=(x+1)\mathrm e^{-x}.
$$

En $-\infty$, le facteur $x+1$ tend vers $-\infty$. L’exposant $-x$ devient arbitrairement grand, donc $\mathrm e^{-x}$ tend vers $+\infty$. On obtient pour le produit

$$
\boxed{\lim_{x\to-\infty}g(x)=-\infty}.
$$

**Réponse a.**

### Q3

> [!INDICATION]
> Dériver $h$ deux fois. Factoriser par l’exponentielle pour étudier le signe de la dérivée seconde.

#### Solution

La fonction est $h(x)=(4x-16)\mathrm e^{2x}$. La dérivée de $\mathrm e^{2x}$ est $2\mathrm e^{2x}$. En appliquant la règle du produit, on trouve

$$
h'(x)=(8x-28)\mathrm e^{2x}.
$$

En dérivant de nouveau et en factorisant,

$$
h''(x)=16(x-3)\mathrm e^{2x}.
$$

Le facteur $16\mathrm e^{2x}$ est strictement positif. La dérivée seconde est donc négative lorsque $x<3$ et positive lorsque $x>3$. La courbe passe de la concavité à la convexité à l’abscisse 3. **Réponse b. La courbe possède un point d’inflexion d’abscisse 3.**

> [!METHODE]
> Pour établir une inflexion par la dérivée seconde, étudier son signe de chaque côté de l’abscisse où elle s’annule.

### Q4

> [!INDICATION]
> Dans la formule de la tangente au point d’abscisse $a$, calculer séparément la valeur de la fonction et sa dérivée en $a$.

#### Solution

Une équation de la tangente à la courbe de $k$ au point d’abscisse $a$ est

$$
y=k(a)+k'(a)(x-a).
$$

Ici $k(x)=3\ln(x)-x$. Pour $x>0$, on a

$$
k'(x)=\frac{3}{x}-1.
$$

Comme $\ln(\mathrm e)=1$, on trouve $k(\mathrm e)=3-\mathrm e$. La pente $k'(\mathrm e)$ vaut $\frac{3-\mathrm e}{\mathrm e}$. La tangente s’écrit donc

$$
y=3-\mathrm e+\frac{3-\mathrm e}{\mathrm e}(x-\mathrm e).
$$

En développant, le terme constant se simplifie, ce qui donne

$$
\boxed{y=\frac{3-\mathrm e}{\mathrm e}x}.
$$

**Réponse b.**

### Q5

> [!INDICATION]
> Prendre $\ln(x)$ comme inconnue intermédiaire. Résoudre l’équation obtenue, puis revenir aux valeurs de $x$.

#### Solution

On pose $t=\ln(x)$. Comme le logarithme réalise une bijection de $]0\,;\,+\infty[$ vers $\mathbb R$, chaque solution réelle en $t$ donnera exactement une solution positive en $x$. L’équation en $t$ est

$$
t^2+10t+21=0.
$$

Les nombres 3 et 7 ont pour somme 10 et pour produit 21, d’où la factorisation

$$
(t+3)(t+7)=0.
$$

Les solutions pour $t$ sont $-3$ et $-7$. On utilise $x=\mathrm e^t$ pour revenir à l’inconnue initiale.

$$
\boxed{\mathcal S=\{\mathrm e^{-3},\,\mathrm e^{-7}\}}.
$$

**Réponse c. Il y a deux solutions.**

## Bilan

Pour refaire des questions de probabilités, traduire d’abord l’événement en mots ou en chemins. Ainsi, on peut choisir entre une somme de chemins, un conditionnement et un passage à l’événement contraire. Un seuil de probabilité se contrôle en comparant les deux effectifs entiers qui l’encadrent.

Pour une suite définie par récurrence, la minoration, le sens de variation et la valeur de la limite répondent à trois questions distinctes. Si une suite auxiliaire est introduite, chercher à exprimer un terme en fonction du précédent, puis à revenir à la suite de départ.

En géométrie, l’indépendance des directions du plan se vérifie avant de chercher une normale. En analyse, le signe de la dérivée seconde et les valeurs aux extrémités des intervalles de monotonie sont les repères à retrouver pour les questions sur les points d’inflexion et le nombre de solutions.

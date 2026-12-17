# Bac général Terminale — Mathématiques (spécialité) — Asie, jour 2, session 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e55b212be44f9b79115acdbb0ef2a3c43631218f#diff-9a71a45b8e6680df0216397f82eb124584d54224f89eaa30d12369ff2f4c42ec) |

## Présentation du sujet

L’épreuve dure quatre heures. Les quatre exercices sont indépendants et valent chacun cinq points. La calculatrice est autorisée dans les conditions indiquées sur le sujet.

- **Exercice 1.** L’étude d’une fonction rationnelle permet d’encadrer une suite récurrente. La fin de l’exercice relie sa limite à un algorithme de seuil et demande de démontrer une formule explicite.
- **Exercice 2.** Les lancers-francs servent à calculer des probabilités binomiales. L’étude d’un polynôme permet ensuite de déterminer la probabilité de réussite individuelle nécessaire pour atteindre un objectif sur trois lancers.
- **Exercice 3.** On détermine les éléments géométriques utiles au calcul d’un volume. Les coordonnées donnent accès à l’équation d’un plan, à la hauteur du tétraèdre et à l’aire de sa base.
- **Exercice 4.** Cinq affirmations à justifier mobilisent la convexité, le dénombrement, les probabilités conditionnelles et les équations différentielles.

Un découpage possible est de prévoir 55 minutes par exercice et 20 minutes pour la relecture. Les premières questions sur la loi binomiale et les calculs de vecteurs donnent des points d’entrée directs. Garder du temps pour rédiger l’hérédité de l’exercice 1 et distinguer, dans l’exercice 4, la vérification d’une solution particulière de la recherche de toutes les solutions.

## Exercice 1 — Partie A

Le signe de la dérivée donne les variations sur l’intervalle de définition. Les valeurs portées aux bornes exclues se justifient par des limites.

### Q1

> [!INDICATION]
> Dériver le quotient, puis simplifier le numérateur avant d’étudier le signe de la dérivée.

> [!INDICATION]
> Pour les limites, isoler une constante dans l’expression de $f$. Examiner le signe du dénominateur quand $x$ s’approche de $\frac32$ par la gauche.

#### Solution

La double barre en $x=\frac32$ marque l’annulation du dénominateur $2x-3$. Sur $]-\infty\,;\frac32[$, ce dénominateur est non nul et la formule de dérivation d’un quotient donne

$$
f'(x)=\frac{(2x-3)-2(x-2)}{(2x-3)^2}
$$

Le numérateur se réduit à $1$. Le dénominateur est le carré d’un réel non nul. Ainsi, **$f$ est strictement croissante sur $]-\infty\,;\frac32[$**.

Pour les limites, la décomposition suivante sépare une constante et un terme qui dépend de $x$.

$$
f(x)=\frac12+\frac{1}{2(3-2x)}
$$

Lorsque $x$ tend vers $-\infty$, $3-2x$ tend vers $+\infty$, donc le terme ajouté à $\frac12$ tend vers $0$.

$$
\lim_{x\to-\infty}f(x)=\frac12
$$

Pour $x<\frac32$, $3-2x$ est positif et tend vers $0$ lorsque $x$ se rapproche de $\frac32$. Son inverse tend donc vers $+\infty$.

$$
\lim_{x\to(\frac32)^-}f(x)=+\infty
$$

$$
\begin{array}{c|cccc}
x & -\infty & & & \tfrac32 \\ \hline
f'(x) & & + & & \Vert \\ \hline
f(x) & \tfrac12 & \nearrow & +\infty & \Vert
\end{array}
$$

### Q2

> [!INDICATION]
> Comparer l’image de $x\in[0\,;1]$ aux images des deux bornes en utilisant le sens de variation.

#### Solution

La croissance sur $[0\,;1]$ place $f(x)$ entre $f(0)$ et $f(1)$. On calcule

$$
f(0)=\frac23
$$

$$
f(1)=1
$$

L’intervalle $[\frac23\,;1]$ est contenu dans $[0\,;1]$. **Pour tout $x$ de $[0\,;1]$, $f(x)$ appartient à $[0\,;1]$.**

> [!METHODE]
> Si une fonction envoie un intervalle dans lui-même, une suite obtenue en l’appliquant à chaque étape reste dans cet intervalle dès qu’elle y commence.

## Exercice 1 — Partie B

### Q1

> [!INDICATION]
> Prendre pour propriété de récurrence toute l’inégalité demandée, puis la vérifier au rang $0$ à l’aide de $u_0$ et de $u_1$.

> [!INDICATION]
> À l’étape d’hérédité, comparer les images des deux termes successifs et contrôler à quel intervalle elles appartiennent.

#### Solution

**Initialisation.** Le terme de départ est $u_0=0$ et sa première image est $u_1=\frac23$. On a donc $0\le u_0\le u_1\le 1$.

**Hérédité.** Supposons que $0\le u_n\le u_{n+1}\le 1$ pour un entier naturel $n$. D’après la partie A, les images de $u_n$ et de $u_{n+1}$ appartiennent à $[0\,;1]$.

En outre, la croissance de $f$ donne

$$
f(u_n)\le f(u_{n+1})
$$

Ces deux images sont respectivement $u_{n+1}$ et $u_{n+2}$. On obtient $0\le u_{n+1}\le u_{n+2}\le 1$, ce qui établit la propriété au rang suivant.

**Conclusion. Pour tout entier naturel $n$, on a $0\le u_n\le u_{n+1}\le 1$.**

### Q2

> [!INDICATION]
> Relever dans l’inégalité de Q1 les deux informations nécessaires au théorème de convergence monotone.

#### Solution

L’inégalité $u_n\le u_{n+1}$ prouve que la suite est croissante. La borne $u_n\le 1$ montre qu’elle est majorée. D’après le théorème de convergence monotone, **$(u_n)$ converge**. Tous ses termes étant compris entre $0$ et $1$, sa limite appartient à $[0\,;1]$.

### Q3

> [!INDICATION]
> Éliminer le dénominateur de $f(x)=x$ après s’être assuré qu’il est non nul sur l’intervalle donné. Chercher une identité remarquable.

#### Solution

Sur $[0\,;1]$, $2x-3$ est strictement négatif. En multipliant l’équation par ce nombre, on obtient une équation équivalente.

$$
x-2=x(2x-3)
$$

$$
2x^2-4x+2=0
$$

$$
2(x-1)^2=0
$$

La seule solution est $x=1$. L’énoncé admet que $\ell$ résout cette équation, donc **$\ell=1$**.

> [!METHODE]
> Dans une récurrence de la forme $u_{n+1}=f(u_n)$, si la suite converge et si $f$ est continue en sa limite, le passage à la limite donne l’équation du point fixe. Ici, la continuité découle du fait que le dénominateur est non nul sur $[0\,;1]$.

### Q4

> [!INDICATION]
> Identifier ce que représente la variable `u` lorsque le programme teste la condition de boucle. Traduire ensuite la condition de sortie.

#### Solution

La variable `u` contient $u_n$ au moment de chaque test. Elle vaut $u_0$ au départ et le corps de boucle applique une fois $f$ tout en augmentant `n` d’une unité.

Pour $h=0{,}0001$, le programme continue tant que $u_n<0{,}9999$. Le premier test qui échoue a donc lieu à un rang où $u_n\ge 0{,}9999$. La valeur renvoyée signifie que $u_{4\,999}<0{,}9999$ et que $u_{5\,000}\ge 0{,}9999$.

**Le rang $5\,000$ est le premier où l’écart à la limite $1$ est au plus $10^{-4}$.** Comme la suite est croissante et reste sous $1$, tous les termes suivants vérifient aussi cette précision.

### Q5.a

> [!INDICATION]
> Compter le terme de rang zéro parmi les quatre premiers. Pour chaque nouveau terme, remplacer l’argument de $f$ par la fraction trouvée au rang précédent.

#### Solution

Sous forme irréductible, le terme initial vaut $\frac01$ et sa première image vaut $\frac23$. Pour les deux termes suivants, on met au même dénominateur dans le numérateur et dans le dénominateur du quotient.

$$
\begin{aligned}
u_2&=\frac{\frac23-2}{2\cdot\frac23-3} \\
&=\frac{-4/3}{-5/3} \\
&=\frac45
\end{aligned}
$$

$$
\begin{aligned}
u_3&=\frac{\frac45-2}{2\cdot\frac45-3} \\
&=\frac{-6/5}{-7/5} \\
&=\frac67
\end{aligned}
$$

$$
\begin{array}{c|cccc}
n & 0 & 1 & 2 & 3 \\ \hline
u_n & \frac01 & \frac23 & \frac45 & \frac67
\end{array}
$$

Dans chaque fraction, le numérateur et le dénominateur sont consécutifs, donc premiers entre eux.

### Q5.b

> [!INDICATION]
> Observer séparément l’évolution des numérateurs et celle des dénominateurs. Exprimer chacun d’eux à partir du rang.

> [!INDICATION]
> Injecter la formule conjecturée dans $f(u_n)$, puis mettre le quotient sous la forme attendue au rang $n+1$.

#### Solution

Les numérateurs sont les entiers pairs à partir de $0$. Chaque dénominateur est supérieur de $1$ au numérateur correspondant. On conjecture donc $u_n=\frac{2n}{2n+1}$.

**Initialisation.** Pour $n=0$, la formule donne $\frac01$, qui vaut bien $u_0$.

**Hérédité.** Supposons la formule vraie au rang $n$. On substitue $\frac{2n}{2n+1}$ à $u_n$ dans la relation de récurrence, puis on multiplie les deux termes du quotient par $2n+1$.

$$
\begin{aligned}
u_{n+1}&=\frac{2n-2(2n+1)}{4n-3(2n+1)} \\
&=\frac{-2n-2}{-2n-3} \\
&=\frac{2(n+1)}{2(n+1)+1}
\end{aligned}
$$

Le dernier dénominateur est positif et l’expression est bien celle du rang $n+1$. **Par récurrence**, pour tout entier naturel $n$, on a

$$
\boxed{u_n=\frac{2n}{2n+1}}
$$

La formule permet de contrôler le seuil de Q4. L’écart à la limite est

$$
1-u_n=\frac{1}{2n+1}
$$

Il est au plus $10^{-4}$ lorsque $2n+1\ge 10\,000$. Le premier entier naturel qui vérifie cette inégalité est bien $5\,000$.

## Exercice 2 — Partie A

Un schéma de Bernoulli répète une épreuve à deux issues avec une probabilité de succès constante et des répétitions mutuellement indépendantes. L’énoncé indique seulement que les lancers sont « indépendants deux à deux ». Cela ne garantit pas que l’on puisse multiplier les probabilités pour une série entière de trois ou de seize lancers. On ajoute donc l’hypothèse d’indépendance mutuelle dans les deux parties.

### Q1

> [!INDICATION]
> Repérer l’issue appelée « succès », sa probabilité et le nombre de répétitions. Identifier ensuite ce que compte $X$.

#### Solution

Le succès correspond à un lancer réussi, de probabilité $0{,}492$. Avec les hypothèses du modèle, $X$ compte les succès d’un schéma de Bernoulli à seize épreuves, donc

$$
\boxed{X\sim\mathcal B(16\,;0{,}492)}
$$

### Q2

> [!INDICATION]
> Utiliser l’espérance d’une loi binomiale. Pour l’interpréter, penser à de nombreuses séries du même nombre de lancers.

#### Solution

Une variable de Bernoulli vaut $1$ en cas de succès et $0$ en cas d’échec. Son espérance est donc la probabilité de succès $p$. Comme $X$ est la somme des seize variables qui indiquent la réussite à chaque lancer, son espérance est la somme de leurs espérances.

$$
\mathbb E(X)=16\times 0{,}492
$$

$$
\boxed{\mathbb E(X)=7{,}872}
$$

**Sur un grand nombre de séries de seize lancers dans les mêmes conditions, le joueur en réussit en moyenne environ $7{,}872$ par série.**

### Q3

> [!INDICATION]
> Choisir les places des succès. Pour une disposition fixée, multiplier les probabilités des réussites et celles des échecs.

#### Solution

Une disposition comportant cinq succès contient onze échecs. La probabilité d’un échec est $0{,}508$. Il y a $\binom{16}{5}$ choix pour les positions des succès et tous les scénarios ainsi formés ont la même probabilité. Par la loi binomiale,

$$
P(X=5)=\binom{16}{5}(0{,}492)^5(0{,}508)^{11}
$$

On arrondit le résultat au millième.

$$
\boxed{P(X=5)\simeq 0{,}073}
$$

### Q4

> [!INDICATION]
> Traduire « au moins six » par une inégalité, puis comparer le nombre de termes à additionner dans cet événement et dans son contraire.

#### Solution

L’événement demandé correspond à $X\ge 6$. Son contraire, noté $C$, correspond à $X\le 5$, puisque $X$ est entier. On additionne les probabilités de zéro à cinq réussites.

$$
P(C)=\sum_{k=0}^{5}\binom{16}{k}(0{,}492)^k(0{,}508)^{16-k}
$$

$$
P(X\ge 6)=1-P(C)
$$

$$
\boxed{P(X\ge 6)\simeq 0{,}883}
$$

> [!PIEGE]
> Le seuil est inclus dans « au moins ». Le calcul de l’événement contraire s’arrête donc au nombre entier juste inférieur.

## Exercice 2 — Partie B

Pour chaque valeur de $p$, on suppose les trois lancers mutuellement indépendants, avec la même probabilité de succès $p$ à chaque lancer. La probabilité de réussir au moins deux lancers devient une fonction que l’on peut étudier sur $[0\,;1]$.

### Q1

> [!INDICATION]
> Chercher combien de réussites peuvent être comptées entre une série entièrement manquée et une série entièrement réussie.

#### Solution

Au cours des trois lancers, le nombre de réussites appartient à **$\{0,1,2,3\}$**. Dans le modèle retenu, si $0<p<1$, chacune de ces valeurs peut se produire avec une probabilité positive.

Pour $p=0$, les trois lancers sont manqués avec certitude et le nombre de réussites vaut $0$. Pour $p=1$, les trois lancers sont réussis avec certitude et le nombre de réussites vaut $3$.

### Q2

> [!INDICATION]
> Pour exactement deux réussites, compter les positions possibles du lancer manqué. Examiner la probabilité de chaque scénario.

#### Solution

En notant $S$ une réussite et $E$ un échec, les scénarios sont $SSE$, $SES$ et $ESS$. Par indépendance mutuelle des trois lancers, chacun a pour probabilité $p^2(1-p)$. Comme ces scénarios sont disjoints, on additionne leurs probabilités.

$$
\boxed{P(Y=2)=3p^2(1-p)}
$$

### Q3

> [!INDICATION]
> Répartir les succès parmi les trois lancers pour chaque valeur de $Y$. Pour une réussite, choisir sa place comme on a choisi celle de l’échec en Q2.

#### Solution

Le scénario de trois échecs est unique, de même que celui de trois réussites. Pour une seule réussite, on peut choisir sa position de trois façons et chaque scénario a une probabilité $p(1-p)^2$. La valeur pour deux réussites a été calculée en Q2. Ces calculs donnent la loi binomiale de paramètres $3$ et $p$, présentée ci-dessous.

$$
\begin{array}{c|cccc}
k & 0 & 1 & 2 & 3 \\ \hline
P(Y=k) & (1-p)^3 & 3p(1-p)^2 & 3p^2(1-p) & p^3
\end{array}
$$

### Q4

> [!INDICATION]
> Sélectionner dans le tableau les issues compatibles avec « au moins deux », puis développer l’expression obtenue.

#### Solution

L’événement $\{Y\ge 2\}$ est la réunion des deux événements disjoints $\{Y=2\}$ et $\{Y=3\}$. En additionnant les deux probabilités du tableau, on obtient

$$
P(Y\ge 2)=3p^2(1-p)+p^3
$$

Dans le développement du premier terme, le terme en $p^3$ a pour coefficient $-3$. Il s’ajoute au $p^3$ provenant des trois réussites.

$$
\boxed{P(Y\ge 2)=-2p^3+3p^2}
$$

### Q5.a

> [!INDICATION]
> Dériver le polynôme, factoriser la dérivée et lire le signe de chacun des facteurs sur $[0\,;1]$.

#### Solution

Pour $x\in[0\,;1]$, la dérivation du polynôme donne

$$
\begin{aligned}
f'(x)&=-6x^2+6x \\
&=6x(1-x)
\end{aligned}
$$

Les facteurs $x$ et $1-x$ sont positifs sur $]0\,;1[$. La dérivée est donc strictement positive sur l’intervalle ouvert et nulle aux bornes. **$f$ est strictement croissante sur $[0\,;1]$.**

Les valeurs $f(0)=0$ et $f(1)=1$ complètent le tableau.

$$
\begin{array}{c|ccc}
x & 0 & & 1 \\ \hline
f'(x) & 0 & + & 0 \\ \hline
f(x) & 0 & \nearrow & 1
\end{array}
$$

### Q5.b

> [!INDICATION]
> Chercher la propriété qui garantit que la valeur est atteinte entre les bornes, puis celle qui empêche qu’elle soit atteinte deux fois.

#### Solution

La fonction polynomiale $f$ est continue sur $[0\,;1]$. Le nombre $0{,}9$ est strictement compris entre les images des bornes. Par le théorème des valeurs intermédiaires, l’équation $f(x)=0{,}9$ possède au moins une solution dans $]0\,;1[$.

Deux arguments distincts ont des images distinctes puisque $f$ est strictement croissante. **Il existe donc un unique $\alpha\in[0\,;1]$ tel que $f(\alpha)=0{,}9$.**

### Q5.c

> [!INDICATION]
> À la calculatrice, chercher deux centièmes consécutifs dont les images sont de part et d’autre de $0{,}9$.

#### Solution

Un tableau de valeurs au pas de $0{,}01$ conduit à tester $0{,}80$ et $0{,}81$. On obtient

$$
f(0{,}80)=0{,}896
$$

$$
f(0{,}81)=0{,}905418
$$

Comme $f(0{,}80)<0{,}9$ et $f(0{,}81)>0{,}9$, la stricte croissance donne l’encadrement **$0{,}80<\alpha<0{,}81$**. La différence entre les bornes est $0{,}01$.

### Q5.d

> [!INDICATION]
> Relier $f(p)$ à l’événement de Q4 et utiliser la croissance de $f$ pour interpréter la valeur seuil.

#### Solution

Dans le modèle, $p$ est la probabilité de réussir un lancer et $f(p)$ celle d’en réussir au moins deux sur trois. Au seuil $p=\alpha$, cette seconde probabilité vaut exactement $0{,}9$.

Par stricte croissance de $f$, l’intervalle $[\alpha\,;1]$ rassemble toutes les valeurs de $p$ qui permettent d’atteindre l’objectif. **$\alpha$ est la probabilité minimale de réussite par lancer pour avoir au moins neuf chances sur dix d’en réussir deux ou plus sur trois.**

## Exercice 3

Deux directions non colinéaires définissent les directions d’un plan. Un vecteur normal permet ensuite d’obtenir une équation du plan et de paramétrer une droite perpendiculaire. Le calcul du volume combine la distance du sommet au plan de la base et l’aire du triangle de base.

### Q1.a

> [!INDICATION]
> Former deux vecteurs de même origine parmi les points donnés. Vérifier si un même coefficient permet de passer de l’un à l’autre.

#### Solution

En retranchant les coordonnées de $A$ à celles de $B$ puis de $C$, on trouve

$$
\overrightarrow{AB}=(-2\,;1\,;-2)
$$

$$
\overrightarrow{AC}=(1\,;-1\,;3)
$$

Pour obtenir la première coordonnée de $\overrightarrow{AB}$ à partir de celle de $\overrightarrow{AC}$, le coefficient devrait être $-2$. La deuxième coordonnée imposerait le coefficient $-1$.

Les vecteurs sont donc non colinéaires. **$A$, $B$ et $C$ définissent un plan.**

### Q1.b

> [!INDICATION]
> Tester l’orthogonalité de $\vec n$ à chacune des deux directions trouvées dans le plan.

#### Solution

Dans un repère orthonormé, le produit scalaire s’obtient en additionnant les produits des coordonnées correspondantes.

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AB}&=1\cdot(-2)+4\cdot 1+1\cdot(-2) \\
&=0
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AC}&=1\cdot 1+4\cdot(-1)+1\cdot 3 \\
&=0
\end{aligned}
$$

Le vecteur $\vec n$ est non nul et orthogonal à deux directions non colinéaires du plan. **Il est donc normal à $(ABC)$.**

### Q1.c

> [!INDICATION]
> Pour un point quelconque $M$ du plan, traduire l’orthogonalité de $\overrightarrow{AM}$ au vecteur normal.

#### Solution

Un point $M(x\,;y\,;z)$ appartient au plan passant par $A$ et de vecteur normal $\vec n$ exactement lorsque $\overrightarrow{AM}\cdot\vec n=0$. Les coordonnées de $\overrightarrow{AM}$ sont $(x-1\,;y-2\,;z-3)$. La condition s’écrit

$$
(x-1)+4(y-2)+(z-3)=0
$$

En regroupant les constantes, on trouve l’équation cartésienne

$$
\boxed{x+4y+z-12=0}
$$

### Q2.a

> [!INDICATION]
> Utiliser le vecteur normal au plan comme direction de la droite, puis choisir $D$ comme point de départ.

#### Solution

Une droite perpendiculaire au plan a pour direction un vecteur normal à ce plan. La droite $(d)$ est donc l’ensemble des points $M$ tels que $\overrightarrow{DM}=t\vec n$ pour un réel $t$. En passant aux coordonnées de $M$, on obtient la représentation paramétrique

$$
\begin{cases}
x=3+t \\
y=-2+4t \\
z=-1+t
\end{cases}
$$

Les trois coordonnées utilisent la même valeur de $t$. Pour $t=0$, on retrouve le point $D$.

### Q2.b

> [!INDICATION]
> Le projeté doit appartenir à la droite et au plan. Utiliser les expressions paramétriques des coordonnées dans l’équation du plan.

#### Solution

Sur $(d)$, le point de paramètre $t$ appartient aussi à $(ABC)$ lorsque

$$
(3+t)+4(-2+4t)+(-1+t)-12=0
$$

$$
18t-18=0
$$

L’unique paramètre est $t=1$. En le reportant dans les trois expressions de Q2.a, on obtient $x=4$, $y=2$ et $z=0$. **Le projeté orthogonal est $H(4\,;2\,;0)$.**

### Q2.c

> [!INDICATION]
> Exprimer la distance à l’aide du pied de la perpendiculaire et utiliser la norme du vecteur correspondant.

#### Solution

La distance au plan est la longueur du segment qui relie $D$ à son projeté orthogonal $H$. On a $\overrightarrow{DH}=(4-3\,;2-(-2)\,;0-(-1))$, soit $(1\,;4\,;1)$. On calcule

$$
\begin{aligned}
DH&=\sqrt{1^2+4^2+1^2} \\
&=\sqrt{18} \\
&=3\sqrt2
\end{aligned}
$$

**La distance de $D$ au plan $(ABC)$ est $3\sqrt2$ unités de longueur.**

### Q3.a

> [!INDICATION]
> Calculer le produit scalaire de $\overrightarrow{AB}$ et de $\overrightarrow{AC}$ avec leurs coordonnées. Utiliser ensuite sa formule en fonction de l’angle.

#### Solution

Dans le repère orthonormé, les longueurs $AB$ et $AC$ sont les normes des deux vecteurs calculés en Q1.a.

$$
AB=\sqrt{(-2)^2+1^2+(-2)^2}
$$

$$
AC=\sqrt{1^2+(-1)^2+3^2}
$$

On trouve $AB=3$ et $AC=\sqrt{11}$. Leur produit scalaire est

$$
\begin{aligned}
\overrightarrow{AB}\cdot\overrightarrow{AC}&=(-2)\cdot 1+1\cdot(-1)+(-2)\cdot 3 \\
&=-9
\end{aligned}
$$

Ce produit scalaire est aussi le produit des deux longueurs et du cosinus de $\widehat{BAC}$.

$$
\begin{aligned}
\cos(\widehat{BAC})&=\frac{-9}{3\sqrt{11}} \\
&=\boxed{-\frac{3\sqrt{11}}{11}}
\end{aligned}
$$

### Q3.b

> [!INDICATION]
> Utiliser l’identité entre les carrés du cosinus et du sinus. Déterminer le signe du sinus à partir de l’intervalle auquel appartient l’angle.

#### Solution

Pour tout angle $\theta$, on a $\cos^2\theta+\sin^2\theta=1$. Le carré du cosinus trouvé à la question précédente vaut $\frac9{11}$. Il vient

$$
\begin{aligned}
\sin^2(\widehat{BAC})&=1-\frac9{11} \\
&=\frac2{11}
\end{aligned}
$$

L’angle $\widehat{BAC}$ est strictement compris entre $0$ et $\pi$. Son sinus est donc positif et l’on prend la racine carrée positive.

$$
\boxed{\sin(\widehat{BAC})=\sqrt{\frac2{11}}}
$$

### Q3.c

> [!INDICATION]
> Prendre $[AB]$ comme base. Exprimer la distance de $C$ à la droite $(AB)$ à partir de $AC$ et de l’angle calculé.

#### Solution

Soit $K$ le pied de la hauteur issue de $C$ sur $(AB)$. Le cosinus trouvé en Q3.a est négatif, donc l’angle $\widehat{BAC}$ est obtus.

L’angle $\widehat{CAK}$ du triangle rectangle $ACK$ est alors le supplémentaire de $\widehat{BAC}$. Les deux angles ont le même sinus. On obtient

$$
CK=AC\sin(\widehat{BAC})
$$

L’aire vaut la moitié du produit de la longueur $AB$ par la hauteur $CK$.

$$
\mathcal A_{ABC}=\frac12\times 3\times\sqrt{11}\times\sqrt{\frac{2}{11}}
$$

$$
\boxed{\mathcal A_{ABC}=\frac{3\sqrt2}{2}}
$$

### Q4

> [!INDICATION]
> Choisir la face dont l’aire a été calculée. Associer à cette base la distance du sommet opposé au plan qui la contient.

#### Solution

La face $ABC$ sert de base et le sommet opposé est $D$. La hauteur correspondante est $DH$, obtenue en Q2.c. Avec la formule du volume, on a

$$
\begin{aligned}
\mathcal V&=\frac13\,\mathcal A_{ABC}\, DH \\
&=\frac13\times\frac{3\sqrt2}{2}\times 3\sqrt2 \\
&=\boxed{3}
\end{aligned}
$$

## Exercice 4

Pour établir qu’une affirmation générale est vraie, il faut une justification valable sur tout le domaine concerné. Pour la réfuter, un contre-exemple suffit.

### Q1

> [!INDICATION]
> Dériver deux fois la puissance d’une fonction affine. Quel signe la dérivée seconde doit-elle avoir sur le domaine si la fonction est convexe ?

#### Solution

On applique deux fois la dérivation des fonctions composées. À chaque étape, la dérivée de la fonction affine intérieure apporte le facteur $-\frac12$.

$$
f'(x)=-\frac52\left(3-\frac{x}{2}\right)^4
$$

$$
f''(x)=5\left(3-\frac{x}{2}\right)^3
$$

Pour une fonction deux fois dérivable, la convexité sur un intervalle équivaut à la positivité au sens large de la dérivée seconde sur cet intervalle. Ici, $3-\frac{x}{2}<0$ dès que $x>6$. La puissance est impaire, donc $f''$ y est négative. Par exemple, $f''(8)=-5$. **L’affirmation 1 est fausse.**

### Q2

> [!INDICATION]
> Compter les tirages sans restriction, puis ceux qui évitent tous les multiples de $8$. Tenir compte du caractère non ordonné du tirage.

#### Solution

Un tirage correspond à un sous-ensemble de cinq jetons parmi les 32. On compte donc $\binom{32}{5}$ tirages au total.

Pour éviter les quatre multiples de 8, à savoir 8, 16, 24 et 32, il faut choisir les cinq jetons parmi les 28 restants. Cela donne $\binom{28}{5}$ tirages à retirer.

$$
\begin{aligned}
N&=\binom{32}{5}-\binom{28}{5} \\
&=201\,376-98\,280 \\
&=103\,096
\end{aligned}
$$

**L’affirmation 2 est vraie.**

### Q3

> [!INDICATION]
> Lire l’indice de $P_B(\overline A)$ pour identifier l’événement qui conditionne. Repérer tous les chemins qui aboutissent à cet événement.

> [!INDICATION]
> Compléter chaque nœud à l’aide de la somme de ses poids. Calculer ensuite la probabilité du chemin utile et celle de l’événement qui conditionne.

#### Solution

Sur l’arbre de la page 5, on lit $P(A)=\frac25$, $P_A(B)=\frac14$ et $P_{\overline A}(\overline B)=\frac7{10}$. Les deux probabilités issues d’un même nœud ont pour somme $1$, ce qui donne le tableau des branches.

$$
\begin{array}{c|ccc}
\text{Issue } I & P(I) & P_I(B) & P_I(\overline B) \\ \hline
A & \frac25 & \frac14 & \frac34 \\
\overline A & \frac35 & \frac3{10} & \frac7{10}
\end{array}
$$

On multiplie les poids le long de chaque chemin qui mène à $B$.

$$
\begin{aligned}
P(A\cap B)&=\frac25\times\frac14 \\
&=\frac1{10}
\end{aligned}
$$

$$
\begin{aligned}
P(\overline A\cap B)&=\frac35\times\frac3{10} \\
&=\frac9{50}
\end{aligned}
$$

Les deux chemins sont disjoints et couvrent $B$. Donc, par la formule des probabilités totales,

$$
P(B)=\frac1{10}+\frac9{50}
$$

La probabilité conditionnelle se calcule en divisant la probabilité de l’intersection par celle de $B$.

$$
\begin{aligned}
P_B(\overline A)&=\frac{P(\overline A\cap B)}{P(B)} \\
&=\frac{9/50}{14/50} \\
&=\frac9{14}
\end{aligned}
$$

**L’affirmation 3 est fausse.** La fraction $\frac9{50}$ représente la probabilité de l’intersection $\overline A\cap B$.

### Q4

> [!INDICATION]
> Pour vérifier la solution proposée, dériver le produit de l’exponentielle et du sinus, puis calculer le membre de gauche de l’équation.

> [!INDICATION]
> Pour tester la famille de l’affirmation 5, choisir une valeur simple de la constante. Pour retrouver toutes les solutions, étudier l’équation vérifiée par la différence entre une solution quelconque et $h$.

#### Solution

**Affirmation 4.** Pour $h(x)=e^{-x}\sin x$, la dérivée d’un produit donne

$$
h'(x)=-e^{-x}\sin x+e^{-x}\cos x
$$

Le premier terme de la dérivée s’annule avec $h(x)$ lorsqu’on fait la somme.

$$
h'(x)+h(x)=e^{-x}\cos x
$$

L’égalité est vraie pour tout réel $x$. **L’affirmation 4 est vraie.**

**Affirmation 5.** La valeur $C=0$ donne la fonction nulle. En $x=0$, elle donne une somme nulle à gauche dans $(E)$, avec un second membre qui vaut $1$. **L’affirmation 5 est fausse.**

Pour déterminer toutes les solutions, soit $y$ une solution de $(E)$ et posons $g=y-h$. En soustrayant les égalités vérifiées par $y$ et par $h$, on obtient

$$
g'(x)+g(x)=0
$$

D’après la résolution de $g'=-g$, on a $g(x)=Ce^{-x}$ pour une constante réelle $C$. Réciproquement, l’addition des équations vérifiées par $h$ et $g$ montre que leur somme satisfait $(E)$.

Les solutions de $(E)$ sont donc, pour $C\in\mathbb R$,

$$
\boxed{y(x)=e^{-x}(\sin x+C)}
$$

## Bilan

- **Suites.** Contrôler l’intervalle des termes et leurs variations à partir de la fonction de récurrence. Pour un programme de seuil, associer les variables de la boucle au rang et au terme courant avant d’interpréter la valeur renvoyée.
- **Probabilités.** Relier le nombre de succès à la loi binomiale, traduire précisément les bornes de l’événement et calculer le complément quand il est plus court. Dans un arbre, la condition fixée détermine la probabilité qui doit figurer au dénominateur.
- **Géométrie.** Déterminer un plan à partir d’un point et de deux directions non colinéaires, utiliser un vecteur normal pour trouver le pied de la hauteur, puis associer la hauteur à la face choisie. Le produit scalaire relie directement les coordonnées au calcul d’un angle.
- **Affirmations.** Une convexité se contrôle sur tout l’intervalle annoncé. Un dénombrement d’événement « au moins un » se ramène souvent aux choix qui l’évitent. Pour une équation différentielle, une solution particulière et les solutions de l’équation homogène donnent ensemble la famille complète.

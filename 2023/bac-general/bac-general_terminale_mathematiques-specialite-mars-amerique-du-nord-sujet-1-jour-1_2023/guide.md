# Bac général Terminale — Mathématiques (spécialité) (mars) — Amérique du Nord sujet 1, jour 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/74d7388c7500cdd13acfed36dbb7fa3e1b09d821#diff-c0c9fc3c56b2cfce7585eb06102b4a289e599ad924658dc0a37982d31a9d468f) |

## Présentation du sujet

L’épreuve dure quatre heures. Les quatre exercices valent chacun cinq points et peuvent être traités dans l’ordre de son choix. La calculatrice est autorisée avec le mode examen actif, ainsi que la calculatrice sans mémoire de type collège.

- **Exercice 1.** Un arbre pondéré décrit la catégorie et le caractère recyclable d’un déchet. Une partie indépendante reprend cette probabilité de recyclage pour travailler la loi binomiale et un seuil.
- **Exercice 2.** L’étude du signe d’une fonction auxiliaire commande les variations de la fonction principale. L’encadrement d’une racine et le test de convexité exigent des arguments distincts.
- **Exercice 3.** Cinq questions indépendantes de géométrie dans l’espace. La copie indique une lettre par question. Le calcul de vecteurs directeurs et de vecteurs normaux donne des critères rapides.
- **Exercice 4.** Une récurrence établit la décroissance et la minoration d’une suite. La limite prend ensuite un sens géométrique grâce à des rectangles d’aire constante et à un script Python.

L’arbre de l’exercice 1 et les premiers termes de l’exercice 4 sont des points de départ accessibles. Prévoyez environ cinquante minutes par exercice, en gardant le reste pour prendre connaissance du sujet et relire. À la relecture, contrôlez en particulier les sens des inégalités, les justifications d’unicité et les arrondis demandés. En cas de blocage, lisez une indication, reprenez la recherche, puis consultez la solution.

## Exercice 1 · Partie A

Le premier niveau de l’arbre correspond à la catégorie du déchet. Les poids au second niveau sont des probabilités conditionnelles. La lecture d’une branche donne le groupe sur lequel porte la probabilité suivante.

### Q1

> [!INDICATION]
> Compléter d’abord le premier niveau de l’arbre. À chaque nœud, la somme des poids des branches qui en partent vaut $1$.

> [!INDICATION]
> Rattacher chaque pourcentage de recyclage à la catégorie à laquelle il s’applique, puis traiter l’événement contraire.

#### Solution

Chaque déchet peut être classé dans une seule des trois catégories. Les événements $M$, $N$ et $D$ forment donc une partition, d’où

$$
P(D)=1-P(M)-P(N)
$$

L’application numérique donne $P(D)=0{,}03$. Les probabilités du deuxième niveau sont conditionnées par la catégorie choisie. Par exemple, au nœud $M$, le poids de la branche vers $\overline R$ vaut $1-P_M(R)$. On procède de la même façon pour les deux autres catégories.

On obtient l’**arbre pondéré** suivant.

$$
\bullet
\begin{cases}
\xrightarrow{0{,}69} M
\begin{cases}
\xrightarrow{0{,}73} R \\
\xrightarrow{0{,}27} \overline R
\end{cases} \\[6pt]
\xrightarrow{0{,}28} N
\begin{cases}
\xrightarrow{0{,}49} R \\
\xrightarrow{0{,}51} \overline R
\end{cases} \\[6pt]
\xrightarrow{0{,}03} D
\begin{cases}
\xrightarrow{0{,}35} R \\
\xrightarrow{0{,}65} \overline R
\end{cases}
\end{cases}
$$

### Q2

> [!INDICATION]
> Repérer le chemin qui représente simultanément les deux propriétés et utiliser les poids de ses branches.

#### Solution

Dans un arbre pondéré, la probabilité d’un chemin est le produit des poids de ses branches. Ici, le chemin passe par $D$ et aboutit en $R$. Ainsi,

$$
P(D\cap R)=P(D)P_D(R)
$$

En multipliant $0{,}03$ par $0{,}35$, on obtient

$$
\boxed{P(D\cap R)=0{,}0105}
$$

### Q3

> [!INDICATION]
> Partir de la branche minérale et non dangereuse. Chercher quel embranchement termine le chemin demandé.

#### Solution

Le chemin de $M\cap\overline R$ passe d’abord par $M$, puis par $\overline R$. On utilise le poids conditionnel $P_M(\overline R)$, déterminé à Q1.

$$
P(M\cap\overline R)=P(M)P_M(\overline R)
$$

$$
P(M\cap\overline R)=0{,}69\times0{,}27
$$

$$
\boxed{P(M\cap\overline R)=0{,}1863}
$$

**Parmi l’ensemble des déchets de la production, $18{,}63\,\%$ sont à la fois minéraux, non dangereux et non recyclables.** C’est la proportion correspondant à l’intersection dans le modèle de prélèvement au hasard.

> [!METHODE]
> Dans la phrase d’interprétation, nommer les deux événements du chemin. L’événement $M$ contient déjà deux caractéristiques du déchet, son caractère minéral et son absence de dangerosité.

### Q4

> [!INDICATION]
> Suivre tous les chemins qui se terminent en $R$. Expliquer pourquoi leurs probabilités peuvent être additionnées.

#### Solution

Chaque déchet recyclable relève d’une unique catégorie. Les événements $M\cap R$, $N\cap R$ et $D\cap R$ sont donc deux à deux disjoints. Leur réunion est $R$. La formule des probabilités totales donne

$$
P(R)=P(M)P_M(R)+P(N)P_N(R)+P(D)P_D(R)
$$

$$
P(R)=0{,}69\times 0{,}73+0{,}28\times 0{,}49+0{,}03\times 0{,}35
$$

$$
\boxed{P(R)=0{,}6514}
$$

### Q5

> [!INDICATION]
> Identifier l’événement donné par l’expression « on suppose que ». Chercher dans l’arbre le chemin qui satisfait également l’autre propriété.

#### Solution

Le prélèvement est désormais observé parmi les déchets recyclables. On cherche $P_R(N)$. Par définition d’une probabilité conditionnelle,

$$
P_R(N)=\frac{P(N\cap R)}{P(R)}
$$

Le numérateur est la probabilité du chemin qui passe par $N$ et aboutit à $R$.

$$
P(N\cap R)=0{,}28\times0{,}49
$$

En utilisant la probabilité totale de recyclage,

$$
P_R(N)=\frac{0{,}1372}{0{,}6514}
$$

Le quotient vaut environ $0{,}21062327$. Au dix-millième, on obtient

$$
\boxed{P_R(N)\approx 0{,}2106}
$$

> [!PIEGE]
> La condition fixe le dénominateur. Ici, la population de référence est celle des déchets recyclables, ce qui place $P(R)$ au dénominateur.

## Exercice 1 · Partie B

Un test portant sur un déchet a deux issues. Le tirage assimilé à un tirage avec remise permet de garder la même probabilité de succès à chaque essai et d’utiliser l’indépendance.

### Q1

> [!INDICATION]
> Pour a), relever le nombre d’essais et la probabilité de l’issue comptée par $X$.

> [!INDICATION]
> Pour b), repérer le nombre de succès, le nombre d’échecs et le nombre de façons de placer les succès parmi les tirages.

#### Solution

**a)** Un succès est le prélèvement d’un déchet recyclable. Chacun des $20$ tirages est une épreuve de Bernoulli de paramètre $0{,}6514$. Les épreuves sont indépendantes sous l’hypothèse de tirage avec remise, et $X$ compte leurs succès. On a donc

$$
\boxed{X\sim \mathcal{B}(20\,;\,0{,}6514)}
$$

**b)** Soit $E$ l’événement « l’échantillon contient exactement quatorze déchets recyclables ». Une disposition de quatorze succès contient six échecs. Sa probabilité est le produit de quatorze facteurs $0{,}6514$ et de six facteurs $0{,}3486$. Le coefficient binomial compte les choix des places des succès. On obtient

$$
P(E)=\binom{20}{14}(0{,}6514)^{14}(0{,}3486)^6
$$

La calculatrice donne environ $0{,}1722728$, donc au dix-millième

$$
\boxed{P(E)\approx 0{,}1723}
$$

### Q2

> [!INDICATION]
> Pour a), décrire l’issue de chacun des tirages quand aucun des déchets n’est recyclable.

> [!INDICATION]
> Pour b), exprimer la probabilité d’« au moins un » par l’événement contraire. Utiliser le logarithme pour isoler $n$.

#### Solution

**a)** Chaque déchet doit être non recyclable, avec une probabilité égale à $1-0{,}6514$. Comme les tirages sont indépendants, on calcule le produit de $n$ facteurs égaux à $0{,}3486$, un par tirage.

$$
\boxed{p_n=(0{,}3486)^n}
$$

**b)** L’événement « au moins un déchet recyclable » est le contraire de l’événement de probabilité $p_n$. La condition demandée s’écrit

$$
1-(0{,}3486)^n\ge 0{,}9999
$$

On ramène la condition à une comparaison entre probabilités d’échec.

$$
(0{,}3486)^n\le 10^{-4}
$$

Le logarithme népérien est strictement croissant sur les réels strictement positifs. Il conserve le sens de cette inégalité.

$$
n\ln(0{,}3486)\le \ln(10^{-4})
$$

Le logarithme de $0{,}3486$ est négatif. La division par ce nombre inverse le sens de l’inégalité.

$$
n\ge \frac{\ln(10^{-4})}{\ln(0{,}3486)}
$$

Le quotient vaut environ $8{,}7399$. **Le plus petit entier convenable est $9$, et tous les entiers supérieurs conviennent.** On vérifie que la probabilité d’au moins un succès vaut environ $0{,}999782$ pour huit tirages et $0{,}999924$ pour neuf tirages.

> [!METHODE]
> Pour un seuil avec $n$ entier, traduire d’abord le résultat obtenu sur les réels en une condition sur $n$. Une comparaison des deux valeurs entières qui entourent le seuil permet de vérifier le calcul.

## Exercice 2 · Partie A — Étude d’une fonction auxiliaire

L’objectif est de déterminer le signe de $g$. Ses variations situent les changements de signe. La continuité et la monotonie permettent ensuite de localiser précisément les zéros.

### Q1

> [!INDICATION]
> Traiter séparément les deux extrémités. En $-\infty$, regarder la limite du terme exponentiel et celle du terme affine.

> [!INDICATION]
> En $+\infty$, faire apparaître le quotient d’une fonction affine par une exponentielle pour utiliser la croissance comparée.

#### Solution

**a)** Quand $x$ tend vers $-\infty$, l’exponentielle $e^{2x}$ tend vers zéro. Le terme $-2x-3$ tend vers $+\infty$. Par somme,

$$
\boxed{\lim_{x\to-\infty}g(x)=+\infty}
$$

**b)** On met en facteur l’exponentielle.

$$
g(x)=e^{2x}\left(3-\frac{2x}{e^{2x}}-\frac{3}{e^{2x}}\right)
$$

En $+\infty$, le quotient $t/e^t$ tend vers $0$ par croissance comparée. On applique ce résultat avec $t=2x$. La fraction $3/e^{2x}$ tend aussi vers zéro.

La parenthèse tend donc vers le nombre strictement positif $3$, tandis que le facteur $e^{2x}$ tend vers $+\infty$. Par produit,

$$
\boxed{\lim_{x\to+\infty}g(x)=+\infty}
$$

### Q2

> [!INDICATION]
> Dériver séparément l’exponentielle composée et la fonction affine.

> [!INDICATION]
> Pour déterminer le signe de la dérivée, comparer $e^{2x}$ à la valeur qu’il prend quand la dérivée s’annule.

> [!INDICATION]
> Pour calculer le minimum, utiliser cette valeur de l’exponentielle directement dans l’expression de $g$.

#### Solution

**a)** La règle de dérivation de $e^u$ donne $u'e^u$, avec ici $u(x)=2x$. Le terme $-2x-3$ a pour dérivée $-2$. Pour tout réel $x$,

$$
\boxed{g'(x)=6e^{2x}-2}
$$

**b)** L’équation $g'(x)=0$ revient à

$$
e^{2x}=\frac13
$$

Le logarithme donne l’unique solution $c=-\dfrac{\ln(3)}2$. Comme l’exponentielle est strictement croissante, le signe de $e^{2x}-1/3$ est celui de $x-c$. Ainsi, **la dérivée est négative avant $c$, nulle en ce point et positive après**.

**c)** La fonction $g$ décroît strictement sur $]-\infty\,;\,c]$ et croît strictement sur $[c\,;\,+\infty[$. Le point $c$ est donc celui où se trouve le minimum global. Comme $2c=-\ln(3)$ et $e^{2c}=1/3$, on obtient

$$
g(c)=3\times\frac13+\ln(3)-3
$$

$$
\boxed{g(c)=\ln(3)-2}
$$

$$
\begin{array}{c|ccccc}
x & -\infty & & c & & +\infty \\
\hline
g'(x) & & - & 0 & + & \\
\hline
g(x) & +\infty & \searrow & \ln(3)-2 & \nearrow & +\infty
\end{array}
$$

### Q3

> [!INDICATION]
> Tester la valeur proposée en a), puis utiliser les deux branches du tableau de variations pour situer une autre racine.

> [!INDICATION]
> Sur la branche choisie, calculer $g$ en deux bornes distantes d’un dixième où les signes sont opposés. Faire intervenir la continuité et la monotonie.

#### Solution

**a)** Comme $e^0=1$, on trouve $g(0)=3-3$. **Le réel $0$ est donc solution.**

**b)** On a $c<0$. La stricte croissance de $g$ sur $[c\,;\,+\infty[$ assure que $0$ y est l’unique solution. Pour chercher à gauche de $c$, évaluons $g$ à deux abscisses proches.

$$
g(-1{,}5)=3e^{-3}
$$

$$
g(-1{,}4)=3e^{-2{,}8}-0{,}2
$$

La première valeur est positive et la deuxième vaut environ $-0{,}01757$. La fonction $g$ est continue entre ces bornes. D’après le théorème des valeurs intermédiaires, il existe une racine $\alpha$ dans l’intervalle ouvert.

Les deux bornes sont à gauche de $c\approx-0{,}5493$. La stricte décroissance de $g$ garantit qu’il s’agit du seul zéro sur $]-\infty\,;\,c]$.

$$
\boxed{\alpha\in ]-1{,}5\,;\,-1{,}4[}
$$

L’intervalle a bien une amplitude de $0{,}1$. Comme $\alpha$ et $0$ appartiennent à deux branches différentes, ce sont les deux racines.

> [!METHODE]
> Le changement de signe et la continuité donnent l’existence. La stricte monotonie donne l’unicité sur la branche considérée.

### Q4

> [!INDICATION]
> Placer les deux zéros sur le tableau de variations. Sur chaque branche, comparer $g(x)$ à la valeur prise en son zéro.

#### Solution

La branche décroissante est au-dessus de l’axe des abscisses avant le zéro $\alpha$, puis en dessous. La branche croissante est en dessous de l’axe avant son zéro $0$, puis au-dessus. Au point de raccord $c$, la valeur de $g$ est strictement négative.

$$
\begin{array}{c|ccccc}
x & ]-\infty\,;\,\alpha[ & \alpha & ]\alpha\,;\,0[ & 0 & ]0\,;\,+\infty[ \\
\hline
\text{Signe de }g(x) & + & 0 & - & 0 & +
\end{array}
$$

## Exercice 2 · Partie B — Étude de la fonction $f$

Dans une étude de variations, on cherche une forme de la dérivée dont le signe se lit facilement. Ici, les résultats de la partie A évitent une seconde recherche de zéros.

### Q1

> [!INDICATION]
> Dériver le produit dans $f$ puis faire apparaître un facteur commun à tous les termes.

#### Solution

Pour dériver $(2x+1)e^x$, la règle $(uv)'=u'v+uv'$ produit deux termes. La dérivée de $e^{3x}$ est $3e^{3x}$. On a donc

$$
f'(x)=3e^{3x}-2e^x-(2x+1)e^x
$$

On écrit $e^{3x}=e^xe^{2x}$ et on met $e^x$ en facteur. Après regroupement dans la parenthèse,

$$
f'(x)=e^x\left(3e^{2x}-2x-3\right)
$$

L’expression entre parenthèses est précisément $g(x)$. Pour tout réel $x$,

$$
\boxed{f'(x)=e^xg(x)}
$$

### Q2

> [!INDICATION]
> Déterminer l’effet du facteur exponentiel sur le signe de la dérivée, puis reporter les signes trouvés en partie A.

#### Solution

Puisque l’exponentielle est strictement positive, $f'$ a les mêmes signes et les mêmes zéros que $g$. **La fonction croît strictement jusqu’à $\alpha$, décroît strictement de $\alpha$ à zéro, puis croît strictement à partir de zéro.**

Pour compléter le tableau, on calcule $f(0)=0$. En $-\infty$, les deux exponentielles tendent vers zéro. Le produit $xe^x$ tend également vers zéro par croissance comparée, avec $t=-x$. Ainsi,

$$
\lim_{x\to-\infty}f(x)=0
$$

En $+\infty$, on utilise la forme

$$
f(x)=e^{3x}\left(1-\frac{2x+1}{e^{2x}}\right)
$$

Le facteur entre parenthèses tend vers $1$ par croissance comparée. Comme $e^{3x}$ tend vers $+\infty$, on obtient

$$
\lim_{x\to+\infty}f(x)=+\infty
$$

$$
\begin{array}{c|ccccccc}
x & -\infty & & \alpha & & 0 & & +\infty \\
\hline
f'(x) & & + & 0 & - & 0 & + & \\
\hline
f(x) & 0 & \nearrow & f(\alpha) & \searrow & 0 & \nearrow & +\infty
\end{array}
$$

### Q3

> [!INDICATION]
> Rappeler la condition sur la dérivée d’une fonction convexe. Chercher, dans le tableau précédent, deux abscisses dont les valeurs de $f'$ contredisent cette condition.

#### Solution

Une fonction dérivable et convexe sur un intervalle a une dérivée croissante sur cet intervalle. Pour tester cette condition, comparons $f'$ en $\alpha$ et en $-1$.

On sait que $\alpha<-1$. Le tableau donne $f'(\alpha)=0$. Comme $-1$ appartient à $]\alpha\,;\,0[$, on a $f'(-1)<0$.

La valeur de la dérivée diminue donc entre ces deux abscisses. **La fonction $f$ n’est pas convexe sur $\mathbb R$.**

> [!PIEGE]
> Pour étudier la convexité, examiner la croissance de la dérivée. Une fonction convexe peut décroître sur une partie de son domaine.

## Exercice 3 — Questionnaire à choix multiple

En repère orthonormé, les coordonnées permettent de calculer longueurs, orthogonalité et colinéarité. Les équations donnent deux tests pratiques, l’appartenance d’un point et la direction d’une droite ou d’un vecteur normal.

### Q1

> [!INDICATION]
> Former les vecteurs des deux côtés issus de $A$. Utiliser leurs normes et leur produit scalaire pour identifier le triangle.

#### Solution

On soustrait les coordonnées de $A$ à celles de $B$ ou de $C$. Ainsi, $\overrightarrow{AB}=(4\,;\,4\,;\,-2)$ et $\overrightarrow{AC}=(4\,;\,-2\,;\,4)$. En repère orthonormé, on obtient

$$
\overrightarrow{AB}\cdot\overrightarrow{AC}=4\times4+4\times(-2)+(-2)\times4
$$

La somme vaut $0$, donc l’angle en $A$ est droit. Pour la longueur des côtés, le carré de chaque norme est la somme des carrés des composantes.

$$
AB^2=16+16+4
$$

$$
AC^2=16+4+16
$$

Les deux carrés valent $36$, donc les deux côtés issus de $A$ ont la même longueur. **Réponse a. Le triangle $ABC$ est isocèle rectangle en $A$.**

### Q2

> [!INDICATION]
> Pour tester une équation proposée, y substituer les coordonnées des points que le plan doit contenir.

> [!INDICATION]
> Justifier que les trois points définissent un seul plan en comparant deux vecteurs issus du même point.

#### Solution

On a $\overrightarrow{BC}=(0\,;\,-6\,;\,6)$ et $\overrightarrow{BD}=(5\,;\,-9\,;\,-11)$. Ces deux vecteurs sont non colinéaires, puisque la première composante de l’un est nulle alors que celle de l’autre vaut $5$. Ainsi, $B$, $C$ et $D$ déterminent un plan unique.

Dans le membre de gauche de la proposition c, la substitution donne les valeurs suivantes.

$$
\begin{array}{c|c}
\text{Point} & \text{Valeur de }4x+y+z-21 \\
\hline
B & 12+6+3-21 \\
C & 12+9-21 \\
D & 32-3-8-21
\end{array}
$$

Les trois valeurs sont nulles. Le plan de la proposition c contient les trois points, donc c’est bien $(BCD)$. **Réponse c.**

$$
\boxed{4x+y+z-21=0}
$$

### Q3

> [!INDICATION]
> Décrire la droite qui passe par $D$ et qui est perpendiculaire au plan. L’équation du plan fournit un vecteur directeur de cette droite.

> [!INDICATION]
> Chercher la valeur du paramètre pour laquelle le point de la droite appartient aussi au plan.

#### Solution

Le projeté orthogonal de $D$ est l’intersection de $(ABC)$ avec la droite passant par $D$ dirigée par un vecteur normal au plan. Un tel vecteur est $\vec n=(1\,;\,-2\,;\,-2)$. Le point de paramètre $t$ sur la droite a donc pour coordonnées $(8+t\,;\,-3-2t\,;\,-8-2t)$.

En reportant ces coordonnées dans le membre de gauche de l’équation de $(ABC)$, on obtient

$$
(8+t)-2(-3-2t)-2(-8-2t)+15=45+9t
$$

Le point est dans le plan lorsque $45+9t=0$. Cette équation donne $t=-5$. **Réponse b. Le point $H$ a pour coordonnées $(3\,;\,7\,;\,2)$.**

> [!METHODE]
> Pour contrôler un projeté proposé, vérifier l’appartenance au plan et la colinéarité de $\overrightarrow{DH}$ avec un vecteur normal. Ces deux tests caractérisent $H$.

### Q4

> [!INDICATION]
> Comparer d’abord les vecteurs directeurs. Pour tester l’intersection, commencer par la coordonnée constante sur $(BC)$.

#### Solution

Les vecteurs directeurs $\overrightarrow{BC}=(0\,;\,-6\,;\,6)$ et $(1\,;\,-1\,;\,3)$ pour $\Delta$ sont non colinéaires.

Tout point de $(BC)$ s’écrit $(3\,;\,6-6s\,;\,3+6s)$ avec $s$ réel. On voit donc que son abscisse vaut $3$ et que la somme de ses deux autres coordonnées vaut $9$.

Sur $\Delta$, l’équation $5+t=3$ impose $t=-2$. Le point obtenu est $(3\,;\,5\,;\,-7)$, dont les deux dernières coordonnées ont pour somme $-2$. Il n’appartient pas à $(BC)$. Les deux droites, de directions différentes, n’ont aucun point commun. Dans un même plan, deux droites de directions différentes se coupent. **Réponse d. Les droites sont non coplanaires.**

### Q5

> [!INDICATION]
> Utiliser les vecteurs normaux pour déterminer la position relative des plans, puis tester les points qui appartiennent déjà à $(ABC)$.

#### Solution

Le vecteur $(2\,;\,-1\,;\,2)$ est normal à $\mathcal P$. Le vecteur $(1\,;\,-2\,;\,-2)$ est normal à $(ABC)$. Ils ne sont pas colinéaires, donc l’intersection des plans est une droite. Pour la déterminer, cherchons deux points communs.

On évalue le membre de gauche de l’équation de $\mathcal P$. En $A$, il vaut $-2-2+10-6$, soit $0$. En $B$, il vaut $6-6+6-6$, soit également zéro.

Les points distincts $A$ et $B$ appartiennent aux deux plans. **Réponse b. Les deux plans se coupent suivant $(AB)$.**

## Exercice 4 · Partie A — Étude de la suite $(u_n)$

La récurrence s’écrit $u_{n+1}=f(u_n)$. On étudie la croissance de $f$ sur un intervalle stable par cette relation, puis on l’utilise pour propager les comparaisons d’un rang au suivant.

### Q1

> [!INDICATION]
> Calculer un terme à la fois en gardant des fractions exactes. Au rang $2$, utiliser l’inverse de la fraction obtenue au rang $1$.

#### Solution

Avec $u_0=5$, la relation de récurrence donne

$$
u_1=\frac12\left(5+\frac{11}5\right)
$$

Le nombre entre parenthèses vaut $36/5$.

$$
\boxed{u_1=\frac{18}5}
$$

On a donc $11/u_1=55/18$. En remplaçant dans la relation,

$$
u_2=\frac12\left(\frac{18}5+\frac{55}{18}\right)
$$

Avec le dénominateur commun $90$, les numérateurs sont $324$ et $275$. La demi-somme donne

$$
\boxed{u_2=\frac{599}{180}}
$$

Les seuls facteurs premiers de $180$ sont deux, trois et cinq. Le numérateur $599$ est impair et se termine par $9$. La somme de ses chiffres vaut $23$, ce qui écarte la divisibilité par trois. La fraction est donc irréductible, tout comme $18/5$.

### Q2

> [!INDICATION]
> Dériver le terme en $1/x$, puis mettre la dérivée sur un seul dénominateur pour reconnaître son signe.

#### Solution

Sur $]0\,;\,+\infty[$, la dérivée de $1/x$ est $-1/x^2$. On a donc

$$
f'(x)=\frac12\left(1-\frac{11}{x^2}\right)
$$

$$
f'(x)=\frac{x^2-11}{2x^2}
$$

Le dénominateur est strictement positif. Si $x\ge\sqrt{11}$, alors $x^2\ge11$, car les nombres comparés sont positifs. La dérivée est donc positive ou nulle sur l’intervalle demandé. **La fonction $f$ est croissante sur $[\sqrt{11}\,;\,+\infty[$.**

### Q3

> [!INDICATION]
> Initialiser les deux inégalités avec les premiers termes. Pour comparer une fraction positive et une racine carrée, comparer leurs carrés.

> [!INDICATION]
> Pour l’hérédité, appliquer $f$ aux comparaisons du rang $n$. Calculer l’image de la borne inférieure.

#### Solution

On veut démontrer à la fois $u_n\ge u_{n+1}$ et $u_{n+1}\ge\sqrt{11}$.

**Initialisation.** On a $u_0=5$ et $u_1=18/5$, donc $u_0\ge u_1$. Le carré de la fraction vaut $324/25$ et dépasse $11$. Cette fraction positive est donc supérieure à $\sqrt{11}$.

**Hérédité.** Supposons les deux inégalités au rang $n$. L’hypothèse assure que les nombres auxquels on applique $f$ sont tous dans $[\sqrt{11}\,;\,+\infty[$. Par croissance de $f$,

$$
f(u_n)\ge f(u_{n+1})
$$

$$
f(u_{n+1})\ge f(\sqrt{11})
$$

Dans la première inégalité, on reconnaît les termes de rangs $n+1$ et $n+2$. Dans la seconde, on utilise $11/\sqrt{11}=\sqrt{11}$ et on obtient $f(\sqrt{11})=\sqrt{11}$. Par conséquent,

$$
u_{n+1}\ge u_{n+2}
$$

$$
u_{n+2}\ge\sqrt{11}
$$

C’est la propriété au rang $n+1$. **On a $u_n\ge u_{n+1}$ et $u_{n+1}\ge\sqrt{11}$ pour tout entier naturel $n$.**

> [!METHODE]
> Avant d’utiliser la monotonie d’une fonction dans une récurrence, vérifier que les termes comparés appartiennent tous à l’intervalle où cette monotonie a été établie.

### Q4

> [!INDICATION]
> Traduire les deux résultats de Q3 en propriétés de la suite. Ajouter le rang initial pour la minoration.

#### Solution

La première inégalité de Q3 entraîne la décroissance de la suite. Le nombre $\sqrt{11}$ minore tous les termes à partir du rang un, et aussi le terme initial $u_0=5$. D’après le théorème de convergence des suites monotones, **la suite décroissante et minorée $(u_n)$ converge vers une limite réelle $a$.**

### Q5

> [!INDICATION]
> Avant de passer à la limite, vérifier que $a$ est dans l’intervalle où $f$ est continue. Comparer ensuite les limites de $(u_{n+1})$ et de $(f(u_n))$.

> [!INDICATION]
> Résoudre l’équation obtenue et utiliser la minoration établie sur la suite pour choisir la solution.

#### Solution

Par passage à la limite dans la minoration, $a\ge\sqrt{11}$. La fonction $f$ est continue sur $]0\,;\,+\infty[$, donc en $a$.

Par continuité, $f(u_n)$ tend vers $f(a)$. Le terme décalé $u_{n+1}$ tend aussi vers $a$. La relation de récurrence implique alors

$$
a=\frac12\left(a+\frac{11}{a}\right)
$$

Puisque $a>0$, on peut multiplier par $2a$.

$$
2a^2=a^2+11
$$

Après simplification,

$$
a^2=11
$$

Les solutions réelles de cette dernière équation sont $\sqrt{11}$ et $-\sqrt{11}$. La minoration impose la solution positive.

$$
\boxed{a=\sqrt{11}}
$$

## Exercice 4 · Partie B — Application géométrique

L’aire constante relie les deux dimensions. Dès que la longueur est connue, la largeur s’obtient par division. Cette relation permet de retrouver la suite de la partie A et d’interpréter ses calculs.

### Q1

> [!INDICATION]
> Écrire l’aire en fonction des deux dimensions. Commencer par le rang $0$, puis reprendre le même calcul au rang $n$.

#### Solution

**a)** L’aire du rectangle $R_0$ vaut le produit de sa longueur par sa largeur. Comme sa longueur vaut $5$, on a

$$
5\ell_0=11
$$

La division par $5$ donne

$$
\boxed{\ell_0=2{,}2}
$$

**b)** Au rang $n$, l’égalité des aires se traduit par $L_n\ell_n=11$. Comme $L_n$ est une longueur strictement positive, on peut diviser par $L_n$.

$$
\boxed{\ell_n=\frac{11}{L_n}}
$$

### Q2

> [!INDICATION]
> Exprimer la moyenne qui définit $L_{n+1}$ en fonction de $L_n$ seul. Comparer aussi les termes initiaux.

#### Solution

On substitue la largeur $\ell_n=11/L_n$ dans la moyenne qui donne la nouvelle longueur.

$$
L_{n+1}=\frac12\left(L_n+\frac{11}{L_n}\right)
$$

C’est la même récurrence que pour $(u_n)$. Les deux suites ont pour terme initial $5$. L’égalité des premiers termes se propage donc de proche en proche. **Pour tout entier naturel $n$, $L_n=u_n$.**

### Q3

> [!INDICATION]
> Utiliser la minoration de la partie A, puis comparer les inverses de deux nombres strictement positifs.

#### Solution

Comme $L_n=u_n$, la minoration de la partie A donne

$$
L_n\ge\sqrt{11}
$$

La fonction inverse est décroissante sur $]0\,;\,+\infty[$, donc

$$
\frac1{L_n}\le\frac1{\sqrt{11}}
$$

En multipliant les deux membres par $11$, on reconnaît la largeur à gauche et $\sqrt{11}$ à droite.

$$
\ell_n\le\sqrt{11}
$$

**Le côté du carré d’aire $11$ est compris entre la largeur et la longueur de chaque rectangle.**

### Q4

> [!INDICATION]
> Identifier la figure obtenue lorsque les deux dimensions ont la même valeur. Déterminer l’aire à partir de cette valeur commune.

#### Solution

La largeur et la longueur tendent chacune vers $\sqrt{11}$. Leur différence tend donc vers zéro. **Les dimensions de $R_n$ se rapprochent de celles d’un carré de côté $\sqrt{11}$ et d’aire $11$.**

### Q5

> [!INDICATION]
> Pour a), suivre les deux variables pendant trois tours. À chaque tour, repérer quelle valeur de `L` est utilisée pour recalculer `ℓ`.

> [!INDICATION]
> Pour b), relier chaque valeur affichée à une dimension du rectangle de rang $3$, puis à l’encadrement obtenu en Q3.

#### Solution

**a)** Avant la boucle, `L` et `ℓ` contiennent les dimensions de $R_0$. Un tour calcule d’abord la nouvelle longueur en faisant la moyenne des deux anciennes dimensions. La largeur est ensuite calculée en divisant $11$ par cette nouvelle longueur. On peut suivre les calculs avec des fractions exactes.

$$
\begin{array}{c|c|c}
\text{Tours effectués} & \text{Longueur} & \text{Largeur} \\
\hline
\rule{0pt}{1.65em}0 & 5 & \dfrac{11}{5} \\[10pt]
1 & \dfrac{18}{5} & \dfrac{55}{18} \\[10pt]
2 & \dfrac{599}{180} & \dfrac{1980}{599} \\[10pt]
3 & \dfrac{715201}{215640} & \dfrac{2372040}{715201}
\end{array}
$$

La ligne `return` arrondit les deux résultats à six décimales et place la largeur avant la longueur. **L’appel `heron(3)` renvoie**

```python
(3.316606, 3.316643)
```

**b)** La première valeur représente la largeur de $R_3$ et la seconde sa longueur, arrondies au millionième. Les dimensions exactes encadrent le côté du carré d’aire $11$. Dans ce cas, les valeurs arrondies fournissent aussi un encadrement. En effet,

$$
(3{,}316606)^2<11
$$

$$
(3{,}316643)^2>11
$$

Comme les deux nombres sont positifs, **le côté du carré d’aire $11$ appartient à l’intervalle $[3{,}316606\,;\,3{,}316643]$.**

> [!METHODE]
> Pour suivre une boucle qui met à jour plusieurs variables, noter les valeurs au début et à la fin de chaque tour. Pour donner l’affichage, reproduire l’ordre fixé par `return`.

## Bilan

- **Probabilités.** Multiplier le long d’un chemin, additionner les probabilités des chemins disjoints et identifier l’événement qui conditionne. Pour un seuil de réussite, essayer l’événement contraire avant de résoudre l’inéquation.
- **Analyse.** Revoir le lien entre signe de la dérivée et variations. Pour une racine, associer continuité, changement de signe et stricte monotonie. Pour la convexité, examiner la croissance de la dérivée.
- **Géométrie dans l’espace.** Les différences de coordonnées, les produits scalaires et les substitutions dans une équation donnent des contrôles rapides. Pour déterminer la position de deux droites, contrôler leurs directions puis leur intersection.
- **Suites.** Rédiger un énoncé de récurrence qui permet de conserver la décroissance et le minorant. Obtenir la convergence avant de passer à la limite dans la relation qui définit les termes.

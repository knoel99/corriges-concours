# Bac général Terminale — Mathématiques (spécialité) — Asie, jour 1, 5 septembre 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/43b9ee78d3c79a3e75dbe1e30a13f82bfd487eed#diff-5ee2ca1ee5c8dc11b6b92ec72c8136da38847678610bdd1ad22c1cc1a3698cc4) |

## Présentation du sujet

L’épreuve 25-MATPE4 dure quatre heures et a un coefficient de 16. La calculatrice en mode examen ou la calculatrice sans mémoire est autorisée. Les quatre exercices sont indépendants et obligatoires.

- **Exercice 1 (5 points).** Cinq affirmations mobilisent la dérivation, les équations différentielles, la convexité, les variations et le calcul intégral autour de $f(x)=x\mathrm e^{-2x}$.
- **Exercice 2 (5 points).** Le repère d’un cube permet de trouver les trois centres du triangle $ABG$ et de vérifier leur alignement. Les calculs portent sur les droites, le plan du triangle et les produits scalaires.
- **Exercice 3 (4,75 points).** Un QCM fournit un schéma de Bernoulli. On passe du nombre de bonnes réponses à la note, puis à des probabilités et à une espérance.
- **Exercice 4 (5,25 points).** La partie A étudie deux étapes d’une expérience aléatoire. La partie B en déduit une récurrence numérique, puis la partie C demande une démonstration par récurrence pour un paramètre quelconque dans $]0\,;1[$.

Les quatre barèmes permettent de répartir le temps de façon comparable. Les premiers calculs de dérivées, les coordonnées du cube et la reconnaissance de la loi binomiale sont des points de départ accessibles. Prévoyez une relecture pour contrôler les justifications des affirmations, les arrondis et le rang initial des suites.

## Exercice 1

**Rappels de cours.** La dérivée d’un produit $uv$ est $u'v+uv'$. La dérivée de $\mathrm e^{ax}$ est $a\mathrm e^{ax}$.

Sur un intervalle, le signe de $f'$ donne le sens de variation de $f$ et celui de $f''$ permet d’étudier sa convexité. Pour calculer l’aire sous une courbe, on commence par vérifier le signe de la fonction sur l’intervalle.

### Q1

> [!INDICATION]
> Isoler les deux facteurs de $f$ et dériver chacun avant d’appliquer la règle du produit.

#### Solution

Avec $u(x)=x$ et $v(x)=\mathrm e^{-2x}$, on a $u'(x)=1$. La dérivée de $v$ s’obtient en multipliant l’exponentielle par la dérivée de $-2x$, soit $-2$.

Pour tout réel $x$,

$$
\begin{aligned}
f'(x)&=1\times\mathrm e^{-2x}+x(-2)\mathrm e^{-2x}\\
&=(1-2x)\mathrm e^{-2x}.
\end{aligned}
$$

**L’affirmation 1 est vraie.**

### Q2

> [!INDICATION]
> Remplacer $y$ par $f$ et $y'$ par la dérivée déjà calculée. Regrouper les deux termes qui contiennent l’exponentielle.

#### Solution

Pour vérifier qu’une fonction est solution, on évalue le membre de gauche de l’équation avec cette fonction. Pour tout réel $x$,

$$
\begin{aligned}
f'(x)+2f(x)&=(1-2x)\mathrm e^{-2x}+2x\mathrm e^{-2x}\\
&=\bigl((1-2x)+2x\bigr)\mathrm e^{-2x}\\
&=\mathrm e^{-2x}.
\end{aligned}
$$

On retrouve le membre de droite en tout point de $\mathbb R$. **L’affirmation 2 est vraie.**

### Q3

> [!INDICATION]
> Pour étudier la convexité, dériver le produit obtenu pour $f'$ puis factoriser l’exponentielle.

#### Solution

On dérive à la fois le facteur $1-2x$ et le facteur exponentiel.

$$
\begin{aligned}
f''(x)&=-2\mathrm e^{-2x}-2(1-2x)\mathrm e^{-2x}\\
&=4(x-1)\mathrm e^{-2x}.
\end{aligned}
$$

Le facteur $4\mathrm e^{-2x}$ est strictement positif. Pour $x<1$, le facteur $x-1$ est strictement négatif, et il s’annule en $1$.

Ainsi $f'$ décroît sur $]-\infty\,;1]$ et $f$ y est concave. Comme $f''$ prend des valeurs strictement négatives à l’intérieur de l’intervalle, **l’affirmation 3 est fausse**.

> [!PIEGE]
> Le signe de $f'$ renseigne sur les variations de $f$. Pour la convexité, c’est la variation de $f'$ ou le signe de $f''$ qui intervient.

### Q4

> [!INDICATION]
> Utiliser le signe de l’exponentielle pour repérer les abscisses susceptibles de donner une image négative.

> [!INDICATION]
> Une fois l’intervalle pertinent identifié, choisir deux abscisses dont les images encadrent $-1$, puis étudier les variations sur tout cet intervalle.

#### Solution

L’exponentielle est toujours positive, donc $f(x)$ a le signe de $x$. Toutes les solutions éventuelles de $f(x)=-1$ sont donc négatives.

Pour tout $x\le 0$, le facteur $1-2x$ est positif et $f'(x)>0$. Ainsi $f$ est strictement croissante sur $]-\infty\,;0]$.

La fonction est continue sur $[-1\,;0]$. De plus, $f(-1)=-\mathrm e^2$ et $f(0)=0$. Les deux valeurs encadrent $-1$.

Le théorème des valeurs intermédiaires garantit une solution dans $]-1\,;0[$. La stricte croissance sur tout $]-\infty\,;0]$ garantit qu’elle est la seule. **L’affirmation 4 est vraie.**

> [!METHODE]
> Pour une équation $f(x)=k$, l’encadrement de $k$ et la continuité donnent l’existence. La stricte monotonie sur l’intervalle où peuvent se trouver les solutions donne l’unicité.

### Q5

> [!INDICATION]
> Justifier que l’aire cherchée est l’intégrale de $f$ entre les deux abscisses données.

> [!INDICATION]
> Pour trouver une primitive, essayer une expression de la forme $(ax+b)\mathrm e^{-2x}$. Calculer sa dérivée et comparer les coefficients devant l’exponentielle.

#### Solution

Sur $[0\,;1]$, on a $f(x)\ge 0$. L’aire cherchée est donc $\int_0^1 f(x)\,\mathrm dx$.

Pour obtenir une primitive, on dérive $(ax+b)\mathrm e^{-2x}$ et on obtient le produit de $\mathrm e^{-2x}$ par $-2ax+a-2b$.

L’identification au facteur $x$ impose $-2a=1$ et $a-2b=0$. On trouve $a=-\frac12$ et $b=-\frac14$.

Une primitive de $f$ est ainsi

$$
F(x)=-\frac{2x+1}{4}\mathrm e^{-2x}.
$$

Le théorème fondamental du calcul intégral donne

$$
\begin{aligned}
\mathcal A&=F(1)-F(0)\\
&=-\frac{3\mathrm e^{-2}}4-\left(-\frac14\right).
\end{aligned}
$$

L’aire vaut **$\frac14-\frac{3\mathrm e^{-2}}4$ unité d’aire**. **L’affirmation 5 est vraie.**

## Exercice 2

**Rappels de cours.** Une droite est déterminée par un point et un vecteur directeur non nul. Une équation de plan dont le vecteur normal a pour coordonnées $(a\,;b\,;c)$ s’écrit $ax+by+cz+d=0$. Dans un repère orthonormé, le produit scalaire s’obtient en additionnant les produits des coordonnées correspondantes.

### Q1

> [!INDICATION]
> Partir des arêtes qui définissent les trois axes du repère. Pour chaque milieu, prendre la moyenne des coordonnées des deux extrémités.

#### Solution

$$
\begin{array}{c|c}
\text{Point} & \text{Coordonnées}\\ \hline
A & (0\,;0\,;0)\\
B & (1\,;0\,;0)\\
G & (1\,;1\,;1)\\
I & \left(\frac12\,;0\,;0\right)\\
J & \left(1\,;\frac12\,;\frac12\right)
\end{array}
$$

### Q2.a

> [!INDICATION]
> Utiliser $A$ comme point de départ et calculer un vecteur directeur en soustrayant les coordonnées de $A$ à celles de $J$.

#### Solution

Puisque $A$ est l’origine, $\overrightarrow{AJ}=\left(1\,;\frac12\,;\frac12\right)$. On choisit son double $(2\,;1\,;1)$ comme vecteur directeur. Ce choix simplifie les coefficients et définit la même direction.

En partant de $A$, une représentation de $(AJ)$ est donnée pour $s\in\mathbb R$ par

$$
\begin{cases}
x=2s\\
y=s\\
z=s.
\end{cases}
$$

### Q2.b

> [!INDICATION]
> Calculer $\overrightarrow{IG}$ et lire, dans chaque ligne de la représentation proposée, la coordonnée initiale et le coefficient du paramètre.

#### Solution

On part de $I\left(\frac12\,;0\,;0\right)$ dans la direction de $\overrightarrow{IG}$. Les coordonnées du vecteur directeur sont obtenues en soustrayant celles de $I$ à celles de $G$.

$$
\overrightarrow{IG}=\left(1-\frac12\,;1-0\,;1-0\right).
$$

Ainsi, pour $t\in\mathbb R$, les coordonnées obtenues en ajoutant à celles de $I$ le déplacement de vecteur $t\overrightarrow{IG}$ sont

$$
\begin{cases}
x=\frac12+\frac12 t\\
y=t\\
z=t.
\end{cases}
$$

On retrouve la représentation demandée de la droite $(IG)$.

### Q2.c

> [!INDICATION]
> Donner à chaque droite son propre paramètre. Pour un point commun, les abscisses, les ordonnées et les cotes doivent coïncider.

> [!INDICATION]
> Commencer par égaler les ordonnées et reporter la relation obtenue dans l’égalité des abscisses.

#### Solution

Les ordonnées des points donnés par les deux représentations sont respectivement $s$ et $t$. Pour un point commun, l’égalité des ordonnées impose $s=t$. Avec cette relation, les cotes sont aussi égales, et l’égalité des abscisses s’écrit

$$
2t=\frac12+\frac12t.
$$

On obtient $\frac32t=\frac12$, donc $t=\frac13$. En reprenant les coordonnées sur $(AJ)$, l’abscisse vaut deux fois le paramètre et les deux autres coordonnées valent le paramètre. Le seul point commun est donc **$S\left(\frac23\,;\frac13\,;\frac13\right)$**.

> [!METHODE]
> Lorsqu’un point d’intersection est annoncé, on peut aussi vérifier qu’il appartient à chacune des droites, puis établir que leurs vecteurs directeurs sont non colinéaires pour conclure à l’unicité.

### Q3.a

> [!INDICATION]
> Calculer les produits scalaires de $\vec n$ avec deux vecteurs non colinéaires construits à partir des sommets du triangle $ABG$.

#### Solution

Les vecteurs $\overrightarrow{AB}=(1\,;0\,;0)$ et $\overrightarrow{AG}=(1\,;1\,;1)$ dirigent le plan $(ABG)$ car ils sont non colinéaires. Avec $\vec n=(0\,;-1\,;1)$,

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AB}&=0\times 1-1\times 0+1\times 0\\
&=0.
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AG}&=0\times 1-1\times 1+1\times 1\\
&=0.
\end{aligned}
$$

Le vecteur $\vec n$ est non nul et orthogonal à deux directions indépendantes du plan. Il est donc **normal à $(ABG)$**.

### Q3.b

> [!INDICATION]
> Lire les coefficients de $x$, $y$ et $z$ sur le vecteur normal. Choisir ensuite un point du plan pour trouver la constante.

#### Solution

Le vecteur normal $(0\,;-1\,;1)$ donne une équation de la forme

$$
-y+z+d=0.
$$

Les coordonnées de $A$, qui appartient à $(ABG)$, doivent vérifier cette équation. En substituant $y=0$ et $z=0$, on obtient $d=0$. Finalement,

$$
\boxed{-y+z=0}.
$$

### Q3.c

> [!INDICATION]
> Remplacer les coordonnées d’un point de $(d)$ dans l’équation du plan obtenue en Q3.b.

#### Solution

Pour un point de $(d)$, la représentation donnée fournit $y=-t$ et $z=1+t$. En les substituant dans $-y+z=0$, la condition sur le paramètre est

$$
1+2t=0.
$$

Elle donne la valeur unique $t=-\frac12$. En la reportant dans la représentation de $(d)$, on trouve $y=\frac12$ et $z=\frac12$.

L’abscisse vaut $\frac12$ pour tout point de la droite. L’intersection est réduite au point **$L\left(\frac12\,;\frac12\,;\frac12\right)$**.

### Q3.d

> [!INDICATION]
> Calculer les carrés des distances de $L$ à chacun des trois sommets. Comparer les différences de coordonnées en valeur absolue.

#### Solution

Dans le repère orthonormé, le carré d’une distance s’obtient en additionnant les carrés des trois différences de coordonnées. Les vecteurs concernés sont

$$
\overrightarrow{LA}=\left(-\tfrac12\,;-\tfrac12\,;-\tfrac12\right).
$$

$$
\overrightarrow{LB}=\left(\tfrac12\,;-\tfrac12\,;-\tfrac12\right).
$$

$$
\overrightarrow{LG}=\left(\tfrac12\,;\tfrac12\,;\tfrac12\right).
$$

Dans les trois cas, chaque différence a pour carré $\frac14$, donc le carré de la distance vaut $\frac34$. Les distances étant positives, elles valent toutes **$\frac{\sqrt3}{2}$**.

### Q4

> [!INDICATION]
> Choisir deux vecteurs qui partent du sommet où l’on veut vérifier l’angle droit. Leur produit scalaire donne le critère.

#### Solution

Les deux côtés issus de $B$ sont portés par $\overrightarrow{BA}=(-1\,;0\,;0)$ et $\overrightarrow{BG}=(0\,;1\,;1)$. Leur produit scalaire vaut

$$
\begin{aligned}
\overrightarrow{BA}\cdot\overrightarrow{BG}&=(-1)\times 0+0\times 1+0\times 1\\
&=0.
\end{aligned}
$$

Les côtés sont perpendiculaires. **Le triangle $ABG$ est rectangle en $B$.**

### Q5.a

> [!INDICATION]
> Rapprocher les résultats précédents des définitions. Repérer le point équidistant des sommets, l’intersection des médianes et l’intersection des hauteurs du triangle rectangle.

#### Solution

- Le centre du cercle circonscrit est **$L$**.
- Le centre de gravité est **$S$**.
- L’orthocentre est **$B$**.

> [!METHODE]
> Le centre du cercle circonscrit appartient au plan du triangle et se trouve à égale distance des trois sommets. Une médiane relie un sommet au milieu du côté opposé. Dans un triangle rectangle, les côtés de l’angle droit portent deux hauteurs.

### Q5.b

> [!INDICATION]
> Prendre deux vecteurs ayant le même point de départ parmi les trois centres. Tester si leurs coordonnées sont proportionnelles.

#### Solution

À partir de $B$, on calcule

$$
\overrightarrow{BL}=\left(-\frac12\,;\frac12\,;\frac12\right).
$$

$$
\overrightarrow{BS}=\left(-\frac13\,;\frac13\,;\frac13\right).
$$

Le rapport entre les premières coordonnées est $\frac23$. Ce même rapport convient pour les deux autres coordonnées, d’où

$$
\overrightarrow{BS}=\frac23\overrightarrow{BL}.
$$

Les deux vecteurs sont colinéaires et partent de $B$. **Les points $B$, $S$ et $L$ sont donc alignés.** La droite $(BL)$ est la droite d’Euler du triangle $ABG$.

## Exercice 3

**Rappels de cours.** Le nombre de succès lors de $n$ épreuves de Bernoulli indépendantes de même probabilité de succès $p$ suit une loi binomiale. Sa probabilité en $k$ combine le nombre de choix des $k$ positions et la probabilité d’une configuration donnée. L’espérance répond à une question de moyenne sur un grand nombre de répétitions.

### Q1

> [!INDICATION]
> Pour une réponse, identifier le succès et sa probabilité. Examiner ensuite le nombre d’épreuves et les hypothèses qui permettent de compter les succès.

#### Solution

Chaque question fournit une épreuve de Bernoulli. Le succès est « cocher la bonne réponse » et sa probabilité vaut $\frac14$ puisqu’il y a quatre propositions équiprobables et une seule bonne réponse. Les dix choix au hasard sont modélisés comme indépendants, avec la même probabilité de succès à chaque question. Ainsi,

$$
\boxed{X\sim\mathcal B\left(10,\frac14\right)}.
$$

### Q2

> [!INDICATION]
> Calculer la probabilité d’une configuration fixée de bonnes et de mauvaises réponses. Compter ensuite les configurations avec exactement cinq succès.

#### Solution

Pour une configuration précise de cinq réponses correctes et cinq incorrectes, l’indépendance donne le produit de cinq facteurs $\frac14$ et de cinq facteurs $\frac34$. Le nombre de façons de placer les cinq bonnes réponses parmi les dix questions est $\binom{10}{5}$. Ainsi,

$$
P(X=5)=\binom{10}{5}\left(\frac14\right)^5\left(\frac34\right)^5.
$$

En arrondissant à $10^{-4}$ près,

$$
\boxed{P(X=5)\approx 0{,}0584}.
$$

> [!PIEGE]
> Le coefficient binomial tient compte de toutes les positions possibles des cinq bonnes réponses. Le produit de puissances seul correspond à un ordre fixé.

### Q3

> [!INDICATION]
> Utiliser l’espérance d’une loi binomiale et interpréter la valeur en nombre de bonnes réponses par questionnaire.

#### Solution

L’espérance de $\mathcal B(n,p)$ vaut $np$. Ici,

$$
\begin{aligned}
\mathbb E(X)&=10\times\frac14\\
&=2{,}5.
\end{aligned}
$$

Si Dominique répondait au hasard à de nombreux QCM identiques par leur format, le nombre moyen de bonnes réponses par QCM serait **environ $2{,}5$**. Une moyenne peut prendre une valeur non entière.

### Q4.a

> [!INDICATION]
> Identifier les réponses qui donnent la note maximale. Utiliser ensuite l’indépendance et garder le résultat exact.

#### Solution

Chaque bonne réponse contribue au maximum d’un point par question. Avec une seule erreur ou davantage, la note est inférieure à dix points. Ainsi, $Y=10$ correspond à dix bonnes réponses. La probabilité exacte est

$$
\begin{aligned}
P(Y=10)&=\left(\frac14\right)^{10}\\
&=\frac{1}{1\,048\,576}.
\end{aligned}
$$

### Q4.b

> [!INDICATION]
> Pour $k$ bonnes réponses, exprimer le nombre de mauvaises réponses et traduire la condition sur la note par une inéquation.

> [!INDICATION]
> Après avoir isolé $k$, tenir compte du fait que le nombre de bonnes réponses est entier.

#### Solution

Pour $k$ bonnes réponses, Dominique en a $10-k$ de mauvaises. Une note strictement positive vérifie

$$
k-\frac12(10-k)>0.
$$

Cela donne $1{,}5k>5$, puis

$$
k>\frac{10}{3}.
$$

Le plus petit entier qui convient est $4$. Comme la note augmente avec $k$, **elle est positive à partir de quatre bonnes réponses**. L’inégalité large donnerait le même seuil entier, puisque $\frac{10}{3}$ se trouve entre $3$ et $4$.

### Q4.c

> [!INDICATION]
> Traduire l’événement portant sur la note en un événement portant sur $X$, en utilisant le seuil de Q4.b.

#### Solution

Une note est négative ou nulle avec au plus trois bonnes réponses. Il faut donc additionner quatre probabilités de la loi binomiale, en commençant par celle de zéro bonne réponse.

$$
\begin{aligned}
P(Y\le 0)&=\sum_{k=0}^{3}\binom{10}{k}\left(\frac14\right)^k\left(\frac34\right)^{10-k}\\
&=\frac{203\,391}{262\,144}.
\end{aligned}
$$

On arrondit la somme au centième.

$$
\boxed{P(Y\le 0)\approx 0{,}78}.
$$

### Q4.d

> [!INDICATION]
> Écrire séparément les points gagnés et les points retirés en fonction de $X$, puis développer l’expression de la note.

#### Solution

Les $X$ bonnes réponses rapportent $X$ points. Les $10-X$ mauvaises réponses retirent chacune un demi-point. On a donc

$$
\begin{aligned}
Y&=X-\frac12(10-X)\\
&=1{,}5X-5.
\end{aligned}
$$

Le coefficient $1{,}5$ correspond au gain lorsqu’une mauvaise réponse est remplacée par une bonne. Le terme constant $-5$ est la note avec dix mauvaises réponses.

### Q4.e

> [!INDICATION]
> Appliquer la linéarité de l’espérance à l’expression obtenue en Q4.d, puis réutiliser l’espérance de $X$.

#### Solution

L’espérance d’une expression affine $aX+b$ vaut $a\mathbb E(X)+b$. Ainsi,

$$
\begin{aligned}
\mathbb E(Y)&=1{,}5\,\mathbb E(X)-5\\
&=1{,}5\times 2{,}5-5\\
&=-1{,}25.
\end{aligned}
$$

La note moyenne dans ce modèle est **$-1{,}25$ point par QCM**.

## Exercice 4 — Partie A

**Rappels de cours.** Les probabilités des branches qui sortent d’un même nœud s’additionnent pour donner 1. Pour obtenir la probabilité d’un chemin, on multiplie les probabilités le long des branches. Lorsque plusieurs chemins disjoints mènent au même événement, on additionne leurs probabilités.

### Q1

> [!INDICATION]
> Pour chaque nœud, repérer si l’événement du rang en cours est réalisé. Appliquer la règle correspondante et compléter la deuxième branche par différence à 1.

#### Solution

L’arbre commence en $A_1$, qui est certain car $p_1=1$. Depuis un événement réalisé, la branche vers la réalisation au rang suivant porte $0{,}3$. Depuis un événement non réalisé, la branche vers la réalisation porte $0{,}7$. Les branches vers l’événement contraire portent dans chaque cas le complément à 1.

$$
A_1
\begin{cases}
\xrightarrow{0{,}3} A_2
  \begin{cases}
  \xrightarrow{0{,}3} A_3\\
  \xrightarrow{0{,}7} \overline{A_3}
  \end{cases}\\[1em]
\xrightarrow{0{,}7} \overline{A_2}
  \begin{cases}
  \xrightarrow{0{,}7} A_3\\
  \xrightarrow{0{,}3} \overline{A_3}
  \end{cases}
\end{cases}
$$

### Q2

> [!INDICATION]
> Repérer les deux chemins qui se terminent en $A_3$. Calculer leurs probabilités, puis faire leur somme.

#### Solution

Le premier chemin passe par $A_2$ et le second par $\overline{A_2}$. Ils sont disjoints et couvrent toutes les possibilités conduisant à $A_3$. Comme le nœud initial $A_1$ est certain, la première branche donne directement $P(A_2)=0{,}3$ ou $P(\overline{A_2})=0{,}7$. On obtient

$$
\begin{aligned}
p_3&=P(A_2\cap A_3)+P(\overline{A_2}\cap A_3)\\
&=0{,}3\times 0{,}3+0{,}7\times 0{,}7\\
&=0{,}58.
\end{aligned}
$$

### Q3

> [!INDICATION]
> Dans $P_{A_3}(A_2)$, l’événement connu est celui qui figure en indice. L’utiliser pour choisir le dénominateur.

> [!INDICATION]
> Au numérateur, ne garder que le chemin sur lequel les deux événements se réalisent.

#### Solution

Le conditionnement restreint le calcul aux issues où $A_3$ se réalise. Le numérateur est la probabilité de l’intersection $A_2\cap A_3$, soit $0{,}09$ en multipliant les deux probabilités du chemin correspondant. Comme $P(A_3)=0{,}58$,

$$
\begin{aligned}
P_{A_3}(A_2)&=\frac{P(A_2\cap A_3)}{P(A_3)}\\
&=\frac9{58}.
\end{aligned}
$$

D’où, à $10^{-2}$ près,

$$
\boxed{P_{A_3}(A_2)\approx 0{,}16}.
$$

> [!PIEGE]
> La branche allant de $A_2$ à $A_3$ donne $P_{A_2}(A_3)$. L’indice de la probabilité demandée indique que le calcul se fait sachant $A_3$.

## Exercice 4 — Partie B

**Rappel de cours.** Pour une suite vérifiant une relation de la forme $p_{n+1}=ap_n+b$, une valeur $c$ telle que $c=ac+b$ sert de point fixe. En soustrayant cette valeur dans la récurrence, on obtient une relation multiplicative pour l’écart à $c$.

### Q1

> [!INDICATION]
> Le premier niveau sépare $A_n$ de son complémentaire. Pour le second niveau, reprendre les règles de passage au rang suivant.

#### Solution

Par définition, la branche initiale vers $A_n$ porte $p_n$. Celle vers $\overline{A_n}$ porte sa probabilité complémentaire. Pour $n\ge 2$, les probabilités des branches du second niveau sont les mêmes qu’en partie A.

$$
\text{Racine}
\begin{cases}
\xrightarrow{p_n} A_n
  \begin{cases}
  \xrightarrow{0{,}3} A_{n+1}\\
  \xrightarrow{0{,}7} \overline{A_{n+1}}
  \end{cases}\\[1em]
\xrightarrow{1-p_n} \overline{A_n}
  \begin{cases}
  \xrightarrow{0{,}7} A_{n+1}\\
  \xrightarrow{0{,}3} \overline{A_{n+1}}
  \end{cases}
\end{cases}
$$

Pour $n=1$, la branche vers $\overline{A_1}$ a un poids nul. On ne peut donc pas conditionner par $\overline{A_1}$. Seules les branches issues de $A_1$ interviennent, comme en partie A.

### Q2.a

> [!INDICATION]
> Décomposer $A_{n+1}$ suivant que $A_n$ s’est réalisé ou non, puis utiliser les deux chemins de l’arbre qui aboutissent à $A_{n+1}$.

#### Solution

Les événements $A_n\cap A_{n+1}$ et $\overline{A_n}\cap A_{n+1}$ sont disjoints et leur réunion est $A_{n+1}$. On obtient les probabilités de ces intersections en multipliant les poids des branches de chaque chemin. Quand $n=1$, le chemin issu de $\overline{A_1}$ a un poids initial nul et sa contribution est zéro. Pour tout $n\ge 1$,

$$
\begin{aligned}
p_{n+1}&=0{,}3p_n+0{,}7(1-p_n)\\
&=-0{,}4p_n+0{,}7.
\end{aligned}
$$

### Q2.b

> [!INDICATION]
> Écrire $u_{n+1}$ en remplaçant $p_{n+1}$ par la formule précédente. Chercher ensuite à faire apparaître $p_n-0{,}5$.

#### Solution

Par définition, $u_{n+1}=p_{n+1}-0{,}5$. La constante $0{,}5$ vérifie

$$
0{,}5=-0{,}4\times 0{,}5+0{,}7.
$$

On peut donc soustraire cette égalité à la relation vérifiée par $p_{n+1}$. Il reste

$$
\begin{aligned}
u_{n+1}&=-0{,}4(p_n-0{,}5)\\
&=-0{,}4u_n.
\end{aligned}
$$

Enfin, comme $p_1=1$, le premier terme $u_1=p_1-0{,}5$ vaut $0{,}5$. **La suite $(u_n)$ est géométrique, de raison $-0{,}4$ et de premier terme $0{,}5$.**

### Q2.c

> [!INDICATION]
> Compter le nombre de passages d’un rang au suivant entre les rangs $1$ et $n$. Revenir ensuite de $u_n$ à $p_n$.

#### Solution

Pour passer de $u_1$ à $u_n$, on multiplie $n-1$ fois par la raison. Le terme général est donc

$$
\boxed{u_n=\frac12(-0{,}4)^{n-1}}.
$$

En ajoutant $\frac12$ à $u_n$, on obtient

$$
\boxed{p_n=\frac12+\frac12(-0{,}4)^{n-1}}.
$$

> [!METHODE]
> Vérifier l’expression aux deux premiers rangs. Ici, elle redonne $p_1=1$ et $p_2=0{,}3$, en accord avec l’arbre de la partie A.

### Q2.d

> [!INDICATION]
> Regarder la valeur absolue de la raison pour déterminer la limite des puissances qui figurent dans $p_n$.

#### Solution

La valeur absolue de la raison $-0{,}4$ est $0{,}4$, strictement inférieure à $1$. Ainsi, $(-0{,}4)^{n-1}$ tend vers zéro quand $n$ tend vers l’infini. La partie constante de l’expression de $p_n$ donne alors

$$
\boxed{\lim_{n\to+\infty}p_n=\frac12}.
$$

La raison négative explique que les termes s’approchent de $\frac12$ en alternant de part et d’autre de cette valeur.

## Exercice 4 — Partie C

La probabilité $x$ donnée dans cette partie est celle d’un changement d’état entre deux rangs, dans un sens comme dans l’autre. On reprend le calcul par les chemins, puis on vérifie le terme général par une démonstration par récurrence.

### Q1

> [!INDICATION]
> Déterminer les deux probabilités de branche qui mènent à $A_{n+1}$. Attention à l’événement conditionné dans chacune des deux données de l’énoncé.

#### Solution

Depuis $A_n$, c’est le passage à $\overline{A_{n+1}}$ qui a la probabilité $x$. La branche complémentaire porte donc $1-x$.

Au rang 1, $P(\overline{A_1})=0$, donc on ne peut pas conditionner par $\overline{A_1}$. Comme $A_1$ est certain, on a directement $p_2=1-x$.

Dès le rang 2, les deux issues ont une probabilité strictement positive, car chaque nœud atteint donne deux branches de poids $x$ et $1-x$. Depuis $\overline{A_n}$, le passage à $A_{n+1}$ a alors la probabilité $x$.

On pondère les deux probabilités de passage vers $A_{n+1}$ par celles de leurs nœuds de départ. La formule obtenue redonne aussi $p_2=1-x$ pour $n=1$, donc elle vaut pour tout $n\ge 1$.

$$
\begin{aligned}
p_{n+1}&=(1-x)p_n+x(1-p_n)\\
&=(1-2x)p_n+x.
\end{aligned}
$$

### Q2

> [!INDICATION]
> Pour l’initialisation, remplacer $n$ par 1 dans l’expression proposée et comparer à la condition initiale.

> [!INDICATION]
> Pour l’hérédité, injecter l’expression supposée de $p_n$ dans la relation de Q1. Séparer le terme portant la puissance des deux termes constants.

#### Solution

Posons $q=1-2x$. La formule à prouver devient $p_n=\frac12q^{n-1}+\frac12$. Au rang 1, le facteur $q^0$ s’interprète comme le produit de zéro facteur et vaut 1, y compris pour $x=\frac12$.

**Initialisation.** Pour $n=1$, le membre de droite $\frac12q^0+\frac12$ vaut 1. Il est bien égal à $p_1$.

**Hérédité.** Supposons la formule vraie à un rang $n\ge 1$. On remplace $p_n$ dans la récurrence.

$$
\begin{aligned}
p_{n+1}&=q\left(\frac12q^{n-1}+\frac12\right)+x\\
&=\frac12q^n+\frac q2+x.
\end{aligned}
$$

Le terme constant se simplifie en utilisant la définition de $q$.

$$
\begin{aligned}
\frac q2+x&=\frac{1-2x}{2}+x\\
&=\frac12.
\end{aligned}
$$

On obtient $p_{n+1}=\frac12q^n+\frac12$, qui est exactement la formule au rang $n+1$. L’hérédité est donc établie.

Par récurrence, pour tout $n\ge 1$,

$$
\boxed{p_n=\frac12(1-2x)^{n-1}+\frac12}.
$$

Pour $x=\frac12$, la récurrence de Q1 donne directement $p_n=\frac12$ à partir du rang $2$, en accord avec la formule.

### Q3

> [!INDICATION]
> Encadrer $1-2x$ à partir de l’hypothèse $0<x<1$, puis appliquer le résultat de cours sur une puissance dont la base est de valeur absolue inférieure à 1.

#### Solution

On a $1-2x<1$ puisque $x>0$. On a aussi $1-2x>-1$ puisque $x<1$. Donc $\lvert 1-2x\rvert<1$ et

$$
\lim_{n\to+\infty}(1-2x)^{n-1}=0.
$$

En prenant la limite dans l’expression du terme général, on obtient

$$
\boxed{\lim_{n\to+\infty}p_n=\frac12}.
$$

## Bilan

- **Étude de fonctions.** Dériver en conservant un facteur exponentiel pour lire le signe, puis distinguer les rôles de $f'$ et de $f''$. Pour une équation, justifier l’existence et l’unicité sur le domaine pertinent. Pour une aire, contrôler le signe et calculer la différence des valeurs d’une primitive.
- **Géométrie dans l’espace.** Passer d’un point et d’un vecteur à des équations de droite. Pour une intersection, donner un paramètre à chaque droite ou substituer les coordonnées dans l’équation d’un plan. Utiliser la proportionnalité de deux vecteurs de même origine pour l’alignement.
- **Loi binomiale.** Repérer le succès, la répétition indépendante et la probabilité commune. Lorsqu’un barème dépend du nombre de succès, traduire les seuils de note en événements sur ce nombre avant de calculer une probabilité.
- **Arbres et suites.** Multiplier le long d’un chemin et additionner les chemins disjoints. Pour une récurrence affine, l’écart au point fixe fait apparaître une puissance. Dans la partie C, la démonstration par récurrence vérifie indépendamment l’expression du terme général.

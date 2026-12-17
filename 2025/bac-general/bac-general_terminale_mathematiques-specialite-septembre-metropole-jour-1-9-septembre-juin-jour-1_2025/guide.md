# Bac général Terminale — Mathématiques (spécialité) — Métropole, 9 septembre 2025, jour 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a1c001ad846a32d6ef458b9adc14d3a7e1c424f5#diff-7aad54c81a3b4c2fbc5fd20ad43a3c8aeef6c3f4cec9782ab212f8f0c269242e) |

## Présentation du sujet

Les quatre exercices sont obligatoires et indépendants. L’épreuve dure quatre heures. Le sujet autorise la calculatrice avec mode examen actif ou une calculatrice sans mémoire de type collège.

- **Exercice 1 (5 points)** — Équation différentielle du premier ordre, variations, théorème des valeurs intermédiaires, intégration par parties et valeur moyenne.
- **Exercice 2 (5 points)** — Droites et plans de l’espace, coordonnées, produit scalaire, projeté orthogonal et volumes.
- **Exercice 3 (6 points)** — Récurrence, convergence, point fixe, suite géométrique et boucle Python.
- **Exercice 4 (4 points)** — Dénombrement, probabilités conditionnelles, loi binomiale et espérance.

Les calculs de dérivée, de coordonnées et d’espérance constituent des points d’entrée directs. Les justifications qui demandent le plus de soin sont l’unicité du seuil de glycémie, l’identification des deux hauteurs et la preuve de minimalité des rangs. Une répartition possible est de consacrer respectivement 55, 55, 65 et 40 minutes aux exercices, puis de garder 25 minutes pour la relecture.

## Exercice 1 — Partie A

On vérifie une solution particulière de $(E)$, puis on résout l’équation homogène associée pour obtenir toute la famille de solutions.

**Rappel de cours** — Sur $\mathbb R$, les solutions de $y'=ay$ sont les fonctions $t\mapsto C\mathrm e^{at}$. La constante $C$ parcourt les réels.

### Q1

> [!INDICATION]
> Dériver le produit qui définit $u$, puis calculer le membre de gauche de $(E)$ avec cette fonction.

#### Solution

Le produit de $t$ et de $\mathrm e^{-0{,}4t}$ définit une fonction dérivable sur $\mathbb R$. La dérivée de $t\mapsto\mathrm e^{-0{,}4t}$ est $t\mapsto-0{,}4\mathrm e^{-0{,}4t}$. Par la règle du produit,

$$
u'(t)=\mathrm e^{-0{,}4t}-0{,}4t\mathrm e^{-0{,}4t}.
$$

On ajoute le terme $0{,}4u(t)$ et les termes contenant $t\mathrm e^{-0{,}4t}$ se compensent.

$$
\begin{aligned}
u'(t)+0{,}4u(t)&=\mathrm e^{-0{,}4t}-0{,}4t\mathrm e^{-0{,}4t}+0{,}4t\mathrm e^{-0{,}4t}\\
&=\mathrm e^{-0{,}4t}.
\end{aligned}
$$

Cette égalité vaut pour tout réel $t$. **La fonction $u$ est solution de $(E)$.**

### Q2a

> [!INDICATION]
> Exprimer $f$ à partir de $g$ et de $u$, puis regrouper les termes qui dépendent de chacune des deux fonctions.

#### Solution

On suppose que $g$ vérifie $(H)$. La relation $f=g+u$ entraîne $f'=g'+u'$. Pour tout réel $t$,

$$
f'(t)+0{,}4f(t)=\bigl(g'(t)+0{,}4g(t)\bigr)+\bigl(u'(t)+0{,}4u(t)\bigr).
$$

La première parenthèse vaut $0$ par hypothèse. La seconde vaut $\mathrm e^{-0{,}4t}$ d’après la Q1. Le membre de gauche vaut donc $\mathrm e^{-0{,}4t}$ et **$f$ est solution de $(E)$.**

### Q2b

> [!INDICATION]
> Isoler $y'$ pour reconnaître une équation différentielle du cours.

#### Solution

On réécrit $(H)$ sous la forme

$$
y'=-0{,}4y.
$$

On applique le résultat sur $y'=ay$ avec $a=-0{,}4$. Les solutions sur $\mathbb R$ sont les fonctions

$$
\boxed{g(t)=C\mathrm e^{-0{,}4t}}
$$

où $C$ est un réel quelconque. La valeur $C=0$ donne la fonction nulle.

### Q2c

> [!INDICATION]
> Utiliser l’équivalence entre les deux équations et remplacer la solution de l’équation homogène par sa forme générale.

#### Solution

La Q2a et la réciproque admise donnent une condition nécessaire et suffisante. Une fonction $f$ résout $(E)$ exactement lorsque sa différence avec $u$ résout l’équation homogène.

On obtient donc toutes les solutions en choisissant une constante $C$ et en ajoutant $u$ à la solution correspondante de $(H)$.

$$
\begin{aligned}
f(t)&=t\mathrm e^{-0{,}4t}+C\mathrm e^{-0{,}4t}\\
&=\boxed{(t+C)\mathrm e^{-0{,}4t}}.
\end{aligned}
$$

> [!METHODE]
> Ici, la différence de deux solutions de $(E)$ vérifie l’équation homogène. En fixant une des deux solutions, on décrit ainsi l’ensemble des autres.

### Q2d

> [!INDICATION]
> Évaluer la solution générale au temps initial pour identifier la constante.

#### Solution

Dans l’expression obtenue à la Q2c, le facteur exponentiel vaut $1$ en $t=0$. Il vient

$$
f(0)=C.
$$

La condition initiale impose donc l’unique valeur $C=1$. **La solution cherchée est**

$$
\boxed{f(t)=(t+1)\mathrm e^{-0{,}4t}}.
$$

## Exercice 1 — Partie B

La fonction trouvée en partie A modélise la glycémie sur les six heures après le repas. On étudie d’abord son évolution, puis on calcule sa moyenne. **Rappel de cours** — Sur un intervalle où une fonction continue est strictement monotone, chaque valeur strictement comprise entre les images des bornes est atteinte une seule fois.

### Q1a

> [!INDICATION]
> Appliquer la règle du produit et mettre l’exponentielle en facteur.

#### Solution

La dérivée de $t+1$ vaut $1$. La dérivée du facteur exponentiel fait apparaître le coefficient $-0{,}4$ par composition. Ainsi, pour tout $t\in[0\,;\,6]$,

$$
\begin{aligned}
f'(t)&=\mathrm e^{-0{,}4t}-0{,}4(t+1)\mathrm e^{-0{,}4t}\\
&=\bigl(1-0{,}4(t+1)\bigr)\mathrm e^{-0{,}4t}\\
&=\boxed{(-0{,}4t+0{,}6)\mathrm e^{-0{,}4t}}.
\end{aligned}
$$

### Q1b

> [!INDICATION]
> Identifier le facteur de la dérivée qui détermine son signe. Calculer les images des bornes et du point où le signe change.

#### Solution

Puisque $\mathrm e^{-0{,}4t}>0$, $f'(t)$ a le signe de $-0{,}4t+0{,}6$. Cette expression affine s’annule pour

$$
t=\frac{0{,}6}{0{,}4}.
$$

La racine vaut $1{,}5$. Comme le coefficient de $t$ est négatif, la dérivée est positive à gauche et négative à droite. La fonction est donc strictement croissante jusqu’à $1{,}5$ heure, puis strictement décroissante.

$$
\begin{array}{c|ccccc}
t & 0 & & 1{,}5 & & 6 \\ \hline
f'(t) & & + & 0 & - & \\ \hline
 & & & 2{,}5\mathrm e^{-0{,}6} & & \\
f(t) & & \nearrow & & \searrow & \\
 & 1 & & & & 7\mathrm e^{-2{,}4}
\end{array}
$$

**Le maximum est atteint après $1{,}5$ heure et vaut $2{,}5\mathrm e^{-0{,}6}\ \mathrm{g}\cdot\mathrm{L}^{-1}$.**

### Q2a

> [!INDICATION]
> Examiner séparément les deux intervalles de monotonie du tableau.

> [!INDICATION]
> Sur chaque intervalle, comparer les images des bornes au seuil. Utiliser la continuité pour l’existence et la monotonie stricte pour l’unicité.

#### Solution

Sur $[0\,;\,1{,}5]$, $f$ est croissante et sa plus petite valeur est $f(0)=1$. Cette valeur dépasse $0{,}7$, donc toute cette branche est au-dessus du seuil.

Sur $[1{,}5\,;\,6]$, on sait que $f(1{,}5)\geq1$. À l’autre extrémité,

$$
f(6)=7\mathrm e^{-2{,}4}.
$$

Le calcul donne environ $0{,}635$, strictement inférieur à $0{,}7$. Comme $f$ est continue, le théorème des valeurs intermédiaires assure l’existence d’un temps où la glycémie vaut $0{,}7$.

La stricte décroissance sur $[1{,}5\,;\,6]$ assure qu’il n’y en a qu’un sur cet intervalle. **Il existe une unique solution $\alpha$ sur $[0\,;\,6]$.**

### Q2b

> [!INDICATION]
> Sur la branche décroissante, encadrer le temps du franchissement par des essais à la calculatrice. Convertir ensuite l’encadrement en minutes.

#### Solution

Sur l’intervalle décroissant, $f(t)<0{,}7$ lorsque $t>\alpha$. La branche croissante reste au-dessus du seuil, donc l’hypoglycémie correspond à $t\in]\alpha\,;\,6]$ sur la durée étudiée.

À la calculatrice, les deux essais suivants suffisent à déterminer l’arrondi demandé.

$$
\begin{array}{c|c|c}
t\ (\mathrm{h}) & f(t)\ (\mathrm{g}\cdot\mathrm{L}^{-1}) & \text{Position} \\ \hline
5{,}615 & \approx 0{,}700010 & \text{Au-dessus du seuil} \\
5{,}616 & \approx 0{,}699836 & \text{En dessous du seuil}
\end{array}
$$

La décroissance donne $5{,}615<\alpha<5{,}616$. En multipliant les bornes par $60$, on situe le franchissement entre $336{,}9$ et $336{,}96$ minutes. L’arrondi est $337$ minutes. **La personne est en hypoglycémie dès que le temps dépasse ce seuil, situé à environ 5 h 37 min après la fin du repas.**

> [!PIEGE]
> À l’instant $\alpha$, la glycémie vaut exactement $0{,}7\ \mathrm{g}\cdot\mathrm{L}^{-1}$. L’intervalle d’hypoglycémie s’ouvre donc en $\alpha$.

### Q3a

> [!INDICATION]
> Dans l’intégration par parties, dériver le facteur affine et prendre une primitive de l’exponentielle.

#### Solution

On choisit $p(t)=t+1$ et $q'(t)=\mathrm e^{-0{,}4t}$. Alors $p'(t)=1$ et une primitive convenable pour le second facteur est

$$
q(t)=-2{,}5\mathrm e^{-0{,}4t}.
$$

La formule $\int_0^6 pq'=[pq]_0^6-\int_0^6 p'q$ donne

$$
\int_0^6 f(t)\,\mathrm dt
=\left[-2{,}5(t+1)\mathrm e^{-0{,}4t}\right]_0^6
+2{,}5\int_0^6 \mathrm e^{-0{,}4t}\,\mathrm dt.
$$

En utilisant de nouveau la primitive de l’exponentielle, on réunit les deux termes dans le même crochet.

$$
\begin{aligned}
\int_0^6 f(t)\,\mathrm dt
&=\left[-\bigl(2{,}5(t+1)+6{,}25\bigr)\mathrm e^{-0{,}4t}\right]_0^6\\
&=\boxed{-23{,}75\mathrm e^{-2{,}4}+8{,}75}.
\end{aligned}
$$

> [!METHODE]
> Pour un produit « polynôme de degré un × exponentielle », dériver le polynôme ramène l’intégrale restante à une exponentielle seule.

### Q3b

> [!INDICATION]
> Diviser l’intégrale par la longueur de l’intervalle d’observation.

#### Solution

La valeur moyenne d’une fonction continue sur $[a\,;\,b]$, avec $a<b$, est son intégrale divisée par $b-a$. Ici la longueur est $6$ heures. On obtient

$$
\begin{aligned}
\overline f&=\frac{1}{6}\int_0^6 f(t)\,\mathrm dt\\
&=\frac{8{,}75-23{,}75\mathrm e^{-2{,}4}}{6}.
\end{aligned}
$$

La division par une durée redonne l’unité de la glycémie. **La moyenne est d’environ $1{,}10\ \mathrm{g}\cdot\mathrm{L}^{-1}$.**

### Q3c

> [!INDICATION]
> Intégrer l’équation différentielle sur l’intervalle de mesure. Rechercher ce que devient l’intégrale de $f'$.

#### Solution

On part de $f'(t)+0{,}4f(t)=\mathrm e^{-0{,}4t}$. L’intégrale de $f'$ vaut $f(6)-f(0)$. L’intégrale du membre de droite se calcule avec la primitive trouvée à la Q3a. On obtient

$$
f(6)-f(0)+0{,}4\int_0^6 f(t)\,\mathrm dt
=2{,}5(1-\mathrm e^{-2{,}4}).
$$

On isole l’intégrale. Avec $f(0)=1$ et $f(6)=7\mathrm e^{-2{,}4}$, il vient

$$
\begin{aligned}
\int_0^6 f(t)\,\mathrm dt
&=\frac{2{,}5(1-\mathrm e^{-2{,}4})-7\mathrm e^{-2{,}4}+1}{0{,}4}\\
&=\boxed{8{,}75-23{,}75\mathrm e^{-2{,}4}}.
\end{aligned}
$$

**En divisant par six, on retrouve la valeur moyenne.**

## Exercice 2 — Partie A

On exploite la disposition des faces et des arêtes du cube. **Rappel de cours** — Une droite perpendiculaire à deux droites sécantes d’un plan est perpendiculaire à ce plan.

### Q1

> [!INDICATION]
> Situer $M$ à partir de la relation vectorielle et trouver un plan qui contient $(FM)$.

> [!INDICATION]
> Examiner dans ce plan les deux arêtes du cube qui se rencontrent en $F$.

#### Solution

La relation $\overrightarrow{BM}=\overrightarrow{AB}$ place $M$ sur la droite $(AB)$, au-delà du point B dans le sens de A vers B. Les points $F$ et $M$ appartiennent donc au plan de la face $ABFE$.

La droite $(FG)$ est perpendiculaire à $(FE)$ dans la face supérieure $EFGH$. Elle est aussi perpendiculaire à $(FB)$ dans la face latérale $BCGF$.

Les droites $(FE)$ et $(FB)$ se coupent en $F$. Elles sont contenues dans le plan $(ABF)$, auquel $(FG)$ est donc perpendiculaire.

La droite $(FM)$ est contenue dans ce plan et passe par $F$. **Les droites $(FG)$ et $(FM)$ sont perpendiculaires.**

### Q2

> [!INDICATION]
> Identifier deux droites parallèles du cube qui, prolongées, portent les quatre points.

#### Solution

Les arêtes $[AB]$ et $[HG]$ ont la même direction. Les droites distinctes $(AB)$ et $(GH)$ sont donc parallèles et définissent un plan.

Les points $A$ et $M$ appartiennent à $(AB)$. Les points $G$ et $H$ appartiennent à $(GH)$. **Les quatre points sont bien coplanaires.**

## Exercice 2 — Partie B

Le repère orthonormé permet de passer des arêtes aux coordonnées. Les produits scalaires servent à reconnaître l’angle droit et la direction normale au plan du triangle. **Rappel de cours** — Les coordonnées d’un vecteur s’obtiennent en soustrayant les coordonnées de son origine à celles de son extrémité.

### Q1

> [!INDICATION]
> Relever les coordonnées des sommets utiles en suivant les directions des trois arêtes du repère. Calculer ensuite celles de $M$ par translation.

#### Solution

Le repère donne $A(0\,;\,0\,;\,0)$ et $B(1\,;\,0\,;\,0)$. Pour atteindre $G$, on avance d’une unité dans chacune des trois directions, donc $G(1\,;\,1\,;\,1)$.

Le point $H(0\,;\,1\,;\,1)$ est obtenu en avançant seulement dans les directions de $\overrightarrow{AD}$ et de $\overrightarrow{AE}$. On obtient M en translatant $B$ du vecteur $\overrightarrow{AB}$, d’où $M(2\,;\,0\,;\,0)$. Les différences de coordonnées donnent

$$
\overrightarrow{GM}=\begin{pmatrix}1\\-1\\-1\end{pmatrix}.
$$

$$
\overrightarrow{AH}=\begin{pmatrix}0\\1\\1\end{pmatrix}.
$$

Tout multiple de $\overrightarrow{AH}$ a une première coordonnée nulle. Celle de $\overrightarrow{GM}$ vaut $1$ et $\overrightarrow{AH}$ est non nul. **Les deux vecteurs sont donc non colinéaires.**

### Q2a

> [!INDICATION]
> Partir du point $G$ et ajouter un multiple d’un vecteur directeur de $(GM)$.

#### Solution

Un point P appartient à $(GM)$ si et seulement si $\overrightarrow{GP}=t\overrightarrow{GM}$ pour un réel $t$. En coordonnées, on ajoute donc aux coordonnées de $G$ celles du vecteur $t\overrightarrow{GM}$. Cela donne la représentation paramétrique suivante, avec $t\in\mathbb R$.

$$
\boxed{\begin{cases}
x=1+t\\
y=1-t\\
z=1-t
\end{cases}}.
$$

Pour $t=0$, on retrouve $G$. Pour $t=1$, on retrouve $M$.

### Q2b

> [!INDICATION]
> Égaler les abscisses dans les deux représentations. Vérifier ensuite que les deux autres coordonnées conviennent pour une même valeur de $k$.

#### Solution

Dans la représentation de $(AH)$, l’abscisse est nulle. Sur $(GM)$, cela impose $t=-1$. En substituant cette valeur, les coordonnées $y$ et $z$ valent toutes deux $2$.

Avec $k=2$ dans la représentation de $(AH)$, on obtient le même point. Comme l’abscisse nulle détermine une seule valeur de $t$, **les droites se coupent en un unique point, $N(0\,;\,2\,;\,2)$.**

### Q3a

> [!INDICATION]
> Choisir les deux vecteurs qui partent du sommet de l’angle à étudier, puis calculer leur produit scalaire.

#### Solution

Comme $A$ est l’origine, $\overrightarrow{AM}$ a pour coordonnées $(2\,;\,0\,;\,0)$. Celles de $\overrightarrow{AN}$ sont $(0\,;\,2\,;\,2)$. Dans le repère orthonormé, on multiplie les composantes de même rang, puis on additionne les produits.

$$
\begin{aligned}
\overrightarrow{AM}\cdot\overrightarrow{AN}&=2\times 0+0\times 2+0\times 2\\
&=0.
\end{aligned}
$$

Les vecteurs étant tous deux non nuls, les côtés $[AM]$ et $[AN]$ forment un angle droit. **Le triangle $AMN$ est rectangle en $A$.**

### Q3b

> [!INDICATION]
> Calculer les longueurs des deux côtés de l’angle droit. L’un de ces côtés peut servir de hauteur relative à l’autre.

#### Solution

Les coordonnées des vecteurs donnent $AM=2$. Pour $AN$, la formule de la norme conduit à

$$
\begin{aligned}
AN&=\sqrt{0^2+2^2+2^2}\\
&=2\sqrt 2.
\end{aligned}
$$

Puisque les côtés sont perpendiculaires, l’aire du triangle vaut

$$
\begin{aligned}
\mathcal A(AMN)&=\frac{AM\times AN}{2}\\
&=\boxed{2\sqrt 2}
\end{aligned}
$$

en unités d’aire du repère.

### Q4a

> [!INDICATION]
> Choisir une diagonale de la face $BCGF$ et utiliser la formule du milieu.

#### Solution

Le centre du carré $BCGF$ est le milieu de chacune de ses diagonales. On choisit $[BG]$, avec $B(1\,;\,0\,;\,0)$ et $G(1\,;\,1\,;\,1)$.

L’abscisse reste $1$ et chacune des deux autres coordonnées est la moyenne de $0$ et de $1$. **On obtient $J(1\,;\,\tfrac12\,;\,\tfrac12)$.**

### Q4b

> [!INDICATION]
> Utiliser les coordonnées de $F$ et de $J$. Tester l’orthogonalité du vecteur obtenu avec deux directions non colinéaires du plan.

#### Solution

On a $F(1\,;\,0\,;\,1)$. On en déduit

$$
\overrightarrow{FJ}=\begin{pmatrix}0\\\tfrac12\\-\tfrac12\end{pmatrix}.
$$

Le produit scalaire avec $\overrightarrow{AM}$ est nul, car le premier vecteur a une abscisse nulle et le second a ses deux autres coordonnées nulles. Pour la seconde direction du plan,

$$
\begin{aligned}
\overrightarrow{FJ}\cdot\overrightarrow{AN}&=0\times 0+\tfrac12\times 2-\tfrac12\times 2\\
&=0.
\end{aligned}
$$

Le plan $(AMN)$ est dirigé par les deux vecteurs non colinéaires $\overrightarrow{AM}$ et $\overrightarrow{AN}$. Le vecteur $\overrightarrow{FJ}$ est orthogonal à ces deux directions et il est non nul. **C’est donc un vecteur normal à $(AMN)$.**

### Q4c

> [!INDICATION]
> Écrire une équation du plan avec le vecteur normal et le point $A$, puis y tester les coordonnées de $J$.

#### Solution

Le plan $(AMN)$ passe par l’origine et admet $\overrightarrow{FJ}$ pour vecteur normal. Ses points sont donc ceux pour lesquels l’expression $\tfrac12y-\tfrac12z$ est nulle. Il a pour équation

$$
y=z.
$$

Le point $J$ y appartient, puisque son ordonnée et sa cote valent toutes deux $\tfrac12$. La droite passant par $F$ et perpendiculaire au plan est $(FJ)$. Elle rencontre le plan en $J$.

**Le point $J$ est le projeté orthogonal de $F$ sur $(AMN)$.**

> [!METHODE]
> Pour identifier un projeté orthogonal, établir l’appartenance du point au plan et la perpendicularité de la droite qui le relie au point à projeter.

### Q5

> [!INDICATION]
> Choisir pour chaque solide la base dont l’aire est déjà connue, puis repérer le pied de la hauteur associée.

#### Solution

Pour le tétraèdre $AMNF$, on choisit la base $AMN$ et le sommet $F$. La hauteur relative à cette base est $FJ$, car $J$ est le projeté de $F$. On calcule la norme du vecteur de la Q4b.

$$
\begin{aligned}
FJ&=\sqrt{0^2+\left(\tfrac12\right)^2+\left(-\tfrac12\right)^2}\\
&=\frac{\sqrt 2}{2}.
\end{aligned}
$$

L’aire de la base vaut $2\sqrt 2$. On en déduit

$$
\begin{aligned}
\mathcal V(AMNF)&=\frac13\times 2\sqrt 2\times\frac{\sqrt 2}{2}\\
&=\frac23.
\end{aligned}
$$

La pyramide $BCGFM$ a pour base le carré $BCGF$, de côté $1$. Son sommet est $M$.

La direction de $(BM)$ est celle de $\overrightarrow{AB}$. Elle est orthogonale aux directions de $(BC)$ et $(BF)$, deux droites sécantes du plan de la base. La hauteur est donc $BM=1$. Ainsi,

$$
\begin{aligned}
\mathcal V(BCGFM)&=\frac13\times 1^2\times 1\\
&=\frac13.
\end{aligned}
$$

Les volumes sont exprimés en unités de volume du repère. Par comparaison,

$$
\boxed{\mathcal V(AMNF)=2\mathcal V(BCGFM)}.
$$

## Exercice 3 — Partie A

On établit les variations de la fonction d’itération, puis on les utilise pour contrôler la suite et déterminer sa limite. **Rappel de cours** — Toute suite décroissante et minorée converge.

### Q1

> [!INDICATION]
> Décomposer $f$ en une fonction affine suivie de la racine carrée. Examiner l’image de la borne gauche et le comportement à l’infini.

#### Solution

Sur $[2\,;\,+\infty[$, $x\mapsto 3x-2$ est strictement croissante et ses valeurs sont au moins égales à $4$. La racine carrée est strictement croissante sur $[0\,;\,+\infty[$. Par composition, $f$ est strictement croissante sur l’intervalle de l’étude.

En $2$, le radicand vaut $4$, donc $f(2)=2$. Le radicand $3x-2$ tend vers $+\infty$ lorsque $x$ tend vers l’infini. Par composition des limites,

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}.
$$

Ces résultats justifient la ligne croissante du tableau, **de $2$ vers $+\infty$**.

### Q2a

> [!INDICATION]
> Pour l’initialisation, calculer le premier terme après $u_0$. Dans l’hérédité, appliquer $f$ aux termes dont l’ordre est déjà connu.

> [!INDICATION]
> Utiliser la valeur de $f(2)$ pour conserver la borne inférieure. Vérifier aussi la borne supérieure du terme qui figure à droite au rang suivant.

#### Solution

La propriété au rang $n$ est $2\leq u_{n+1}\leq u_n\leq6$.

**Initialisation.** On a $u_0=6$, donc le premier radicand vaut $16$. On obtient $u_1=4$ et la propriété est vérifiée au rang $0$.

**Hérédité.** Supposons la propriété vraie au rang $n$. On applique $f$ aux inégalités $2\leq u_{n+1}\leq u_n$. Les trois nombres appartiennent au domaine de $f$ et cette fonction est croissante.

$$
\begin{aligned}
f(2)&\leq f(u_{n+1})\\
f(u_{n+1})&\leq f(u_n).
\end{aligned}
$$

Comme $f(2)=2$, on obtient $2\leq u_{n+2}\leq u_{n+1}$. L’hypothèse donne aussi $u_{n+1}\leq6$, ce qui complète la propriété au rang $n+1$.

Par récurrence, **pour tout entier naturel $n$, $2\leq u_{n+1}\leq u_n\leq6$.**

### Q2b

> [!INDICATION]
> Extraire de l’encadrement le sens de variation et une borne qui permettent d’appliquer un théorème de convergence.

#### Solution

L’inégalité $u_{n+1}\leq u_n$ pour tout $n$ donne la décroissance. La borne $u_n\geq2$ donne la minoration. On a donc les deux hypothèses du théorème de convergence des suites décroissantes minorées. **La suite $(u_n)$ converge vers une limite réelle, au moins égale à $2$.**

### Q3

> [!INDICATION]
> Résoudre l’équation de point fixe sur le domaine de $f$. L’élévation au carré est possible après avoir examiné le signe des membres.

#### Solution

La limite $\ell$ est dans $[2\,;\,+\infty[$. L’énoncé admet qu’elle vérifie $\sqrt{3\ell-2}=\ell$. Les deux membres sont positifs, donc l’égalité est équivalente à l’égalité de leurs carrés. Après déplacement de tous les termes dans le membre de gauche, on obtient

$$
\ell^2-3\ell+2=0.
$$

On factorise le trinôme en cherchant deux racines dont la somme vaut $3$ et le produit $2$.

$$
(\ell-1)(\ell-2)=0.
$$

Les racines sont $1$ et $2$. La condition $\ell\geq2$ sélectionne $2$, qui vérifie bien $f(2)=2$. **La limite est $\ell=2$.**

### Q4a

> [!INDICATION]
> Relier les variables `u` et `n` aux termes de la suite. Traduire la condition qui fait sortir de la boucle.

#### Solution

Le code de l’énoncé est le suivant.

```python
from math import *

def rang(a):
    u = 6
    n = 0
    while u >= a:
        u = sqrt(3*u - 2)
        n = n + 1
    return n
```

Au départ, `u` contient $u_0$ et `n` vaut $0$. Une itération remplace $u_n$ par $u_{n+1}$ et augmente le compteur d’une unité. La boucle rend la main dès que $u_n<a$. L’étude se fait avec les valeurs mathématiques de la suite.

Puisque $(u_n)$ converge vers $2$, elle finit par passer sous tout nombre strictement supérieur à $2$. Comme $2{,}000001$ est un tel nombre, **l’appel `rang(2.000001)` renvoie le premier entier $n$ pour lequel $u_n<2{,}000001$.**

### Q4b

> [!INDICATION]
> Étudier les valeurs de $a$ de part et d’autre de la limite. Comparer aussi le cas d’égalité à la condition de boucle.

#### Solution

Si $a>2$, on applique la convergence avec un intervalle ouvert centré en $2$ de rayon $a-2$. À partir d’un certain rang, les termes sont dans cet intervalle, dont la borne supérieure est $a$. La condition $u_n<a$ finit donc par être satisfaite.

Si $a\leq2$, la minoration par $2$ montre que $u_n\geq a$ à chaque rang. Le raisonnement inclut $a=2$. La boucle continue indéfiniment.

**Dans le modèle de calcul exact, `rang(a)` renvoie un résultat exactement pour $a\in]2\,;\,+\infty[$.**

Pour observer l’effet des arrondis de Python, on peut partir de `u = 6` et répéter $122$ fois le calcul `u = sqrt(3*u - 2)`. Avec les flottants usuels, `u` décroît jusqu’à `2.0000000000000004` au rang $121$. Le calcul suivant redonne la même valeur, qui se répète donc indéfiniment. Avec ces arrondis, la boucle s’arrête exactement pour `a > 2.0000000000000004`.

> [!PIEGE]
> La condition `u >= a` maintient la boucle à l’égalité. Ainsi `rang(6)` effectue une itération et `rang(a)` renvoie immédiatement $0$ si $a>6$.

## Exercice 3 — Partie B

Un changement de suite transforme la récurrence de $(v_n)$ en une relation géométrique. **Rappel de cours** — Si $w_{n+1}=qw_n$ pour tout $n\geq0$, alors $w_n=w_0q^n$.

### Q1

> [!INDICATION]
> Appliquer la relation de récurrence au premier rang.

#### Solution

Au rang $n=0$, la relation est $v_1=3-2/v_0$. En remplaçant $v_0$ par $6$, on obtient

$$
\begin{aligned}
v_1&=3-\frac{2}{6}\\
&=3-\frac13\\
&=\boxed{\frac83}.
\end{aligned}
$$

### Q2a

> [!INDICATION]
> Dans la définition de $w_{n+1}$, exprimer séparément le numérateur et le dénominateur en fonction de $v_n$.

#### Solution

La suite est bien définie, donc $v_n$ est non nul. L’énoncé admet également que $v_n\neq2$ pour tout $n$. En remplaçant $v_{n+1}$ par $3-\frac2{v_n}$, on obtient

$$
v_{n+1}-1=\frac{2(v_n-1)}{v_n}.
$$

$$
v_{n+1}-2=\frac{v_n-2}{v_n}.
$$

Le quotient des deux expressions se simplifie par le facteur commun $1/v_n$.

$$
\begin{aligned}
w_{n+1}&=2\frac{v_n-1}{v_n-2}\\
&=2w_n.
\end{aligned}
$$

Enfin, $w_0=\frac{6-1}{6-2}$, soit $\frac54$. **La suite est géométrique de raison $2$ et de premier terme $\frac54$.**

### Q2b

> [!INDICATION]
> Écrire le terme général de la suite géométrique, puis utiliser l’identité admise pour isoler $v_n$.

#### Solution

Le terme général de $(w_n)$ vaut

$$
\begin{aligned}
w_n&=\frac54\,2^n\\
&=1{,}25\times2^n.
\end{aligned}
$$

L’identité de l’énoncé donne

$$
\frac{1}{v_n-2}=1{,}25\times2^n-1.
$$

Le membre de droite est au moins égal à $0{,}25$ pour $n\geq0$. En prenant les inverses, puis en ajoutant $2$, on trouve

$$
\boxed{v_n=2+\frac{1}{1{,}25\times2^n-1}}.
$$

### Q2c

> [!INDICATION]
> Déterminer d’abord la limite du dénominateur dans l’expression explicite de $v_n$.

#### Solution

La puissance $2^n$ tend vers $+\infty$, car la base est strictement supérieure à $1$. Le dénominateur $1{,}25\times2^n-1$ tend donc vers $+\infty$.

Par passage à l’inverse, le terme ajouté à $2$ tend vers $0$. **Il vient**

$$
\boxed{\lim_{n\to+\infty}v_n=2}.
$$

L’expression explicite montre aussi que tous les termes sont strictement supérieurs à $2$, puisque le dénominateur est positif.

### Q3

> [!INDICATION]
> Ramener l’inégalité à une comparaison entre une fraction positive et $0{,}01$. Vérifier le signe du dénominateur avant de multiplier.

> [!INDICATION]
> Une fois $2^n$ isolé, encadrer le seuil par deux puissances consécutives.

#### Solution

On remplace $v_n$ par sa forme explicite et on retranche $2$ des deux membres. L’inéquation équivaut à

$$
\frac{1}{1{,}25\times 2^n-1}<0{,}01.
$$

Le dénominateur est positif. En multipliant par ce dénominateur puis en divisant par $0{,}01$, on obtient une inéquation équivalente.

$$
1{,}25\times2^n-1>100.
$$

On ajoute $1$ puis on divise par $1{,}25$, ce qui donne

$$
2^n>80{,}8.
$$

Or $2^6=64$ et $2^7=128$. Par croissance des puissances, **les rangs qui conviennent sont exactement les entiers $n\geq7$. Le plus petit est $7$.**

## Exercice 3 — Partie C

On combine les rangs de franchissement des deux suites. Les bornes de l’intervalle sont strictes.

### Q1

> [!INDICATION]
> Comparer d’abord les bornes inférieures déjà établies à celle de l’intervalle demandé.

> [!INDICATION]
> Pour la suite définie par la racine carrée, appliquer la fonction `rang` au bon seuil et examiner les deux rangs qui encadrent le franchissement.

#### Solution

On a $u_n\geq2$ par la partie A et $v_n>2$ par la partie B. La condition d’être strictement supérieur à $1{,}99$ est donc satisfaite à tous les rangs. Pour $(v_n)$, la Q3 de la partie B établit que la condition $v_n<2{,}01$ est satisfaite exactement à partir du rang $7$.

L’appel `rang(2.01)` renvoie $17$. On peut vérifier le franchissement en itérant $u_{n+1}=\sqrt{3u_n-2}$ à partir de $u_0=6$.

$$
\begin{array}{c|ccc}
n & 15 & 16 & 17 \\ \hline
u_n\ \text{arrondi à }10^{-5} & 2{,}01553 & 2{,}01161 & 2{,}00869
\end{array}
$$

Le terme $u_{16}$ dépasse $2{,}01$ et $u_{17}$ est strictement inférieur à cette borne. Grâce à la décroissance, les termes de $(u_n)$ appartiennent à l’intervalle demandé exactement à partir du rang $17$.

À partir de ce rang, la condition est aussi vraie pour $(v_n)$. Le rang $16$ échoue à cause de $u_{16}$. **Le plus petit entier recherché est $N=17$.**

## Exercice 4

Chaque affirmation demande une justification. Les quatre questions mobilisent successivement un dénombrement par positions, les probabilités totales, une loi binomiale et une espérance.

### Q1

> [!INDICATION]
> Compter les choix chiffre par chiffre en tenant compte de la règle propre à la première position.

#### Solution

Le premier chiffre est choisi parmi les neuf chiffres de $1$ à $9$. Une fois ce choix fixé, le deuxième peut être choisi parmi les neuf chiffres restants, dont zéro. Il reste ensuite huit choix pour le troisième et sept pour le dernier.

Chaque liste de quatre choix détermine un code unique, donc le principe multiplicatif donne

$$
9\times 9\times 8\times 7=4\,536.
$$

**L’affirmation 1 est fausse.**

> [!PIEGE]
> Le produit $10\times9\times8\times7$ autorise le zéro en première position. Cette position est justement soumise à une contrainte supplémentaire.

### Q2

> [!INDICATION]
> Décomposer l’événement « sans audioguide » selon le mode d’achat du billet.

> [!INDICATION]
> Calculer la probabilité conjointe « au guichet et sans audioguide », puis utiliser la définition de la probabilité conditionnelle.

#### Solution

On note $L$ l’achat en ligne et $A$ le choix de l’audioguide. Les deux modes d’achat forment une partition. On a $P(L)=0{,}7$, d’où $P(\overline L)=0{,}3$. Le complément conditionnel donne

$$
\begin{aligned}
P(\overline A\mid L)&=1-P(A\mid L)\\
&=0{,}2.
\end{aligned}
$$

On calcule la part des visiteurs qui ont acheté en ligne et viennent sans audioguide.

$$
\begin{aligned}
P(L\cap\overline A)&=P(L)P(\overline A\mid L)\\
&=0{,}7\times0{,}2\\
&=0{,}14.
\end{aligned}
$$

Par les probabilités totales, on obtient la part correspondante au guichet.

$$
\begin{aligned}
P(\overline L\cap\overline A)&=P(\overline A)-P(L\cap\overline A)\\
&=0{,}32-0{,}14\\
&=0{,}18.
\end{aligned}
$$

Pour se restreindre aux visiteurs du guichet, on divise par leur probabilité.

$$
\begin{aligned}
P(\overline A\mid\overline L)&=\frac{P(\overline L\cap\overline A)}{P(\overline L)}\\
&=\frac{0{,}18}{0{,}3}\\
&=\frac35.
\end{aligned}
$$

La comparaison $\frac35<\frac23$ montre que **l’affirmation 2 est fausse**.

### Q3

> [!INDICATION]
> Identifier une épreuve de Bernoulli et sa probabilité de succès. Traduire « exactement la moitié » en une valeur du nombre de succès.

#### Solution

Pour chaque visiteur, le succès est de choisir l’audioguide. Sa probabilité est $P(A)=1-0{,}32$, soit $0{,}68$. Les douze choix sont indépendants et la probabilité de succès est la même à chaque fois. Le nombre $Y$ de succès suit donc la loi binomiale $\mathcal B(12\,;\,0{,}68)$.

Exactement la moitié des visiteurs correspond à six succès. Il y a $\binom{12}{6}$ façons de choisir leurs positions et chaque répartition a une probabilité de $0{,}68^6\times0{,}32^6$. Comme $\binom{12}{6}=924$, la probabilité $p_6$ de six succès vaut

$$
\begin{aligned}
p_6&=\binom{12}{6}0{,}68^6\times0{,}32^6\\
&=924\,(0{,}68\times 0{,}32)^6\\
&=924\times0{,}2176^6.
\end{aligned}
$$

**L’affirmation 3 est vraie.**

### Q4

> [!INDICATION]
> Mettre toutes les durées dans la même unité et prendre leur moyenne pondérée par les probabilités.

#### Solution

La deuxième durée est de $60+20$, soit $80$ minutes. La troisième est de $60+40$, soit $100$ minutes. Dans la formule de l’espérance, on multiplie chaque durée par sa probabilité, puis on additionne.

$$
\begin{aligned}
\mathbb E(X)&=50\times 0{,}1+80\times 0{,}6+100\times 0{,}3\\
&=83\ \mathrm{min}.
\end{aligned}
$$

Cela correspond à 1 h 23 min. **L’affirmation 4 est fausse.**

## Bilan

- **Analyse.** Pour un seuil, utiliser les variations avant de lancer la recherche numérique. Pour une valeur moyenne, calculer une intégrale puis la rapporter à la durée de l’intervalle.
- **Géométrie dans l’espace.** Distinguer les points, les vecteurs directeurs et le vecteur normal. Une fois la base choisie, la hauteur se lit comme la distance du sommet à son plan.
- **Suites.** Dans une récurrence où figure $f(u_n)$, utiliser le sens de variation de $f$ pour transporter les inégalités. Pour un premier rang, vérifier le franchissement et le comportement aux rangs suivants.
- **Probabilités.** Préciser le sens du conditionnement, les hypothèses de la loi binomiale et l’unité utilisée dans l’espérance.

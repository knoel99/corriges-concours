# Bac général Terminale — Mathématiques (spécialité) — Asie sujet 2, jour 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8d6b7f3bd3a378539a922e130c419f50b2dcef6a#diff-0eef5e6fff6dbd74d514aaff0904e415fcf9f545176a3cf429107c09a3eb5946) |

## Présentation du sujet

L’épreuve dure quatre heures. Il faut choisir trois exercices sur les quatre. Ils sont chacun notés sur 7 points, puis le total est ramené sur 20. La calculatrice en mode examen actif ou sans mémoire est autorisée.

- L’exercice 1 conduit des coordonnées de quatre sommets au volume d’une pyramide. Le produit scalaire sert à reconnaître le rectangle, puis à établir la direction de la hauteur.
- L’exercice 2 commence par la lecture de deux courbes. Avec l’expression de la fonction logarithme, on démontre ensuite les résultats sur les variations, la résolution d’une équation et la convexité.
- L’exercice 3 comporte deux parties indépendantes. Le trajet de Julien fait travailler le conditionnement. Le surbooking conduit à une loi binomiale et à un calcul de recette moyenne.
- L’exercice 4 part des premiers termes d’une suite. Une récurrence justifie sa convergence, puis une boucle Python calcule ses termes.

Pour choisir vos exercices, essayez les premières questions de chacun au brouillon. Les calculs de vecteurs, l’arbre pondéré et les premiers termes de la suite sont des points d’entrée directs. Gardez du temps pour rédiger les justifications de l’orthogonalité, de l’unicité de la solution et de la convergence, puis contrôler les arrondis demandés.

## Exercice 1

Dans un repère orthonormé, le produit scalaire se calcule par la somme des produits de coordonnées correspondantes. Le carré de la norme d’un vecteur est la somme des carrés de ses coordonnées. Un vecteur est normal à un plan lorsqu’il est non nul et orthogonal à deux vecteurs non colinéaires de ce plan.

### Q1

> [!INDICATION]
> Pour (a), calculez chaque déplacement en partant de l’origine du vecteur. Comparez ensuite les déplacements le long des deux côtés opposés $[AB]$ et $[DC]$.

> [!INDICATION]
> Pour (b) et (c), utilisez les deux côtés issus de $A$. Un produit scalaire permet de vérifier l’angle et les normes donnent les longueurs.

#### Solution

**a.** Pour $\overrightarrow{AB}$, on retranche les coordonnées du point de départ $A$ à celles du point d’arrivée $B$. Son abscisse vaut ainsi $2-(-3)$. On procède de même pour les deux autres vecteurs.

$$\boxed{\overrightarrow{AB}=(5\,;\,1\,;\,0)}$$

$$\boxed{\overrightarrow{DC}=(5\,;\,1\,;\,0)}$$

$$\boxed{\overrightarrow{AD}=(-1\,;\,5\,;\,-4)}$$

**b.** Les deux vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AD}$ sont non nuls, et

$$\overrightarrow{AB}\cdot\overrightarrow{AD}=5\times(-1)+1\times 5+0\times(-4)$$

Ce produit scalaire est nul. Les deux côtés adjacents sont donc perpendiculaires. L’égalité de $\overrightarrow{AB}$ et de $\overrightarrow{DC}$ montre que $ABCD$ est un parallélogramme. Un parallélogramme qui possède un angle droit est un rectangle. **$ABCD$ est donc un rectangle.**

**c.** Les longueurs $AB$ et $AD$ sont les normes calculées dans le repère orthonormé.

$$AB=\sqrt{5^2+1^2}$$

$$AD=\sqrt{(-1)^2+5^2+(-4)^2}$$

L’aire est le produit de ces longueurs.

$$\mathcal A(ABCD)=\sqrt{26}\,\sqrt{42}$$

$$\boxed{\mathcal A(ABCD)=2\sqrt{273}\ \text{unités d’aire}}$$

> [!PIEGE]
> Vérifiez le sens de chaque vecteur. Les deux côtés opposés sont parcourus dans le même sens quand on compare $\overrightarrow{AB}$ à $\overrightarrow{DC}$.

### Q2

> [!INDICATION]
> Pour montrer que les trois points déterminent un plan, servez-vous des deux vecteurs issus de $A$. Vérifiez ensuite leurs produits scalaires avec le vecteur proposé.

> [!INDICATION]
> Pour trouver l’équation du plan, lisez les coefficients de $x$, $y$ et $z$ sur le vecteur normal. Utilisez un point du plan pour calculer le terme restant.

#### Solution

**a.** D’après Q1, $\overrightarrow{AB}$ et $\overrightarrow{AD}$ sont non nuls et orthogonaux. Deux vecteurs non nuls qui sont orthogonaux sont non colinéaires. Les points $A$, $B$ et $D$ sont donc non alignés et **déterminent un plan unique**.

**b.** Dans le repère orthonormé, on obtient

$$\vec n\cdot\overrightarrow{AB}=(-2)\times 5+10\times 1+13\times 0$$

$$\vec n\cdot\overrightarrow{AD}=(-2)\times(-1)+10\times 5+13\times(-4)$$

Le premier produit vaut $-10+10$ et le second vaut $2+50-52$. Ils sont donc nuls. Comme $\vec n$ est non nul, **$\vec n$ est normal au plan $(ABD)$**.

**c.** Les coefficients des inconnues sont les coordonnées de $\vec n$. Une équation du plan est donc de la forme $-2x+10y+13z=d$. Puisque $A(-3\,;\,1\,;\,3)$ appartient au plan,

$$d=(-2)\times(-3)+10\times 1+13\times 3$$

En calculant $d$, on obtient

$$\boxed{-2x+10y+13z=55}$$

### Q3

> [!INDICATION]
> Une droite orthogonale à un plan peut prendre pour direction celle d’un vecteur normal du plan. Quel point de la droite est donné ?

> [!INDICATION]
> Écrivez les coordonnées d’un point de $\Delta$ en fonction du paramètre. Imposez ensuite que ce point appartienne au plan et calculez sa distance à $K$.

#### Solution

**a.** On part de $K$ et on suit la direction de $\vec n$. Un point $M$ de $\Delta$ vérifie ainsi $\overrightarrow{KM}=t\vec n$. Le paramètre parcourt les réels.

Les coordonnées de $K$ donnent les termes constants de la représentation paramétrique.

$$
\boxed{\begin{cases}
x=-3-2t\\
y=14+10t\\
z=14+13t
\end{cases}}
$$

**b.** Le projeté orthogonal $I$ est le point de $\Delta$ situé dans le plan $(ABD)$. On remplace donc les trois coordonnées dans l’équation du plan.

$$-2(-3-2t)+10(14+10t)+13(14+13t)=55$$

$$328+273t=55$$

Comme $55-328$ vaut $-273$, on trouve $t=-1$. En reportant ce paramètre dans les trois coordonnées, on obtient **$I(-1\,;\,4\,;\,1)$**.

**c.** Les quatre sommets du rectangle sont coplanaires et appartiennent à $(ABD)$. La hauteur de la pyramide est donc la distance de $K$ à ce plan, soit $KI$. Les coordonnées de $\overrightarrow{KI}$ sont $(2\,;\,-10\,;\,-13)$.

$$KI=\sqrt{2^2+(-10)^2+(-13)^2}$$

$$\boxed{KI=\sqrt{273}\ \text{unités de longueur}}$$

> [!METHODE]
> Pour obtenir le projeté orthogonal d’un point sur un plan, écrivez la droite qui passe par ce point dans la direction d’un vecteur normal. La substitution dans l’équation du plan ramène la recherche du projeté à une équation à une inconnue.

### Q4

> [!INDICATION]
> Reprenez l’aire et la hauteur trouvées en Q1(c) et Q3(c), puis appliquez la formule de volume rappelée dans l’énoncé.

#### Solution

L’aire de la base et la hauteur contiennent chacune un facteur $\sqrt{273}$. On peut conserver ces valeurs exactes jusqu’au calcul du volume.

$$V=\frac{\mathcal A(ABCD)\,KI}{3}$$

$$V=\frac{2\sqrt{273}\,\sqrt{273}}{3}$$

$$\boxed{V=182\ \text{unités de volume}}$$

## Exercice 2 — Partie A

Le signe de $f'$ renseigne sur les variations de $f$. La croissance ou la décroissance de $f'$ renseigne sur la convexité de $f$. La résolution graphique d’une équation $f(x)=k$ se fait en repérant les intersections avec la droite horizontale d’ordonnée $k$.

### Q1

> [!INDICATION]
> Sur un même intervalle, comparez les variations de l’une des courbes et le signe des ordonnées de l’autre.

> [!INDICATION]
> Examinez les deux courbes près de l’abscisse $5$. Quelle pente la courbe qui descend peut-elle avoir à cet endroit ?

#### Solution

Sur le graphique, $\mathcal C_1$ est la courbe croissante en trait plein. Les ordonnées de $\mathcal C_2$, la courbe en pointillés, sont positives, en accord avec la croissance de $\mathcal C_1$.

La courbe $\mathcal C_2$ est décroissante au voisinage de l’abscisse 5. Si elle représentait $f$, on aurait $f'(5)\le 0$. Or la courbe $\mathcal C_1$ a une ordonnée positive en 5.

**La courbe $\mathcal C_1$ représente donc $f$. La courbe $\mathcal C_2$ représente $f'$.**

### Q2

> [!INDICATION]
> Repérez les points de la courbe de $f$ qui ont pour ordonnée $3$. La valeur recherchée se lit sur l’axe des abscisses.

#### Solution

On trace la droite horizontale d’équation $y=3$. Elle rencontre la courbe $\mathcal C_1$ une seule fois sur la figure, un peu au-delà de l’abscisse $5{,}5$. **On lit une solution d’environ $5{,}6$.** La stricte croissance démontrée dans la partie B établit l’unicité sur tout le domaine.

### Q3

> [!INDICATION]
> Suivez les ordonnées de la courbe de $f'$ de gauche à droite. Reliez leur évolution au critère de convexité.

#### Solution

La courbe $\mathcal C_2$ descend à mesure que $x$ augmente. On lit ainsi que $f'$ décroît. Une fonction dérivable dont la dérivée est décroissante est concave. **Le graphique indique donc que $f$ est concave sur $]3\,;\,+\infty[$.** La preuve sur l’intervalle entier est donnée en partie B.

## Exercice 2 — Partie B

Le logarithme népérien est défini sur $]0\,;\,+\infty[$. Il tend vers $-\infty$ lorsque son argument s’approche de zéro par valeurs positives et vers $+\infty$ lorsque son argument tend vers $+\infty$.

Si $u$ est dérivable et strictement positive, la dérivée de $\ln(u)$ est $u'/u$.

### Q1

> [!INDICATION]
> Factorisez le trinôme et déterminez le signe de chacun de ses facteurs pour $x>3$.

#### Solution

Le trinôme se factorise sous la forme

$$x^2-x-6=(x-3)(x+2)$$

Pour tout $x\in ]3\,;\,+\infty[$, on a $x-3>0$. On a aussi $x+2>0$. L’argument du logarithme est donc strictement positif et **$f$ est bien définie sur $I=]3\,;\,+\infty[$**.

### Q2

> [!INDICATION]
> À chaque borne, calculez d’abord la limite de l’argument du logarithme. Utilisez la factorisation pour préciser de quel côté il s’approche de zéro.

#### Solution

Lorsque $x$ tend vers 3 par valeurs supérieures, le facteur $x-3$ tend vers zéro en restant positif. Le facteur $x+2$ tend vers 5. Le produit tend donc vers zéro par valeurs positives et

$$\boxed{\lim_{x\to 3^+}f(x)=-\infty}$$

Quand $x$ tend vers $+\infty$, chacun des deux facteurs tend vers $+\infty$, donc leur produit également. Par composition avec le logarithme,

$$\boxed{\lim_{x\to +\infty}f(x)=+\infty}$$

La limite en $3$ est infinie, ce qui donne **l’asymptote verticale d’équation $x=3$**.

### Q3

> [!INDICATION]
> Appliquez la formule de la dérivée de $\ln(u)$. Pour le signe du quotient obtenu, réutilisez la positivité montrée à la première question.

#### Solution

**a.** Posons $u(x)=x^2-x-6$. Le trinôme est dérivable et strictement positif sur $I$. Pour calculer la dérivée de $\ln u$, on divise $u'$ par $u$.

$$u'(x)=2x-1$$

$$\boxed{f'(x)=\frac{2x-1}{x^2-x-6}}$$

**b.** Pour $x>3$, le numérateur $2x-1$ est strictement positif. Le dénominateur est lui aussi strictement positif d’après Q1. Le signe positif de $f'$ donne **la stricte croissance de $f$** sur $I$. On reporte les deux limites au bord du tableau.

$$
\begin{array}{c|cccc}
x & 3 & & & +\infty \\
\hline
f'(x) & \Vert & & + & \\
\hline
f(x) & \Vert & -\infty & \nearrow & +\infty
\end{array}
$$

### Q4

> [!INDICATION]
> Comparez les images de $5$ et $6$ à $3$. Pour établir l’existence et l’unicité, utilisez la continuité et le sens de variation.

> [!INDICATION]
> À la calculatrice, cherchez deux centièmes consécutifs dont les images encadrent $3$. La stricte croissance permet d’en déduire un encadrement de l’antécédent.

#### Solution

**a.** La fonction $f$ est continue sur $[5\,;\,6]$ car elle est dérivable sur $I$. Aux bornes, on obtient $f(5)=\ln 14$, soit environ 2,6391, et $f(6)=\ln 24$, soit environ 3,1781.

$$f(5)<3$$

$$3<f(6)$$

Le théorème des valeurs intermédiaires assure que $f$ prend la valeur 3 à l’intérieur de $[5\,;\,6]$. Comme $f$ est strictement croissante, elle prend cette valeur une seule fois sur $I$.

**Il existe donc une unique solution $\alpha$ sur $I$, située dans $]5\,;\,6[$.**

**b.** Avec la calculatrice, on trouve

$$f(5{,}63)\approx 2{,}99907$$

$$f(5{,}64)\approx 3{,}00418$$

La première image est inférieure à $3$ et la seconde supérieure à $3$. Comme $f(\alpha)=3$ et que $f$ est strictement croissante, on en déduit

$$\boxed{\alpha\in ]5{,}63\,;\,5{,}64[}$$

La différence entre les deux bornes est $0{,}01$, l’amplitude demandée.

> [!PIEGE]
> Gardez suffisamment de décimales pour comparer les images à $3$. Un arrondi au centième de $f(5{,}63)$ efface l’écart qui permet de placer la borne.

### Q5

> [!INDICATION]
> Dérivez le quotient obtenu en Q3 puis développez le numérateur. Pour le signe, regroupez les termes de degré 2 et 1 en un produit.

#### Solution

**a.** Dans le quotient de Q3(a), le numérateur a pour dérivée $2$ et le dénominateur a pour dérivée $2x-1$. La règle de dérivation d’un quotient donne

$$f''(x)=\frac{2(x^2-x-6)-(2x-1)^2}{(x^2-x-6)^2}$$

En développant, on trouve

$$\boxed{f''(x)=\frac{-2x^2+2x-13}{(x^2-x-6)^2}}$$

**b.** Le dénominateur est strictement positif sur $I$. Au numérateur, la forme factorisée des termes en $x$ donne

$$-2x^2+2x-13=-2x(x-1)-13$$

Comme $x>3$, le produit $x(x-1)$ est positif et l’expression est strictement négative. Ainsi $f''$ est strictement négative sur $I$, ce qui rend $f'$ strictement décroissante. **La fonction est donc concave sur $I$.**

## Exercice 3 — Partie 1

Dans un arbre pondéré, la somme des poids des branches issues d’un même nœud vaut $1$. Un chemin complet correspond à une intersection d’événements. On calcule sa probabilité en multipliant les poids successifs du chemin.

### Q1

> [!INDICATION]
> Relisez ce que garantit le bus de 8 h. La notation $P_B(V)$ place Julien dans le cas où il a pris ce bus.

#### Solution

Sachant que Julien a pris son bus, son arrivée à l’heure pour le vol est certaine. Ainsi

$$\boxed{P_B(V)=1}$$

### Q2

> [!INDICATION]
> Placez au premier niveau la prise du bus et son événement contraire. À partir de chacune de ces branches, envisagez les deux possibilités concernant l’heure d’arrivée.

#### Solution

La probabilité de manquer le bus vaut $0{,}8$, de sorte que celle de le prendre vaut $0{,}2$. Après un bus manqué, l’arrivée à l’heure a une probabilité de $0{,}5$, et l’arrivée en retard également. Après un bus pris, l’arrivée à l’heure est certaine. On obtient l’arbre suivant.

```text
Départ
├── 0,2 ── B
│   ├── 1   ── V
│   └── 0   ── non V
└── 0,8 ── non B
    ├── 0,5 ── V
    └── 0,5 ── non V
```

### Q3

> [!INDICATION]
> Suivez les chemins qui aboutissent à $V$. Multipliez les poids le long de chaque chemin, puis additionnez les probabilités obtenues.

#### Solution

Il y a deux scénarios disjoints dans lesquels Julien arrive à l’heure. Il peut avoir pris le bus, ou avoir manqué le bus et être arrivé à l’heure en voiture. La formule des probabilités totales appliquée à la partition formée par $B$ et $\overline B$ donne

$$P(V)=P(B)P_B(V)+P(\overline B)P_{\overline B}(V)$$

$$P(V)=0{,}2\times 1+0{,}8\times 0{,}5$$

$$\boxed{P(V)=0{,}6}$$

### Q4

> [!INDICATION]
> Dans « si Julien est à l’heure », repérez l’événement qui est supposé réalisé. C’est sa probabilité qui figure au dénominateur.

> [!INDICATION]
> Utilisez la branche du bus pour calculer la probabilité d’avoir pris le bus et d’être à l’heure.

#### Solution

On connaît désormais l’arrivée à l’heure. On cherche donc la probabilité de $B$ sachant $V$. La formule du conditionnement donne

$$P_V(B)=\frac{P(B\cap V)}{P(V)}$$

La prise du bus garantit l’arrivée à l’heure. L’intersection $B\cap V$ a donc la même probabilité que $B$, soit $0{,}2$. La probabilité de $V$ vaut $0{,}6$. On calcule

$$P_V(B)=\frac{0{,}2}{0{,}6}$$

$$\boxed{P_V(B)=\frac13}$$

Parmi les arrivées à l’heure, environ une sur trois se fait en bus selon le modèle.

## Exercice 3 — Partie 2

Lorsqu’on répète $n$ épreuves de Bernoulli indépendantes de même probabilité de succès $p$, le nombre de succès suit la loi binomiale $\mathcal B(n\,;\,p)$. Son espérance vaut $np$. Pour une variable discrète, on peut aussi calculer l’espérance en pondérant chaque valeur par sa probabilité.

### Q1

> [!INDICATION]
> Identifiez ce que $X$ compte comme succès. Comptez ensuite les essais à partir du nombre de billets et relevez l’hypothèse qui relie les comportements des passagers.

#### Solution

Pour chaque billet vendu, on observe si son titulaire se présente à l’embarquement. Cet essai a deux issues et le succès est la présence. Sa probabilité est le complément de la probabilité d’absence.

$$p=1-0{,}05$$

Il y a 206 essais de même probabilité de succès $0{,}95$. Par hypothèse, ils sont indépendants et $X$ compte le nombre de succès. On a donc

$$\boxed{X\sim\mathcal B(206\,;\,0{,}95)}$$

### Q2

> [!INDICATION]
> Calculez le nombre moyen de présences à l’aide de l’espérance de la loi binomiale.

#### Solution

Pour une loi binomiale, l’espérance est le produit du nombre d’essais par la probabilité de succès.

$$E(X)=206\times0{,}95$$

$$\boxed{E(X)=195{,}7\ \text{passagers}}$$

On attend ainsi environ 196 passagers par vol. L’espérance peut être décimale, même si le nombre de passagers est entier sur chaque vol.

### Q3

> [!INDICATION]
> Pour exactement 201 présences, comptez les places possibles des succès parmi les 206 essais. Comptez aussi les absences pour choisir l’exposant de leur probabilité.

#### Solution

Choisir quels 201 titulaires se présentent donne $\binom{206}{201}$ possibilités. Pour chaque choix, les 201 présences et les 5 absences sont indépendantes, d’où

$$P(X=201)=\binom{206}{201}(0{,}95)^{201}(0{,}05)^5$$

On obtient $0{,}03063459$ environ. À $10^{-3}$ près,

$$\boxed{P(X=201)\approx 0{,}031}$$

### Q4

> [!INDICATION]
> Utilisez la fonction de probabilité cumulée de la loi binomiale à la calculatrice. Pour l’interprétation, comparez les nombres de passagers présents et de places disponibles.

#### Solution

L’événement $X\le 200$ comprend les valeurs entières de 0 à 200 inclus. On additionne les probabilités de ces cas.

$$\sum_{k=0}^{200}\binom{206}{k}(0{,}95)^k(0{,}05)^{206-k}$$

Avec la fonction de probabilité cumulée de la calculatrice, on trouve environ $0{,}9477519$. À $10^{-3}$ près,

$$\boxed{P(X\le 200)\approx 0{,}948}$$

Lorsque 200 passagers au plus se présentent, une place est disponible pour chacun. **Dans ce modèle, tous les passagers présents peuvent embarquer avec une probabilité d’environ $94{,}8\,\%$.**

> [!PIEGE]
> Le cas de 200 passagers remplit exactement l’avion et fait partie de l’événement. Vérifiez que la borne de la somme cumulée est inclusive.

### Q5

> [!INDICATION]
> La somme des probabilités vaut $1$. Pour la recette, calculez le montant de départ et identifiez les deux sommes à déduire pour chaque refus d’embarquement.

> [!INDICATION]
> Faites correspondre chaque valeur de $Y$ à une valeur de $C$. Pour l’espérance, vous pouvez partir de $E(Y)$ et utiliser la linéarité.

> [!INDICATION]
> Calculez la recette de 200 billets en tenant compte de la capacité de l’avion. Comparez-la à la recette moyenne obtenue en (c).

#### Solution

**a.** Les cas $Y=0$ à $Y=5$ totalisent $0{,}99997$ d’après les valeurs du tableau. Le cas $Y=6$ complète la loi, donc, à la précision du tableau,

$$\boxed{P(Y=6)=0{,}00003}$$

**b.** La compagnie encaisse d’abord le prix des 206 billets, soit

$$206\times250=51\,500$$

Pour chaque passager lésé, elle rend le prix du billet et verse la pénalité.

$$250+600=850$$

Comme il y a $Y$ passagers lésés, la recette au sens du modèle est

$$\boxed{C=51\,500-850Y}$$

**c.** Quand $Y$ augmente d’une unité, la recette diminue de $850$ euros. Les sept valeurs de $C$ sont distinctes et chacune a la probabilité de la valeur de $Y$ dont elle provient.

$$
\begin{array}{r|c}
\text{Valeur de }C\text{ (euros)} & \text{Probabilité} \\
\hline
51\,500 & 0{,}94775 \\
50\,650 & 0{,}03063 \\
49\,800 & 0{,}01441 \\
48\,950 & 0{,}00539 \\
48\,100 & 0{,}00151 \\
47\,250 & 0{,}00028 \\
46\,400 & 0{,}00003
\end{array}
$$

On calcule $E(Y)$ en pondérant chaque nombre de passagers lésés par sa probabilité. Les premiers produits sont $0\times0{,}94775$, $1\times0{,}03063$ et $2\times0{,}01441$. En additionnant les sept produits,

$$E(Y)=0{,}08324$$

Par linéarité de l’espérance,

$$E(C)=51\,500-850E(Y)$$

$$E(C)=51\,429{,}246\ \text{euros}$$

**Le chiffre d’affaires moyen arrondi à l’euro vaut $51\,429$ euros.**

**d.** Avec 200 billets vendus, il y a une place pour chaque titulaire qui se présente. Aucun remboursement lié au surbooking ni aucune pénalité ne s’applique. La recette est alors

$$200\times 250=50\,000$$

Dans le modèle, **vendre 206 billets augmente le chiffre d’affaires moyen d’environ $1\,429$ euros par vol**. Sur un vol donné, la recette dépend du nombre de refus. Par exemple, elle vaut $49\,800$ euros pour deux refus.

## Exercice 4

Pour une suite définie par $p_{n+1}=g(p_n)$, le calcul des premiers termes consiste à réutiliser le résultat précédent à chaque étape. Une suite croissante et majorée converge. Une fois la convergence établie, la continuité de $g$ permet de passer à la limite dans la relation.

### Q1

> [!INDICATION]
> Partez de $p_0$ et appliquez la relation donnée deux fois. Gardez les valeurs exactes pour interpréter les deux premières probabilités.

> [!INDICATION]
> Pour (b), traduisez le contraire de « au moins 11 générations ». Cherchez ensuite le terme de la suite qui donne cette probabilité.

> [!INDICATION]
> Pour (c), observez le sens de variation des termes affichés et l’évolution des écarts entre deux termes successifs.

#### Solution

**a.** La première application de la récurrence utilise $p_0=0{,}3$.

$$p_1=0{,}3+0{,}7\times(0{,}3)^2$$

$$\boxed{p_1=0{,}363}$$

La suivante utilise la valeur que l’on vient de calculer.

$$p_2=0{,}3+0{,}7\times(0{,}363)^2$$

$$\boxed{p_2=0{,}3922383}$$

La bactérie de départ a **$36{,}3\,\%$** de chances d’avoir au plus une génération de descendants et **$39{,}22383\,\%$** d’en avoir au plus deux. Dans les deux cas, on inclut la possibilité qu’elle meure sans descendance.

**b.** Si le nombre de générations de descendants est au moins 11, il dépasse 10. On calcule donc le complément de la probabilité d’obtenir au plus 10 générations, qui vaut $p_{10}$.

$$P(\text{au moins 11 générations})=1-p_{10}$$

La récurrence, itérée jusqu’au rang $10$, donne $p_{10}\approx 0{,}42802018$, comme l’indique la ligne $n=10$ du tableur. Le complément vaut environ $0{,}57197982$.

**La probabilité arrondie à $10^{-3}$ près est $0{,}572$.**

**c.** Les termes affichés augmentent, avec des écarts qui se resserrent. Par exemple, $p_{10}$ vaut environ 0,42802018 et $p_{17}$ vaut environ 0,42855602. **On conjecture que la suite est croissante et converge vers une valeur voisine de $0{,}429$.**

### Q2

> [!INDICATION]
> Vérifiez la propriété au rang $0$ avec les deux premiers termes. Pour l’hérédité, exprimez $p_{n+1}$ et $p_{n+2}$ comme images par la même fonction.

> [!INDICATION]
> Étudiez le sens de variation de cette fonction sur $[0\,;\,0{,}5]$. Calculez son image de la borne supérieure pour contrôler $p_{n+2}$.

#### Solution

**a.** À chaque rang, la propriété demande $p_n\ge 0$, $p_n\le p_{n+1}$ et $p_{n+1}\le 0{,}5$.

**Initialisation.** Au rang zéro, les valeurs $p_0=0{,}3$ et $p_1=0{,}363$ vérifient les trois inégalités.

**Hérédité.** Supposons la propriété vraie à un rang $n$. Posons $g(x)=0{,}3+0{,}7x^2$. Sur l’intervalle $[0\,;\,0{,}5]$, la fonction carré est croissante. La multiplication par $0{,}7$ et l’addition de $0{,}3$ conservent ce sens de variation.

Les termes $p_n$ et $p_{n+1}$ appartiennent à cet intervalle. En appliquant $g$ à leur comparaison, on obtient

$$g(p_n)\le g(p_{n+1})$$

$$p_{n+1}\le p_{n+2}$$

En appliquant $g$ à $p_{n+1}\le 0{,}5$, on obtient

$$p_{n+2}\le g(0{,}5)$$

Or $g(0{,}5)$ vaut $0{,}475$, inférieur à $0{,}5$. Comme $p_{n+1}$ est déjà positif ou nul par hypothèse, la propriété est vraie au rang $n+1$.

**Conclusion.** Par récurrence, **les trois inégalités sont vraies pour tout entier naturel $n$**.

**b.** La comparaison de deux termes successifs établit que la suite est croissante. Le majorant $0{,}5$ vaut pour tous les termes. D’après le théorème des suites croissantes majorées, **$(p_n)$ converge**.

### Q3

> [!INDICATION]
> Puisque la convergence est établie, passez à la limite de chaque côté de la récurrence. Quels sont les deux résultats dont vous avez besoin sur la suite décalée et sur la fonction $g$ ?

> [!INDICATION]
> Multipliez l’équation obtenue par $10$ et factorisez le trinôme. Reportez-vous au majorant de la suite pour sélectionner la racine compatible.

#### Solution

**a.** La suite décalée $(p_{n+1})$ tend vers la même limite $L$ que $(p_n)$. La fonction $g$ est un polynôme, donc elle est continue. Ainsi $g(p_n)$ tend vers $g(L)$. En passant à la limite,

$$L=0{,}3+0{,}7L^2$$

On regroupe les termes dans un même membre.

$$\boxed{0{,}7L^2-L+0{,}3=0}$$

**b.** Multiplier par $10$ donne une équation à coefficients entiers.

$$7L^2-10L+3=0$$

En décomposant le terme de degré 1 en $-7L-3L$, on factorise le trinôme.

$$7L^2-10L+3=(7L-3)(L-1)$$

L’équation produit donne les deux valeurs possibles $\frac37$ et $1$. Comme tous les termes sont dans $[0\,;\,0{,}5]$, leur limite appartient à cet intervalle. Parmi les deux racines, seule $\frac37$ y appartient.

$$\boxed{L=\frac37}$$

> [!METHODE]
> L’équation obtenue par passage à la limite fournit des valeurs possibles. Conservez les bornes établies sur la suite pour savoir laquelle peut être sa limite.

### Q4

> [!INDICATION]
> Comptez les termes déjà présents dans la liste avant d’entrer dans la boucle. Chaque tour ajoute un terme calculé à partir du précédent.

#### Solution

On initialise `p` avec $p_0$ et la liste `s` contient aussitôt le premier terme. Il reste donc $n-1$ termes à ajouter pour un entier $n\ge 1$. À chaque tour, la variable `p` prend la valeur du terme suivant puis cette valeur est ajoutée à la liste.

```python
def suite(n):
    p = 0.3
    s = [p]
    for i in range(n - 1):
        p = 0.3 + 0.7 * p**2
        s.append(p)
    return (s)
```

Pour $n=1$, la boucle n’a aucune itération et la liste contient $p_0$. Pour $n=3$, les deux passages ajoutent successivement $p_1$ et $p_2$. Le dernier terme de la liste est bien $p_{n-1}$.

## Bilan

- En géométrie de l’espace, un vecteur non nul est normal à un plan si ses produits scalaires avec deux vecteurs non colinéaires du plan sont nuls. Entraînez-vous ensuite à calculer l’intersection d’une droite paramétrée avec un plan.
- Pour une fonction composée avec un logarithme, étudiez d’abord le signe de l’argument et ses limites. Vérifiez ensuite que les signes de $f'$ et $f''$ rendent compte des variations et de la concavité observées.
- Dans un arbre, distinguez le poids d’une branche et la probabilité du chemin complet. Pour une loi discrète dont les valeurs sont transformées, retrouvez les valeurs d’arrivée et leurs probabilités avant de calculer une espérance.
- Pour une suite récurrente, vérifiez que la fonction de récurrence conserve l’ordre et permet de rester sous le majorant choisi. Réutilisez cet encadrement au moment de résoudre l’équation de la limite.

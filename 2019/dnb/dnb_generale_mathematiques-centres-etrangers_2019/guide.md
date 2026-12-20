# DNB Générale — Mathématiques — Centres étrangers 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d3ea983c48ce8d47edf51a055061a678ff59f165#diff-f306333f0595bd9fd6ca2d1d48870f527ba9d1f5da5214a8fe9e43d4c00e8578) |

## Présentation du sujet

Cette épreuve de 2 h, notée sur 100 points, comporte sept exercices indépendants. La calculatrice est autorisée et l’annexe 1 est à rendre avec le tableau de l’exercice 4 complété. Le QCM et la question 2 de l’exercice 6 dispensent de justification. Ailleurs, une trace de recherche peut rapporter des points même si le calcul reste inachevé.

Les exercices 1 et 2 mobilisent l’arithmétique, les pourcentages, la trigonométrie, la médiane et le calcul littéral. L’exercice 3 relie périmètres et déplacements dans Scratch. Les exercices 4 à 6 font travailler un tableau d’effectifs, les théorèmes de Thalès et de Pythagore, puis la lecture d’un graphique. Le dernier exercice combine volume, conversions et proportionnalité pour établir un budget.

Le QCM, les premiers calculs du programme et les lectures graphiques se traitent rapidement. Garder du temps pour les preuves géométriques et le calcul des dépenses de la piscine. Chercher d’abord seul, puis reprendre le raisonnement après chaque indication avant de lire la solution.

## Exercice 1 (15 points)

Chaque bonne réponse rapporte 3 points. Sur la copie, reporter le numéro et la réponse choisie. Les calculs qui suivent permettent de contrôler chaque choix.

### Q1

> [!INDICATION]
> Vérifier la primalité de chaque facteur. Tout facteur pair supérieur à 2 peut encore être décomposé.

#### Solution

Un nombre premier a exactement deux diviseurs positifs, 1 et lui-même. On décompose 28 et on poursuit avec 14.

$$28=2\times 14$$

$$14=2\times 7$$

Les facteurs 2 et 7 sont premiers.

$$\boxed{28=2^2\times 7}$$

**Réponse C.**

### Q2

> [!INDICATION]
> Chercher quelle fraction du prix de départ il reste à payer après la remise.

#### Solution

Une réduction de $t$ % revient à multiplier le prix initial par $1-\frac{t}{100}$. Ici, on paie 80 % du prix du pantalon. En euros, le nouveau prix $P$ vaut

$$P=58\times 0{,}80$$

$$\boxed{P=46{,}40}$$

**Réponse B · 46,40 €.**

### Q3

> [!INDICATION]
> Par rapport à l’angle de 15°, repérer le côté connu et le côté recherché. Choisir le rapport trigonométrique qui relie ces deux côtés.

#### Solution

Le triangle $ABC$ est rectangle en $A$. Par rapport à l’angle au point $B$, $AC$ est le côté opposé et $AB$ le côté adjacent. On utilise donc la tangente.

$$\tan(15^\circ)=\frac{AC}{AB}$$

$$AC=AB\times\tan(15^\circ)$$

$$AC=25\,\text{m}\times\tan(15^\circ)$$

$$\boxed{AC\approx 6{,}7\,\text{m}}$$

**Réponse B.**

> [!METHODE]
> Régler la calculatrice en degrés. Effectuer l’arrondi au dixième après le calcul du produit.

### Q4

> [!INDICATION]
> Ranger les six valeurs dans l’ordre croissant et repérer les deux positions centrales.

#### Solution

Dans l’ordre croissant, la série donne 2, 3, 5, 6, 8 et 12. Avec six valeurs, la médiane usuelle est la moyenne de celles de rangs 3 et 4. Elle se calcule donc par

$$\operatorname{Med}=\frac{5+6}{2}$$

$$\boxed{\operatorname{Med}=5{,}5}$$

**Réponse A.**

### Q5

> [!INDICATION]
> Prendre le sommet commun comme centre. Comparer les distances au centre de deux sommets homologues et regarder s’ils sont du même côté du centre.

#### Solution

L'énoncé ne fixe pas le centre de l'homothétie. On prend le sommet commun, centre attendu sur cette figure (un centre extérieur aux carrés donnerait aussi un rapport positif de 0,5). Avec ce centre, le sommet opposé de A et celui de B sont placés sur la même droite, de part et d’autre du centre. Le rapport est donc négatif. Sur la figure, le côté du carré B paraît valoir la moitié de celui du carré A. Pour le rapport $k$, on obtient

$$\boxed{k=-0{,}5}$$

**Réponse A avec le sommet commun pour centre.**

## Exercice 2 (14 points)

Les opérations du programme définissent une expression qui dépend du nombre de départ. Sa forme développée suit les instructions une par une. Sa forme factorisée permet de trouver les nombres de départ qui donnent zéro.

### Q1

> [!INDICATION]
> Calculer séparément le carré de 1 et le triple de 1, puis reprendre le dernier ajout.

#### Solution

Le carré de 1 vaut 1 et son triple vaut 3. On ajoute ces deux résultats, puis on ajoute 2.

$$\boxed{1+3+2=6}$$

### Q2

> [!INDICATION]
> Écrire le nombre de départ entre parenthèses au moment de l’élever au carré. Suivre séparément le signe du triple.

#### Solution

Le produit de deux facteurs négatifs est positif, donc le carré de $-5$ vaut 25. Son triple vaut $-15$. Le programme donne

$$25+(-15)+2=12$$

**Le résultat est 12.**

### Q3

> [!INDICATION]
> Traduire successivement les mots « carré », « triple » et « ajouter » en gardant $x$ comme nombre de départ.

#### Solution

Le carré est $x^2$ et le triple du nombre de départ est $3x$. Le programme additionne ces deux termes et la constante 2. Si $R(x)$ désigne le résultat, alors

$$\boxed{R(x)=x^2+3x+2}$$

### Q4

> [!INDICATION]
> Appliquer la double distributivité à l’expression proposée. Comparer son développement avec le résultat de la question 3.

#### Solution

On multiplie chacun des deux termes de la première parenthèse par chacun de ceux de la seconde. Après développement,

$$(x+2)(x+1)=x^2+x+2x+2$$

Les deux termes du premier degré se regroupent en $3x$. Le membre de droite devient l’expression obtenue à la question 3. L’égalité est valable pour tout nombre $x$.

$$\boxed{R(x)=(x+2)(x+1)}$$

### Q5

> [!INDICATION]
> Pour a, repérer la cellule du nombre de départ situé dans la même colonne que B2. Sa référence doit se décaler lors de la recopie.

> [!INDICATION]
> Pour b, repérer les zéros du tableau, puis chercher ce qui peut annuler le produit de la question 4.

#### Solution

**a.** La valeur d’entrée de la colonne B est en B1. La ligne 2 donne le résultat sous la forme factorisée, d’où la formule **`=(B1+2)*(B1+1)`**. La référence B1 est relative. En C2, la recopie donne `=(C1+2)*(C1+1)`.

**b.** La feuille affiche zéro en D2 et E2. Les nombres de départ correspondants, lus en D1 et E1, sont $-2$ et $-1$. Pour vérifier que la liste est complète, on applique la règle du produit nul. Un produit vaut zéro si et seulement si au moins un de ses facteurs vaut zéro.

Le premier facteur est nul lorsque

$$x+2=0$$

Cette équation donne $x=-2$. Le second facteur est nul lorsque

$$x+1=0$$

Cette équation donne $x=-1$. **Les seules valeurs cherchées sont $-2$ et $-1$.**

## Exercice 3 (16 points) — Partie I

Les dimensions figurent sur les dessins. Le périmètre est la somme des longueurs des côtés. Les trois côtés d’un triangle équilatéral sont égaux et les côtés opposés d’un rectangle ont la même longueur.

### Q1

> [!INDICATION]
> Remplacer $x$ dans la longueur inscrite sur le triangle. Utiliser ensuite le compas pour reporter cette longueur.

#### Solution

Pour $x=2$, la longueur d’un côté, exprimée en centimètres, se calcule par

$$4\times 2+1=9$$

1. À la règle, tracer un segment $[EF]$ de 9 cm.
2. Avec le compas ouvert à 9 cm, tracer un arc de centre $E$ et un arc de centre $F$.
3. Nommer $G$ l’un de leurs points d’intersection. Relier $G$ à $E$ et à $F$.

Par construction, $EG$ et $FG$ valent chacun 9 cm comme $EF$. **Le triangle $EFG$ a trois côtés de 9 cm.**

### Q2

> [!INDICATION]
> Pour a, additionner une longueur et une largeur, puis tenir compte des côtés opposés.

> [!INDICATION]
> Pour b, égaler l’expression obtenue à la valeur imposée. Isoler d’abord le terme en $x$.

#### Solution

**a.** Le périmètre du rectangle est le double de la somme de sa longueur et de sa largeur. Les longueurs se lisent sur la figure. Le périmètre $P_R$ est exprimé en centimètres.

$$P_R=2\big((4x+1{,}5)+2x\big)$$

$$P_R=2(6x+1{,}5)$$

$$\boxed{P_R=12x+3}$$

**b.** On cherche $x$ tel que le périmètre vaille 18 cm.

$$12x+3=18$$

On soustrait 3 aux deux membres.

$$12x=15$$

On divise les deux membres par 12.

$$x=\frac{15}{12}$$

$$\boxed{x=1{,}25}$$

### Q3

> [!INDICATION]
> Garder $x$ dans le calcul du périmètre du triangle. Réduire l’expression et la comparer à celle de la question précédente.

#### Solution

Chaque côté du triangle équilatéral mesure $4x+1$ centimètres. Son périmètre $P_T$, en centimètres, est donc donné par

$$P_T=3(4x+1)$$

$$P_T=12x+3$$

Pour le rectangle, la question 2 donne aussi $12x+3$. La même expression donne ainsi les deux périmètres. **Ils sont égaux pour toute valeur de $x$ admise par l’énoncé.**

## Exercice 3 — Partie II

Dans Scratch, le bloc « répéter » exécute tous les blocs placés à l’intérieur de la boucle. Le bloc « tourner » modifie la direction du lutin à partir de la direction qu’il suivait.

### Q1

> [!INDICATION]
> Dans chaque script, comparer les distances des blocs « avancer » avec les côtés des figures. Compter combien de côtés une seule répétition trace.

> [!INDICATION]
> Pour chaque virage, imaginer le prolongement du côté qui vient d’être tracé. Quel angle le lutin doit-il parcourir entre ce prolongement et le côté suivant ?

#### Solution

**Le script 1 trace le rectangle.** Dans une répétition, le lutin parcourt une longueur $4x+1{,}5$ puis une largeur $2x$. Deux répétitions tracent les quatre côtés.

$$\boxed{A=2}$$

Au sommet du rectangle, l’angle intérieur vaut 90°. Le virage entre la direction du côté parcouru et celle du côté suivant vaut également 90°. Le bloc de rotation déjà renseigné dans le script effectue le second quart de tour de chaque répétition.

$$\boxed{B=90}$$

**Le script 2 trace le triangle équilatéral.** Une répétition correspond à un seul côté de longueur $4x+1$. Il faut donc trois répétitions.

$$\boxed{C=3}$$

Les trois angles intérieurs d’un triangle équilatéral ont la même mesure, soit $60^\circ$ puisque leur somme vaut $180^\circ$. L’angle intérieur et le virage forment ensemble un angle plat. Le virage à saisir dans le bloc, en degrés, vaut donc $180-60$.

$$\boxed{D=120}$$

Les trois blocs « tourner » ont le même sens de rotation : les virages de 90° et de 120° sont donc tous deux positifs.

> [!METHODE]
> Pour vérifier une boucle qui doit ramener le lutin dans sa direction initiale après un tour complet du contour, additionner les rotations. Une somme de 360° convient aux deux figures.

## Exercice 4 (13 points)

Dans ce tableau à double entrée, chaque modèle compte une fois dans une ligne de couleur et une fois dans une colonne d’usage. Les totaux des deux marges correspondent au même ensemble de 45 modèles.

### Q1

> [!INDICATION]
> Chercher d’abord une ligne ou une colonne dans laquelle le total et toutes les autres cases utiles sont connus. Réutiliser chacune des valeurs obtenues.

#### Solution

Pour les modèles noirs, le total est 20 et 5 sont destinés au sport. La case « Noir, pour la ville » vaut donc

$$20-5=15$$

On connaît alors les nombres de modèles noirs et blancs pour la ville. La case « Marron, pour la ville » vaut

$$27-15-7=5$$

Le total de la colonne « Pour le sport » s’obtient par différence entre le total général et celui des modèles de ville.

$$45-27=18$$

Les modèles blancs pour le sport complètent les modèles noirs et marron de la même colonne.

$$18-5-3=10$$

On peut désormais sommer les deux effectifs de chaque couleur. **Le tableau à reporter sur l’annexe est le suivant.**

| Modèle | Pour la ville | Pour le sport | Total |
| --- | ---: | ---: | ---: |
| Noir | 15 | 5 | 20 |
| Blanc | 7 | 10 | 17 |
| Marron | 5 | 3 | 8 |
| Total | 27 | 18 | 45 |

### Q2

> [!INDICATION]
> Pour chaque événement, entourer dans le tableau le total de ligne, le total de colonne ou la case qui compte les modèles voulus. Le tirage porte sur toute la vitrine.

#### Solution

Le tirage est équiprobable. La probabilité d’un événement est le quotient du nombre d’issues favorables par le nombre total d’issues, ici 45.

**a.** L’événement « modèle noir » correspond au total de la ligne « Noir », qui vaut 20.

$$p(\text{noir})=\frac{20}{45}$$

$$\boxed{p(\text{noir})=\frac{4}{9}}$$

**b.** L’événement « modèle pour le sport » correspond au total de la colonne « Pour le sport », qui vaut 18.

$$p(\text{sport})=\frac{18}{45}$$

$$\boxed{p(\text{sport})=\frac{2}{5}}$$

**c.** Le modèle doit satisfaire les deux critères à la fois. On lit donc la case à l’intersection de la ligne « Marron » et de la colonne « Pour la ville », qui vaut 5.

$$p(\text{marron et ville})=\frac{5}{45}$$

$$\boxed{p(\text{marron et ville})=\frac{1}{9}}$$

### Q3

> [!INDICATION]
> Calculer la proportion de modèles noirs dans chaque vitrine. Chercher une écriture des deux fractions avec le même dénominateur.

#### Solution

Dans la vitrine du magasin A, la probabilité vaut $\frac{4}{9}$ d’après la question 2a. Dans la vitrine du magasin B, 30 des 54 modèles sont noirs. On simplifie la fraction correspondante par 6.

$$\frac{30}{54}=\frac{5}{9}$$

Les deux probabilités sont maintenant exprimées en neuvièmes.

$$\frac{4}{9}<\frac{5}{9}$$

**Le magasin B offre la plus grande probabilité de choisir un modèle noir.**

## Exercice 5 (14 points)

La figure 2 représente un étage. Les longueurs portées par les diagonales permettent de démontrer le parallélisme des bases.

### Q1

> [!INDICATION]
> Repérer les deux alignements qui passent par $O$. Sur chaque diagonale, comparer la distance de $O$ au sommet supérieur à la distance de $O$ au sommet inférieur.

#### Solution

Les points $A$, $O$ et $D$ sont alignés dans cet ordre. Les points $B$, $O$ et $C$ le sont aussi. On forme les rapports.

$$\frac{OA}{OD}=\frac{36}{64}$$

$$\frac{OA}{OD}=\frac{9}{16}$$

$$\frac{OB}{OC}=\frac{27}{48}$$

$$\frac{OB}{OC}=\frac{9}{16}$$

Les deux rapports sont égaux et les points sont dans l’ordre requis. Par la réciproque du théorème de Thalès, **les droites $(AB)$ et $(CD)$ sont parallèles.**

> [!METHODE]
> Pour prouver un parallélisme avec la réciproque de Thalès, vérifier les positions sur les sécantes avant de comparer les rapports. Pour calculer une longueur, utiliser le théorème direct une fois le parallélisme établi.

### Q2

> [!INDICATION]
> Avec le parallélisme établi, écrire le rapport des longueurs portées par les deux droites parallèles, puis relier ce rapport à une diagonale.

#### Solution

Les triangles $OAB$ et $ODC$ sont en configuration de Thalès. Les côtés $AB$ et $DC$ sont homologues. On écrit

$$\frac{AB}{CD}=\frac{OA}{OD}$$

Isoler $AB$ revient à multiplier le second membre par $CD$.

$$AB=CD\times\frac{OA}{OD}$$

$$AB=80\,\text{cm}\times\frac{9}{16}$$

$$\boxed{AB=45\,\text{cm}}$$

### Q3

> [!INDICATION]
> Sur la figure 2, repérer le segment perpendiculaire aux bases de l’étage. Déterminer l’hypoténuse du triangle rectangle qui contient ce segment.

> [!INDICATION]
> Une fois la hauteur d’un étage calculée, compter sur la figure 1 les étages métalliques et les plateaux, en incluant le haut et le bas du meuble.

#### Solution

La hauteur d’un étage est $AC$, puisque $(AC)$ est perpendiculaire aux bases parallèles. Le triangle $ACD$ est rectangle en $C$.

Son hypoténuse est $AD$. Comme $O$ est entre $A$ et $D$,

$$AD=OA+OD$$

$$AD=(36+64)\,\text{cm}$$

$$AD=100\,\text{cm}$$

Le théorème de Pythagore donne

$$AD^2=AC^2+CD^2$$

On isole le carré de la longueur cherchée. Les valeurs numériques des longueurs sont prises en centimètres.

$$AC^2=100^2-80^2$$

$$AC^2=3\,600$$

En prenant la racine carrée, on obtient $AC=60\,\text{cm}$. On lit sur la figure 1 quatre étages métalliques. Les cinq plateaux sont ceux du bas et du haut, ainsi que les trois qui séparent les étages. On additionne quatre hauteurs de 60 cm et cinq épaisseurs de 2 cm.

$$H=(4\times 60+5\times 2)\,\text{cm}$$

$$\boxed{H=250\,\text{cm}}$$

**La hauteur du meuble est de 2,50 m.**

## Exercice 6 (14 points)

Le temps est porté sur l’axe horizontal et la distance parcourue sur l’axe vertical. L’abscisse d’un point indique donc un instant et son ordonnée la distance totale parcourue à cet instant.

### Q1

> [!INDICATION]
> Se rappeler quelle forme a la représentation graphique d’une situation de proportionnalité. Examiner l’ensemble du tracé.

#### Solution

Dans une situation de proportionnalité, les points sont alignés sur une droite passant par l’origine. Ici, le tracé monte avant la quatrième heure, puis devient horizontal jusqu’à la cinquième heure. Ces deux segments ont des directions différentes. **Le graphique ne traduit donc pas une situation de proportionnalité.**

### Q2

> [!INDICATION]
> Pour a et b, chercher le point où s’arrête le tracé et lire ses deux coordonnées.

> [!INDICATION]
> Pour c et d, partir de l’axe qui porte la grandeur donnée. Rejoindre le tracé, puis lire la valeur sur l’autre axe.

> [!INDICATION]
> Pour e, regarder comment évolue la distance entre les deux instants indiqués.

#### Solution

**a.** Le dernier point a pour abscisse 7. La randonnée a duré **7 h**.

**b.** Ce point a pour ordonnée 20. La distance totale est **20 km**.

**c.** En partant de l’abscisse 6, on rencontre le tracé à l’ordonnée 18. La famille a parcouru **18 km au bout de 6 h**.

**d.** En partant de l’ordonnée 8, on rencontre le tracé à l’abscisse 3. Les 8 premiers kilomètres ont pris **3 h**.

**e.** L’ordonnée reste à 15 sur l’intervalle allant de 4 h à 5 h. La distance parcourue reste constante. La famille a fait **une pause d’une heure**.

### Q3

> [!INDICATION]
> Calculer une vitesse sur l’ensemble de la randonnée à partir des coordonnées du dernier point. Comparer avec la vitesse donnée.

#### Solution

Une vitesse moyenne se calcule en divisant la distance totale $d$ par la durée totale $t$. Cette durée inclut la pause puisque la question porte sur toute la randonnée.

$$v=\frac{d}{t}$$

$$v=\frac{20}{7}\,\text{km/h}$$

$$v\approx 2{,}86\,\text{km/h}$$

Comme $20<4\times 7$, cette moyenne est inférieure à 4 km/h. **La famille se situe en dessous du seuil retenu pour un randonneur expérimenté.**

## Exercice 7 (14 points)

### Q1

> [!INDICATION]
> Relever séparément le prix d’achat et les données qui permettent de calculer le coût du remplissage et celui de la pompe.

> [!INDICATION]
> Pour appliquer le tarif au mètre cube, exprimer le rayon du cylindre et la hauteur de l’eau en mètres. Identifier la cote qui représente le diamètre dans le document 1.

> [!INDICATION]
> Pour l’électricité, compter les jours des quatre mois inclus, puis convertir la consommation totale en coût à l’aide du prix du kilowatt-heure.

#### Solution

**Achat.** Le document 1 indique un prix de 80 € pour la piscine et la pompe.

**Remplissage.** On compte un remplissage. Le diamètre est de 260 cm, d’où un rayon de 130 cm. Les 65 cm indiqués dans les caractéristiques donnent la hauteur d’eau. La cote de 70 cm indique la hauteur de la paroi. Comme le tarif de l’eau est en euros par mètre cube, on convertit les longueurs avant de calculer le volume.

$$r=1{,}30\,\text{m}$$

$$h=0{,}65\,\text{m}$$

Le document 4 donne le volume d’un cylindre.

$$V=\pi r^2 h$$

$$V=(\pi\times 1{,}30^2\times 0{,}65)\,\text{m}^3$$

$$V=1{,}0985\pi\,\text{m}^3$$

Le volume est d’environ 3,451 m³. Avec le tarif de 2,03 € par mètre cube, le coût de l’eau, exprimé en euros, est donné par

$$C_{\text{eau}}=2{,}03\times 1{,}0985\pi$$

Soit $C_{\text{eau}}\approx 7{,}006$ €.

**Électricité.** La pompe est comptée chaque jour de juin à septembre inclus. Juin et septembre durent 30 jours chacun. Juillet et août durent 31 jours chacun.

$$N=30+31+31+30$$

$$N=122$$

Le document 1 donne une consommation de 3,42 kWh par jour. L’énergie totale $E$ est le produit de cette consommation journalière et du nombre de jours.

$$E=(3{,}42\times 122)\,\text{kWh}$$

$$E=417{,}24\,\text{kWh}$$

Le document 2 fixe le tarif à 0,15 € par kWh. Le coût de l’électricité est donc donné en euros par

$$C_{\text{électricité}}=0{,}15\times 417{,}24$$

$$C_{\text{électricité}}=62{,}586$$

**Total.** On ajoute les trois coûts et on arrondit le total au centime.

$$T=80+C_{\text{eau}}+C_{\text{électricité}}$$

$$T=80+2{,}03\times 1{,}0985\pi+0{,}15\times 417{,}24$$

$$T\approx 80+7{,}006+62{,}586$$

$$\boxed{T\approx 149{,}59}$$

**Le budget de 200 € est suffisant.** Après l’achat et les frais calculés, il reste environ 50,41 €.

> [!METHODE]
> Dans un problème de budget, partir de l’unité du tarif. Un tarif en euros par mètre cube demande un volume en mètres cubes. Un tarif en euros par kilowatt-heure demande une énergie en kilowatt-heures.

## Bilan

- Évaluer une expression avec un nombre négatif en l’écrivant entre parenthèses. Développer pour comparer des expressions et factoriser pour résoudre une équation de produit nul.
- Dans un algorithme de tracé, compter les côtés dessinés par répétition et déterminer le virage par rapport à la direction de déplacement.
- Dans une expérience équiprobable, choisir le dénominateur d’après l’ensemble dans lequel se fait le tirage. Les marges d’un tableau servent à vérifier les effectifs recherchés.
- En géométrie, relever les alignements et les angles droits sur la figure. Ils permettent de rédiger les hypothèses de la réciproque de Thalès ou du théorème de Pythagore.
- Pour des distances, des volumes et des coûts, écrire les unités au fil du calcul. Les conversions et l’arrondi final se vérifient en reprenant les grandeurs demandées.

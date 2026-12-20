# DNB Professionnelle — Mathématiques (décembre) 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/795ea4d45bae9743bdf0b52d44a97594d3ba8f4f#diff-94d1a508ff71fa52eb3bc03cfa454446852d0dd503f820f270d7dd237c0dc1bb) |

## Présentation du sujet

Le sujet de Nouvelle-Calédonie (20PROMATNC1) prend le smartphone pour fil conducteur. Les exercices 1 et 2 étudient les dimensions de sa boîte et de son écran. L’exercice 3 compare des modèles et relie une conversion à sa représentation graphique. L’exercice 4 utilise la somme des angles et la tangente pour vérifier une mesure. Les trois derniers exercices portent sur le temps d’écran, la conversion des températures avec Scratch et la résolution d’une équation.

Les exercices 3 et 4 représentent 50 des 100 points. Les conversions directes et les lectures de graphique permettent d’avancer rapidement. Prévoir du temps pour les constructions de l’annexe 1 et la justification des calculs. Les réponses se rédigent sur le sujet. La calculatrice de type collège sans mémoire ou en mode examen est autorisée.

## Exercice 1 (8 points)

**Rappel de cours.** Un solide a trois dimensions. Pour calculer un volume à partir de ses dimensions, commencer par les exprimer toutes dans la même unité de longueur.

### Q1

> [!INDICATION]
> Repérer les trois dimensions de l’objet et la forme de ses faces. Comparer ensuite les trois longueurs données.

#### Solution

La boîte a des faces rectangulaires et trois dimensions différentes. Il faut cocher **parallélépipède rectangle**, aussi appelé pavé droit.

### Q2

> [!INDICATION]
> Combien de millimètres y a-t-il dans un centimètre ? Utiliser cette correspondance pour choisir l’opération.

#### Solution

Un centimètre contient dix millimètres. Il faut donc diviser le nombre de millimètres par 10.

$$
39{,}7 \div 10 = 3{,}97
$$

La hauteur est de **3,97 cm**.

### Q3

> [!INDICATION]
> Calculer l’aire de la base rectangulaire, puis utiliser la hauteur pour passer au volume.

> [!INDICATION]
> Reprendre les trois dimensions arrondies en centimètres que la question fournit.

#### Solution

On note $L$ la longueur, $\ell$ la largeur et $h$ la hauteur. L’aire de la base est le produit de la longueur par la largeur. On la multiplie par la hauteur.

$$
V = L \times \ell \times h
$$

$$
V = 16\,\mathrm{cm} \times 9\,\mathrm{cm} \times 4\,\mathrm{cm}
$$

$$
\boxed{V = 576\,\mathrm{cm}^3}
$$

> [!METHODE]
> L’unité de l’aire de base est le centimètre carré. En multipliant par une hauteur en centimètres, on obtient des centimètres cubes.

## Exercice 2 (12 points)

**Rappel de cours.** Dans un triangle rectangle, l’hypoténuse est le côté opposé à l’angle droit. Son carré est la somme des carrés des deux autres côtés.

### Q1

> [!INDICATION]
> Choisir un sommet puis repérer lequel des trois autres lui fait face.

#### Solution

Tracer **le segment joignant le sommet inférieur gauche au sommet supérieur droit**. Les deux sommets sont opposés. Le segment du sommet supérieur gauche au sommet inférieur droit est l’autre diagonale et constitue aussi une réponse correcte.

### Q2

> [!INDICATION]
> Repérer le triangle formé par la diagonale et deux bords consécutifs du rectangle. Quel côté est en face de l’angle droit ?

> [!INDICATION]
> Appliquer le théorème de Pythagore avec les deux dimensions de l’écran. Une fois le carré de la longueur obtenu, prendre la racine carrée avant d’arrondir.

#### Solution

La diagonale est l’hypoténuse du triangle rectangle formé avec les bords de 140 mm et de 67 mm. En notant $d$ sa longueur en millimètres,

$$
d^2 = 140^2 + 67^2
$$

$$
d^2 = 24\,089
$$

La longueur étant positive, on prend la racine carrée.

$$
d = \sqrt{24\,089}
$$

$$
d \approx 155{,}206
$$

Le chiffre des dixièmes est 2. La longueur s’arrondit donc à **155 mm**.

### Q3

> [!INDICATION]
> Utiliser la longueur demandée à la question précédente. Chercher combien de fois 25,4 mm sont contenus dans cette longueur.

#### Solution

Un pouce vaut 25,4 mm. La mesure $p$ en pouces s’obtient en divisant la mesure en millimètres par 25,4.

$$
p = \frac{155}{25{,}4}
$$

Le chiffre des dix-millièmes est 3. En gardant les trois premières décimales du quotient, on obtient **6,102 pouces au millième près**. La conversion part de la mesure arrondie de 155 mm ; avec 155,206 mm non arrondi, on trouverait 6,110 pouces, ce qui ne change pas la réponse à la question 4.

> [!METHODE]
> Un pouce est plus long qu’un millimètre. Pour la même diagonale, le nombre de pouces est donc plus petit que le nombre de millimètres.

### Q4

> [!INDICATION]
> Compter les décimales de la valeur publicitaire, puis arrondir le résultat précédent à la même précision.

#### Solution

La publicité affiche **6,1 pouces**, au dixième. Le chiffre des centièmes de 6,102 est 0, donc l’arrondi au dixième donne bien la valeur annoncée.

## Exercice 3 (25 points)

Dans le repère de l’annexe 1, les pouces sont en abscisse et les millimètres en ordonnée. Une conversion proportionnelle se représente par une droite passant par l’origine. Les mesures affichées par les fabricants peuvent avoir été arrondies.

### Q1

> [!INDICATION]
> Identifier dans les coordonnées de $B$ celle qui se lit sur l’axe horizontal. Repérer chaque graduation avant de placer le point.

#### Solution

Sur l’axe des pouces, 5,5 se trouve à mi-chemin entre 5 et 6. À partir de cette graduation, suivre la verticale jusqu’à la hauteur de 140 sur l’axe des millimètres. Marquer **le point $B(5{,}5\,;\,140)$** à l’intersection.

### Q2

> [!INDICATION]
> Poser la règle de façon à relier les deux points déjà placés. Examiner où se trouve le point ajouté par rapport au bord de la règle.

#### Solution

**Les points A, B et D sont alignés à la précision du tracé.** Le coefficient de conversion donné ensuite permet de mesurer l’effet des arrondis.

$$
f(5) = 127
$$

$$
f(5{,}5) = 139{,}7
$$

$$
f(6{,}1) = 154{,}94
$$

Les deux dernières valeurs deviennent 140 mm et 155 mm à l’unité près. Ainsi, B et D sont légèrement au-dessus de la droite de conversion exacte.

### Q3

> [!INDICATION]
> Utiliser les points placés pour orienter la règle. Prolonger le tracé au-delà de la portion comprise entre les points.

#### Solution

Tracer **la droite $(d)$** à la règle en suivant l’alignement graphique de A, B et D. Pour tracer exactement la droite de conversion que donne la suite de l’énoncé, on peut joindre l’origine à A, puis prolonger le trait vers D. Il passe au voisinage immédiat de B et de D, dont les ordonnées sont arrondies.

### Q4

> [!INDICATION]
> Prolonger mentalement la droite vers l’intersection des deux axes. Que devient une longueur nulle lorsqu’on la convertit ?

#### Solution

**Oui, la droite passe par l’origine.** La formule le confirme.

$$
f(0) = 25{,}4 \times 0
$$

$$
f(0) = 0
$$

### Q5

> [!INDICATION]
> Examiner l’opération qui transforme une longueur quelconque en pouces en sa mesure en millimètres. Le facteur dépend-il de la longueur de départ ?

#### Solution

**Oui, $f$ traduit une situation de proportionnalité.** Elle multiplie chaque abscisse par le même coefficient, **25,4 millimètres par pouce**.

### Q6

> [!INDICATION]
> Remplacer $x$ par le nombre demandé dans l’expression de $f$. Repérer ensuite le chiffre des dixièmes pour arrondir à l’unité.

#### Solution

$$
f(5{,}8) = 25{,}4 \times 5{,}8
$$

$$
f(5{,}8) = 147{,}32
$$

Le chiffre des dixièmes est 3. L’image cherchée, arrondie à l’unité, vaut **147 mm**.

### Q7

> [!INDICATION]
> Faire partir un trait de chaque axe, à la graduation indiquée par la coordonnée correspondante. Les deux traits se coupent au point recherché.

#### Solution

Depuis **5,8** sur l’axe horizontal, tracer une verticale en pointillés. Depuis **147** sur l’axe vertical, tracer une horizontale en pointillés. Placer **$C$** à leur intersection et laisser les pointillés apparents.

### Q8

> [!INDICATION]
> Relire le nom et l’unité portés par chacun des axes. Identifier la longueur à laquelle se rapportent ces deux lectures.

#### Solution

Les deux coordonnées mesurent la **même diagonale**, celle de l’écran du modèle C. L’abscisse donne **5,8 pouces** et l’ordonnée donne **147 millimètres** après arrondi à l’unité.

### Q9

> [!INDICATION]
> Repérer l’unité de la longueur affichée pour le modèle E. Dans quel sens faut-il faire la conversion ?

> [!INDICATION]
> Pour remonter de l’ordonnée à l’abscisse par le calcul, utiliser l’opération inverse de celle de la fonction $f$.

#### Solution

La diagonale du modèle E mesure 165 mm. Si $p$ désigne sa mesure en pouces, on divise 165 par le facteur de conversion.

$$
p = \frac{165}{25{,}4}
$$

$$
p \approx 6{,}496
$$

Le chiffre des centièmes est 9. Au dixième près, la diagonale mesure **6,5 pouces**.

> [!METHODE]
> Pour une lecture graphique, partir de 165 sur l’axe vertical, rejoindre la droite par un trait horizontal, puis descendre jusqu’à l’axe des pouces. On lit une abscisse proche de 6,5.

## Exercice 4 (25 points)

Pour justifier les mesures, s’appuyer sur le codage et les longueurs donnés par les schémas. Dans le nom d’un angle à trois lettres, la lettre centrale indique son sommet.

### Q1

> [!INDICATION]
> Repérer le sommet de l’angle demandé, puis chercher le codage dessiné à ce sommet.

#### Solution

Le petit carré au sommet A indique que $\widehat{CAB}$ est droit. **L’angle mesure 90°.**

### Q2

> [!INDICATION]
> Imaginer les trois coins d’un triangle découpés et réunis au même sommet. Observer ce que forment leurs bords extérieurs quand les coins sont placés côte à côte.

#### Solution

La somme des trois angles d’un triangle vaut **180°**, ce qui correspond à un angle plat.

### Q3

> [!INDICATION]
> Enlever de la somme des angles la mesure de l’angle déjà connue.

> [!INDICATION]
> Utiliser ensuite l’égalité annoncée entre les angles aux sommets B et C.

#### Solution

Après retrait de l’angle droit, il reste 90° à partager entre les deux angles de même mesure. Chacun en reçoit la moitié.

$$
\widehat{ABC} = \frac{180^\circ - 90^\circ}{2}
$$

$$
\boxed{\widehat{ABC} = 45^\circ}
$$

**L’angle $\widehat{BCA}$ mesure également 45°.**

### Q4

> [!INDICATION]
> Appliquer à chaque case la définition correspondante. Quel lien existe entre deux angles égaux d’un triangle et les côtés qui leur font face ?

#### Solution

La figure a trois côtés et un angle droit en A. Les angles en B et en C étant égaux, les côtés opposés $[AC]$ et $[AB]$ ont la même longueur. On coche **triangle**, **triangle rectangle** et **triangle isocèle**.

### Q5

> [!INDICATION]
> Combiner le codage au sommet D avec l’information donnée sur les mesures des trois angles.

#### Solution

L’équerre a trois côtés. Le codage au sommet D indique un angle droit. Les trois angles ont des mesures différentes, alors que deux angles sont égaux dans un triangle isocèle et que les trois le sont dans un triangle équilatéral. On coche **triangle** et **triangle rectangle**.

### Q6

> [!INDICATION]
> Repérer le côté suivi par le téléphone et la base horizontale de l’équerre. Identifier leur sommet commun, puis placer sa lettre au milieu du nom de l’angle.

#### Solution

Le bord incliné $[ED]$ et la base $[EF]$ se rejoignent en E. L’angle indiqué par l’application est donc **$\widehat{FED}$**.

### Q7

> [!INDICATION]
> Repérer d’abord le côté en face de l’angle droit. Pour les deux autres côtés, regarder lequel touche le sommet de l’angle étudié.

#### Solution

Le triangle est rectangle en D. Les noms des deux côtés de l’angle droit dépendent de l’angle aigu considéré, ici celui de sommet E.

| Côté | Étiquette | Justification |
| --- | --- | --- |
| $[FD]$ | **Côté opposé** | Il est en face du sommet E. |
| $[DE]$ | **Côté adjacent** | C’est le côté de l’angle droit qui rejoint E. |
| $[FE]$ | **Hypoténuse** | Elle est en face de l’angle droit, au sommet D. |

### Q8

> [!INDICATION]
> Lire les longueurs sur le schéma et respecter l’ordre numérateur puis dénominateur. Garder trois chiffres après la virgule pour le résultat arrondi.

#### Solution

Le côté opposé $[FD]$ mesure 71 mm et le côté adjacent $[DE]$ mesure 123 mm. Le rapport est sans unité, car les deux longueurs sont exprimées en millimètres.

$$
\frac{FD}{DE} = \frac{71}{123}
$$

Le quatrième chiffre après la virgule est 2. L’arrondi au millième donne

$$
\boxed{\frac{FD}{DE} \approx 0{,}577}
$$

### Q9

> [!INDICATION]
> Chercher le rapport de la question précédente dans la colonne des tangentes, puis lire la mesure sur la même ligne.

#### Solution

La tangente de l’angle aigu est le quotient de la longueur du côté opposé par celle du côté adjacent.

$$
\tan(\widehat{FED}) = \frac{FD}{DE}
$$

La ligne où la tangente vaut 0,577 donne **environ 30°** pour l’angle $\widehat{FED}$.

### Q10

> [!INDICATION]
> Comparer la mesure lue dans le tableau à la valeur affichée sur le téléphone, à la précision de ces données.

#### Solution

**Oui, la valeur de 30° est cohérente.** Le rapport calculé à partir des dimensions de l’équerre donne, dans le tableau, la même mesure que l’application.

## Exercice 5 (10 points)

**Rappel de cours.** La moyenne d’une série est la somme des valeurs divisée par leur nombre. Pour comparer un total hebdomadaire à une limite journalière moyenne, exprimer les durées avec la même unité et sur la même période.

### Q1

> [!INDICATION]
> Repérer la barre la plus haute, puis lire le jour inscrit à son pied.

#### Solution

La barre la plus haute porte la valeur **211 minutes**. Elle correspond au **samedi**.

### Q2

> [!INDICATION]
> Relever une durée par jour, dans l’ordre du graphique, puis additionner les sept valeurs.

#### Solution

| Jour | Temps d’écran (min) |
| --- | ---: |
| Lundi | 93 |
| Mardi | 84 |
| Mercredi | 137 |
| Jeudi | 78 |
| Vendredi | 154 |
| Samedi | 211 |
| Dimanche | 188 |

En notant $T$ le total en minutes,

$$
T = 93 + 84 + 137 + 78 + 154 + 211 + 188
$$

$$
\boxed{T = 945}
$$

### Q3

> [!INDICATION]
> Imaginer que le total soit réparti en parts égales entre les jours de la semaine. Quelle opération donne la durée d’une de ces parts ?

#### Solution

Il y a sept jours. On répartit les 945 minutes en sept parts égales pour obtenir la moyenne.

$$
\frac{945}{7} = 135
$$

Le temps moyen est de **135 minutes par jour, soit 2 h 15 min**.

### Q4

> [!INDICATION]
> Convertir la limite quotidienne en minutes, puis passer d’une durée moyenne par jour à un total pour sept jours.

#### Solution

Deux heures valent 120 minutes. Sur sept jours, on multiplie cette durée par sept.

$$
7 \times 120 = 840
$$

Le maximum autorisé est de **840 minutes par semaine**.

### Q5

> [!INDICATION]
> Comparer deux durées hebdomadaires. Calculer l’écart entre le total observé et le total autorisé.

#### Solution

Le temps observé est de 945 minutes et le maximum autorisé est de 840 minutes. Le dépassement en minutes se calcule par la différence.

$$
945 - 840 = 105
$$

L’utilisateur a dépassé la limite de **105 minutes**.

### Q6

> [!INDICATION]
> Choisir un ou plusieurs jours où réduire le temps d’écran. La somme des réductions doit couvrir le dépassement trouvé à la question précédente.

#### Solution

On peut réduire d’une heure le temps du samedi et de 45 minutes celui du dimanche. On obtient **151 minutes le samedi** et **143 minutes le dimanche**. Du lundi au vendredi, on garde les durées du relevé.

$$
945 - 60 - 45 = 840
$$

$$
\frac{840}{7} = 120
$$

La nouvelle moyenne est de **120 minutes par jour**, soit **2 heures**. Les deux jours du week-end dépassent chacun deux heures et cette répartition respecte bien le plafond calculé sur la semaine.

## Exercice 6 (10 points)

Dans Scratch, le bloc de saisie fournit une `réponse`. Une variable conserve cette valeur pendant le calcul. Suivre l’ordre des blocs permet de savoir quelle température est saisie et quelle température est affichée.

### Q1

> [!INDICATION]
> Regarder le symbole qui suit la valeur sur l’écran de l’application.

#### Solution

L’écran indique **20 °C**. Le symbole °C désigne **le degré Celsius**.

### Q2

> [!INDICATION]
> Suivre l’imbrication du bloc de calcul. Commencer par la soustraction placée au numérateur.

#### Solution

En notant $T_C$ la valeur en degrés Celsius et $T_F$ celle en degrés Fahrenheit, le programme effectue le calcul suivant.

$$
T_C = \frac{T_F - 32}{1{,}8}
$$

Pour une saisie de 68, on obtient

$$
T_C = \frac{68 - 32}{1{,}8}
$$

$$
T_C = \frac{36}{1{,}8}
$$

$$
T_C = 20
$$

On vérifie que **68 °F correspondent bien à 20 °C**.

### Q3

> [!INDICATION]
> Repérer dans le bloc à compléter la variable qui reçoit le résultat. Dans le calcul, distinguer le nombre qui multiplie la température d’entrée et celui qu’on ajoute au produit.

> [!INDICATION]
> Pour inverser le programme précédent, annuler les opérations en ordre inverse.

#### Solution

Dans le bloc de calcul, inscrire **4, 3, 2** de gauche à droite. Ces numéros correspondent à la variable « Température en °F », au facteur 1,8 et au nombre 32 à ajouter. L’étiquette **1** est déjà dans le bloc qui mémorise la saisie en degrés Celsius.

$$
T_F = 1{,}8 \times T_C + 32
$$

Avec 20 °C en entrée, le produit vaut 36. L’ajout de 32 redonne bien **68 °F**.

> [!METHODE]
> Pour inverser une suite d’opérations, commencer par annuler la dernière. Ici, l’ajout de 32 est annulé par une soustraction et la multiplication par 1,8 par une division.

## Exercice 7 (10 points)

**Rappel de cours.** On préserve les solutions d’une équation en ajoutant ou en soustrayant le même nombre aux deux membres, ou en les divisant par un même nombre non nul.

### Q1

> [!INDICATION]
> Vérifier séparément le choix de l’opération et son exécution à chaque ligne du tableau. Commencer par l’opération qui isole $2x$.

> [!INDICATION]
> Une fois $2x$ isolé, lire le coefficient de $x$ avec son signe avant de diviser. Tester le résultat obtenu dans l’équation de départ.

#### Solution

| Étape du camarade | Commentaire ou correction |
| --- | --- |
| $2x + 90 = 180$ | C’est bien l’équation de départ. |
| $2x = 180 + 90$ | Pour annuler le terme ajouté à gauche, on soustrait 90 aux deux membres. La ligne correcte est $2x = 180 - 90$. |
| $2x = 280$ | Même en faisant l’addition écrite par le camarade, on obtiendrait 270. En effectuant la soustraction correcte, on obtient $2x = 90$. |
| $x = \frac{280}{-2}$ | Le coefficient de $x$ est positif et vaut 2. On divise les deux membres par 2 pour obtenir $x = \frac{90}{2}$. |
| $x = -140$ | La fraction corrigée donne **$x = 45$**. |

En remplaçant $x$ par 45 dans le membre de gauche, on obtient bien le membre de droite.

$$
2 \times 45 + 90 = 180
$$

**45 est la solution de l’équation.** Le résultat de l’application est donc vérifié par le calcul.

## Bilan

- En géométrie, repérer l’angle droit avant d’appliquer Pythagore ou de chercher l’hypoténuse. Pour la tangente, nommer d’abord l’angle étudié pour distinguer le côté opposé du côté adjacent.
- Pour une conversion proportionnelle, repérer le coefficient et le sens du calcul. Sur un graphique, partir de l’axe de la donnée connue. Reporter l’arrondi à l’étape demandée par l’énoncé.
- Pour une moyenne sous contrainte, ramener les valeurs à une unité et une période communes. Le total fixe les possibilités de répartition entre les jours.
- Pour vérifier un calcul Scratch ou une équation, reprendre les opérations dans leur ordre. Une substitution numérique permet de contrôler que la valeur obtenue produit bien le résultat attendu.

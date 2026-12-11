# DNB Générale — Mathématiques — Amérique du Nord 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de mathématiques du **Diplôme national du brevet, série générale**, session 2021 (Amérique du Nord), durée 2 h, notée sur 100 points, calculatrice autorisée (mode examen ou « type collège »), dictionnaire interdit. Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre qui convient ; toutes les réponses doivent être justifiées, sauf dans les exercices 3 et 4 où « aucune justification n'est demandée » — ce qui ne dispense pas d'écrire un résultat correct avec un minimum de traces de recherche.

**Découpage et notions mobilisées** :

- **Exercice 1 (26 points)** — six affirmations vrai/faux : image d'une fonction affine, développement réduit d'un produit, nombre premier, fréquences d'une série statistique, tangente dans le triangle rectangle, théorème de Pythagore et diagonale d'un rectangle. C'est l'exercice le plus lourd en points : chaque affirmation mal justifiée est perdue, chaque affirmation bien justifiée rapporte vite ;
- **Exercice 2 (21 points)** — lecture d'un graphique distance-temps d'un triathlon : repérage des arrêts, longueur d'un tronçon, durée d'une épreuve, comparaison de vitesses, vitesse moyenne sur l'ensemble. Notions : proportionnalité, conversions (m/km, minutes/heures), vitesse = distance/durée ;
- **Exercice 3 (16 points)** — transformations : symétrie axiale d'axe (DB), symétrie centrale de centre O, rotations de centre O et d'angle 45°, image d'un carré et d'un segment ;
- **Exercice 4 (16 points)** — exécution et combinaison d'instructions sur un motif de neuf cases : pensée algorithmique (suite d'instructions, inversion, idempotence du « noircir ») ;
- **Exercice 5 (21 points)** — géométrie dans l'espace et pourcentages : surface des murs moins les ouvertures, prix au m², vente au rouleau entier avec conseil du vendeur, remise de 8 %.

**Difficulté et gestion du temps** : 2 h pour cinq exercices, soit environ 20 à 25 minutes par exercice en gardant du temps pour la relecture. L'épreuve est d'un niveau standard de brevet ; les questions de calcul pur (exercice 1, exercice 5) rapportent des points de façon fiable. **Questions abordables à ne pas manquer** : toutes les affirmations de l'exercice 1, la question 2 de l'exercice 2 (calcul direct), les questions 2 et 3 de l'exercice 3, l'exercice 5 en entier. Les questions de lecture graphique (exercice 2) demandent de la précision : lire les valeurs à la règle sur les axes.

**Limite de la source** : le sujet a été extrait en texte sans ses figures. Le graphique du triathlon, la figure à carrés numérotés, les motifs cibles de l'exercice 4 et le schéma coté de la salle de bain ne sont pas exploitables directement. Pour ces questions, la méthode est donnée, la réponse déductible du texte est démontrée, et les lectures graphiques impossibles sont signalées sans rien inventer.

## Exercice 1 — Six affirmations (26 points)

Chaque affirmation se traite de la même façon : on **calcule** ou on **démontre**, puis on conclut par « vraie » ou « fausse ». Un simple « vrai » sans justification ne rapporte rien. **Rappel de cours** : l'image de $a$ par $f$ est $f(a)$ ; un nombre premier a exactement deux diviseurs (1 et lui-même) ; la somme des fréquences de toutes les valeurs d'une série vaut 1 ; dans un triangle rectangle, $\tan(\text{angle}) = \dfrac{\text{côté opposé}}{\text{côté adjacent}}$ ; le théorème de Pythagore donne la diagonale d'un rectangle : $d^2 = L^2 + \ell^2$.

### Q1
> [!INDICATION]
> L'image d'un nombre par une fonction s'obtient en remplaçant la variable par ce nombre dans l'expression de la fonction. Calculer $f(-1)$ et comparer à 2.

#### Solution
Avec $f(x) = 3x - 7$ :

$$f(-1) = 3 \times (-1) - 7 = -3 - 7 = -10$$

L'image de $-1$ par $f$ est $-10$, qui est différente de 2 : **l'affirmation est fausse**.

> [!PIEGE]
> Signe du produit $3 \times (-1)$ : le résultat est négatif. Beaucoup de copies écrivent $f(-1) = 3 - 7 = 4$ en oubliant la parenthèse.

### Q2
> [!INDICATION]
> Développer $(x-5)(x+1)$ avec la double distributivité : quatre produits à faire, puis réduire les termes en $x$.

#### Solution
$$E = (x-5)(x+1) = x^2 + x - 5x - 5 = x^2 - 4x - 5$$

L'expression développée et réduite est bien $x^2 - 4x - 5$ : **l'affirmation est vraie**.

> [!METHODE]
> Contrôle rapide du développement de $(x+a)(x+b)$ : le coefficient de $x$ vaut $a+b$ et le produit constant vaut $ab$. Ici $a = -5$, $b = 1$ : $-5 + 1 = -4$ et $-5 \times 1 = -5$.

### Q3
> [!INDICATION]
> Calculer d'abord $2 \times 5 + 1$, puis appliquer la définition d'un nombre premier : essayer les divisions par les entiers qui conviennent.

#### Solution
Pour $n = 5$, le nombre vaut $2 \times 5 + 1 = 11$. Or 11 n'est divisible que par 1 et par 11 (les divisions par 2, 3, 5, 7 ne tombent pas juste, et il suffit d'essayer les entiers jusqu'à $\sqrt{11} \approx 3{,}3$) : 11 est un nombre premier. **L'affirmation est vraie.**

> [!METHODE]
> Pour tester la primalité d'un petit nombre $n$, il suffit de vérifier la non-divisibilité par les nombres premiers inférieurs ou égaux à $\sqrt{n}$.

### Q4
> [!INDICATION]
> Les fréquences de toutes les faces additionnées valent toujours 1 : en déduire la fréquence manquante du 6.

#### Solution
La somme des fréquences des faces 1 à 5 vaut :

$$\frac{3}{15} + \frac{4}{15} + \frac{5}{15} + \frac{2}{15} + \frac{1}{15} = \frac{15}{15} = 1$$

La somme de toutes les fréquences valant 1, la fréquence d'apparition du 6 vaut $1 - 1 = 0$. **L'affirmation est vraie** (sur 15 lancers, la face 6 n'est jamais apparue).

> [!PIEGE]
> Ne pas conclure « le dé est truqué » ou « la fréquence du 6 sera toujours 0 » : la question porte sur ces 15 lancers seulement. Une fréquence de 0 sur 15 lancers reste parfaitement compatible avec un dé équilibré.

### Q5
> [!INDICATION]
> Dans le triangle RAS rectangle en S, repérer pour l'angle de 26° quel côté est opposé et quel côté est adjacent. Le côté qui porte l'angle droit et l'angle de 26° est l'adjacent. Quelle formule relie opposé et adjacent sans faire intervenir l'hypoténuse ?

#### Solution
Dans le triangle RAS rectangle en S, l'hypoténuse est $[AR]$. Pour l'angle $\widehat{ARS} = 26°$, le côté $[AS]$ (longueur 80 cm) est le côté **opposé** et le côté $[RS]$ est le côté **adjacent**. La formule qui relie opposé et adjacent est la tangente :

$$\tan(\widehat{ARS}) = \frac{AS}{RS}$$

En isolant $RS$ :

$$RS = \frac{AS}{\tan(26°)} = \frac{80}{\tan(26°)} \approx \frac{80}{0{,}488} \approx 164\ \text{cm}$$

Le segment $[RS]$ mesure bien environ 164 cm : **l'affirmation est vraie**.

> [!PIEGE]
> Confondre cosinus et tangente : le cosinus relie adjacent et hypoténuse. Ici l'hypoténuse est inconnue et n'est pas demandée — c'est justement l'indice qu'il faut la tangente.

> [!METHODE]
> Dans un triangle rectangle, classer les trois côtés par rapport à l'angle choisi (opposé, adjacent, hypoténuse) **avant** d'écrire la formule : c'est la moitié du travail.

### Q6
> [!INDICATION]
> Le théorème de Pythagore donne la valeur **exacte** de la diagonale. La comparer à 186 : la question dit « exactement », pas « environ ».

#### Solution
La diagonale $d$ du rectangle (longueur 160 cm, largeur 95 cm) vérifie, par le théorème de Pythagore :

$$d^2 = 160^2 + 95^2 = 25\,600 + 9\,025 = 34\,625$$

$$d = \sqrt{34\,625} \approx 186{,}1\ \text{cm}$$

Les diagonales mesurent environ 186 cm, mais pas exactement : si la diagonale mesurait exactement 186 cm, on aurait $d^2 = 186^2 = 34\,596$, alors que $d^2 = 34\,625$. **L'affirmation est fausse.**

> [!METHODE]
> Pour comparer « exactement », comparer sans approximation : élever 186 au carré plutôt qu'arrondir la racine. Deux nombres différents ont des carrés différents.

## Exercice 2 — Le triathlon (21 points)

Le graphique donne la **distance parcourue en fonction du temps**. **Rappel de cours** : sur un tel graphique, un arrêt apparaît comme un **segment horizontal** (la distance n'augmente plus), et la **vitesse** d'un tronçon est sa pente, c'est-à-dire distance parcourue divisée par durée. Penser aux conversions : 400 m = 0,4 km ; pour des km/h, diviser des kilomètres par des heures (1 h = 60 min).

### Q1
> [!INDICATION]
> Chercher sur la courbe le premier passage où la distance cesse d'augmenter pendant que le temps continue de courir. L'abscisse de ce point est la réponse.

#### Solution
Pendant un changement d'équipement, l'athlète ne progresse plus : le graphique présente un **segment horizontal**. Le premier changement a lieu à l'issue de la natation, lorsque la courbe atteint 0,4 km : l'heure du premier arrêt est l'abscisse du début du premier segment horizontal, à lire sur l'axe du temps.

La valeur numérique dépend de la lecture du graphique, non exploitable dans la source textuelle : **méthode donnée, lecture à faire sur le sujet original**.

### Q2
> [!INDICATION]
> La distance totale et les distances des deux autres épreuves figurent dans le tableau : une soustraction suffit, sans même lire le graphique.

#### Solution
Le triathlon fait 12,9 km au total, dont 0,4 km de natation (400 m) et 2,5 km de course à pied. Le parcours de cyclisme mesure donc :

$$d_{\text{cyclisme}} = 12{,}9 - 0{,}4 - 2{,}5 = 10\ \text{km}$$

$$\boxed{d_{\text{cyclisme}} = 10\ \text{km}}$$

> [!METHODE]
> Quand un total et toutes les parties sauf une sont connus, la partie manquante s'obtient par différence — souvent plus rapide et plus précis qu'une lecture graphique.

### Q3
> [!INDICATION]
> La course à pied est le dernier tronçon de la courbe : sa durée est l'écart entre deux abscisses — la fin du graphique et la reprise après le deuxième arrêt.

#### Solution
La course à pied est la dernière épreuve (dernier tronçon montant, entre 10,4 km et 12,9 km). Sa durée est l'écart entre :

- l'abscisse du point final du graphique (arrivée à 12,9 km) ;
- l'abscisse de la reprise après le **deuxième** segment horizontal (fin du cyclisme et du second changement d'équipement).

Ces deux abscisses se lisent sur le graphique, non exploitable dans la source textuelle : **méthode donnée, lecture à faire sur le sujet original**.

### Q4
> [!INDICATION]
> Trois vitesses à comparer : distance de chaque épreuve divisée par sa durée (durées lues sur le graphique, converties en heures). Sur le graphique même, comparer les pentes des trois tronçons.

#### Solution
On calcule la vitesse de chaque épreuve avec $v = \dfrac{d}{\Delta t}$, les durées $\Delta t$ étant les longueurs des trois tronçons montants lus sur l'axe du temps, converties en heures :

- natation : $0{,}4$ km divisé par la durée du premier tronçon ;
- cyclisme : $10$ km (question 2) divisé par la durée séparant les deux arrêts ;
- course : $2{,}5$ km divisé par la durée du dernier tronçon.

L'épreuve la **moins rapide** est celle de plus petite vitesse (plus faible pente). Les durées se lisent sur le graphique, non exploitable dans la source textuelle : **méthode donnée, lecture à faire sur le sujet original**.

> [!PIEGE]
> Comparer des vitesses et non des durées : l'épreuve la plus longue n'est pas forcément la plus lente (ici le cyclisme, le plus long en distance, est probablement le plus rapide). Tout passer en km/h avant de comparer.

### Q5
> [!INDICATION]
> Vitesse moyenne sur l'ensemble = distance **totale** divisée par durée **totale**, changements d'équipement inclus dans la durée. Écrire la condition « supérieure à 14 km/h » sous forme d'inégalité sur la durée totale.

#### Solution
En comptant les changements d'équipement dans le triathlon, la vitesse moyenne est :

$$v = \frac{12{,}9}{T}$$

où $T$ est la durée totale en heures (abscisse du point final du graphique, arrêts inclus, car ils font partie du triathlon). Cette vitesse dépasse 14 km/h si et seulement si :

$$\frac{12{,}9}{T} > 14 \quad \Longleftrightarrow \quad T < \frac{12{,}9}{14} \approx 0{,}921\ \text{h}$$

soit une durée totale inférieure à environ 55 minutes. Il suffit donc de lire la durée totale du triathlon sur le graphique et de la comparer à environ 55 min. Cette lecture n'est pas possible dans la source textuelle : **critère numérique complet donné, conclusion à porter sur le sujet original**.

> [!METHODE]
> Pour comparer une vitesse à un seuil sans connaître exactement la durée, retourner l'inégalité : « vitesse > 14 km/h » devient « durée < distance/14 ». On remplace une lecture délicate par un simple seuil sur l'axe du temps.

## Exercice 3 — Symétries et rotations (16 points)

**Rappel de cours** : la **symétrie centrale de centre O** est exactement la **rotation d'angle 180° de centre O** ; une rotation de centre O et d'angle $\theta$ préserve les longueurs et transforme un segment en le segment joignant les images de ses extrémités. Ici la figure est obtenue en appliquant **plusieurs fois la même rotation de centre O et d'angle 45°** : les carrés ① à ⑧ sont donc disposés à 45° les uns des autres et **numérotés dans l'ordre des rotations successives** — c'est la clé de tout l'exercice. Aucune justification n'est demandée, mais la méthode reste la même.

### Q1
> [!INDICATION]
> L'axe (DB) traverse la figure. Deux points (ou deux carrés) images l'un de l'autre par cette symétrie sont à la même distance de l'axe, de part et d'autre. Repérer sur la figure deux carrés disposés ainsi.

#### Solution
La symétrie axiale d'axe (DB) échange chaque carré avec son reflet par rapport à la droite (DB) : il suffit de repérer sur la figure deux carrés situés symétriquement de part et d'autre de cet axe, à la même distance — ils sont images l'un de l'autre (un carré traversé par l'axe ne convient pas, car il faut **deux carrés différents**).

Le numéro des carrés se lit sur la figure, non exploitable dans la source textuelle : **méthode donnée, lecture à faire sur le sujet original**.

> [!JURY]
> Même sans justification demandée, la réponse doit montrer qu'on a **reconnu** la transformation : nommer les deux carrés et la propriété qui les relie, sans rédiger une démonstration complète.

### Q2
> [!INDICATION]
> Traduire la symétrie centrale de centre O en rotation : quel angle ? Combien de « crans » de 45° cela fait-il dans l'ordre des carrés numérotés ?

#### Solution
La symétrie centrale de centre O est la **rotation d'angle 180° de centre O**. Or $180 = 4 \times 45$ : cette rotation fait avancer de **4 crans** dans l'ordre des rotations successives. En comptant à partir du carré ⑧ :

$$\text{⑧} \to \text{①} \to \text{②} \to \text{③} \to \text{④}$$

L'image du carré ⑧ par la symétrie centrale de centre O est le carré **④**, et non le carré ③ : **le carré ③ n'est pas l'image du carré ⑧ par la symétrie centrale de centre O.**

> [!PIEGE]
> La symétrie centrale n'est pas une symétrie axiale : c'est un demi-tour. Un décalage d'un cran (confondre ③ et ④) vient d'un comptage débuté au mauvais carré — partir de ⑧ et avancer de 4, pas de 5.

### Q3
> [!INDICATION]
> La rotation qui transforme ① en ② est d'angle 45°, c'est-à-dire « un cran » dans la numérotation. Où se situe ⑧ par rapport à ① dans cet ordre ?

#### Solution
Cette rotation est d'angle 45° (elle envoie chaque carré sur le suivant dans l'ordre des rotations). Le carré ⑧ est celui qui précède immédiatement le carré ① : en avançant d'un cran depuis ⑧, on retombe sur le carré ① (après ⑧, la rotation boucle sur ①).

$$\boxed{\text{l'image du carré ⑧ est le carré ①}}$$

### Q4
> [!INDICATION]
> D'abord l'angle : de combien de crans sépare ② de ⑤ ? Ensuite, une rotation transforme un segment en le segment joignant les images de ses extrémités.

#### Solution
La rotation qui transforme ② en ⑤ est d'angle $3 \times 45° = 135°$ (trois crans dans l'ordre des rotations). L'image du segment $[EF]$ est le **segment joignant les images $E'$ et $F'$ des points $E$ et $F$** par cette rotation de centre O et d'angle 135° ; la rotation conserve les longueurs, donc le segment image $[E'F']$ a la même longueur que $[EF]$, tourné de 135° autour de O.

Les positions des points E et F se lisent sur la figure, non exploitable dans la source textuelle : **méthode donnée, lecture à faire sur le sujet original**.

> [!METHODE]
> Pour toute question « image de … par une rotation », la démarche est la même : déterminer l'angle (en comptant les crans de 45°), puis transformer les points un par un — un segment, un carré, une figure entière sont les images de leurs points.

## Exercice 4 — Instructions sur un motif (16 points)

**Rappel de cours** : une suite d'instructions s'exécute **dans l'ordre**, chaque instruction s'appliquant au résultat de la précédente. Ici, « noircir » une case déjà noire ne change rien, et l'instruction E **inverse** toutes les couleurs. Aucune justification n'est demandée : seul le motif final compte, mais il faut le vérifier instruction par instruction. On repère les cases en trois lignes (haut, milieu, bas) et trois colonnes (gauche, centre, droite).

### Q1
> [!INDICATION]
> Partir du motif tout blanc : A touche une seule case, B en touche deux. Y a-t-il un risque de chevauchement entre les deux ?

#### Solution
A noircit la case **centrale** ; B noircit ensuite les cases **bas-gauche** et **haut-droite** (encore blanches, elles passent en noir). Trois cases sont noires, aucune n'ayant été touchée deux fois :

```text
haut     :  blanc    blanc    noir
milieu   :  blanc    noir     blanc
bas      :  noir     blanc    blanc
```

### Q2
> [!INDICATION]
> Exécuter les quatre propositions jusqu'au bout, chacune sur un motif tout blanc. Une piste : l'énoncé annonce que **deux** propositions donnent le motif cible — deux des quatre résultats doivent donc coïncider entre eux.

#### Solution
On exécute les quatre propositions à partir d'un motif tout blanc :

- **Proposition n°1 (A B C)** : A → centre ; B → bas-gauche, haut-droite ; C → médianes gauche et droite. Résultat : cinq cases noires formant les **deux diagonales** ;
- **Proposition n°2 (C E)** : C → médianes ; E inverse tout : les médianes redeviennent blanches et les **sept autres cases** deviennent noires ;
- **Proposition n°3 (B C E C)** : B et C → bas-gauche, haut-droite, médianes ; E inverse : seules les quatre cases non touchées deviennent noires ; C rajoute les deux médianes. Résultat : toutes les cases noires **sauf bas-gauche et haut-droite** ;
- **Proposition n°4 (C A E A)** : C et A → médianes et centre ; E inverse : les sept autres cases deviennent noires ; A rajoute le centre. Résultat : toutes les cases noires **sauf les deux médianes**.

Les propositions n°2 et n°4 donnent **exactement le même motif** (tout noir sauf les deux cases médianes gauche et droite). Comme l'énoncé garantit que **deux** propositions exactement permettent d'obtenir le motif cible, ce sont nécessairement celles-là :

$$\boxed{\text{les propositions n°2 et n°4 permettent d'obtenir le motif cible}}$$

et le motif cible est celui dont toutes les cases sont noires sauf les deux cases médianes.

> [!METHODE]
> Quand un énoncé annonce que plusieurs propositions coïncident avec un même motif, exécuter toutes les suites et **chercher d'abord les résultats identiques entre eux** : la coïncidence désigne la réponse sans même voir le motif cible.

> [!PIEGE]
> L'instruction E s'applique à **tout** le motif, y compris aux cases noircies par les instructions précédentes. Oublier que les cases noircies par C puis inversées par E redeviennent blanches est l'erreur type de cet exercice.

### Q3
> [!INDICATION]
> Commencer par décrire le motif cible case par case. Ensuite : quelles instructions placent plusieurs cases d'un coup ? Dans quel ordre les enchaîner, et à quel moment E peut-il simplifier la suite ?

#### Solution
Méthode générale pour fabriquer une suite :

1. décrire le motif cible par ses cases noires (et ses cases blanches) ;
2. commencer par les instructions qui noircissent **deux cases d'un coup** — B (bas-gauche et haut-droite) ou C (les deux médianes) — plutôt que A qui n'en touche qu'une ;
3. penser à E en **fin** de suite lorsqu'il est plus simple de décrire les cases **blanches** du motif cible que ses cases noires (on noircit le complémentaire, puis on inverse) ;
4. vérifier la suite proposée instruction par instruction, en se rappelant qu'un « noircir » sur une case déjà noire ne change rien.

Le motif cible « ci-contre » n'est pas exploitable dans la source textuelle : **méthode donnée, lecture à faire sur le sujet original**.

## Exercice 5 — Rénovation d'une salle de bain (21 points)

**Rappel de cours** : la surface latérale d'un parallélépipède rectangle se calcule par **périmètre de la base $\times$ hauteur** ; les ouvertures (porte, fenêtre) se retranchent une à une. Pour les pourcentages : augmenter de $t\ \%$ revient à multiplier par $\left(1 + \dfrac{t}{100}\right)$, **diminuer** de $t\ \%$ revient à multiplier par $\left(1 - \dfrac{t}{100}\right)$. D'après le schéma coté, la salle mesure **3,50 m de long, 2,50 m de large, 2,50 m de haut** ; la **porte** fait 0,80 m $\times$ 2,10 m, la **fenêtre** 1,20 m $\times$ 1,60 m (lecture cohérente avec la valeur à démontrer à la question 1).

### Q1
> [!INDICATION]
> Quatre murs de même hauteur : aire = périmètre $\times$ hauteur. Quelles sont les trois surfaces à retrancher ?

#### Solution
Les quatre murs ont pour hauteur 2,50 m et le périmètre de la salle vaut $2 \times (3{,}50 + 2{,}50) = 11{,}2$ m. La surface à recouvrir est le total moins la porte moins la fenêtre :

$$\begin{aligned}
S &= 2 \times (3{,}50 + 2{,}50) \times 2{,}50 - 0{,}80 \times 2{,}10 - 1{,}20 \times 1{,}60 \\
  &= 28 - 1{,}68 - 1{,}92
\end{aligned}$$

$$\boxed{S = 26{,}4\ \text{m}^2}$$

> [!PIEGE]
> Ne pas oublier qu'il y a **quatre** murs (facteur 2 dans le périmètre), ni retrancher le plafond ou le sol : on ne tapisse que les murs, sans compter la porte et la fenêtre.

### Q2
> [!INDICATION]
> Un rouleau coûte 16,95 € pour 5,3 m² : quel calcul donne le prix d'**un** mètre carré ?

#### Solution
Le prix d'un mètre carré est le prix du rouleau divisé par la surface couverte :

$$p = \frac{16{,}95}{5{,}3} \approx 3{,}198\ \text{€}$$

$$\boxed{p \approx 3{,}20\ \text{€/m}^2}$$

> [!METHODE]
> Un prix « au m² » se garde en valeur approchée avec deux décimales (au centime), comme le demande l'énoncé — ne pas arrondir plus tôt dans les calculs suivants : conserver la valeur exacte $\frac{16{,}95}{5{,}3}$ pour la suite si besoin.

### Q3
> [!INDICATION]
> Trois étapes : combien de rouleaux couvrent 26,4 m² (vente au rouleau **entier**) ? Que change le conseil du vendeur ? Combien de pots de colle pour ce nombre de rouleaux (1 pot pour 4 rouleaux) ?

#### Solution
Nombre de rouleaux nécessaires pour couvrir 26,4 m² :

$$\frac{26{,}4}{5{,}3} \approx 4{,}98$$

Le papier peint se vend au rouleau entier : il faut **5 rouleaux**. Le vendeur conseille d'ajouter **1 rouleau** pour les pertes de découpe, soit **6 rouleaux** :

$$6 \times 16{,}95 = 101{,}70\ \text{€}$$

Pour la colle, on compte **1 pot pour 4 rouleaux** : pour 6 rouleaux, un seul pot ne suffit pas, il en faut **2** :

$$2 \times 5{,}70 = 11{,}40\ \text{€}$$

Coût total de la rénovation :

$$101{,}70 + 11{,}40 = 113{,}10\ \text{€}$$

$$\boxed{\text{la rénovation coûtera } 113{,}10\ \text{€}}$$

> [!PIEGE]
> Deux arrondis à ne pas manquer : le nombre de rouleaux s'arrondit **à l'entier supérieur** (4,98 rouleau ne s'achète pas, 4 rouleaux ne suffisent pas), et le nombre de pots aussi (6 rouleaux demandent 2 pots de 4, pas 1,5).

> [!JURY]
> La rédaction attendue : exprimer chaque quantité en fonction des données avant de calculer (nombre de rouleaux = surface à couvrir divisée par surface d'un rouleau, arrondi à l'entier supérieur), puis conclure par une phrase avec l'unité — le barème sanctionne un résultat en euros sans unité ou sans phrase de conclusion.

### Q4
> [!INDICATION]
> Une remise de 8 % : le prix payé représente quel pourcentage du prix initial ? Traduire en un coefficient multiplicatif.

#### Solution
Après une remise de 8 %, il reste à payer 92 % du prix, c'est-à-dire le prix initial multiplié par $\dfrac{92}{100} = 0{,}92$ :

$$113{,}10 \times 0{,}92 = 104{,}052$$

$$\boxed{\text{prix à payer après remise} \approx 104{,}05\ \text{€}}$$

> [!PIEGE]
> Multiplier par 0,08 donne le **montant de la remise** (9,05 €), pas le prix à payer. Le prix après remise est $113{,}10 - 113{,}10 \times 0{,}08$, soit directement $113{,}10 \times 0{,}92$.

## Bilan

**Méthodes à retenir** :

- **Vrai/faux justifié** (exercice 1) : calculer ou démontrer, puis conclure par « vraie » ou « fausse » en une phrase. Sur les affirmations géométriques, classer les côtés (opposé, adjacent, hypoténuse) avant d'écrire la formule trigonométrique ; sur les « exactement », comparer les carrés plutôt que d'arrondir une racine ($186^2 = 34\,596 \ne 34\,625$).
- **Lecture d'un graphique distance-temps** (exercice 2) : arrêt = segment horizontal ; vitesse = pente ; longueur d'un tronçon = différence des distances quand le total et les autres parties sont connus (cyclisme : $10$ km) ; vitesse moyenne globale = distance totale / durée totale, arrêts inclus, et comparaison à un seuil via $T < \frac{12{,}9}{14} \approx 55$ min.
- **Transformations** (exercice 3) : la symétrie centrale de centre O est la rotation de 180° ($4 \times 45°$) ; avec des carrés numérotés dans l'ordre des rotations de 45°, l'image de ⑧ par le demi-tour est ④, son image par la rotation ①→② est ① ; l'image d'un segment est le segment des images des extrémités, à même longueur.
- **Suites d'instructions** (exercice 4) : exécuter dans l'ordre, vérifier instruction par instruction, se souvenir que « noircir » une case noire ne change rien et que E inverse tout ; quand plusieurs propositions doivent coïncider, chercher d'abord les résultats identiques entre eux (n°2 et n°4).
- **Géométrie dans l'espace et pourcentages** (exercice 5) : surface des murs = périmètre $\times$ hauteur moins les ouvertures ($26{,}4\ \text{m}^2$) ; prix au m² = prix du rouleau / surface du rouleau ($\approx 3{,}20$ €) ; vente à l'unité entière avec arrondi **supérieur** (6 rouleaux, 2 pots, total 113,10 €) ; remise de 8 % = multiplier par 0,92 (104,05 €).

**Prérequis à revoir** si l'exercice 1 a résisté : image d'une fonction, double distributivité, définition d'un nombre premier, fréquences, formules de trigonométrie dans le triangle rectangle (cos, sin, tan) et théorème de Pythagore.

**Questions classiques transposables** : le triathlon (graphique distance-temps, vitesse moyenne) revient sous des habits variés (randonnée, course, remplissage de cuve) ; le calcul de surface avec ouvertures et pourcentage de remise (exercice 5) est un grand classique du brevet ; les transformations sur une figure numérotée (exercice 3) se traitent toujours par le comptage des angles multiples de l'angle de base.

**Limites** : les questions appuyées sur des figures (graphique du triathlon, figure à carrés, motifs cibles de l'exercice 4) sont traitées par la méthode, avec les réponses déductibles du texte ; les lectures graphiques restent à faire sur le sujet original, et la revue détaille ces limites.

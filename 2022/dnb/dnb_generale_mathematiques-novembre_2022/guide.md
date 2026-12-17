# DNB Générale — Mathématiques (novembre) 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/889724d5bfbf67eaaf3e6a1655c7f110081c4458#diff-f50e2ec81ed2b9ab5b34d0eec52aba8438de3a473e483db554ec8528b5d35ee1) |

## Présentation du sujet

Cette épreuve du DNB général (22GENMATAS1) dure 2 h et vaut 100 points. La calculatrice en mode examen ou sans mémoire est autorisée. Le sujet comporte cinq exercices indépendants, à traiter dans l’ordre de son choix.

L’exercice 1 rassemble des questions courtes qui demandent de justifier chaque verdict. L’exercice 2 passe de la lecture d’un diagramme aux pourcentages, puis au tableur. L’exercice 3 enchaîne des calculs d’angles et de longueurs. L’exercice 4 est consacré au tracé d’un logo avec Scratch et dispense de justifier les réponses. L’exercice 5 mobilise le comptage, les prix et les volumes autour d’un même montage.

Les affirmations de l’exercice 1 et les pourcentages de l’exercice 2 offrent des points d’entrée rapides. Si un résultat intermédiaire manque, laisser une trace du raisonnement, puis poursuivre avec une autre question. Garder quelques minutes pour vérifier les unités et les arrondis. Les repères Q1 à Q22 suivent l’ordre du sujet, dont les numéros d’origine sont rappelés sous chaque repère.

## Exercice 1 (25 points)

Pour décider si une affirmation est vraie, repérer ce qu’il faut comparer ou calculer. Une affirmation qui porte sur tous les nombres peut être réfutée par un seul contre-exemple.

### Q1

*1) Urnes A et B*

> [!INDICATION]
> Dans chaque urne, comparez le nombre de boules bleues à l’effectif total. Pour l’urne B, commencez par compter toutes les boules.

#### Solution

À l’intérieur de chaque urne, toutes les boules ont la même probabilité d’être tirées. La probabilité de tirer une boule bleue est donc le quotient du nombre de boules bleues par le nombre total de boules.

$$P_A(\text{bleue})=\frac{8}{20}$$

$$P_B(\text{bleue})=\frac{11}{11+14}$$

On obtient $0{,}40$ pour l’urne A et $0{,}44$ pour l’urne B. La probabilité est plus grande dans l’urne B, donc **l’affirmation 1 est vraie**.

### Q2

*2) Médiane*

> [!INDICATION]
> Rangez les neuf valeurs en gardant les répétitions. Cherchez le rang qui laisse autant de valeurs de part et d’autre.

#### Solution

Dans l’ordre croissant, la série est $3,\,7,\,7,\,11,\,12,\,12,\,14,\,14,\,14$.

Lorsque l’effectif $n$ est impair, la médiane est la valeur de rang $\frac{n+1}{2}$ dans la série ordonnée. Ici, quatre valeurs précèdent la cinquième et quatre la suivent. La cinquième valeur est 12.

**L’affirmation 2 est fausse. La médiane vaut 12.**

### Q3

*3) Vitesse moyenne*

> [!INDICATION]
> Pour obtenir une vitesse en kilomètres par heure en divisant la distance par la durée, dans quelle unité faut-il exprimer la durée ?

> [!INDICATION]
> Convertissez la durée en minutes, puis divisez-la par le nombre de minutes dans une heure. Gardez la fraction exacte.

#### Solution

Les 3 h 20 min représentent 200 min. On convertit cette durée en heures en divisant par 60.

$$t=\frac{200}{60}\,\mathrm{h}$$

$$t=\frac{10}{3}\,\mathrm{h}$$

La vitesse moyenne est la distance divisée par la durée.

$$v=\frac{36}{10/3}\,\mathrm{km/h}$$

$$v=10{,}8\,\mathrm{km/h}$$

**L’affirmation 3 est fausse.**

> [!PIEGE]
> La partie décimale d’une durée exprimée en heures représente une fraction d’heure. Par exemple, 0,2 h correspond à 12 min.

### Q4

*4) Images de −1 par les fonctions*

> [!INDICATION]
> Dans l’expression de $f$, remplacez $x$ par $-1$ en gardant les parenthèses autour du nombre négatif.

> [!INDICATION]
> Pour $g$, partez de l’abscisse $-1$, rejoignez la courbe verticalement et reportez le point atteint sur l’axe des ordonnées.

#### Solution

On calcule l’image de $-1$ par $f$.

$$f(-1)=-4\times(-1)-5$$

Le produit vaut 4, d’où

$$f(-1)=-1$$

Pour $g$, le point de la courbe à la verticale de l’abscisse $-1$ est sur la ligne horizontale d’ordonnée $-2$.

$$g(-1)=-2$$

Comme $-1>-2$, **l’affirmation 4 est fausse**.

### Q5

*5) Égalité littérale*

> [!INDICATION]
> Essayez une valeur de $x$ qui simplifie les deux membres de l’égalité. Comparez les valeurs obtenues.

#### Solution

On choisit $x=0$. Le premier membre donne

$$(0+5)^2-4=21$$

Le second membre donne

$$(0+1)(0+9)=9$$

Ce contre-exemple suffit puisque l’énoncé affirme que les valeurs sont égales pour tout $x$. **L’affirmation 5 est fausse.**

On peut aussi reconnaître dans le premier membre une différence de deux carrés. L’identité $a^2-b^2=(a-b)(a+b)$ avec $a=x+5$ et $b=2$ donne

$$(x+5)^2-4=(x+3)(x+7)$$

### Q6

*6) Diagonales du carré*

> [!INDICATION]
> Repérez le triangle formé par une diagonale et deux côtés consécutifs du carré. Quel côté de ce triangle rectangle est opposé à l’angle droit ?

#### Solution

Dans le triangle rectangle, la diagonale est l’hypoténuse. Les deux côtés de l’angle droit mesurent chacun 6 m. D’après le théorème de Pythagore, si $d$ est la longueur de la diagonale,

$$d^2=(6^2+6^2)\,\mathrm{m}^2$$

$$d^2=72\,\mathrm{m}^2$$

On prend la racine carrée positive. Le raisonnement vaut pour chacune des deux diagonales.

$$d=\sqrt{72}\,\mathrm{m}$$

**L’affirmation 6 est vraie.**

## Exercice 2 (20 points)

Une part compare une partie à l’ensemble qui la contient. Un taux d’évolution compare l’écart entre deux valeurs à la valeur de départ. Dans les deux cas, identifier la référence avant de calculer.

### Q7

*1) Production du pays E*

> [!INDICATION]
> Repérez le sommet de la barre du pays E. Prolongez-le horizontalement pour le situer entre deux graduations de l’axe vertical.

#### Solution

Les grandes graduations sont espacées de 5 TWh et chaque intervalle est divisé en cinq. Le sommet de la barre est entre 9 et 10 TWh, à peu près à mi-distance. On lit une production d’**environ 9,5 TWh**.

### Q8

*2 a) Part des pays A et B*

> [!INDICATION]
> Additionnez les productions des pays A et B. Cherchez dans l’énoncé la production de référence pour l’ensemble des 28 pays.

#### Solution

La production cumulée des deux pays s’obtient en additionnant les deux valeurs lues sur le diagramme.

$$P_A+P_B=(47{,}5+23{,}7)\,\mathrm{TWh}$$

$$P_A+P_B=71{,}2\,\mathrm{TWh}$$

On rapporte cette production au total européen de 131,8 TWh. Les deux quantités sont exprimées dans la même unité, qui se simplifie dans le quotient.

$$p=\frac{71{,}2}{131{,}8}$$

$$\boxed{p\approx54\,\%}$$

### Q9

*2 b) Pourcentage d’augmentation*

> [!INDICATION]
> Calculez d’abord le gain en TWh. Pour obtenir le taux d’augmentation, divisez-le par la production de l’année de départ.

#### Solution

La production passe de 122,3 TWh en 2018 à 131,8 TWh en 2019. On note $P_{2018}$ et $P_{2019}$ ces productions, puis on calcule le taux $t$.

$$t=\frac{P_{2019}-P_{2018}}{P_{2018}}$$

$$t=\frac{131{,}8-122{,}3}{122{,}3}$$

L’écart vaut 9,5 TWh. Après la division, on exprime le quotient en pourcentage et on arrondit au dixième de point.

$$\boxed{t\approx7{,}8\,\%}$$

### Q10

*3 a) Productions en hausse chaque année*

> [!INDICATION]
> Sur chaque ligne, effectuez deux comparaisons successives, de B à C puis de C à D.

#### Solution

Les trois lignes ci-dessous donnent des valeurs strictement croissantes.

$$
\begin{array}{lrrr}
\text{Production (TWh)} & 2017 & 2018 & 2019 \\
\hline
\textbf{Éolien} & 24{,}1 & 27{,}8 & 34{,}1 \\
\textbf{Solaire} & 9{,}2 & 10{,}2 & 11{,}6 \\
\textbf{Bioénergies} & 9{,}5 & 9{,}7 & 9{,}9
\end{array}
$$

La production thermique diminue de 53,9 à 39,4 TWh lors du premier passage. Le nucléaire et l’hydraulique reculent lors du second, de 393,2 à 379,5 TWh et de 68,3 à 60 TWh respectivement.

> [!METHODE]
> Pour reconnaître une hausse chaque année, vérifiez aussi les valeurs intermédiaires. La production nucléaire est plus élevée en 2019 qu’en 2017 et a pourtant baissé entre 2018 et 2019.

### Q11

*3 b) Formule à saisir en B9*

> [!INDICATION]
> Repérez la première et la dernière cellule de 2017 à incorporer au total. Utilisez une fonction qui additionne toute cette plage.

#### Solution

Les six productions de 2017 occupent les cellules B3 à B8. La formule à saisir en B9 est **`=SOMME(B3:B8)`**.

Les deux bornes font partie de la plage additionnée. Avec les références relatives de cette formule, une recopie vers la droite décale la colonne en conservant les numéros de ligne. En C9, on obtient `=SOMME(C3:C8)` et en D9, `=SOMME(D3:D8)`.

## Exercice 3 (20 points)

Dans un triangle isocèle, les deux angles à la base sont de même mesure. Dans un triangle rectangle, le sinus d’un angle aigu est le quotient de la longueur du côté opposé par celle de l’hypoténuse. Repérer le sommet de l’angle avant de nommer le côté opposé.

### Q12

*1) Mesure de l’angle $\widehat{DBC}$*

> [!INDICATION]
> Repérez le triangle qui possède deux côtés égaux. Quels sont ses angles à la base ?

> [!INDICATION]
> Servez-vous de l’alignement de A, B et C pour retrouver l’angle en C de ce triangle.

#### Solution

Depuis C, les demi-droites passant par A et par B se superposent. L’angle en C du triangle $DBC$ a donc la mesure donnée pour $\widehat{DCA}$.

$$\widehat{BCD}=30^\circ$$

Le triangle $DBC$ est isocèle en B car $DB=CB$. Les angles en C et en D ont la même mesure.

$$\widehat{BDC}=30^\circ$$

La somme des trois angles vaut $180^\circ$.

$$\widehat{DBC}=180^\circ-30^\circ-30^\circ$$

$$\boxed{\widehat{DBC}=120^\circ}$$

### Q13

*2) Longueur AD*

> [!INDICATION]
> Repérez la cote portée sur la figure et identifiez le côté opposé à l’angle de $30^\circ$.

> [!INDICATION]
> Quel rapport trigonométrique permet de relier ce côté à l’hypoténuse ?

#### Solution

Le triangle $ADC$ est rectangle en D. Le segment $[AC]$, opposé à l’angle droit, est l’hypoténuse cotée à 10 cm. Le segment $[AD]$ est opposé à l’angle en C. On écrit

$$\sin(30^\circ)=\frac{AD}{AC}$$

On isole la longueur cherchée.

$$AD=AC\sin(30^\circ)$$

Comme $\sin(30^\circ)=0{,}5$, la longueur $AD$ est la moitié de 10 cm.

$$\boxed{AD=5\,\mathrm{cm}}$$

### Q14

*3) Longueur DC au millimètre près*

> [!INDICATION]
> Vous connaissez l’hypoténuse et un côté de l’angle droit. Quel théorème permet de calculer le troisième côté ?

> [!INDICATION]
> Convertissez en millimètres avant d’arrondir, ou donnez un résultat au dixième de centimètre.

#### Solution

Le triangle $ADC$ est rectangle en D. D’après le théorème de Pythagore,

$$AC^2=AD^2+DC^2$$

On soustrait le carré du côté connu au carré de l’hypoténuse.

$$DC^2=AC^2-AD^2$$

$$DC^2=(10^2-5^2)\,\mathrm{cm}^2$$

$$DC=\sqrt{75}\,\mathrm{cm}$$

La calculatrice donne environ 86,60 mm. La longueur arrondie au millimètre est **87 mm**, soit 8,7 cm.

### Q15

*4) Nature du triangle ABD*

> [!INDICATION]
> Repérez les deux angles adjacents de part et d’autre de la demi-droite $[BD)$. Utilisez l’angle calculé à la question 1.

> [!INDICATION]
> Dans le triangle rectangle $ADC$, retrouvez l’angle en A, puis complétez les angles de $ABD$.

#### Solution

Comme B est entre A et C, les demi-droites $[BA)$ et $[BC)$ sont opposées. Les angles $\widehat{DBA}$ et $\widehat{DBC}$ sont donc supplémentaires.

$$\widehat{DBA}=180^\circ-120^\circ$$

$$\widehat{DBA}=60^\circ$$

L’angle en A de $ADC$ mesure $60^\circ$, car les deux angles aigus d’un triangle rectangle sont complémentaires. L’angle $\widehat{DAB}$ a la même mesure puisque B est sur $[AC]$. Dans $ABD$,

$$\widehat{ADB}=180^\circ-60^\circ-60^\circ$$

$$\widehat{ADB}=60^\circ$$

Les trois angles ont la même mesure. Les trois côtés qui leur sont opposés ont donc la même longueur, et **le triangle ABD est équilatéral**.

## Exercice 4 (18 points)

Dans Scratch, avancer se fait dans la direction courante du lutin. Tourner modifie cette direction. Pour suivre un tracé, on peut noter après chaque bloc la position de la pointe, sa direction et l’état du stylo.

### Q16

*1) Transformation géométrique*

> [!INDICATION]
> Repérez le point commun aux motifs et observez ce qui change dans leur orientation.

#### Solution

Les motifs sont identiques et régulièrement répartis autour d’un même point. Pour passer de l’un au suivant, on applique **une rotation** centrée sur leur point de départ commun.

### Q17

*2) Choix du bloc Motif*

> [!INDICATION]
> Suivez le tracé à partir du point de départ. Repérez à quel moment commence le losange et de quel côté de l’horizontale il se trouve.

#### Solution

La **proposition 2** commence par une avance de 50 pas avant la boucle. Ce déplacement trace la tige du motif. Le premier déplacement dans la boucle trace le côté horizontal supérieur du losange. Le virage horaire de $40^\circ$ dirige ensuite le stylo vers le bas et la droite, dans le sens du premier côté oblique du motif.

La proposition 1 commence directement à tracer le losange. La proposition 3 dessine la tige, puis ses virages antihoraires placent le losange au-dessus du segment horizontal.

### Q18

*3) Boucle du script principal*

> [!INDICATION]
> Comptez les motifs et reportez-vous à la première instruction du script pour retrouver le point de départ.

> [!INDICATION]
> Partagez un tour complet en autant d’angles égaux qu’il y a de motifs.

#### Solution

Le logo comporte cinq motifs dont les points de départ coïncident avec l’origine. Le bloc `Motif` relève le stylo à la fin du tracé. Le déplacement de retour vers l’origine se fait donc sans laisser de trait. Chaque exécution du bloc `Motif` rend au lutin sa direction de départ puisque les quatre virages du losange totalisent un tour complet.

Pour préparer le tracé suivant, la rotation horaire vaut un cinquième de tour.

$$\frac{360^\circ}{5}=72^\circ$$

La boucle à recopier est

```text
répéter 5 fois
    Motif
    aller à x : 0 y : 0
    tourner ↻ de 72 degrés
```

### Q19

*4) Changement de couleur*

> [!INDICATION]
> Repérez dans le script un emplacement où l’ajout de couleur sera exécuté à chaque passage dans la boucle.

#### Solution

On peut placer le bloc `ajouter 10 à la couleur du stylo` **après l’instruction 6**, avant la rotation et à l’intérieur de la boucle. Après le retour au point de départ, le stylo prend la couleur qui servira au motif suivant.

## Exercice 5 (17 points)

Le dessin du montage permet de compter les pièces à découper. Le volume de terre demandé se calcule avec les dimensions intérieures de la zone à remplir. Le volume d’un pavé droit est le produit de l’aire de sa base par sa hauteur.

### Q20

*1 a) Nombre de planches à acheter*

> [!INDICATION]
> Comparez la hauteur du potager à celle d’une planche, puis comptez les pièces pour les quatre côtés.

> [!INDICATION]
> Déterminez combien de pièces de 1,20 m peuvent être découpées dans une planche de 2,50 m.

#### Solution

Une planche mesure 15 cm de haut et le potager mesure 30 cm de haut. On superpose donc deux pièces sur chacun des quatre côtés. La longueur d’une pièce est de 1,20 m.

$$4\times2=8$$

Deux pièces de 1,20 m occupent 2,40 m. Il reste 0,10 m sur une planche de 2,50 m. Cette chute est trop courte pour une troisième pièce. Chaque planche achetée permet donc d’obtenir deux des huit pièces.

$$\frac{8}{2}=4$$

**Il faut acheter quatre planches.**

### Q21

*1 b) Budget hors terre*

> [!INDICATION]
> Comptez les équerres et les vis à partir du nombre d’angles. Regardez comment les vis sont vendues.

#### Solution

Il faut une équerre à chacun des quatre angles et huit vis par équerre.

$$4\times8=32$$

Un seul lot de 100 vis couvre le besoin. On ajoute son prix à celui des planches et des équerres.

$$
\begin{array}{lrr}
\text{Matériel} & \text{Quantité achetée} & \text{Coût en euros} \\
\hline
\text{Planches} & 4 & 22{,}40 \\
\text{Équerres} & 4 & 11{,}60 \\
\text{Vis} & \text{1 lot de 100} & 5{,}70
\end{array}
$$

$$C=(22{,}40+11{,}60+5{,}70)\,\text{euros}$$

$$\boxed{C=39{,}70\,\text{euros}}$$

### Q22

*2) Quantité de terre*

> [!INDICATION]
> Trouvez la hauteur de terre qui correspond aux deux tiers de la hauteur totale. Utilisez le côté du carré intérieur donné à la fin du sujet.

> [!INDICATION]
> Exprimez le volume de ce pavé droit dans la même unité que le contenu des sacs avant de comparer.

#### Solution

La hauteur minimale de terre vaut deux tiers de 30 cm.

$$h=\frac{2}{3}\times30\,\mathrm{cm}$$

$$h=20\,\mathrm{cm}$$

Le côté $c$ de la base carrée mesure 118 cm. L’aire de cette base vaut $c^2$, donc le volume minimal est

$$V_{\min}=c^2h$$

$$V_{\min}=(118^2\times20)\,\mathrm{cm}^3$$

$$V_{\min}=278\,480\,\mathrm{cm}^3$$

Un décimètre cube représente $10^3$ centimètres cubes. Comme un litre correspond à un décimètre cube, on divise par 1 000 pour obtenir le volume en litres.

$$V_{\min}=278{,}48\,\mathrm{L}$$

$$V_{\text{sacs}}=(7\times40)\,\mathrm{L}$$

$$V_{\text{sacs}}=280\,\mathrm{L}$$

Le volume disponible dépasse le seuil demandé de 1,52 L. **Sept sacs suffisent.**

## Bilan

- En Q3 et Q22, écrire l’unité attendue avant de calculer aide à choisir la conversion. Les heures conviennent à une vitesse en km/h et les litres permettent de comparer le volume de terre à la contenance des sacs.
- En Q8 à Q10, écrire la référence d’un pourcentage et vérifier toutes les années intermédiaires évite les conclusions tirées d’une comparaison incomplète.
- Pour les triangles, savoir nommer l’hypoténuse, repérer deux angles supplémentaires et utiliser les angles à la base d’un triangle isocèle permet de retrouver les preuves de l’exercice 3.
- Les blocs de l’exercice 4 se vérifient en suivant une seule répétition et en notant la position, la direction et l’état du stylo à la fin de celle-ci.

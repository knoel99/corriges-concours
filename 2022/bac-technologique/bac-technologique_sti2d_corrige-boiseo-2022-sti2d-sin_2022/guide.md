# Bac technologique STI2D — Systèmes d’information et numérique 2022 — Boiséo · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/136fb99c78bfd71486fb3f689616140137ad3681#diff-1e7e50ca172d6742b6e50158ae3c2ce1d615ac4b69c17b4c21c30abdbcd029f4) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable du 12 mai 2022 étudie la piscine **Boiséo**, à La Broque. La communauté de communes souhaite faciliter l’apprentissage de la natation. Comment rendre l’équipement accessible, le chauffer et en gérer la fréquentation ?

**Répartition des 4 heures**

| Temps indicatif | Travail demandé | Points |
|---|---|---|
| 2 h 30 | Parties communes 1 et 2, **une seule** des parties 3 et 4, puis 5 et 6 | 12 |
| 1 h 30 | Enseignement spécifique SIN, parties A, B, C et D | 8 |

Les deux options sont corrigées. Pour choisir entre les parties 3 et 4, comparer le DT4 (mécanique des structures) et le DR1 (adressage IPv4 et logique combinatoire).

La difficulté vient des changements de représentation, du plan au calcul de pente, puis du signal aux octets. Les lectures du DT2, du DT6 et du DTS1 sont abordables d’emblée. Réserver quelques minutes à la fin de chaque partie pour contrôler les unités et les documents réponses à rendre.

## Partie commune — Complexe aquatique Boiséo

Les premières questions établissent les besoins des usagers. Après l’étude de l’auvent ou du contrôle d’accès, les parties 5 et 6 portent sur l’énergie nécessaire au fonctionnement du centre.

## Partie 1 — Pourquoi le savoir-nager est-il un enjeu sociétal préoccupant ?

Le DT1 décrit les accidents de l’été 2018. Le DT2 permet de relier cette observation nationale aux besoins locaux.

**Rappel de cours.** Un diagramme d’exigences décompose un besoin général en exigences plus précises. Chaque bloc associe un identifiant à un texte.

### Q1.1

> [!INDICATION]
> Identifier dans la légende la courbe qui compte toutes les noyades accidentelles.

> [!INDICATION]
> Utiliser les dates des vendredis pour situer les sommets de la courbe. Examiner aussi la bande grisée.

#### Solution

On lit les six pics sur la courbe bleue des noyades accidentelles totales. La courbe rouge recense uniquement celles qui ont entraîné un décès.

- **En juillet**, les deux premiers week-ends et le week-end du 14 juillet se détachent. Le plus grand pic dépasse 60 noyades en une journée au début du mois.
- **En août**, le premier week-end correspond à un pic voisin de 60 noyades. Deux autres pics se situent de part et d’autre du 15 août, les deuxième et troisième week-ends.

La zone grisée du graphique repère **la canicule de fin juillet et début août 2018**. Durant cette période, les valeurs restent élevées plusieurs jours de suite.

### Q1.2

> [!INDICATION]
> Chercher le bloc consacré à la communauté de communes. Distinguer le nombre d’habitants de l’effectif visé par l’apprentissage.

#### Solution

Dans le bloc 1.7.2 du DT2, les 26 communes de la vallée de la Bruche comptent 21 338 habitants, dont **3 265 scolaires**.

### Q1.3

> [!INDICATION]
> Suivre la branche « Gestion de l’accès » jusqu’à l’exigence d’affluence.

> [!INDICATION]
> Comparer la capacité lue à la dernière valeur d’une catégorie et à la première de la suivante.

#### Solution

L’exigence 1.7.1.2.1 fixe l’affluence maximale à **700 personnes**. Pour les établissements recevant du public (ERP), la catégorie 3 va de 301 à 700 personnes et la catégorie 2 commence à 701. Le complexe appartient donc à la **3ᵉ catégorie**.

### Q1.4

> [!INDICATION]
> Relever les exigences de premier niveau reliées à « Bassin de vie ».

> [!INDICATION]
> Pour chaque choix, identifier son effet sur les personnes, les dépenses ou le milieu naturel. Une même action peut avoir plusieurs effets.

#### Solution

Les identifiants 1.1 à 1.8 sont les huit branches directes de « Bassin de vie ».

| Dimension | Exigences | Justification |
|---|---|---|
| Sociale | Nager santé (1.1), accessibilité (1.3), gestion de la sécurité (1.8) | Apprendre à nager, accéder aux bassins et pratiquer en sécurité bénéficient aux usagers. |
| Économique | Implantation locale (1.2), gestion de l’énergie (1.5), développement économique (1.7) | La proximité réduit les transports. La sobriété limite les dépenses. L’équipement renforce l’attractivité de la vallée. |
| Environnementale | Enveloppe (1.4), gestion de l’énergie (1.5), respect des normes sanitaires (1.6) | Les exigences portent sur l’insertion dans le paysage, les consommations et la qualité de l’air et de l’eau. |

**L’exigence 1.5 intervient deux fois** car la baisse de consommation économise à la fois des ressources et de l’argent.

### Q1.5

> [!INDICATION]
> Relier les pics du DT1, le risque pour un enfant et le choix de l’implantation du centre.

#### Solution

Les pics se produisent fréquemment les jours de loisirs et pendant les fortes chaleurs. Ces circonstances incitent à se baigner et augmentent ainsi l’exposition au risque. Le graphique ne permet pas de déterminer la cause individuelle de chaque accident.

Un enfant qui ne maîtrise pas la nage peut se trouver en difficulté dès qu’il perd pied. **Apprendre à nager dès la scolarité est donc une priorité de prévention.** En rapprochant les bassins des écoles et collèges, Boiséo réduit les trajets en car et permet d’organiser des séances encadrées et régulières pour les 3 265 scolaires de la vallée.

## Partie 2 — Comment faciliter l’accès des bassins aux personnes à mobilité réduite (P.M.R.) ?

Du parking au pédiluve, on vérifie la signalisation, les dimensions et les seuils imposés à chaque étape du parcours.

**Rappel de cours.** Une échelle de plan est un rapport de longueurs exprimées dans la même unité. Une pente est le rapport du dénivelé à la distance horizontale. Pour comparer ce rapport à un seuil en pourcentage, on le multiplie par 100.

### Q2.1

> [!INDICATION]
> Regarder séparément le revêtement des places et le support situé en bordure du parking.

#### Solution

Le DT3 montre un **pictogramme de personne en fauteuil roulant** peint sur chaque place. C’est la signalisation horizontale.

La signalisation verticale associe **un panneau d’interdiction de stationner** à un **panonceau au pictogramme de fauteuil roulant** qui signale l’exception pour les véhicules autorisés à utiliser ces places adaptées.

### Q2.2

> [!INDICATION]
> Isoler les places de véhicules légers et appliquer le taux minimal du DT3.

> [!INDICATION]
> Pour décider du sens de l’arrondi, vérifier si l’entier inférieur satisfait encore le taux demandé.

#### Solution

On applique le taux minimal de 2 % du DT3 aux 120 places de véhicules légers. Pour un effectif $N$ et un taux $r$, le nombre théorique vaut $rN$.

$$n=0{,}02\times120$$

Le calcul donne 2,4. Deux places représenteraient seulement 1,67 % du total. Trois places en représentent 2,5 %. Le plus petit entier qui convient est donc **3 places adaptées**.

### Q2.3

> [!INDICATION]
> Travailler à l’échelle du plan imprimé, puis convertir les deux mesures en mètres.

> [!INDICATION]
> Calculer d’abord la longueur réelle représentée par 1 mm sur le papier.

#### Solution

À l’échelle 1/180, chaque millimètre du plan représente 180 mm en réalité, soit 0,180 m. Pour une longueur mesurée $d$ en millimètres, la longueur réelle $D$ en mètres se déduit de

$$D=\frac{180d}{1\,000}$$

| Côté | Mesure sur le plan | Dimension réelle en mm | Dimension réelle en m |
|---|---|---|---|
| Longueur | 28 mm | $28\times180$ soit 5 040 | **5,04 m** |
| Largeur | 19 mm | $19\times180$ soit 3 420 | **3,42 m** |

> [!PIEGE]
> Un agrandissement à l’écran modifie la longueur mesurée à la règle. Les mesures en millimètres supposent une impression au format d’origine.

### Q2.4

> [!INDICATION]
> Pour chacun des deux côtés, calculer l’écart entre la dimension obtenue et le minimum du DT3.

#### Solution

Le DT3 demande une longueur minimale de 5,00 m et une largeur minimale de 3,30 m. Les marges obtenues avec les mesures de la Q2.3 sont

$$\Delta L=(5{,}04-5{,}00)\,\mathrm{m}$$

$$\Delta\ell=(3{,}42-3{,}30)\,\mathrm{m}$$

Les marges sont positives, de 4 cm en longueur et de 12 cm en largeur. **Les deux dimensions satisfont donc l’extrait de l’arrêté fourni.** Les trois pictogrammes visibles sur le plan et le panneau complètent la vérification du stationnement.

> [!METHODE]
> La comparaison des surfaces seules ne suffirait pas. Une place très longue pourrait rester trop étroite pour permettre le transfert vers un fauteuil.

### Q2.5

> [!INDICATION]
> Repérer les deux points noirs qui délimitent la zone 3 et lire la cote inscrite entre eux.

> [!INDICATION]
> Distinguer le seuil qui limite la pente et celui qui impose des paliers. Examiner ensuite l’altitude aux deux extrémités de la zone 4.

#### Solution

**Mesure de la pente.** La zone 3 part du bord haut de la zone 2, à 325,18 m, et atteint le bord bas de la zone 4, à 325,62 m. La cote portée sur la rampe est de **9,16 m**.

$$h=z_{\mathrm{haut}}-z_{\mathrm{bas}}$$

$$h=(325{,}62-325{,}18)\,\mathrm{m}$$

Le chemin s’élève donc de 44 cm. Avec les deux longueurs en mètres, la pente en pourcentage vaut

$$p=100\,\frac{h}{L}$$

$$p=100\,\frac{0{,}44}{9{,}16}$$

$$\boxed{p\simeq4{,}8\,\%}$$

**Justification du palier.** La zone 3 respecte la limite de 5 %. Le DT3 exige un palier de repos en haut et en bas de chaque plan incliné, quelle que soit sa longueur. **La zone 4 sert de palier en haut de la zone 3 et en bas de la zone 5.** À partir de 4 % de pente, il faut aussi prévoir un palier tous les 10 m. Les 9,16 m de la zone 3 entre les zones 2 et 4 respectent cet espacement.

Les deux cotes de la zone 4 indiquent 325,62 m. Le palier est horizontal. L’espace d’environ 2 m sur 2 m contient le rectangle minimal de 1,20 m sur 1,40 m.

> [!METHODE]
> Une pente de 4,8 % correspond à une élévation de 4,8 cm par mètre horizontal. Sur un peu plus de 9 m, on retrouve bien environ 44 cm.

### Q2.6

> [!INDICATION]
> Traduire le diamètre en mètres. Quelle distance parcourt une roue lorsqu’un point du pneu revient au contact du sol ?

#### Solution

La longueur indiquée entre les vestiaires et l’accès aux bassins est **4,29 m**. Pour un tour sans glissement, la distance parcourue est le périmètre de la roue.

$$C=\pi D$$

$$C=\pi\times0{,}610\,\mathrm{m}$$

On trouve environ 1,916 m. Deux tours nécessitent donc environ 3,83 m. Il reste près de 46 cm de parcours dans le pédiluve. On peut aussi calculer directement le nombre de tours.

$$n=\frac{L}{\pi D}$$

$$n=\frac{4{,}29}{\pi\times0{,}610}$$

$$\boxed{n\simeq2{,}24\ \text{tours}}$$

**La longueur assure les deux tours demandés.**

> [!PIEGE]
> Les 610 mm correspondent au diamètre. La formule faisant intervenir deux fois le rayon doit donner le même périmètre.

## Partie 3 — Comment protéger les usagers contre les éléments climatiques ?

**Option au choix avec la partie 4.** Le DT4 permet de suivre la charge depuis la couverture de l’auvent jusqu’à la section d’acier qui la supporte.

**Rappel de cours.** Une charge surfacique uniforme multipliée par l’aire chargée donne une force. Une force axiale divisée par la section résistante donne une contrainte normale. Un newton par millimètre carré équivaut à un mégapascal.

### Q3.1

> [!INDICATION]
> Suivre le trajet du poids de la partie de toiture indiquée sur le DT4 jusqu’au sol.

#### Solution

Le poteau **transmet à son appui au sol** les charges qui s’exercent sur la part de toiture délimitée au DT4. Il reprend le poids des éléments de l’auvent et celui de la neige.

### Q3.2

> [!INDICATION]
> Sur le modèle du poteau isolé, repérer la direction des deux forces puis le sens de leurs flèches.

#### Solution

La force exercée au sommet est dirigée vers le bas. La réaction à la base est orientée vers le haut. Leurs droites d’action se confondent avec l’axe du poteau. Ces actions tendent à rapprocher les extrémités. La sollicitation retenue est donc la **compression simple**.

### Q3.3

> [!INDICATION]
> Examiner les unités de $g$, de $s_n$ et de $S$. Comment passer du chargement sur un mètre carré à celui repris par le poteau ?

> [!INDICATION]
> Calculer les deux actions séparément avant d’appliquer à chacune son coefficient.

#### Solution

La charge permanente $g$ et la charge de neige $s_n$ sont exprimées en kN par mètre carré. En les multipliant par la surface $S$, on obtient deux forces en kN.

| Action | Expression | Calcul en kN | Valeur avant arrondi |
|---|---|---|---|
| Permanente | $G=gS$ | $0{,}28\times34{,}76$ | **9,7328 kN** |
| Neige | $S_n=s_nS$ | $0{,}45\times34{,}76$ | **15,642 kN** |

La combinaison pondérée du DT4 donne

$$F=1{,}35G+1{,}5S_n$$

$$F=(1{,}35\times9{,}7328+1{,}5\times15{,}642)\,\mathrm{kN}$$

$$\boxed{F\simeq36{,}6\,\mathrm{kN}}$$

La charge non pondérée est de 25,4 kN environ. Comme les deux coefficients dépassent 1, la force de calcul doit être plus grande.

### Q3.4

> [!INDICATION]
> Relever la force imposée pour cette question. Choisir l’aire qui correspond à la matière du tube.

> [!INDICATION]
> Exprimer le rapport entre la limite élastique et la valeur absolue de la contrainte de service.

#### Solution

Le DT4 donne l’aire de la section du tube, vide intérieur déduit. On convertit les kilonewtons en newtons.

Pour l’effort imposé de 37 kN et la section d’acier de 2 703 mm², la valeur absolue de la contrainte normale est

$$|\sigma|=\frac{F}{A}$$

$$|\sigma|=\frac{37\,000}{2\,703}\,\mathrm{N/mm^2}$$

$$\boxed{|\sigma|\simeq13{,}7\,\mathrm{MPa}}$$

Le coefficient de sécurité vis-à-vis de la limite d’élasticité de l’acier S235 (235 MPa) vaut

$$s=\frac{R_e}{|\sigma|}$$

$$s=\frac{235\times2\,703}{37\,000}$$

$$\boxed{s\simeq17{,}2}$$

**Le tube est correctement dimensionné au regard de la limite élastique** dans le modèle de compression simple retenu.

À la limite d’élasticité, le coefficient vaudrait 1. Ici, la limite de 235 MPa est environ 17 fois la contrainte calculée.

> [!PIEGE]
> Les 34,76 m² désignent la surface de toiture chargée. Seule la section des parois en acier résiste à la compression.

## Partie 4 — Comment contrôler l’accès à la piscine Boiséo ?

**Option au choix avec la partie 3.** Le DR1 comporte un plan d’adressage à compléter puis une table de vérité. Le schéma logique se construit à partir de la même équation que la table.

**Rappel de cours.** Une adresse IPv4 comporte quatre octets. Dans un masque, chaque bit à 1 désigne une position commune aux adresses du même réseau. Dans une expression booléenne, un produit représente ET, une somme représente OU et une barre représente NON.

### Q4.1

> [!INDICATION]
> Comparer les adresses du serveur, du routeur et de la caisse déjà renseignée. Identifier l’octet que l’on peut modifier.

> [!INDICATION]
> Écarter les numéros réservés au réseau et à la diffusion. Vérifier ensuite l’unicité de chaque adresse.

#### Solution

Avec le masque `255.255.255.0`, les clients du DR1 partagent le préfixe `200.128.10` du routeur. Le routeur, le serveur et la caisse 2 occupent respectivement les adresses se terminant par `.1`, `.2` et `.20`. Les terminaisons `.0` et `.255` désignent le réseau et la diffusion.

**Une affectation possible des cinq cases du DR1** est la suivante.

| Client | Adresse IPv4 |
|---|---|
| Poste de gestion 1 | `200.128.10.4` |
| Poste de gestion bassin – piscine | `200.128.10.3` |
| Poste de caisse 1 | `200.128.10.10` |
| Tourniquet 1 | `200.128.10.200` |
| Tourniquet 2 | `200.128.10.210` |

Les cinq derniers octets sont distincts et choisis parmi les numéros libres de 1 à 254.

### Q4.2

> [!INDICATION]
> Compter les combinaisons offertes par les bits d’hôte. Recenser ensuite tous les équipements du schéma, y compris ceux dont l’adresse était fournie.

#### Solution

Le masque laisse un octet, soit huit bits, pour distinguer les équipements. Les 256 combinaisons comprennent le numéro de réseau et l’adresse de diffusion.

$$N_{\mathrm{utilisable}}=2^8-2$$

Il reste 254 adresses utilisables. Les deux postes de gestion, les deux caisses, les deux tourniquets, le routeur et le serveur en occupent huit.

$$N_{\mathrm{disponible}}=254-8$$

$$\boxed{N_{\mathrm{disponible}}=246\ \text{clients supplémentaires}}$$

### Q4.3

> [!INDICATION]
> Reformuler chaque produit entre parenthèses en associant la demande et le sens détecté.

> [!INDICATION]
> Examiner d’abord l’effet de AA. Quand l’alarme reste possible, évaluer séparément les deux produits.

#### Solution

SD et ED indiquent les demandes de sortie et d’entrée. SED et SSD indiquent les sens d’entrée et de sortie détectés. AA représente l’acquittement.

L’alarme signale une sortie demandée avec une entrée détectée ou une entrée demandée avec une sortie détectée. L’acquittement inhibe les deux cas.

$$\mathrm{ALARME}=(\mathrm{SD}\cdot\mathrm{SED}+\mathrm{ED}\cdot\mathrm{SSD})\cdot\overline{\mathrm{AA}}$$

| SD | SED | ED | SSD | AA | ALARME |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | **0** |
| 1 | 1 | 0 | 0 | 0 | **1** |
| 0 | 0 | 1 | 1 | 0 | **1** |
| 0 | 0 | 0 | 0 | 1 | **0** |
| 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 1 | 1 | 0 |

Sur la deuxième ligne, la sortie est demandée mais aucun mouvement dans le sens de l’entrée n’est détecté. Sur la troisième, SED passe à 1. Cette fois le premier produit vaut 1. À la septième ligne, le même contresens est acquitté et l’alarme est coupée.

### Q4.4

> [!INDICATION]
> Construire les deux produits de la parenthèse avant de les réunir. Repérer la seule entrée qui porte une barre dans l’expression.

#### Solution

Le symbole `&` désigne un ET et `≥1` désigne un OU. Le triangle en sortie du bloc `[1]` marque l’inversion, selon le symbole fourni.

Les deux portes ET de gauche détectent les passages à contresens. Le OU réunit les deux défauts. **Le dernier ET reçoit le défaut et l’inverse de l’acquittement.**

```text
      ┌───┐
SD ───┤   │       ┌────┐
      │ & ├───────┤    │
SED ──┤   │       │ ≥1 ├────────┐
      └───┘       │    │        │    ┌───┐
      ┌───┐   ┌───┤    │        └────┤   │
ED ───┤   │   │   └────┘             │ & ├── ALARME
      │ & ├───┘                ┌─────┤   │
SSD ──┤   │                    │     └───┘
      └───┘                    │
AA ───[ 1 ]▷───────────────────┘
```

On peut contrôler le câblage en suivant AA. Quand cette entrée vaut 1, l’inverseur impose un 0 à la dernière porte ET, ce qui reproduit les quatre dernières lignes du DR1.

## Partie 5 — Comment estimer les possibilités de récupération d’énergie solaire sur le toit de la piscine Boiséo et gérer le chauffage des bassins ?

Les cotes et les données climatiques permettent d’estimer l’énergie disponible. Le DR2 décrit la commande de l’appoint.

**Rappel de cours.** Le rendement est la fraction de l’énergie incidente que les panneaux convertissent en chaleur utile.

### Q5.1

> [!INDICATION]
> Repérer les zones colorées du DT5 et relever les deux cotes de chaque terrasse.

#### Solution

Chaque rectangle exploitable a pour aire le produit de sa longueur par sa largeur. On utilise les cotes du DT5.

$$S_1=(10{,}48\times23{,}79)\,\mathrm{m^2}$$

$$S_2=(8{,}25\times15{,}07)\,\mathrm{m^2}$$

On obtient respectivement 249,3192 m² et 124,3275 m². Les rectangles ne se recouvrent pas.

$$S_t=S_1+S_2$$

$$\boxed{S_t\simeq373{,}65\,\mathrm{m^2}}$$

> [!METHODE]
> Conserver les produits non arrondis jusqu’à l’addition. À l’unité la plus proche, le total vaut 374 m².

### Q5.2

> [!INDICATION]
> Sélectionner dans le DT6 la grandeur correspondant à des panneaux horizontaux. Quelle ligne représente une journée moyenne sur l’ensemble de l’année ?

#### Solution

Dans le DT6, la ligne « Annuel » de la colonne « Rayonnement solaire quotidien – horizontal » donne la valeur moyenne à La Broque.

$$\boxed{I=3{,}05\,\mathrm{kWh\,m^{-2}\,jour^{-1}}}$$

> [!PIEGE]
> La colonne est exprimée en kWh par mètre carré et par jour. Lire la ligne annuelle ne transforme pas cette valeur en cumul sur un an.

### Q5.3

> [!INDICATION]
> Lire les deux valeurs numériques données au début de la question. Utiliser les unités pour choisir l’opération.

#### Solution

Chaque mètre carré reçoit ici 3 kWh pendant la journée moyenne. La multiplication par les 350 m² imposés fait disparaître le facteur « par mètre carré ».

$$W_{\mathrm{tq}}=I S_t$$

$$W_{\mathrm{tq}}=3\times350\,\mathrm{kWh/jour}$$

$$\boxed{W_{\mathrm{tq}}=1\,050\,\mathrm{kWh/jour}}$$

### Q5.4

> [!INDICATION]
> Partir de la nouvelle valeur de l’énergie incidente et écrire le rendement comme un rapport d’énergies.

#### Solution

Le rendement d’un panneau thermique se définit par

$$\eta=\frac{W_{\mathrm{psth}}}{W_{\mathrm{tq}}}$$

La question fixe cette fois l’énergie incidente à 1 000 kWh par jour. Le rendement moyen des panneaux est de 80 %.

$$W_{\mathrm{psth}}=\eta W_{\mathrm{tq}}$$

$$W_{\mathrm{psth}}=0{,}80\times1\,000\,\mathrm{kWh/jour}$$

$$\boxed{W_{\mathrm{psth}}=800\,\mathrm{kWh/jour}}$$

Sur les 1 000 kWh reçus, 200 kWh ne sont donc pas récupérés sous forme de chaleur utile.

> [!PIEGE]
> La Q5.4 impose une nouvelle énergie incidente. Reprendre les 1 050 kWh de la Q5.3 donnerait 840 kWh par jour.

### Q5.5

> [!INDICATION]
> Lire le signe de comparaison qui figure déjà dans le losange du DR2. Exprimer la condition en isolant la température du fluide.

> [!INDICATION]
> Tester mentalement le cas où l’écart est exactement égal au seuil.

#### Solution

L’apport solaire est utilisé en permanence. Le fluide est suffisamment chaud pour se passer de l’appoint lorsque sa température dépasse de plus de 50 °C celle de l’eau. Le losange porte donc la condition

$$T_{\mathrm{cps}}>T_b+50\,{}^\circ\mathrm{C}$$

La branche OUI part vers la droite et la branche NON descend. Les deux branches reviennent à la lecture des températures.

```text
Répéter
    Lire Tb
    Lire Tcps
    Si Tcps > Tb + 50 alors
        ChPC ← « ARRÊT »
    Sinon
        ChPC ← « MARCHE »
    Fin si
Fin répéter
```

**À 50 °C d’écart, la pompe à chaleur est en marche.** Le gaz intervient pour la mise en chauffe initiale des bassins.

> [!METHODE]
> Pour vérifier un test strict, prendre une eau à 28 °C. Avec le fluide à 78 °C, l’appoint fonctionne encore. À 79 °C, il s’arrête.

## Partie 6 — Comment optimiser la gestion des énergies pour le chauffage de l’eau des bassins, de l’eau chaude sanitaire et des locaux ?

Le bilan porte maintenant sur l’ensemble des besoins thermiques du centre. Il faut distinguer le maintien en température de la mise en chauffe d’un bassin rempli d’eau froide.

**Rappel de cours.** Une puissance est une énergie transférée par unité de temps. Des kW multipliés par des heures donnent des kWh, des watts multipliés par des secondes donnent des joules.

### Q6.1

> [!INDICATION]
> Revenir à l’exigence 1.5 du DT2. Pour chaque apport, se demander comment il est obtenu et si la ressource se renouvelle à l’échelle humaine.

#### Solution

Une énergie primaire est disponible directement dans la nature. Une énergie secondaire résulte d’une conversion. La distinction renouvelable ou non renouvelable concerne la reconstitution de la ressource.

| Source | Primaire ou secondaire | Caractère renouvelable |
|---|---|---|
| Rayonnement solaire | Primaire | Renouvelable |
| Gaz naturel | Primaire | Non renouvelable |
| Électricité du réseau | Secondaire | Dépend des sources utilisées pour la produire |

**Le caractère renouvelable de l’électricité dépend du mode de production.** Une centrale solaire et une centrale à gaz fournissent toutes deux de l’électricité.

### Q6.2

> [!INDICATION]
> Comparer les apports du point de vue de la ressource et de la facture lorsque les installations sont déjà en place.

#### Solution

**L’apport solaire est prioritaire.** Le rayonnement est renouvelable et disponible sans achat de combustible. Sa valorisation sur le toit réduit l’énergie à acheter pour le chauffage.

Lorsque l’ensoleillement baisse, les autres équipements fournissent le complément.

### Q6.3

> [!INDICATION]
> Repérer les puissances thermiques qui peuvent être délivrées au même moment. Vérifier si la valeur des pompes à chaleur est individuelle ou collective.

#### Solution

Les panneaux, les pompes et la chaudière fonctionnent simultanément. Leurs puissances thermiques s’ajoutent.

$$P_{\max}=P_{\mathrm{sol}}+P_{\mathrm{PAC}}+P_{\text{chaudière}}$$

$$P_{\max}=(45+75+700)\,\mathrm{kW}$$

$$\boxed{P_{\max}=820\,\mathrm{kW}}$$

> [!PIEGE]
> Les 75 kW sont déjà la puissance totale des trois pompes. Compter cette valeur trois fois surestimerait la puissance disponible.

### Q6.4

> [!INDICATION]
> Représenter les 300 kW nécessaires par une barre. Retirer les deux contributions prioritaires.

> [!INDICATION]
> Comparer la contribution restante à la puissance maximale de la chaudière.

#### Solution

La question 5.5 décrit la commande de la pompe à chaleur pour les bassins. Ici, le bilan inclut aussi les besoins des locaux. Les panneaux et les pompes à chaleur fournissent ensemble 120 kW.

$$P_{\mathrm{ch}}=P_{\mathrm{besoin}}-P_{\mathrm{sol}}-P_{\mathrm{PAC}}$$

$$P_{\mathrm{ch}}=(300-45-75)\,\mathrm{kW}$$

$$\boxed{P_{\mathrm{ch}}=180\,\mathrm{kW}}$$

La chaudière peut délivrer jusqu’à 700 kW. Sa marge est la part de cette puissance qui reste mobilisable.

$$P_{\mathrm{marge}}=P_{\text{chaudière}}-P_{\mathrm{ch}}$$

$$P_{\mathrm{marge}}=(700-180)\,\mathrm{kW}$$

$$\boxed{P_{\mathrm{marge}}=520\,\mathrm{kW}}$$

> [!METHODE]
> La différence entre les 820 kW installés et les 300 kW demandés doit donner la même réserve.

### Q6.5

> [!INDICATION]
> Dans l’expression de l’énergie, quelle grandeur est exprimée en kilogrammes ? Quelle variation de température l’eau subit-elle ?

> [!INDICATION]
> Pour convertir en kWh, repartir du nombre de watts dans 1 kW et du nombre de secondes dans 1 h.

#### Solution

**Masse et écart de température.** La masse volumique de l’eau donnée dans l’énoncé est de 1 000 kg par mètre cube.

$$m=\rho V$$

$$m=1\,000\times660\,\mathrm{kg}$$

Il y a donc 660 000 kg d’eau à chauffer. L’écart de température vaut 28 moins 12, soit 16 °C.

**Énergie thermique.** Il faut 4 185 J pour augmenter de 1 °C la température d’un kilogramme d’eau.

$$W_{\mathrm{th}}=m C_p\,(T_f-T_i)$$

$$W_{\mathrm{th}}=660\,000\times4\,185\times16\,\mathrm{J}$$

$$\boxed{W_{\mathrm{th}}=44\,193\,600\,000\,\mathrm{J}}$$

**Conversion.** Un appareil délivrant 1 kW pendant une heure fournit 1 000 joules par seconde pendant 3 600 secondes. Un kilowattheure représente donc 3 600 000 J.

$$W_{\mathrm{th}}=\frac{44\,193\,600\,000}{3\,600\,000}\,\mathrm{kWh}$$

$$\boxed{W_{\mathrm{th}}=12\,276\,\mathrm{kWh}}$$

### Q6.6

> [!INDICATION]
> Retenir la puissance effectivement affectée au réchauffage de l’eau. Choisir l’unité d’énergie qui permet d’obtenir directement des heures.

> [!INDICATION]
> Comparer la durée obtenue à une journée et la puissance sollicitée à la marge de la Q6.4.

#### Solution

À puissance constante, l’énergie fournie est le produit $W=Pt$. Avec les 500 kW disponibles pour chauffer l’eau, on obtient

$$t=\frac{W_{\mathrm{th}}}{P_{\mathrm{disponible}}}$$

$$t=\frac{12\,276}{500}\,\mathrm{h}$$

$$\boxed{t=24{,}552\,\mathrm{h}}$$

La fraction d’heure correspond à $0{,}552\times60$ minutes, soit 33 minutes environ. **La mise en chauffe dure un peu plus d’une journée, environ 24 h 33 min.**

La chaudière de 700 kW garde 520 kW de réserve en régime nominal. Elle peut affecter 500 kW à la mise en chauffe et conserver 20 kW de marge. Les bassins peuvent ainsi rouvrir rapidement après remplissage.

## Enseignement spécifique — Systèmes d’information et numérique

Les parties A et B suivent la température du capteur jusqu’à l’écran. Les parties C et D étudient l’identification et le comptage des usagers.

## Partie A — Comment mesurer la température de l’eau des bassins ?

Pour exploiter la mesure du DS18B20, il faut vérifier ses caractéristiques, le câbler et décoder sa sortie.

**Rappel de cours.** L’étendue de mesure indique les températures accessibles. La précision concerne l’erreur de mesure. La résolution indique le plus petit écart discernable. Ces trois caractéristiques se vérifient séparément.

### QA.1

> [!INDICATION]
> Construire un tableau avec une ligne par exigence. Rechercher pour chacune la limite garantie par le constructeur.

> [!INDICATION]
> Comparer la plage d’utilisation à celle où le constructeur garantit la précision. Pour la durée, retenir le cas le plus lent documenté.

#### Solution

| Critère | Donnée du DTS1 | Vérification |
|---|---|---|
| Alimentation | « de 3,0 V à 5,5 V » | Les 5 V prévus sont admis. |
| Étendue de mesure | « Mesure des températures de -55°C à +125°C. » | Toute la plage de 5 à 60 °C est couverte. |
| Précision | « Précision ±0,5°C de -10°C à +85°C » | La précision exigée est garantie de 5 à 60 °C. |
| Durée de conversion | « Convertit la température 12 bits en mot numérique en 750 ms (max.) » | Même à 12 bits, la durée reste inférieure à 1 s. |

**Le capteur convient à la mesure de la température de l’eau.**

La zone de précision garantie est plus étroite que la plage de mesure. Elle couvre néanmoins tout l’intervalle demandé.

### QA.2

> [!INDICATION]
> Identifier le boîtier à trois pattes sur le DTS1. Repérer d’abord l’alimentation et la masse.

> [!INDICATION]
> Suivre le fil de données entre le capteur et l’unité. Repérer les deux nœuds auxquels est raccordée la résistance.

#### Solution

| Broche du DS18B20 | Raccordement à l’unité de traitement |
|---|---|
| 1 – GND | Masse commune GND |
| 2 – DQ | Entrée/sortie `I-O_03` |
| 3 – VDD | Alimentation +5 V |

**Une résistance de rappel de 4,7 kΩ relie la ligne DQ au +5 V.** La liaison de données est directe entre DQ et `I-O_03`.

```text
Unité de traitement                   DS18B20
+5 V ──────────┬────────────────────── VDD (3)
               │
           [4,7 kΩ]
               │
I-O_03 ────────┴────────────────────── DQ  (2)
GND ────────────────────────────────── GND (1)
```

> [!PIEGE]
> Une résistance en série sur le trajet des données ne jouerait pas son rôle de rappel. Elle doit maintenir DQ à l’état haut quand aucun des deux appareils ne commande la ligne.

### QA.3

> [!INDICATION]
> Se servir de la ligne du DTS1 correspondant à un demi-degré pour retrouver le facteur de conversion.

> [!INDICATION]
> Regrouper les 16 bits par paquets de quatre. Chaque paquet donne un chiffre hexadécimal, y compris les zéros de tête.

#### Solution

Le DTS1 associe +0,5 °C à `0008`, soit huit unités numériques. Il y a donc seize unités numériques par degré. Sur la plage positive étudiée, le codage et le décodage utilisent les relations

$$N=16T$$

$$T=\frac{N}{16}$$

**Première ligne.** Dans `01F8`, `F` vaut 15. Les chiffres successifs ont pour poids 4 096, 256, 16 et 1.

$$N=1\times256+15\times16+8$$

On lit 504 unités, soit **31,5 °C**. Les quatre chiffres donnent les groupes `0000`, `0001`, `1111` et `1000`.

**Deuxième ligne.** Pour **27 °C**, le code vaut $27\times16$, soit 432. Ce nombre contient une fois 256 et onze fois 16. Onze s’écrit `B` en hexadécimal, ce qui donne `01B0`.

**Troisième ligne.** Les quatre groupes binaires donnent `0168`. Le mot vaut $256+6\times16+8$, soit 360. La division par 16 donne **22,5 °C**.

| Température | `data[1]` en binaire | `data[0]` en binaire | Mot hexadécimal |
|---|---|---|---|
| +31,5 °C | `0000 0001` | `1111 1000` | `01 F8` |
| +27 °C | `0000 0001` | `1011 0000` | `01 B0` |
| +22,5 °C | `0000 0001` | `0110 1000` | `01 68` |

> [!PIEGE]
> La configuration à 9 bits fournit des pas de 0,5 °C. Dans le mot de 16 bits, le dernier groupe `1000` code huit seizièmes, donc un demi-degré.

### QA.4

> [!INDICATION]
> Repérer dans le DTS1 la commande qui démarre la mesure et celle qui transfère le résultat.

> [!INDICATION]
> Reconstituer le mot à partir des deux octets avant de le diviser par le facteur de la QA.3.

#### Solution

La commande `Convert T` (`44h`) démarre la mesure. L’attente de 1 s couvre les 750 ms du cas le plus lent. `Read Scratchpad` (`BEh`) déclenche la lecture.

L’octet de poids faible $L$ arrive en premier dans `data[0]`, puis l’octet de poids fort $H$ dans `data[1]`. Pour les températures positives du bassin, on reconstitue le mot et on le divise par 16.

$$N=256H+L$$

$$T=\frac{256H+L}{16}$$

```text
Répéter
    Envoyer 44h
    Attendre 1 s
    Envoyer BEh
    Lire data[0] puis data[1]
    Température ← 16 × data[1] + data[0] / 16,0
    Afficher Température
Fin répéter
```

Avec `01 F8`, on obtient $16+248/16$, soit **31,5 °C** comme dans le tableau.

> [!PIEGE]
> Une division entière de 248 par 16 ferait perdre le demi-degré. Pour une mesure négative, il faudrait aussi interpréter le mot en complément à deux.

## Partie B — Comment transmettre la valeur de la température sur l’écran d’affichage de la piscine via le réseau informatique local ?

Le DRS2 présente deux captures. La première sert à lire les adresses d’une requête. La seconde contient un fragment de page HTML.

**Rappel de cours.** Chaque ligne contient seize octets aux colonnes 0 à F. La position d’un octet est la somme de l’adresse de début de ligne et du numéro de colonne, tous deux en hexadécimal.

### QB.1

> [!INDICATION]
> Utiliser le DTS2 pour repérer les positions des champs puis lire leurs contenus dans le DRS2.

> [!INDICATION]
> Observer l’ordre des deux adresses MAC et celui des deux adresses IP. Convertir séparément chaque octet des adresses IP en décimal.

#### Solution

Dans la requête du DRS2, l’adresse MAC de destination occupe les octets `00` à `05` et celle de la source les octets `06` à `0B`. L’adresse IP source se lit de `1A` à `1D` et celle de destination de `1E` à `21`. Les positions sont en hexadécimal.

| Rôle | Adresse MAC | Octets IP en hexadécimal | Adresse IPv4 |
|---|---|---|---|
| Source, poste de gestion bassin – piscine | `E8 9A 8F 61 84 BD` | `C8 80 0A 33` | **200.128.10.51** |
| Destination, unité de traitement du capteur | `00 50 C2 3E 71 93` | `C8 80 0A 64` | **200.128.10.100** |

L’adresse du poste est ici celle relevée dans le paquet, indépendamment de la proposition de la Q4.1.

Par exemple, `C8` vaut $12\times16+8$, soit 200. Les octets `80` et `0A` valent 128 et 10. Pour les derniers octets, `33` vaut $3\times16+3$, soit 51, tandis que `64` vaut $6\times16+4$, soit 100.

> [!PIEGE]
> La trame commence par la MAC de destination. Dans l’en-tête IPv4, l’adresse source précède celle de destination. Cette dernière se prolonge sur la ligne `0020`.

### QB.2

> [!INDICATION]
> Apparier chaque requête avec sa réponse immédiate. Dans quelle unité sont affichés les horodatages ?

#### Solution

Pour des horodatages en secondes, la durée d’un aller-retour en millisecondes est donnée par

$$\Delta t_{\mathrm{ms}}=1\,000\,(t_{\text{réponse}}-t_{\text{demande}})$$

| Échange | Demande (s) | Réponse (s) | Durée (ms) |
|---|---|---|---|
| 1 | 30,337888 | 30,341651 | 3,763 |
| 2 | 31,338833 | 31,342251 | 3,418 |
| 3 | 32,340860 | 32,344057 | 3,197 |
| 4 | 33,342951 | 33,346833 | 3,882 |

Le maximum vaut 3,882 ms. **Les quatre durées sont strictement inférieures à 10 ms.**

Pour le premier aller-retour, la soustraction donne 0,003763 s avant conversion.

> [!PIEGE]
> L’intervalle d’environ une seconde entre deux requêtes successives correspond à la cadence des envois. Pour mesurer le délai de réponse, soustraire les dates des lignes `request` et `reply` de la même paire.

### QB.3

> [!INDICATION]
> Repérer la ligne qui contient la première position indiquée dans l’énoncé. Quelle case vient immédiatement après la colonne F ?

#### Solution

| Ligne du DRS2 | Colonnes à entourer | Positions | Octets |
|---|---|---|---|
| `0180` | `F` | `018F` | **`2B`** |
| `0190` | `0` à `3` | `0190` à `0193` | **`32 36 2E 30`** |

**Les deux bornes sont incluses.** Le signe occupe le premier octet. Les quatre suivants décrivent la valeur numérique avec son séparateur décimal.

### QB.4

> [!INDICATION]
> Consulter la table ASCII octet par octet et concaténer les caractères dans l’ordre de lecture.

#### Solution

Chaque octet code un caractère. Ainsi, l’octet `32` représente le chiffre `2`.

| Position | `018F` | `0190` | `0191` | `0192` | `0193` |
|---|---|---|---|---|---|
| Octet | `2B` | `32` | `36` | `2E` | `30` |
| Caractère ASCII | `+` | `2` | `6` | `.` | `0` |

La chaîne `+26.0` correspond, sur la plage demandée, à **+26,0 °C**.

La cellule HTML capturée contient toutefois `+26.06 &deg;C`. Le dernier chiffre est codé par l’octet `36` à la position `0194`, au-delà de la plage indiquée dans l’énoncé.

> [!PIEGE]
> La conversion en degrés a déjà eu lieu avant la construction de la page. On décode ici le texte qui écrit le nombre.

## Partie C — Comment contrôler l’accès à la piscine à l’aide de cartes RFID ?

**Rappel de cours.** Avec $n$ bits indépendants, on forme $2^n$ mots binaires. L’ordre temporel d’envoi des bits dépend de la liaison. Par convention, l’écriture d’un nombre place le bit de poids fort à gauche.

### QC.1

> [!INDICATION]
> Combien de bits contient un identifiant complet ? Comparer le nombre de mots possibles aux deux effectifs de l’énoncé.

#### Solution

Quatre octets de huit bits forment un mot de 32 bits. Chaque octet a $2^8$ valeurs possibles.

On multiplie les nombres de possibilités des quatre octets.

$$N=256^4$$

$$\boxed{N=4\,294\,967\,296\ \text{combinaisons}}$$

Même en réservant 550 identifiants distincts en plus des 10 000 abonnements, il suffirait de 10 550 codes. **La capacité d’identification est suffisante.**

Le besoin réel peut être moindre, puisqu’un abonné peut faire partie des 550 personnes présentes.

### QC.2

> [!INDICATION]
> Repérer le bit de départ sur l’oscillogramme. Échantillonner ensuite au milieu de chacun des huit intervalles de données.

> [!INDICATION]
> Vérifier dans le DTS3 quel poids possède le premier bit reçu. Réécrire l’octet dans l’ordre habituel avant de le comparer à l’identifiant.

#### Solution

Les cases 2 à 9 portent les données. On écarte le départ, la parité et l’arrêt. Le DTS3 indique que la première donnée est le bit de poids faible.

| Ordre d’arrivée | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Poids | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 |
| Niveau lu | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 |

Du poids fort au poids faible, on écrit **`0011 1101`**. Le premier groupe vaut 3 et le second 13, soit D. On reconnaît **`3D`, le deuxième octet de `2A 3D 8D D7`**.

> [!METHODE]
> Vérifier en additionnant les poids des bits à 1. Le total de 1, 4, 8, 16 et 32 vaut 61, comme $3\times16+13$.

## Partie D — Comment comptabiliser et gérer les entrées et sorties de la piscine ?

Le codeur du tourniquet permet de distinguer une entrée d’une sortie, puis d’actualiser l’effectif.

**Rappel de cours.** Deux signaux en quadrature sont décalés d’un quart de période. Changer de sens de rotation inverse l’ordre de leurs fronts.

### QD.1

> [!INDICATION]
> Sur le tracé d’entrée, regarder quelle voie monte la première. Inverser cet ordre pour la sortie.

> [!INDICATION]
> Partager chaque période en quatre intervalles égaux. Placer les transitions de B à mi-chemin entre deux transitions successives de A.

#### Solution

En entrée, B monte avant A. On inverse cet ordre pour tracer la sortie.

En sortie, **la voie B est en retard d’un quart de période sur la voie A**. On note $T$ la période et on numérote les intervalles de durée $T/4$ à partir du bord gauche du DRS3.

```text
Intervalle 0  1  2  3  4  5  6  7  8  9 10 11 12 13
Voie A  1       ┌─────┐     ┌─────┐     ┌─────┐
        0 ──────┘     └─────┘     └─────┘     └─────

Voie B  1 ───┐     ┌─────┐     ┌─────┐     ┌─────┐
        0    └─────┘     └─────┘     └─────┘     └──
```

La voie B est au niveau haut pendant les intervalles 0, 3, 4, 7, 8, 11 et 12. Elle vaut 0 à chaque front montant de A et 1 à chaque front descendant de A.

### QD.2

> [!INDICATION]
> Identifier l’événement qui déclenche le comptage, puis l’entrée à lire au moment de cet événement.

> [!INDICATION]
> Tester le programme avec un front montant de A dans chaque sens de passage. Quelle opération doit être faite dans chaque branche ?

#### Solution

Déclencher le comptage sur un front évite de compter plusieurs fois le même niveau haut de A.

La voie A sur la broche 2 déclenche l’interruption sur front montant. L’état de B sur la broche 3 distingue les deux sens. **B à 1 ajoute une personne, B à 0 en retire une.**

```cpp
const int VoieA = 2;
const int VoieB = 3;
volatile int Personnes = 0;

void FrontMontantVoieA() {
    int etat = digitalRead(VoieB);
    if (etat == HIGH) {
        Personnes = Personnes + 1;
    } else {
        Personnes = Personnes - 1;
    }
}

void setup() {
    pinMode(VoieA, INPUT);
    pinMode(VoieB, INPUT);
    attachInterrupt(digitalPinToInterrupt(VoieA),
                    FrontMontantVoieA, RISING);
}

void loop() {
    // Le comptage se fait sur interruption.
}
```

Chaque rotation de 120° produit un seul front montant de A et compte donc un seul passage.

Dans ce programme Arduino, `INPUT` configure une entrée, `RISING` sélectionne le front montant et `HIGH` représente le niveau logique haut. La variable `Personnes` est initialisée pour une piscine vide et déclarée `volatile` car une interruption la modifie.

> [!METHODE]
> Partir d’un effectif de 12. Un front montant de A avec B à 1 doit produire 13. Au front montant suivant, si B est à 0, on doit retrouver 12.

### QD.3

> [!INDICATION]
> Distinguer ce qu’il faut afficher et ce qu’il faut faire après la lecture du compteur.

> [!INDICATION]
> Choisir le sens du test en vérifiant le comportement à la dernière place libre, puis juste après son occupation.

#### Solution

Le seuil de gestion des entrées est de **550 personnes**. Le test est réévalué après chaque mise à jour du nombre de présents.

```text
Répéter
    Lire Personnes
    Si Personnes ≥ 550 alors
        Afficher « COMPLET »
        Refuser les admissions
    Sinon
        Afficher Personnes
        Autoriser les admissions
    Fin si
Fin répéter
```

| Valeur lue | Affichage | Action |
|---|---|---|
| 549 | `549` | Autoriser l’admission |
| 550 | `COMPLET` | Refuser l’admission |
| 549 après une sortie | `549` | Autoriser à nouveau l’admission |

> [!PIEGE]
> Les 700 personnes de la Q1.3 servent au classement ERP. Ici, un test strictement supérieur à 550 laisserait entrer une personne de trop.

## Bilan

- **Vérifier les données.** Pour la rampe, utiliser la cote du plan. Pour les calculs solaires, reprendre les valeurs propres à chaque question.
- **Contrôler l’ordre de grandeur.** En 24 h à 500 kW, on fournit 12 000 kWh, un peu moins que les 12 276 kWh nécessaires.
- **Identifier le codage.** Le capteur transmet une mesure en seizièmes de degré, la page HTML des caractères ASCII et la carte RFID des bits de poids croissant.

Pour s’entraîner, refaire le tableau de la QA.3 dans les deux sens, puis reconstruire la voie B pour une entrée et une sortie. Vérifier chaque tracé avec le programme de la QD.2.

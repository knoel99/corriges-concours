# Bac technologique STI2D — 2023-EE - Solar île d'Or 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3627a23d15541a39cf14a65a2e6b1ae717b15d8a#diff-5b641a2a55d600dba8d71c3c40ae35478233a6eadab6fa2d524ffce1fe7ce6c0) |

## Présentation du sujet

Cet oral de contrôle d'ingénierie, innovation et développement durable (2023-20-EE) dure 20 minutes, après une heure de préparation. Les dix premières minutes d'interrogation sont consacrées à l'exposé des conclusions. La calculatrice est autorisée. Le cas étudié est celui d'une tour de l'île d'Or, à Saint-Raphaël, isolée du réseau électrique et occupée pendant trois mois, de juin à août. Le projet prévoit une production locale d'électricité et d'eau chaude sanitaire.

Les questions communes demandent de lire un diagramme d'exigences, d'exploiter une chaîne d'acquisition et de transmission, puis de comparer des matériaux à partir de leurs impacts. Les questions d'Énergies et environnement relient le choix de la source d'énergie aux cartes du site, puis vérifient que la surface du préau permet de couvrir les besoins électriques.

Pendant la préparation, traiter les lectures directes de Q2, Q5 et Q8, puis poser les bilans de Q7 et Q9 avec leurs unités. La lecture de Q4 demande davantage d'attention, car il faut repérer le début des données utiles. Pour l'exposé, faire apparaître le mois qui fixe le dimensionnement et expliquer ce que la comparaison finale permet de valider.

## Partie relative aux enseignements communs

Dans un diagramme d'exigences, le libellé et l'identifiant servent à retrouver le besoin, tandis qu'un lien « satisfy » désigne une solution qui y répond. Dans la chaîne de mesure, le diviseur adapte la tension d'entrée, le convertisseur analogique-numérique (CAN) associe un code à cette tension et la liaison série transmet les bits de ce code.

### Q1

> [!INDICATION]
> Dans le DTR1, suivre les branches « Préau », « Production d'Énergie » et « Eau Sanitaire ». Relever les exigences qui portent sur le site, les matériaux et l'utilisation des ressources.

#### Solution

Pour le préau, les exigences **Structure** (3.1), **Architecture** (3.2) et **Intégration** (3.2.1) imposent d'utiliser des matériaux écologiques, d'intégrer la structure dans le paysage et de la rendre invisible depuis la mer. Le bois figure comme solution pour la structure.

En exploitation, l'habitation doit mettre à disposition de l'énergie verte (1), maîtriser sa consommation énergétique (1.1) et produire de l'eau chaude sanitaire solaire sans consommation d'électricité pour cette production (1.1.1.1.1). Les exigences **Gestion de l'eau** (2.1) et **Autonomie hydrique** (2.2) demandent de limiter la consommation d'eau et de stocker l'eau de pluie.

### Q2

> [!INDICATION]
> Repérer les deux exigences liées au préau qui fournissent les données d'orientation et de dimensions. Utiliser l'aire d'un rectangle pour la surface du plan incliné.

#### Solution

L'exigence 3.4 spécifie **une orientation vers le sud et une inclinaison de 20° par rapport à l'horizontale**. L'exigence 3.3 indique une longueur $L$ de 6 m et une largeur $\ell$ de 5 m. Ces dimensions donnent la surface à recouvrir par les panneaux dans le plan du préau.

$$
S = L\ell
$$

$$
\boxed{S = 30\ \mathrm{m^2}}
$$

> [!METHODE]
> Donner le point cardinal et l'inclinaison en degrés. Ces deux informations décrivent le plan et permettent de retrouver la simulation correspondante dans le DTR8.

### Q3

> [!INDICATION]
> Suivre le signal de la batterie jusqu'à l'entrée CH2 du MCP3208 dans le DTR2. Quelle tension arrive au CAN après le diviseur et quelle référence est branchée sur VREF ?

> [!INDICATION]
> Appliquer la formule au signal d'entrée du CAN. Une conversion en hexadécimal facilite ensuite l'écriture sur douze bits, par groupes de quatre.

#### Solution

Le diviseur $K_1$ adapte la plage de tension à l'entrée analogique du CAN. Il impose la relation

$$
V_{\mathrm{in}} = \frac{V_{\mathrm{bat}}}{10}
$$

$$
V_{\mathrm{in}} = 4{,}725\ \mathrm{V}
$$

Le DTR2 donne une tension de référence de 5 V. Un CAN de douze bits dispose de $2^{12}$ codes. La formule donnée conduit à

$$
N_{\mathrm{calc}} = \frac{2^{12} V_{\mathrm{in}}}{V_{\mathrm{ref}}}
$$

$$
N_{\mathrm{calc}} = 3\,870{,}72
$$

Le code doit être entier. En prenant l'entier le plus proche, on obtient 3 871. Sa décomposition en puissances de 16 est

$$
3\,871 = 15\times 16^2 + 1\times 16 + 15
$$

Le code hexadécimal **F1F** se lit en binaire en remplaçant chaque F par **1111** et le 1 central par **0001**.

$$
\boxed{N = (\mathtt{111100011111})_2}
$$

> [!PIEGE]
> Le CAN reçoit la tension en sortie de $K_1$. Comparer cette tension à la référence constitue un contrôle de cohérence avant la conversion. Ici elle est légèrement inférieure à 5 V, donc le code se trouve près du haut de la plage.

### Q4

> [!INDICATION]
> Commencer par repérer le niveau actif de CS et la commande Start sur DIN. Utiliser le DTR3 pour retrouver le bit qui précède immédiatement les données.

> [!INDICATION]
> Reporter les fronts montants de CLK sur DOUT. Relever douze niveaux à partir du premier bit utile, dans l'ordre des poids indiqué par le DTR3.

#### Solution

CS sélectionne le convertisseur au niveau bas. À partir du début de cette sélection, les cinq premiers fronts montants de CLK précèdent la commande Start, lue sur le 6e front. Les quatre bits qui la suivent sont SGL/DIFF, $D_2$, $D_1$ et $D_0$. Les trois bits de voie forment **010**, ce qui sélectionne CH2, l'entrée de mesure dans le DTR2.

D'après le DTR3, la conversion fournit sur DOUT un bit nul suivi des douze bits de $B_{11}$ à $B_0$, poids fort en premier. Dans le DTR4, le bit nul est au 12e front montant. Les fronts 13 à 24 donnent les données suivantes.

| Front montant | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bit | $B_{11}$ | $B_{10}$ | $B_9$ | $B_8$ | $B_7$ | $B_6$ | $B_5$ | $B_4$ | $B_3$ | $B_2$ | $B_1$ | $B_0$ |
| DOUT | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |

$$
\boxed{N_{\mathrm{bat}} = (\mathtt{100011101001})_2}
$$

Ce mot vaut 2 281 en décimal. En inversant la formule de Q3 avec la référence de 5 V du DTR2, on estime la tension à l'entrée du CAN.

$$
V_{\mathrm{in}} \approx \frac{2\,281}{4\,096}\times 5\ \mathrm{V}
$$

On trouve environ 2,784 V à l'entrée du CAN. Avant le diviseur par dix, la tension des batteries est donc d'environ **27,84 V**. La trame simulée du DTR4 ne correspond pas aux 47,25 V de Q3.

> [!METHODE]
> Pour lire une trame SPI, compter les fronts d'horloge échantillonnés et annoter les positions des bits. Une ligne peut rester haute ou basse pendant plusieurs coups d'horloge et représenter plusieurs bits identiques.

### Q5

> [!INDICATION]
> Vérifier quelle ligne fournit les valeurs les plus faibles dans chacune des deux colonnes d'impact. Pour le critère supplémentaire, penser à une autre étape du cycle de vie.

#### Solution

Le DTR5 donne les impacts pour la fabrication d'un poteau dans chacun des matériaux proposés.

| Matériau | Bilan de CO₂ (kg) | Énergie de fabrication (MJ) |
| --- | ---: | ---: |
| Bois | −1,32 | 183,13 |
| Aluminium | 225,1 | 2 727 |
| Acier galvanisé | 87,42 | 991,4 |

**Le bois minimise à la fois le bilan de CO₂ et l'énergie de fabrication pour un poteau.** Le bilan négatif est la valeur nette fournie par le DTR5 dans le périmètre étudié. La **possibilité de réemploi en fin de vie** mérite aussi d'être prise en compte. Un poteau réemployé peut éviter une nouvelle fabrication.

> [!METHODE]
> Comparer des produits qui remplissent le même service. Ici la base du tableau est un poteau fini. Les trois masses renseignent les pièces mais les deux indicateurs sont déjà calculés pour une pièce.

## Partie relative à l'enseignement spécifique

Une puissance multipliée par une durée donne une énergie. Le produit d'une irradiation quotidienne par une surface donne l'énergie solaire reçue par jour, puis le rendement photovoltaïque donne la fraction convertie en électricité. Le bilan final compare des énergies rapportées à la même durée.

### Q6

> [!INDICATION]
> Localiser les deux îles sur chaque carte. Sur le DTR6, repérer les valeurs des courbes côtières voisines. Sur le DTR7, lire la légende dans la colonne encadrée pour le littoral.

> [!INDICATION]
> Pour chaque ressource, faire une comparaison entre les deux sites. Associer ensuite chaque technique à la ressource locale qu'elle utilise.

#### Solution

Le DTR6 donne la carte de l'énergie solaire moyenne reçue par mètre carré et par jour. L'île Noire se trouve au voisinage de la courbe 3,6 au nord de la Bretagne. L'île d'Or se trouve sur la côte méditerranéenne, près des courbes 5,0 et 5,2. Les ordres de grandeur sont donc d'environ $3{,}6\ \mathrm{kWh\,m^{-2}\,j^{-1}}$ à l'île Noire et de 5,0 à $5{,}2\ \mathrm{kWh\,m^{-2}\,j^{-1}}$ à l'île d'Or.

Le DTR7 donne des classes de vent à 50 m au-dessus du sol. Les deux îles étant proches du littoral, la colonne « At a sea coast » est celle à utiliser. Le repère de l'île d'Or est en mer, devant le secteur de la zone 3 et près de la limite de la zone 4.

| Repère côtier | Classe du DTR7 | Vitesse du vent (m/s) | Ressource éolienne ($\mathrm{W\,m^{-2}}$) |
| --- | --- | --- | --- |
| Île Noire | Zone 2 | 7,0 à 8,5 | 400 à 700 |
| Île d'Or | Zone 3 | 6,0 à 7,0 | 250 à 400 |
| Secteur voisin de l'île d'Or | Zone 4 | 5,0 à 6,0 | 150 à 250 |

**Le photovoltaïque est cohérent avec la ressource solaire supérieure à l'île d'Or. L'éolien est cohérent avec la ressource en vent supérieure à l'île Noire.** Les cartes comparent des secteurs et donnent des ordres de grandeur.

### Q7

> [!INDICATION]
> Pour chaque ligne, écrire l'énergie utilisée par un appareil pendant sa durée de fonctionnement. Tenir compte du nombre d'appareils avant de faire la somme.

#### Solution

Avec $n_i$ appareils identiques, une puissance unitaire $P_i$ en watts et une durée $t_i$ en heures par jour, la consommation du poste est

$$
E_i = n_i P_i t_i
$$

La puissance de 5 W du tableau est celle d'une lampe. Une lampe allumée quatre heures consomme 20 Wh par jour. Pour obtenir le poste éclairage, on multiplie ce résultat par vingt.

| Équipement | Nombre × puissance (W) × durée (h/j) | Énergie (Wh/j) |
| --- | ---: | ---: |
| Lampes LED | $20\times 5\times 4$ | 400 |
| Réfrigérateur | $1\times 80\times 12$ | 960 |
| Pompe | $1\times 1\,300\times 2$ | 2 600 |
| Téléviseur | $1\times 60\times 2$ | 120 |
| Radio-réveil | $1\times 2\times 24$ | 48 |

$$
E_{\mathrm{JT}} = \sum_i E_i
$$

$$
E_{\mathrm{JT}} = (400 + 960 + 2\,600 + 120 + 48)\ \mathrm{Wh\,j^{-1}}
$$

$$
\boxed{E_{\mathrm{JT}} = 4\,128\ \mathrm{Wh\,j^{-1}}}
$$

La pompe représente le poste le plus consommateur malgré ses deux heures de fonctionnement, car sa puissance est élevée. Le total correspond à 4,128 kWh/j, soit environ 4,1 kWh/j.

### Q8

> [!INDICATION]
> Partir du calendrier d'occupation. Lire la ligne de la composante globale dans le plan du panneau et chercher le mois le plus contraignant pour la production.

#### Solution

Dans le DTR8, l'IGP est l'irradiation globale dans le plan incliné du panneau. Elle inclut le rayonnement direct, le rayonnement diffus et le rayonnement réfléchi. Les valeurs simulées sont données en kilowattheures par mètre carré et par jour.

| Mois d'occupation | IGP ($\mathrm{kWh\,m^{-2}\,j^{-1}}$) |
| --- | ---: |
| Juin | 6,85 |
| Juillet | 7,35 |
| Août | 6,55 |

Pour viser le même service pendant les trois mois, on retient la plus faible des trois irradiations journalières moyennes. Une surface dimensionnée sur cette valeur reçoit en moyenne davantage d'énergie en juin et en juillet.

$$
\boxed{\mathrm{IGP}_{\mathrm{retenue}} = 6{,}55\ \mathrm{kWh\,m^{-2}\,j^{-1}}}
$$

> [!PIEGE]
> Délimiter d'abord les mois où la tour est habitée. La valeur d'août est une moyenne des journées de ce mois. La météo peut faire varier la production d'une journée à l'autre.

### Q9

> [!INDICATION]
> Multiplier l'irradiation journalière par la surface qui la reçoit. Vérifier par les unités que le résultat est bien une énergie par jour.

> [!INDICATION]
> Chercher le rendement du module dans les caractéristiques photovoltaïques du DTR9. Convertir le pourcentage en nombre décimal avant de l'appliquer à l'énergie reçue.

#### Solution

Sous l'hypothèse d'un préau entièrement couvert, la surface des panneaux est de 30 m². L'irradiation du DTR8 est déjà donnée dans leur plan. L'énergie solaire reçue se calcule par

$$
E_{\mathrm{sol}} = \mathrm{IGP}_{\mathrm{retenue}}\,S
$$

$$
E_{\mathrm{sol}} = 6{,}55\ \mathrm{kWh\,m^{-2}\,j^{-1}}\times 30\ \mathrm{m^2}
$$

$$
\boxed{E_{\mathrm{sol}} = 196{,}5\ \mathrm{kWh\,j^{-1}}}
$$

Le module hybride Dualsun SPRING 300 Black fournit de la chaleur et de l'électricité. Pour le bilan électrique, on utilise le rendement photovoltaïque de 18,3 % donné par le DTR9, soit 0,183 sous forme décimale. Le rendement est le rapport de l'énergie électrique produite à l'énergie solaire reçue.

$$
E_{\text{élec}} = \eta_{\mathrm{PV}} E_{\mathrm{sol}}
$$

$$
E_{\text{élec}} = 0{,}183\times 196{,}5\ \mathrm{kWh\,j^{-1}}
$$

$$
\boxed{E_{\text{élec}} \approx 36{,}0\ \mathrm{kWh\,j^{-1}}}
$$

> [!PIEGE]
> Les 300 W de la fiche sont une puissance nominale par module dans des conditions d'essai. L'IGP intègre déjà les variations d'ensoleillement au cours de la journée. Pour ce calcul sur la surface totale, la donnée pertinente de la fiche est le rendement photovoltaïque.

### Q10

> [!INDICATION]
> Convertir le besoin donné en kWh par jour, puis le comparer à la production estimée pour le mois de dimensionnement. Préciser la portée de cette comparaison.

#### Solution

Le besoin de 4 100 Wh/j retenu par l'énoncé vaut 4,1 kWh/j. Il correspond à l'ordre de grandeur de la somme de Q7. Avec la valeur calculée en Q9, le rapport production sur besoin est

$$
\frac{E_{\text{élec}}}{E_{\mathrm{besoin}}} \approx 8{,}8
$$

**Le préau photovoltaïque couvre le besoin électrique journalier moyen dans le modèle du sujet**, y compris pour l'irradiation moyenne du mois d'août. Sur un site isolé, la consommation et la production peuvent se produire à des moments différents. L'autonomie réelle dépend alors de la capacité de stockage, des journées peu ensoleillées et du rendement de la chaîne électrique. La couverture des besoins d'eau chaude relève d'un bilan thermique.

## Bilan

- Pour convertir une mesure en mot binaire (Q3), placer la tension à l'entrée du CAN et sa référence au bon endroit dans le calcul, puis contrôler le nombre de bits. Pour lire une transmission (Q4), repérer la trame et échantillonner les bits utiles dans l'ordre du protocole.
- Pour comparer des ressources (Q6 et Q8), lire l'unité et l'échelle de chaque document. Les cartes éclairent le choix de la technologie et l'irradiation dans le plan des panneaux sert au dimensionnement du cas étudié.
- Pour vérifier un dimensionnement (Q7, Q9 et Q10), calculer les énergies pour la même durée. Choisir le mois occupé le moins favorable, appliquer le rendement à l'énergie reçue et préciser si la conclusion porte sur une journée moyenne ou sur une autonomie de fonctionnement.

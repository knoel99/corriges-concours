# Bac technologique STI2D — remplacement Bac Spécialité 2I2D/STI2D AC 2026 - Métropole, Réunion et Mayotte - Grand Paris Express 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/604087a2c737b77a620d8494bd25f16212ff1a79#diff-d82645a8a46528c3e016424b1d9b8f6ce9229f8b2236cd3a99fad7baa34b71a1) |

## Présentation du sujet

L’épreuve d’Ingénierie, innovation et développement durable dure 3 h 30. Le support est la gare Arcueil-Cachan de la ligne 15 Sud. On traite les deux parties sur des copies séparées, avec un temps indicatif de 2 h 30 pour la partie commune (14 points) et de 1 h pour l’Architecture et construction (6 points).

- **Partie commune.** Les Q1.1 à Q1.7 comparent les trajets et estiment la fréquentation de la gare. Les Q2.1 à Q2.6 portent sur les émissions liées au ciment des parois moulées. Les Q3.1 à Q3.7 passent de la puissance des éclairages à leur commande et à leur consommation quotidienne. Les Q4.1 à Q4.6 étudient la chaîne de puissance, le temps de parcours et l’énergie d’un escalier mécanique.
- **Architecture et construction.** Les QA.1 à QA.6 vérifient la réverbération sur un quai. Les QB.1 à QB.8 enchaînent l’identification des efforts, la vérification en compression et le calcul de la déformation d’un buton.

Les calculs eux-mêmes sont courts. Les principales difficultés sont le choix du scénario de référence, le traitement des plages qui traversent minuit et la portée des conclusions de conformité. Les conversions de Q2.3, Q3.3 et QB.3 peuvent être faites rapidement, avec une vérification des unités. Prévoir du temps pour suivre les branchements des DR3 et DR5, puis relire les cases des documents-réponses avant de les rendre.

Chercher d’abord avec le document technique cité, puis ouvrir la première indication en cas de blocage. Pour une vérification, conserver les valeurs non arrondies jusqu’à la comparaison finale.

## Partie commune

## Partie 1 — Quel est l’intérêt de la ligne 15 Sud du Grand Paris Express pour les usagers et les riverains ?

L’analyse combine l’impact environnemental, l’accès aux activités et le nombre de voyageurs. Les données se rapportent tantôt à un trajet entre les terminus, tantôt à un trajet au départ d’Arcueil-Cachan.

**Rappel de cours.** Un facteur exprimé en g éq. CO₂ par voyageur-kilomètre représente l’émission attribuée à un voyageur sur un kilomètre. Une comparaison de trajets porte sur les mêmes départ et arrivée et tient compte de tous les tronçons. Un effectif en gare se calcule à partir d’un nombre de passages et d’un nombre moyen de mouvements par passage.

### Q1.1

> [!INDICATION]
> Dans le DT1, repérer une action liée au milieu naturel ou aux émissions, une action dont bénéficient des personnes et une action qui soutient l’activité des entreprises.

#### Solution

| Pilier | Argument d’après le DT1 |
|---|---|
| Environnemental | En exploitation, le métro favorise le report de trajets automobiles vers les transports collectifs, moins émetteurs de gaz à effet de serre par voyageur. |
| Sociétal | Des heures de chantier sont réservées à des personnes en insertion professionnelle. |
| Économique | Le recours à des groupements d’entreprises du territoire pour une partie des travaux soutient l’activité économique locale. |

> [!METHODE]
> Pour justifier le pilier choisi, nommer l’action et son effet. Une même action peut relever de plusieurs piliers si les effets cités sont différents.

### Q1.2

> [!INDICATION]
> Associer à chaque distance le facteur qui correspond à son mode de transport.

> [!INDICATION]
> Le trajet combiné contient deux tronçons. Calculer les émissions de chacun, puis mettre les trois résultats dans la même unité.

#### Solution

Pour chaque trajet, on multiplie la distance parcourue par le facteur d’émission du DT2. Le trajet combiné se calcule tronçon par tronçon.

| Mode actuel | Calcul en g éq. CO₂ par voyageur | Émissions par voyageur |
|---|---:|---:|
| Métro + RER | $13\times 3{,}8 + 26\times 6{,}6$ | **221 g éq. CO₂** |
| Bus | $32\times 89$ | **2 848 g éq. CO₂** |
| Voiture | $30\times 134$ | **4 020 g éq. CO₂** |

**Le trajet métro + RER est le moins carboné des trois trajets actuels.**

Pour le trajet combiné, le métro apporte 49,4 g éq. CO₂ et le RER 171,6 g éq. CO₂. Le facteur du DT2 s’exprime par voyageur et par kilomètre. Lorsque la distance en kilomètres se simplifie, le résultat représente bien l’émission d’un voyageur pour le trajet entier.

### Q1.3

> [!INDICATION]
> Choisir le facteur d’émission qui correspond à la ligne 15 Sud et utiliser la longueur de son trajet complet.

> [!INDICATION]
> Calculer l’écart entre les deux émissions. Relire « par rapport à la solution actuelle » pour identifier le dénominateur.

#### Solution

On applique le facteur d’émission du métro aux 33 km de la ligne 15 Sud.

$$G_{15} = d_{15}\,f_{\text{métro}}$$

$$G_{15} = 33\times 3{,}8\ \mathrm{g\,CO_2e}$$

$$\boxed{G_{15} = 125{,}4\ \mathrm{g\,CO_2e}\text{ par voyageur}}$$

Le trajet actuel métro + RER sert de référence pour le calcul de la réduction.

$$r = \frac{G_{\text{métro + RER}}-G_{15}}{G_{\text{métro + RER}}}\times 100\%$$

$$r = \frac{221-125{,}4}{221}\times 100\%$$

$$\boxed{r \approx 43{,}3\,\%}$$

> [!PIEGE]
> Le dénominateur d’un pourcentage de réduction est la valeur avant changement. Avec des émissions positives, une réduction s’exprime par un pourcentage positif.

### Q1.4

> [!INDICATION]
> Repérer dans le DT3 l’itinéraire qui se termine à Pont de Sèvres. Comparer les temps avec et sans le Grand Paris Express.

> [!INDICATION]
> Effectuer la différence en secondes ou emprunter une minute pour soustraire les secondes.

#### Solution

Le DT3 indique 50 min sans la ligne 15 Sud et 10 min 45 s avec celle-ci pour le trajet Arcueil-Cachan → Pont de Sèvres.

$$\Delta t = 50\ \mathrm{min} - 10\ \mathrm{min}\,45\ \mathrm{s}$$

$$\boxed{\Delta t = 39\ \mathrm{min}\,15\ \mathrm{s}}$$

On peut écrire 50 min comme 49 min et 60 s. La soustraction donne alors 39 min pour la partie en minutes et 15 s pour la partie en secondes.

### Q1.5

> [!INDICATION]
> Additionner les deux plages de pointe, puis convertir le total dans l’unité de l’intervalle de passage.

> [!INDICATION]
> Compter d’abord les passages pour une voie. Pour obtenir le flux des deux voies, appliquer la proportion donnée à la capacité cumulée des trains.

#### Solution

Le DT4 situe les pointes de 8 h à 10 h et de 17 h à 19 h, soit 240 min par jour. On divise ce total par l’intervalle de 2 min pour trouver le nombre de passages par sens.

$$n = \frac{240}{2}$$

$$n = 120$$

Les deux trains offrent ensemble 2 000 places. Le nombre moyen d’entrées ou de sorties comptabilisées pour un passage dans chaque sens est de 20 % de ce total, soit 400.

$$N_{\mathrm{pointe}} = n\times 0{,}20\times 2\times 1\,000$$

$$\boxed{N_{\mathrm{pointe}} = 48\,000\text{ voyageurs par jour}}$$

On retrouve le même résultat en calculant 200 mouvements de voyageurs par train, puis en comptant 120 trains dans chacun des deux sens. Le taux de 20 % porte sur le flux entrant ou sortant donné par le sujet.

> [!PIEGE]
> Les deux sens doivent intervenir une seule fois dans le produit. Vérifier à quelle capacité correspond le nombre de passages que l’on utilise.

### Q1.6

> [!INDICATION]
> Les plages de pointe et les plages normales couvrent la journée de service. Utiliser les effectifs de ces deux périodes.

> [!INDICATION]
> Pour exprimer un écart relatif à la prévision, rapporter l’écart en voyageurs à l’effectif prévu.

#### Solution

Les 45 000 voyageurs des heures normales s’ajoutent aux 48 000 des heures de pointe.

$$N_{\mathrm{jour}} = N_{\mathrm{normale}}+N_{\mathrm{pointe}}$$

$$\boxed{N_{\mathrm{jour}} = 93\,000\text{ voyageurs par jour}}$$

L’estimation est **inférieure de 2 000 voyageurs à la prévision de 95 000**, soit un écart d’environ 2,1 % par rapport à cette prévision.

### Q1.7

> [!INDICATION]
> Choisir un exemple pour une personne qui se déplace et un exemple pour une personne qui habite près de la gare. Appuyer chacun sur un effet étudié ou documenté.

#### Solution

- **Usagers.** Le trajet Arcueil-Cachan → Pont de Sèvres est raccourci de 39 min 15 s par rapport à la solution actuelle.
- **Riverains.** Le report d’une partie des trajets en voiture vers le métro peut réduire la circulation et le bruit routier aux abords de la gare.

> [!METHODE]
> Dans une conclusion, reprendre un résultat en précisant son périmètre. Pour un effet indirect, comme la baisse du trafic, expliciter le mécanisme qui pourrait le produire.

## Partie 2 — Comment les solutions technologiques envisagées limitent les impacts environnementaux lors de la construction de la gare ?

Le même volume de parois est réalisé avec deux formulations de ciment. Le DT6 rattache les émissions aux constituants du béton et le DT7 donne les facteurs à utiliser pour chaque ciment.

**Rappel de cours.** Une empreinte obtenue par un facteur d’émission est le produit d’une quantité d’activité par son facteur. Ici, la quantité d’activité est la masse de ciment en tonnes. La baisse absolue s’exprime en kg éq. CO₂, et la baisse en pourcentage dépend de la quantité de référence choisie.

### Q2.1

> [!INDICATION]
> Comparer les légendes des deux diagrammes du DT6. Le premier renseigne la recette, le second la part carbone de chaque constituant.

#### Solution

Le béton du DT6 est composé d’**eau, de ciment, de sable et de graviers**. Sable et graviers forment les granulats. Le **ciment** représente 98 % de l’empreinte carbone de fabrication des constituants selon le DT6.

> [!PIEGE]
> La proportion en masse et la contribution aux émissions répondent à deux questions différentes. Associer chaque pourcentage au titre de son diagramme.

### Q2.2

> [!INDICATION]
> Identifier les deux sources de CO₂ signalées par le schéma du DT7. Repérer celle dont la part est la plus grande.

> [!INDICATION]
> Associer à la source majoritaire l’action qui réduit la quantité de matière responsable de ces émissions par tonne de ciment.

#### Solution

D’après le DT7, la **décarbonatation du calcaire lors de la fabrication du clinker** est la principale source, avec environ 60 % des émissions de CO₂ du ciment. On réduit la proportion de clinker en le remplaçant en partie par des ajouts tels que les **laitiers** et les **cendres**. L’emploi de combustibles alternatifs à la place d’une partie des combustibles fossiles agit sur l’autre source, liée à l’énergie de cuisson.

### Q2.3

> [!INDICATION]
> Repérer la surface des parois et l’épaisseur des panneaux dans le DT6. Exprimer les deux grandeurs dans des unités compatibles avec le mètre cube.

#### Solution

Le DT6 donne une surface de parois de 30 000 m² et une épaisseur uniforme de 122 cm, soit 1,22 m.

$$V = S_{\mathrm{parois}}\,e$$

$$V = 30\,000\times 1{,}22\ \mathrm{m^3}$$

$$\boxed{V = 36\,600\ \mathrm{m^3}}$$

L’épaisseur est une longueur mesurée perpendiculairement à la surface des parois. Le produit des mètres carrés par les mètres donne des mètres cubes.

### Q2.4

> [!INDICATION]
> Enchaîner le calcul de la masse à partir du volume, puis le calcul des émissions à partir de la masse.

> [!INDICATION]
> Les facteurs du DT7 sont donnés par tonne de ciment. Faire correspondre cette unité à celle de la masse dans le DR1.

#### Solution

À raison de 385 kg, soit 0,385 t de ciment par m³, la masse de ciment est la même pour les deux variantes.

$$m_{\mathrm{ciment}} = V\times 0{,}385\ \mathrm{t\,m^{-3}}$$

$$m_{\mathrm{ciment}} = 14\,091\ \mathrm{t}$$

L’émission totale est le produit de cette masse par le facteur d’émission par tonne du DT7.

| Ligne du DR1 | CEM I | CEM III/A |
|---|---:|---:|
| Masse de ciment (t) | 14 091 | 14 091 |
| Facteur d’émission (kg éq. CO₂ par t de ciment) | 866 | 461 |
| Émissions totales (kg éq. CO₂) | 12 202 806 | **6 495 951** |

On calcule la différence dans le sens CEM III/A moins CEM I.

$$\Delta G = G_{\mathrm{CEM\,III/A}}-G_{\mathrm{CEM\,I}}$$

$$\boxed{\Delta G = -5\,706\,855\ \mathrm{kg\,CO_2e}}$$

Cela représente **5 706 855 kg éq. CO₂ évités**.

Pour le CEM III/A, on multiplie 14 091 par 461. Le calcul parallèle pour le CEM I redonne la valeur déjà inscrite dans le DR1, ce qui contrôle le volume retenu et la conversion en tonnes.

### Q2.5

> [!INDICATION]
> Utiliser le CEM I comme valeur de départ. Chercher le rapport entre les émissions évitées et celles du scénario de référence.

> [!INDICATION]
> Les deux colonnes du DR1 reposent sur une même masse de ciment. Repérer ce qui se simplifie dans le rapport.

#### Solution

Le pourcentage de réduction se calcule en rapportant l’économie aux émissions du CEM I.

$$r = \frac{G_{\mathrm{CEM\,I}}-G_{\mathrm{CEM\,III/A}}}{G_{\mathrm{CEM\,I}}}\times 100\%$$

$$r = \frac{866-461}{866}\times 100\%$$

$$\boxed{r \approx 46{,}8\,\%}$$

Pour la dernière ligne du DR1, cela correspond à une variation de **−46,8 %**.

> [!METHODE]
> Lorsqu’on compare deux variantes reposant sur une même quantité, les facteurs d’émission suffisent pour calculer le pourcentage. La quantité commune sert à calculer l’économie absolue.

### Q2.6

> [!INDICATION]
> Comparer le gain au seuil indiqué au début de la partie. Repérer ensuite le périmètre exact du gain calculé au DR1.

> [!INDICATION]
> Pour passer du ciment au béton, utiliser la part du ciment dans l’empreinte du mélange et préciser l’hypothèse sur les autres constituants.

#### Solution

Le ciment retenu réduit de 46,8 % les émissions associées à la quantité de ciment employée dans les parois. On applique la part de 98 % du DT6 au béton de référence et on suppose que l’empreinte des autres constituants reste constante. La réduction de l’empreinte de fabrication du béton s’obtient alors en pondérant la réduction liée au ciment.

$$r_{\text{béton}} \approx 0{,}98\times 46{,}77\,\%$$

$$r_{\text{béton}} \approx 45{,}8\,\%$$

**L’exigence d’au moins 40 % est satisfaite pour le béton des parois moulées dans cette comparaison.**

Chaque réduction a sa base. Le gain en kg éq. CO₂ provient ici du changement de ciment. Pour l’exprimer en pourcentage à l’échelle du béton de référence, on le divise par les émissions initiales de l’ensemble des constituants, d’où la pondération par 0,98.

## Partie 3 — Comment réduire l’énergie consommée par l’éclairage d’un train ?

Le DR2 dresse l’inventaire de puissance par famille d’éclairage. À partir de Q3.3, les bilans utilisent la puissance de 2 150 W imposée par l’énoncé. Le DR3 décrit une commande qui combine l’heure et l’état des portes.

**Rappel de cours.** Le watt et le kilowatt mesurent la puissance absorbée à un instant donné. Le wattheure et le kilowattheure mesurent l’énergie accumulée pendant une durée. À puissance constante, 1 kW pendant 1 h correspond à 1 kWh. Dans un algorigramme, le losange teste une condition et le rectangle commande une action lorsque la branche qui y mène est suivie.

### Q3.1

> [!INDICATION]
> Distinguer les puissances données par appareil de celle donnée par mètre. Utiliser pour chaque famille le nombre d’éclairages à bord d’une voiture.

#### Solution

On multiplie le nombre d’éclairages de chaque type par leur puissance unitaire. Pour les latéraux, le DT5 fournit une puissance par mètre.

| Ligne du DR2 | Latéraux | Centraux | Seuils de porte |
|---|---:|---:|---:|
| Calcul pour une voiture, en W | $2\times 18\times 8$ | $3\times 25$ | $6\times 5$ |
| Puissance pour une voiture, en W | **288** | **75** | **30** |

### Q3.2

> [!INDICATION]
> Passer de la voiture à la rame avec le DT5. Relire la consigne à propos des seuils de porte avant de faire la somme.

#### Solution

Les six voitures sont comptabilisées. La case des seuils de porte est neutralisée par le DR2.

| Ligne du DR2 | Latéraux | Centraux | Seuils de porte |
|---|---:|---:|---|
| Puissance consommée par l’éclairage du train | **1 728 W** | **450 W** | Négligée |

$$P_{\mathrm{train}} = 6(288+75)\ \mathrm{W}$$

$$\boxed{P_{\mathrm{train}} = 2\,178\ \mathrm{W}}$$

> [!PIEGE]
> Les six voitures ont des éclairages. Le nombre de voitures motorisées appartient à une autre fonction du train.

### Q3.3

> [!INDICATION]
> Pour obtenir une énergie en kWh, exprimer la puissance en kilowatts et la durée en heures décimales.

> [!INDICATION]
> Prendre la puissance donnée dans l’énoncé de cette question et convertir les 45 minutes en fraction d’heure.

#### Solution

La puissance imposée dans cette question est de 2,150 kW. La durée journalière de 19 h 45 vaut 19,75 h.

$$E_{\mathrm{plein}} = P\,t$$

$$E_{\mathrm{plein}} = 2{,}150\times 19{,}75\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{plein}} \approx 42{,}46\ \mathrm{kWh}\text{ par jour}}$$

> [!PIEGE]
> En heures décimales, 45 min valent trois quarts d’heure. Un nombre décimal écrit en heures et une durée écrite en heures et minutes obéissent à deux notations différentes.

### Q3.4

> [!INDICATION]
> Commencer par le test des portes, puis lire le niveau de chaque plateau du graphique lorsque les portes sont fermées.

> [!INDICATION]
> Sur le DR3, suivre chaque branche « Oui » après un test horaire. Traiter la commande des seuils à partir de l’état des portes.

#### Solution

On teste d’abord l’ouverture des portes en gare. Si les portes sont fermées, on applique la ligne du tableau correspondant à l’heure.

| Condition du DR3 | Niveau latéral | Niveau central | Niveau des seuils |
|---|---:|---:|---:|
| Train en gare, portes ouvertes | 3 | 3 | 3 |
| Portes fermées, 5 h 30–6 h ou 21 h–1 h 15 le lendemain | **1** | **1** | **0** |
| Portes fermées, 6 h–9 h, 12 h–15 h ou 18 h–21 h | **2** | **2** | **0** |
| Portes fermées, 9 h–12 h ou 15 h–18 h | **3** | **3** | **0** |

Chaque branche d’action revient ensuite au test d’ouverture des portes.

Les tests horaires s’appliquent à la journée de service qui franchit minuit. Pour attribuer une heure de changement de niveau à une seule branche, on peut inclure le début de chaque plage et exclure sa fin. La première branche du DR3 donne déjà les niveaux en cas d’ouverture.

### Q3.5

> [!INDICATION]
> Regrouper les intervalles qui correspondent au même niveau. Couper en deux la plage qui franchit minuit pour calculer sa durée.

> [!INDICATION]
> Dans chaque colonne du DR4, multiplier la durée par la puissance de la colonne après conversion en kW.

#### Solution

Le niveau 1 dure 30 min le matin et 4 h 15 le soir en comptant le passage à minuit. Le niveau 2 correspond à trois plages de 3 h et le niveau 3 à deux plages de 3 h. Pour chaque niveau, l’énergie vaut $E_i=P_i\,t_i$ avec la puissance en kW et la durée en heures.

| Ligne du DR4 | Niveau 1 | Niveau 2 | Niveau 3 |
|---|---:|---:|---:|
| Pourcentage de la puissance | 57 % | 76 % | 100 % |
| Puissance absorbée (W) | 1 225,5 | 1 634 | 2 150 |
| Durée (h) | **4,75** | **9** | **6** |
| Énergie consommée (kWh) | **5,821** | **14,706** | **12,900** |

La plage du soir au niveau 1 comprend 3 h avant minuit et 1 h 15 après minuit. La somme des durées des trois niveaux vaut 19,75 h, ce qui retrouve l’amplitude de fonctionnement de Q3.3.

### Q3.6

> [!INDICATION]
> Additionner les résultats obtenus pour les trois niveaux. Conserver les valeurs de calcul jusqu’à l’arrondi final.

#### Solution

Sur le cycle horaire du DR4, on additionne les trois consommations.

$$E_{\mathrm{cycle}} = E_1+E_2+E_3$$

$$E_{\mathrm{cycle}} = (5{,}821125+14{,}706+12{,}900)\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{cycle}} \approx 33{,}43\ \mathrm{kWh}\text{ par jour}}$$

> [!METHODE]
> Pour une puissance qui varie par paliers, additionner les produits puissance × durée. Cette somme prend en compte le temps réellement passé à chaque niveau du programme étudié.

### Q3.7

> [!INDICATION]
> Comparer à durée de service identique le fonctionnement à pleine puissance et le programme horaire.

> [!INDICATION]
> Pour obtenir un pourcentage d’économie, rapporter l’énergie gagnée à celle du scénario de référence. Examiner ce qui arrive à l’ouverture des portes.

#### Solution

L’économie journalière se calcule avec les énergies avant arrondi.

$$\Delta E = E_{\mathrm{plein}}-E_{\mathrm{cycle}}$$

$$\boxed{\Delta E \approx 9{,}04\ \mathrm{kWh}\text{ par jour}}$$

$$r = \frac{\Delta E}{E_{\mathrm{plein}}}\times 100\%$$

$$\boxed{r \approx 21{,}3\,\%}$$

**Le cycle circadien réduit la consommation en maintenant une puissance inférieure au maximum pendant certaines plages.** Le gain calculé correspond au programme horaire du DR4. Les remontées temporaires au niveau 3 à l’ouverture des portes peuvent diminuer l’économie réelle.

## Partie 4 — Comment réduire la consommation énergétique des escaliers mécaniques permettant d’accéder aux quais ?

Le DR5 suit la puissance du réseau jusqu’aux marches. L’étude se poursuit sur un escalier entre deux niveaux, puis sur la consommation quotidienne en fonction de la fréquentation.

**Rappel de cours.** Un convertisseur, comme un moteur, fournit une énergie de forme différente de celle reçue. Le réducteur adapte un mouvement de rotation à l’organe entraîné. En cinématique à vitesse constante, la durée de parcours est le rapport entre la distance et la vitesse sur le trajet considéré.

### Q4.1

> [!INDICATION]
> Suivre le chemin de la puissance depuis le réseau jusqu’aux marches. Associer à chaque bloc une fonction selon ce qu’il apporte au bloc suivant.

> [!INDICATION]
> Repérer l’organe qui fournit l’énergie électrique, celui qui la commande et celui qui crée le mouvement. Regarder ensuite comment ce mouvement est réglé et conduit aux marches.

#### Solution

| Bloc indiqué dans le DR5 | Fonction |
|---|---|
| Coffret d’alimentation électrique et protections | **Alimenter** |
| Variateur de vitesse | **Distribuer** |
| Moteur asynchrone | **Convertir** |
| Réducteur | **Adapter** |
| Transmissions par chaînes | **Transmettre** |

Le coffret reçoit l’alimentation du réseau. Le variateur commande l’énergie électrique fournie au moteur, dont l’arbre se met en rotation. Le réducteur adapte la vitesse de rotation et le couple, puis les chaînes entraînent les marches.

### Q4.2

> [!INDICATION]
> Observer la nature de l’énergie sur chaque liaison, en particulier de part et d’autre du moteur.

> [!INDICATION]
> Suivre le mouvement des arbres jusqu’aux chaînes, puis identifier le mouvement utile des marches sur la pente.

#### Solution

| Liaison indiquée dans le DR5 | Énergie |
|---|---|
| Variateur → moteur | **Électrique** |
| Moteur → frein mécanique | **Mécanique de rotation** |
| Frein mécanique → réducteur | **Mécanique de rotation** |
| Réducteur → transmissions par chaînes | **Mécanique de rotation** |
| Transmissions par chaînes → marches | **Mécanique de translation** |

> [!PIEGE]
> Dans le DR5, le module reçoit les informations de commande et du système. Il envoie ses ordres au variateur et au frein. Les cases à remplir pointent vers les liaisons de puissance.

### Q4.3

> [!INDICATION]
> Représenter l’escalier par un triangle rectangle et placer la hauteur en face de l’angle de 30°. Identifier le côté parcouru.

> [!INDICATION]
> Pour calculer le temps, combiner la distance de pente et la vitesse dans des unités cohérentes.

#### Solution

La hauteur $H$ est le côté opposé à l’angle de $30^\circ$ du triangle rectangle. La distance parcourue sur la pente est l’hypoténuse.

$$L_1 = \frac{H}{\sin(30^\circ)}$$

$$\boxed{L_1 = 14{,}8\ \mathrm{m}}$$

On divise la longueur de la partie inclinée par la vitesse de 0,5 m·s⁻¹ pour obtenir la durée de parcours.

$$t = \frac{L_1}{v}$$

$$\boxed{t = 29{,}6\ \mathrm{s}}$$

Le sinus de 30° vaut 0,5. La hauteur représente donc la moitié de la distance parcourue sur la pente. Cette longueur est mesurée en mètres, et la division par une vitesse en m·s⁻¹ donne des secondes.

### Q4.4

> [!INDICATION]
> Dans le DT8, suivre le trajet depuis le départ et isoler la portion comprise entre le rez-de-chaussée et le niveau −1. Observer la précision affichée.

#### Solution

Le DT8 indique **30 s** pour l’escalier entre le rez-de-chaussée et le niveau −1. Le résultat de **29,6 s** donne 30 s à la seconde près. Les deux valeurs concordent.

### Q4.5

> [!INDICATION]
> Reprendre les deux plages du DT4 et calculer leur durée cumulée. La question porte sur un seul escalier mécanique.

#### Solution

Les deux plages de pointe du DT4 totalisent 4 h. La puissance moyenne d’un escalier sur ces plages vaut 12 kW.

$$E_{\mathrm{pointe}} = P_{\mathrm{pointe}}\,t_{\mathrm{pointe}}$$

$$E_{\mathrm{pointe}} = 12\times 4\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{pointe}} = 48\ \mathrm{kWh}\text{ par jour}}$$

### Q4.6

> [!INDICATION]
> Comparer les deux quantités d’énergie sur la journée. Regarder ensuite si les durées des plages sont identiques.

> [!INDICATION]
> En heures normales, relier la puissance demandée à l’usage. Proposer une information qui permette à l’escalier d’adapter sa vitesse.

#### Solution

Un escalier absorbe **52 kWh aux heures normales contre 48 kWh aux heures de pointe**, soit **4 kWh de plus** sur la période normale, plus longue. Une détection de présence peut commander une marche à vitesse réduite en l’absence de voyageurs et rétablir la vitesse normale à l’approche d’un usager.

Les heures normales durent 15 h 45. L’énergie de 52 kWh correspond donc en moyenne à environ 3,30 kW, contre 12 kW en pointe. La plage normale dure assez longtemps pour consommer davantage sur la journée malgré sa puissance moyenne plus faible.

## Partie spécifique — Architecture et construction

## Partie A — Les aménagements permettent-ils d’offrir un confort acoustique adéquat aux voyageurs ?

Le traitement acoustique vise à rendre les annonces intelligibles sur le quai direction Défense. L’étude se place dans la bande de fréquence qui contient 1 000 Hz.

**Rappel de cours.** Une aire d’absorption équivalente traduit l’effet d’une surface sur le champ sonore. À une fréquence donnée, 1 m² d’un matériau de coefficient 0,30 apporte 0,30 m² d’aire équivalente. La formule de Sabine donne une réverbération plus longue quand le volume augmente à aire équivalente fixée.

### QA.1

> [!INDICATION]
> Penser au devenir d’une onde sonore lorsqu’elle rencontre une paroi. Quelle propriété du revêtement peut accélérer la décroissance du son après une annonce ?

#### Solution

On peut poser des **panneaux absorbants au plafond**. Ils absorbent davantage d’énergie acoustique à chaque réflexion. Le son décroît plus rapidement après l’émission et les syllabes des annonces se superposent moins.

### QA.2

> [!INDICATION]
> Relever l’aire du bon quai sur la vue en plan du DTS1. Repérer sa hauteur utile sur la coupe.

> [!INDICATION]
> Considérer un volume de hauteur uniforme au-dessus de l’aire lue sur le plan.

#### Solution

Le DTS1 donne une surface au sol de 648 m² pour le quai direction Défense et une hauteur de 4 m en coupe. Le calcul prend cette hauteur sur l’ensemble du quai.

$$V = S_{\mathrm{sol}}\,h$$

$$V = 648\times 4\ \mathrm{m^3}$$

$$\boxed{V = 2\,592\ \mathrm{m^3}}$$

> [!PIEGE]
> Chaque cote se lit sur la vue adaptée. La vue en plan fournit directement l’aire du quai étudié et la coupe renseigne sa hauteur.

### QA.3

> [!INDICATION]
> Pour une surface de paroi, associer la surface géométrique à son coefficient d’absorption à la fréquence étudiée.

> [!INDICATION]
> Dans le DRS1, certains éléments ont une contribution déjà exprimée en mètres carrés équivalents. Les intégrer directement à la somme.

#### Solution

À 1 000 Hz, chaque paroi apporte une aire d’absorption égale à sa surface multipliée par son coefficient d’absorption. Le DRS1 donne directement les contributions des voyageurs et du mobilier.

| Élément du DRS1 | Surface (m²) | Coefficient d’absorption | Aire équivalente (m²) |
|---|---:|---:|---:|
| Sol | **648** | 0,03 | **19,44** |
| Murs en béton | 860 | 0,04 | 34,4 |
| Lattes de bois | 248 | 0,95 | **235,6** |
| Verre | 452 | 0,02 | 9,04 |
| Voyageurs | — | — | 55 |
| Mobilier de la gare | — | — | 10 |
| **Total** | | | **363,48** |

$$\boxed{A = 363{,}48\ \mathrm{m^2}}$$

Le sol contribue à hauteur de 3 % de sa surface. Les lattes de bois apportent 95 % de leur surface à l’aire équivalente. On additionne ces deux produits aux quatre contributions restantes du tableau.

### QA.4

> [!INDICATION]
> Relire la phrase de l’énoncé qui fixe les 25 %. Identifier à quelle surface ce taux doit être appliqué.

#### Solution

L’aire d’absorption équivalente minimale vaut 25 % de la surface au sol selon le critère de l’énoncé.

$$A_{\min} = 0{,}25\,S_{\mathrm{sol}}$$

$$\boxed{A_{\min} = 162\ \mathrm{m^2}}$$

> [!PIEGE]
> Le seuil s’établit à partir de l’aire géométrique au sol. L’aire équivalente issue du DRS1 sert ensuite à vérifier ce seuil.

### QA.5

> [!INDICATION]
> Repérer la formule de Sabine dans le document sur la réverbération. Réutiliser le volume trouvé et l’aire équivalente effectivement calculée à 1 000 Hz.

#### Solution

On utilise la formule de Sabine donnée au DTS2, avec le volume du quai en m³ et l’aire d’absorption équivalente à 1 000 Hz en m².

$$T_r = \frac{0{,}16\,V}{A}$$

$$T_r = \frac{0{,}16\times 2\,592}{363{,}48}\ \mathrm{s}$$

$$\boxed{T_r \approx 1{,}14\ \mathrm{s}}$$

Dans la formule de Sabine, la constante 0,16 s·m⁻¹ multiplie le quotient du volume par l’aire équivalente. Ce quotient s’exprime en mètres, donc le résultat est un temps en secondes.

### QA.6

> [!INDICATION]
> Faire deux comparaisons, l’une pour l’aire minimale, l’autre pour le temps maximal. Sélectionner la ligne « Quais » et la bonne bande de fréquence.

#### Solution

Pour les quais, 1 000 Hz appartient à la bande de 500 à 4 000 Hz du DTS2. Le temps maximal correspondant est de 1,3 s.

$$363{,}48\ \mathrm{m^2} \geq 162\ \mathrm{m^2}$$

$$1{,}14\ \mathrm{s} \leq 1{,}3\ \mathrm{s}$$

**Le quai direction Défense satisfait les deux critères vérifiés à 1 000 Hz.**

## Partie B — Comment assurer la protection des travailleurs contre l’ensevelissement lors des travaux dans la partie enterrée de la gare ?

Avant la mise en place des planchers qui stabiliseront les parois en service, des butons reprennent les efforts pendant les travaux. L’étude se concentre sur un tube d’acier.

**Rappel de cours.** À l’état limite ultime (ELU), on vérifie la résistance pour un effort de calcul élevé. À l’état limite de service (ELS), on évalue ici la déformation sous l’effort de service. Une contrainte moyenne de compression indique la sollicitation de la section. La stabilité d’une pièce longue dépend aussi de sa capacité à résister à une déformation latérale.

### QB.1

> [!INDICATION]
> Isoler mentalement un buton dans le plan de butonnage. Repérer les points où il échange des efforts avec le reste de l’ouvrage.

> [!INDICATION]
> Préciser la direction des efforts qui tendent à réduire sa longueur et penser à l’action de la pesanteur.

#### Solution

Le buton reçoit **les actions des appuis aux deux extrémités**, qui transmettent la poussée des terres exercée sur les parois moulées. Leurs composantes axiales, opposées et dirigées vers l’intérieur du buton, le compriment. Son poids propre est également un effort extérieur, vertical. La vérification qui suit porte sur l’effort axial.

### QB.2

> [!INDICATION]
> Relier la compression à la grande longueur des pièces. Imaginer la déformation d’une barre longue et initialement rectiligne lorsque ses extrémités se rapprochent.

#### Solution

Chaque buton est une pièce longue sollicitée en compression. Il risque le **flambement**, une instabilité qui se manifeste par une déformation latérale de la pièce sous effort axial.

Le risque de flambement doit être étudié à l’échelle de la pièce entière. Il dépend notamment de sa longueur, de sa rigidité en flexion et de ses appuis.

### QB.3

> [!INDICATION]
> La quantité cherchée est la surface d’acier vue en coupe. Calculer les aires des deux disques à partir des diamètres et combiner les résultats.

#### Solution

La section d’acier est une couronne circulaire, de diamètre extérieur 1,676 m et de diamètre intérieur 1,631 m.

$$A = \frac{\pi}{4}\left(D_{\mathrm{ext}}^2-D_{\mathrm{int}}^2\right)$$

$$A = \frac{\pi}{4}\left(1{,}676^2-1{,}631^2\right)\ \mathrm{m^2}$$

$$\boxed{A \approx 0{,}117\ \mathrm{m^2}}$$

> [!PIEGE]
> L’aire dépend du carré de la longueur utilisée. Convertir les diamètres en mètres dès le départ permet d’obtenir directement des mètres carrés.

### QB.4

> [!INDICATION]
> Utiliser l’effort normal à l’ELU et la section imposée. Établir la contrainte moyenne dans la section.

> [!INDICATION]
> Avec un effort en MN et une aire en m², identifier le préfixe de la contrainte et appliquer l’arrondi demandé.

#### Solution

On prend la valeur absolue de l’effort normal de compression à l’ELU et l’aire de section imposée. Un MN par m² correspond à un MPa.

$$|\sigma| = \frac{|N_u|}{A}$$

$$|\sigma| = \frac{13{,}095}{0{,}117}\ \mathrm{MPa}$$

Le quotient vaut environ 111,923 MPa. On l’arrondit au MPa supérieur.

$$\boxed{|\sigma| \approx 112\ \mathrm{MPa}}$$

L’arrondi au supérieur consiste à prendre le premier nombre entier de MPa supérieur ou égal au quotient.

### QB.5

> [!INDICATION]
> Mettre la limite élastique et la contrainte calculée dans la même unité. Former le rapport qui indique combien de fois la contrainte pourrait être multipliée pour atteindre la limite.

#### Solution

Le coefficient demandé est le rapport de la limite élastique à la valeur absolue de la contrainte de compression.

$$s = \frac{f_y}{|\sigma|}$$

$$s \approx \frac{440}{112}$$

$$\boxed{s \approx 3{,}93}$$

**La contrainte normale est inférieure à la limite élastique dans le modèle de compression axiale.**

Le rapport est sans unité. Une valeur supérieure à 1 traduit une marge vis-à-vis de la limite élastique dans cette vérification sur la section.

### QB.6

> [!INDICATION]
> Retrouver la loi de Hooke dans le cas d’une sollicitation suivant l’axe du buton. Relier ensuite la déformation relative à la variation de longueur.

> [!INDICATION]
> Préciser la convention de signe en compression et utiliser la même unité pour les deux longueurs.

#### Solution

En élasticité linéaire, la loi de Hooke relie les valeurs algébriques de la contrainte et de la déformation.

$$\boxed{\sigma_{\mathrm{ser}} = E\,\varepsilon}$$

L’allongement relatif est la variation de longueur rapportée à la longueur initiale.

$$\boxed{\varepsilon = \frac{\Delta L}{L}}$$

La contrainte et la variation de longueur sont négatives en compression.

> [!METHODE]
> Dans la loi de Hooke, la contrainte et le module s’expriment dans la même unité. La déformation relative est le rapport de deux longueurs, donc elle est sans dimension.

### QB.7

> [!INDICATION]
> Repartir de la contrainte de service et calculer la déformation relative. Appliquer cette déformation à la longueur initiale exprimée en millimètres.

> [!INDICATION]
> Pour donner la longueur chargée, additionner la variation algébrique, dans la même unité, à la longueur de départ.

#### Solution

À l’ELS, 90 MPa est la valeur absolue de la contrainte de compression. La valeur algébrique est −90 MPa.

$$\varepsilon = \frac{-90}{210\,000}$$

$$\boxed{\varepsilon \approx -4{,}29\times 10^{-4}}$$

On utilise la longueur initiale de 25 000 mm pour obtenir la variation en millimètres.

$$\Delta L = \varepsilon L$$

$$\boxed{\Delta L \approx -10{,}7\ \mathrm{mm}}$$

Le **raccourcissement est de 10,7 mm**. On l’applique à la longueur initiale pour déterminer la longueur sous l’effort normal.

$$L_{\text{chargé}} = L+\Delta L$$

$$\boxed{L_{\text{chargé}} \approx 24{,}9893\ \mathrm{m}}$$

La longueur sous charge est inférieure à la longueur initiale, ce qui contrôle le signe retenu. Le raccourcissement de 10,7 mm correspond à environ 0,043 % des 25 m initiaux.

### QB.8

> [!INDICATION]
> Séparer le résultat de résistance à l’ELU de la déformation évaluée à l’ELS. Retrouver l’hypothèse de calcul commune aux deux vérifications.

> [!INDICATION]
> Relire la question sur l’instabilité et préciser la vérification qui manque pour juger la sécurité de l’ouvrage provisoire.

#### Solution

La contrainte de compression à l’ELU représente environ un quart de la limite élastique. Le raccourcissement calculé à l’ELS est d’environ 10,7 mm. **Le calcul valide la résistance de la section en compression simple.** La sécurité des travailleurs reste conditionnée à la vérification du flambement des butons et de la stabilité de l’ensemble parois-butons en phase de travaux.

Pour juger l’acceptabilité du raccourcissement au service, il faudrait disposer d’une valeur limite de déplacement ou de déformation.

## Bilan

- **Comparer deux scénarios.** Définir l’unité de comparaison et le périmètre avant de calculer. Le DT2 donne les facteurs d’émission par voyageur-kilomètre. En Q1.2 et Q1.3, on compare les émissions par voyageur sur le trajet complet. Le DR1 utilise la même masse de ciment dans les deux variantes.
- **Passer de la commande à l’énergie.** Relever pour chaque niveau sa puissance et sa durée. Contrôler que les plages s’additionnent à la durée de service avant de sommer les énergies.
- **Suivre la puissance.** Partir du réseau et identifier l’énergie le long des liaisons. Le changement de forme au moteur aide à repérer le point de conversion.
- **Vérifier une exigence.** Choisir le seuil correspondant au local ou à l’organe étudié. Écrire une comparaison par critère et rattacher la conclusion aux hypothèses du modèle.

Les exercices les plus faciles à transposer sont la comparaison de trajets multimodaux (Q1.2 et Q1.3), le bilan énergétique par paliers (Q3.5 et Q3.6), l’application de la formule de Sabine (QA.3 à QA.6) et la déformation axiale d’une pièce comprimée (QB.4 à QB.7). Pour les reprendre, travailler les conversions de durée et d’unités, les pourcentages de réduction et la convention de signe en traction-compression.

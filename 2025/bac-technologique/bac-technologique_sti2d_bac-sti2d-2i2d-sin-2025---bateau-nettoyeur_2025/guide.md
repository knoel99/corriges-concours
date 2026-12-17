# Bac technologique STI2D — 2I2D SIN 2025 · Le bateau nettoyeur des mers · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5a18960419fdb4ca42beec5ac1fca167e1d7b703#diff-5ddd7682871320b83269eef8f0f73ed34e3383c1415f78cf92013f8c5557bd5c) |

## Présentation du sujet

Le sujet 25-2D2IDSINPO1 dure quatre heures. La partie commune compte 20 questions sur 12 points et la partie spécifique SIN, 18 questions sur 8 points. Elles sont indépendantes et se traitent sur des copies séparées. Le dossier comprend des documents techniques (DT et DTS) et des documents réponses (DR et DRS). Tous les documents réponses sont à rendre. L’usage d’une calculatrice avec mode examen actif ou d’un modèle sans mémoire est autorisé.

La **partie commune** part d’un bilan de pollution à l’échelle mondiale, puis ramène l’étude aux moyens du Manta. Les parties 1 et 2 mobilisent les piliers du développement durable, les ordres de grandeur et les conversions de débit. La partie 3 lie puissance, énergie et coût d’exploitation. La partie 4 utilise le tableau multicritère pour justifier le matériau de la coque.

La **partie spécifique SIN** suit le démarrage de l’unité WECU puis la circulation d’une information entre le capteur et l’écran de supervision. La partie A passe du diagramme de séquence à un algorigramme puis à un chronogramme. La partie B dimensionne une chaîne qui mesure et code une température. La partie C combine adressage IPv4, lecture de trame et conversion hexadécimale.

Les durées proposées sont **2 h 30 pour la partie commune** et **1 h 30 pour la partie spécifique**. Les lectures de documents et les calculs courts de Q2.1, Q3.1–Q3.3, Q4.1 et QB.1–QB.4 sont abordables dès le premier passage. Garder du temps pour vérifier les unités de Q3.6–Q3.9, les traits de construction et le découpage en octets du DRS5. Chercher chaque réponse avant d’ouvrir son indication.

## Partie commune — Le bateau nettoyeur des mers

## Partie 1 — Comment agir durablement sur la dépollution des océans ?

Cette partie compare l’ampleur de la pollution et les objectifs du projet. Les trois piliers du développement durable concernent les écosystèmes, les conditions de vie et les activités économiques. Un diagramme d’exigences relie le besoin général aux fonctions du système et aux critères qui mesurent leur réalisation.

### Q1.1

> [!INDICATION]
> Relier chaque argument du DT1 à ce qui est touché. Chercher deux faits distincts pour chaque pilier, en distinguant les conditions de vie des coûts supportés.

#### Solution

| Pilier | Deux arguments tirés du DT1 |
|---|---|
| **Environnemental** | La pollution plastique entraîne la mort d’environ 1,5 million d’animaux chaque année. Elle touche environ 3 800 espèces. |
| **Social** | Les populations sont exposées aux microparticules de plastique par l’eau, les aliments et l’air. La pollution aggrave les inégalités d’accès à l’eau potable, notamment dans les communautés mal équipées pour gérer les déchets. |
| **Économique** | Le coût de la pollution plastique pour le tourisme et la pêche est estimé à 13 milliards d’euros. Le DT1 annonce d’ici à 2040 un risque financier annuel de 670 milliards de dollars pour les entreprises et les gouvernements qui devront gérer ces déchets. |

### Q1.2

> [!INDICATION]
> Ramener la quantité rejetée en une minute à la durée d’une année. Écrire la conversion en minutes avant de multiplier.

> [!INDICATION]
> Pour le pourcentage, placer au numérateur la masse que le bateau peut enlever. Les deux masses doivent couvrir la même durée.

#### Solution

Le débit de rejet $D$ vaut 17 tonnes par minute et une année de 365 jours compte $60\times 24\times 365$ minutes.

$$M_{\mathrm{rejets}} = D\,\Delta t$$

$$M_{\mathrm{rejets}} = 17 \times 60 \times 24 \times 365\ \mathrm{t}$$

$$\boxed{M_{\mathrm{rejets}} \simeq 8{,}9 \times 10^6\ \mathrm{t\ par\ an}}$$

L’objectif annuel du Manta est de retirer 500 tonnes de plastique.

$$p = \frac{M_{\mathrm{Manta}}}{M_{\mathrm{rejets}}}\times 100$$

$$\boxed{p \simeq 0{,}0056\ \%}$$

> [!METHODE]
> Le quotient de deux masses dans la même unité est sans unité. Pour l’exprimer en pourcentage, on multiplie par 100. Dans un bilan annuel, conserver la masse calculée avant arrondi jusqu’à la fin du quotient.

### Q1.3

> [!INDICATION]
> Dans le DT2, partir de l’exigence générale « Dépolluer les océans » et suivre ses branches principales. Repérer les fonctions qui complètent la collecte et le traitement. Vérifier aussi quelles missions sont prévues dans la mise en situation et quels locaux leur sont destinés dans le DT3.

#### Solution

Trois exigences du DT2 complètent la collecte et le traitement.

- **Naviguer en haute mer** en utilisant le moins d’énergie possible (1.3).
- **Limiter l’empreinte carbone** du bateau (1.4), en exploitant la force du vent pour la propulsion et en produisant de l’électricité pour les équipements de bord.
- **Sensibiliser les populations** à l’état de l’océan (1.5), notamment en recevant le public à quai pour des conférences et des activités pédagogiques.

La mise en situation prévoit aussi **l’accueil de missions scientifiques** pour quantifier, caractériser et localiser les nappes de déchets plastiques. Le laboratoire destiné aux chercheurs figure dans le DT3.

> [!METHODE]
> Une exigence décrit ce que le système doit faire. Un critère de performance précise la valeur attendue pour vérifier cette exigence. Dans le DT2, la vitesse de transit précise ainsi l’exigence de navigation.

### Q1.4

> [!INDICATION]
> Appuyer le bilan sur l’ordre de grandeur calculé en Q1.2. Relever ensuite dans la mise en situation les effets attendus au-delà du retrait de déchets.

#### Solution

Les 500 tonnes visées chaque année représentent environ **0,0056 % des rejets mondiaux annuels**. L’effet direct sur le total mondial est donc très faible, même si la collecte cible les zones les plus polluées. À cette action locale s’ajoutent la sensibilisation du public, la diffusion de solutions de gestion des déchets et l’accueil de missions scientifiques. **Le projet associe dépollution locale, prévention et étude de la pollution.**

## Partie 2 — En quoi les 4 modes de collecte permettent une récupération suffisante des déchets ?

La collecte et le traitement ont chacun leur durée et leur débit. Dans une relation entre surface, vitesse et largeur, les unités doivent correspondre au même système. Pour passer d’une densité surfacique à une masse, on multiplie par une surface.

### Q2.1

> [!INDICATION]
> Repérer les quatre encadrés du DT4. Un moyen de collecte peut être embarqué en plusieurs exemplaires.

#### Solution

Le DT4 présente **les tapis roulants inclinés entre les coques, les deux bateaux Mobula, le système de collecte de surface à filets traînés et la grue arrière**. Les Mobula interviennent dans les zones étroites ou peu profondes et la grue extrait les gros débris.

### Q2.2

> [!INDICATION]
> Ramener la vitesse en km/h et la largeur de collecte en kilomètres. Vérifier l’unité obtenue après multiplication.

#### Solution

Avec le facteur de conversion donné dans le sujet, la vitesse exprimée en kilomètres par heure s’obtient en multipliant la valeur en nœuds par 1,857.

$$V_C = 2{,}5 \times 1{,}857\ \mathrm{km\,h^{-1}}$$

$$\boxed{V_C \simeq 4{,}64\ \mathrm{km\,h^{-1}}}$$

L’envergure de collecte est de 58 m, soit 0,058 km.

$$S_R = L_m V_C$$

$$S_R = 0{,}058 \times 4{,}6425\ \mathrm{km^2\,h^{-1}}$$

$$\boxed{S_R \simeq 0{,}269\ \mathrm{km^2\,h^{-1}}}$$

> [!METHODE]
> La largeur balayée est une longueur et la vitesse est une longueur par unité de temps. Leur produit est une aire par unité de temps. Vérifier aussi les unités. Avec une largeur en mètres et une vitesse en km/h, on obtiendrait des m·km/h à convertir en km²/h.

### Q2.3

> [!INDICATION]
> Multiplier la surface ratissée en une heure par le nombre de kilogrammes de déchets par kilomètre carré.

> [!INDICATION]
> Chercher dans le DT4 la durée quotidienne propre au système à filets. Convertir la masse journalière en tonnes à la fin.

#### Solution

La masse récoltée en une heure est le produit de la densité surfacique par la surface ratissée pendant une heure.

$$M_h = \sigma_d S_R \times 1\ \mathrm{h}$$

$$M_h = 250 \times 0{,}269265\ \mathrm{kg}$$

$$\boxed{M_h \simeq 67{,}3\ \mathrm{kg}}$$

Le DT4 donne 20 heures de collecte par jour pour ce système.

$$M_j = M_h \times 20$$

$$\boxed{M_j \simeq 1{,}35\ \mathrm{t}}$$

> [!PIEGE]
> Les horaires de collecte et de conversion concernent deux équipements. Repérer le dispositif visé avant de multiplier un débit par une durée.

### Q2.4

> [!INDICATION]
> Dans le DR1, la durée est en abscisse et la masse traitée en ordonnée. Commencer le tracé depuis l’abscisse fournie.

> [!INDICATION]
> Comparer la masse lue sur la courbe au total journalier des quatre moyens de collecte.

#### Solution

Sur le DR1, tracer une verticale à l’abscisse 22 h jusqu’à la droite, puis une horizontale de l’intersection vers l’axe des ordonnées. L’ordonnée lue est d’environ **1,76 t**. Le total journalier récolté par les quatre modes est de 1,7 t. **L’unité a donc la capacité de traiter ce tonnage en 22 heures**, avec une marge d’environ 0,06 t par jour.

> [!METHODE]
> Sur un diagramme de capacité, les traits de projection montrent comment la mesure a été faite. On peut aussi partir d’une masse à traiter et lire la durée nécessaire en inversant l’ordre des projections.

### Q2.5

> [!INDICATION]
> Combiner le tonnage par jour de collecte avec le nombre annuel de jours de collecte indiqué dans le DT4. Reprendre le seuil de la mise en situation.

#### Solution

Avec $n_j$ le nombre de jours de collecte donné dans le DT4, le total annuel vaut

$$M_{\mathrm{tot}} = M_{\mathrm{tdr}}\,n_j$$

$$M_{\mathrm{tot}} = 1{,}7 \times 300\ \mathrm{t}$$

$$\boxed{M_{\mathrm{tot}} = 510\ \mathrm{t\ par\ an}}$$

La collecte et la capacité de traitement journalière calculées permettent **d’atteindre l’objectif de 500 t/an dans le bilan de l’exercice**. La masse de 510 t porte sur l’ensemble des déchets récoltés. Le bilan de plastique seul dépend de la part de plastique issue du tri.

## Partie 3 — Comment quantifier et qualifier la rentabilité des équipements de production d’énergie renouvelable sur le Manta ?

Le transit sert de période de référence pour l’énergie produite et le coût du fioul. À puissance moyenne donnée, l’énergie est le produit de la puissance par la durée sur laquelle cette moyenne est calculée. Une puissance en kW et une durée en h donnent une énergie en kW·h.

### Q3.1

> [!INDICATION]
> Repérer à quelle période correspond la puissance moyenne de 110 kW. Utiliser la durée de cette période dans la relation entre puissance et énergie.

#### Solution

On multiplie la puissance moyenne en période ensoleillée par les six heures d’ensoleillement.

$$E_{\mathrm{PV,j}} = P_{\mathrm{moy}}\,t_{\mathrm{soleil}}$$

$$E_{\mathrm{PV,j}} = 110 \times 6\ \mathrm{kW\cdot h}$$

$$\boxed{E_{\mathrm{PV,j}} = 660\ \mathrm{kW\cdot h}}$$

### Q3.2

> [!INDICATION]
> Utiliser l’énergie de la journée type calculée à la question précédente et le nombre de jours du transit.

#### Solution

Avec $n_j$ le nombre de jours du transit, l’énergie photovoltaïque à inscrire au DR2 vaut

$$E_{\mathrm{PV}} = n_j E_{\mathrm{PV,j}}$$

$$E_{\mathrm{PV}} = 21 \times 660\ \mathrm{kW\cdot h}$$

$$\boxed{E_{\mathrm{PV}} = 13\,860\ \mathrm{kW\cdot h}}$$

### Q3.3

> [!INDICATION]
> Lire les blocs des deux équipements dont la ligne est vide au DR2. Relever pour chacun une puissance de référence et un pourcentage.

#### Solution

Les deux lignes à ajouter au DR2 se lisent dans le DT3.

| Équipement | Puissance maximale disponible (kW) | Taux de disponibilité |
|---|---:|---:|
| **Éoliennes à axe vertical** | 12 au total | 25 % |
| **Hydrogénérateur** | 160 | 83 % |

### Q3.4

> [!INDICATION]
> Écrire le rapport de disponibilité sous la forme d’une fraction. Isoler la puissance réellement disponible et convertir les pourcentages sous forme décimale.

#### Solution

Pour un taux de disponibilité $d$ exprimé sous forme décimale, la puissance réellement disponible vaut

$$P_{\mathrm{disp}} = d P_{\mathrm{max}}$$

| Équipement | Puissance maximale (kW) | Taux de disponibilité | Puissance réellement disponible (kW) |
|---|---:|---:|---:|
| Panneaux photovoltaïques | 134 | 25 % | **33,5** |
| Éoliennes à axe vertical | 12 | 25 % | **3** |
| Hydrogénérateur | 160 | 83 % | **132,8** |
| Unité de valorisation des déchets | 57 | 0 % | **0** |

Sur le DR2, reporter les puissances des éoliennes et de l’hydrogénérateur. Les trois cases grisées de la ligne photovoltaïque restent vides. La valeur de 33,5 kW sert ici à la comparaison avec la journée type.

### Q3.5

> [!INDICATION]
> Calculer la durée totale de navigation. Employer cette durée pour les équipements dont on connaît la puissance disponible en navigation.

> [!INDICATION]
> Reprendre le résultat du scénario d’ensoleillement pour la ligne photovoltaïque. Vérifier la ligne de valorisation des déchets avant de faire la somme.

#### Solution

Pour les éoliennes et l’hydrogénérateur, le temps de navigation $t_{\mathrm{nav}}$ est de 420 h, à raison de 20 h par jour pendant 21 jours.

$$E = P_{\mathrm{disp}}\,t_{\mathrm{nav}}$$

| Équipement | Calcul ou référence | Énergie du transit (kW·h) |
|---|---|---:|
| Panneaux photovoltaïques | Production de la journée type sur 21 jours (Q3.2) | **13 860** |
| Éoliennes à axe vertical | $3\times 420$ | **1 260** |
| Hydrogénérateur | $132{,}8\times 420$ | **55 776** |
| Unité de valorisation des déchets | Indisponible pendant le transit | **0** |
| **Total** | Somme des quatre lignes | **70 896** |

La production photovoltaïque de Q3.2 correspond à 33 kW en moyenne sur les 420 h de navigation, une valeur proche des 33,5 kW calculés à partir du DT3. La production totale calculée est d’environ **70,9 MW·h**. La suite du sujet fixe la production à **72 MW·h** pour le calcul des économies de fioul.

Si on applique la disponibilité du DT3 aux panneaux sur les 420 h, leur production estimée est de 14 070 kW·h et le total correspondant de 71 106 kW·h. Le DR2 retient la valeur photovoltaïque calculée avec l’ensoleillement du transit à la Q3.2. L’écart entre les deux méthodes correspond à 210 kW·h sur la ligne photovoltaïque.

> [!METHODE]
> Associer chaque puissance moyenne à sa durée de référence. Pour les panneaux, la moyenne pendant l’ensoleillement s’applique aux heures ensoleillées. Avec une moyenne calculée sur tout le temps de navigation, on multiplierait par les heures de navigation.

### Q3.6

> [!INDICATION]
> Convertir le besoin en énergie en kW·h pour exploiter la consommation spécifique des générateurs.

> [!INDICATION]
> La multiplication donne une masse. L’exprimer dans l’unité utilisée pour le prix du fioul avant de calculer la dépense.

#### Solution

L’énergie à fournir par les générateurs diesel serait de 110 000 kW·h. Leur consommation moyenne vaut 0,215 kg de fioul par kW·h.

$$m_{\mathrm{fioul}} = E_{\mathrm{gl}}\,\mathrm{Cons}_{\mathrm{moy}}$$

$$m_{\mathrm{fioul}} = 110\,000 \times 0{,}215\ \mathrm{kg}$$

$$m_{\mathrm{fioul}} = 23{,}65\ \mathrm{t}$$

$$C_{\mathrm{fioul,transit}} = m_{\mathrm{fioul}} C_{\mathrm{fioul}}$$

$$\boxed{C_{\mathrm{fioul,transit}} = 23\,650\ \text{euros}}$$

> [!METHODE]
> Partir de l’unité du résultat. En multipliant les kW·h par des kg par kW·h, il reste des kg. Pour passer à des euros à partir d’un prix en euros par tonne, convertir cette masse en tonnes.

### Q3.7

> [!INDICATION]
> Comparer l’énergie renouvelable de l’énoncé au besoin global sur le même transit. Écrire les deux énergies dans la même unité, puis confronter la part trouvée à l’intervalle annoncé.

#### Solution

$$p = \frac{E_{\mathrm{emb}}}{E_{\mathrm{gl}}}\times 100$$

$$p = \frac{72}{110}\times 100$$

$$\boxed{p \simeq 65{,}5\ \%}$$

Cette part se situe **dans l’intervalle de 40 à 75 %** indiqué dans la mise en situation. L’énergie restituée par les batteries provient des équipements qui les ont chargées.

> [!PIEGE]
> Les batteries conservent une partie de l’énergie déjà produite. Dans le bilan de production, compter chaque kW·h à la source.

### Q3.8

> [!INDICATION]
> Identifier la quantité d’énergie diesel que remplace la production embarquée. Appliquer à cette énergie la consommation de fioul par kW·h et le prix par tonne.

#### Solution

La production embarquée remplace 72 000 kW·h de production diesel. La masse de fioul économisée vaut

$$m_{\text{évitée}} = E_{\mathrm{emb}}\,\mathrm{Cons}_{\mathrm{moy}}$$

$$m_{\text{évitée}} = 72\,000 \times 0{,}215\ \mathrm{kg}$$

$$m_{\text{évitée}} = 15{,}48\ \mathrm{t}$$

$$C_{\mathrm{gain}} = m_{\text{évitée}} C_{\mathrm{fioul}}$$

$$\boxed{C_{\mathrm{gain}} = 15\,480\ \text{euros par transit}}$$

On peut vérifier l’économie à partir du coût restant. Les générateurs fournissent encore 38 MW·h, ce qui représente 8,17 t de fioul et une dépense de 8 170 €.

$$C_{\mathrm{gain}} = (23\,650 - 8\,170)\ \text{euros}$$

### Q3.9

> [!INDICATION]
> Rapporter l’investissement aux économies calculées pour un transit. Interpréter l’unité du quotient.

> [!INDICATION]
> Pour passer en années, expliciter le rythme annuel auquel on suppose que ces économies se répètent et placer le résultat dans la grille de décision.

#### Solution

Avec $I$ l’investissement et $n$ le nombre annuel de transits équivalents, le temps de retour simple s’écrit

$$t_{\mathrm{retour}} = \frac{I}{n C_{\mathrm{gain}}}$$

L’investissement de 690 000 € représente environ **44,6 transits équivalents** de 21 jours.

$$N_{\mathrm{transits}} = \frac{690\,000}{15\,480}$$

En prolongeant le profil du transit sur une année entière, on obtient $n = 365/21$ transits équivalents par an.

$$t_{\mathrm{retour}} = \frac{690\,000}{(365/21)\times 15\,480}\ \mathrm{ans}$$

$$\boxed{t_{\mathrm{retour}} \simeq 2{,}56\ \mathrm{ans}}$$

La qualification est alors **« Discutable »**, car le retour intervient entre deux et trois ans. Les **300 jours du DT4 concernent la collecte**. Si on pose l’hypothèse de 300 jours par an au régime du transit étudié, le retour passe à environ **3,12 ans**, soit **« Rejetée »**. La cadence annuelle des transits est nécessaire pour trancher entre ces scénarios.

Pour rester à trois ans ou moins avec le même gain unitaire, le nombre annuel de transits équivalents doit atteindre le seuil suivant.

$$n_{\mathrm{seuil}} = \frac{690\,000}{3\times 15\,480}$$

Cela correspond à environ 14,86 transits équivalents par an, soit environ 312 jours au régime étudié. Il faudrait donc 15 transits s’ils devaient tous être comptés en voyages complets.

> [!METHODE]
> Un coût en euros divisé par une économie en euros par an donne une durée en années. Vérifier cette unité avant de comparer le résultat aux seuils de décision.

## Partie 4 — Comment choisir les matériaux les plus adéquats pour la construction de la coque ?

Une grille de décision permet de comparer les matériaux selon plusieurs critères. Dans le DR3, les critères ont le même poids. Le signe traduit le caractère favorable ou défavorable d’une propriété dans l’usage envisagé.

### Q4.1

> [!INDICATION]
> Utiliser le DT5 pour vérifier chaque case comme dans la ligne « Bois ». Pour l’entretien et la masse, déterminer quel niveau facilite l’exploitation du bateau.

#### Solution

Un entretien léger et une masse faible donnent chacun un point. La résistance aux chocs, la capacité de charge et la recyclabilité donnent un point lorsqu’elles sont jugées favorables dans le DT5.

| Matériau | Résistance aux chocs | Entretien | Capacité de charge | Recyclabilité | Masse | Total |
|---|---:|---:|---:|---:|---:|---:|
| Bois | −1 | −1 | −1 | +1 | +1 | **−1** |
| Fibre de verre | −1 | −1 | −1 | −1 | +1 | **−3** |
| Aluminium | −1 | −1 | −1 | +1 | +1 | **−1** |
| Acier | +1 | −1 | +1 | +1 | −1 | **+1** |

### Q4.2

> [!INDICATION]
> Comparer les totaux, puis relier les meilleures caractéristiques du matériau retenu aux chocs possibles et aux charges à transporter.

#### Solution

**L’acier est retenu** avec le meilleur total, +1. Il résiste aux chocs lors de la navigation côtière, supporte les charges lourdes du Manta et se recycle facilement. La comparaison tient compte de sa masse élevée et de l’entretien requis pour limiter la corrosion.

> [!METHODE]
> Donner le score total et citer les critères les plus déterminants pour l’usage. Ici, la navigation côtière et le port des équipements permettent de justifier le résultat de la grille.

## Partie spécifique — Systèmes d’information et numérique

## Partie A — Comment contrôler de façon optimale la turbine à air chaud ?

Le diagramme de séquence ordonne les messages dans le temps. L’algorigramme traduit ces messages en actions et en tests, puis le chronogramme donne l’évolution de la grandeur commandée en fonction du temps.

### QA.1

> [!INDICATION]
> Suivre le DTS1 de haut en bas. Repérer le remplissage de l’incinérateur et utiliser la case déjà renseignée du DRS1 pour placer les actions qui l’entourent.

> [!INDICATION]
> Faire correspondre les deux commandes envoyées au ventilateur avec les deux branches de température du DRS1.

#### Solution

Compléter le DRS1 de haut en bas dans l’ordre suivant.

| Emplacement | Action à inscrire |
|---|---|
| Premier rectangle après « Début » | **Mise en marche par l’opérateur** |
| Deuxième rectangle | **Démarrage et autotest** |
| Rectangle après l’alimentation en déchets plastiques | **Préchauffage turbine à air chaud et allumage incinérateur** |
| Branche prise au-delà du premier seuil | **Réglage ventilateur 50 %** |
| Branche prise au-delà du second seuil | **Réglage ventilateur 100 %** |

Le DTS1 donne l’ordre des actions. Pour le tracé demandé sur les documents réponses, le premier seuil est **250 °C**, valeur imprimée sur le DRS1. Le DTS1 indique 200 °C à cette étape. Le second seuil vaut **600 °C** sur les deux documents.

### QA.2

> [!INDICATION]
> Repérer les franchissements des deux seuils du document réponse sur la courbe de température. Projeter verticalement ces points sur le repère de vitesse.

> [!INDICATION]
> Entre deux franchissements, conserver le dernier réglage donné au ventilateur.

#### Solution

Sur le DRS2, reporter verticalement sur l’axe du temps les intersections de la courbe de température avec les niveaux 250 °C et 600 °C. Les intersections se situent environ aux troisième et sixième verticales pointillées après l’origine. Reproduire les deux instants sur le graphe de vitesse et tracer les paliers.

| Plage parcourue pendant le démarrage | Vitesse du ventilateur |
|---|---:|
| Jusqu’à 250 °C inclus | **0 %** |
| Au-delà de 250 °C et jusqu’à 600 °C inclus | **50 %** |
| Au-delà de 600 °C | **100 %** |

Les deux sauts sont verticaux. Le palier à 50 % se place à mi-hauteur entre 0 % et 100 %. L’axe du temps du DRS2 est dépourvu de graduations chiffrées.

> [!METHODE]
> Sur un chronogramme à deux axes de temps alignés, les transitions des deux signaux se reportent sur la même verticale. L’instant de changement peut se lire par son alignement avec la courbe, même si l’axe du temps est dépourvu de valeurs numériques.

## Partie B — Comment valider la chaîne d’acquisition de la température des gaz de combustion afin de contrôler la turbine à air chaud ?

La chaîne relie la température physique à une tension, puis à un code entier. Un gain adapte l’amplitude de la tension à la plage d’entrée du convertisseur. Le nombre de bits fixe le nombre de valeurs numériques disponibles.

### QB.1

> [!INDICATION]
> Suivre sur le DTS2 le circuit des gaz de combustion dans le sens de circulation jusqu’à l’échangeur. Lire le capteur en amont, sur le circuit des gaz.

#### Solution

Sur le DTS2, suivre la conduite des gaz de combustion après la chambre de mélange et avant l’échangeur. L’afficheur placé sur cette conduite indique **800 °C** pour le capteur **TT-W2003**, désigné « TT W2003 » sur l’écran et référencé avec un tiret dans la nomenclature du DTS3.

### QB.2

> [!INDICATION]
> Identifier le type du capteur avec la nomenclature. Comparer ensuite la température relevée à la plage que le DTS3 donne pour chaque technologie.

#### Solution

Le capteur TT-W2003 est un **thermocouple de type K** d’après le DTS3. Sa plage couvre les 800 °C atteints à l’entrée de l’échangeur. La plage typique de la PT100 donnée par le sujet s’arrête à 600 °C. **Le thermocouple K est donc adapté à ce point de mesure.**

> [!METHODE]
> Le thermocouple délivre une tension liée à l’écart de température entre ses jonctions par effet Seebeck. La PT100 est une résistance en platine dont la valeur à 0 °C est de 100 Ω. Pour justifier un capteur, vérifier d’abord que sa plage couvre le point de mesure demandé.

### QB.3

> [!INDICATION]
> Repérer l’opération qui transforme une tension continue en valeur codée. Déterminer la nature des signaux de part et d’autre de ce bloc.

#### Solution

| Emplacement dans le DRS3 | Nature |
|---|---|
| Tension $V_{\mathrm{th}}$ à l’entrée de l’amplificateur | **Analogique** |
| Tension $V_e$ entre l’amplificateur et le convertisseur | **Analogique** |
| Mot $N$ entre le convertisseur et le registre | **Numérique** |

Les deux tensions varient continûment. Le convertisseur fournit un code entier sur 14 bits.

### QB.4

> [!INDICATION]
> Compter les mots binaires possibles à partir du nombre de bits. Tenir compte du code zéro pour en déduire la plus grande valeur.

> [!INDICATION]
> Utiliser l’unité associée à un pas du code pour passer de la valeur entière à la température.

#### Solution

Un convertisseur de $n$ bits offre $2^n$ codes, à partir du code zéro.

$$N_{\mathrm{max}} = 2^n - 1$$

$$N_{\mathrm{max}} = 2^{14} - 1$$

$$\boxed{N_{\mathrm{max}} = 16\,383}$$

Une unité du code correspond à un dixième de degré Celsius.

$$T_{\mathrm{max}} = N_{\mathrm{max}} \times 0{,}1\,^\circ\mathrm{C}$$

$$\boxed{T_{\mathrm{max}} = 1\,638{,}3\,^\circ\mathrm{C}}$$

> [!METHODE]
> Avec deux bits, on dispose des quatre codes `00`, `01`, `10` et `11`, soit des entiers de 0 à 3. Ce départ à zéro explique l’écart d’une unité entre le nombre de codes et la plus grande valeur.

### QB.5

> [!INDICATION]
> Exprimer en dixièmes de degré la température relevée à l’écran. Comparer le code nécessaire au plus grand code que le convertisseur peut fournir.

#### Solution

Pour représenter au dixième de degré la température maximale à l’entrée de l’échangeur (800 °C au capteur TT-W2003 du DTS2), le code requis est

$$N_{\mathrm{requis}} = \frac{T}{0{,}1\,^\circ\mathrm{C}}$$

$$N_{\mathrm{requis}} = 8\,000$$

Le code 8 000 est inférieur à 16 383. **Le convertisseur à 14 bits permet donc de coder les 800 °C au dixième de degré**, avec le réglage de gain prévu.

### QB.6

> [!INDICATION]
> Sur le DRS4, partir de la température maximale donnée pour la suite. Utiliser la caractéristique du thermocouple repéré à la QB.2 et lire l’unité de l’ordonnée.

> [!INDICATION]
> Pour fixer le gain, associer la tension lue à la limite haute de la plage d’entrée du convertisseur. Exprimer les deux tensions dans la même unité.

#### Solution

Sur le DRS4, tracer la verticale depuis 1 638 °C jusqu’au prolongement pointillé de la caractéristique du thermocouple K. Tracer l’horizontale depuis l’intersection jusqu’à l’axe des tensions. On lit environ **65 à 66 mV**, soit environ 65,5 mV.

Pour utiliser la pleine échelle du convertisseur, l’amplificateur doit fournir 10 V pour cette tension.

$$K = \frac{V_{e,\mathrm{max}}}{V_{\mathrm{th}}(T_{\mathrm{max}})}$$

$$K \simeq \frac{10}{0{,}0655}$$

$$\boxed{K \simeq 153}$$

Sur la partie rectiligne de la courbe, on lit environ 40 mV à 1 000 °C. La pente du modèle vaut environ 0,040 mV par degré, ce qui permet de contrôler l’ordre de grandeur de la lecture sur les pointillés. Le gain est sans unité car il s’obtient par le rapport de deux tensions.

### QB.7

> [!INDICATION]
> Vérifier successivement la plage du capteur, l’adaptation de la tension, la résolution du convertisseur et la taille du registre.

#### Solution

**La chaîne est dimensionnée pour la mesure à 800 °C dans le modèle du sujet.** Le thermocouple K couvre cette température. Le gain d’environ 153 adapte la faible tension du capteur à l’entrée 0–10 V. Le convertisseur code au dixième de degré et le registre de 16 bits peut stocker ses 14 bits de sortie. Le dixième de degré désigne ici la résolution numérique. L’exactitude de la mesure dépend aussi des tolérances du capteur et du conditionnement.

On peut vérifier le pas en température à partir de la tension de pleine échelle. Pour un convertisseur de 14 bits, un écart d’un code à l’entrée vaut environ

$$q_V = \frac{10\ \mathrm{V}}{2^{14}}$$

$$q_V \simeq 0{,}61\ \mathrm{mV}$$

Dans le modèle linéarisé du DRS4, le gain porte la pente du thermocouple à environ 6,1 mV/°C en entrée du convertisseur. Le quotient du pas en tension par cette pente donne environ 0,1 °C par code.

## Partie C — Comment faire communiquer tous les éléments de contrôle et de pilotage du WECU ?

Une adresse IPv4 compte 32 bits. Le préfixe de sous-réseau fixe la partie réseau, tandis que les bits restants identifient l’hôte. Dans l’échange Modbus/TCP présenté par le DTS4, un client demande une donnée et un serveur répond en renvoyant les octets du registre lu.

### QC.1

> [!INDICATION]
> Appliquer le préfixe /24 à l’une des adresses du schéma. Pour compter les places, retirer les adresses réservées, puis celles des équipements présents.

#### Solution

Le masque /24 conserve les trois premiers octets des adresses IPv4 du schéma. Le réseau est **192.168.110.0/24**. Les adresses se terminant par 0 et 255 sont réservées au réseau et à la diffusion.

$$N_{\text{hôtes}} = 2^{32-24}-2$$

$$N_{\text{hôtes}} = 254$$

$$N_{\mathrm{libres}} = N_{\text{hôtes}}-7$$

$$\boxed{N_{\mathrm{libres}} = 247}$$

### QC.2

> [!INDICATION]
> Tester les nombres entiers de bits d’hôte en commençant par les petites valeurs. Tenir compte de l’adresse de réseau et de celle de diffusion.

> [!INDICATION]
> Vérifier ensuite si les adresses de départ peuvent appartenir à ce même sous-réseau.

#### Solution

Avec $h$ bits d’hôte, un sous-réseau fournit $2^h-2$ adresses attribuables. Trois bits donnent 6 adresses, quatre bits en donnent 14. **Le plus petit sous-réseau pour sept équipements, avec réadressage, est donc un /28, de masque 255.255.255.240.** Il reste sept adresses attribuables.

Les adresses du schéma doivent alors être regroupées dans un même bloc de 16 adresses. Si elles sont toutes imposées, **le /24 reste nécessaire**. En /25, elles se trouvent dans le bloc de 192.168.110.128 à 192.168.110.255, où l’adresse 192.168.110.128 du contrôleur CEMS deviendrait réservée au réseau. Un masque plus long séparerait les équipements en plusieurs sous-réseaux.

Par exemple, en choisissant 192.168.110.128/28, les adresses d’hôte vont de 192.168.110.129 à 192.168.110.142. L’adresse 192.168.110.143 sert à la diffusion. Sept équipements peuvent recevoir une adresse dans cet intervalle.

> [!METHODE]
> Un préfixe /28 découpe le dernier octet en blocs de 16 valeurs contiguës. Pour chaque bloc, exclure ses deux bornes du plan d’adressage des hôtes.

### QC.3

> [!INDICATION]
> Lire les colonnes source et destination de la ligne 3. Reporter les deux adresses sur le schéma du WECU pour retrouver les noms des équipements.

#### Solution

Sur la ligne 3 de la capture, la colonne source indique **192.168.110.131**, l’**IHM d’affichage des données**. La colonne destination indique **192.168.110.138**, le **contrôleur de la turbine à air chaud**.

### QC.4

> [!INDICATION]
> Chercher l’émetteur de la ligne qui porte l’indication `Query`. Utiliser le rôle client indiqué dans le DTS4.

#### Solution

La ligne 3 est marquée `Query`. Son émetteur est **l’IHM d’affichage des données**, qui joue le rôle de client Modbus. Le contrôleur de la turbine, serveur, répond à cette requête.

### QC.5

> [!INDICATION]
> Isoler les douze octets surlignés et les regrouper dans l’ordre des champs, en suivant la taille de chaque champ du DTS4.

> [!INDICATION]
> Utiliser la colonne des adresses de registres du DTS3 pour retrouver le capteur.

#### Solution

Les octets surlignés sont `00 D2 00 00 00 06 01 03 00 0C 00 01`. Le découpage suit les longueurs de champs données dans le DTS4.

| DRS5, tableau 1 | ID transaction | ID protocole | Longueur | ID unité | Code fonction | Adresse du premier registre | Nombre de registres |
|---|---|---|---|---|---|---|---|
| Hexa | `00 D2` | `00 00` | `00 06` | `01` | `03` | `00 0C` | `00 01` |
| Décimal | 210 | 0 | 6 | 1 | 3 | 12 | 1 |

La lecture porte sur un registre à l’adresse `0x000C`. D’après le DTS3, il correspond au capteur **TT-W2003**, qui mesure la température des gaz de combustion à l’entrée de l’échangeur air/gaz.

> [!METHODE]
> Le champ « Longueur » compte les octets qui le suivent, à partir de l’ID unité. Vérifier ce nombre permet de contrôler le découpage de la trame. Le nombre de registres demandés est porté par un champ distinct.

### QC.6

> [!INDICATION]
> Retrouver le début de la zone surlignée. Après l’en-tête et le code fonction, lire le nombre d’octets de données, puis le contenu correspondant.

#### Solution

La réponse reprend l’ID de transaction et le code fonction. Son champ de longueur vaut cinq octets. Après l’ID d’unité et le code fonction, l’octet `02` annonce les deux octets de données.

| DRS5, tableau 2 | ID transaction | ID protocole | Longueur | ID unité | Code fonction | Nombre d’octets | Contenu du registre |
|---|---|---|---|---|---|---|---|
| Hexa | `00 D2` | `00 00` | `00 05` | `01` | `03` | `02` | **`19 3D`** |

Les cinq octets après le champ « Longueur » comprennent l’ID d’unité, le code fonction, le nombre d’octets renvoyés et les deux octets de la valeur. Ce comptage confirme que `19 3D` est le contenu du registre.

### QC.7

> [!INDICATION]
> Comparer le nombre de bits disponibles dans un octet avec la taille du code de sortie du convertisseur.

#### Solution

Un octet, soit huit bits, peut coder un entier non signé jusqu’à 255. Le code du convertisseur peut atteindre 16 383, ce qui exige 14 bits. **Deux octets sont nécessaires** pour stocker ce code dans un registre de 16 bits.

### QC.8

> [!INDICATION]
> Développer le code hexadécimal en puissances de 16. Remplacer la lettre par sa valeur décimale.

> [!INDICATION]
> Le résultat de la conversion est un nombre de dixièmes de degré. Appliquer l’échelle du registre avant d’écrire la température.

#### Solution

Le registre contient `0x193D`. Le chiffre hexadécimal `D` vaut 13 en décimal.

$$N = 1\times16^3+9\times16^2+3\times16+13$$

$$N = 6\,461$$

$$T = N\times 0{,}1\,^\circ\mathrm{C}$$

$$\boxed{T = 646{,}1\,^\circ\mathrm{C}}$$

Une vérification octet par octet donne 25 pour `19` et 61 pour `3D`. On multiplie le poids fort par 256 avant d’ajouter le poids faible.

$$N = 25\times 256+61$$

### QC.9

> [!INDICATION]
> Comparer la température décodée à la limite de la partie C. Formuler la conclusion pour l’échange examiné.

#### Solution

La température de 646,1 °C est inférieure de 153,9 °C au maximum admissible de 800 °C. **La contrainte est respectée pour la mesure transmise dans cette réponse Modbus.**

## Bilan

Pour établir un **bilan de collecte ou d’énergie**, écrire l’unité recherchée, puis choisir la durée associée à chaque grandeur. Q2.3 et Q3.5 entraînent à passer d’un débit ou d’une puissance à une quantité. Q3.9 ajoute le choix d’un rythme annuel pour comparer une économie par transit à un seuil en années.

Pour passer d’une **consigne à une commande**, partir de l’événement qui déclenche la transition. Q A.1 et Q A.2 montrent comment la même transition se lit dans une séquence, une condition d’algorigramme et un saut de chronogramme.

Pour vérifier une **mesure numérique**, refaire le trajet de la donnée de bout en bout. Reprendre la plage du capteur, le gain de l’amplificateur, le nombre de codes et l’échelle du registre. Q B.4 et Q B.6 travaillent le dimensionnement, puis Q C.5–Q C.9 suivent la donnée dans l’échange jusqu’à la comparaison au seuil.

Pour le **réseau**, s’entraîner à trouver le premier et le dernier hôte d’un bloc IPv4, puis à vérifier que les adresses à conserver entrent dans ce bloc. Sur les trames, compter les octets par champ avant de convertir le contenu du registre.

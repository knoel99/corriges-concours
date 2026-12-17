# Bac technologique STI2D — 2I2D EE, Polynésie 2022 · MobyPost et l’hydrogène · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e6382c7027b186c5a9f13f0f0dd19e9dbc789ddb#diff-803eb8be5dce7bddc834abcb666867c0846cc906823fd04f4bc833cae1835a02) |

## Présentation du sujet

Cette épreuve de 4 heures étudie le remplacement de deux-roues thermiques de La Poste par des quadricycles à pile à combustible. Elle met en jeu la production du dihydrogène, son stockage, la conversion de l’énergie et le dimensionnement de la traction. Dans la partie spécifique, l’étude de sécurité demande de traduire une description fonctionnelle en algorigramme.

La **partie commune** vaut 12 points et occupe environ 2 h 30. Les parties 1, 2 et 4 sont obligatoires. La partie 3, consacrée au rendement d’une chaîne de stockage, et la partie 5, sur l’autonomie d’un refuge, constituent les deux options. Le candidat en traite une seule, et les deux sont corrigées ici. La **partie spécifique Énergies et environnement** vaut 8 points et occupe environ 1 h 30. Elle peut être traitée indépendamment de la partie commune.

Les relevés en Q1.1, Q2.1 à Q2.3 et QA.2, puis le calcul de vitesse synchrone en QB.3, sont de bons points d’entrée. Les bilans d’énergie et le document réponse DR2.2 demandent davantage de soin sur les unités. Garder du temps pour reporter les résultats dans les cadres de DR1.1, DR1.2, DR2.1 et DR2.2 lorsqu’ils sont concernés par le choix.

## Partie commune — L’hydrogène, vecteur énergétique d’avenir ?

Les premières questions suivent le dihydrogène de sa production à son stockage. Pour les deux options et l’étude commune du véhicule, il faut préciser où l’énergie est mesurée dans la chaîne, puis appliquer les rendements entre ces points.

## Partie 1 — Pourquoi utiliser la technologie à hydrogène dans une démarche de développement durable ?

**Rappel de cours.** Un vecteur énergétique permet de transporter ou de stocker une énergie obtenue lors d’une transformation préalable. Pour évaluer l’intérêt environnemental du dihydrogène, examiner à la fois l’origine de l’énergie de production et les rejets du véhicule pendant son usage.

### Q1.1

> [!INDICATION]
> Chercher l’objectif mondial dans le texte du DT1.1. Dans la mise en situation, retrouver l’origine de l’électricité utilisée pour fabriquer le dihydrogène et ce que devient celui-ci dans le véhicule.

#### Solution

Le DT1.1 donne **une réduction mondiale de 60 % des émissions de CO₂ à l’horizon 2050**. La mise en situation donne un autre chiffre, propre à La Poste, qui vise une baisse de 20 % de ses émissions d’ici 2025.

À bord, la pile fait réagir le dihydrogène avec le dioxygène de l’air. Elle fournit l’électricité de traction et forme de l’eau, **sans rejet direct de CO₂ par la pile**. Les tournées effectuées avec le MobyPost remplacent des tournées en deux-roues thermiques et évitent ainsi les rejets de CO₂ de ces moteurs à l’échappement. En amont, les panneaux photovoltaïques des plateformes fournissent de l’électricité à l’électrolyse de l’eau. Cette origine renouvelable réduit les émissions associées à la production du dihydrogène et renforce l’intérêt du remplacement.

> [!METHODE]
> Pour justifier une baisse des émissions, indiquer la transformation qui produit l’énergie de traction et la source utilisée pour fabriquer le carburant. Chaque élément de la justification correspond à une étape concrète.

### Q1.2

> [!INDICATION]
> Dans ce diagramme en colonnes empilées, chercher la tranche « Mobilité » pour l’année demandée et déterminer ce que représente la hauteur de toute la colonne.

> [!INDICATION]
> Pour obtenir le dénominateur à partir des valeurs du graphique, additionner les effectifs indiqués dans toutes les tranches de cette année.

#### Solution

La légende du DT1.2 associe « Mobilité » à la tranche de **165 Mt/an** en 2050. La somme des demandes par application correspond à la demande mondiale de dihydrogène pur.

$$D_{\mathrm{total}} = (75 + 68 + 165 + 83 + 120 + 68)\,\mathrm{Mt/an}$$

$$D_{\mathrm{total}} = 579\,\mathrm{Mt/an}$$

On divise la demande du secteur par la demande totale, exprimée dans la même unité.

$$p_{\text{mobilité}} = \frac{D_{\text{mobilité}}}{D_{\mathrm{total}}}$$

$$p_{\text{mobilité}} = \frac{165}{579}$$

$$\boxed{p_{\text{mobilité}} \approx 28{,}5\,\%}$$

Il s’agit d’une projection de la demande pour 2050. Le quotient est sans unité et sa conversion en pourcentage donne la part du secteur.

### Q1.3

> [!INDICATION]
> Repérer les familles d’énergie en haut du DT1.3, puis suivre leurs flèches vers les procédés de production. À quelle étape une filière carbonée émet-elle du CO₂ ?

#### Solution

Le DT1.3 distingue trois familles de sources.

- Les **énergies fossiles** comprennent le gaz, le charbon et le pétrole. Le schéma fait notamment apparaître des procédés de reformage.
- L’**énergie nucléaire** peut fournir l’électricité utilisée pour l’électrolyse.
- Les **énergies renouvelables** comprennent l’hydraulique, l’éolien, le solaire, la géothermie et la biomasse. Les premières peuvent fournir l’électricité. Le schéma associe la biomasse à des transformations thermochimiques et mentionne aussi des voies biologiques, par exemple avec certaines microalgues ou bactéries.

Une filière carbonée peut émettre du CO₂ par transformation de la matière première fossile ou par consommation d’énergie fossile pour la production. **Le bilan des émissions du véhicule dépend donc de la filière qui l’approvisionne en dihydrogène.**

## Partie 2 — Quels sont les éléments à prendre en compte pour satisfaire le déploiement de la technologie hydrogène de l’entreprise La Poste ?

Le diagramme d’exigences associe chaque fonction aux équipements qui la réalisent. Les caractéristiques de volume et de pression se lisent dans les blocs des équipements de stockage.

### Q2.1

> [!INDICATION]
> Dans le DT1.4, comparer les deux lignes de la présentation des produits. Relever la forme du stockage et le niveau de pression associé à chaque ligne.

#### Solution

Le premier produit stocke le dihydrogène **à l’état gazeux et à haute pression** dans un réservoir léger résistant mécaniquement. Le second utilise un **stockage à hydrures**, où le dihydrogène est incorporé à un matériau solide. Ce deuxième stockage fonctionne à basse pression et le DT1.4 l’associe à une gestion thermique.

### Q2.2

> [!INDICATION]
> Lire le volume et la pression dans chacun des deux blocs reliés à l’exigence « Stocker de l’hydrogène ». Relever aussi le nombre de réservoirs indiqué dans les intitulés.

#### Solution

| Bloc du DT1.5 | Volume indiqué | Pression indiquée |
| --- | ---: | ---: |
| Réservoir gazeux en composite polymère et fibre de carbone | **850 L** | **28 bar** |
| Deux réservoirs à hydrures en alliage d’aluminium | **5 L** | **3 bar** |

Le diagramme porte une seule mention « Volume = 5 litres » dans le bloc des deux réservoirs à hydrures. En lisant cette valeur comme une capacité unitaire, on obtient **10 L** pour les deux. Le volume géométrique d’un réservoir renseigne sur son encombrement. Pour déduire la masse de dihydrogène stockée, il faut aussi connaître les conditions de stockage du gaz ou la capacité massique de l’hydrure.

### Q2.3

> [!INDICATION]
> Suivre le lien qui arrive sur l’exigence « Produire de l’hydrogène ». Retrouver ensuite dans la fiche de l’appareil la transformation réalisée.

#### Solution

Le diagramme DT1.5 associe cette exigence à un **électrolyseur PEM**, identifié comme le **HyProvide P1** dans le DT1.6. La membrane échangeuse de protons intervient dans la décomposition de l’eau. L’énergie électrique alimente cette transformation, dont les produits sont le dihydrogène et le dioxygène.

$$2\,\mathrm{H_2O} \longrightarrow 2\,\mathrm{H_2} + \mathrm{O_2}$$

## Partie 3 (choix 1) — Quel est le rendement de la chaîne d’hydrogène « Power-to-H2-to-Power » ?

**Rappel de cours.** Une puissance multipliée par une durée donne une énergie. Le rendement d’une conversion est le rapport entre l’énergie utile en sortie et l’énergie reçue. Ici, toutes les étapes du Sankey se rapportent à **un kilogramme de dihydrogène**, ce qui permet de comparer directement les valeurs inscrites le long des branches.

### Q3.1

> [!INDICATION]
> Calculer combien de kilowattheures l’électrolyseur consomme en une heure. Relever dans le DT1.6 combien de kilogrammes sont produits pendant la même durée.

> [!INDICATION]
> Pour passer à une énergie par kilogramme, former un quotient dont l’unité est le kWh/kg.

#### Solution

Le DT1.6 indique un débit massique de dihydrogène de **0,08988 kg/h**. Avec une puissance de **5,5 kW**, l’énergie consommée en une heure est

$$E_{\mathrm{1h}} = P\,\Delta t$$

$$\boxed{E_{\mathrm{1h}} = 5{,}5\,\mathrm{kWh}}$$

La masse produite pendant cette heure est de 0,08988 kg. L’énergie massique de production est donc

$$E_{\text{électrolyseur}} = \frac{E_{\mathrm{1h}}}{m_{\mathrm{1h}}}$$

$$E_{\text{électrolyseur}} = \frac{5{,}5}{0{,}08988}\,\mathrm{kWh/kg_{H_2}}$$

$$\boxed{E_{\text{électrolyseur}} \approx 61{,}2\,\mathrm{kWh/kg_{H_2}}}$$

> [!METHODE]
> On peut aussi diviser directement la puissance en kW par le débit massique en kg/h. Le quotient a bien pour unité le kWh/kg.

### Q3.2

> [!INDICATION]
> Suivre le flux principal depuis le bord gauche. Localiser la branche qui descend lors du passage du gaz d’une pression à l’autre.

#### Solution

| Cadre à compléter sur le DR1.1 | Valeur pour un kilogramme de dihydrogène |
| --- | ---: |
| « Électricité initiale », à l’entrée du flux principal | **61,2 kWh** |
| « Détente », sur la branche de perte | **0,7 kWh** |

Les deux cadres portent le repère « Q2.6 » sur le document réponse. Leur position dans le diagramme indique le report à faire pour la Q3.2. La branche de détente représente l’énergie perdue, et l’énergie restante continue vers la pile.

### Q3.3

> [!INDICATION]
> Repérer la ligne « Consommation H₂ (g/kWh) » de la pile AIRCELL 1000 ACS. Exprimer en kilogrammes la masse de dihydrogène nécessaire pour produire 1 kWh. Combien de fois un kilogramme contient-il cette masse ?

#### Solution

Le DT1.7 donne **65 g de dihydrogène par kWh électrique produit**. On convertit la masse en kilogrammes avant de prendre l’inverse de cette consommation.

$$C_{\mathrm{PAC}} = 0{,}065\,\mathrm{kg_{H_2}/kWh}$$

$$E_{\mathrm{PAC}} = \frac{1}{C_{\mathrm{PAC}}}$$

$$E_{\mathrm{PAC}} = \frac{1}{0{,}065}\,\mathrm{kWh/kg_{H_2}}$$

$$\boxed{E_{\mathrm{PAC}} \approx 15{,}4\,\mathrm{kWh/kg_{H_2}}}$$

Sur le DR1.1, inscrire **15,4 kWh** dans le cadre de la branche « Électricité PàC », avant les pertes de la conversion électrique. Il porte le repère imprimé « Q2.7 ».

> [!METHODE]
> Écrire les unités avant de prendre l’inverse. Le kg/kWh mesure la consommation de combustible pour produire de l’électricité. Le kWh/kg mesure le service électrique obtenu à partir d’un stock de combustible.

### Q3.4

> [!INDICATION]
> Sur le DT1.8, placer 100 % sur l’axe horizontal et lire l’ordonnée de la courbe. Utiliser ensuite la définition du rendement pour remonter de la sortie électrique à l’énergie reçue par la pile.

> [!INDICATION]
> Sur le Sankey, regarder la différence entre le flux qui arrive à la pile et celui qui poursuit vers les convertisseurs.

#### Solution

L’axe horizontal indique la fraction de la puissance nominale. À l’abscisse 100 %, la courbe est un peu au-dessus de la graduation 50 % et donne **environ 52 % de rendement**. La pile restitue environ 15,4 kWh électriques par kilogramme de dihydrogène. En conservant la valeur de Q3.3 avant arrondi pour le calcul, on trouve

$$E_{\text{entrée,PAC}} = \frac{E_{\mathrm{PAC}}}{\eta_{\mathrm{PAC}}}$$

$$E_{\text{entrée,PAC}} \approx 29{,}6\,\mathrm{kWh/kg_{H_2}}$$

$$E_{\mathrm{pertes,PAC}} = E_{\text{entrée,PAC}} - E_{\mathrm{PAC}}$$

$$\boxed{E_{\mathrm{pertes,PAC}} \approx 14{,}2\,\mathrm{kWh/kg_{H_2}}}$$

Le bilan correspond au passage de 29,6 à 15,4 kWh du DR1.1. Inscrire **14,2 kWh** sur la branche « Pertes PàC », dans le cadre portant le repère « Q2.8 ».

### Q3.5

> [!INDICATION]
> Appliquer les deux rendements de conversion électrique à l’énergie en sortie de pile. Pour le rendement global, comparer le résultat à l’énergie électrique initiale.

> [!INDICATION]
> Sur le diagramme, classer les branches de pertes par quantité d’énergie, en gardant la même base d’un kilogramme.

#### Solution

Les rendements en cascade se multiplient. L’énergie de sortie de la pile est déjà déterminée à la Q3.3, et les deux rendements restant à appliquer sont 0,98 pour le DC/DC et 0,95 pour l’onduleur et le transformateur.

$$E_{\mathrm{finale}} = E_{\mathrm{PAC}}\,\eta_{\mathrm{DC/DC}}\,\eta_{\mathrm{DC/AC}}$$

$$E_{\mathrm{finale}} \approx 14{,}3\,\mathrm{kWh/kg_{H_2}}$$

$$\eta = \frac{E_{\mathrm{finale}}}{E_{\text{électrolyseur}}}$$

$$\eta \approx \frac{14{,}3}{61{,}2}$$

$$\boxed{\eta \approx 23{,}4\,\%}$$

Le ratio correspond au DR1.1. Le bilan des flux du diagramme complété est le suivant, pour un kilogramme de dihydrogène.

| Étape du Sankey | Énergie qui poursuit dans la chaîne (kWh) | Perte à l’étape (kWh) |
| --- | ---: | ---: |
| Électricité initiale | 61,2 | |
| Électrolyse | 30,3 | **30,9** |
| Détente | 29,6 | 0,7 |
| Pile à combustible | 15,4 | **14,2** |
| Conversion électrique jusqu’à la sortie | 14,3 | 1,1 |

L’électrolyseur et la pile sont **les deux principaux postes de pertes**. Dans ce fonctionnement, la chaîne restitue un peu moins du quart de l’électricité initiale. L’intérêt du dihydrogène pour un service donné dépend aussi de la capacité et de la durée de stockage nécessaires.

> [!PIEGE]
> Dans le produit des rendements, partir du bon point de la chaîne. Ici, les 15,4 kWh/kg sont mesurés après la pile. Le rendement de la pile a déjà été pris en compte dans ce flux de sortie.


## Partie 4 — Quelle est l’autonomie d’un véhicule à hydrogène MobyPost et quels sont ses avantages ?

On compare deux chaînes de traction pour les mêmes caractéristiques de roulage dans le modèle WLTP. L’énergie utile est celle qui est effectivement disponible aux roues. Pour l’estimer à partir de la masse de dihydrogène, il faut passer par l’énergie chimique du stock et le rendement de la chaîne de traction.

### Q4.1

> [!INDICATION]
> Utiliser l’expression déjà intégrée du DT1.10. Chercher la valeur du produit $S C_x$, le coefficient de roulement et la masse totale roulante dans le DT1.11.

> [!INDICATION]
> Exprimer 1 kWh en joules en convertissant les kilowatts en watts et les heures en secondes.

#### Solution

Le cycle WLTP impose un profil de vitesse qui comprend des phases d’accélération, de vitesse constante et de décélération. La formule du DT1.10 donne directement l’énergie utile en mégajoules pour 100 km. Les trois termes représentent les contributions aérodynamique, de roulement et d’accélération. Pour les deux véhicules, le DT1.11 donne $S C_x = 0{,}65\,\mathrm{m^2}$, $C_r = 0{,}012$ et $m = 685\,\mathrm{kg}$.

$$E_u = 19{,}2\,S C_x + 0{,}82\,C_r m + 0{,}011\,m$$

$$E_u = (19{,}2\times 0{,}65 + 0{,}82\times 0{,}012\times 685 + 0{,}011\times 685)\,\mathrm{MJ}$$

$$E_u \approx 26{,}76\,\mathrm{MJ}\text{ pour }100\,\mathrm{km}$$

Comme 1 kWh correspond à 1 000 W pendant 3 600 s, on obtient

$$1\,\mathrm{kWh} = 3{,}6\,\mathrm{MJ}$$

$$E_u \approx \frac{26{,}76}{3{,}6}\,\mathrm{kWh}\text{ pour }100\,\mathrm{km}$$

$$\boxed{E_u \approx 7{,}43\,\mathrm{kWh}\text{ pour }100\,\mathrm{km}}$$

### Q4.2

> [!INDICATION]
> Repérer dans le DT1.12 les masses de la batterie, de la pile, de son système de refroidissement et du DC/DC. Reprendre le périmètre de comparaison indiqué dans le tableau DR1.2.

> [!INDICATION]
> Former la somme des masses de la chaîne hybride et isoler la ligne des réservoirs. La pile et son refroidissement occupent une seule ligne du tableau.

#### Solution

Le total à respecter sur le DR1.2 est de 130 kg de part et d’autre. Les deux configurations ont les mêmes convertisseurs DC/AC, dont la masse se compense dans la comparaison. Les 65 kg de batteries relevés dans le DT1.12 concernent le véhicule à pile à combustible. Pour celui-ci, la pile et le refroidissement réunis pèsent

$$m_{\mathrm{ensemble\,PAC}} = m_{\mathrm{PAC}} + m_{\mathrm{refroidissement}}$$

$$m_{\mathrm{ensemble\,PAC}} = (5{,}2 + 5{,}1)\,\mathrm{kg}$$

$$m_{\mathrm{ensemble\,PAC}} = 10{,}3\,\mathrm{kg}$$

En retranchant la batterie, l’ensemble pile et le DC/DC, on détermine la masse disponible pour les réservoirs.

$$m_{\text{réservoirs}} = m_{\mathrm{total}} - m_{\mathrm{batteries}} - m_{\mathrm{ensemble\,PAC}} - m_{\mathrm{DC/DC}}$$

$$m_{\text{réservoirs}} = (130 - 65 - 10{,}3 - 1{,}8)\,\mathrm{kg}$$

$$\boxed{m_{\text{réservoirs}} = 52{,}9\,\mathrm{kg}}$$

| Ligne du DR1.2 | Électrique à batteries | Électrique à pile à combustible |
| --- | ---: | ---: |
| Batteries | 130 kg | 65 kg |
| Réservoirs à hydrures | Absent | **52,9 kg** |
| Pile et système de refroidissement | Absent | 10,3 kg |
| Convertisseurs DC/AC | Équipements identiques | Équipements identiques |
| Convertisseur DC/DC | Absent | 1,8 kg |
| Total des masses comptabilisées | 130 kg | 130 kg |

### Q4.3

> [!INDICATION]
> Pour passer de la masse d’hydrure à celle de dihydrogène, utiliser la capacité fournie en grammes par kilogramme d’hydrure.

> [!INDICATION]
> Mettre la masse de dihydrogène dans l’unité du pouvoir énergétique avant le calcul d’énergie. Appliquer le rendement à la dernière étape.

#### Solution

L’hypothèse sur la masse des réservoirs vides permet d’assimiler les 52,9 kg disponibles à de l’hydrure. Par kilogramme d’hydrure, le réservoir peut contenir 9 g de dihydrogène.

$$m_{\mathrm{H_2}} = c_{\mathrm{stockage}}\,m_{\mathrm{hydrures}}$$

$$m_{\mathrm{H_2}} = 9\,\mathrm{g/kg}\times 52{,}9\,\mathrm{kg}$$

$$m_{\mathrm{H_2}} \approx 476\,\mathrm{g}$$

Le pouvoir énergétique de 33 kWh/kg s’applique à environ 0,476 kg de dihydrogène. L’énergie est d’abord stockée sous forme chimique.

$$E_{\text{stockée}} = e_{\mathrm{H_2}}\,m_{\mathrm{H_2}}$$

$$E_{\text{stockée}} \approx 33\,\mathrm{kWh/kg_{H_2}}\times 0{,}4761\,\mathrm{kg_{H_2}}$$

$$E_{\text{stockée}} \approx 15{,}7\,\mathrm{kWh}$$

La chaîne jusqu’aux roues a un rendement de 0,32. Ce rendement multiplie l’énergie stockée pour donner l’énergie de sortie.

$$E_{\mathrm{roues}} = \eta\,E_{\text{stockée}}$$

$$\boxed{E_{\mathrm{roues}} \approx 5{,}0\,\mathrm{kWh}}$$

> [!PIEGE]
> Les deux masses en jeu diffèrent de deux ordres de grandeur. Le pouvoir énergétique se rapporte au dihydrogène seul. La capacité de stockage est, elle, rapportée à la masse de l’hydrure.

### Q4.4

> [!INDICATION]
> Reprendre les valeurs imposées après Q4.3 et distinguer l’énergie utile disponible à bord de la consommation utile pour une distance de référence.

#### Solution

Les 5 kWh issus de la pile et les 4,6 kWh des batteries sont déjà des énergies utiles. On peut donc les additionner. Dans le modèle du sujet, chaque trajet de 100 km demande 7,5 kWh.

$$E_{\mathrm{disponible}} = E_{\mathrm{pile,utile}} + E_{\mathrm{batteries,utile}}$$

$$E_{\mathrm{disponible}} = 9{,}6\,\mathrm{kWh}$$

$$d = 100\,\mathrm{km}\times\frac{E_{\mathrm{disponible}}}{E_{100\,\mathrm{km}}}$$

$$d = 100\,\mathrm{km}\times\frac{9{,}6}{7{,}5}$$

$$\boxed{d = 128\,\mathrm{km}}$$

Ces 128 km se rapportent à la comparaison énergétique fondée sur les valeurs imposées. Les 40 à 50 km annoncés dans la mise en situation décrivent les véhicules utilisés dans l’expérimentation.

### Q4.5

> [!INDICATION]
> Partir de l’autonomie obtenue. Dans le DT1.13, relever les avantages qui tiennent au stockage et au remplissage, puis ceux qui tiennent à la traction électrique.

#### Solution

L’énergie tirée du dihydrogène s’ajoute à celle des batteries et donne **128 km d’autonomie dans l’étude**. Dans les mêmes conditions de calcul, 4,6 kWh issus des seules batteries du véhicule donneraient environ 61 km. Le DT1.13 signale également un **remplissage rapide** et un impact plus faible des conditions climatiques sur l’usage. La technologie s’applique à des véhicules de puissances variées.

La traction électrique apporte un **couple disponible dès le démarrage**, un fonctionnement **silencieux** et un bon rendement du moteur. Le rejet de la pile à l’usage est de l’eau. L’énergie peut être produite localement, comme sur les plateformes où les panneaux photovoltaïques alimentent l’électrolyse.

> [!METHODE]
> Associer chaque avantage à son périmètre. Le bon rendement de la traction électrique concerne le moteur. Le bilan du stockage par dihydrogène de la partie 3 inclut aussi l’électrolyse et la pile.

## Partie 5 (choix 2) — Quelles perspectives énergétiques apporte l’utilisation de cette station à hydrogène sur un site isolé ?

Le refuge consomme 5,5 kWh par jour pour ses usages en 24 V continu et en 230 V alternatif. L’étude distingue la production photovoltaïque pendant la saison d’ouverture et l’énergie restituable à partir de dihydrogène stocké pendant la fermeture. Une irradiation exprimée en kWh par mètre carré et par jour représente une énergie incidente pour une surface et une durée données.

### Q5.1

> [!INDICATION]
> Délimiter les quatre mois d’ouverture avant de chercher le minimum dans le tableau d’irradiation du DT1.14.

> [!INDICATION]
> Partir de l’énergie reçue par un mètre carré. Passer à toute la surface puis à l’énergie électrique produite. Le rendement du local technique s’applique à cette dernière.

#### Solution

Le refuge est ouvert de juin à septembre. L’irradiation du DT1.14 est une valeur journalière moyenne par mois pour le plan étudié.

| Mois | Juin | Juillet | Août | Septembre |
| --- | ---: | ---: | ---: | ---: |
| Irradiation (kWh/m² par jour) | 5,62 | 5,37 | 4,91 | **4,03** |

Le minimum pendant l’ouverture correspond à **septembre**. Le DT1.15 donne une surface totale de 9,8 m² et un rendement des modules de 0,204. La conversion photovoltaïque fournit alors

$$E_{\mathrm{PV,min}} = H_{\min}\,S_{\mathrm{totale}}\,\eta_{\mathrm{PV}}$$

$$E_{\mathrm{PV,min}} = (4{,}03\times 9{,}8\times 0{,}204)\,\mathrm{kWh/j}$$

$$\boxed{E_{\mathrm{PV,min}} \approx 8{,}06\,\mathrm{kWh/j}}$$

Après régulation, stockage par batteries et conversion vers les appareils, le rendement global du local technique est de 70 % pour le système initial.

$$E_{\mathrm{usages,min}} = \eta_{\mathrm{local}}\,E_{\mathrm{PV,min}}$$

$$E_{\mathrm{usages,min}} \approx (0{,}70\times 8{,}06)\,\mathrm{kWh/j}$$

$$\boxed{E_{\mathrm{usages,min}} \approx 5{,}64\,\mathrm{kWh/j}}$$

### Q5.2

> [!INDICATION]
> Comparer la valeur obtenue en septembre aux besoins totaux des usages. Le tableau d’irradiation renseigne-t-il sur les journées les plus défavorables ou sur une moyenne mensuelle ?

#### Solution

Les apports couvrent les besoins **en moyenne pour chaque mois d’ouverture**, puisque même septembre fournit environ 5,64 kWh par jour pour un besoin de 5,5 kWh. La marge est faible.

$$E_{\mathrm{marge}} = E_{\mathrm{usages,min}} - E_{\mathrm{besoins}}$$

$$E_{\mathrm{marge}} \approx 0{,}14\,\mathrm{kWh/j}$$

Pendant plusieurs jours couverts, la production peut rester sous la consommation jusqu’à épuisement des batteries. **Un stockage de plus grande capacité est pertinent** pour conserver l’énergie excédentaire des périodes favorables et la restituer sur les jours de déficit. La réserve requise dépend de la durée et de l’ampleur du déficit.

### Q5.3

> [!INDICATION]
> Relever la capacité des deux réservoirs et la consommation spécifique de la pile du refuge dans le DT1.15. Harmoniser les unités avant de déterminer combien de kilowattheures le stock peut fournir.

#### Solution

Les deux réservoirs pleins stockent chacun 2,3 kg de dihydrogène, soit **4,6 kg au total**. La pile du refuge, AIRCELL 2000 ACS, consomme **65 g de dihydrogène par kWh électrique produit**. Il faut une masse de 0,065 kg pour chaque kilowattheure disponible en sortie de pile.

$$E_{\mathrm{PAC,total}} = \frac{m_{\mathrm{H_2,total}}}{C_{\mathrm{PAC}}}$$

$$E_{\mathrm{PAC,total}} = \frac{4{,}6}{0{,}065}\,\mathrm{kWh}$$

$$\boxed{E_{\mathrm{PAC,total}} \approx 70{,}8\,\mathrm{kWh}}$$

### Q5.4

> [!INDICATION]
> Repérer le rendement global sur le synoptique après installation. Calculer la quantité qui arrive aux usages, puis répartir cette énergie à raison d’une consommation journalière constante.

#### Solution

En sortie de pile, l’électricité passe par le convertisseur DC/DC à 95 %, les batteries à 80 % et l’un des convertisseurs vers les usages à 95 %. Le produit de ces rendements vaut environ 72 %. C’est la valeur fournie par le synoptique pour passer de l’énergie électrique issue de la pile à celle que reçoivent les appareils.

$$E_{\mathrm{usages}} = \eta_{\mathrm{global}}\,E_{\mathrm{PAC,total}}$$

$$E_{\mathrm{usages}} \approx (0{,}72 \times 70{,}77)\,\mathrm{kWh}$$

$$\boxed{E_{\mathrm{usages}} \approx 51{,}0\,\mathrm{kWh}}$$

On rapporte cette énergie au besoin de 5,5 kWh par jour pour estimer l’autonomie avec les réservoirs pleins en début de saison, à partir du stock seul.

$$t_{\mathrm{autonomie}} = \frac{E_{\mathrm{usages}}}{E_{\mathrm{jour}}}$$

$$\boxed{t_{\mathrm{autonomie}} \approx 9{,}3\,\mathrm{jours}}$$

**Le stock de 4,6 kg couvre environ 9,3 jours**, une durée inférieure aux 11 à 12 jours visés. Un apport solaire pendant la période de décharge contribuerait à couvrir la consommation et allongerait cette durée.

### Q5.5

> [!INDICATION]
> Remonter la chaîne à partir de la cible d’autonomie. Calculer le besoin des appareils sur 12 jours, puis convertir ce besoin en masse de dihydrogène à stocker.

#### Solution

Une solution est de dimensionner une réserve plus grande. Les appareils demandent **66 kWh sur 12 jours**. La pile doit fournir davantage à sa sortie, à cause des pertes de conversion après la pile.

$$E_{\mathrm{PAC,12j}} = \frac{12\,\mathrm{j}\,E_{\mathrm{jour}}}{\eta_{\mathrm{global}}}$$

$$E_{\mathrm{PAC,12j}} \approx 91{,}7\,\mathrm{kWh}$$

$$m_{\mathrm{H_2,12j}} = C_{\mathrm{PAC}}\,E_{\mathrm{PAC,12j}}$$

$$\boxed{m_{\mathrm{H_2,12j}} \approx 5{,}96\,\mathrm{kg}}$$

Le manque est d’environ 1,36 kg par rapport aux 4,6 kg du site. **Un troisième réservoir de même capacité utile** porterait le stock à 6,9 kg et l’autonomie calculée à environ 13,9 jours. Le calcul suppose que le stock supplémentaire a été constitué pendant la fermeture et que le besoin quotidien reste de 5,5 kWh.


## Partie spécifique — Énergies et environnement

La partie A suit le signal du détecteur jusqu’aux avertisseurs et au circuit de coupure. La partie B suit l’énergie de la batterie jusqu’aux roues et utilise les grandeurs mécaniques du document réponse.

## Partie A — Mise en œuvre du dispositif de sécurité et de détection de fuites d’hydrogène dans la station MAHYTEC

**Rappel de cours.** La LIE est la concentration minimale en volume à partir de laquelle le gaz peut être enflammé dans l’air. Une valeur en % LIE exprime la concentration mesurée en proportion de cette limite. Quand deux seuils déclenchent des actions de priorité différente, commencer par regarder l’ordre des tests dans l’algorigramme.

### QA.1

> [!INDICATION]
> Suivre le trajet « Faible débit de fuite » en milieu confiné dans le DT2.1. Que peut-il se passer si le gaz rencontre une source d’allumage après s’être mélangé à l’air ?

#### Solution

La petite taille des molécules de dihydrogène favorise les fuites par un défaut d’étanchéité. Dans un local confiné, la dispersion est limitée. **Même une fuite de faible débit peut créer une accumulation** et produire avec l’air un mélange inflammable. Si ce mélange s’enflamme, il peut provoquer une **déflagration**, voire une **détonation**, comme le montre le DT2.1.

Pour une fuite de fort débit, le document indique aussi la possibilité d’un **jet enflammé** en cas d’inflammation immédiate. L’absence de couleur et d’odeur du dihydrogène justifie la mesure en continu par un détecteur.

### QA.2

> [!INDICATION]
> Repérer les lignes « Hydrogène » du DT2.3. Sur la ligne de la cellule électrochimique, lire la gamme et relever la colonne cochée pour la sortie du détecteur.

#### Solution

Pour le dihydrogène, le DT2.3 propose une cellule **catalytique (CAT)** ou **électrochimique (EC)**. La gamme de la cellule électrochimique est de **0 à 2 000 ppm de dihydrogène**. La colonne cochée pour cette cellule correspond au détecteur **OLCT 100 XP** de la fiche DT2.2, intitulé « OLC100-XP » dans le tableau DT2.3. Sa sortie linéaire **4–20 mA** est compatible avec l’entrée utilisée sur la MX32.

> [!METHODE]
> Vérifier successivement le gaz, la gamme de mesure et la nature de la sortie électrique. Pour cette question, la gamme se lit en ppm et le type de sortie en milliampères.

### QA.3

> [!INDICATION]
> Le parallélogramme est une entrée de données. Dans chacun des deux rectangles, reporter l’action associée au seuil testé immédiatement avant.

> [!INDICATION]
> Le DR2.1 commence par le seuil le plus haut. Lorsqu’il est dépassé, vérifier aussi si la condition de déclenchement des alarmes est satisfaite selon le DT2.4.

#### Solution

Le premier cadre se complète par **« Lire la valeur mesurée par le détecteur de dihydrogène »**. L’algorigramme teste ensuite cette valeur avec les seuils affichés sur le DR2.1.

| Chemin dans l’algorigramme | Action |
| --- | --- |
| Mesure supérieure à 0,8 % LIE | **Activer le relais KA1**. Il commande la coupure de l’alimentation des électrovannes, qui arrête la circulation du dihydrogène. Le dépassement du seuil 1 déclenche aussi les alarmes sonore et visuelle. |
| Mesure supérieure à 0,4 % LIE et inférieure ou égale à 0,8 % LIE | **Déclencher les alarmes sonore et visuelle de la centrale MX32.** |
| Mesure inférieure ou égale à 0,4 % LIE | Poursuivre vers la fin du cycle sans déclenchement. |

Les losanges du DR2.1 emploient des tests stricts. Une valeur exactement égale à 0,8 % LIE emprunte donc la branche d’alarme du premier seuil. Le système reprend la mesure à chaque cycle de surveillance.

> [!PIEGE]
> Le DT2.4 associe 4 000 ppm à 0,4 % LIE et 8 000 ppm à 0,8 % LIE. Ces conversions directes de ppm donnent 0,4 % et 0,8 % **en volume**. Pour exprimer un pourcentage de la LIE, il faut rapporter une concentration à la LIE du gaz. Les deux valeurs en ppm dépassent aussi le maximum de **2 000 ppm** de la cellule électrochimique choisie en QA.2. Pour compléter l’algorigramme, on conserve les tests imprimés sur le DR2.1.

## Partie B — Vérification de la conception détaillée de la chaîne de traction du véhicule électrique à pile à combustible (VEPAC)

**Rappel de cours.** Pour une force de traction, la puissance mécanique est le produit de la force par la vitesse dans sa direction. En rotation, elle est le produit du couple par la vitesse angulaire. Côté batterie, la puissance électrique continue est le produit de la tension par le courant.

### QB.1

> [!INDICATION]
> Dans le DR2.2, relever les cases vides des situations 1 et 2. Commencer par l’effort dû à la pente, puis additionner les quatre contributions à l’effort des moteurs.

> [!INDICATION]
> Pour la puissance, convertir les tours par minute en radians par seconde. Utiliser les couples donnés par le tableau.

#### Solution

La composante du poids dans la direction de la pente a pour module

$$F_{\mathrm{pente}} = m g\,\sin\alpha$$

La situation 1 est sur terrain plat. La contribution de la pente est donc nulle. Dans la situation 2, l’angle de la rampe est $4{,}57^\circ$.

$$F_{\mathrm{pente,2}} = 550\times 9{,}81\times\sin(4{,}57^\circ)\,\mathrm{N}$$

$$F_{\mathrm{pente,2}} \approx 430\,\mathrm{N}$$

L’effort d’accélération est nul dans les deux premières situations, à vitesse constante. En appliquant la somme des efforts du DR2.2, on obtient

$$F_{\mathrm{mot,1}} = (77 + 54)\,\mathrm{N}$$

$$F_{\mathrm{mot,2}} \approx (54 + 27 + 430)\,\mathrm{N}$$

Un tour correspond à $2\pi$ radians et une minute à 60 secondes. La vitesse angulaire vaut alors

$$\Omega_{\mathrm{mot}} = \frac{2\pi N_{\mathrm{mot}}}{60}$$

$$\Omega_{\mathrm{mot,1}} \approx 41{,}89\,\mathrm{rad/s}$$

$$\Omega_{\mathrm{mot,2}} \approx 29{,}22\,\mathrm{rad/s}$$

La puissance mécanique totale s’obtient avec le couple total donné. Le produit fournit des watts, à convertir en kilowatts.

$$P_{\mathrm{mot}} = C_{\mathrm{mot}}\,\Omega_{\mathrm{mot}}$$

Dans les situations 1 et 2, les couples sont respectivement de 35 et 135 N·m. Les cases complétées sont en gras dans le tableau.

| Grandeur | 1. Plat à 43 km/h | 2. Rampe à 30 km/h | 3. Accélération à plat |
| --- | ---: | ---: | ---: |
| Résistance au roulement (N) | 77 | 54 | 52 |
| Résistance aérodynamique (N) | 54 | 27 | 12 |
| Effort de pente (N) | **0** | **430** | 0 |
| Effort d’accélération (N) | 0 | 0 | 305 |
| Effort moteur total (N) | **131** | **511** | 369 |
| Couple moteur total (N·m) | 35 | 135 | 101 |
| Fréquence de rotation (tr/min) | 400 | 279 | 279 |
| Vitesse angulaire (rad/s) | **41,89** | **29,22** | 29,22 |
| Puissance mécanique (kW) | **1,47** | **3,94** | 2,95 |

> [!PIEGE]
> Une pente de 8 % correspond à un rapport entre dénivelé et distance horizontale. Pour la projection du poids, prendre le sinus de l’angle fourni et régler la calculatrice en degrés.

### QB.2

> [!INDICATION]
> Sur la figure du DT2.5, regarder le début de chaque courbe près de l’origine. Identifier la grandeur portée sur l’axe vertical.

#### Solution

La courbe du moteur électrique montre **un couple élevé dès la vitesse de rotation nulle**, conservé aux faibles vitesses. Un moteur thermique doit tourner pour atteindre un régime où il délivre un couple important. L’effort de traction disponible dès le départ facilite les redémarrages répétés pendant la tournée.

La figure compare des couples aux roues. À l’arrêt, le moteur électrique peut exercer un couple et la puissance mécanique est nulle, puisque la vitesse de rotation est nulle.

### QB.3

> [!INDICATION]
> Dans la formule du DT2.6, le symbole $p$ compte des paires. Déterminer combien de paires sont formées par les pôles annoncés.

#### Solution

Le rotor à aimants permanents suit le champ magnétique tournant du stator. Avec 14 pôles, le moteur possède 7 paires de pôles. La formule du DT2.6 donne sa vitesse synchrone à 50 Hz.

$$n = \frac{60 f}{p}$$

$$n = \frac{60\times 50}{7}\,\mathrm{tr/min}$$

$$\boxed{n \approx 429\,\mathrm{tr/min}}$$

La fréquence de 50 Hz fixe le point étudié ici. Le convertisseur de fréquence permet d’alimenter le moteur à d’autres fréquences si nécessaire pour la conduite.

### QB.4

> [!INDICATION]
> Avec un moteur dans chaque roue, repérer quels organes mécaniques deviennent inutiles. En virage, quel avantage apporte une commande indépendante par roue ?

#### Solution

Le moteur entraîne directement la roue dans laquelle il est incorporé. **La transmission mécanique centrale est supprimée**, ce qui économise les pertes associées et libère du volume pour le stockage d’énergie. Comme les couples des deux roues sont pilotés séparément, la commande peut réaliser un **différentiel électrique**. En virage, les deux roues peuvent ainsi tourner à leur propre vitesse, la roue extérieure parcourant un chemin plus long.

### QB.5

> [!INDICATION]
> À vitesse stabilisée, diviser la distance par la vitesse pour trouver une durée en heures. Pour obtenir des wattheures, exprimer la puissance en watts.

#### Solution

La distance à parcourir sur route horizontale est de 60 km, à une vitesse constante de 43 km/h.

$$t = \frac{d}{v}$$

$$t = \frac{60}{43}\,\mathrm{h}$$

$$\boxed{t \approx 1{,}40\,\mathrm{h}}$$

Cela représente environ 1 h 24 min. On conserve la valeur de $60/43\,\mathrm{h}$ pour calculer l’énergie de traction au point demandé, avec la puissance imposée de 4 000 W.

$$E = P_{\mathrm{mot}}\,t$$

$$E = 4\,000\times\frac{60}{43}\,\mathrm{Wh}$$

$$\boxed{E \approx 5\,580\,\mathrm{Wh}}$$

Cette énergie est le travail mécanique fourni par les moteurs. On peut l’assimiler à l’énergie à embarquer si l’on néglige les pertes de la chaîne de traction.

La page 28 décrit quatre batteries de 12 V et 110 Ah montées en série. Les tensions s’additionnent et la capacité reste de 110 Ah. L’énergie électrique nominale du bloc vaut donc

$$E_{\mathrm{nom}} = U\,Q$$

$$E_{\mathrm{nom}} = (4\times 12)\times 110\,\mathrm{Wh}$$

$$\boxed{E_{\mathrm{nom}} = 5\,280\,\mathrm{Wh}}$$

Même sans pertes, les batteries seules ne suffisent pas pour les 60 km à la puissance imposée. La pile à combustible peut compléter cet apport, notamment en rechargeant les batteries pendant les arrêts.

### QB.6

> [!INDICATION]
> Pour justifier le choix, relier les démarrages fréquents à la puissance de pointe et l’usage répété à la durée de vie. Pour la masse, utiliser l’énergie massique annoncée pour la batterie du véhicule.

#### Solution

Les nombreux départs à faible vitesse demandent des appels de puissance. La puissance massique de pointe indiquée dans le DT2.8 atteint **2 000 à 4 500 W/kg** pour la technologie LiFeMgPO₄, ce qui est largement supérieur aux autres valeurs du tableau. Sa durée de vie de **plus de 2 000 recharges** convient à un véhicule utilisé régulièrement. Son énergie massique typique dépasse celle du plomb, avec un coût par wattheure plus élevé dans le tableau.

Pour le calcul, on retient les **89 Wh/kg** imposés pour la batterie du véhicule. Si une batterie devait fournir seule l’énergie de traction de QB.5, en négligeant les pertes, sa masse théorique serait

$$m_{\mathrm{batterie}} = \frac{E}{e_{\mathrm{massique}}}$$

$$m_{\mathrm{batterie}} \approx \frac{5\,581}{89}\,\mathrm{kg}$$

$$\boxed{m_{\mathrm{batterie}} \approx 62{,}7\,\mathrm{kg}}$$

Pour les quatre batteries décrites page 28, la même énergie massique donne une masse totale de

$$\boxed{m_{\mathrm{bloc}} = \frac{5\,280}{89}\,\mathrm{kg} \approx 59{,}3\,\mathrm{kg}}$$

> [!METHODE]
> L’en-tête de la colonne « Puissance massique en pointe » du DT2.8 indique par erreur des Wh/kg. La puissance massique en W/kg renseigne sur l’aptitude à délivrer un appel de puissance. L’énergie massique en Wh/kg sert au dimensionnement d’un stock pour une durée ou une distance donnée.

### QB.7

> [!INDICATION]
> Reprendre la puissance mécanique totale de la situation 3 du DR2.2. Pour trouver la puissance demandée à la batterie, utiliser le rendement du couple convertisseur–machine.

> [!INDICATION]
> Pour une puissance fixée, à quelle tension le courant est-il le plus grand ? Vérifier aussi si la puissance utilisée est celle d’une roue ou de l’ensemble des moteurs.

#### Solution

La situation d’accélération considérée exige 2,95 kW mécaniques au total d’après le DR2.2. La puissance électrique continue absorbée en amont du ou des convertisseurs est plus grande, puisque le rendement vaut 0,8.

$$P_{\text{élec}} = \frac{P_{\mathrm{mot}}}{\eta}$$

$$P_{\text{élec}} = \frac{2\,950}{0{,}8}\,\mathrm{W}$$

$$P_{\text{élec}} \approx 3\,688\,\mathrm{W}$$

Comme le courant est la puissance absorbée divisée par la tension, on obtient le maximum pour la tension minimale de 42 V.

$$I_{\mathrm{total,max}} = \frac{P_{\mathrm{mot}}}{\eta\,U_{\min}}$$

$$I_{\mathrm{total,max}} = \frac{2\,950}{0{,}8\times 42}\,\mathrm{A}$$

$$\boxed{I_{\mathrm{total,max}} \approx 87{,}8\,\mathrm{A}}$$

Les 87,8 A sont le courant total côté batterie pour la traction. Le véhicule comporte un convertisseur par moteur-roue. En supposant un partage égal de l’effort entre les deux roues dans cette accélération, chaque convertisseur absorbe la moitié du courant total.

$$\boxed{I_{\mathrm{par\,convertisseur}} \approx 43{,}9\,\mathrm{A}}$$

## Bilan

- **Bilan de chaîne énergétique.** Fixer les frontières du système et suivre les unités. La chaîne de la partie 3 restitue 23,4 % de l’électricité initiale. Pour le refuge, le calcul de la partie 5 part de l’énergie déjà produite par la pile et aboutit à environ 9,3 jours à partir du stock seul.
- **Autonomie.** Rapporter l’énergie réellement disponible au besoin de référence, en précisant s’il est exprimé par 100 km ou par jour. Pour le MobyPost hybride de la partie 4, la somme des deux énergies utiles conduit à 128 km dans le modèle demandé.
- **Lecture d’algorigramme.** Distinguer l’acquisition, les conditions et les actions. En présence de seuils imbriqués, examiner le comportement pour une mesure exactement égale à un seuil et pour une mesure qui dépasse les deux seuils.
- **Dimensionnement de la traction.** Revoir le passage des tours par minute aux radians par seconde, le calcul de la puissance mécanique à partir du couple et la loi de puissance continue. Le même bilan permet ensuite de distinguer la demande totale de la traction de celle d’une branche.

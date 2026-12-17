# Bac technologique STI2D — 2I2D EE, Polynésie 2022 · MobyPost et l’hydrogène · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e6382c7027b186c5a9f13f0f0dd19e9dbc789ddb#diff-04a766b02b6cf6eefccdfd0b4e8ff87c91482f6982aaad4f15951031719118ca) |

## Présentation du sujet

L’épreuve 2I2D de Polynésie dure 4 heures. La partie commune (12 points, 2 h 30 indicatives) étudie la production et le stockage de l’hydrogène, le véhicule postal MobyPost et le cas d’un refuge isolé. La partie spécifique Énergies et environnement (8 points, 1 h 30 indicative) porte sur la détection de fuites et la chaîne de traction.

Dans la partie commune, les parties 1, 2 et 4 sont obligatoires. Le candidat choisit entre la partie 3 et la partie 5. Le corrigé traite les deux options.

## Partie commune — L’hydrogène, vecteur énergétique d’avenir ?

## Partie 1 — Pourquoi utiliser la technologie à hydrogène dans une démarche de développement durable ?

### Q1.1

#### Solution

Le DT1.1 indique un objectif mondial de **réduction de 60 % des émissions de CO₂ à l’horizon 2050**.

La pile à combustible du MobyPost utilise du dihydrogène et le dioxygène de l’air pour fournir de l’électricité. La réaction forme de l’eau, **sans rejet direct de CO₂ par la pile**. Le remplacement des deux-roues à moteur thermique supprime les émissions de CO₂ à l’échappement pendant les tournées concernées. La production locale de dihydrogène par électrolyse alimentée par les panneaux photovoltaïques limite les émissions liées à sa fabrication et contribue à l’objectif de La Poste, fixé dans le sujet à une baisse de 20 % d’ici 2025.

### Q1.2

#### Solution

Pour 2050, la tranche « Mobilité » du DT1.2 indique **165 millions de tonnes d’hydrogène pur par an**. La demande mondiale toutes applications confondues est la somme des six tranches de la colonne 2050.

$$D_{\mathrm{total}} = (75 + 68 + 165 + 83 + 120 + 68)\,\mathrm{Mt/an}$$

$$D_{\mathrm{total}} = 579\,\mathrm{Mt/an}$$

$$p_{\text{mobilité}} = \frac{D_{\text{mobilité}}}{D_{\mathrm{total}}}$$

$$p_{\text{mobilité}} = \frac{165}{579}$$

$$\boxed{p_{\text{mobilité}} \approx 28{,}5\,\%}$$

### Q1.3

#### Solution

Le DT1.3 recense les **énergies fossiles** (gaz, charbon et pétrole), **l’énergie nucléaire** et les **énergies renouvelables** (hydraulique, éolien, solaire, géothermie et biomasse). Le nucléaire, l’hydraulique, l’éolien, le solaire et la géothermie peuvent notamment fournir l’électricité de l’électrolyse. Le document présente aussi des procédés biologiques.

L’emploi d’une énergie fossile carbonée pour fabriquer le dihydrogène **entraîne des émissions de CO₂ en amont**, lors de la transformation de la matière première ou de la production de l’énergie nécessaire. Cela diminue le bénéfice climatique de la chaîne.

## Partie 2 — Quels sont les éléments à prendre en compte pour satisfaire le déploiement de la technologie hydrogène de l’entreprise La Poste ?

### Q2.1

#### Solution

Le DT1.4 présente deux technologies MAHYTEC pour le stockage du dihydrogène.

- **Stockage gazeux à haute pression** dans un réservoir de gaz comprimé.
- **Stockage sous forme solide à basse pression** dans des réservoirs à hydrures.

### Q2.2

#### Solution

Les valeurs du diagramme d’exigences DT1.5 sont les suivantes.

| Technologie de la station | Volume indiqué | Pression |
| --- | ---: | ---: |
| Réservoir gazeux composite | **850 L** | **28 bar** |
| Bloc « 2 Réservoirs à hydrure » | **5 L** | **3 bar** |

Le bloc des deux réservoirs à hydrures porte une seule valeur de volume. Si elle s’applique à chaque réservoir, leur volume cumulé est de **10 L**.

### Q2.3

#### Solution

La fonction « Produire de l’hydrogène » est assurée par **l’électrolyseur PEM HyProvide P1** (DT1.5 et DT1.6). Il utilise de l’électricité pour décomposer l’eau en dihydrogène et en dioxygène.

## Partie 3 (choix 1) — Quel est le rendement de la chaîne d’hydrogène « Power-to-H2-to-Power » ?

### Q3.1

#### Solution

Le DT1.6 donne un débit massique de **0,08988 kg de dihydrogène par heure** et une puissance électrique de **5,5 kW**. En une heure, la masse produite est de 0,08988 kg.

$$E_{\mathrm{1h}} = P\,\Delta t$$

$$\boxed{E_{\mathrm{1h}} = 5{,}5\,\mathrm{kWh}}$$

L’énergie électrique consommée par kilogramme produit vaut alors

$$E_{\text{électrolyseur}} = \frac{E_{\mathrm{1h}}}{m_{\mathrm{1h}}}$$

$$\boxed{E_{\text{électrolyseur}} \approx 61{,}2\,\mathrm{kWh/kg_{H_2}}}$$

### Q3.2

#### Solution

Sur le DR1.1, dans le cadre d’entrée **« Électricité initiale »**, inscrire **61,2 kWh/kg de dihydrogène**. Sur la branche descendante **« Détente »**, inscrire **0,7 kWh/kg de dihydrogène**. Le diagramme étant construit pour un kilogramme, on peut écrire 61,2 kWh et 0,7 kWh dans les cadres.

### Q3.3

#### Solution

La pile AIRCELL 1000 ACS du DT1.7 consomme **65 g de dihydrogène par kWh électrique produit**.

$$C_{\mathrm{PAC}} = 0{,}065\,\mathrm{kg_{H_2}/kWh}$$

$$E_{\mathrm{PAC}} = \frac{1}{C_{\mathrm{PAC}}}$$

$$\boxed{E_{\mathrm{PAC}} \approx 15{,}4\,\mathrm{kWh/kg_{H_2}}}$$

Sur le DR1.1, inscrire **15,4 kWh** dans le cadre de la branche **« Électricité PàC »**, avant les convertisseurs.

### Q3.4

#### Solution

L’ordonnée de la courbe du DT1.8 à 100 % de la puissance nominale donne **un rendement d’environ 52 %**. L’énergie reçue par la pile par kilogramme de dihydrogène vaut

$$E_{\text{entrée,PAC}} = \frac{E_{\mathrm{PAC}}}{\eta_{\mathrm{PAC}}}$$

$$E_{\text{entrée,PAC}} \approx 29{,}6\,\mathrm{kWh/kg_{H_2}}$$

La perte est la différence entre les énergies d’entrée et de sortie.

$$E_{\mathrm{pertes,PAC}} = E_{\text{entrée,PAC}} - E_{\mathrm{PAC}}$$

$$\boxed{E_{\mathrm{pertes,PAC}} \approx 14{,}2\,\mathrm{kWh/kg_{H_2}}}$$

Inscrire **14,2 kWh** sur la branche **« Pertes PàC »** du DR1.1.

### Q3.5

#### Solution

L’énergie électrique totale restituée tient compte des rendements de 98 % pour le DC/DC et de 95 % pour l’ensemble onduleur-transformateur.

$$E_{\mathrm{finale}} = E_{\mathrm{PAC}}\,\eta_{\mathrm{DC/DC}}\,\eta_{\mathrm{DC/AC}}$$

$$E_{\mathrm{finale}} \approx 14{,}3\,\mathrm{kWh/kg_{H_2}}$$

$$\eta = \frac{E_{\mathrm{finale}}}{E_{\text{électrolyseur}}}$$

$$\boxed{\eta \approx 23{,}4\,\%}$$

Le DR1.1 donne la même valeur en divisant 14,3 kWh par 61,2 kWh. Les pertes principales sont celles de **l’électrolyseur** (30,9 kWh pour un kilogramme) et de **la pile à combustible** (14,2 kWh). La chaîne restitue un peu moins du quart de l’électricité initiale.

## Partie 4 — Quelle est l’autonomie d’un véhicule à hydrogène MobyPost et quels sont ses avantages ?

### Q4.1

#### Solution

La relation du DT1.10, avec les données communes du DT1.11, donne l’énergie utile pour parcourir 100 km.

$$E_u = 19{,}2\,S C_x + 0{,}82\,C_r m + 0{,}011\,m$$

$$E_u = (19{,}2 \times 0{,}65 + 0{,}82 \times 0{,}012 \times 685 + 0{,}011 \times 685)\,\mathrm{MJ}$$

$$E_u \approx 26{,}76\,\mathrm{MJ}$$

Un kilowattheure correspond à 3,6 MJ, puisque 1 kW vaut 1 000 W et 1 h dure 3 600 s.

$$\boxed{E_u \approx 7{,}43\,\mathrm{kWh}\text{ pour }100\,\mathrm{km}}$$

### Q4.2

#### Solution

Le DT1.12 donne 65 kg pour les batteries, 5,2 kg pour la pile, 5,1 kg pour son refroidissement et 1,8 kg pour le convertisseur DC/DC. Les convertisseurs DC/AC sont communs aux deux véhicules selon le DR1.2. À masse égale sur le périmètre du tableau, il reste pour les réservoirs

$$m_{\text{réservoirs}} = m_{\mathrm{total}} - m_{\mathrm{batteries}} - m_{\mathrm{PAC}} - m_{\mathrm{refroidissement}} - m_{\mathrm{DC/DC}}$$

$$m_{\text{réservoirs}} = (130 - 65 - 5{,}2 - 5{,}1 - 1{,}8)\,\mathrm{kg}$$

Le document réponse se complète ainsi.

| Équipement | Véhicule à batteries | Véhicule à pile à combustible |
| --- | ---: | ---: |
| Batteries | 130 kg | 65 kg |
| Réservoirs à hydrures | Absent | **52,9 kg** |
| Pile à combustible et refroidissement | Absent | 10,3 kg |
| Convertisseurs DC/AC | Équipements identiques | Équipements identiques |
| Convertisseur DC/DC | Absent | 1,8 kg |
| Total des masses comptabilisées | 130 kg | 130 kg |

### Q4.3

#### Solution

La masse des réservoirs vides est négligée. Avec la capacité massique de 9 g/kg, la masse de dihydrogène stockée vaut

$$m_{\mathrm{H_2}} = c_{\mathrm{stockage}}\,m_{\mathrm{hydrures}}$$

$$m_{\mathrm{H_2}} \approx 476\,\mathrm{g}$$

L’énergie stockée se calcule en exprimant la masse de dihydrogène en kilogrammes.

$$E_{\text{stockée}} = m_{\mathrm{H_2}}\,e_{\mathrm{H_2}}$$

$$E_{\text{stockée}} \approx 15{,}7\,\mathrm{kWh}$$

$$E_{\mathrm{roues}} = \eta\,E_{\text{stockée}}$$

$$\boxed{E_{\mathrm{roues}} \approx 5{,}0\,\mathrm{kWh}}$$

### Q4.4

#### Solution

Les données imposées donnent une énergie utile embarquée de 9,6 kWh, somme des 5 kWh issus de la pile et des 4,6 kWh issus des batteries. Pour un coût énergétique de 7,5 kWh par 100 km, la distance parcourue est proportionnelle à l’énergie utile disponible.

$$d = 100\,\mathrm{km}\times\frac{E_{\mathrm{disponible}}}{E_{100\,\mathrm{km}}}$$

$$\boxed{d = 128\,\mathrm{km}}$$

### Q4.5

#### Solution

Avec 128 km dans le calcul précédent, l’apport de la pile à combustible **augmente l’autonomie** par rapport à l’usage des seules batteries du véhicule étudié. Le DT1.13 indique également **un remplissage rapide**, une sensibilité réduite aux conditions climatiques et une large gamme de puissances accessibles.

La traction électrique apporte un couple disponible dès le démarrage, un fonctionnement silencieux et un bon rendement du moteur. La pile fonctionne sans rejet direct de CO₂ et le dihydrogène peut être produit localement, ici à partir d’électricité photovoltaïque.

## Partie 5 (choix 2) — Quelles perspectives énergétiques apporte l’utilisation de cette station à hydrogène sur un site isolé ?

### Q5.1

#### Solution

Pour juin à septembre, le DT1.14 donne respectivement 5,62, 5,37, 4,91 et 4,03 kWh par mètre carré et par jour. Le minimum est atteint **en septembre**, à **4,03 kWh par mètre carré et par jour**. La surface totale des panneaux vaut 9,8 m² et leur rendement est de 20,4 % (DT1.15).

$$E_{\mathrm{PV,min}} = H_{\min}\,S_{\mathrm{totale}}\,\eta_{\mathrm{PV}}$$

$$\boxed{E_{\mathrm{PV,min}} \approx 8{,}06\,\mathrm{kWh/j}}$$

Après le local technique de rendement 70 %, on obtient

$$E_{\mathrm{usages,min}} = \eta_{\mathrm{local}}\,E_{\mathrm{PV,min}}$$

$$\boxed{E_{\mathrm{usages,min}} \approx 5{,}64\,\mathrm{kWh/j}}$$

### Q5.2

#### Solution

Même pour le mois le moins irradié de la période d’ouverture, l’apport solaire calculé est supérieur aux besoins journaliers de 5,5 kWh. La marge moyenne en septembre est d’environ **0,14 kWh par jour**.

**Un stockage plus important est pertinent**. Lorsque plusieurs jours peu ensoleillés se succèdent, la production peut tomber en dessous de la consommation. Des surplus accumulés auparavant permettent de couvrir ce déficit tant que la réserve suffit.

### Q5.3

#### Solution

Le DT1.15 indique deux réservoirs de 2,3 kg de dihydrogène chacun, soit **4,6 kg stockés**, et une consommation par la pile AIRCELL 2000 ACS de **65 g de dihydrogène par kWh électrique produit**.

$$E_{\mathrm{PAC,total}} = \frac{m_{\mathrm{H_2,total}}}{C_{\mathrm{PAC}}}$$

$$E_{\mathrm{PAC,total}} = \frac{4{,}6}{0{,}065}\,\mathrm{kWh}$$

$$\boxed{E_{\mathrm{PAC,total}} \approx 70{,}8\,\mathrm{kWh}}$$

### Q5.4

#### Solution

Avec le rendement de 72 % entre la sortie de la pile et les usages, l’énergie totale disponible à partir du stock est

$$E_{\mathrm{usages}} = \eta_{\mathrm{global}}\,E_{\mathrm{PAC,total}}$$

$$\boxed{E_{\mathrm{usages}} \approx 51{,}0\,\mathrm{kWh}}$$

En alimentant les usages grâce à cette seule réserve, à raison de 5,5 kWh par jour, on obtient

$$t_{\mathrm{autonomie}} = \frac{E_{\mathrm{usages}}}{E_{\mathrm{jour}}}$$

$$\boxed{t_{\mathrm{autonomie}} \approx 9{,}3\,\mathrm{jours}}$$

**La réserve couvre une durée inférieure aux 11 à 12 jours visés.**

### Q5.5

#### Solution

Une solution est d’augmenter la capacité de stockage de dihydrogène. Pour 12 jours, la masse nécessaire est

$$m_{\mathrm{H_2,12j}} = \frac{12\,\mathrm{j}\,E_{\mathrm{jour}}\,C_{\mathrm{PAC}}}{\eta_{\mathrm{global}}}$$

$$\boxed{m_{\mathrm{H_2,12j}} \approx 6{,}0\,\mathrm{kg}}$$

**Un troisième réservoir de capacité utile de 2,3 kg** porterait le stock à 6,9 kg, soit environ 13,9 jours d’autonomie dans les mêmes conditions, avec réservoirs pleins au départ.

## Partie spécifique — Énergies et environnement

## Partie A — Mise en œuvre du dispositif de sécurité et de détection de fuites d’hydrogène dans la station MAHYTEC

### QA.1

#### Solution

Dans un local confiné, **même une fuite de faible débit peut entraîner une accumulation de dihydrogène**. Si le mélange avec l’air atteint une concentration inflammable et rencontre une source d’allumage, son inflammation peut provoquer une **déflagration**, voire une **détonation** (DT2.1). En cas de fuite de fort débit, une inflammation immédiate peut aussi former un **jet enflammé**.

### QA.2

#### Solution

Le tableau DT2.3 indique deux types de cellules pour le dihydrogène, **catalytique (CAT)** et **électrochimique (EC)**. La cellule électrochimique a une plage de **0 à 2 000 ppm de dihydrogène**. Associée à la version **OLCT 100 XP** du DT2.2, elle délivre le signal 4–20 mA attendu par la MX32. Cette version est repérée « OLC100-XP » dans le tableau DT2.3.

### QA.3

#### Solution

Les trois cadres à compléter sur le DR2.1 se renseignent comme suit, avec les unités affichées par l’algorigramme.

| Cadre | Inscription |
| --- | --- |
| Entrée, avant les tests | **Lire la valeur mesurée par le détecteur de dihydrogène.** |
| Branche « oui » du test supérieur à 0,8 % LIE | **Activer le relais KA1 pour couper l’alimentation des électrovannes et arrêter la circulation du dihydrogène.** Les alarmes sonore et visuelle sont aussi déclenchées puisque le seuil 1 est dépassé. |
| Branche « oui » du test supérieur à 0,4 % LIE, après un « non » au test précédent | **Déclencher les alarmes sonore et visuelle de la centrale MX32.** |

Si la mesure est inférieure ou égale à 0,4 % LIE, le DR2.1 mène à la fin du cycle sans action. Les équivalences du DT2.4 sont incohérentes. Les valeurs de 4 000 et 8 000 ppm correspondent à 0,4 % et 0,8 % en volume, alors que le pourcentage de la LIE rapporte la concentration à cette limite. Les deux valeurs en ppm dépassent en outre la plage de la cellule électrochimique retenue en QA.2 (0 à 2 000 ppm).

## Partie B — Vérification de la conception détaillée de la chaîne de traction du véhicule électrique à pile à combustible (VEPAC)

### QB.1

#### Solution

On applique les relations du DR2.2 avec les couples fournis pour l’ensemble des moteurs.

$$F_{\mathrm{pente}} = m g\sin\alpha$$

$$F_{\mathrm{mot}} = F_{\text{aéro}} + F_{\mathrm{roul}} + F_{\mathrm{pente}} + F_{\text{accél}}$$

$$\Omega_{\mathrm{mot}} = \frac{2\pi N_{\mathrm{mot}}}{60}$$

$$P_{\mathrm{mot}} = C_{\mathrm{mot}}\,\Omega_{\mathrm{mot}}$$

Sur le plat, l’effort de pente est nul. En rampe, on obtient $550\times 9{,}81\times\sin(4{,}57^\circ)$, soit environ 430 N. L’effort total vaut 131 N sur le plat à vitesse maximale et 511 N en rampe. Avec les vitesses arrondies du DR2.2, on complète le tableau suivant.

| Grandeur | Situation 1 | Situation 2 | Situation 3 |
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

### QB.2

#### Solution

Le DT2.5 montre que le moteur électrique **fournit un couple élevé dès l’arrêt et aux très faibles vitesses**. Il facilite ainsi le démarrage, tandis que les moteurs thermiques essence et diesel doivent tourner à un certain régime pour produire leur couple.

### QB.3

#### Solution

Quatorze pôles donnent sept paires de pôles. D’après DT2.6, la vitesse synchrone pour une fréquence d’alimentation de 50 Hz vaut

$$n = \frac{60 f}{p}$$

$$\boxed{n \approx 429\,\mathrm{tr/min}}$$

### QB.4

#### Solution

L’entraînement direct de chaque roue supprime les organes d’une transmission mécanique centrale et **les pertes associées**. Il libère du volume pour le stockage d’énergie. La commande indépendante du couple à chaque roue permet de réaliser un **différentiel électrique** (DT2.7).

### QB.5

#### Solution

À vitesse constante, le temps de fonctionnement est donné par

$$t = \frac{d}{v}$$

$$t = \frac{60}{43}\,\mathrm{h}$$

La durée est d’environ **1,40 h**, soit environ 1 h 24 min. En comptabilisant la puissance de 4 kW fournie par les moteurs-roues comme demandé, on obtient

$$E = P_{\mathrm{mot}}\,t$$

$$\boxed{E \approx 5\,580\,\mathrm{Wh}}$$

Ces 5 580 Wh représentent le besoin mécanique du trajet. Les quatre batteries de 12 V et 110 Ah montées en série (p. 28) ont une tension totale de 48 V et une capacité de 110 Ah. Leur énergie nominale est donc

$$E_{\mathrm{nom}} = U\,Q = 48\times 110\,\mathrm{Wh}$$

$$\boxed{E_{\mathrm{nom}} = 5\,280\,\mathrm{Wh}}$$

Les batteries seules ne couvrent pas le besoin calculé. La pile à combustible peut fournir le complément.

### QB.6

#### Solution

D’après DT2.8, la technologie LiFeMgPO₄ présente une **forte puissance massique en pointe** (2 000 à 4 500 W/kg), adaptée aux appels de puissance lors des démarrages répétés. Elle offre plus de 2 000 recharges et une énergie massique supérieure à celle du plomb dans le tableau. L’en-tête du DT2.8 comporte une erreur d’unité. Une puissance massique s’exprime en W/kg et une énergie massique en Wh/kg.

Avec l’énergie massique imposée de **89 Wh/kg**, une batterie couvrant seule le besoin de traction de la QB.5, sans pertes, aurait une masse théorique de

$$m_{\mathrm{batterie}} = \frac{E}{e_{\mathrm{massique}}}$$

$$\boxed{m_{\mathrm{batterie}} \approx 62{,}7\,\mathrm{kg}}$$

Pour les quatre batteries décrites page 28, la même énergie massique donne une masse totale de

$$\boxed{m_{\mathrm{bloc}} = \frac{5\,280}{89}\,\mathrm{kg} \approx 59{,}3\,\mathrm{kg}}$$

### QB.7

#### Solution

Dans la situation 3, la puissance mécanique des deux moteurs est de 2,95 kW (DR2.2). La puissance reçue côté batterie est

$$P_{\text{élec}} = \frac{P_{\mathrm{mot}}}{\eta}$$

Avec $P_{\text{élec}} = U I$, le courant demandé à la tension minimale de 42 V vaut

$$I_{\mathrm{total,max}} = \frac{P_{\mathrm{mot}}}{\eta\,U_{\min}}$$

$$\boxed{I_{\mathrm{total,max}} \approx 87{,}8\,\mathrm{A}}$$

Ce résultat concerne l’ensemble de la traction. Avec les **deux convertisseurs** du véhicule et une répartition égale de l’effort entre les roues, la valeur appelée par **chaque** convertisseur est d’environ **43,9 A**.

## Bilan

Le stockage par dihydrogène permet de différer la restitution de l’électricité. La chaîne étudiée en partie 3 restitue environ 23,4 % de l’énergie électrique initiale. Pour le véhicule, l’addition des deux sources d’énergie donne 128 km dans le scénario de la partie 4. Au refuge, les 4,6 kg de dihydrogène couvrent environ 9,3 jours de consommation à partir du stock seul.

La partie spécifique établit les actions déclenchées aux deux seuils du sujet. L’étude de la traction relie l’effort, le couple, la vitesse et la puissance pour établir le courant demandé à la batterie en accélération.

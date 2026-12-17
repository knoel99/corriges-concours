# Bac technologique STI2D — Bac STI2D 2026 - SIN - Centre Hospitalier Sens - Métropole Réunion Mayotte 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a9686114436991ea9080ab5d7063a61b0b22424#diff-85bb73c52cae198783d541dfe7f0c309eb56da7c17fc35736c79284853d3d584) |

## Présentation du sujet

Cette épreuve de 3 h 30 porte sur l’extension du centre hospitalier de Sens, site Michel Russin. La **partie commune** (14 points, 2 h 30 indicatives) étudie les nuisances sonores, le balisage, l’identification des hélicoptères et l’autonomie du système Hélilock. La **partie spécifique SIN** (6 points, 1 h indicative) porte sur le choix d’un badge RFID, le décodage de sa trame et le contrôle de l’accès à l’hélistation. Les deux parties, indépendantes, sont à traiter sur des copies séparées.

## Partie 1 — Quelle trajectoire doit suivre l’hélicoptère pour limiter les nuisances sonores causées aux riverains ?

### Q1.1

#### Solution

- **Environnemental** — Le tri des déchets du chantier favorise leur valorisation.
- **Social** — L’accessibilité des nouveaux locaux facilite l’accueil des usagers.
- **Économique** — Le choix de matériaux durables réduit les coûts de remplacement au cours de la vie du bâtiment.

### Q1.2

#### Solution

Le besoin est de **permettre la prise en charge rapide et sûre des patients en urgence par hélicoptère**, en assurant leur arrivée ou leur transfert sur le site hospitalier.

Dans le DR1, placer **n° 2 « Accueillir les patients »** en haut à gauche, dans l’ovale relié au patient. Placer **n° 1 « Assurer le service médical d’urgence »** dans le grand ovale central et **n° 3 « Assurer la sécurité »** dans l’ovale inférieur, relié notamment à « Garantir la stabilité ».

### Q1.3

#### Solution

L’hélistation occasionne une **nuisance sonore** due principalement au rotor et à la motorisation de l’hélicoptère, notamment pendant l’approche et le décollage.

### Q1.4

#### Solution

| Trajectoire | Niveau du DT1 | Population ou zone exposée |
| --- | ---: | --- |
| A | 81 dB | École et maison de retraite, environ 330 personnes sensibles |
| B | 79 dB | Quartier résidentiel dense, environ 500 habitations |
| C | 75 dB | Zone commerciale, avec une école à proximité relative |

**La trajectoire C est à retenir.** Elle présente le niveau sonore le plus faible et évite le survol direct des habitations, de l’école et de la maison de retraite. Son trajet est légèrement plus long.

### Q1.5

#### Solution

À **65 dB**, le DT2 situe l’exposition dans la zone **« fatigue »**, sous la zone de haut risque indiquée à partir de 85 dB. Les passages peuvent donc fatiguer les riverains et gêner leur repos, en particulier la nuit. L’effet dépend aussi de la durée et de la répétition de l’exposition.

## Partie 2 — Comment la sécurité des usagers de la plateforme de l’héliport est-elle assurée tout en réduisant son impact énergétique ?

### Q2.1

#### Solution

Les **projecteurs à LED** éclairent l’aire de prise de contact et d’envol. Ils permettent au pilote d’apprécier l’état de la surface et de repérer un obstacle ou un dépôt, sans être ébloui. Les **balises vertes fixes omnidirectionnelles** délimitent la zone d’atterrissage et de décollage.

### Q2.2

#### Solution

Le périmètre $L$ de la zone circulaire de rayon $r$ vaut

$$
L = 2\pi r
$$

Pour un rayon de 9,8 m, on obtient

$$
L \simeq 61{,}6\ \mathrm{m}
$$

Avec $N$ balises sur un contour fermé, il y a $N$ intervalles. Pour que chacun mesure au plus 3 m, il faut

$$
N \ge \frac{L}{3\ \mathrm{m}}
$$

Le quotient vaut environ 20,5. On arrondit à l’entier supérieur, qui dépasse aussi le minimum de 10 balises du DT3.

$$
\boxed{N_{\min} = 21}
$$

### Q2.3

#### Solution

Avec 26 balises régulièrement réparties, l’intervalle $d$ vaut

$$
d = \frac{L}{26}
$$

$$
d \simeq 2{,}37\ \mathrm{m}
$$

Les **26 balises** permettent donc de respecter l’intervalle maximal de 3 m, et les **6 projecteurs** atteignent le minimum du DT3. L’installation est conforme aux critères étudiés avec cette répartition des balises.

### Q2.4

#### Solution

À pleine puissance, la puissance absorbée est la somme des puissances des balises et des projecteurs.

$$
P_{\max} = n_{\mathrm b}P_{\mathrm b} + n_{\mathrm p}P_{\mathrm p}
$$

Avec 26 balises de 10 W et 6 projecteurs de 45 W, elle vaut 530 W, soit 0,530 kW. Pour $t_{100}$ heures de fonctionnement par nuit et $N_{\mathrm j}$ nuits dans l’année,

$$
E_{100} = P_{\max}t_{100}N_{\mathrm j}
$$

Pour 8 h par nuit pendant 365 nuits,

$$
\boxed{E_{100} = 1\,547{,}6\ \mathrm{kWh}}
$$

### Q2.5

#### Solution

À 25 % de la pleine puissance en moyenne, la puissance absorbée vaut 132,5 W. En notant $t_{25}$ la durée de fonctionnement par nuit,

$$
E_{25} = 0{,}25\,P_{\max}t_{25}N_{\mathrm j}
$$

Pour 3 h par nuit pendant 365 nuits,

$$
\boxed{E_{25} \simeq 145{,}1\ \mathrm{kWh}}
$$

### Q2.6

#### Solution

L’économie annuelle d’énergie est

$$
\Delta E = E_{100} - E_{25}
$$

$$
\Delta E \simeq 1\,402{,}5\ \mathrm{kWh}
$$

Pour un prix unitaire $c$ de 0,20 € par kWh, l’économie financière annuelle est

$$
\Delta C = c\,\Delta E
$$

$$
\boxed{\Delta C \simeq 280{,}50\ \text{euros par an}}
$$

### Q2.7

#### Solution

Les balises délimitent l’aire et les projecteurs rendent sa surface visible au pilote. **Le pilotage à distance permet d’allumer et d’ajuster l’éclairage selon les besoins**, tout en réduisant la durée d’allumage et la puissance moyenne. Dans le scénario étudié, la consommation annuelle de l’éclairage baisse d’environ **91 %**.

## Partie 3 — Comment identifier l’hélicoptère pour lui permettre d’accéder à l’hélistation en toute sécurité ?

### Q3.1

#### Solution

Dans le DT6, la fréquence de **29 kHz** code le bit **0** et celle de **9 kHz** code le bit **1**. En lisant les intervalles du DR2 de gauche à droite, on obtient

| Trame | Start | b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7 | Stop |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Premier octet transmis | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 |
| Second octet transmis | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |

### Q3.2

#### Solution

On retire les bits de début et de fin et on écrit les bits du poids fort au poids faible, dans l’ordre b7 à b0. Dans le DR3, reporter **`01001000`** pour l’octet 1 et **`01000001`** pour l’octet 2.

### Q3.3

#### Solution

| Octet binaire par groupes de quatre bits | Hexadécimal | ASCII (DT7) |
| --- | --- | --- |
| `0100 1000` | `48` | H |
| `0100 0001` | `41` | A |

Dans les quatre cases hexadécimales du DR4, reporter **4, 8, 4, 1** dans cet ordre. Les cases libres entre « F- » et « GE » donnent l’immatriculation **F-HAGE**.

### Q3.4

#### Solution

Le préfixe « F- » indique une immatriculation française. Le préfixe complet **F-H** classe l’appareil parmi les **aéronefs civils certifiés** selon le DT5. L’hélicoptère appartient donc à une catégorie admise par le sujet. Le DT5 réserve toutefois l’héliport aux hélicoptères de la sécurité civile et de la gendarmerie. Le préfixe ne précise pas à quel service appartient F-HAGE. **L’autorisation d’atterrir reste donc à confirmer** lors de l’authentification de l’appareil.

## Partie 4 — La batterie du système Hélilock est-elle suffisamment dimensionnée ?

### Q4.1

#### Solution

Dans le DR5, en suivant le flux depuis la batterie, inscrire **Alimenter / Stocker**, **Distribuer**, puis **Convertir**. Le quatrième bloc porte déjà la fonction **Transmettre**.

### Q4.2

#### Solution

| Fonction | Solution technique |
| --- | --- |
| Alimenter / Stocker | Batterie 24 V |
| Distribuer | Carte de commande |
| Convertir | Moteur électrique |
| Transmettre | Ensemble vis trapézoïdale et écrou qui entraîne les mors |

### Q4.3

#### Solution

| Liaison dans le DR5 | Nature du flux d’énergie |
| --- | --- |
| Batterie → carte de commande | Électrique |
| Carte de commande → moteur | Électrique |
| Moteur → système vis–écrou | Mécanique de rotation, caractérisée par le couple et la vitesse angulaire |
| Système vis–écrou → mors | Mécanique de translation, caractérisée par l’effort et la vitesse linéaire |

Les deux cases à compléter sont **énergie électrique** en sortie de batterie et **énergie mécanique de rotation** en sortie de moteur.

### Q4.4

#### Solution

En isolant la vitesse angulaire dans la relation de la vis, on obtient

$$
\omega_2 = \frac{2\pi v}{p}
$$

Pour une vitesse linéaire de 0,01 m·s⁻¹ et un pas de 0,004 m,

$$
\boxed{\omega_2 \simeq 15{,}7\ \mathrm{rad\,s^{-1}}}
$$

### Q4.5

#### Solution

La puissance mécanique en rotation est le produit du couple par la vitesse angulaire.

$$
P_2 = C_2\,\omega_2
$$

Pour un couple de 7,3 N·m, on obtient

$$
\boxed{P_2 \simeq 115\ \mathrm{W}}
$$

### Q4.6

#### Solution

Pour la transmission vis–écrou, le rendement est le rapport de la puissance en sortie à la puissance en entrée.

$$
\eta_3 = \frac{P_3}{P_2}
$$

Avec 40 W en sortie et environ 115 W en entrée,

$$
\boxed{\eta_3 \simeq 0{,}35}
$$

### Q4.7

#### Solution

Les trois étages sont en série. Le rendement global est le produit de leurs rendements.

$$
\eta = \eta_1\eta_2\eta_3
$$

Avec les rendements respectifs de 0,95, 0,90 et 0,35, on obtient

$$
\boxed{\eta \simeq 0{,}30}
$$

### Q4.8

#### Solution

On prend les 60 Wh par cycle comme énergie utile pour appliquer le rendement indiqué. Pour 20 cycles,

$$
E_{\mathrm{utile}} = 20\,E_{\mathrm{cycle}}
$$

$$
E_{\mathrm{utile}} = 1\,200\ \mathrm{Wh}
$$

Compte tenu du rendement global de 0,30, l’énergie nécessaire au départ des batteries vaut

$$
E_{20\,\mathrm{cycles}} = \frac{E_{\mathrm{utile}}}{\eta}
$$

$$
\boxed{E_{20\,\mathrm{cycles}} = 4\,000\ \mathrm{Wh}}
$$

### Q4.9

#### Solution

Chaque batterie contient 960 Wh. Le nombre $N$ de batteries doit satisfaire

$$
N \ge \frac{E_{20\,\mathrm{cycles}}}{E_{\mathrm{batt}}}
$$

Pour 4 000 Wh, le quotient vaut environ 4,17. Il faut donc **au moins 5 batteries**. Les 6 batteries installées fournissent une capacité nominale totale de **5 760 Wh**, suffisante pour les 20 cycles selon le bilan du sujet.

Si les 60 Wh « consommés » par cycle sont déjà mesurés à la sortie des batteries, les pertes sont incluses. Les 20 cycles nécessitent alors directement **1 200 Wh**. Le quotient $1\,200/960 = 1{,}25$ donne dans ce cas un minimum de **2 batteries**.

## Partie A — Comment valider le choix des badges RFID ?

### QA.1

#### Solution

Le **badge passif basse fréquence à 125 kHz** est le plus adapté. Sa portée convient à la présentation du badge à proximité du lecteur. Le DTS2 indique une très bonne aptitude à fonctionner près de surfaces métalliques, ce qui convient aux montants en inox du DTS1. Le coût de **0,20 à 0,50 € par badge** répond à la contrainte de prix pour un parc important.

### QA.2

#### Solution

Le DTS3 prévoit un bit de départ, huit bits de données et deux bits d’arrêt par donnée transmise.

$$
n_{\mathrm b} = 1 + 8 + 2
$$

Il faut **11 bits transmis par donnée**.

### QA.3

#### Solution

La trame du DTS4 comporte un marqueur de début STX, dix données d’identification, deux données de somme de contrôle et un marqueur de fin. Elle contient donc **14 données transmises**.

### QA.4

#### Solution

On multiplie le nombre $n_{\mathrm d}$ de données de la trame par le nombre $n_{\mathrm b}$ de bits émis pour chacune.

$$
N_{\mathrm{bits/trame}} = n_{\mathrm d}n_{\mathrm b}
$$

Pour 14 données,

$$
\boxed{N_{\mathrm{bits/trame}} = 154}
$$

### QA.5

#### Solution

La flèche sur le relevé couvre environ 6,5 carreaux horizontaux. Pour $n_{\mathrm{div}}$ carreaux et une base de temps $t_{\mathrm{div}}$ de 2,5 ms par carreau,

$$
T_{\mathrm{trame}} = n_{\mathrm{div}}t_{\mathrm{div}}
$$

$$
T_{\mathrm{trame}} \simeq 16{,}3\ \mathrm{ms}
$$

Cette durée est inférieure au maximum de 20 ms fixé par l’exigence 2.2.2 du DTS5. **Le transfert de la trame est conforme.**

### QA.6

#### Solution

Le débit est le nombre de bits transmis par unité de temps.

$$
D = \frac{N_{\mathrm{bits/trame}}}{T_{\mathrm{trame}}}
$$

Pour 154 bits et une durée lue d’environ 16,25 ms, soit 0,01625 s,

$$
D \simeq 9{,}5\times 10^3\ \mathrm{bit\,s^{-1}}
$$

La vitesse normalisée la plus proche est **9 600 bauds**, à raison d’un bit par symbole sur cette liaison.

### QA.7

#### Solution

Le **badge passif LF est adapté** au contrôle d’accès de proximité, au grand nombre de badges et au montage sur des montants en inox. Le DTS2 indique aussi que l’eau et le corps humain n’atténuent pas le signal pour cette technologie. Le transfert série mesuré respecte les 20 ms du DTS5. Le DTS2 annonce une portée de **0 à 50 cm** pour cette famille. La limite de **10 cm** du DTS5 se situe dans cette plage. Le choix est donc validé sous réserve de vérifier que le lecteur installé ne détecte pas le badge au-delà de 10 cm.

## Partie B — Comment réaliser le contrôle d’accès à la plateforme de l’hélistation ?

### QB.1

#### Solution

Le pseudocode du DRS1 donne les cinq liaisons à tracer entre les broches numériques du microcontrôleur et l’interface RFID.

| Microcontrôleur | Interface RFID |
| --- | --- |
| D4 | SCK |
| D5 | SDA |
| D10 | MOSI |
| D11 | MISO |
| D12 | RST |

La masse commune et le 5 V sont déjà câblés sur le DRS1.

### QB.2

#### Solution

Sur le DRS2, placer les cinq composants comme suit.

| Emplacement | Composant |
| --- | --- |
| Premier bloc en partant du badge | Antenne |
| Bloc suivant sur la même ligne | Interface RFID |
| Grand bloc central | Microcontrôleur |
| Bloc entre le serveur d’authentification et le bus SPI | Module Ethernet |
| Bloc de droite dont la sortie est « Informations visuelles » | Afficheur OLED |

Les sept liaisons à renseigner sont les suivantes.

| Liaison en pointillé | Libellé |
| --- | --- |
| Interface RFID → microcontrôleur | Liaison série |
| Boutons extérieurs d’appel → module d’adaptation | Info logique |
| Serveur d’authentification ↔ module Ethernet | Liaison TCP/IP |
| Microcontrôleur → voyants de lecture du badge | Info logique |
| Microcontrôleur → haut-parleur | Info analogique |
| Carte de commande des portes → système d’adaptation de la puissance | Info logique |
| Système d’adaptation de la puissance → porte | Info logique |

Pour la dernière liaison, on représente les deux ordres « ouvrir » et « fermer » par les deux états d’une commande logique. Le DRS2 ne précise pas la forme du signal de puissance. Le libellé « Info analogique » conviendrait si le port représentait une tension variant de façon continue.

### QB.3

#### Solution

Sur le chronogramme du DRS3, chaque groupe comprend un bit de départ à 0 puis les bits utiles b0 à b7 et deux bits d’arrêt à 1. On lit les huit bits utiles, puis on les écrit en commençant par b7 pour remplir le tableau.

| Donnée | Chronogramme (départ, b0 à b7, arrêts) | Octet à reporter (b7 à b0) |
| --- | --- | --- |
| 8 | `0 11101100 11` | **`00110111`** |
| 9 | `0 00100010 11` | **`01000100`** |
| 10 | `0 00011100 11` | **`00111000`** |

### QB.4

#### Solution

Les trois octets de la Q B.3 se convertissent par groupes de quatre bits.

| Donnée | Binaire par groupes de quatre bits | Hexadécimal | ASCII |
| --- | --- | --- | --- |
| 8 | `0011 0111` | `37` | **7** |
| 9 | `0100 0100` | `44` | **D** |
| 10 | `0011 1000` | `38` | **8** |

Les trois caractères manquants du DRS3 sont **7, D et 8**, dans cet ordre.

### QB.5

#### Solution

Le numéro **13 977 560** est compris entre **13 959 168** et **14 024 703**. D’après l’exigence 2.4.2 du DTS5, c’est un **badge de niveau 2**, habilité à accéder à l’ascenseur et à la plateforme de l’héliport. Le système applique ce droit au badge reconnu dans la base de données.

## Bilan

La trajectoire C limite l’exposition sonore des riverains. Le balisage piloté économise environ 1 403 kWh par an et les six batteries couvrent les 20 cycles de l’Hélilock. Les décodages donnent l’immatriculation F-HAGE et les caractères finaux « 7D8 » du badge. La trame série est conforme au délai demandé et le numéro du badge relève de l’habilitation de niveau 2.

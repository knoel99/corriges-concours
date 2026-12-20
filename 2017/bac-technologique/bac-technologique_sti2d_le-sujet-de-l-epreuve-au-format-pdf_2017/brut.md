# Bac technologique STI2D — Le sujet de l'épreuve au format Pdf 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/41b99f418c16951b07ab523ccb6367492bda51e0#diff-95ac99207e9503ae82b72574574afb921ba8610e2be249b09e5ddf9d8d5749cb) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux du 11 septembre 2017 (17ET2DMLR3, 4 heures, coefficient 8) porte sur l’aquarium Mare Nostrum de Montpellier. La première partie étudie le simulateur de tempête « Les 40èmes Rugissants ». La seconde traite de l’implantation de l’aquarium, de la qualité de l’eau et de l’éclairage du bassin A3, puis de son réseau de supervision.

## Partie 1 — Étude du simulateur de tempête

### Q1.1

#### Solution

Le graphe du DR1 comporte quatre liaisons.

| Solides en liaison | Liaison |
|---|---|
| Bâti {0} et structure bateau {1} | Pivot d’axe $(C,\vec z)$ |
| Bâti {0} et corps du vérin {2} | Pivot d’axe $(B,\vec z)$ |
| Corps {2} et tige {3} | Pivot glissant d’axe $(V,\vec y)$ |
| Structure bateau {1} et tige {3} | Pivot d’axe $(A,\vec z)$ |

La liaison en V autorise le coulissement et la rotation axiale de la tige dans le corps considérés isolément. Les axes du tableau sont ceux du DR1.

| Axe | $T$ en A | $R$ en A | $T$ en V | $R$ en V |
|---|---:|---:|---:|---:|
| $x$ | 0 | 0 | 0 | 0 |
| $y$ | 0 | 0 | 1 | 1 |
| $z$ | 0 | 1 | 0 | 0 |

### Q1.2

#### Solution

La structure {1} pivote par rapport au bâti autour de l’axe transversal passant par C. Le point A, solidaire de {1}, décrit **un arc de cercle de centre C et de rayon CA** dans le plan du dessin. Le mouvement alterne entre une inclinaison vers l’avant et une inclinaison vers l’arrière. C’est **le tangage** du DT1.

### Q1.3

#### Solution

On isole la structure {1} avec les visiteurs. Son poids a pour intensité $P=mg$.

$$P=5\,000\times 10\ \mathrm{N}$$

$$\boxed{P=50\ \mathrm{kN}}$$

Le principe fondamental de la statique impose la fermeture du triangle des forces.

$$\vec P+\vec F_{3\to 1}+\vec F_{0\to 1}=\vec 0$$

L’équilibre des moments impose le concours des supports de ces trois forces non parallèles. Sur le DR2, la verticale de G coupe $(AB)$ en I. La réaction du bâti appliquée en C a donc pour support $(CI)$.

À l’échelle du DR2, tracer le poids vertical descendant sur 100 mm. À son extrémité, tracer une parallèle à $(AB)$ et, à son origine, une parallèle à $(CI)$. Leur intersection ferme le triangle. Les côtés correspondant à la poussée et à la réaction mesurent environ 54 mm et 56 mm.

| Action | Point | Direction | Sens | Intensité |
|---|---|---|---|---:|
| Poids de la structure avec les visiteurs | G | Verticale | Vers le bas | 50 kN |
| Tige du vérin sur la structure | A | $(AB)$ | De B vers A | **Environ 27 kN** |
| Bâti sur la structure | C | $(CI)$ | De I vers C, vers le haut et l’arrière | **Environ 28 kN** |

### Q1.4

#### Solution

À $t=3\ \mathrm{s}$, la courbe du DT2 donne **environ 27 612 N**, soit 27,6 kN pour la structure horizontale. La simulation donne environ 0,6 kN de plus que la construction du DR2, un écart de l’ordre de 2 %. La lecture à la règle est peu précise à cette échelle (1 mm représente 500 N) et le DR2 repose sur un modèle d’équilibre statique à cette position.

### Q1.5

#### Solution

La courbe du DT2 atteint **27 642 N à 6 s, en position haute**. En poussée, la pression agit sur toute la section du piston. On a $F=pS$ et $S=\pi D^2/4$. Avec $p=3{,}0\times 10^6\ \mathrm{Pa}$, le diamètre minimal vaut

$$D_{\min}=\sqrt{\frac{4F_{\max}}{\pi p}}$$

$$D_{\min}=\sqrt{\frac{4\times 27\,642}{\pi\times 3{,}0\times 10^6}}\ \mathrm{m}$$

$$\boxed{D_{\min}\approx 108{,}3\ \mathrm{mm}}$$

Le premier alésage suffisant dans la colonne B du DT3 est de 120 mm. Avec la course de 1 000 mm, on retient le **vérin double effet DE70120100**.

### Q1.6

#### Solution

**Le modèle reproduit le tangage seulement.** Un bateau en tempête peut aussi subir le roulis, le lacet et des translations, dont le pilonnement. La rotation autour du pivot C ne reproduit donc qu’une partie du mouvement réel.

**La fonction « ressentir les sensations d’une tempête sur un bateau » est remplie.** Le tangage, avec un débattement de 1 m à l’avant d’après le DT1, est associé à la vidéo de la mer, au vent, à l’eau sur les hublots et aux effets sonores et lumineux.

## Partie 2 — Étude du bassin des mérous et murènes (Méditerranée)

**Implantation de l’aquarium**

### Q2.1

#### Solution

- Desserte par l’A9, la RD66 et les tramways, avec une gare TGV prévue.
- Attractivité d’un quartier ludico-commercial en développement.
- Offre pédagogique et de loisirs cohérente avec la politique de sensibilisation de l’agglomération à la biodiversité marine.

### Q2.2

#### Solution

Le volume hebdomadaire d’eau de mer à apporter est le produit du volume total d’eau salée par la fraction renouvelée.

$$V_{\mathrm{sem}}=0{,}05\times 2\,300\ \mathrm{m^3}$$

$$\boxed{V_{\mathrm{sem}}=115\ \mathrm{m^3}}$$

À la précision des volumes indiqués, on retient **trois allers-retours par semaine**. Trois chargements de 38,33 m³ représentent 114,99 m³. Un aller-retour fait 20 km. La masse annuelle émise est le produit de la distance totale par l’émission kilométrique du camion, exprimée en kilogrammes par kilomètre.

$$m_{\mathrm{camion}}=3\times 52\times 20\times 1{,}218\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{camion}}\approx 3\,800\ \mathrm{kg}\ \text{de CO}_2\ \text{par an}}$$

Si 115,00 m³ et 38,33 m³ étaient des volumes exacts, quatre rotations seraient nécessaires et le bilan serait de 5 066,88 kg de CO₂ par an.

### Q2.3

#### Solution

À quatre personnes par voiture, les 400 000 visiteurs représentent 100 000 allers-retours de 20 km. Le facteur d’émission est de 0,120 kg de CO₂ par kilomètre.

$$m_{\mathrm{voitures}}=\frac{400\,000}{4}\times 20\times 0{,}120\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{voitures}}=240\,000\ \mathrm{kg}\ \text{de CO}_2\ \text{par an}}$$

**Le choix d’Odysseum est favorable pour les déplacements comparés.** Le transport de l’eau de Palavas vers Odysseum émet environ 3,8 t par an, contre 240 t pour les trajets automobiles supplémentaires simulés vers Palavas.

**Gestion du bassin A3**

### Q2.4

#### Solution

| Repère DT8 | Matériel de traitement | Fonction dans le LSS1 |
|---|---|---|
| 1 | Filtre biologique | Traiter les résidus azotés, en particulier éliminer les nitrates selon le DT7. |
| 2 | Écumeur associé à l’ozoneur | Oxyder la matière organique avec l’ozone et en extraire une partie par écumage. |
| 3 | Filtre à sable | Retenir les particules en suspension. |
| 4 | Stérilisateur UV | Désinfecter l’eau en inactivant les microorganismes visés. |
| 5 | Échangeur à plaques | Chauffer ou refroidir l’eau pour maintenir la température nominale de 18 °C. |

### Q2.5

#### Solution

| Trait du DR3 | Nature et destination de l’eau |
|---|---|
| Trait discontinu | Eau de sortie des bassins, à traiter. Au bassin A3, elle part de la surverse S. |
| Flèche évidée | Eau de mer usée à évacuer. |
| Trait continu | Eau de mer traitée, à l’entrée des bassins. Elle revient en E au bassin A3. |

Les apports extérieurs repérés sur le DT8 sont **l’air d’aération, l’eau de mer neuve, l’eau douce, l’ozone et l’air de décolmatage**.

### Q2.6

#### Solution

Le DT6 indique un volume à traiter de 21 m³ et un débit de filtration de 13 m³ par heure. Le temps nécessaire pour faire passer ce volume à travers le filtre vaut $t=V/Q$.

$$t=\frac{21\times 60}{13}\ \mathrm{min}$$

$$\boxed{t\approx 96{,}92\ \mathrm{min}}$$

Le temps de filtration est **inférieur à 97 minutes**.

### Q2.7

#### Solution

Le filtre à sable impose un pompage et consomme de l’énergie. Il se colmate et son nettoyage consomme de l’eau et produit des effluents chargés en impuretés. Il retient les particules et le traitement des composés azotés dissous relève de la régulation biologique. **Les eaux de lavage doivent être collectées et traitées avant rejet.** Un apport d’eau de mer neuve compense l’eau évacuée du circuit.

### Q2.8

#### Solution

Le brassage favorise les échanges de gaz en surface. Il augmente l’oxygénation de l’eau et facilite le dégazage du CO₂. La circulation limite les zones stagnantes et entraîne les particules vers le traitement. La **pompe de brassage** assure cette circulation dans le bassin.

### Q2.9

#### Solution

Sur le graphique **triphasé** du DT9, on repère un débit de 30 m³ par heure et une HMT de 2,5 m. La seule courbe permettant d’atteindre ce débit avec au moins cette hauteur est celle de l’AV 250. À ce débit, elle fournit environ 5 m de hauteur manométrique sur l’abaque. Le tableau donne **AV 250 triphasée 400 V, référence 58 50 210**, de puissance 1,50 kW. Le débit réel dépendra du point de fonctionnement sur le circuit.

**Éclairage du bassin des mérous et murènes**

### Q2.10

#### Solution

L’éclairage doit **mettre en valeur les mérous et les murènes pour les visiteurs** tout en leur assurant un cycle lumineux proche de celui du milieu naturel. Il faut considérer le flux lumineux, la température de couleur au fil de la journée, la durée de l’éclairement et l’efficacité lumineuse, que l’on veut élevée pour réduire la consommation d’électricité. La profondeur et l’orientation des projecteurs influencent la lumière reçue dans les différentes zones.

### Q2.11

#### Solution

La carte du DT11 donne en surface un **minimum de 162 et un maximum de 5 760**, dans l’unité « lm » inscrite sur le document. Sur les 2,25 m d’eau, la lumière est atténuée avec la profondeur. Le fond est donc moins éclairé que la surface.

Les zones éclairées rendent les poissons visibles au public. Les zones plus sombres leur offrent des refuges et permettent aux animaux de choisir une zone adaptée à leur comportement.

### Q2.12

#### Solution

La lumière chaude, seule au début et à la fin de la période éclairée, évoque l’aube et le crépuscule. L’ajout de la lumière froide simule la pleine journée. La régularité de l’alternance jour-nuit favorise le rythme biologique des poissons.

| Groupe | Type et repères DT11 | Température de couleur | Puissance par projecteur | Flux par projecteur |
|---|---|---:|---:|---:|
| Chaud | HQI 50 (L-1, L-5, L-6) | 3 000 K | 50 W | 930 lm |
| Froid | HQI 150 (L-2, L-3, L-4) | 6 000 K | 150 W | 12 500 lm |

Sur le DR4, on part des deux groupes éteints. À chaque test, si l’heure courante est inférieure au seuil, la branche de retour répète le test. Dès que le seuil est atteint, on exécute l’action et on passe à l’étape suivante.

| Test successif | Action à exécuter quand le test est vrai |
|---|---|
| Heure courante ≥ 8 h | Allumer les HQI 50. |
| Heure courante ≥ 9 h | Allumer les HQI 150. |
| Heure courante ≥ 19 h | Éteindre les HQI 150. |
| Heure courante ≥ 20 h | Éteindre les HQI 50, puis terminer le cycle journalier. |

### Q2.13

#### Solution

**Le bassin A3 répond au cas d’utilisation du DT5, observer les mérous et murènes de Méditerranée.** Ses parois transparentes et son éclairage rendent les poissons visibles. Le traitement rend l’eau claire, l’échangeur la maintient autour de 18 °C et le brassage participe à son oxygénation, sous réserve d’un débit suffisant.

**Le bassin constitue une approximation du milieu naturel.** Il est peu végétalisé. La filtration, l’appoint d’eau de mer, le brassage et la régulation thermique maintiennent une partie des conditions nécessaires aux poissons. L’éclairage commandé par groupes reproduit une succession simplifiée du jour et de la nuit.

**Analyse de la gestion de l’entretien et de la maintenance de l’aquarium**

### Q2.14

#### Solution

Le réseau permet **la supervision locale et à distance des paramètres et des alarmes du bassin A3**, comme la température, le pH ou un défaut de la pompe de brassage. Les adresses du routeur DT13 sont **89.250.10.17 côté Internet (publique)** et **192.168.1.1/24 côté LAN (privée)**. L’automate TSX Micro qui relie le bus Modbus au LAN est adressé en 192.168.1.42/24.

### Q2.15

#### Solution

Le routeur modem ADSL est la **passerelle entre le LAN et Internet**. Il route les paquets destinés à un autre réseau, ce qui permet notamment les échanges de supervision avec l’extérieur. Son modem assure le raccordement ADSL et la traduction d’adresses permet aux équipements privés de communiquer via l’adresse publique du routeur.

### Q2.16

#### Solution

Le préfixe /24 correspond au **masque 255.255.255.0**. Un ET logique entre une adresse du LAN et ce masque conserve les trois premiers octets et met le dernier à zéro. On obtient pour chaque appareil **l’adresse réseau 192.168.1.0/24**. Les appareils Ethernet du DT13 sont reliés par le switch, ont des adresses distinctes et appartiennent au même sous-réseau. Ils peuvent donc communiquer directement sur le LAN.

Le DT13 indique 10 PC dans les salles, 6 appareils de gestion, 10 PC du côté de la billetterie et des services, et 3 appareils de supervision. Avec l’imprimante, cela fait **30 équipements utilisateurs ou techniques**. L’interface LAN du routeur porte le total à **31 adresses IPv4 occupées**. Le switch n’a pas d’adresse indiquée et les appareils derrière le TSX Micro sont sur le bus Modbus.

### Q2.17

#### Solution

Des **points d’accès Wi-Fi raccordés au switch du LAN**, distribués pour couvrir le bâtiment, permettent aux tablettes d’accéder à la supervision du bassin. La passerelle ADSL donne accès à Internet et à la messagerie.

Le /24 laisse huit bits d’hôte. L’adresse du réseau et l’adresse de diffusion sont réservées.

$$N_{\mathrm{utilisables}}=2^8-2$$

$$N_{\mathrm{utilisables}}=254$$

Le plan du DT13 laisse donc $254-31$, soit **223 adresses libres avant ajout des points d’accès**. Un point d’accès recevant une adresse de gestion sur le LAN laisse au plus **222 tablettes**. Avec plusieurs points d’accès, on retire autant d’adresses que de points d’accès ainsi adressés. C’est une borne d’adressage.

Un accès Wi-Fi pour les visiteurs, sur un réseau distinct de la supervision, pourrait donner accès à un parcours multimédia avec des fiches d’espèces et des explications sur la biodiversité. Le public disposerait ainsi d’informations liées aux bassins pendant la visite, ce qui renforcerait l’attractivité de l’aquarium.

## Bilan

Le simulateur produit un tangage et son vérin est dimensionné à partir de l’effort maximal en position haute. Pour le bassin A3, le traitement et le brassage de l’eau, l’éclairage et la supervision concourent à l’observation des poissons dans des conditions proches de leur milieu. Le temps de filtration du volume net, soit environ 96,92 minutes, vérifie le seuil de 97 minutes. Dans la comparaison de transports du sujet, l’implantation retenue réduit les émissions étudiées.

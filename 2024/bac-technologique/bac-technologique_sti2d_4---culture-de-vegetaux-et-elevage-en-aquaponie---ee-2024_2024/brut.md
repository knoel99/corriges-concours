# Bac technologique STI2D — 4 - Culture de végétaux et élevage en aquaponie - EE 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c04862f87a00533b362677af73e90a33458ebd90#diff-8617c49e8502e48b9e0c8c8150c7d3e9ed1f1cb73d0e8157305e504ad91e1298) |

## Présentation du sujet

L’oral de contrôle d’ingénierie, innovation et développement durable, enseignement spécifique Énergie et Environnement, porte sur l’agrandissement d’une ferme aquaponique à cinq stations. Chaque station associe un bassin à truites et un bac de culture. L’eau est pompée vers le bac de culture, puis retourne au bassin par gravité. Les cinq premières questions examinent l’intérêt du système, la capacité du bassin, la structure, la commande et le réseau local. Les cinq suivantes portent sur la chaîne de puissance et le choix du groupe motopompe.

## Partie relative aux enseignements communs

### Q1

#### Solution

Les trois piliers du développement durable s’appliquent à l’installation de la façon suivante.

- **Environnemental.** L’eau circule en circuit fermé, ce qui limite les prélèvements et les renouvellements d’eau. Les bactéries transforment les composés azotés issus des déjections en nitrates assimilables par les plantes. Ce recyclage réduit les besoins en engrais chimiques et en autres intrants. Le bac de culture participe au traitement de l’eau qui retourne au bassin.
- **Économique.** La même installation fournit deux productions valorisables, les poissons et les végétaux. Le DTR1 indique une productivité piscicole comparable à celle d’une pisciculture et une production végétale pouvant être plus rapide et au moins aussi importante qu’en hydroponie. La qualité des produits augmente leur valeur ajoutée. Le dossier mentionne également les subventions du FEAMP.
- **Social.** La création de coopératives favorise l’entraide entre producteurs et facilite leurs démarches de certification des produits.

### Q2

#### Solution

La masse prévue est de **70 kg de truites arc-en-ciel par bassin**. Avec une densité d’élevage maximale $d_{\max}$ de $20\,\mathrm{kg\,m^{-3}}$, le volume minimal vaut

$$V_{\min}=\frac{m_{\mathrm{truites}}}{d_{\max}}$$

En divisant 70 kg par 20 kg par mètre cube, on obtient

$$\boxed{V_{\min}=3{,}5\,\mathrm{m^3}}$$

### Q3

#### Solution

Les deux poutres longitudinales repérées dans le DTR3 se partagent également la charge du bac. Chacune supporte une masse de 1 250 kg. D’après le DTR2, la flèche maximale admissible pour une longueur $L$ de 8 m vaut

$$W_{\max}=\frac{L}{500}$$

$$W_{\max}=0{,}016\,\mathrm{m}$$

La flèche maximale simulée dans le DTR4 est de 0,01491 m, soit 14,91 mm. Elle est inférieure aux 16 mm admissibles. **Les poutres respectent le critère de flèche sous la charge étudiée.**

### Q4

#### Solution

La pompe est **mise en marche dès que l’eau atteint le niveau haut** et **arrêtée dès que l’eau passe sous le niveau 3/4**, d’après le DTR2. Entre ces deux seuils elle conserve son état. D’après les DTR5 et DTR6, chaque capteur est à 1 dès que l’eau atteint sa hauteur.

| Niveau le plus haut atteint | cf1 | cf2 | cf3 | cf4 | cf5 | SET | RESET |
|---|---:|---:|---:|---:|---:|---:|---:|
| Haut | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| 3/4 | 0 | 1 | 1 | 1 | 1 | 0 | 0 |
| 1/2 | 0 | 0 | 1 | 1 | 1 | 0 | 1 |
| 1/4 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
| Bas | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| Aucun | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

Avec $c_i$ l’état du capteur de numéro $i$, la juxtaposition pour le ET, le signe $+$ pour le OU et la barre pour la négation, les commandes s’écrivent

$$\boxed{\mathrm{SET}=c_1c_2c_3c_4c_5}$$

$$\boxed{\mathrm{RESET}=\overline{c_1}\,\overline{c_2}\left(c_4c_5+\overline{c_3}\,\overline{c_4}\right)}$$

Dans la table, les quatre cas d’arrêt correspondent à cf2 à 0 et le seul cas de mise en marche correspond à cf1 à 1. Sur ces états possibles des capteurs, on peut donc aussi écrire

$$\mathrm{SET}=c_1$$

$$\mathrm{RESET}=\overline{c_2}$$

### Q5

#### Solution

Le DTR7 donne l’adresse IPv4 de chaque appareil. Avec le masque 255.255.255.0, le ET bit à bit conserve les trois premiers octets et met le dernier à zéro.

| Appareil | Adresse IPv4 | Adresse du réseau |
|---|---|---|
| Contrôleur de la station 1 | 192.168.65.10/24 | 192.168.65.0/24 |
| Poste de supervision | 192.168.65.11/24 | 192.168.65.0/24 |

**Les deux appareils peuvent communiquer sur le réseau local.** Leurs adresses d’hôtes sont distinctes, ils appartiennent au même sous-réseau et sont reliés au même commutateur.

## Partie relative à l’enseignement spécifique

### Q6

#### Solution

1. **Flux électrique** à l’entrée du moteur.
2. **Flux mécanique de rotation** transmis par l’arbre du moteur à la pompe.
3. **Flux hydraulique** fourni par la pompe à l’eau.

### Q7

#### Solution

Le DTR2 impose de pomper au moins deux fois le volume d’eau du bassin par heure. Pour le volume $V$ de 4 m³, avec une fréquence de renouvellement minimale $n$ de $2\,\mathrm{h^{-1}}$, on obtient

$$Q_{\min}=nV$$

$$\boxed{Q_{\min}=8\,\mathrm{m^3\,h^{-1}}}$$

Le facteur de conversion des mètres cubes par heure en litres par minute vaut $1000/60$. Le débit minimal est donc

$$\boxed{Q_{\min}\approx133{,}3\,\mathrm{L\,min^{-1}}}$$

Dans le DTR8, le dénivelé du groupe immergé au refoulement est la somme des deux cotes verticales de 1,20 m et 0,70 m. En les notant $h_1$ et $h_2$, on trouve

$$H_R=h_1+h_2$$

$$\boxed{H_R=1{,}90\,\mathrm{mCE}}$$

### Q8

#### Solution

D’après le DTR9, on ajoute à la hauteur de refoulement les pertes de charge $J_R$ de 2 mCE et la pression résiduelle $P_R$ de 6 mCE, exprimée en hauteur d’eau.

$$H_{\mathrm{MT}}=H_R+J_R+P_R$$

$$\boxed{H_{\mathrm{MT}}=9{,}90\,\mathrm{mCE}}$$

À la hauteur de 10 mCE prescrite pour le choix, la courbe TOP5 du DTR10 donne environ 150 L/min, au-dessus des 133,3 L/min requis. La courbe TOP4 donne environ 80 L/min à cette hauteur et les modèles inférieurs ne satisfont pas le besoin. **Le groupe motopompe à retenir est le TOP5.**

### Q9

#### Solution

Au point de fonctionnement imposé, le débit de 9 m³/h correspond à 150 L/min. Avec $Q$ exprimé en litres par minute, le DTR9 donne la puissance hydraulique utile

$$P_p=\frac{QH_{\mathrm{MT}}g}{60}$$

$$P_p=\frac{150\times 10\times 9{,}81}{60}\,\mathrm{W}$$

$$\boxed{P_p\approx245\,\mathrm{W}}$$

Le moteur fournit à la pompe une puissance mécanique $P_{\mathrm{arbre}}$. Le rendement de la pompe vaut 0,40.

$$P_{\mathrm{arbre}}=\frac{P_p}{\eta_p}$$

$$P_{\mathrm{arbre}}\approx613\,\mathrm{W}$$

Avec un rendement moteur de 0,85, la puissance électrique absorbée vaut

$$P_{\mathrm{am}}=\frac{P_{\mathrm{arbre}}}{\eta_m}$$

$$\boxed{P_{\mathrm{am}}\approx721\,\mathrm{W}}$$

### Q10

#### Solution

**Le projet valorise les déjections des poissons, économise de l’eau et associe deux productions sur chaque station.** Les cinq stations représentent une capacité visée de 350 kg de truites et de 125 m² de culture. La coopérative peut faciliter l’entraide et la certification.

Pour chaque station, les 4 m³ retenus pour le calcul correspondent à 17,5 kg de truites par mètre cube, sous la limite de 20 kg/m³. Le bassin doit encore contenir au moins 3,5 m³ lorsque le niveau d’eau est au plus bas. La flèche simulée des poutres respecte la limite de 16 mm. Les capteurs permettent la commande aux deux seuils et le réseau local permet la supervision de la station.

**Le groupe TOP5 fournit un débit suffisant en marche** au point étudié, avec environ 9 m³/h pour un minimum de 8 m³/h sous une hauteur manométrique d’environ 10 mCE. La puissance électrique absorbée est d’environ 0,72 kW par groupe en fonctionnement.

Pour pomper les 8 m³ exigés en une heure à 9 m³/h, la pompe doit fonctionner au moins $8/9$ d’heure, soit **53 min 20 s par heure**. Le dossier ne précise pas la durée des arrêts commandés par les flotteurs. Le volume effectivement pompé en une heure reste donc à vérifier.

## Bilan

La capacité du bassin se vérifie par la densité d’élevage et la structure par la comparaison de la flèche simulée au seuil admissible. Le choix de la motopompe dépend du couple débit-hauteur, puis les rendements permettent de remonter de la puissance fournie à l’eau à la puissance absorbée par le moteur.

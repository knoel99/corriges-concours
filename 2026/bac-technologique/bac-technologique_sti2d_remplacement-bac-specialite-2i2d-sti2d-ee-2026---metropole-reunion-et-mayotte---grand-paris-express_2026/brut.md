# Bac technologique STI2D — remplacement Bac Spécialité 2I2D/STI2D EE 2026 - Métropole, Réunion et Mayotte - Grand Paris Express 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/006716e1ec1520e95317617a08be992d00543dab#diff-466b52cc334ff1b9930f7d06889abe0a29a8070c404a3d2a7a5213f64015fe64) |

## Présentation du sujet

L’épreuve 26-2D2IDEEME3 porte sur la ligne 15 Sud du Grand Paris Express et la gare Arcueil-Cachan. La partie commune (durée indicative de 2 h 30, 14 points) étudie les déplacements, le béton des parois moulées, l’éclairage des trains et les escaliers mécaniques. La partie spécifique Énergies et environnement (durée indicative de 1 h, 6 points) étudie l’alimentation des voies et la chaîne de traction des rames MR6V. Les deux parties se traitent sur des copies séparées.

## Partie 1 — Quel est l’intérêt de la ligne 15 Sud du Grand Paris Express pour les usagers et les riverains ?

### Q1.1

#### Solution

- **Environnement**. Le projet prévoit la restauration de mares forestières qui constituent des habitats pour les amphibiens (DT1).
- **Société**. Des heures de chantier sont réservées à des personnes en insertion (DT1).
- **Économie**. Une partie des travaux est confiée à des groupements d’entreprises du territoire, ce qui soutient l’activité locale (DT1).

### Q1.2

#### Solution

Pour chaque mode de transport, les émissions sont le produit de la distance $d$ par le facteur d’émission $f$ du DT2. Pour un trajet mixte, on additionne les émissions de chaque tronçon.

$$
G_{\text{métro + RER}} = d_{\text{métro}} f_{\text{métro}} + d_{\mathrm{RER}} f_{\mathrm{RER}}
$$

| Mode | Calcul en g CO₂e par voyageur | Émissions par voyageur |
|---|---:|---:|
| Métro + RER | $13 \times 3{,}8 + 26 \times 6{,}6$ | **221 g CO₂e** |
| Bus | $32 \times 89$ | 2 848 g CO₂e |
| Voiture | $30 \times 134$ | 4 020 g CO₂e |

**Le trajet en métro + RER est le moins carboné parmi les trajets actuels.**

### Q1.3

#### Solution

On applique aux 33 km de la ligne 15 Sud le facteur d’émission du métro, soit 3,8 g CO₂e par voyageur et par kilomètre.

$$
G_{15} = d_{15} f_{\text{métro}}
$$

$$
\boxed{G_{15} = 125{,}4\ \mathrm{g\,CO_2e}\ \text{par voyageur}}
$$

La baisse relative se calcule à partir du trajet actuel en métro + RER.

$$
r = \frac{G_{\text{métro + RER}}-G_{15}}{G_{\text{métro + RER}}}
$$

$$
\boxed{r \approx 43{,}3\,\%}
$$

### Q1.4

#### Solution

Le trajet Arcueil-Cachan → Pont de Sèvres dure 50 min avec la solution actuelle et 10 min 45 s avec la ligne 15 Sud (DT3).

$$
\Delta t = t_{\mathrm{actuel}} - t_{15}
$$

En retranchant 10 min 45 s de 50 min, on obtient **un gain de 39 min 15 s**.

### Q1.5

#### Solution

Les créneaux de pointe sont 8 h–10 h et 17 h–19 h (DT4). Les trains passent toutes les 2 min dans chacun des deux sens. Le nombre de passages par sens est donc donné par le rapport de la durée des pointes $T_{\mathrm{pointe}}$ à l’intervalle $\Delta t$.

$$
n = \frac{T_{\mathrm{pointe}}}{\Delta t}
$$

$$
n = \frac{240}{2}
$$

On compte 120 passages dans chaque sens. Chaque train a une capacité $C$ de 1 000 voyageurs. Par paire de passages, le nombre moyen de voyageurs entrant ou sortant de la gare représente $p=20\,\%$ de la capacité cumulée $2C$, soit 400 voyageurs.

$$
N_{\mathrm{pointe}} = 2n p C
$$

$$
N_{\mathrm{pointe}} = 2 \times 120 \times 0{,}20 \times 1\,000
$$

**Le total pour les deux sens est de 48 000 voyageurs pendant les quatre heures de pointe.**

### Q1.6

#### Solution

$$
N_{\mathrm{jour}} = N_{\mathrm{pointe}} + N_{\mathrm{normal}}
$$

$$
\boxed{N_{\mathrm{jour}} = 93\,000\ \text{voyageurs}}
$$

Le total de 48 000 et 45 000 voyageurs est **inférieur de 2 000 voyageurs à la prévision de 95 000**, soit un écart d’environ 2,1 % de la prévision.

### Q1.7

#### Solution

- **Pour les usagers**, le trajet Arcueil-Cachan → Pont de Sèvres est raccourci de **39 min 15 s**.
- **Pour les riverains**, le report de trajets de la voiture vers le métro peut réduire la circulation routière et les nuisances sonores associées.

## Partie 2 — Comment les solutions technologiques envisagées limitent les impacts environnementaux lors de la construction de la gare ?

### Q2.1

#### Solution

Le béton étudié est constitué d’**eau, de ciment, de sable et de graviers**. Le sable et les graviers forment les granulats. Le **ciment** représente 98 % de l’empreinte carbone de la fabrication des composants dans le DT6.

### Q2.2

#### Solution

Lors de la cuisson du calcaire et de l’argile pour produire le clinker, la **décarbonatation du calcaire** libère du CO₂. Elle représente **60 % des émissions** de la fabrication du ciment selon le DT7. On réduit ces émissions en **diminuant la part de clinker** dans le ciment et en la remplaçant par davantage d’ajouts, comme des laitiers ou des cendres.

### Q2.3

#### Solution

Le volume est le produit de la surface des parois par leur épaisseur. Le DT6 donne 30 000 m² et 122 cm, soit 1,22 m.

$$
V = S e
$$

$$
\boxed{V = 36\,600\ \mathrm{m^3}}
$$

### Q2.4

#### Solution

Le dosage $d$ de 385 kg par mètre cube correspond à 0,385 t par mètre cube. Pour les deux ciments, la masse est la même.

$$
m = V d
$$

$$
m = 14\,091\ \mathrm{t}
$$

Le DT7 donne un facteur d’émission $f$ de 866 kg CO₂e/t pour le CEM I et de 461 kg CO₂e/t pour le CEM III/A. Les émissions de fabrication du ciment de chaque variante sont données par le produit suivant.

$$
G = m f
$$

| Grandeur du DR1 | CEM I standard | CEM III/A bas carbone |
|---|---:|---:|
| Masse de ciment (t) | 14 091 | 14 091 |
| Facteur d’émission (kg CO₂e/t) | 866 | 461 |
| Émissions totales (kg CO₂e) | 12 202 806 | **6 495 951** |

$$
\Delta G = G_{\mathrm{CEM\,I}} - G_{\mathrm{CEM\,III/A}}
$$

**La quantité de CO₂e évitée est de 5 706 855 kg.** La variation signée du CEM III/A par rapport au CEM I vaut −5 706 855 kg CO₂e.

### Q2.5

#### Solution

Le CEM I est la référence. La masse est la même dans les deux variantes, donc le rapport des émissions peut se calculer à partir des facteurs d’émission.

$$
r = \frac{G_{\mathrm{CEM\,I}}-G_{\mathrm{CEM\,III/A}}}{G_{\mathrm{CEM\,I}}}
$$

$$
r = \frac{866-461}{866}
$$

**La réduction est d’environ 46,8 %**, soit une variation signée de −46,8 % sur le DR1.

### Q2.6

#### Solution

La substitution réduit d’environ 46,8 % les émissions dues au ciment. Si les autres constituants gardent la même empreinte et que le ciment représente 98 % de l’empreinte du béton de référence (DT6), la réduction estimée pour le béton des parois est de $0{,}98 \times \frac{866-461}{866}$, soit environ **45,8 %**. **L’exigence de réduction d’au moins 40 % est satisfaite pour les parois moulées dans ce modèle.**

## Partie 3 — Comment réduire l’énergie consommée par l’éclairage d’un train ?

### Q3.1

#### Solution

On multiplie la puissance unitaire par le nombre d’éclairages de chaque type. Le DT5 donne la puissance d’un éclairage latéral par mètre, ce qui impose de multiplier aussi par la longueur d’un bandeau.

| Éclairages | Calcul pour une voiture en W | Puissance pour une voiture |
|---|---:|---:|
| Latéraux | $2 \times 18 \times 8$ | **288 W** |
| Centraux | $3 \times 25$ | **75 W** |
| Seuils de porte | $6 \times 5$ | **30 W** |

### Q3.2

#### Solution

Pour chaque type d’éclairage retenu, la puissance du train vaut six fois celle d’une voiture. La puissance des seuils est négligée dans cette question.

| Éclairages | Calcul pour le train en W | Puissance retenue pour le train |
|---|---:|---:|
| Latéraux | $6 \times 288$ | **1 728 W** |
| Centraux | $6 \times 75$ | **450 W** |
| Seuils de porte | Puissance négligée | Case grisée du DR2 à laisser vide |

La puissance calculée est de **2 178 W**. Pour les calculs suivants, l’énoncé fixe la puissance de référence à 2 150 W.

### Q3.3

#### Solution

L’éclairage fonctionne 19 h 45 min par jour, soit 19,75 h, avec une puissance constante de 2,150 kW.

$$
E_{\mathrm{fixe}} = P t
$$

$$
\boxed{E_{\mathrm{fixe}} \approx 42{,}46\ \mathrm{kWh}}
$$

### Q3.4

#### Solution

Le DR3 teste d’abord si le train est en gare avec des portes ouvertes. La branche « oui » force les trois types d’éclairage au niveau 3. Dans la branche « non », les trois tests horaires déterminent les sorties suivantes.

| Condition sélectionnée sur le DR3 | Latéraux | Centraux | Seuils de porte |
|---|---:|---:|---:|
| En gare, portes ouvertes | 3 | 3 | 3 |
| 5 h 30–6 h ou 21 h–1 h 15 | **1** | **1** | **0** |
| 6 h–9 h, 12 h–15 h ou 18 h–21 h | **2** | **2** | **0** |
| 9 h–12 h ou 15 h–18 h | **3** | **3** | **0** |

Chaque bloc d’action revient au test « Train en gare portes ouvertes ? ».

### Q3.5

#### Solution

On additionne les durées des créneaux d’un même niveau. Le créneau 21 h–1 h 15 dure 4 h 15 min, en comptant le passage à minuit. L’énergie de chaque niveau se calcule sur la durée cumulée $t_i$ avec la puissance du DR4.

$$
E_i = P_i t_i
$$

| Grandeur du DR4 | Niveau 1 | Niveau 2 | Niveau 3 |
|---|---:|---:|---:|
| Pourcentage de la puissance | 57 % | 76 % | 100 % |
| Puissance absorbée (W) | 1 225,5 | 1 634 | 2 150 |
| Durée cumulée (h) | $0{,}50 + 4{,}25$ | $3 + 3 + 3$ | $3 + 3$ |
| Durée à reporter (h) | **4,75** | **9** | **6** |
| Calcul de l’énergie en kWh | $1{,}2255 \times 4{,}75$ | $1{,}634 \times 9$ | $2{,}150 \times 6$ |
| Énergie consommée (kWh) | **5,821** | **14,706** | **12,900** |

Le calcul suit les niveaux programmés des éclairages latéraux et centraux. Il faudrait connaître les durées d’ouverture des portes pour chiffrer l’effet des passages forcés au niveau 3.

### Q3.6

#### Solution

$$
E_{\mathrm{cycle}} = E_1 + E_2 + E_3
$$

$$
\boxed{E_{\mathrm{cycle}} \approx 33{,}43\ \mathrm{kWh}}
$$

### Q3.7

#### Solution

On compare les énergies journalières avant arrondi.

$$
\Delta E = E_{\mathrm{fixe}}-E_{\mathrm{cycle}}
$$

$$
\Delta E \approx 9{,}04\ \mathrm{kWh}
$$

$$
r = \frac{\Delta E}{E_{\mathrm{fixe}}}
$$

**Le cycle circadien réduit la consommation quotidienne d’environ 21,3 %** dans le calcul du sujet, grâce aux plages durant lesquelles l’éclairage est réglé aux niveaux 1 ou 2.

## Partie 4 — Comment réduire la consommation énergétique des escaliers mécaniques permettant d’accéder aux quais ?

### Q4.1

#### Solution

| Bloc repéré sur le DR5 | Fonction |
|---|---|
| Coffret d’alimentation électrique et protections | **Alimenter** |
| Variateur de vitesse | **Distribuer** |
| Moteur asynchrone | **Convertir** |
| Réducteur | **Adapter** |
| Transmissions par chaînes | **Transmettre** |

### Q4.2

#### Solution

| Liaison repérée sur le DR5 | Énergie |
|---|---|
| Variateur → moteur asynchrone | **Électrique** |
| Moteur asynchrone → frein mécanique | **Mécanique de rotation** |
| Frein mécanique → réducteur | **Mécanique de rotation** |
| Réducteur → transmissions par chaînes | **Mécanique de rotation** |
| Transmissions par chaînes → marches | **Mécanique de translation des marches** |

### Q4.3

#### Solution

Le dénivelé $H$ est le côté opposé à l’angle de 30° et la distance inclinée $L_1$ est l’hypoténuse.

$$
L_1 = \frac{H}{\sin(30^\circ)}
$$

$$
\boxed{L_1 = 14{,}8\ \mathrm{m}}
$$

Pour une vitesse de 0,5 m/s, le temps de parcours de la partie inclinée est donné par le rapport de la distance à la vitesse.

$$
t = \frac{L_1}{v}
$$

$$
\boxed{t = 29{,}6\ \mathrm{s}}
$$

### Q4.4

#### Solution

Le DT8 indique **30 s** pour l’escalier du rez-de-chaussée au niveau −1. Les 29,6 s calculées s’arrondissent à 30 s. **Les deux durées concordent à la seconde près.**

### Q4.5

#### Solution

Les créneaux de pointe du DT4 durent 4 h au total. Pour un escalier, la puissance moyenne pendant ces créneaux est de 12 kW.

$$
E_{\mathrm{pointe}} = P_{\mathrm{pointe}} T_{\mathrm{pointe}}
$$

$$
\boxed{E_{\mathrm{pointe}} = 48\ \mathrm{kWh}\ \text{par jour}}
$$

### Q4.6

#### Solution

Un escalier absorbe 52 kWh aux heures normales, soit **4 kWh de plus** que les 48 kWh des heures de pointe. Les heures normales s’étendent sur 15 h 45 min contre 4 h de pointe.

On peut **faire fonctionner l’escalier à vitesse réduite en l’absence de voyageurs**, grâce à un détecteur à l’entrée qui déclenche le retour à la vitesse normale à l’approche d’un usager.

## Partie A — Comment sont alimentés les trains circulant sur la ligne 15 Sud ?

### QA.1

#### Solution

On lit la tension de chaque point sur le DRS1, puis on utilise la colonne alternatif ou continu du DTS1.

| Point | Tension indiquée | Régime | Domaine |
|---|---:|---|---|
| 1, arrivée Enedis | 20 kV à 50 Hz | **Alternatif (AC)** | **HTA** |
| 2, départs vers les transformateurs | 20 kV à 50 Hz | **Alternatif (AC)** | **HTA** |
| 3, entrées des redresseurs | 1 170 V à 50 Hz | **Alternatif (AC)** | **HTA** |
| 4, sorties des redresseurs | 1 500 V | **Continu (DC)** | **BT** |

La HTA en alternatif commence strictement au-dessus de 1 000 V. En continu, la borne de 1 500 V appartient à la BT.

### QA.2

#### Solution

Les transformateurs GTG1a, GTG1b, GTG2a et GTG2b réalisent une adaptation **AC/AC**. Ils **abaissent la tension triphasée de 20 kV à 1 170 V**. La fréquence reste de 50 Hz.

### QA.3

#### Solution

RED G1 et RED G2 réalisent une conversion **AC/DC**. Ils redressent les tensions et courants alternatifs triphasés aux secondaires des transformateurs (1 170 V à 50 Hz) et fournissent une **tension continue de 1 500 V** à la distribution de traction, sous laquelle circule le courant continu de traction.

### QA.4

#### Solution

On surligne sur le DRS1 les deux arrivées au jeu de barres positif, puis les deux départs A.

```text
RED G1 (+) → SIA G1 → DIS G1 → jeu de barres positif
RED G2 (+) → SIA G2 → DIS G2 → jeu de barres positif

Jeu de barres → DUR A1 → SEC A1 → caténaire voie 1, section 1
Jeu de barres → DUR A2 → SEC A2 → caténaire voie 2, section 1
```

Le retour se fait par les **rails communs aux sections**, reliés au conducteur négatif puis, via les pôles négatifs de SIA G1 et SIA G2, aux bornes négatives des redresseurs. On maintient ouverts les départs B1 et B2 ainsi que les liaisons CSEP vers la section 2 et les liaisons ISCC vers le retour.

### QA.5

#### Solution

Le DRS1 indique **1 500 V DC** à la distribution de traction. Cette valeur correspond à la tension nominale de captation du MR6V (DTS2) et dépasse sa tension minimale permanente de 1 200 V DC. **L’alimentation est compatible avec la rame au régime nominal.**

## Partie B — Quels sont les éléments constitutifs de la chaîne de traction d’un train et quel est son rendement lorsque celui-ci se déplace ?

### QB.1

#### Solution

| Repère du DTS5 | Élément identifié avec le DTS4 |
|---|---|
| 1 | **Pantographe** |
| 2 | **Convertisseur de puissance DC/AC** (onduleur) |
| 3 | **Moteur de traction asynchrone triphasé** |
| 4 | **Roue motrice**, dans l’ensemble « réducteurs + roues » |

### QB.2

#### Solution

Chacun des quatre pantographes du train alimente un coffre de traction (DTS3). La rame dispose donc de **quatre coffres de traction**. On répartit également entre eux la puissance de traction de 3 500 kW absorbée à la caténaire.

$$
P_{\mathrm{abs,coffre}} = \frac{P_{\text{caténaire}}}{N_{\mathrm{coffres}}}
$$

$$
\boxed{P_{\mathrm{abs,coffre}} = 875\ \mathrm{kW}}
$$

### QB.3

#### Solution

Avec un rendement de 95 % pour le convertisseur et des pertes négligeables dans les autres éléments du coffre, la puissance électrique fournie aux moteurs est donnée par le produit suivant.

$$
P_{\mathrm{sortie,coffre}} = \eta_{\mathrm{convertisseur}} P_{\mathrm{abs,coffre}}
$$

$$
\boxed{P_{\mathrm{sortie,coffre}} = 831{,}25\ \mathrm{kW}}
$$

### QB.4

#### Solution

Chaque coffre alimente deux bogies de deux moteurs, donc **quatre moteurs de traction**. En répartissant également la puissance de sortie du coffre entre eux, on obtient la puissance électrique absorbée par un moteur.

$$
P_{\mathrm{abs,moteur}} = \frac{P_{\mathrm{sortie,coffre}}}{4}
$$

$$
\boxed{P_{\mathrm{abs,moteur}} \approx 207{,}8\ \mathrm{kW}}
$$

### QB.5

#### Solution

On applique le rendement de 94,4 % à la puissance électrique absorbée par un moteur.

$$
P_{\mathrm{utile,moteur}} = \eta_{\mathrm{moteur}} P_{\mathrm{abs,moteur}}
$$

$$
\boxed{P_{\mathrm{utile,moteur}} \approx 196{,}2\ \mathrm{kW}}
$$

**Le moteur fonctionne en dessous de sa puissance nominale** de 250 kW (DTS6). Le point étudié représente environ 78,5 % de cette puissance.

### QB.6

#### Solution

Les quatre voitures motorisées totalisent seize moteurs. En conservant les valeurs de calcul avant arrondi, on obtient la puissance mécanique disponible aux arbres des moteurs.

$$
P_{\mathrm{utile,total}} = 16 P_{\mathrm{utile,moteur}}
$$

$$
P_{\mathrm{utile,total}} = 3\,138{,}8\ \mathrm{kW}
$$

Le rendement demandé rapporte cette puissance à la puissance absorbée à la caténaire pour la traction.

$$
\eta_{\mathrm{traction}} = \frac{P_{\mathrm{utile,total}}}{P_{\text{caténaire}}}
$$

$$
\boxed{\eta_{\mathrm{traction}} = 89{,}68\,\%}
$$

### QB.7

#### Solution

Dans les conditions de l’étude, **près de 90 % de la puissance électrique de traction prélevée à la caténaire est convertie en puissance mécanique aux arbres des moteurs**. Les pertes des convertisseurs et des moteurs représentent environ 361 kW sur les 3 500 kW absorbés.

## Bilan

Pour les hypothèses et les trajets étudiés, la ligne 15 Sud réduit d’environ 43 % les émissions par voyageur sur le trajet Pont de Sèvres → Noisy-Champs par rapport au métro + RER. Le ciment bas carbone permet d’atteindre l’objectif des parois moulées et le cycle circadien économise environ 9 kWh par rame et par jour. La chaîne de traction délivre environ 3,14 MW aux arbres des moteurs pour 3,5 MW prélevés à la caténaire.

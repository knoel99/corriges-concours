# Bac technologique STI2D — Bac STI2D 2026 - EE - Centre Hospitalier Sens - Métropole Réunion Mayotte 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/62f204cdf1aa3629c626e9287f0d6e6904ebeda9#diff-2e4e98efcf2c3d833f20f41b5f9b10ac4698d12f6f89502868c4101bcf5389c4) |

## Présentation du sujet

L’épreuve de 3 h 30 porte sur l’hélistation aménagée lors de l’extension du centre hospitalier de Sens. La partie commune comporte 25 questions (14 points, 2 h 30 indicatives) et l’enseignement spécifique Énergie et environnement en comporte 13 (6 points, 1 h indicative). Les deux parties sont indépendantes.

## Partie commune

L’étude traite de la trajectoire d’approche, du balisage, de l’identification radio de l’hélicoptère et de l’autonomie du dispositif d’immobilisation Hélilock.

## Partie 1 — Quelle trajectoire doit suivre l’hélicoptère pour limiter les nuisances sonores causées aux riverains ?

### Q1.1

#### Solution

- **Environnemental.** Le tri des déchets du chantier favorise leur valorisation.
- **Social.** L’hélistation sur le toit et la circulation verticale facilitent l’accès rapide des patients aux services d’urgence.
- **Économique.** Le choix de matériaux durables réduit les besoins de remplacement au cours de la vie du bâtiment.

### Q1.2

#### Solution

Le besoin fondamental est d’**assurer le service médical d’urgence en accueillant les hélicoptères du SAMU et en permettant le transfert rapide et sécurisé des patients**.

Sur le DR1, l’ovale supérieur relié au patient reçoit le **n° 2 « Accueillir les patients »**. L’ovale central, qui inclut l’accueil et la sécurité, reçoit le **n° 1 « Assurer le service médical d’urgence »**. L’ovale inférieur, au-dessus des cas d’accès sécurisé et de stabilité, reçoit le **n° 3 « Assurer la sécurité »**.

### Q1.3

#### Solution

L’approche, l’atterrissage et le décollage de l’hélicoptère génèrent une **nuisance sonore**, principalement due aux rotors et à la motorisation. Les rotations peuvent se produire de nuit.

### Q1.4

#### Solution

| Trajectoire (DT1) | Niveau sonore | Exposition et contraintes |
|---|---:|---|
| A | 81 dB | Approche dégagée qui évite le quartier résidentiel. Elle survole l’école et la maison de retraite, soit environ 330 personnes sensibles. |
| B | 79 dB | Trajet direct et court survolant une zone résidentielle dense d’environ 500 habitations, avec des nuisances possibles en soirée et la nuit. |
| C | 75 dB | Passage au-dessus de la zone commerciale, aligné sur le vent dominant. Parcours un peu plus long, avec une proximité relative de l’école. |

**La trajectoire C est retenue.** Elle présente le niveau sonore le plus faible des trois et évite le survol direct des zones sensibles.

### Q1.5

#### Solution

Sur l’échelle du DT2, 65 dB se situe entre 60 et 70 dB, dans la zone **« fatigue »**. Les passages peuvent causer de la gêne et de la fatigue et perturber le repos, notamment la nuit. Cette valeur est inférieure aux 85 dB à partir desquels le DT2 indique une zone de haut risque.

## Partie 2 — Comment la sécurité des usagers de la plateforme de l’héliport est assurée tout en réduisant son impact énergétique ?

### Q2.1

#### Solution

Les **balises périphériques vertes**, fixes et omnidirectionnelles, matérialisent les limites de l’aire de prise de contact et d’envol. Les **projecteurs à LED** éclairent sa surface pour permettre au pilote d’apprécier son état et de détecter un obstacle ou un dépôt, tout en évitant de l’éblouir.

### Q2.2

#### Solution

Le périmètre de l’aire de rayon $r$ vaut

$$L=2\pi r$$

Pour $r=9{,}8\ \mathrm{m}$, on obtient

$$\boxed{L\approx 61{,}6\ \mathrm{m}}$$

Sur le cercle, $n$ balises délimitent $n$ intervalles. Pour que chacun soit au plus de 3 m, il faut

$$n\geq \frac{L}{3\ \mathrm{m}}$$

Le quotient vaut environ 20,53. On retient l’entier supérieur, qui dépasse aussi le minimum de dix balises énoncé au DT3.

$$\boxed{n_{\min}=21}$$

### Q2.3

#### Solution

Les 26 balises dépassent le minimum de 21 calculé. Si elles sont régulièrement réparties, l’écart entre deux balises successives vaut

$$s=\frac{L}{26}$$

$$s\approx 2{,}37\ \mathrm{m}$$

L’écart est inférieur à 3 m et les six projecteurs atteignent l’effectif minimal. **L’installation satisfait les critères du DT3 sous l’hypothèse d’une répartition régulière des balises.**

### Q2.4

#### Solution

La puissance totale maximale est la somme des puissances absorbées par les balises et les projecteurs.

$$P_{\max}=26P_{\text{balise}}+6P_{\text{projecteur}}$$

Les balises absorbent 260 W et les projecteurs 270 W, soit

$$P_{\max}=0{,}530\ \mathrm{kW}$$

Avec $N$ nuits par an et $t_{100}$ heures par nuit à pleine puissance, l’énergie annuelle vaut

$$E_{100}=P_{\max}Nt_{100}$$

Pour 365 nuits de 8 h, les balises consomment 759,2 kWh et les projecteurs 788,4 kWh.

$$\boxed{E_{100}=1\,547{,}6\ \mathrm{kWh}}$$

### Q2.5

#### Solution

À 25 % de la puissance maximale pendant $t_{25}$ heures par nuit, l’énergie annuelle vaut

$$E_{25}=0{,}25P_{\max}Nt_{25}$$

Pour 365 nuits de 3 h, les balises consomment environ 71,2 kWh et les projecteurs 73,9 kWh.

$$\boxed{E_{25}\approx 145{,}1\ \mathrm{kWh}}$$

### Q2.6

#### Solution

L’énergie économisée est

$$\Delta E=E_{100}-E_{25}$$

$$\boxed{\Delta E\approx 1\,402{,}5\ \mathrm{kWh}}$$

Avec le prix unitaire $c$ du kilowattheure, l’économie financière est

$$\Delta C=c\Delta E$$

Au tarif de 0,20 € par kWh, l’économie annuelle est d’environ **280,50 €**.

### Q2.7

#### Solution

Le balisage délimite l’aire de manœuvre et les projecteurs rendent la surface et ses obstacles visibles. La commande radio ou GSM permet d’activer l’éclairage et d’ajuster son intensité selon les besoins. Dans le scénario étudié, la durée d’utilisation et la puissance moyenne diminuent, ce qui **réduit d’environ 90,6 % la consommation annuelle**.

$$\frac{\Delta E}{E_{100}}\approx 0{,}906$$

## Partie 3 — Comment identifier l’hélicoptère pour lui permettre d’accéder à l’hélistation en toute sécurité ?

### Q3.1

#### Solution

Entre deux traits du DR2, les oscillations serrées correspondent à 29 kHz, donc à `0` d’après le DT6. Les oscillations espacées correspondent à 9 kHz, donc à `1`. On lit de gauche à droite les vingt cases de la trame.

| Bloc du DR2 | Start | `b0` | `b1` | `b2` | `b3` | `b4` | `b5` | `b6` | `b7` | Stop |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Premier | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 |
| Second | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |

### Q3.2

#### Solution

On retire les bits de début et de fin. Les huit données de chaque bloc arrivent de `b0` à `b7`. Pour écrire l’octet avec le poids fort à gauche, on les place de `b7` à `b0`. Le DR3 se complète ainsi dans l’ordre des blocs lus.

| Octet 1 | Octet 2 |
|---|---|
| **`01001000`** | **`01000001`** |

### Q3.3

#### Solution

On convertit séparément les groupes de quatre bits et on lit les caractères correspondants dans le DT7.

| Octet binaire | Hexadécimal à inscrire sur le DR4 | Caractère ASCII |
|---|---|---|
| `0100 1000` | `48` | H |
| `0100 0001` | `41` | A |

Les lettres H et A précèdent les lettres G et E déjà inscrites sur le DR4. **L’immatriculation est F-HAGE.**

### Q3.4

#### Solution

**Oui, selon le critère d’immatriculation de l’exercice.** D’après le DT5, la série F-H de F-HAGE désigne les aéronefs civils certifiés. La dernière phrase du DT5 réserve l’accès à la Sécurité civile et à la Gendarmerie. L’application de cette condition supplémentaire exige de connaître l’exploitant, une information absente du dossier.

## Partie 4 — La batterie du système Hélilock est-elle suffisamment dimensionnée ?

### Q4.1

#### Solution

Dans le sens des flèches du DR5, les trois blocs à compléter sont **Alimenter / Stocker**, **Distribuer** et **Convertir**. Le dernier bloc, déjà indiqué, est **Transmettre**.

### Q4.2

#### Solution

| Fonction | Solution technique du DR5 |
|---|---|
| Alimenter / Stocker | Batterie de 24 V |
| Distribuer | Carte de commande |
| Convertir | Moteur électrique |
| Transmettre | Système vis–écrou à vis trapézoïdale qui déplace les mors |

### Q4.3

#### Solution

| Flux du DR5 | Nature |
|---|---|
| De la batterie à la carte de commande | Électrique |
| De la carte au moteur ($P_1$) | Électrique |
| Du moteur au système vis–écrou ($P_2$) | Mécanique de rotation |
| Du système vis–écrou aux mors ($P_3$) | Mécanique de translation |

### Q4.4

#### Solution

On isole la vitesse angulaire dans la relation du système vis–écrou.

$$\omega_2=\frac{2\pi v}{p}$$

Pour $v=0{,}010\ \mathrm{m\cdot s^{-1}}$ et $p=0{,}004\ \mathrm{m}$, on trouve

$$\boxed{\omega_2\approx 15{,}7\ \mathrm{rad\cdot s^{-1}}}$$

### Q4.5

#### Solution

La puissance mécanique en rotation est

$$P_2=C_2\omega_2$$

Avec $C_2=7{,}3\ \mathrm{N\cdot m}$ et la vitesse angulaire trouvée, on obtient

$$\boxed{P_2\approx 115\ \mathrm{W}}$$

### Q4.6

#### Solution

Le rendement du système vis–écrou est le rapport de sa puissance de sortie à sa puissance d’entrée.

$$\eta_3=\frac{P_3}{P_2}$$

Avec 40 W en sortie et environ 115 W en entrée,

$$\boxed{\eta_3\approx 0{,}35}$$

### Q4.7

#### Solution

La carte, le moteur et le système vis–écrou se succèdent. Le rendement global est leur produit.

$$\eta=\eta_1\eta_2\eta_3$$

Le produit de 0,95, 0,90 et 0,35 donne

$$\boxed{\eta\approx 0{,}30}$$

### Q4.8

#### Solution

L’énoncé ne précise pas où sont comptés les 60 Wh par cycle. Pour utiliser le rendement de 0,30 donné pour la suite, on suppose que ces 60 Wh représentent l’énergie utile en sortie du mécanisme. Pour vingt cycles,

$$E_{20\,\text{cycles}}=20E_{\text{cycle}}$$

$$\boxed{E_{20\,\text{cycles}}=1\,200\ \mathrm{Wh}}$$

L’énergie correspondante à fournir par les batteries tient compte du rendement global.

$$E_{\text{batteries}}=\frac{E_{20\,\text{cycles}}}{\eta}$$

$$\boxed{E_{\text{batteries}}=4\,000\ \mathrm{Wh}}$$

### Q4.9

#### Solution

Une batterie contient 960 Wh d’énergie nominale. On cherche le plus petit nombre entier de batteries dont l’énergie cumulée couvre le besoin.

$$n_{\min}=\left\lceil\frac{E_{\text{batteries}}}{E_{\text{une batterie}}}\right\rceil$$

Le quotient de 4 000 Wh par 960 Wh vaut environ 4,17. **Il faut au moins cinq batteries** sous l’hypothèse de la Q4.8.

Si les 60 Wh par cycle désignent déjà l’énergie électrique prélevée sur les batteries, les pertes sont incluses. Il faut alors fournir 1 200 Wh pour vingt cycles. Le quotient de 1 200 Wh par 960 Wh vaut 1,25, soit **deux batteries au minimum**.

**Les six batteries installées suffisent pour vingt cycles dans les deux cas.**

## Partie enseignement spécifique — Énergie et environnement

L’alimentation de secours étudiée doit faire fonctionner un ascenseur et le balisage en cas d’indisponibilité simultanée du réseau et des groupes électrogènes.

## Partie A — Comment choisir la source d’énergie renouvelable la plus adaptée au contexte hospitalier ?

### QA.1

#### Solution

Pondérations à reporter au DRS1, avec +1 pour un critère favorable et 0 pour un critère défavorable.

| Domaine | Solution éolienne | Solution photovoltaïque |
|---|---|---|
| Sécurité aérienne | C1.1 **0**, balisage rouge permanent | C2.1 **+1**, aucun obstacle aérien créé |
| Sécurité aérienne | C1.2 **+1**, turbulences sans incidence sur la stabilité | C2.2 **+1**, absence de parties mobiles et de perturbations associées |
| Sécurité aérienne | C1.3 **0**, effet stroboscopique | C2.3 **0**, reflets pouvant gêner les pilotes |
| Environnement hospitalier | C1.4 **+1**, faible bruit mécanique | C2.4 **+1**, fonctionnement silencieux |
| Environnement hospitalier | C1.5 **+1**, très faibles vibrations | C2.5 **+1**, absence de vibrations mécaniques |
| Environnement hospitalier | C1.6 **+1**, faible impact visuel | C2.6 **+1**, intégration discrète |
| Maintenance et fiabilité | C1.7 **0**, maintenance spécialisée | C2.7 **+1**, entretien réduit |
| Maintenance et fiabilité | C1.8 **+1**, fonctionnement sur une large gamme de vents | C2.8 **+1**, production prévisible à partir des données météorologiques |
| Maintenance et fiabilité | C1.9 **0**, usure et risque de panne des parties mobiles | C2.9 **+1**, durée de vie et dégradation prévisibles |

### QA.2

#### Solution

| Ligne du DRS2 | .1 | .2 | .3 | .4 | .5 | .6 | .7 | .8 | .9 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Éolienne (C1) | 0 | +1 | 0 | +1 | +1 | +1 | 0 | +1 | 0 | **5** |
| Solaire (C2) | +1 | +1 | 0 | +1 | +1 | +1 | +1 | +1 | +1 | **8** |

On coche **« Solution solaire »** dans le DRS2. L’absence d’obstacle aérien favorise le solaire en sécurité aérienne (2 points contre 1). L’entretien réduit et la durée de vie prévisible lui donnent aussi l’avantage en maintenance et fiabilité (3 contre 1). Les deux solutions obtiennent 3 points pour l’environnement hospitalier. Les reflets restent le critère défavorable relevé.

## Partie B — Quels sont les besoins énergétiques nécessaires au fonctionnement de l’ascenseur et du balisage de l’hélistation ?

### QB.1

#### Solution

Le synoptique du DTS1 montre que **MM2** dessert à la fois le niveau FATO, à 11,28 m, et le sous-sol, à −6,28 m. La course vaut la différence des cotes.

$$d_{\text{course max}}=z_{\text{FATO}}-z_{\text{sous-sol}}$$

$$\boxed{d_{\text{course max}}=17{,}56\ \mathrm{m}}$$

### QB.2

#### Solution

Pour élever la masse maximale $m$ sur la course $h$, il faut

$$E_{\text{méca montée}}=mgh$$

Avec 1 850 kg, 17,56 m et $g=9{,}81\ \mathrm{m\cdot s^{-2}}$, on trouve environ $3{,}19\times 10^5\ \mathrm{J}$. En divisant par 3 600 pour convertir les joules en wattheures,

$$\boxed{E_{\text{méca montée}}\approx 88{,}5\ \mathrm{Wh}}$$

### QB.3

#### Solution

La figure 2 du DTS2 indique un entraînement **Gearless**. La barre correspondante de la figure 3 atteint **$\eta_G=0{,}80$**, à reporter dans le DRS3.

$$E_{\text{élec montée}}=\frac{E_{\text{méca montée}}}{\eta_G}$$

En conservant la valeur de QB.2 avant arrondi et en appliquant le rendement de 0,80, on obtient environ 110,7 Wh, soit **110 Wh** à la précision retenue dans l’énoncé.

### QB.4

#### Solution

Le rendement du groupement est le produit du rendement du variateur et de celui du moteur.

$$\eta_{\text{var}}=\frac{\eta_G}{\eta_{\text{moteur}}}$$

Avec les rendements 0,80 et 0,85,

$$\boxed{\eta_{\text{var}}\approx 0{,}94}$$

On inscrit **0,94** et **« énergie électrique à fréquence variable »** sur le DRS3. Cette énergie modulée est fournie par le variateur au moteur.

### QB.5

#### Solution

À 100 %, la figure 4 du DTS2 donne 26,5 A en montée et 17,9 A en descente. La proportionnalité donnée conduit à

$$E_{\text{élec descente}}=E_{\text{élec montée}}\frac{I_{\text{descente}}}{I_{\text{montée}}}$$

En partant des 110 Wh du DRS3,

$$\boxed{E_{\text{élec descente}}\approx 74{,}3\ \mathrm{Wh}}$$

### QB.6

#### Solution

Chaque cycle comporte une montée et une descente.

$$E_{\text{élec 10 cycles}}=10\left(E_{\text{élec montée}}+E_{\text{élec descente}}\right)$$

Avec 110 Wh à la montée et environ 74,3 Wh à la descente,

$$\boxed{E_{\text{élec 10 cycles}}\approx 1\,843\ \mathrm{Wh}}$$

## Partie C — Comment assurer l’autonomie énergétique de l’ascenseur et du balisage de l’hélistation en cas de défaillance majeure ?

### QC.1

#### Solution

Dans la ligne IGP du DTS3, le minimum des moyennes journalières mensuelles est atteint en **décembre**.

$$\boxed{E_i=1{,}21\ \mathrm{kWh\cdot m^{-2}\cdot j^{-1}}}$$

### QC.2

#### Solution

Le DTS4 donne $PR=0{,}75$ pour des modules bien ventilés raccordés à un régulateur MPPT. Le besoin journalier vaut 3,0 kWh et l’éclairement de référence 1 kW par mètre carré.

$$P_{c,\min}=\frac{E_{\text{besoin}}P_i}{E_iPR}$$

Le calcul avec l’irradiation de décembre donne

$$\boxed{P_{c,\min}\approx 3{,}31\ \mathrm{kWc}}$$

### QC.3

#### Solution

Pour deux jours d’autonomie, le tableau 3 du DTS5 donne une **profondeur maximale de décharge de 50 %**. Le record de froid indiqué à Sens est de −10 °C. Le tableau 5 donne à cette température **$K_T=0{,}85$**.

### QC.4

#### Solution

Le parc de 48 V doit couvrir deux jours à 3 000 Wh par jour. Avec $PD=0{,}50$ et $K_T=0{,}85$, la capacité minimale est

$$C_{48,\min}=\frac{N_jE_{\text{besoin}}}{PD K_T U_{\text{bat}}}$$

$$\boxed{C_{48,\min}\approx 294{,}12\ \mathrm{Ah}}$$

Pour un choix à l’ampère-heure entier, il faut **au moins 295 Ah sous 48 V**.

### QC.5

#### Solution

Le photovoltaïque est dimensionné pour un besoin de 3 kWh par jour avec l’irradiation journalière moyenne de décembre. Il peut alimenter les équipements et, selon la production, recharger le parc. En cas de panne du réseau et des groupes électrogènes, **le parc initialement chargé alimente seul le balisage et l’ascenseur pendant 48 heures sans apport solaire**, pour le besoin fixé.

## Bilan

La trajectoire C limite l’exposition des riverains et le pilotage des feux économise environ 1 402,5 kWh par an. L’immatriculation décodée est F-HAGE. Sous les hypothèses de l’étude, cinq batteries suffisent à vingt cycles d’Hélilock. Pour le secours de l’ascenseur et du balisage, la solution retenue associe environ 3,31 kWc de photovoltaïque à un parc de 48 V d’une capacité minimale d’environ 294,12 Ah.

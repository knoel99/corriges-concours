# Bac technologique STI2D — Énergies et Environnement 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c0e55f3b805d0b1e113a70ad722cabe412656c7e#diff-a77ba570ccb041921ed7988e6aadc9ee549dab2bfedf7c67812ef6b9bcc4a233) |

## Présentation du sujet

L’épreuve du 20 juin 2024 étudie Téléo, le téléphérique urbain qui relie l’Université Paul Sabatier (UPS) à l’Oncopole (ONC) en passant par le CHU de Rangueil. Le système tricâble comporte deux câbles porteurs et un câble tracteur.

L’épreuve dure quatre heures et comporte 50 questions. La partie commune (12 points, 2 h 30 indicatives) examine la mobilité, l’entraînement du câble, l’accessibilité, la vidéoprotection et le confort thermique. La partie spécifique Énergies et Environnement (8 points, 1 h 30 indicative) traite des entraînements de secours, des réserves d’énergie de la cabine et du balisage nocturne. Les deux parties se traitent sur des copies séparées.

## Partie commune — Téléo, le téléphérique urbain de Toulouse

L’étude s’appuie sur les documents techniques DT1 à DT11 et les documents réponses DR1 à DR6.

## Partie 1 — Le téléphérique de Toulouse Téléo est-il une solution de mobilité urbaine durable et environnementale ?

### Q1.1

#### Solution

En 2019, **la voiture** reste majoritaire en France métropolitaine avec 63 % des déplacements. Selon le DT2, sa part passe de 65 % à 63 % entre 2008 et 2019, soit **−2 points de pourcentage**. Celle des transports en commun passe de 8 % à 9 %, soit **+1 point**.

### Q1.2

#### Solution

Le DT1, dans l’exigence 11 « Permettre un débit », fixe **1 500 personnes par heure et par sens**, avec la possibilité de passer à **2 000 personnes par heure et par sens** en ajoutant des cabines. Il indique une vitesse maximale possible de **7,5 m/s** sur un parcours de **3 km** entre UPS et l’Oncopole.

Le mouvement continu permet le passage régulier des cabines et donc l’augmentation du débit par ajout de cabines. Parmi les solutions du DT3, le **tricâble 3S** réunit une capacité maximale de 4 500 voyageurs par heure et par sens, une vitesse admissible de 7,5 m/s et la longueur de 3 000 m. Il satisfait ainsi les critères simultanément.

### Q1.3

#### Solution

La durée de trajet est la somme du temps de parcours à la vitesse imposée et du temps d’arrêt au CHU.

$$t_{\mathrm{trajet}}=\frac{d}{v}+t_{\text{arrêt}}$$

$$t_{\mathrm{trajet}}=\left(\frac{3\,000}{7{,}5}+20\right)\,\mathrm{s}$$

$$\boxed{t_{\mathrm{trajet}}=7\ \mathrm{min}}$$

Pour chaque situation, le gain est $t_{\mathrm{voiture}}-t_{\mathrm{trajet}}$. Il est de **7 min en temps normal** ($14-7$) et de **21 min en heure de pointe** ($28-7$).

### Q1.4

#### Solution

Le DT4 donne 300 g de CO₂ par kilomètre et par passager en voiture et 10 g pour le téléphérique, sur la même base.

$$R=\frac{e_{\mathrm{voiture}}}{e_{\text{téléphérique}}}$$

$$R=\frac{300}{10}$$

$$\boxed{R=30}$$

Ce facteur **30** correspond à celui annoncé par Tisséo dans le DT5 pour le téléphérique par rapport à la voiture.

### Q1.5

#### Solution

**Téléo relie directement trois pôles urbains**, dont le CHU de Rangueil, par un trajet de 3 km au lieu des 7,4 km par la route entre les terminus. Le temps calculé de 7 min procure un gain qui atteint 21 min en heure de pointe. Le débit prévu de 1 500 personnes par heure et par sens peut être augmenté.

**Sur le plan environnemental**, la traction est électrique et les émissions de CO₂ par passager-kilomètre données par le DT4 sont trente fois plus faibles que pour la voiture. Téléo offre ainsi une solution de report des déplacements routiers sur ce trajet.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

### Q2.1

#### Solution

Le DT6 indique **deux moteurs**, M1 et M2. Le câble tracteur touche **trois poulies** dans l’entraînement principal. **Deux peuvent être motrices**, chacune associée à un moteur. La troisième est une poulie de déviation mobile.

### Q2.2

#### Solution

Les flux à inscrire sur le DR1 suivent l’ordre du transfert de l’énergie.

| Flux | Système 1 | Système 2 |
| --- | --- | --- |
| Entrée du variateur | Énergie électrique | Énergie électrique |
| Sortie du variateur, entrée du moteur | Énergie électrique modulée | Énergie électrique modulée |
| Sortie du moteur asynchrone, entrée du réducteur | Énergie mécanique de rotation | — |
| Sortie du système vers la poulie motrice | Énergie mécanique de rotation adaptée, fournie par le réducteur | Énergie mécanique de rotation adaptée, fournie directement par le moteur brushless |

### Q2.3

#### Solution

Pour les composants en cascade, les rendements se multiplient. Avec les rendements du DR1, on obtient

$$r_1=\eta_{\mathrm{variateur}}\eta_{\mathrm{asynchrone}}\eta_{\text{réducteur}}$$

$$r_1=0{,}97\times 0{,}96\times 0{,}92$$

$$\boxed{r_1\approx 85{,}7\,\%}$$

Pour l’entraînement direct,

$$r_2=\eta_{\mathrm{variateur}}\eta_{\mathrm{brushless}}$$

$$r_2=0{,}97\times 0{,}95$$

$$\boxed{r_2\approx 92{,}2\,\%}$$

**Le système 2, à entraînement direct, consomme moins d’énergie électrique à travail mécanique utile égal**, puisque son rendement global est supérieur.

### Q2.4

#### Solution

Pour V2, sur le DT7, le palier est à **6,8 m/s** et l’arrivée à l’Oncopole se lit à **500 s**. En voiture, le temps normal est de 14 min, soit 840 s. Les trois premières lignes du DR3 sont donc les suivantes.

| Critère du DR3 | Vitesse 1 | Vitesse 2 |
| --- | --- | --- |
| Vitesse maximale | 6 m/s | **6,8 m/s** |
| Durée du trajet | 560 s | **500 s** |
| Comparaison au temps normal en voiture | Inférieure | **Inférieure** |

En V2, le gain sur les 840 s du trajet en voiture est de **340 s**, soit **5 min 40 s**.

### Q2.5

#### Solution

Sans glissement entre le câble et la poulie motrice, la vitesse linéaire est la vitesse tangentielle au rayon $D/2$.

$$\omega=\frac{2v}{D}$$

$$\boxed{\omega_2\approx 2{,}99\ \mathrm{rad/s}}$$

Le calcul utilise $v_2=6{,}8\ \mathrm{m/s}$ et $D=4{,}55\ \mathrm{m}$.

### Q2.6

#### Solution

Pour l’entraînement direct, la puissance mécanique fournie à la poulie vaut

$$P_2=C\omega_2$$

$$P_2=307\ \mathrm{kN}\cdot\mathrm{m}\times\frac{2\times 6{,}8}{4{,}55}\ \mathrm{rad/s}$$

$$\boxed{P_2\approx 917{,}6\ \mathrm{kW}}$$

### Q2.7

#### Solution

Le rendement global variateur-moteur de 95 % est donné pour cette étude. La puissance électrique absorbée à l’entrée de cet ensemble vaut

$$P_{\mathrm{a2}}=\frac{P_2}{\eta}$$

$$\boxed{P_{\mathrm{a2}}\approx 965{,}9\ \mathrm{kW}}$$

On divise les 917,6 kW du DR3 par 0,95.

### Q2.8

#### Solution

Le fonctionnement à V2 dure 2 h par jour.

$$E_2=P_{\mathrm{a2}}\Delta t_2$$

$$\boxed{E_2\approx 1\,931{,}8\ \mathrm{kWh}}$$

On multiplie une puissance d’environ 965,9 kW par 2 h.

### Q2.9

#### Solution

L’économie journalière est le prix unitaire $p$ multiplié par l’énergie économisée.

$$S=p\left(E_{\max}-E_{\text{deux vitesses}}\right)$$

$$S=(19\,200-15\,569)\times 0{,}075\ \text{euros}$$

$$\boxed{S\approx 272{,}33\ \text{euros par jour}}$$

### Q2.10

#### Solution

**L’entraînement direct améliore le rendement** de la chaîne et **l’adaptation de la vitesse à l’affluence économise 3 631 kWh par jour** d’après les valeurs de l’énoncé, soit environ 19 % de l’énergie consommée à vitesse maximale. Dans le modèle, à couple constant, la baisse de vitesse réduit la puissance demandée.

Les trajets durent **9 min 20 s en régime normal** et **8 min 20 s en pointe**. Ces durées restent inférieures à celles exigées par le DT1, respectivement 12 min en faible affluence et 10 min en pointe. Elles sont aussi inférieures aux 14 min du trajet automobile en temps normal.

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

### Q3.1

#### Solution

Le plan du DT8 permet de compléter les lignes du DR4.

| Exigence | Conforme | Justification |
| --- | --- | --- |
| Situation | Oui | Les places adaptées sont proches de l’accès piéton à la gare. |
| Nombre | Oui | Le plan montre deux rangées de cinq places adaptées. Le minimum de 2 % pour 500 places correspond à 10 places. La zone d’arrêt minute comporte aussi une place adaptée sur 27. |
| Caractéristiques dimensionnelles, dévers | Oui | Le dévers maximal de 1,75 % est inférieur au plafond de 2 %. |
| Caractéristiques dimensionnelles, largeur | Oui | Les places adaptées ont une largeur de 3,30 m, égale au minimum. |
| Caractéristiques dimensionnelles, longueur | Oui | Les places adaptées font 5 m de long dans le parking et 6,25 m à l’arrêt minute, pour un minimum de 5 m. |
| Atteinte et usage | Oui | Les bornes basses sont munies d’un interphone vidéo, qui permet de visualiser le conducteur. |

Le marquage au sol et la signalisation verticale sont également indiqués sur le plan.

### Q3.2

#### Solution

Entre 1N et 6N, les altitudes du DT9 sont 144,414 m et 145,649 m.

$$H=(145{,}649-144{,}414)\ \mathrm{m}$$

$$H=1{,}235\ \mathrm{m}$$

La distance horizontale est la somme des cinq intervalles cotés, convertis en mètres.

$$L=(7{,}310+4{,}700+7{,}680+4{,}700+7{,}680)\ \mathrm{m}$$

$$L=32{,}070\ \mathrm{m}$$

$$p=100\frac{H}{L}$$

$$\boxed{p\approx 3{,}85\,\%}$$

### Q3.3

#### Solution

**Le parking de l’Oncopole et sa rampe d’accès nord satisfont les critères examinés.** Les exigences du DR4 sont remplies et la pente de 3,85 % entre 1N et 6N est inférieure à la limite de 6 %.

## Partie 4 — Comment identifier une personne à distance ?

### Q4.1

#### Solution

Le masque /16 fixe les deux premiers octets au préfixe du réseau, 172.20. Les adresses choisies pour le CHU sont distinctes de celles déjà attribuées sur le DR2. Une proposition est la suivante.

| Caméra | Adresse IPv4 et masque |
| --- | --- |
| V_CHU01 | **172.20.0.31/16** |
| V_CHU02 | **172.20.0.32/16** |
| V_CHU03 | **172.20.0.33/16** |
| V_CHU04 | **172.20.0.34/16** |

### Q4.2

#### Solution

Une adresse IPv4 contient 32 bits. Le masque /16 laisse 16 bits pour les hôtes. Les adresses de réseau et de diffusion sont réservées.

$$N_{\text{hôtes}}=2^{16}-2$$

$$\boxed{N_{\text{hôtes}}=65\,534}$$

**Le masque /16 convient aux 280 caméras**, avec une capacité restante pour les équipements du réseau.

### Q4.3

#### Solution

L’axe de la caméra partage le champ horizontal en deux. À 6 m de la caméra, l’angle entre l’axe et un bord est de 35°. La tangente dans le demi-champ donne

$$L=2d\tan\left(\frac{\theta}{2}\right)$$

$$L=2\times 6\times\tan(35^\circ)\ \mathrm{m}$$

$$\boxed{L\approx 8{,}4\ \mathrm{m}}$$

### Q4.4

#### Solution

Pour cette question, l’énoncé donne une largeur de 8,5 m, soit 850 cm. La largeur représentée par un pixel est la largeur filmée divisée par le nombre $N$ de pixels horizontaux.

$$\ell_{\mathrm{pixel}}=\frac{L}{N}$$

$$\ell_{\mathrm{pixel}}=\frac{850}{2\,688}\ \mathrm{cm}$$

$$\boxed{\ell_{\mathrm{pixel}}\approx 0{,}32\ \mathrm{cm/pixel}}$$

### Q4.5

#### Solution

L’exigence 20 du DT1 est **« Identifier dans de bonnes conditions »**. Le DT10 fixe pour ce besoin **40 pixels horizontaux au minimum sur la largeur d’un visage**.

### Q4.6

#### Solution

Avec la largeur d’un pixel imposée par l’énoncé, le visage occupe

$$N_{\mathrm{visage}}=\frac{\ell_{\mathrm{visage}}}{\ell_{\mathrm{pixel}}}$$

$$N_{\mathrm{visage}}=\frac{16}{0{,}32}$$

**L’exigence d’identification dans de bonnes conditions est satisfaite**, avec 50 pixels horizontaux pour un minimum de 40.

## Partie 5 — Comment assurer le confort thermique des passagers d’une cabine ?

### Q5.1

#### Solution

D’après l’exigence 22 du DT1, par temps chaud, la température intérieure peut excéder la température extérieure de **2 °C au maximum en fonctionnement normal** et de **5 °C au maximum en arrêt prolongé**.

### Q5.2

#### Solution

Les directions à reporter sur le DR5, en présence de passagers, sont les suivantes. Le côté avant est à gauche sur la vue.

| Zone du DR5 | Fonctionnement normal | Arrêt prolongé |
| --- | --- | --- |
| Grilles avant, haute et basse | Extérieur → cabine | Extérieur → cabine |
| Grilles arrière, haute et basse | Cabine → extérieur | Extérieur → cabine |
| Deux ventilateurs bas VB | Extérieur → cabine, aux deux VB | Extérieur → cabine, aux deux VB |
| Ventilateur de toiture VEX | VEX à l’arrêt, sans flèche d’extraction | Cabine → extérieur, flèche vers le haut |

En fonctionnement normal, le déplacement chasse l’air vers l’arrière. À l’arrêt prolongé, VEX extrait l’air par le toit.

### Q5.3

#### Solution

Les VB suivent la présence de passagers en mode normal et en arrêt prolongé. Ils tournent en permanence en extraction et sont arrêtés en mode parking.

| Mode | B1 | B0 | DP | VB | VEX |
| --- | --- | --- | --- | --- | --- |
| Normal | 0 | 0 | 0 | **0** | 0 |
| Normal | 0 | 0 | 1 | **1** | 0 |
| Arrêt prolongé | 0 | 1 | 0 | **0** | 0 |
| Arrêt prolongé | 0 | 1 | 1 | **1** | 1 |
| Extraction | 1 | 0 | 0 | **1** | 1 |
| Extraction | 1 | 0 | 1 | **1** | 1 |
| Parking | 1 | 1 | 0 | **0** | 0 |
| Parking | 1 | 1 | 1 | **0** | 0 |

### Q5.4

#### Solution

Les cases du DR6 se complètent selon les branches suivantes. La case « arrêter VEX » est commune aux deux branches du fonctionnement normal.

| Branche du DR6 | Action sur VB | Action sur VEX |
| --- | --- | --- |
| Normal, présence détectée | Activer VB | Arrêter VEX |
| Normal, absence de passagers | Arrêter VB | Arrêter VEX |
| Arrêt prolongé, présence détectée | Activer VB | Activer VEX |
| Arrêt prolongé, absence de passagers | Arrêter VB | Arrêter VEX |
| Extraction | Activer VB | Activer VEX |
| Parking | Arrêter VB | Arrêter VEX |

### Q5.5

#### Solution

À $T_{\mathrm{ext}}=37{,}5\,^\circ\mathrm{C}$, on calcule l’écart $\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$ pour chaque essai du DT11.

| Spoilers installés | Écart en normal (limite 2 °C) | Écart en arrêt prolongé (limite 5 °C) |
| --- | --- | --- |
| Aucun | 1,0 °C | 6,5 °C |
| Arrière seul | 0,5 °C | 5,2 °C |
| Avant seul | 1,0 °C | 5,2 °C |
| Avant et arrière | **0,2 °C** | **4,5 °C** |

Les quatre configurations satisfont la limite en fonctionnement normal. **Seul le test avec les deux spoilers satisfait aussi la limite en arrêt prolongé**, avec 42,0 °C dans la cabine pour un maximum de 42,5 °C.

## Partie spécifique — Énergies et Environnement

L’étude s’appuie sur les documents techniques DTS1 à DTS9 et les documents réponses DRS1 à DRS3.

## Partie A — Comment ramener en gare les usagers lors d’une défaillance sur le système motorisé principal d’entraînement du câble tracteur ou d’un défaut d’alimentation en énergie électrique ?

### QA.1

#### Solution

D’après le DTS1, les entraînements possibles sont les suivants.

| Mode | Moteurs entraînant le câble tracteur |
| --- | --- |
| L0, mode principal | **M1 seul, M2 seul ou M1 et M2 ensemble** à puissance réduite, en entraînement direct. |
| L1, secours | **M11 et M12**, motoréducteurs associés à la poulie motrice n° 1. |
| L2, secours | **M21 et M22**, motoréducteurs associés à la poulie motrice n° 2. |

### QA.2

#### Solution

Les quatre sources identifiées sur le DTS2 sont **l’arrivée Enedis 1**, principale, **l’arrivée Enedis 2**, de secours, **le groupe électrogène GE1** et **le groupe électrogène GE2**. Les arrivées Enedis peuvent alimenter les entraînements via leurs transformateurs. GE1 est dédié au secours L1 et GE2 au secours L2.

### QA.3

#### Solution

Dans le DTS2, on ferme le disjoncteur de l’arrivée retenue ainsi que les disjoncteurs des modules variateurs des moteurs utilisés. Le verrouillage mécanique empêche la fermeture simultanée des deux disjoncteurs d’arrivée.

| Configuration représentée sur le DRS1 | DIS1_1 | DIS2_1 | DIS1 à DIS4 | DIS5 à DIS8 |
| --- | --- | --- | --- | --- |
| L0, M1 et M2 sur Enedis 1 | **Fermé** | **Ouvert** | Fermés | Fermés |
| L0, M1 seul sur Enedis 1 | **Fermé** | **Ouvert** | Fermés | Ouverts |
| L0, M2 seul sur Enedis 2 | **Ouvert** | **Fermé** | **Ouverts** | **Fermés** |

### QA.4

#### Solution

La redondance répond au besoin de service attendu **« Assurer une continuité de service » (exigence 1.3 du DTS3)**. Les exigences 18 et 19 précisent la redondance de l’alimentation électrique et celle de la chaîne d’entraînement du câble tracteur.

### QA.5

#### Solution

**La double redondance permet de ramener les passagers en gare.** Si un moteur principal est indisponible, l’autre peut assurer l’entraînement. Les motoréducteurs des modes L1 ou L2 offrent un autre entraînement à 1,5 m/s. Une autre arrivée Enedis peut relayer l’arrivée principale et, si les deux arrivées extérieures sont indisponibles, GE1 ou GE2 peut alimenter son mode de secours.

## Partie B — Comment déterminer la valeur de la super-capacité de stockage de l’énergie électrique à embarquer dans la cabine ?

### QB.1

#### Solution

Les types de tension et les valeurs à porter sur le DRS2 sont les suivants.

| Bloc du DRS2 | Entrée | Sortie |
| --- | --- | --- |
| Redresseur en gare | **400 V AC** monophasé | **69 V DC** sur les rails, aux frotteurs et aux bornes de la super-capacité en charge |
| Régulateur de charge de la batterie | **69 V DC maximum** côté super-capacité | **27,2 V DC** sur le bus de charge de la batterie |
| Régulateur des équipements électroniques | **27,2 V DC** en mode normal, depuis ce bus | **24 V DC** régulés pour les équipements électroniques |

En mode normal, le bus à 27,2 V alimente aussi l’éclairage et la ventilation.

### QB.2

#### Solution

À 5 m/s, le DTS4 indique **400 s entre l’Oncopole et le CHU** et **186 s entre le CHU et UPS**. La durée la plus longue entre deux gares successives est donc **400 s**, soit 6 min 40 s, sur le tronçon Oncopole–CHU.

### QB.3

#### Solution

En mode normal, le DTS5 donne deux familles de récepteurs. La ventilation et l’éclairage sont alimentés sous 27,2 V. Le CRSE, le RMS, le client Wifi et l’automate sont alimentés sous 24 V. La puissance consommée est la somme des produits $UI$.

$$P_{\mathrm{rec}}=\bigl[27{,}2(8{,}75+1{,}9)+24(3{,}8+1{,}9)\bigr]\ \mathrm{W}$$

$$P_{\mathrm{rec}}=426{,}48\ \mathrm{W}$$

$$E_1=P_{\mathrm{rec}}\Delta t$$

$$E_1=426{,}48\times 400\ \mathrm{J}$$

$$\boxed{E_1\approx 170{,}6\ \mathrm{kJ}}$$

### QB.4

#### Solution

La super-capacité doit alimenter les récepteurs et recharger la batterie pendant le même trajet.

$$E_{\mathrm{totale}}=E_1+E_2$$

$$E_{\mathrm{totale}}=(170{,}592+6{,}74)\ \mathrm{kJ}$$

$$\boxed{E_{\mathrm{totale}}\approx 177{,}3\ \mathrm{kJ}}$$

### QB.5

#### Solution

Le DTS6 indique **130 F par super-condensateur**, pour une tension maximale de 69 V. Les deux modules sont **en parallèle** sur l’architecture de stockage de la cabine. Leurs capacités s’additionnent.

$$C_{\text{installée}}=C_1+C_2$$

$$\boxed{C_{\text{installée}}=260\ \mathrm{F}}$$

### QB.6

#### Solution

En appliquant la garantie de 80 % aux deux modules, on obtient

$$C_{\mathrm{min}}=0{,}80\,C_{\text{installée}}$$

$$C_{\mathrm{min}}=0{,}80\times 260\ \mathrm{F}$$

$$\boxed{C_{\mathrm{min}}=208\ \mathrm{F}}$$

**Le choix est conforme.** La capacité minimale garantie sur dix ans est supérieure de 2 F aux 206 F requis.

## Partie C — Comment justifier le choix des batteries embarquées dans la cabine ?

### QC.1

#### Solution

Les courants moyens du mode Secours s’additionnent, puisqu’ils correspondent tous à une alimentation sous 24 V.

$$I_{\mathrm{secours}}=(25{,}8+1{,}2+3{,}8+1{,}9)\ \mathrm{A}$$

$$I_{\mathrm{secours}}=32{,}7\ \mathrm{A}$$

La durée de 1 h 45 min vaut 1,75 h.

$$Q_1=I_{\mathrm{secours}}\Delta t$$

$$Q_1=57{,}225\ \mathrm{Ah}$$

**À l’unité supérieure, il faut 58 Ah.**

### QC.2

#### Solution

La capacité nécessaire couvre le secours et la consommation lors de l’interruption de l’exploitation.

$$Q_{\mathrm{besoin}}=Q_1+Q_2$$

$$Q_{\mathrm{besoin}}=(58+9)\ \mathrm{Ah}$$

$$\boxed{Q_{\mathrm{besoin}}=67\ \mathrm{Ah}}$$

Le calcul utilise les 58 Ah arrondis à la question C.1 et les 9 Ah donnés dans l’énoncé.

### QC.3

#### Solution

Le DTS6 donne **12 V DC et 125 Ah** pour chaque batterie LiFePO₄. Le montage **en série** additionne les deux tensions et fournit la tension nominale de 24 V nécessaire à la cabine en mode Secours.

$$U_{\mathrm{parc}}=U_1+U_2$$

$$\boxed{U_{\mathrm{parc}}=24\ \mathrm{V}}$$

### QC.4

#### Solution

Les deux batteries identiques en série sont traversées par le même courant. Le parc fournit donc la même quantité de charge que chacune des batteries sur une décharge.

$$\boxed{Q_{\mathrm{parc}}=125\ \mathrm{Ah}}$$

### QC.5

#### Solution

La majoration de 50 % conduit à une capacité minimale de

$$Q_{\text{majorée}}=1{,}50\,Q_{\mathrm{besoin}}$$

$$\boxed{Q_{\text{majorée}}=100{,}5\ \mathrm{Ah}}$$

**Le parc installé convient.** Ses 125 Ah dépassent de 24,5 Ah le besoin de 100,5 Ah après majoration.

## Partie D — Comment fournir l’alimentation en énergie électrique de l’éclairage de sécurité installé sur les cavaliers servant de balisage de câbles ?

### QD.1

#### Solution

Les huit champs du bloc PV du DRS3 se remplissent avec les données du DTS8.

| Paramètre | Valeur |
| --- | --- |
| Puissance maximale | **50 W** |
| Nombre de cellules par module | **36** |
| Tension à vide $V_{\mathrm{oc}}$ | **21,8 V** |
| Courant de court-circuit $I_{\mathrm{sc}}$ | **3,20 A** |
| Tension au point de puissance maximale $V_{\mathrm{mp}}$ | **17,5 V** |
| Courant au point de puissance maximale $I_{\mathrm{mp}}$ | **2,90 A** |
| Coefficient de température de $V_{\mathrm{oc}}$ | **−0,36 %/°C** |
| Coefficient de température de $I_{\mathrm{sc}}$ | **+0,05 %/°C** |

### QD.2

#### Solution

Le bloc batterie du DRS3 est de type **plomb-acide**. Le DTS7 donne une **tension nominale de 12 V** et une **capacité nominale de 32 Ah**. On saisit **100 %** pour l’état de charge initial, conformément à l’énoncé. Le temps de réponse affiché sur le DRS3 vaut 30 s.

### QD.3

#### Solution

La lampe allumée est modélisée au point nominal, sous 12 V avec un courant de 250 mA, soit 0,250 A.

$$R=\frac{U}{I}$$

$$R=\frac{12}{0{,}250}\ \Omega$$

$$\boxed{R=48\ \Omega}$$

On renseigne **48 Ω** dans le champ « Resistance » du bloc de type R.

### QD.4

#### Solution

Sur la courbe du DTS9, le SOC est de **100 % à 16 h au début de la simulation** et de **100 % à 16 h le lendemain**, en fin de simulation. **Le kit solaire rétablit la charge consommée pendant la nuit**, pour la journée de janvier simulée. Le bilan quotidien demandé est donc satisfait.

### QD.5

#### Solution

Le courant de la lampe repère son intervalle d’allumage, d’environ 16 h 45 à 7 h 20 le lendemain. Sur ce même intervalle, le SOC passe de **100 % à environ 89 %**.

$$\Delta\mathrm{SOC}=\mathrm{SOC}_{\text{début}}-\mathrm{SOC}_{\mathrm{fin}}$$

Le SOC diminue d’environ **11 points**, soit 11 % de la capacité totale. En prenant six nuits comparables et une batterie initialement pleine, même sans recharge, la décharge cumulée est estimée à $6\times 11$, soit **66 % de la capacité**. Il reste environ 34 %. **L’autonomie minimale de six jours est satisfaite dans ces conditions.**

## Bilan

Le tricâble 3S permet de tenir le débit et la longueur de parcours demandés. L’entraînement direct et la modulation de la vitesse réduisent la dépense d’énergie tout en respectant les durées de trajet. Les critères examinés pour le parking, la vidéoprotection et le confort thermique sont satisfaits.

La redondance des entraînements et des sources permet le retour des usagers en gare lors d’une défaillance prévue. La super-capacité de 260 F, le parc de batteries de 125 Ah et le kit solaire de balisage satisfont les dimensionnements et les vérifications du sujet.

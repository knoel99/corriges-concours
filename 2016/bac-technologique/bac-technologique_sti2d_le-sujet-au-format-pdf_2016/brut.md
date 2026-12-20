# Bac technologique STI2D — Le sujet au format pdf 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c5a69723cbdad70091adbd3621b1b66a6cc49cba#diff-dc045399c34852a06cf46611d4c7bf8dc8c791697592487f365fc9995e7b6edc) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (16ET2DMLR3, 4 h, coefficient 8, calculatrice autorisée) porte sur la **centrale biomasse de Metz**. Une même chaudière y fournit la vapeur nécessaire à la production d’électricité et au chauffage urbain.

La partie 1 (3 h, Q1.1 à Q1.22) étudie le bilan environnemental et énergétique, l’alimentation en bois et la surveillance incendie. La partie 2 (1 h, Q2.1 à Q2.8), indépendante, porte sur les vibrations du groupe turbo-alternateur (GTA) et le dimensionnement de ses appuis. Les réponses à inscrire sur DR1, DR2 et DR3 figurent aux questions correspondantes.

## Partie 1 — L’impact environnemental

### Q1.1

#### Solution

L’**exploitation raisonnée** entretient et renouvelle les peuplements forestiers. Elle contribue à la protection des sols contre l’érosion et le vent, à l’épuration des eaux chargées en nitrates et à la préservation de la biodiversité. Les arbres qui repoussent captent du dioxyde de carbone. Le recours au bois limite la consommation d’hydrocarbures fossiles.

Le DT1 présente le bois propre comme exempt de chlore et de soufre. Dans une chaufferie moderne à combustion bien maîtrisée, les rejets de monoxyde de carbone, d’oxydes d’azote, de composés organiques volatils et de poussières sont limités.

### Q1.2

#### Solution

L’abattage, le débardage, le broyage en plaquettes, le chargement, le transport par camion et la manutention sur le site consomment de l’énergie. Les carburants des engins émettent du $\mathrm{CO_2}$ qui s’ajoute à celui restitué par la combustion du bois. Ces opérations contribuent à l’excédent de 5 % indiqué dans le sujet.

**Un approvisionnement local réduit les distances parcourues et donc les émissions liées au transport.**

### Q1.3

#### Solution

Pour un véhicule, la masse annuelle émise est le produit du kilométrage annuel par l’émission kilométrique du DT1.

$$
\begin{aligned}
m_{\mathrm{auto}} &= d\,e \\
&= 15\,000 \times 127\ \mathrm{g} \\
&= 1{,}905\ \mathrm{t}
\end{aligned}
$$

$$
\begin{aligned}
N &= \frac{m_{\text{évitée}}}{m_{\mathrm{auto}}} \\
&= \frac{57\,000}{1{,}905} \\
&\approx 29\,921
\end{aligned}
$$

La réduction annoncée équivaut aux émissions annuelles d’environ **30 000 véhicules** parcourant chacun 15 000 km.

### Q1.4

#### Solution

Le DT1 désigne les **particules fines** et les **oxydes d’azote**. La concentration de la production sur un site permet d’équiper la chaufferie d’une installation performante de traitement des fumées. Son coût rend difficile la généralisation d’un traitement équivalent à chaque foyer individuel.

## Partie 1 (suite) — La performance énergétique

### Q1.5

#### Solution

Les cinq cases du **DR1** se complètent ainsi.

| Emplacement | Inscription |
|---|---|
| Entrée de la chaudière | **Biomasse, mélange de bois et de plaquettes** |
| Bloc entre la vapeur haute pression et l’alternateur | **Turbine à vapeur** |
| Bloc entre la vapeur basse pression et le chauffage urbain | **Échangeur de chaleur** |
| Sous la chaudière | **Pertes thermiques** par les fumées et les parois |
| Sous l’alternateur | **Pertes thermiques** par effet Joule et **mécaniques** par frottement |

La turbine entraîne l’alternateur. L’échangeur transfère au circuit de chauffage la chaleur encore disponible dans la vapeur détendue.

### Q1.6

#### Solution

Le débit de bois est de $21\,720\ \mathrm{kg/h}$. Le produit du pouvoir calorifique inférieur par ce débit donne la puissance enfournée.

$$
\begin{aligned}
P_{\mathrm{abs}} &= \mathrm{PCI}\times \dot m \\
&= 2{,}36\times 21\,720\ \mathrm{kW} \\
&= 51\,259{,}2\ \mathrm{kW}
\end{aligned}
$$

$$
\boxed{P_{\mathrm{abs}}\approx 51{,}3\ \mathrm{MW}}
$$

### Q1.7

#### Solution

Les deux pertes thermiques du GTA totalisent $553+74{,}2$ kW, soit 627,2 kW. Le DT2 indique 1 085 kW pour les auxiliaires et 51 300 kW à l’entrée de la chaudière. La formule imposée donne

$$
\begin{aligned}
\eta_{\mathrm{cog}} &= \eta_{\text{chaudière}}-\frac{P_{\mathrm{pertes\,GTA}}+P_{\mathrm{aux}}}{P_{\mathrm{abs}}} \\
&= 0{,}8778-\frac{627{,}2+1\,085}{51\,300} \\
&\approx 0{,}8444
\end{aligned}
$$

Le rendement demandé vaut **84,44 %**. Le DR1 affiche **85 %** avec ses puissances de sortie, car $(9\,500+34\,105)/51\,300$ vaut exactement $0{,}85$. Les deux jeux de données donnent des résultats légèrement différents.

### Q1.8

#### Solution

Pour chaque filière, la puissance de départ vaut $P_{\mathrm{utile}}/\eta$. Les trois valeurs à reporter sur le **DR1** sont les suivantes.

| Case | Calcul en kW | Puissance de départ |
|---|---|---|
| Centrale électrique | $9\,500/0{,}50$ | **19 000 kW** |
| Chaudière | $34\,105/0{,}93$ | **36 672 kW** environ |
| Total des filières séparées | $19\,000+36\,672$ | **55 672 kW** environ |

Chaque système fournit 43 605 kW utiles. En prenant les filières séparées pour référence, on obtient l’économie de puissance et sa valeur relative.

$$
\begin{aligned}
\Delta P &= P_{\text{séparé}}-P_{\mathrm{cog}} \\
&\approx (55\,672-51\,300)\ \mathrm{kW} \\
&\approx 4\,372\ \mathrm{kW}
\end{aligned}
$$

$$
\begin{aligned}
g &= \frac{\Delta P}{P_{\text{séparé}}} \\
&\approx \frac{4\,372}{55\,672} \\
&\approx \boxed{7{,}85\,\%}
\end{aligned}
$$

### Q1.9

#### Solution

La centrale valorise des résidus de bois locaux et limite les émissions du transport.  
Par rapport au charbon, l’économie annoncée atteint 57 000 tonnes de $\mathrm{CO_2}$.  
Le traitement collectif des fumées réduit les rejets de polluants atmosphériques.  
La récupération de chaleur pour le réseau urbain porte le rendement à plus de 84 %.  
À services égaux, la cogénération demande **4,37 MW de moins** que les filières séparées.

## Partie 1 (suite) — Approvisionnement en bois du hall de stockage jusqu’à la chaudière

### Q1.10

#### Solution

Le réducteur effectue un tour en sortie pour trente tours en entrée.

$$
\begin{aligned}
N_{\mathrm{tambour}} &= r\,N_{\mathrm{moteur}} \\
&= \frac{1\,470}{30}\ \mathrm{tr/min} \\
&= \boxed{49\ \mathrm{tr/min}}
\end{aligned}
$$

### Q1.11

#### Solution

En l’absence de glissement, la vitesse de la bande est la vitesse périphérique du tambour.

$$
\begin{aligned}
\omega_{\mathrm{tambour}} &= \frac{2\pi N_{\mathrm{tambour}}}{60} \\
&\approx 5{,}13\ \mathrm{rad/s}
\end{aligned}
$$

$$
\begin{aligned}
V_{\mathrm{bande}} &= \omega_{\mathrm{tambour}}R_{\mathrm{tambour}} \\
&= \frac{2\pi\times49}{60}\times0{,}20\ \mathrm{m/s} \\
&\approx \boxed{1{,}03\ \mathrm{m/s}}
\end{aligned}
$$

### Q1.12

#### Solution

La coupe du DT3 est quadrillée au pas de 6 cm dans les deux directions. La rangée inférieure forme un trapèze haut d’un carreau, de bases voisines de 4,9 et 8,5 carreaux, soit environ 6,7 carreaux. En regroupant les fractions de carreaux sous l’arrondi supérieur, on en compte encore environ 5,8. On retient donc 12,5 carreaux de côté 0,06 m.

$$
\begin{aligned}
S &\approx n\,a^2 \\
&\approx 12{,}5\times(0{,}06)^2\ \mathrm{m^2} \\
&\approx \boxed{0{,}045\ \mathrm{m^2}}
\end{aligned}
$$

### Q1.13

#### Solution

Avec la vitesse imposée de $1\ \mathrm{m/s}$, le débit volumique maximal est

$$
\begin{aligned}
Q_v &= S\,V_{\mathrm{bande}} \\
&\approx 0{,}045\ \mathrm{m^3/s} \\
&\approx 0{,}045\times3\,600\ \mathrm{m^3/h} \\
&\approx \boxed{162\ \mathrm{m^3/h}}
\end{aligned}
$$

### Q1.14

#### Solution

Le chargeur livre douze godets par heure.

$$
\begin{aligned}
Q_{\mathrm{chargeur}} &= V_{\mathrm{godet}}\frac{60}{\Delta t_{\mathrm{min}}} \\
&= 9\times\frac{60}{5}\ \mathrm{m^3/h} \\
&= 108\ \mathrm{m^3/h}
\end{aligned}
$$

Les convoyeurs en série peuvent transporter environ 162 m³/h. Le chargeur limite le débit moyen à 108 m³/h, soit **18 m³/h de plus que les 90 m³/h nécessaires**. À la cadence indiquée, les fonds mobiles du hall et la trémie tampon permettent une alimentation continue malgré les apports discontinus du godet.

## Partie 1 (suite) — Détection de flammes

### Q1.15

#### Solution

Le **spectre 2** du DT5 présente un pic intense à 4,3 µm encadré par deux minima à 4,1 et 4,5 µm. Les trois filtres reconnaissent simultanément les niveaux caractéristiques du feu carboné. Leurs trois sorties valent 1. Les deux portes ET réalisent la fonction

$$
A=(F_1\land F_2)\land F_3
$$

L’alarme passe donc à **1**.

Sur le spectre 1, la faible bosse à 4,3 µm n’atteint pas le niveau caractéristique du filtre 2. Les trois conditions ne sont donc pas réunies.

### Q1.16

#### Solution

Sur le DT6, les commutateurs **1, 3, 4, 6 et 7** sont fermés. Le commutateur 1 porte le bit de poids faible. La lecture de 8 vers 1 donne `01101101` en binaire.

$$
\begin{aligned}
A_{\mathrm{LON}} &= 2^0+2^2+2^3+2^5+2^6 \\
&= 1+4+8+32+64 \\
&= \boxed{109}
\end{aligned}
$$

L’adresse 109 appartient à la plage autorisée de 5 à 250. Elle est **conforme**.

## Partie 1 (suite) — Télésurveillance d’un départ de feu

### Q1.17

#### Solution

La liaison « satisfy » du DT7 associe l’exigence 1.2 de surveillance du stockage non couvert à une **caméra IP dôme**. L’exigence 1.2.1 précise le balayage panoramique de 0° à 350°, le zoom optique ×18 et la sensibilité de 0,031 lux en couleur.

### Q1.18

#### Solution

Le convertisseur assure le passage **du signal électrique sur paires torsadées RJ45 au signal optique sur fibre**, et réciproquement, en conservant les trames Ethernet. Il relie les caméras 10/100Base-T au réseau 1000Base-SX. L’échelle du DT12 montre que le hall et le poste de supervision sont distants de plus de 100 m. La fibre offre une portée de 500 m selon le DT8, contre 100 m sur cuivre.

### Q1.19

#### Solution

Dans la capture de la page 8, les deux adresses MAC et le champ Type occupent 14 octets. L’adresse source commence 12 octets après le début de l’en-tête IPv4, donc au décalage 26, soit `001A` en hexadécimal.

| Champ | Octets hexadécimaux | Adresse décimale |
|---|---|---|
| Source | `C8 C8 28 0A` | **200.200.40.10** |
| Destination | `C8 C8 28 01` | **200.200.40.1** |

Le premier chiffre hexadécimal a pour poids 16. Ainsi, `C8` donne $12\times16+8$, soit 200. De même, `28` donne $2\times16+8$, soit 40, et `0A` donne 10.

Avec le masque commun `/24`, soit `255.255.255.0`, les deux équipements ont la même adresse réseau `200.200.40.0` et des numéros d’hôte distincts. **La communication IP directe est possible.** Sur le DR2, la caméra `200.200.40.10` se trouve dans la **cellule 3**. Il faut entourer cette cellule à gauche du plan.

### Q1.20

#### Solution

Pour une image de largeur $L$ et de hauteur $H$, codée à raison de $b$ bits par pixel et transmise à la cadence $f$, le débit brut est

$$
\begin{aligned}
D_{\mathrm{brut}} &= L H b f \\
&= 640\times480\times24\times30\ \mathrm{bit/s} \\
&= 221\,184\,000\ \mathrm{bit/s} \\
&= \boxed{221{,}184\ \mathrm{Mbit/s}}
\end{aligned}
$$

La liaison filaire 10/100Base-T en sortie de caméra est limitée à **100 Mbit/s**. Elle ne peut pas transporter ce flux brut, même avant ajout des en-têtes.

### Q1.21

#### Solution

Au débit comprimé maximal de 6 Mbit/s, le facteur de compression vaut

$$
\begin{aligned}
F &= \frac{D_{\mathrm{brut}}}{D_{\text{comprimé}}} \\
&= \frac{221{,}184}{6} \\
&= \boxed{36{,}864}
\end{aligned}
$$

La part du débit conservée après compression est donc

$$
\begin{aligned}
t &= \frac{D_{\text{comprimé}}}{D_{\mathrm{brut}}} \\
&= \frac{6}{221{,}184} \\
&\approx \boxed{2{,}71\,\%}
\end{aligned}
$$

Le complément à 100 % donne une **réduction de 97,29 %**, pour un débit divisé par environ 37.

### Q1.22

#### Solution

Les trois filtres infrarouges reconnaissent ensemble la signature du feu carboné.  
Le détecteur d’adresse 109 transmet l’alarme au poste de supervision par le réseau LON.  
La caméra fixe de la cellule 3 comprime ses images en H.264 à 6 Mbit/s au maximum.  
Les trames Ethernet passent du cuivre à la fibre et rejoignent la salle de conduite via le concentrateur.  
L’opérateur y visualise le foyer et demande une confirmation sur place avant l’arrosage manuel.

## Partie 2 — Structure porteuse du groupe turbo-alternateur

### Q2.1

#### Solution

La résonance amplifie les oscillations lorsque la fréquence d’excitation du GTA est voisine d’une fréquence propre de son support. La **table massive en béton armé** augmente l’inertie et abaisse la fréquence propre à raideur constante. Les **six boîtes à ressorts** interposées entre table et poteaux constituent une liaison souple. Leur raideur est à choisir pour éloigner la fréquence propre de la fréquence de service et limiter les vibrations transmises aux poteaux et au bâtiment.

## Partie 2 (suite) — Étude de la structure porteuse du GTA sous charges verticales

### Q2.2

#### Solution

Sur le DR3, prolonger vers la gauche le bord supérieur de la zone de P3. La bande inférieure ainsi obtenue mesure 2 250 mm de haut, soit la moitié de 4 500 mm. Dans cette bande, partager en deux les 6 000 mm de la zone turbine et en deux les 4 500 mm de la zone alternateur.

| Zone à hachurer | Limites depuis le bord gauche | Cotes en mm |
|---|---|---|
| **P1 en bleu** | De 0 à 3 000 mm | **3 000 × 2 250** |
| **P2 en vert** | De 3 000 à 8 250 mm | **5 250 × 2 250** |
| P3 déjà tracée | De 8 250 à 10 500 mm | 2 250 × 2 250 |

La zone de P2 comprend 3 000 mm côté turbine et 2 250 mm côté alternateur. Sur ce croquis de la moitié basse du DR3, le pointillé à 6 000 mm marque la séparation entre les deux machines.

```text
0         3 000       6 000    8 250  10 500
+-----------+-----------.--------+--------+  médiane
|///////////|+++++++++++.++++++++|////////|
|  P1 bleu  |      P2 vert       |   P3   |  2 250
|///////////|+++++++++++.++++++++|////////|
+-----------+-----------'--------+--------+  bord inférieur
    3 000       3 000     2 250    2 250
```

### Q2.3

#### Solution

La demi-dalle modélisée a une largeur $b$ de 2,25 m. La charge linéique est la charge surfacique multipliée par cette largeur.

$$
\begin{aligned}
p_{B1} &= q_{\mathrm{turb}}\,b \\
&= 48{,}6\times2{,}25\ \mathrm{kN/m} \\
&= 109{,}35\ \mathrm{kN/m}
\end{aligned}
$$

$$
\begin{aligned}
p_{B2} &= q_{\mathrm{alt}}\,b \\
&= 77{,}3\times2{,}25\ \mathrm{kN/m} \\
&= 173{,}925\ \mathrm{kN/m}
\end{aligned}
$$

Le DT11 affiche **109,3 et 173,9 kN/m**, à moins de 0,1 kN/m des calculs. Le module de chaque saut d’effort tranchant donne la charge verticale descendante transmise au poteau.

| Appui | Passage de l’effort tranchant en kN | Charge verticale sur le poteau |
|---|---|---|
| N1, P1 | De 0 à −247,2 | **247,2 kN** |
| N2, P2 | De +408,9 à −499,0 | **907,9 kN** |
| N3, P3 | De +283,5 à 0 | **283,5 kN** |

En particulier, $408{,}9-(-499{,}0)$ donne 907,9 kN. **P2 est le plus chargé.**

## Partie 2 (suite) — Étude de la structure porteuse du GTA sous charges totales

### Q2.4

#### Solution

D’après le DT11, le poteau carré de côté 0,70 m s’étend de 4,30 m au-dessus du niveau zéro à 0,30 m au-dessous. Sa hauteur totale est donc de 4,60 m.

$$
\begin{aligned}
G_{P2} &= \gamma_{\mathrm{BA}}\,a^2h \\
&= 25\times0{,}70^2\times4{,}60\ \mathrm{kN} \\
&= \boxed{56{,}35\ \mathrm{kN}}
\end{aligned}
$$

### Q2.5

#### Solution

Le poids du poteau s’ajoute à l’effort vertical de tête. La seule charge horizontale vaut 136 kN. Les efforts non pondérés exercés par le poteau sur la fondation ont pour modules

$$
\begin{aligned}
V_{\mathrm{fond}} &= V_{P2}+G_{P2} \\
&= (910+56{,}35)\ \mathrm{kN} \\
&= \boxed{966{,}35\ \mathrm{kN}}
\end{aligned}
$$

$$
\begin{aligned}
H_{\mathrm{fond}} &= H_{P2} \\
&= \boxed{136\ \mathrm{kN}}
\end{aligned}
$$

Ils sont dirigés respectivement vers le bas et vers la gauche sur le DT11. Les charges verticales sont centrées. Seul l’effort horizontal possède un bras de levier par rapport au centre de l’encastrement.

$$
\begin{aligned}
\lvert M_{\mathrm{fond}}\rvert &= H_{P2}\,h \\
&= 136\times4{,}60\ \mathrm{kN\,m} \\
&= \boxed{625{,}6\ \mathrm{kN\,m}}
\end{aligned}
$$

### Q2.6

#### Solution

Sous la seule charge verticale centrée, la pression est uniforme. La valeur pondérée de 1 130 kN inclut le poids de la semelle.

$$
\begin{aligned}
\sigma &= \frac{V_{\mathrm{total}}}{S} \\
&= \frac{1\,130}{3\times3}\ \mathrm{kN/m^2} \\
&\approx 125{,}6\ \mathrm{kPa} \\
&\approx 0{,}126\ \mathrm{MPa}
\end{aligned}
$$

Cette pression reste inférieure à la portance de 0,15 MPa. **La semelle de 3 m × 3 m suffit sous charge verticale seule.**

### Q2.7

#### Solution

Avec le moment fléchissant, la pression varie d’un bord à l’autre. Le DT11 donne les maxima suivants.

| Semelle | Contrainte maximale | Comparaison à 0,15 MPa |
|---|---|---|
| 3 m × 3 m | 0,264 MPa | Dépassement |
| 4 m × 4 m | 0,133 MPa | Conforme |

Il faut retenir la **semelle de 4 m × 4 m**. Sa contrainte minimale de 0,02 MPa reste positive, donc toute sa base travaille en compression.

### Q2.8

#### Solution

Les vibrations du GTA risquent d’être amplifiées par résonance.  
La table massive et les boîtes à ressorts limitent leur transmission aux poteaux.  
Sur P2, l’effort horizontal de 136 kN crée un moment de 625,6 kN·m au pied.  
Sous la semelle de 3 m, ce moment porte la pression maximale de 0,126 à 0,264 MPa.  
La **semelle de 4 m de côté** ramène le maximum à 0,133 MPa, sous les 0,15 MPa admissibles.

## Bilan

À production identique, la cogénération réduit de **7,85 %** la puissance demandée au combustible. Le chargeur et les convoyeurs assurent le débit requis. La détection infrarouge donne l’alarme et les images comprimées permettent de localiser le foyer en **cellule 3**.

Pour le support du GTA, P2 reprend environ **908 kN** sous les charges statiques de la demi-dalle. L’effet horizontal associé aux vibrations impose de vérifier la pression maximale au sol et conduit à choisir **4 m de côté** pour la semelle.

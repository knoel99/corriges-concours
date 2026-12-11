# Bac technologique STI2D — Bac STI2D ITEC 2024 - Parc photovoltaïque flottant 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · Claude Opus 5.5 Max standard

## Présentation du sujet

Épreuve d'enseignement de spécialité « Ingénierie, innovation et développement durable » du baccalauréat technologique STI2D, enseignement spécifique Innovation technologique et éco-conception (ITEC), session 2024 (jeudi 12 septembre 2024, 4 heures, calculatrice autorisée). Le support est le parc photovoltaïque flottant de Saint-Élix-le-Château (Haute-Garonne) : deux îlots de flotteurs portant 34 000 panneaux de 425 Wc sur le lac du Vignoble, plan d'eau de 27,6 ha.

- **Partie commune** (12 points, 2 h 30 conseillées, 28 questions) : bilan carbone et emprise sur les terres cultivables (Q1.1 à Q1.6) ; puissance crête, chaîne d'énergie et simulation de production (Q2.1 à Q2.8) ; solutions de maintien, ombrage, évaporation et flottaison (Q3.1 à Q3.6) ; ancrage des îlots par pieux vissés face au vent (Q4.1 à Q4.5) ; réseau de communication (Q5.1 à Q5.3).
- **Partie spécifique ITEC** (8 points, 1 h 30 conseillée, 17 questions) : statique du panneau et résistance d'une biellette (QA.1 à QA.7) ; choix du matériau des flotteurs et analyse du cycle de vie (QB.1 à QB.5) ; cinématique de l'articulation des flotteurs d'accès en houle (QC.1 à QC.5).

Les valeurs tirées des figures (DT3, DT8, DT10, DT11, DT12, DT13, DTS1, DTS3, DTS6, DTS7, DRS5) sont lues sur le PDF du sujet ; les lectures graphiques sont signalées.

## Partie commune — Partie 1 : le parc photovoltaïque flottant permet-il de réduire l'impact environnemental ?

### Q1.1
#### Solution
D'après le DT1, seules trois filières ont un impact CO₂ non nul : **le charbon (0,986 t CO₂eq/MWh), le fioul (0,777 t CO₂eq/MWh) et le gaz (0,429 t CO₂eq/MWh)**, c'est-à-dire les énergies fossiles. Elles ne représentent ensemble que 7,4 % de la production d'électricité française en 2021.

### Q1.2
#### Solution
On répartit la production annuelle du parc, $P = 15\,450$ MWh, selon les proportions du DT1, puis on multiplie chaque énergie par l'impact unitaire de sa filière.

| Filière | Proportion | W : énergie produite (MWh/an) | M : émission annuelle (t CO₂eq) |
|---|---|---|---|
| Gaz (donné) | 6,3 % | 0,063 × 15 450 = 973,35 | 0,429 × 973,35 = 417,56 |
| Charbon | 0,7 % | 0,007 × 15 450 = 108,15 | 0,986 × 108,15 ≈ 106,64 |
| Fioul | 0,4 % | 0,004 × 15 450 = 61,80 | 0,777 × 61,80 ≈ 48,02 |

Masse totale émise par les filières carbonées :

$$\begin{aligned}
M_{\text{tot}} &= 417{,}56 + 106{,}64 + 48{,}02 \\
&\approx 572{,}2\ \text{t CO}_2\text{eq}
\end{aligned}$$

Le solaire ayant un impact nul en exploitation (DT1), produire ces 15 450 MWh avec la centrale plutôt qu'avec le mix français évite ces émissions :

$$\boxed{M_{\text{évitée}} \approx 572\ \text{t de CO}_2\text{eq par an}}$$

### Q1.3
#### Solution
$$\begin{aligned}
\tau &= \frac{S_{\text{îlots}}}{S_{\text{lac}}} \\
&= \frac{12}{27{,}6} \\
&\approx 0{,}435
\end{aligned}$$

**Le parc recouvre environ 43,5 % du plan d'eau.** Le cahier des charges (DT3, exigence Id 25 « Occuper une surface limitée ») impose d'occuper moins de 50 % de la surface totale du plan d'eau : 43,5 % < 50 %, **l'exigence est respectée**.

Argumentation : plus de la moitié du lac, soit 27,6 − 12 = 15,6 ha, reste découverte. La lumière y atteint l'eau : la photosynthèse des algues et des plantes aquatiques se poursuit, l'eau reste oxygénée et le biotope aquatique est préservé. La marge restante permet aussi de respecter l'éloignement de 20 m des berges.

### Q1.4
#### Solution
Le parc au sol de Cintegabelle produit 6 700 MWh sur 7,19 ha. Pour produire autant que Saint-Élix, il faudrait, par proportionnalité :

$$\begin{aligned}
S_{\text{sol}} &= 7{,}19 \times \frac{15\,450}{6\,700} \\
&\approx 16{,}6\ \text{ha}
\end{aligned}$$

| | Parc au sol de Cintegabelle | Parc flottant de Saint-Élix |
|---|---|---|
| Surface occupée par le parc (ha) | 7,19 | 12 (sur l'eau) |
| Production annuelle du parc (MWh) | 6 700 | 15 450 |
| Surface de terres cultivables utilisées pour produire 15 450 MWh (ha) | ≈ 16,6 | 0 |

Le parc flottant n'occupe aucune terre cultivable (les postes de transformation, d'environ 15 m² chacun, sont négligeables) :

$$\boxed{S_{\text{épargnée}} \approx 16{,}6\ \text{ha de terres cultivables}}$$

### Q1.5
#### Solution
| Critère | Parc flottant | Parc au sol | Commentaire |
|---|---|---|---|
| Influence de la température ambiante sur la production | + | − | L'eau refroidit les panneaux et augmente leur production ; au sol, l'échauffement réduit la puissance (−0,27 %/°C, DT5). |
| Occupation des surfaces cultivables | + | − | Le parc flottant valorise un plan d'eau inexploité et n'occupe aucune terre cultivable ; pour la même production de 15 450 MWh, un parc au sol comme celui de Cintegabelle occuperait environ 16,6 ha de terres cultivables (Q1.4). |
| Impact sur la faune et la flore | 0 | 0 | Nuisances limitées dans les deux cas, compensées par des mesures imposées. |
| Impact visuel | + | − | (donné) |
| Maintenance de l'installation | − | + | Accès facile au sol ; sur l'eau, passerelles flottantes et milieu humide compliquent les interventions. |
| Bilan | 3 +, 1 − | 1 +, 3 − | |

**Le parc flottant est le moins impactant** : il est favorable sur trois critères sur cinq et défavorable sur un seul, la maintenance, qui est une contrainte d'exploitation plutôt qu'un impact sur l'environnement.

### Q1.6
#### Solution
**Arguments favorables.**

- En exploitation, le photovoltaïque n'émet pas de CO₂ (DT1). Par rapport au mix français, le parc évite environ 572 t CO₂eq par an (Q1.2). S'il remplaçait une production entièrement au gaz, l'économie atteindrait 0,429 × 15 450 ≈ 6 630 t CO₂eq par an, et environ 15 200 t pour le charbon.
- Il n'entre pas en concurrence avec l'agriculture : environ 16,6 ha de terres cultivables épargnés (Q1.4), sur un plan d'eau jusque-là inexploité.
- Le recouvrement limité à 43,5 % préserve la photosynthèse (Q1.3) ; l'ombrage limite l'évaporation (Q3.3) ; le refroidissement par l'eau améliore le rendement ; la faible hauteur (44 cm) réduit l'impact visuel.

**Limites.**

- L'impact nul du DT1 ne compte que l'exploitation : fabrication des panneaux, des flotteurs en plastique et des câbles, transport et fin de vie ont un coût environnemental.
- Le milieu aquatique doit être protégé des polluants (DT3, exigence Id 23) et du réchauffement des eaux (Id 22) ; la maintenance sur l'eau est plus contraignante.
- La production est intermittente : rien la nuit, et en janvier une rangée produit environ 2,7 fois moins qu'en juillet (DT8 : 516,8 kWh contre 1 410,9 kWh).

**Conclusion.** Par rapport aux moyens fossiles, **le parc flottant réduit fortement les impacts environnementaux** (émissions de CO₂) ; par rapport à un parc au sol, il épargne en plus les terres cultivables. Ses impacts résiduels tiennent surtout au cycle de vie des équipements, que le choix des matériaux permet de limiter.

## Partie commune — Partie 2 : comment optimiser la production d'énergie électrique dans l'espace disponible du plan d'eau ?

### Q2.1
#### Solution
Le panneau SPR-Max3-425 a une puissance nominale de 425 Wc, avec une tolérance de +5/−0 % (DT5).

$$\begin{aligned}
P_c &= N \times P_{\text{panneau}} \\
&= 34\,000 \times 425 \\
&= 14\,450\,000\ \text{Wc}
\end{aligned}$$

$$\boxed{P_c = 14{,}45\ \text{MWc}}$$

La tolérance étant positive, c'est une valeur minimale : la puissance crête réelle dépasse les 13 MWc annoncés par le client.

### Q2.2
#### Solution
Le constructeur garantit au moins 92,0 % de la puissance nominale au bout de 25 ans (DT4) :

$$\begin{aligned}
P_{C25} &= 0{,}92 \times P_c \\
&= 0{,}92 \times 14{,}45 \\
&\approx 13{,}29\ \text{MWc}
\end{aligned}$$

$$\boxed{P_{C25} \approx 13{,}3\ \text{MWc}}$$

Le cahier des charges (DT3, exigence Id 1.3) demande une puissance installée d'au moins 13 MWc après 25 ans de fonctionnement : 13,3 MWc ≥ 13 MWc, **l'installation est conforme**. Avec le taux de dégradation annuel maximal de 0,25 %, on trouverait 14,45 × (1 − 25 × 0,0025) ≈ 13,55 MWc ; la garantie de 92 % est la valeur la plus prudente.

### Q2.3
#### Solution
Le jour, l'énergie électrique va des panneaux vers le réseau ; les auxiliaires sont alimentés par la production. Flèches à placer sur les ports du DR4 (fonctionnement de jour) :

- Chaîne de panneaux → Onduleur ;
- Onduleur → Transformateur 400 V/20 kV ;
- Transformateur → Poste de livraison 20 kV ;
- Poste de livraison → Réseau de distribution 20 kV (flèche entrante vers le bas sur le réseau) ;
- Poste de livraison → Auxiliaire (flèche vers le bas sous le poste, flèche vers la gauche sur l'auxiliaire, comme la nuit).

Par rapport au fonctionnement de nuit, seul le flux entre le réseau et le poste de livraison change de sens.

### Q2.4
#### Solution
Identifiants des flux sur le DR4 :

- entre la chaîne de panneaux et l'onduleur : **énergie électrique DC BT** (courant continu des panneaux en série, tension système au plus 1 000 V, DT5) ;
- entre l'onduleur et le transformateur : **énergie électrique AC BT** (400 V alternatif) ;
- entre le poste de livraison et le réseau de distribution : **énergie électrique AC HTA** (20 kV alternatif).

**Rôle de l'onduleur** : les panneaux produisent un courant continu, alors que le transformateur et le réseau public fonctionnent en alternatif (un transformateur ne fonctionne pas en continu). L'onduleur **convertit le courant continu en courant alternatif** à 50 Hz, synchronisé sur le réseau, ce qui permet d'élever la tension puis d'injecter l'énergie.

### Q2.5
#### Solution
| Paramètre PVGIS | Valeur |
|---|---|
| Technologie d'un panneau | **Silicium monocristallin** (DT5 : 112 cellules monocristallines Maxeon) |
| Position de montage | **À l'air libre** (structure flottante indépendante, non intégrée à un bâtiment) |
| Puissance crête (kWc) | 20 × 0,425 = **8,5 kWc** |
| Inclinaison (°) | **11** |
| Azimut (°) | **15** (vers l'est du sud ; PVGIS compte l'azimut depuis le sud, négatif vers l'est, d'où une saisie à −15°) |

### Q2.6
#### Solution
Ligne « Total » du DT8 (inclinaison 11°) :

$$\boxed{E_{an} = 10\,002{,}5\ \text{kWh}}$$

valeur à reporter dans la première colonne du DR6.

### Q2.7
#### Solution
Les distances du DR6 (158, 205, 251) sont en centimètres, comme sur la figure 4 : $D_p$ vaut 1,58 m, 2,05 m et 2,51 m.

$$\begin{aligned}
R_{A,11} &= \frac{10\,002{,}5}{1{,}58} \\
&\approx 6\,331\ \text{kWh}\cdot\text{m}^{-1}
\end{aligned}$$

$$\begin{aligned}
R_{A,22} &= \frac{12\,673}{2{,}05} \\
&\approx 6\,182\ \text{kWh}\cdot\text{m}^{-1}
\end{aligned}$$

$$\begin{aligned}
R_{A,35} &= \frac{13\,053}{2{,}51} \\
&\approx 5\,200\ \text{kWh}\cdot\text{m}^{-1}
\end{aligned}$$

| Angle α (°) | 11 | 22 | 35 |
|---|---|---|---|
| Distance Dp (m) | 1,58 | 2,05 | 2,51 |
| Énergie Ean (kWh) | 10 002,5 | 12 673 | 13 053 |
| Ratio RA (kWh·m⁻¹) | **≈ 6 331** | **≈ 6 182** | **≈ 5 200** |

### Q2.8
#### Solution
Plus une rangée est inclinée, plus elle produit (de 10 003 à 13 053 kWh entre 11° et 35°), mais plus son ombre portée est longue : il faut écarter davantage les rangées (de 1,58 à 2,51 m). Sur un plan d'eau de surface limitée, le critère pertinent est l'énergie produite par mètre de plan d'eau occupé : **le ratio RA est maximal à 11°** (environ 2,4 % de plus qu'à 22° et 22 % de plus qu'à 35°). On place donc plus de rangées, et la production totale injectée est la plus grande.

**Paramètres influents** : l'inclinaison α et la distance entre rangées $D_p$ (ombrage mutuel), l'orientation (azimut proche du sud), et dans une moindre mesure la température des panneaux (refroidis par l'eau) et leur rendement. Le choix de 11° optimise la production dans l'espace disponible ; il limite aussi la hauteur du parc (44 cm), la prise au vent et l'impact visuel.

## Partie commune — Partie 3 : comment maintenir des modules photovoltaïques en surface d'un plan d'eau en toute sécurité et en minimisant les impacts environnementaux ?

### Q3.1
#### Solution
D'après le DT9 :

- **Solution n°2, centrale sur pilotis** : Panneaux solaires → Fixations → Plancher → **Pilotis** → **Fonds de l'étang** (milieu extérieur, hors de la frontière du système).
- **Solution n°3, centrale suspendue** : Panneaux solaires → Fixations → **Plancher** → Câbles → **Piliers** → Rives gauche et droite.

### Q3.2
#### Solution
Le rectangle couvre la largeur du panneau et celle de l'allée de flotteurs :

$$\begin{aligned}
S &= (1\,046 + 758) \times 1\,812 \\
&= 3\,268\,848\ \text{mm}^2
\end{aligned}$$

$$\boxed{S \approx 3{,}27\ \text{m}^2}$$

Surface de masque, en retirant les surfaces hachurées qui laissent passer le rayonnement :

$$\begin{aligned}
S_m &= S - S_1 - S_2 \\
&= 3\,268\,848 - 63\,248 - 35\,140 \\
&= 3\,170\,460\ \text{mm}^2
\end{aligned}$$

$$\boxed{S_m \approx 3{,}17\ \text{m}^2}$$

Pour les 34 000 panneaux :

$$\begin{aligned}
S_{mt} &= 34\,000 \times 3{,}170\,46 \\
&\approx 107\,800\ \text{m}^2
\end{aligned}$$

$$\boxed{S_{mt} \approx 10{,}8\ \text{ha}}$$

soit environ 39 % de la surface du lac, ce qui est cohérent avec les 12 ha des îlots (Q1.3).

### Q3.3
#### Solution
La centrale agit sur les facteurs d'évaporation listés :

- **surface exposée** : environ 10,8 ha sur 27,6 ha sont masqués (Q3.2), la surface libre exposée au soleil et au vent diminue d'environ 39 % ;
- **apport de chaleur** : les panneaux interceptent le rayonnement solaire, l'eau ombragée se réchauffe moins ;
- **vent** : les îlots font écran, l'air au ras de l'eau est moins renouvelé ;
- **humidité de l'air** : sous les panneaux, l'air confiné se charge en vapeur d'eau et reste humide, ce qui ralentit l'évaporation ;
- **type de matériau** : les flotteurs en plastique étanche recouvrent l'eau sans laisser de surface d'évaporation.

**La centrale limite donc l'évaporation et préserve la ressource en eau du lac.**

### Q3.4
#### Solution
La surface grisée est le rectangle extérieur privé de l'évidement oblong central, formé d'un rectangle $a \times d$ et de deux demi-disques de diamètre $d$ :

$$\begin{aligned}
S_{\text{évidement}} &= a \times d + \frac{\pi d^2}{4} \\
&= 631 \times 315 + \frac{\pi \times 315^2}{4} \\
&\approx 198\,765 + 77\,932 \\
&\approx 276\,697\ \text{mm}^2
\end{aligned}$$

$$\begin{aligned}
S_a &= L \times l - S_{\text{évidement}} \\
&= 1\,890 \times 980 - 276\,697 \\
&\approx 1\,575\,503\ \text{mm}^2
\end{aligned}$$

$$\boxed{S_a \approx 1{,}58\ \text{m}^2}$$

L'énoncé arrondit ensuite cette valeur à 1,60 m².

### Q3.5
#### Solution
À l'équilibre, la poussée de l'eau compense le poids (la surface de la relation de l'énoncé est la surface d'appui $S_a$) :

$$\rho \times S_a \times h_i \times g = m \times g$$

$$\begin{aligned}
h_i &= \frac{m}{\rho \times S_a} \\
&= \frac{34{,}4}{1\,000 \times 1{,}60} \\
&= 0{,}0215\ \text{m}
\end{aligned}$$

$$\boxed{h_i = 21{,}5\ \text{mm}}$$

### Q3.6
#### Solution
**Oui, la structure reste en surface** : la hauteur d'immersion (21,5 mm) est bien inférieure à l'épaisseur du flotteur (150 mm), il reste environ 128,5 mm de franc-bord. Le flotteur ne serait totalement immergé que pour une masse de 1 000 × 1,60 × 0,150 = 240 kg, soit environ sept fois la masse de l'ensemble : la réserve de flottabilité couvre le passage du personnel de maintenance, la pluie ou les efforts du vent.

## Partie commune — Partie 4 : comment stabiliser la position de la centrale sur le lac ?

### Q4.1
#### Solution
Fiche climatologique de Palaminy (DT11), ligne « La rafale maximale de vent » :

$$\boxed{v_{max} = 33{,}7\ \text{m}\cdot\text{s}^{-1}}$$

relevée en décembre 2011, soit 33,7 × 3,6 ≈ 121 km/h.

### Q4.2
#### Solution
Sur la courbe du DT12, pour $v = 33{,}7$ m/s, la force se lit entre 165 kN (30 m/s) et 225 kN (35 m/s) :

$$\boxed{F_v \approx 210\ \text{kN}}$$

(lecture graphique, à ±5 kN près).

### Q4.3
#### Solution
Le couple mesuré, 6 700 N·m, se situe entre deux lignes du tableau : 6 404 N·m (2 000 psi) et 7 294 N·m (2 250 psi). On retient **la valeur immédiatement inférieure, 6 404 N·m** : le couple réellement obtenu la dépasse, la capacité correspondante est donc assurée. Prendre 7 294 N·m reviendrait à attribuer au pieu une capacité liée à un couple qui n'a pas été atteint. C'est le **choix sécuritaire**.

### Q4.4
#### Solution
Pour 6 404 N·m, colonne « Capacité en tension » du tableau L5K-200 (DT13) :

$$\boxed{T_{A\,L5K} = 47{,}3\ \text{kN}}$$

(10 628 lbs, soit 4 821 kg ; valeur qui inclut déjà un facteur de sécurité d'au moins 2).

### Q4.5
#### Solution
$$\begin{aligned}
T_{H\,L5K} &= T_{A\,L5K} \times \cos 12^\circ \\
&= 47{,}3 \times 0{,}978 \\
&\approx 46{,}3\ \text{kN}
\end{aligned}$$

Nombre de pieux nécessaires :

$$\begin{aligned}
n &\geq \frac{F_v}{T_{H\,L5K}} \\
&= \frac{210}{46{,}3} \\
&\approx 4{,}54
\end{aligned}$$

On arrondit à l'entier supérieur : **il faut 5 Techno Pieux** pour reprendre l'effort horizontal du vent sur l'îlot Sud.

## Partie commune — Partie 5 : comment structurer le réseau de communication ?

### Q5.1
#### Solution
Dans le DT7, la centrale transmet au logiciel SCADA le message « Récupérer les informations numérisées » : c'est un **flux d'information** (données numériques de production et de mesure), et non un flux d'énergie ou de matière.

### Q5.2
#### Solution
Le réseau local est 172.16.64.0/27 : masque 255.255.255.224, soit 32 adresses de 172.16.64.0 (adresse du réseau) à 172.16.64.31 (adresse de diffusion). Les adresses utilisables vont de .1 à .30 ; sont déjà prises .2 (serveur DNS), .6 (station météo) et .30 (routeur).

**Proposition : caméra 2 = 172.16.64.10/27** (masque 255.255.255.224, passerelle 172.16.64.30). Toute adresse libre de .1 à .29, différente de celles déjà attribuées (y compris celle de la caméra 1), convient.

### Q5.3
#### Solution
Sur le schéma, **quatre équipements** sont reliés au réseau local Ethernet en plus du routeur : la caméra 1, la caméra 2 et la station météo (les clients) et le serveur DNS. Le masque /27 laisse $2^{5} - 2 = 30$ adresses d'hôtes, dont une pour le routeur : le réseau peut accueillir jusqu'à 29 équipements.

Les deux types de réseau :

- **LAN** (réseau local) : le réseau Ethernet de la centrale, limité au site, en adressage privé 172.16.64.0/27 (plage privée 172.16.0.0/12) ;
- **WAN** (réseau étendu) : Internet, atteint par l'interface WAN du routeur, d'adresse publique 203.0.113.1/30 (/30 : deux adresses utilisables, liaison point à point avec l'opérateur).

Le routeur interconnecte les deux réseaux : c'est par lui que les données de la centrale rejoignent le logiciel SCADA distant.

## Partie spécifique ITEC — Partie A : comment s'assurer que le système de fixation des panneaux sur la structure flottante est bien adapté ?

### QA.1
#### Solution
Lecture du DTS1 : les liaisons A et B sont au même niveau sur le flotteur ; l'extrémité inférieure du panneau est à 59,43 mm au-dessus de ce niveau ; la biellette, verticale, a un entraxe BC = 190 mm (dessin de définition) ; l'extrémité supérieure du panneau, alignée avec B et C, est à 64,72 mm au-dessus de C. Les cotes verticales s'ajoutent le long de la droite (BC), d'où la dénivellation entre les deux extrémités du panneau :

$$\begin{aligned}
h &= 190 + 64{,}72 - 59{,}43 \\
&= 195{,}29\ \text{mm}
\end{aligned}$$

Le panneau mesure 1 000 mm entre ses extrémités (cote 1 000,00) :

$$\begin{aligned}
\sin\alpha &= \frac{h}{1\,000} \\
&\approx 0{,}195\,3
\end{aligned}$$

$$\boxed{\alpha \approx 11{,}3^\circ}$$

L'angle est compris entre 10,5° et 11,5° : **l'installation du panneau est conforme**.

### QA.2
#### Solution
Le panneau isolé est soumis à **quatre forces extérieures** : son poids (en G), l'action du vent (en D), l'action du flotteur par l'articulation A et l'action des biellettes par l'articulation C.

### QA.3
#### Solution
- En A : $\vec{F}_{A\ \text{flotteur}\to\text{panneau}}$ ;
- En C : $\vec{F}_{C\ \text{biellettes}\to\text{panneau}}$ ;
- En G : $\vec{P}$, poids du panneau, $\vec{F}_{G\ \text{pesanteur}\to\text{panneau}}$ (vertical vers le bas, 18 × 9,81 ≈ 177 N).

### QA.4
#### Solution
La biellette 1 isolée a une masse négligée et deux articulations parfaites : elle est soumise à **deux forces**. À l'équilibre, ces deux forces sont **directement opposées** : même droite d'action (B₁C₁, verticale), même norme (302 N), sens opposés.

- En C₁ : $\vec{F}_{C1\ \text{panneau}\to\text{biellette1}}$, verticale **vers le bas**, 302 N. Le vent plaque le panneau vers le bas et les biellettes le soutiennent en C (action vers le haut sur le DRS1) ; par action réciproque, le panneau appuie sur la biellette.
- En B₁ : $\vec{F}_{B1\ \text{flotteur}\to\text{biellette1}}$, verticale **vers le haut**, 302 N.

Longueur des vecteurs à l'échelle 1 mm = 1,5 daN :

$$\begin{aligned}
\ell &= \frac{30{,}2\ \text{daN}}{1{,}5\ \text{daN/mm}} \\
&\approx 20\ \text{mm}
\end{aligned}$$

### QA.5
#### Solution
Les deux forces sont dirigées l'une vers l'autre, vers l'intérieur de la biellette : **la biellette est sollicitée en compression** (cohérent avec le chargement du DTS3, appliqué vers le bas sur l'alésage supérieur).

### QA.6
#### Solution
Sur le DTS3 : limite d'élasticité de l'alliage 2024 $R_e = 75{,}83$ MPa ; contrainte de von Mises maximale $\sigma_{max} = 11{,}10$ MPa, au voisinage de l'alésage supérieur.

$$\begin{aligned}
s &= \frac{R_e}{\sigma_{max}} \\
&= \frac{75{,}83}{11{,}10} \\
&\approx 6{,}83
\end{aligned}$$

$$\boxed{s \approx 6{,}8}$$

### QA.7
#### Solution
$s \approx 6{,}8 \geq 2$ : **la biellette est correctement dimensionnée**, avec une large marge ; elle est même surdimensionnée vis-à-vis de la seule résistance. Cette réserve couvre les rafales, la fatigue due aux vibrations et la corrosion en milieu humide ; une section plus faible économiserait de la matière.

## Partie spécifique ITEC — Partie B : quel matériau choisir pour les flotteurs afin de réduire l'impact environnemental ?

### QB.1
#### Solution
| Critère technologique | PVC | PEHD | PETP |
|---|---|---|---|
| Module de Young E (mini 1 000 MPa) | 3 000 MPa (+) | 1 150 MPa (+) | 3 500 MPa (+) |
| Étanchéité : absorption d'eau (maxi 0,2 %) | 0,2 % (+) | 0,01 % (+) | 0,25 % (−) |
| Densité (maxi 1,36 g/cm³) | 1,36 (+) | 0,95 (+) | 1,39 (−) |
| Température maxi d'utilisation (60 °C) | 60 °C (+) | 90 °C (+) | 100 °C (+) |
| Température mini d'utilisation (mini −15 °C) | −16 °C (+) | −50 °C (+) | −20 °C (+) |
| Bilan | 5 +, 0 − | **5 +, 0 −** | **3 +, 2 −** |

### QB.2
#### Solution
**Les deux matériaux retenus sont le PVC et le PEHD**, qui satisfont les cinq critères. Le PETP est écarté : il absorbe trop d'eau (0,25 % > 0,2 %) et il est trop dense (1,39 g/cm³ > 1,36 g/cm³).

### QB.3
#### Solution
Les études couvrent les **cinq étapes du cycle de vie** (DTS4) :

1. **élaboration du matériau** (production du PVC rigide) ;
2. **fabrication** (moulage par injection, en Asie) ;
3. **transport** (16 000 km par bateau) ;
4. **utilisation** (30 ans, en Europe) ;
5. **fin de vie** (25 % recyclé, 24 % incinéré, 51 % en décharge).

### QB.4
#### Solution
| Indicateur | PEHD | PVC |
|---|---|---|
| Empreinte carbone (kg CO₂eq) | 70 | **140** |
| Énergie totale consommée (MJ) | 1 400 | **2 300** |
| Acidification de l'air (kg SO₂eq) | 0,53 | **1,1** |
| Eutrophisation de l'eau (kg PO₄eq) | 0,035 | **0,075** |
| Impact financier (dollars américains) | 33 | **68,10** |

### QB.5
#### Solution
**Le PEHD est le matériau le plus adapté.** À performances technologiques égales (5 + chacun, QB.1), il a le plus faible impact sur tous les indicateurs : empreinte carbone et acidification divisées par deux environ, eutrophisation de l'eau (critère essentiel pour un flotteur posé sur un lac) divisée par plus de deux, énergie consommée réduite d'environ 39 %, coût divisé par deux. De plus, sa densité inférieure à 1 (0,95 g/cm³) aide la flottaison, il n'absorbe pratiquement pas d'eau (0,01 %) et il supporte le mieux le froid (−50 °C).

## Partie spécifique ITEC — Partie C : la liaison entre les flotteurs d'accès est-elle adaptée aux conditions de houle ?

### QC.1
#### Solution
En position 1, le flotteur 2 relie la liaison pivot du creux à celle de la crête : la dénivellation entre ses deux liaisons vaut la hauteur des vagues, 60 cm, pour un entraxe de 1 m. L'angle β est mesuré entre la verticale et le flotteur :

$$\begin{aligned}
\cos\beta &= \frac{0{,}60}{1} \\
&= 0{,}60
\end{aligned}$$

$$\boxed{\beta \approx 53{,}1^\circ}$$

Cette valeur correspond au minimum de la courbe de β du DRS5 (environ 53°).

### QC.2
#### Solution
En position 2, le flotteur 2 descend depuis la crête : il fait avec la verticale ascendante l'angle 180° − 53,13° = 126,87° (maximum de la courbe de β, environ 127°). Le débattement est l'écart entre les deux positions :

$$\begin{aligned}
\theta &= 126{,}87^\circ - 53{,}13^\circ \\
&= 73{,}74^\circ
\end{aligned}$$

$$\boxed{\theta \approx 73{,}7^\circ}$$

Autrement dit, le flotteur passe d'une inclinaison de +36,87° à −36,87° par rapport à l'horizontale.

### QC.3
#### Solution
Sur le DRS5, la vitesse de rotation $\omega_{\text{flotteur2/sol}}$ est sinusoïdale : elle est maximale en valeur absolue à **t = 0,25 s et t = 1,25 s**, où **ωMAXI = +4 rad/s** (passage de la position 1 à la position 2), et à **t = 0,75 s**, où **ω = −4 rad/s** (retour vers la position 1).

À ces instants, la courbe de β passe par **βMAXI = 90°**. **La vitesse maximale est atteinte quand le flotteur 2 est horizontal**, à mi-course entre les positions 1 et 2.

### QC.4
#### Solution
D'après le DTS7, le contact entre les deux flotteurs se fait sur le diamètre Ø100 mm de la liaison pivot : le point A est à $R = 50$ mm de l'axe. Dans le mouvement de rotation du flotteur 1 par rapport au flotteur 2 autour de cet axe :

$$\begin{aligned}
V_{A\in 1/2} &= R \times \omega_{1/2} \\
&= 0{,}050 \times 8 \\
&= 0{,}4\ \text{m}\cdot\text{s}^{-1}
\end{aligned}$$

$$\boxed{V_{\text{frottement}} = 0{,}4\ \text{m}\cdot\text{s}^{-1}}$$

C'est cohérent avec la composition du DTS7 : les deux flotteurs tournent en sens opposés à 4 rad/s chacun, d'où 0,05 × 4 + 0,05 × 4 = 0,4 m/s.

### QC.5
#### Solution
La vitesse de frottement maximale, 0,4 m/s, est inférieure à la limite de 1 m/s (marge d'un facteur 2,5). Comme elle a été calculée pour la vitesse de rotation maximale, la condition est vérifiée pendant toute l'oscillation : **la liaison pivot entre les flotteurs résiste à la houle** sans risque d'usure prématurée.

## Bilan

- **Partie 1** : 572 t CO₂eq évitées par an par rapport au mix français ; 43,5 % du lac recouvert (< 50 %) ; 16,6 ha de terres cultivables épargnés ; le parc flottant est le moins impactant (3 + contre 1 +).
- **Partie 2** : $P_c$ = 14,45 MWc ; $P_{C25}$ ≈ 13,3 MWc ≥ 13 MWc ; flux DC BT, AC BT, AC HTA, onduleur DC → AC ; PVGIS : silicium monocristallin, à l'air libre, 8,5 kWc, 11°, 15° ; $E_{an}$ = 10 002,5 kWh ; RA ≈ 6 331, 6 182 et 5 200 kWh/m : 11° optimise la production par mètre de plan d'eau.
- **Partie 3** : pilotis et fond de l'étang, plancher et piliers ; $S$ ≈ 3,27 m², $S_m$ ≈ 3,17 m², $S_{mt}$ ≈ 10,8 ha ; évaporation limitée ; $S_a$ ≈ 1,58 m² ; $h_i$ = 21,5 mm < 150 mm, la structure flotte.
- **Partie 4** : rafale de 33,7 m/s ; $F_v$ ≈ 210 kN ; couple retenu 6 404 N·m, $T_A$ = 47,3 kN, $T_H$ ≈ 46,3 kN : 5 pieux.
- **Partie 5** : flux d'information ; caméra 2 en 172.16.64.10/27 ; quatre équipements sur le LAN (jusqu'à 29), LAN privé et WAN public reliés par le routeur.
- **Partie A** : α ≈ 11,3°, conforme ; quatre forces ; biellette soumise à deux forces opposées de 302 N (20 mm), en compression ; $s$ ≈ 6,8 ≥ 2.
- **Partie B** : PVC et PEHD retenus, PETP écarté ; cinq étapes du cycle de vie ; PEHD choisi (impacts environ deux fois plus faibles que le PVC).
- **Partie C** : β ≈ 53,1° ; θ ≈ 73,7° ; ωMAXI = 4 rad/s pour β = 90° (flotteur horizontal) ; vitesse de frottement 0,4 m/s < 1 m/s, liaison adaptée.

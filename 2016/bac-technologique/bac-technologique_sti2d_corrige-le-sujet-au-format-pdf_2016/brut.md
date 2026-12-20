# Bac technologique STI2D — Corrigé — Le sujet au format pdf 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/49127e39d5820220b9b91e3da9a70c6f5f2b0696#diff-88749ab083a8f2fe73028aa3c993e0eca1a088083a9ac47c7f30af155f00beee) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux de la session 2016, intitulée **Centrale biomasse**, dure 4 heures, a un coefficient 8 et autorise la calculatrice. Elle étudie la centrale de cogénération de Metz.

La partie 1, prévue pour 3 heures, comporte 22 questions sur le bilan environnemental et énergétique, l’approvisionnement en bois, puis la détection et la localisation d’un départ de feu. La partie 2, prévue pour 1 heure, comporte 8 questions sur la structure porteuse et les fondations du groupe turbo-alternateur.

## Partie 1 — Problématique 1 · Impact environnemental et performance énergétique

### Q1.1

#### Solution

Le bois est une ressource renouvelable lorsque les peuplements se renouvellent. Le carbone libéré à la combustion correspond, dans le cycle simplifié décrit par le DT1, au carbone fixé par les arbres au cours de leur croissance. Utiliser du bois à la place d’une énergie fossile évite de mobiliser le carbone de cette dernière et contribue ainsi à la lutte contre l’effet de serre. Une exploitation raisonnée favorise aussi le renouvellement et l’entretien des peuplements, la protection des sols contre l’érosion et la préservation des milieux naturels et de la biodiversité.

Selon le DT1, le bois utilisé ne contient ni chlore ni soufre et des équipements modernes et efficaces limitent les rejets de monoxyde de carbone, d’oxydes d’azote, de composés organiques volatils et de poussières. Le recours à la filière bois évite par ailleurs les risques propres aux hydrocarbures : réchauffement du climat, marées noires et pollutions urbaines.

### Q1.2

#### Solution

Le broyage du bois en plaquettes, leur transport et leur manutention, ainsi que les opérations liées à la combustion des résidus, font partie du bilan réel de la filière. Les broyeurs, les véhicules d’acheminement et les chargeurs constituent notamment des sources d’émissions supplémentaires par rapport au cycle simplifié du carbone du bois. **Un approvisionnement local réduit les distances de transport et donc les émissions associées à l’acheminement.**

### Q1.3

#### Solution

Pour un véhicule, la masse de CO₂ émise sur un an est le produit des émissions par kilomètre par la distance annuelle.

$$m_{\mathrm{véh}}=127\times15\,000\ \mathrm{g}$$

$$m_{\mathrm{véh}}=1{,}905\ \mathrm{t}$$

On divise l’économie de CO₂ par la masse émise par véhicule.

$$N=\frac{57\,000}{1{,}905}$$

$$\boxed{N\approx30\,000\ \mathrm{véhicules}}$$

Cela correspond aux émissions d’environ 30 000 véhicules parcourant chacun 15 000 km pendant un an.

### Q1.4

#### Solution

Les deux principaux polluants cités sont **les particules fines et les oxydes d’azote (NOₓ)**. La centrale traite les fumées avant leur rejet, ce qui réduit les émissions de particules et de NOₓ. D’après le DT1, un tel traitement est systématique dans les chaufferies de forte puissance, alors que les installations individuelles ne disposent généralement pas de ces équipements.

### Q1.5

#### Solution

| Emplacement à compléter dans le DR1 | Réponse |
| --- | --- |
| Flux d’entrée de la chaudière | Bois et plaquettes |
| Organe entraînant l’alternateur | Turbine à vapeur |
| Organe alimentant le chauffage urbain | Échangeur de chaleur |
| Pertes au niveau de la chaudière | Pertes thermiques |
| Pertes au niveau de l’alternateur | Pertes mécaniques |

La chaudière produit la vapeur haute pression qui entraîne la turbine. La turbine fournit le couple moteur à l’alternateur. À la sortie de la turbine, la vapeur basse pression cède de la chaleur à l’eau du réseau urbain dans l’échangeur.

### Q1.6

#### Solution

La puissance enfournée est le produit du débit massique de combustible par son pouvoir calorifique inférieur (PCI). Le débit de 21,72 t/h vaut 21 720 kg/h.

$$P_{\mathrm{abs}}=\dot m\,\mathrm{PCI}$$

$$P_{\mathrm{abs}}=21\,720\times2{,}36\ \mathrm{kW}$$

$P_{\mathrm{abs}}=51\,259{,}2\ \mathrm{kW}$

$\boxed{P_{\mathrm{abs}}\approx51{,}3\ \mathrm{MW}}$

### Q1.7

#### Solution

D’après le DT2, les pertes thermiques du GTA sont de 553 kW et de 74,2 kW. Les auxiliaires consomment 1 085 kW. Avec la puissance enfournée arrondie à 51 300 kW et le rendement chaudière exprimé sous forme décimale, on obtient

$$\eta_{\mathrm{cog}}=\eta_{\mathrm{chaudière}}-\frac{P_{\mathrm{pertes\ GTA}}}{P_{\mathrm{abs}}}-\frac{P_{\mathrm{aux}}}{P_{\mathrm{abs}}}$$

$$\eta_{\mathrm{cog}}=0{,}8778-\frac{553+74{,}2+1\,085}{51\,300}$$

$$\boxed{\eta_{\mathrm{cog}}\approx84{,}4\,\%}$$

### Q1.8

#### Solution

Pour une filière de rendement $\eta$, la puissance de combustible nécessaire à une puissance utile $P_{\mathrm{utile}}$ est

$$P_{\mathrm{comb}}=\frac{P_{\mathrm{utile}}}{\eta}$$

La centrale électrique fournit 9 500 kW avec un rendement de 50 %.

$P_{\mathrm{comb,élec}}=\frac{9\,500}{0{,}50}\ \mathrm{kW}$

$\boxed{P_{\mathrm{comb,élec}}=19\,000\ \mathrm{kW}}$

La chaudière fournit 34 105 kW avec un rendement de 93 %.

$P_{\mathrm{comb,chaleur}}=\frac{34\,105}{0{,}93}\ \mathrm{kW}$

$\boxed{P_{\mathrm{comb,chaleur}}\approx36\,672\ \mathrm{kW}}$

La somme des puissances de départ des deux filières séparées vaut

$$\boxed{P_{\mathrm{comb,sép}}\approx55\,672\ \mathrm{kW}}$$

Le DR1 donne 51 300 kW pour la cogénération aux mêmes puissances utiles, soit **environ 4,37 MW de puissance de combustible économisée**.

### Q1.9

#### Solution

La centrale à bois valorise une ressource renouvelable issue d’une gestion forestière raisonnée. L’approvisionnement local réduit les émissions de transport et l’économie annoncée par rapport au charbon équivaut aux émissions annuelles d’environ 30 000 voitures. Le traitement des fumées limite les rejets de particules fines et de NOₓ. Avec un rendement global d’environ 84,4 %, la cogénération demande 51,3 MW de combustible contre 55,7 MW pour deux filières séparées aux mêmes productions utiles. **La centrale répond donc, dans les conditions étudiées, aux critères environnementaux et énergétiques de l’étude.**

## Partie 1 — Problématique 2 · Approvisionnement en bois

### Q1.10

#### Solution

Le rapport de réduction $r=\frac{1}{30}$ (donné sur la chaîne cinématique) est le quotient de la fréquence de rotation du tambour par celle du moteur. Donc

$$N_{\mathrm{tambour}}=rN_{\mathrm{moteur}}$$

$N_{\mathrm{tambour}}=\frac{1\,470}{30}\ \mathrm{tr/min}$

$\boxed{N_{\mathrm{tambour}}=49\ \mathrm{tr/min}}$

### Q1.11

#### Solution

La vitesse de la bande est la vitesse tangentielle du tambour. Un tour correspond à $2\pi$ radians.

$$\omega_{\mathrm{tambour}}=\frac{2\pi N_{\mathrm{tambour}}}{60}$$

$$v_{\mathrm{bande}}=\omega_{\mathrm{tambour}}R_{\mathrm{tambour}}$$

$$v_{\mathrm{bande}}=\frac{2\pi\times49\times0{,}20}{60}\ \mathrm{m/s}$$

$$\boxed{v_{\mathrm{bande}}\approx1{,}03\ \mathrm{m/s}}$$

L’énoncé prend ensuite 1 m/s pour le calcul du débit.

### Q1.12

#### Solution

On estime la section grisée du DT3 en comptant les carreaux entiers et en additionnant les fractions de carreaux sur le contour. Un carreau de 0,06 m de côté couvre $0{,}0036\ \mathrm{m^2}$. La surface représente environ 12 à 14 carreaux équivalents. On retient donc l’encadrement estimatif

$$\boxed{S\in[0{,}0432\,;\,0{,}0504]\ \mathrm{m^2}}$$

### Q1.13

#### Solution

Le débit volumique est le produit de la section occupée par les plaquettes par la vitesse de la bande, fixée à 1 m/s pour cette question.

$$Q_{\mathrm{bande}}=S\,v_{\mathrm{bande}}$$

Avec les bornes de Q1.12, le débit varie d’environ 0,0432 à 0,0504 m³/s. Une heure contient 3 600 secondes, d’où

$$\boxed{Q_{\mathrm{bande}}\in[155{,}52\,;\,181{,}44]\ \mathrm{m^3/h}}$$

Compte tenu du comptage graphique, on retient un ordre de grandeur de **156 à 181 m³/h**.

### Q1.14

#### Solution

Le chargeur déverse 12 godets par heure à la cadence prescrite.

$$Q_{\mathrm{chargeur}}=9\times\frac{60}{5}\ \mathrm{m^3/h}$$

$$\boxed{Q_{\mathrm{chargeur}}=108\ \mathrm{m^3/h}}$$

Ce débit dépasse de 18 m³/h les besoins de la chaudière, qui sont de 90 m³/h. Même l’estimation basse de la capacité du convoyeur, environ 156 m³/h, est supérieure au débit du chargeur. **Les équipements permettent donc l’approvisionnement au rythme nominal prévu.**

## Partie 1 — Problématique 3 · Surveillance des départs de feu

### Q1.15

#### Solution

**Le spectre 2 correspond au feu carboné.** Il présente un maximum vers 4,3 µm, dans la bande du filtre 2, et deux minima vers 4,1 et 4,5 µm, dans les bandes des filtres 1 et 3. Les trois sorties logiques de détection sont à l’état haut, ce qui active l’alarme par la fonction ET. Dans le spectre 1, les trois conditions ne sont pas simultanément satisfaites, et le rayonnement perturbateur ne déclenche pas l’alarme.

### Q1.16

#### Solution

Les commutateurs 1, 3, 4, 6 et 7 sont sur ON. Dans l’ordre des commutateurs, leurs poids sont 1, 4, 8, 32 et 64.

$$A=1+4+8+32+64$$

$$\boxed{A=109}$$

**L’adresse LON 109 est conforme**, car elle appartient à la plage autorisée, de 5 à 250.

### Q1.17

#### Solution

Le DT7 associe à l’exigence 1.2 « Surveiller le stockage biomasse » une **caméra IP de type dôme**. Son balayage panoramique de 0 à 350° et son zoom optique 18× répondent à l’exigence de visibilité du stockage.

### Q1.18

#### Solution

Le convertisseur fait passer les trames Ethernet entre la **liaison électrique sur paires torsadées (10/100BASE-T)** utilisée en sortie des caméras et la **liaison sur fibre optique (1000BASE-SX)** vers la salle de conduite. Il adapte le signal et le support de transmission.

### Q1.19

#### Solution

Dans la capture, le champ d’adresse IP source suit les 14 octets de l’en-tête Ethernet II et les 12 premiers octets de l’en-tête IPv4. Il commence donc au 27ᵉ octet de la capture, à l’offset hexadécimal `001A`, en l’absence des huit octets de synchronisation. On lit `C8 C8 28 0A`. Les valeurs décimales de ces octets sont 200, 200, 40 et 10. **L’adresse source est donc `200.200.40.10`.**

Le poste de supervision a pour adresse `200.200.40.1/24`. Avec le masque `/24`, soit `255.255.255.0`, la caméra et le poste appartiennent tous deux au réseau `200.200.40.0` et ont des adresses d’hôte différentes. **Le paramétrage IPv4 permet la communication sur ce sous-réseau.**

Le DR2 associe la caméra d’adresse `200.200.40.10` à la **cellule 3**, à entourer.

### Q1.20

#### Solution

Une image de 640 par 480 pixels avec 24 bits par pixel occupe

$$I=640\times480\times24\ \mathrm{bits}$$

$$I=7\,372\,800\ \mathrm{bits}$$

À 30 images par seconde, le débit vidéo brut est

$$D_{\mathrm{brut}}=I\,f_{\mathrm{images}}$$

$$D_{\mathrm{brut}}=221\,184\,000\ \mathrm{bit/s}$$

$$\boxed{D_{\mathrm{brut}}=221{,}184\ \mathrm{Mbit/s}}$$

La liaison 10/100BASE-T plafonne à 100 Mbit/s. **Le flux brut dépasse cette capacité**, même avant d’ajouter les données nécessaires à son transport.

### Q1.21

#### Solution

Le rapport de compression au débit comprimé maximal de 6 Mbit/s est

$$C=\frac{D_{\mathrm{brut}}}{D_{\mathrm{comprimé,max}}}$$

$$C=\frac{221{,}184}{6}$$

$$\boxed{C\approx37}$$

Au débit maximal indiqué, le flux H.264 représente environ un trente-septième du débit brut.

### Q1.22

#### Solution

Le détecteur infrarouge reconnaît la signature d’un feu carboné et produit une alarme. Le réseau LON transmet cette alarme à la salle de conduite, où l’adresse 109 identifie le détecteur. L’opérateur visualise la zone signalée et peut zoomer pour examiner le foyer. Le flux de la caméra IP, comprimé en H.264, rejoint le poste de supervision via Ethernet sur cuivre puis sur fibre optique. Après confirmation par un agent sur place, l’arrosage est déclenché manuellement.

## Partie 2 — Structure porteuse du groupe turbo-alternateur

### Q2.1

#### Solution

La rotation du groupe turbo-alternateur (GTA) impose des sollicitations périodiques. L’amplitude peut devenir importante si leur fréquence est proche d’une fréquence propre de la structure. **La masse de la table en béton armé permet de décaler les fréquences propres** et de réduire le risque de résonance. **Les boîtes à ressorts intercalées entre la table et les têtes des poteaux jouent le rôle d’étouffeurs de vibration (absorbeurs dynamiques) et assurent une isolation vibratoire**, ce qui limite la transmission aux poteaux dans les conditions de fonctionnement prévues.

### Q2.2

#### Solution

Sur la vue en plan, délimiter la bande inférieure par un trait parallèle au grand côté de la dalle, à **2,25 m du bord inférieur**. Prendre l’abscisse $x$ depuis le bord gauche. Tracer les deux limites transversales à mi-longueur des travées de 6,00 m et de 4,50 m. Elles se trouvent à $x=3{,}00\ \mathrm{m}$ et $x=8{,}25\ \mathrm{m}$.

| Poteau | Bande à hachurer sur le DR3 | Cotes |
| --- | --- | --- |
| **P1** | En bleu, du bord gauche à la première limite | **3,00 m × 2,25 m** |
| **P2** | En vert, entre les deux limites | **5,25 m × 2,25 m** |
| P3 | Zone fournie, de la seconde limite au bord droit | 2,25 m × 2,25 m |

La zone de P2 couvre 3,00 m en longueur côté turbine et 2,25 m côté alternateur.

### Q2.3

#### Solution

Pour une bande de largeur $b$, la charge linéique $q_\ell$ se déduit de la charge surfacique $q_s$ par

$$q_\ell=q_s b$$

Ici, la largeur chargée vaut 2,25 m. Pour la travée P1–P2 sous la turbine et la travée P2–P3 sous l’alternateur, on obtient

$q_{\ell,12}=48{,}6\times2{,}25\ \mathrm{kN/m}$

$\boxed{q_{\ell,12}=109{,}35\ \mathrm{kN/m}}$

$q_{\ell,23}=77{,}3\times2{,}25\ \mathrm{kN/m}$

$\boxed{q_{\ell,23}\approx173{,}9\ \mathrm{kN/m}}$

Le diagramme des efforts tranchants du DT11 donne les réactions d’appui par les modules des sauts. Les sauts aux extrémités N1 et N3 valent 247,2 kN et 283,5 kN. En N2, l’effort tranchant passe de +408,9 kN à −499,0 kN.

$$R_{P2}=\lvert-499{,}0-408{,}9\rvert\ \mathrm{kN}$$

Les réactions verticales vers le haut valent donc **247,2 kN en P1, 907,9 kN en P2 et 283,5 kN en P3**.

### Q2.4

#### Solution

Le poteau a une section carrée de 0,70 m de côté. La hauteur en béton vaut 4,60 m, en comptant les 4,30 m et les 0,30 m figurés au DT11.

$$\mathcal{V}_{P2}=0{,}70\times0{,}70\times(4{,}30+0{,}30)\ \mathrm{m^3}$$

$$P_{P2}=\gamma_{\mathrm{béton}}\mathcal{V}_{P2}$$

$P_{P2}=25\times0{,}70\times0{,}70\times4{,}60\ \mathrm{kN}$

$\boxed{P_{P2}=56{,}35\ \mathrm{kN}}$

### Q2.5

#### Solution

La charge verticale transmise à la fondation inclut la charge de tête imposée de 910 kN et le poids du poteau.

$$V_{\mathrm{fond}}=(910+56{,}35)\ \mathrm{kN}$$

$$\boxed{V_{\mathrm{fond}}\approx966{,}4\ \mathrm{kN}}$$

La force horizontale imposée en tête est intégralement transmise à l’encastrement.

$$\boxed{H_{\mathrm{fond}}=136\ \mathrm{kN}}$$

Dans le modèle, les charges verticales sont centrées sur le poteau. Le moment en pied provient de la force horizontale appliquée avec un bras de levier de 4,60 m.

$$M_{\mathrm{fond}}=H_{\mathrm{fond}}h$$

$M_{\mathrm{fond}}=136\times4{,}60\ \mathrm{kN}\cdot\mathrm{m}$

$\boxed{M_{\mathrm{fond}}=625{,}6\ \mathrm{kN}\cdot\mathrm{m}}$

### Q2.6

#### Solution

La semelle de 3 m × 3 m a une aire de 9 m². Sous la charge verticale centrée pondérée de 1 130 kN donnée dans l’énoncé, la pression uniforme est

$$\sigma=\frac{N}{S}$$

$$\sigma=\frac{1\,130}{9}\ \mathrm{kN/m^2}$$

$$\boxed{\sigma\approx0{,}126\ \mathrm{MPa}}$$

Cette valeur est inférieure à la portance de 0,15 MPa. **La semelle de 3 m × 3 m suffit donc pour la charge verticale centrée seule.**

### Q2.7

#### Solution

Le moment d’encastrement déséquilibre la répartition des pressions sous la semelle. On compare la contrainte maximale lue sur chaque diagramme du DT11 à la portance admissible de 0,15 MPa.

| Semelle | Contrainte maximale au sol | Vérification |
| --- | --- | --- |
| 3 m × 3 m | 0,264 MPa | Supérieure au seuil |
| 4 m × 4 m | 0,133 MPa | Inférieure au seuil |

**Il faut choisir la semelle de 4 m × 4 m.**

### Q2.8

#### Solution

La rotation du GTA génère des vibrations qui peuvent amplifier les oscillations de la structure porteuse. Une table massive en béton armé permet de décaler ses fréquences propres. Les boîtes à ressorts limitent la transmission des vibrations aux poteaux. Dans le modèle de calcul, l’effort horizontal de tête crée un moment en pied, ce qui concentre la pression vers un bord de la semelle. **La semelle de 4 m × 4 m permet de respecter la portance sous les charges combinées étudiées.**

## Bilan

La centrale produit simultanément chaleur et électricité avec un rendement calculé de 84,4 %. Aux puissances utiles du DR1, elle requiert environ 4,37 MW de combustible de moins que les deux filières séparées. Le chargeur et le convoyeur satisfont le besoin nominal de la chaudière. La détection infrarouge et la vidéosurveillance permettent de localiser puis de vérifier un départ de feu. Pour le GTA, la semelle de 4 m × 4 m vérifie le critère de portance avec la répartition de pression sous charges combinées.

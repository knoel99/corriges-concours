# Bac technologique STI2D — Bac STI2D 2026 - SIN - Centre Hospitalier Sens - Métropole Réunion Mayotte 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a9686114436991ea9080ab5d7063a61b0b22424#diff-38f66577326594744eafd41e6dce9bdbd52a464d254b28fe66d01a3f070855ca) |

## Présentation du sujet

L’épreuve du 17 juin 2026 dure **3 h 30** et comporte **37 questions**. Elle étudie l’extension du centre hospitalier de Sens, site Michel Russin. Les parties sont indépendantes et se traitent sur des copies distinctes. Les documents réponses doivent être rendus avec la copie.

- **Partie commune, 14 points en 2 h 30 indicatives** — Trajectoires d’approche, acoustique et développement durable, puis balisage, énergie annuelle, décodage FSK et chaîne de puissance de l’Hélilock.
- **Partie spécifique SIN, 6 points en 1 h indicative** — Choix d’une technologie RFID, durée et débit d’une trame série, câblage, diagramme de blocs internes et habilitation d’un badge.

Dans le temps imparti, les bilans d’énergie et le comptage des bits s’abordent directement à l’aide des données. Prévoir du temps pour les DR2 et DRS3, car une erreur de découpage du chronogramme se reporte sur les conversions suivantes. Chercher chaque question, consulter l’indication en cas de blocage, puis reprendre le calcul avant de lire la solution.

## Partie 1 — Quelle trajectoire doit suivre l’hélicoptère pour limiter les nuisances sonores causées aux riverains ?

Cette partie mobilise les trois piliers du développement durable, les cas d’utilisation et la lecture d’une échelle acoustique. Le décibel est une unité logarithmique. Pour choisir un itinéraire, on considère aussi où le bruit est produit et qui y est exposé.

### Q1.1

> [!INDICATION]
> Choisir dans la charte une action qui préserve les ressources, une qui améliore la situation des personnes et une qui agit sur les coûts dans la durée.

#### Solution

- **Environnemental** — Le tri des déchets du chantier favorise leur valorisation.
- **Social** — L’accessibilité des nouveaux locaux facilite l’accueil des usagers.
- **Économique** — Le choix de matériaux durables réduit les coûts de remplacement au cours de la vie du bâtiment.

Une même mesure peut répondre à plusieurs objectifs. Réduire les consommations d’électricité préserve les ressources et allège les dépenses. Ici, chaque exemple illustre un effet précis.

### Q1.2

> [!INDICATION]
> Formuler le service rendu en précisant les bénéficiaires et la situation qui justifie l’hélistation.

> [!INDICATION]
> Dans le DR1, partir de l’ovale relié au patient, puis suivre les liens vers l’accès sécurisé et la stabilité.

#### Solution

Le besoin est de **permettre la prise en charge rapide et sûre des patients en urgence par hélicoptère**, en assurant leur arrivée ou leur transfert sur le site hospitalier.

Dans le DR1, placer **n° 2 « Accueillir les patients »** en haut à gauche, dans l’ovale relié au patient. Placer **n° 1 « Assurer le service médical d’urgence »** dans le grand ovale central et **n° 3 « Assurer la sécurité »** dans l’ovale inférieur, relié notamment à « Garantir la stabilité ».

> [!METHODE]
> Formuler un cas d’utilisation par un verbe et son complément. Pour placer un cas dans le diagramme, utiliser son association à un acteur ou les autres services auxquels il est relié.

### Q1.3

> [!INDICATION]
> Repérer la grandeur mesurée dans la mise en situation et relier cette grandeur aux phases du vol proches du bâtiment.

#### Solution

L’hélistation occasionne une **nuisance sonore** due principalement au rotor et à la motorisation de l’hélicoptère, notamment pendant l’approche et le décollage.

### Q1.4

> [!INDICATION]
> Comparer à la fois les niveaux du DT1 et les zones survolées. Examiner en particulier les lieux où les personnes sont sensibles au bruit.

#### Solution

| Trajectoire | Niveau du DT1 | Population ou zone exposée |
| --- | ---: | --- |
| A | 81 dB | École et maison de retraite, environ 330 personnes sensibles |
| B | 79 dB | Quartier résidentiel dense, environ 500 habitations |
| C | 75 dB | Zone commerciale, avec une école à proximité relative |

**La trajectoire C est à retenir.** Elle présente le niveau sonore le plus faible et évite le survol direct des habitations, de l’école et de la maison de retraite. Son trajet est légèrement plus long.

> [!PIEGE]
> Les deux données de population sont exprimées différemment dans le DT1. Les 330 concernent des personnes sensibles et les 500 des habitations. Le choix se justifie en combinant le niveau sonore avec la nature de la zone exposée.

### Q1.5

> [!INDICATION]
> Placer la mesure entre les deux repères voisins du DT2 et lire la classe correspondante à droite de l’échelle.

#### Solution

À **65 dB**, le DT2 situe l’exposition dans la zone **« fatigue »**, sous la zone de haut risque indiquée à partir de 85 dB. Les passages peuvent donc fatiguer les riverains et gêner leur repos, en particulier la nuit. L’effet dépend aussi de la durée et de la répétition de l’exposition.

## Partie 2 — Comment la sécurité des usagers de la plateforme de l’héliport est-elle assurée tout en réduisant son impact énergétique ?

Les premières questions associent l’implantation des feux à une exigence de sécurité. Pour le bilan énergétique, le produit d’une puissance en kW par une durée en heures donne une énergie en kWh. Ramener les deux modes de fonctionnement à la même durée d’étude permet de comparer leurs consommations.

### Q2.1

> [!INDICATION]
> Dans le DT3, repérer ce que le pilote doit distinguer sur la surface et ce qui matérialise la périphérie de l’aire.

#### Solution

Les **projecteurs à LED** éclairent l’aire de prise de contact et d’envol. Ils permettent au pilote d’apprécier l’état de la surface et de repérer un obstacle ou un dépôt, sans être ébloui. Les **balises vertes fixes omnidirectionnelles** délimitent la zone d’atterrissage et de décollage.

### Q2.2

> [!INDICATION]
> Calculer la longueur du contour à partir du rayon. Compter aussi l’intervalle entre la dernière balise et la première.

> [!INDICATION]
> Utiliser l’espacement maximal pour obtenir un nombre minimal d’intervalles, puis choisir le sens de l’arrondi.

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

> [!METHODE]
> Sur le cercle, la somme des longueurs de tous les intervalles égale le périmètre. En arrondissant l’effectif vers le haut, on garde une longueur moyenne compatible avec la limite lorsque la répartition est régulière.

### Q2.3

> [!INDICATION]
> Vérifier les deux types de feux. Pour les balises, partir du périmètre de la Q2.2 et calculer l’espacement pour l’effectif installé.

#### Solution

Avec 26 balises régulièrement réparties, l’intervalle $d$ vaut

$$
d = \frac{L}{26}
$$

$$
d \simeq 2{,}37\ \mathrm{m}
$$

Les **26 balises** permettent donc de respecter l’intervalle maximal de 3 m, et les **6 projecteurs** atteignent le minimum du DT3. L’installation est conforme aux critères étudiés avec cette répartition des balises.

> [!METHODE]
> Pour vérifier un plan réel, contrôler la distance entre chaque paire de balises consécutives. Une répartition irrégulière peut laisser localement un intervalle plus long que la moyenne.

### Q2.4

> [!INDICATION]
> Additionner les puissances absorbées des deux groupes de feux. Transformer le temps de fonctionnement par nuit en durée annuelle avant de calculer l’énergie.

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

Le temps d’allumage annuel vaut 2 920 h.

### Q2.5

> [!INDICATION]
> Reprendre la puissance installée, puis lui appliquer la fraction de puissance du mode piloté. Utiliser ensuite la durée correspondant à ce mode.

#### Solution

À 25 % de la pleine puissance en moyenne, la puissance absorbée vaut 132,5 W. En notant $t_{25}$ la durée de fonctionnement par nuit,

$$
E_{25} = 0{,}25\,P_{\max}t_{25}N_{\mathrm j}
$$

Pour 3 h par nuit pendant 365 nuits,

$$
\boxed{E_{25} \simeq 145{,}1\ \mathrm{kWh}}
$$

Dans ce mode, l’installation fonctionne 1 095 h sur l’année.

### Q2.6

> [!INDICATION]
> Calculer en kWh l’écart entre les deux consommations, puis appliquer le prix du kWh à cet écart.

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

> [!METHODE]
> Conserver les valeurs non arrondies de consommation jusqu’au calcul du coût. Arrondir le montant au centime à la fin.

### Q2.7

> [!INDICATION]
> Reprendre la fonction de chaque type de feu et les deux facteurs qui changent entre le scénario classique et le scénario piloté.

#### Solution

Les balises délimitent l’aire et les projecteurs rendent sa surface visible au pilote. **Le pilotage à distance permet d’allumer et d’ajuster l’éclairage selon les besoins**, tout en réduisant la durée d’allumage et la puissance moyenne. Dans le scénario étudié, la consommation annuelle de l’éclairage baisse d’environ **91 %**.

Pour retrouver la baisse relative, on peut diviser l’énergie du mode piloté par celle du mode classique. La puissance nominale et le nombre de nuits se simplifient.

$$
\frac{E_{25}}{E_{100}} = 0{,}25\times\frac{3}{8}
$$

Le mode piloté consomme donc environ 9,4 % de l’énergie du mode classique. Le facteur 0,25 décrit une moyenne de puissance en fonctionnement, compatible avec des réglages différents selon les besoins.

## Partie 3 — Comment identifier l’hélicoptère pour lui permettre d’accéder à l’hélistation en toute sécurité ?

En modulation FSK, le signal change de fréquence selon le bit transmis. Le cadrage identifie le début et la fin d’un octet. Une fois l’octet reconstitué, son écriture hexadécimale sert d’entrée dans la table ASCII.

### Q3.1

> [!INDICATION]
> Sur chaque intervalle du DR2, compter approximativement les oscillations. Associer les deux fréquences aux valeurs logiques avec le DT6.

> [!INDICATION]
> Repérer les bits de départ et d’arrêt de chacun des deux groupes pour vérifier le découpage.

#### Solution

Dans le DT6, la fréquence de **29 kHz** code le bit **0** et celle de **9 kHz** code le bit **1**. En lisant les intervalles du DR2 de gauche à droite, on obtient

| Trame | Start | b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7 | Stop |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Premier octet transmis | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 |
| Second octet transmis | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |

> [!METHODE]
> Deux intervalles de même durée se comparent au nombre de périodes visibles. Un signal qui oscille plusieurs fois dans la case appartient à la fréquence haute.

### Q3.2

> [!INDICATION]
> Enlever les bits d’encadrement, puis comparer la position du bit de poids faible dans la transmission et dans l’écriture habituelle d’un octet.

#### Solution

On retire les bits de début et de fin et on écrit les bits du poids fort au poids faible, dans l’ordre b7 à b0. Dans le DR3, reporter **`01001000`** pour l’octet 1 et **`01000001`** pour l’octet 2.

Dans le premier groupe, seuls b3 et b6 valent 1. Les deux 1 se placent donc aux positions de poids 8 et 64 lorsque l’octet est écrit du poids fort au poids faible.

### Q3.3

> [!INDICATION]
> Former deux groupes de quatre bits par octet. Une fois l’hexadécimal obtenu, chercher le caractère dans le DT7 et vérifier la position des cases à remplir sur le DR4.

#### Solution

| Octet binaire par groupes de quatre bits | Hexadécimal | ASCII (DT7) |
| --- | --- | --- |
| `0100 1000` | `48` | H |
| `0100 0001` | `41` | A |

Dans les quatre cases hexadécimales du DR4, reporter **4, 8, 4, 1** dans cet ordre. Les cases libres entre « F- » et « GE » donnent l’immatriculation **F-HAGE**.

> [!METHODE]
> Quatre bits codent un chiffre hexadécimal. Pour vérifier le premier octet, la valeur du groupe de gauche compte en multiples de 16 et celle du groupe de droite en unités.

### Q3.4

> [!INDICATION]
> Repérer le code de nationalité et la lettre qui détermine la catégorie. Confronter cette catégorie et la condition d’habilitation aux indications du DT5.

#### Solution

Le préfixe « F- » indique une immatriculation française. Le préfixe complet **F-H** classe l’appareil parmi les **aéronefs civils certifiés** selon le DT5. L’hélicoptère appartient donc à une catégorie admise par le sujet. Le DT5 réserve toutefois l’héliport aux hélicoptères de la sécurité civile et de la gendarmerie. Le préfixe ne précise pas à quel service appartient F-HAGE. **L’autorisation d’atterrir reste donc à confirmer** lors de l’authentification de l’appareil.

## Partie 4 — La batterie du système Hélilock est-elle suffisamment dimensionnée ?

Suivre le transfert d’énergie depuis la batterie jusqu’aux mors permet de situer la vitesse, le couple et les puissances du DR5. Le rendement d’un bloc rapporte sa puissance utile en sortie à sa puissance absorbée en entrée. Sur un même intervalle de fonctionnement, la même définition s’applique aux énergies.

### Q4.1

> [!INDICATION]
> Suivre le trajet de l’énergie sur le DR5. Associer chaque bloc vide à un verbe décrivant ce qu’il fait à l’énergie.

#### Solution

Dans le DR5, en suivant le flux depuis la batterie, inscrire **Alimenter / Stocker**, **Distribuer**, puis **Convertir**. Le quatrième bloc porte déjà la fonction **Transmettre**.

### Q4.2

> [!INDICATION]
> Repérer l’organe qui produit la rotation et celui qui transforme cette rotation en déplacement des mors.

#### Solution

| Fonction | Solution technique |
| --- | --- |
| Alimenter / Stocker | Batterie 24 V |
| Distribuer | Carte de commande |
| Convertir | Moteur électrique |
| Transmettre | Ensemble vis trapézoïdale et écrou qui entraîne les mors |

### Q4.3

> [!INDICATION]
> Observer où sont indiqués le couple et la vitesse angulaire, puis suivre le mouvement des mors à la sortie du système vis–écrou.

#### Solution

| Liaison dans le DR5 | Nature du flux d’énergie |
| --- | --- |
| Batterie → carte de commande | Électrique |
| Carte de commande → moteur | Électrique |
| Moteur → système vis–écrou | Mécanique de rotation, caractérisée par le couple et la vitesse angulaire |
| Système vis–écrou → mors | Mécanique de translation, caractérisée par l’effort et la vitesse linéaire |

Les deux cases à compléter sont **énergie électrique** en sortie de batterie et **énergie mécanique de rotation** en sortie de moteur.

En rotation, le couple et la vitesse angulaire servent à calculer la puissance. En translation, leurs rôles sont tenus par l’effort et la vitesse linéaire. La vis et son écrou relient ces deux formes de mouvement.

### Q4.4

> [!INDICATION]
> Pour chaque tour de vis, l’écrou se déplace d’un pas par rapport à la vis. Isoler la vitesse angulaire dans l’expression de la vitesse linéaire donnée par le sujet.

#### Solution

En isolant la vitesse angulaire dans la relation de la vis, on obtient

$$
\omega_2 = \frac{2\pi v}{p}
$$

Pour une vitesse linéaire de 0,01 m·s⁻¹ et un pas de 0,004 m,

$$
\boxed{\omega_2 \simeq 15{,}7\ \mathrm{rad\,s^{-1}}}
$$

> [!PIEGE]
> Le quotient de la vitesse linéaire par le pas donne des tours par seconde. Le facteur $2\pi$ convertit les tours en radians.

### Q4.5

> [!INDICATION]
> Identifier les deux grandeurs mécaniques de la liaison en rotation et utiliser les unités du Système international.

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

> [!INDICATION]
> Repérer la puissance qui entre dans le bloc de transmission et celle qui en sort. Le rendement est un quotient entre ces deux puissances.

#### Solution

Pour la transmission vis–écrou, le rendement est le rapport de la puissance en sortie à la puissance en entrée.

$$
\eta_3 = \frac{P_3}{P_2}
$$

Avec 40 W en sortie et environ 115 W en entrée,

$$
\boxed{\eta_3 \simeq 0{,}35}
$$

Le rendement est sans unité. La valeur 0,35 signifie qu’environ 35 % de la puissance mécanique entrant dans la transmission est disponible en sortie.

### Q4.7

> [!INDICATION]
> Écrire le rendement de chaque bloc comme un rapport de puissances. Observer les puissances communes à deux blocs voisins.

#### Solution

Les trois étages sont en série. Le rendement global est le produit de leurs rendements.

$$
\eta = \eta_1\eta_2\eta_3
$$

Avec les rendements respectifs de 0,95, 0,90 et 0,35, on obtient

$$
\boxed{\eta \simeq 0{,}30}
$$

En notant $P_{\mathrm{bat}}$ la puissance à la sortie de la batterie, les rapports s’écrivent

$$
\eta = \frac{P_1}{P_{\mathrm{bat}}}\frac{P_2}{P_1}\frac{P_3}{P_2}
$$

Les puissances intermédiaires se simplifient et il reste le rapport de la puissance aux mors à celle fournie par la batterie.

### Q4.8

> [!INDICATION]
> Établir d’abord le besoin total du système pour vingt cycles. Remonter ensuite à l’énergie prélevée dans les batteries à l’aide du rendement.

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

> [!METHODE]
> Indiquer le point où chaque énergie est comptée. Avec un rendement inférieur à 1, l’énergie à prévoir au départ des batteries est plus grande que l’énergie utile aux mors.

### Q4.9

> [!INDICATION]
> Diviser l’énergie que doivent fournir les batteries par l’énergie disponible dans une batterie. Choisir un nombre entier qui garantit le besoin.

#### Solution

Chaque batterie contient 960 Wh. Le nombre $N$ de batteries doit satisfaire

$$
N \ge \frac{E_{20\,\mathrm{cycles}}}{E_{\mathrm{batt}}}
$$

Pour 4 000 Wh, le quotient vaut environ 4,17. Il faut donc **au moins 5 batteries**. Les 6 batteries installées fournissent une capacité nominale totale de **5 760 Wh**, suffisante pour les 20 cycles selon le bilan du sujet.

Cinq batteries totalisent 4 800 Wh et quatre batteries totalisent 3 840 Wh. La comparaison de ces deux capacités avec les 4 000 Wh requis confirme le minimum.

Si les 60 Wh « consommés » par cycle sont déjà mesurés à la sortie des batteries, les pertes sont incluses. Les 20 cycles nécessitent alors directement **1 200 Wh**. Le quotient $1\,200/960 = 1{,}25$ donne dans ce cas un minimum de **2 batteries**.

## Partie A — Comment valider le choix des badges RFID ?

Le badge communique par radio avec le lecteur. Le relevé à l’oscilloscope concerne ensuite la liaison série du lecteur vers le microcontrôleur. Pour calculer le débit sur cette liaison, le nombre de bits doit inclure toutes les données de la trame et le cadrage de chacune.

### QA.1

> [!INDICATION]
> Relever dans le DTS1 le matériau des montants, puis chercher dans le DTS2 une technologie adaptée à cette implantation et à l’achat de nombreux badges.

#### Solution

Le **badge passif basse fréquence à 125 kHz** est le plus adapté. Sa portée convient à la présentation du badge à proximité du lecteur. Le DTS2 indique une très bonne aptitude à fonctionner près de surfaces métalliques, ce qui convient aux montants en inox du DTS1. Le coût de **0,20 à 0,50 € par badge** répond à la contrainte de prix pour un parc important.

Les badges actifs sont conçus pour des distances bien supérieures et coûtent de 15 à 30 € pièce dans le comparatif. Le badge passif répond à une lecture par présentation volontaire à courte distance, avec un coût unitaire adapté à la diffusion de nombreux exemplaires.

### QA.2

> [!INDICATION]
> Compter toutes les positions de gauche à droite dans le DTS3, depuis le départ jusqu’à la fin de l’encadrement.

#### Solution

Le DTS3 prévoit un bit de départ, huit bits de données et deux bits d’arrêt par donnée transmise.

$$
n_{\mathrm b} = 1 + 8 + 2
$$

Il faut **11 bits transmis par donnée**.

Le bit de départ donne le repère de synchronisation. Les deux bits d’arrêt terminent le groupe à l’état haut. Le récepteur extrait un octet utile de ces onze positions.

### QA.3

> [!INDICATION]
> Lister les champs du DTS4. Le début, la somme de contrôle et la fin occupent aussi des positions dans la trame.

#### Solution

La trame du DTS4 comporte un marqueur de début STX, dix données d’identification, deux données de somme de contrôle et un marqueur de fin. Elle contient donc **14 données transmises**.

Le total inclut les champs de délimitation et de contrôle.

$$
n_{\mathrm d} = 1 + 10 + 2 + 1
$$

### QA.4

> [!INDICATION]
> Combiner le nombre de données d’une trame et le nombre de bits envoyés pour une donnée.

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

> [!INDICATION]
> Compter les carreaux horizontaux entre les pointillés qui délimitent la flèche sur l’oscillogramme. Comparer la durée trouvée au maximum du DTS5.

#### Solution

La flèche sur le relevé couvre environ 6,5 carreaux horizontaux. Pour $n_{\mathrm{div}}$ carreaux et une base de temps $t_{\mathrm{div}}$ de 2,5 ms par carreau,

$$
T_{\mathrm{trame}} = n_{\mathrm{div}}t_{\mathrm{div}}
$$

$$
T_{\mathrm{trame}} \simeq 16{,}3\ \mathrm{ms}
$$

Cette durée est inférieure au maximum de 20 ms fixé par l’exigence 2.2.2 du DTS5. **Le transfert de la trame est conforme.**

Pour transporter 154 bits dans le temps imposé, il faut au minimum 7 700 bit·s⁻¹. La mesure de durée suffit à répondre à la question. Ce débit minimal donne également un repère pour la Q A.6.

### QA.6

> [!INDICATION]
> Convertir la durée de la Q A.5 en secondes, puis utiliser le nombre de bits trouvé en Q A.4. Comparer le débit obtenu aux réglages proposés.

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

À 9 600 bauds, la durée théorique de 154 bits est de 16,0 ms environ. L’écart avec la lecture de la flèche est compatible avec la résolution du graphique.

### QA.7

> [!INDICATION]
> Associer à chaque critère la donnée qui permet de l’évaluer. Utiliser le montage du lecteur, le prix, la portée du badge et la durée mesurée sur la liaison série.

#### Solution

Le **badge passif LF est adapté** au contrôle d’accès de proximité, au grand nombre de badges et au montage sur des montants en inox. Le DTS2 indique aussi que l’eau et le corps humain n’atténuent pas le signal pour cette technologie. Le transfert série mesuré respecte les 20 ms du DTS5. Le DTS2 annonce une portée de **0 à 50 cm** pour cette famille. La limite de **10 cm** du DTS5 se situe dans cette plage. Le choix est donc validé sous réserve de vérifier que le lecteur installé ne détecte pas le badge au-delà de 10 cm.

> [!PIEGE]
> Le taux de transfert d’environ 200 bit·s⁻¹ du DTS2 caractérise ici la technologie radio du badge. Les 9 600 bauds sont mesurés sur la liaison série du lecteur. La comparaison au délai de trame porte sur cette seconde liaison.

## Partie B — Comment réaliser le contrôle d’accès à la plateforme de l’hélistation ?

Un diagramme de blocs internes, ou IBD, indique les composants et les échanges entre leurs ports. Ici, l’identification part du badge et l’autorisation dépend des droits associés au numéro dans le système de l’hôpital.

### QB.1

> [!INDICATION]
> Pour chaque constante de broche dans le pseudocode, relever le numéro à raccorder au signal de même nom sur l’interface RFID.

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

> [!METHODE]
> Suivre l’affectation donnée dans le pseudocode. Le trait part de la broche numérique indiquée et rejoint la borne de l’interface portant le nom correspondant, y compris la borne marquée SDA.

### QB.2

> [!INDICATION]
> Suivre le signal depuis le badge jusqu’au bloc de traitement. Pour les blocs restants, s’appuyer sur le serveur et sur la nature de la sortie visuelle.

> [!INDICATION]
> Pour chaque liaison pointillée, regarder ses deux extrémités. Se demander si elle transporte une commande à deux états, une grandeur variable ou des données selon un protocole nommé.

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

Dans cet IBD, le module Ethernet porte l’échange avec le serveur et utilise le bus SPI avec le microcontrôleur. Les boutons et les voyants sont modélisés par des états logiques. L’entrée du haut-parleur correspond à la grandeur variable qui produit le signal sonore.

### QB.3

> [!INDICATION]
> Délimiter les trois groupes dans le chronogramme. Pour chacun, identifier les huit positions utiles et les lire dans l’ordre des poids utilisé pour le tableau.

#### Solution

Sur le chronogramme du DRS3, chaque groupe comprend un bit de départ à 0 puis les bits utiles b0 à b7 et deux bits d’arrêt à 1. On lit les huit bits utiles, puis on les écrit en commençant par b7 pour remplir le tableau.

| Donnée | Chronogramme (départ, b0 à b7, arrêts) | Octet à reporter (b7 à b0) |
| --- | --- | --- |
| 8 | `0 11101100 11` | **`00110111`** |
| 9 | `0 00100010 11` | **`01000100`** |
| 10 | `0 00011100 11` | **`00111000`** |

Par exemple, la donnée 8 se lit `0 | 11101100 | 11` en distinguant départ, bits utiles et arrêt. Ce sont les huit bits du milieu que l’on recopie en inversant leur ordre.

### QB.4

> [!INDICATION]
> Déterminer les deux chiffres hexadécimaux de chaque octet. Compter les cases ASCII vides du DRS3 et les compléter dans le même ordre.

#### Solution

Les trois octets de la Q B.3 se convertissent par groupes de quatre bits.

| Donnée | Binaire par groupes de quatre bits | Hexadécimal | ASCII |
| --- | --- | --- | --- |
| 8 | `0011 0111` | `37` | **7** |
| 9 | `0100 0100` | `44` | **D** |
| 10 | `0011 1000` | `38` | **8** |

Les trois caractères manquants du DRS3 sont **7, D et 8**, dans cet ordre.

> [!PIEGE]
> Le code hexadécimal `37` correspond à un seul caractère ASCII, le chiffre « 7 ». Le tableau du DRS3 distingue l’écriture du code sur deux chiffres et le caractère décodé.

### QB.5

> [!INDICATION]
> Comparer le numéro complet du badge aux deux bornes de l’intervalle donné par le DTS5 pour l’accès à l’héliport.

#### Solution

Le numéro **13 977 560** est compris entre **13 959 168** et **14 024 703**. D’après l’exigence 2.4.2 du DTS5, c’est un **badge de niveau 2**, habilité à accéder à l’ascenseur et à la plateforme de l’héliport. Le système applique ce droit au badge reconnu dans la base de données.

Le numéro décimal 13 977 560 s’écrit `D547D8` en hexadécimal, ce qui confirme les derniers caractères relevés. Pour vérifier l’habilitation, la comparaison s’effectue sur le numéro entier dans la même base que les bornes.

## Bilan

- **Balisage et énergie** — Compter les intervalles sur un contour fermé, puis raisonner sur le plus grand espacement. Exprimer la puissance en kW et la durée en heures pour obtenir la consommation en kWh.
- **Chaîne de puissance** — Associer les grandeurs à leur emplacement dans la chaîne. Multiplier les rendements des étages en série et diviser l’énergie utile par le rendement global pour dimensionner la batterie.
- **Transmission série** — Compter les bits de cadrage dans le calcul de débit. Pour la conversion en hexadécimal et en ASCII, isoler les bits utiles et remettre le poids fort à gauche.
- **Contrôle d’accès** — Distinguer la portée radio du badge et le débit série du lecteur. Pour une autorisation, comparer l’identifiant entier au critère d’habilitation du système.

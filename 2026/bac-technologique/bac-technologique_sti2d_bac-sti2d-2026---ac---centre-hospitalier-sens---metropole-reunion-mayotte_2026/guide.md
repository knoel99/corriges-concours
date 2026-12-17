# Bac technologique STI2D — Bac STI2D 2026 - AC - Centre Hospitalier Sens - Métropole Réunion Mayotte 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/922a1974bdb70b94029a6f913d1a97701bf6c886#diff-a1875518302eb586d519a11a01f9897f7309962f46a3970991f8410c46e00675) |

## Présentation du sujet

L’extension du centre hospitalier de Sens comprend une hélistation en toiture destinée aux transferts sanitaires urgents. L’épreuve dure 3 h 30 et autorise la calculatrice dans les conditions de la page de garde. Les deux parties sont indépendantes et se traitent sur des copies distinctes.

- La **partie commune** vaut 14 points et prévoit 2 h 30. Les documents conduisent du choix d’une trajectoire peu bruyante à l’étude du balisage, de l’identification de l’appareil et de son immobilisation par le système Hélilock.
- L’**enseignement spécifique Architecture et construction** vaut 6 points et prévoit 1 h. La première étude exploite les résultats d’une simulation de poutre. La seconde calcule la puissance thermique de dégivrage et vérifie le choix d’une pompe.

Les bilans énergétiques, les charges de la poutre et le débit d’eau s’appuient sur des relations courtes. Réserver du temps à la lecture du signal et aux reports sur les documents réponses. Dans ces questions, repérer les axes, les unités et les cases du document avant de calculer. Les schémas et courbes sont lus dans le PDF de l’épreuve.

## Partie 1 — Quelle trajectoire doit suivre l’hélicoptère pour limiter les nuisances sonores causées aux riverains ?

**Rappel de cours.** Les trois piliers du développement durable portent sur l’environnement, les effets sociaux et la viabilité économique. Un diagramme de cas d’utilisation associe au système les services attendus et les acteurs extérieurs qui interagissent avec lui.

### Q1.1

> [!INDICATION]
> Relever trois engagements de la charte du chantier. Pour chacun, identifier le bénéfice concret et le rattacher au pilier correspondant.

#### Solution

- **Environnemental** — Le chantier prévoit de trier les déchets pour faciliter leur valorisation et limiter les déchets résiduels.
- **Social** — L’accessibilité pour les usagers améliore les conditions d’accès aux services de soins de l’hôpital.
- **Économique** — Le choix de matériaux durables permet de réduire les besoins de remplacement et les coûts qui en découlent sur la durée d’usage.

> [!METHODE]
> Justifier un pilier en associant chaque mesure à un effet. Le même choix de matériau peut avoir plusieurs effets. Ici, la durée d’usage justifie le volet économique.

### Q1.2

> [!INDICATION]
> Partir de l’usager auquel le projet rend service et de la raison pour laquelle il doit être transporté rapidement.

> [!INDICATION]
> Dans le DR1, regarder à quel acteur l’ovale du haut est relié. Puis identifier le service central et le cas associé à la stabilité de l’appareil.

#### Solution

Le besoin fondamental est **d’assurer un transfert héliporté rapide et sûr des patients en urgence vitale vers ou depuis le centre hospitalier**. L’aire doit pour cela accueillir les hélicoptères de secours. Les trois numéros se replacent ainsi dans le DR1.

| Emplacement | Numéro et cas d’utilisation | Repère dans le diagramme |
|---|---|---|
| Ovale supérieur gauche | **2 — Accueillir les patients** | Il est relié à l’acteur « Patient ». |
| Grand ovale central | **1 — Assurer le service médical d’urgence** | C’est le service d’ensemble auquel concourent l’accueil des patients et la sécurité. |
| Ovale inférieur, au-dessus de l’accès et de la stabilité | **3 — Assurer la sécurité** | Il est relié au personnel hospitalier, au pilote ou à l’équipage et au bâtiment. |

### Q1.3

> [!INDICATION]
> Relire l’intitulé de la partie et identifier ce que subissent les riverains lors du passage de l’appareil.

#### Solution

La nuisance étudiée est **le bruit** causé par les rotors et la motorisation. Elle se manifeste pendant le survol et les manœuvres proches de la plateforme, à l’approche, à l’atterrissage et au décollage. Des rotations peuvent aussi avoir lieu la nuit.

### Q1.4

> [!INDICATION]
> Comparer les niveaux du DT1, puis examiner qui est exposé pour chaque trajet. Prendre en compte les usages des zones survolées et les horaires.

#### Solution

- **A, 81 dB.** La trajectoire évite la zone résidentielle et l’approche est dégagée. Elle passe cependant au-dessus de l’école et de la maison de retraite, qui regroupent environ 330 personnes sensibles.
- **B, 79 dB.** Le vol est plus direct et plus court. Le survol concerne environ 500 habitations et peut être particulièrement gênant en soirée et la nuit.
- **C, 75 dB.** La trajectoire survole principalement la zone commerciale et évite le survol direct des secteurs sensibles. Le détour et la proximité relative de l’école sont les inconvénients relevés par le DT1. Le trajet est aligné avec le vent dominant.

**On retient la trajectoire C.** Elle combine le niveau sonore le plus bas du tableau avec une exposition moindre des secteurs résidentiels et des établissements sensibles.

### Q1.5

> [!INDICATION]
> Placer la valeur mesurée entre les deux graduations voisines du DT2 et lire la catégorie indiquée à droite.

#### Solution

La valeur relevée de $65\,\mathrm{dB}$ se situe entre les graduations 60 et 70 dB, dans la zone **« fatigue »** du DT2. Les passages répétés peuvent occasionner de la gêne et de la fatigue. Les rotations nocturnes peuvent aussi troubler le sommeil. Le DT2 place le début de sa zone de haut risque à $85\,\mathrm{dB}$. Les effets sur les riverains dépendent aussi de la durée et de la répétition de l’exposition.

> [!PIEGE]
> Pour cette réponse, partir de la mesure de Q1.5 chez les riverains. Le niveau de Q1.4 sert à comparer les trajectoires dans les conditions du DT1.

## Partie 2 — Comment la sécurité des usagers de la plateforme de l’héliport est assurée tout en réduisant son impact énergétique ?

**Rappel de cours.** Pour une puissance constante ou moyenne sur une durée donnée, l’énergie se calcule par $E=Pt$. Une puissance en kilowatts multipliée par un temps en heures donne une énergie en kilowattheures. Les puissances des appareils qui fonctionnent ensemble s’additionnent.

### Q2.1

> [!INDICATION]
> Dans le DT3, distinguer ce qui aide le pilote à repérer les limites de l’aire de ce qui lui permet d’observer la surface.

#### Solution

Les **projecteurs à LED** éclairent l’aire de prise de contact et d’envol. Le pilote peut apprécier l’état du platelage et repérer un obstacle, de la neige ou d’autres dépôts. Les projecteurs sont disposés de façon à limiter la gêne due au faisceau.

Les **balises vertes fixes omnidirectionnelles** matérialisent le contour de l’aire d’atterrissage et de décollage. Le pilote identifie ainsi la zone qu’il peut utiliser.

### Q2.2

> [!INDICATION]
> Calculer la longueur du tour de la plateforme à partir du rayon imposé dans la question.

> [!INDICATION]
> Sur un contour fermé, compter aussi l’intervalle entre la dernière balise et la première. Comparer l’effectif obtenu au minimum absolu du DT3.

#### Solution

Le contour a pour périmètre

$$
P = 2\pi r
$$

$$
P \approx 61{,}58\,\mathrm{m}
$$

Une balise tous les $3\,\mathrm{m}$ au plus impose de couvrir le périmètre par un nombre entier d’intervalles. Le quotient est

$$
\frac{P}{3\,\mathrm{m}} \approx 20{,}53
$$

Vingt intervalles de trois mètres couvriraient seulement 60 m. Il en faut au moins 21. Le contour étant fermé, on pose autant de balises que d’intervalles. Cet effectif dépasse aussi le minimum absolu de dix balises.

$$
\boxed{N_{\min} = 21}
$$

### Q2.3

> [!INDICATION]
> Calculer l’espacement moyen avec le nombre installé, puis vérifier séparément l’exigence sur les projecteurs.

#### Solution

Pour 26 balises régulièrement réparties, l’intervalle en périphérie est

$$
d = \frac{P}{26}
$$

$$
d \approx 2{,}37\,\mathrm{m}
$$

Il est inférieur au maximum de $3\,\mathrm{m}$. Le nombre de balises dépasse le minimum de Q2.2 et les 6 projecteurs correspondent exactement au minimum du DT3. **Les effectifs satisfont le DT3 et une répartition régulière des balises respecte l’espacement.** Sur une installation donnée, le contrôle de l’espacement porte sur chaque intervalle.

### Q2.4

> [!INDICATION]
> Multiplier les puissances absorbées du DT4 par les effectifs correspondants. Transformer ensuite les heures par nuit en heures par an.

#### Solution

Les 26 balises de $10\,\mathrm{W}$ absorbent ensemble $260\,\mathrm{W}$. Les 6 projecteurs de $45\,\mathrm{W}$ absorbent $270\,\mathrm{W}$.

$$
P_{\mathrm{tot}} = 26P_{\mathrm{balise}}+6P_{\mathrm{projecteur}}
$$

La puissance totale vaut $530\,\mathrm{W}$, soit $0{,}530\,\mathrm{kW}$. Le système classique fonctionne 8 heures par nuit, soit $2\,920\,\mathrm{h}$ sur 365 nuits.

$$
E_{\mathrm{classique}} = P_{\mathrm{tot}}\,t_{\mathrm{classique}}
$$

$$
\boxed{E_{\mathrm{classique}} = 1\,547{,}6\,\mathrm{kWh}}
$$

> [!PIEGE]
> L’énergie à facturer s’obtient à partir de la puissance absorbée en watts. Les candelas du DT4 renseignent sur l’intensité lumineuse.

### Q2.5

> [!INDICATION]
> Calculer la puissance moyenne pendant l’allumage. Appliquer ensuite la durée annuelle propre à ce mode.

#### Solution

À 25 % de la puissance maximale, la puissance moyenne pendant l’allumage est

$$
P_{25} = 0{,}25P_{\mathrm{tot}}
$$

Elle vaut $0{,}1325\,\mathrm{kW}$. Le système fonctionne 3 h par nuit, soit $1\,095\,\mathrm{h}$ sur l’année.

$$
E_{\text{piloté}} = P_{25}\,t_{\text{piloté}}
$$

$$
\boxed{E_{\text{piloté}} \approx 145{,}1\,\mathrm{kWh}}
$$

### Q2.6

> [!INDICATION]
> Prendre la différence des deux énergies annuelles et convertir les centimes en euros avant d’appliquer le tarif.

#### Solution

L’énergie économisée est la consommation du mode classique diminuée de celle du mode piloté.

$$
\Delta E = E_{\mathrm{classique}}-E_{\text{piloté}}
$$

En conservant la valeur non arrondie du mode piloté pour le calcul, on obtient $\Delta E \approx 1\,402{,}5\,\mathrm{kWh}$. Le tarif $c$ vaut 0,20 € par kilowattheure.

$$
\text{Gain annuel} = c\,\Delta E
$$

**Le pilotage économise environ 280,50 € par an.**

### Q2.7

> [!INDICATION]
> Relier les deux rôles du balisage aux besoins du pilote. Identifier les deux paramètres du bilan énergétique modifiés par la commande à distance.

#### Solution

Les balises permettent de repérer le contour de l’aire en visibilité réduite. Les projecteurs permettent de lire la surface à l’approche et au départ, ce qui aide le pilote à éviter un obstacle ou une zone encombrée. La commande à distance permet d’allumer l’éclairage lorsque les opérations l’exigent. Dans l’étude, le fonctionnement moyen passe à trois heures à un quart de la puissance, contre huit heures à pleine puissance.

$$
\frac{E_{\text{piloté}}}{E_{\mathrm{classique}}} = \frac{3\times 0{,}25}{8}
$$

Le mode piloté consomme ainsi 9,375 % de l’énergie du mode classique. **Le niveau d’éclairage peut être adapté aux besoins et la consommation annuelle diminue d’environ 91 %.**

## Partie 3 — Comment identifier l’hélicoptère pour lui permettre d’accéder à l’hélistation en toute sécurité ?

**Rappel de cours.** En modulation FSK, deux fréquences différentes représentent les deux états d’un bit. Dans la liaison décrite, un bit de départ et un bit d’arrêt encadrent les huit bits de données. On rétablit l’ordre usuel des bits de l’octet avant de les convertir en hexadécimal, puis en caractère ASCII.

### Q3.1

> [!INDICATION]
> Lire les intervalles entre les pointillés du DR2. Comparer le nombre d’oscillations pendant un même intervalle aux deux fréquences du DT6.

> [!INDICATION]
> Transcrire toutes les cases dans le sens du temps. Utiliser les repères Start et Stop pour contrôler le découpage en deux trames.

#### Solution

Les portions d’onde qui comportent le plus d’oscillations par intervalle sont à $29\,\mathrm{kHz}$ et donnent un **0**. Les oscillations plus espacées sont à $9\,\mathrm{kHz}$ et donnent un **1**. En lisant successivement les cases de chaque trame du DR2, on obtient la transcription suivante.

| Trame | Start | b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7 | Stop |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Octet 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 |
| Octet 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |

> [!PIEGE]
> La fréquence se reconnaît au nombre d’oscillations par unité de temps. L’amplitude de l’onde peut être identique pour les deux bits.

### Q3.2

> [!INDICATION]
> Écarter les deux bits de cadrage de chaque trame. Relire l’ordre d’envoi des bits et l’ordre habituel d’écriture d’un nombre binaire.

#### Solution

Les bits Start et Stop servent à délimiter les octets. Les huit bits de données arrivent du poids faible $b_0$ au poids fort $b_7$. Pour remplir le DR3, lire la colonne $b_7$ en premier, puis revenir jusqu’à $b_0$ dans chaque ligne du tableau de Q3.1.

| Case du DR3 | Octet écrit de $b_7$ à $b_0$ |
|---|---|
| Octet 1 | **01001000** |
| Octet 2 | **01000001** |

> [!PIEGE]
> Inverser l’ordre des bits à l’intérieur de chaque octet en conservant l’ordre des deux octets.

### Q3.3

> [!INDICATION]
> Séparer chaque octet en deux groupes de quatre bits. Trouver les deux chiffres hexadécimaux à l’aide des poids 8, 4, 2 et 1.

> [!INDICATION]
> Repérer la ligne hexadécimale du DT7 et lire le caractère ASCII correspondant à chaque code, puis reporter les deux caractères dans les cases vides.

#### Solution

Le groupe **0100** vaut 4. Les groupes **1000** et **0001** valent respectivement 8 et 1. Les codes s’obtiennent en concaténant les deux chiffres hexadécimaux de chaque octet.

| Octet groupé | Code hexadécimal | Caractère ASCII lu dans le DT7 |
|---|---|---|
| 0100 1000 | **48** | **H** |
| 0100 0001 | **41** | **A** |

Sur le DR4, inscrire **4 8 4 1** dans les quatre cases hexadécimales. Insérer **H** et **A** entre le tiret et le **G** déjà imprimé. L’immatriculation complète est **F-HAGE**.

### Q3.4

> [!INDICATION]
> Repérer la série de l’appareil à partir du premier caractère qui suit le tiret. Identifier les informations que le DT5 associe à cette série.

#### Solution

Dans **F-HAGE**, F est la marque de nationalité française. D’après le DT5, la série F-H désigne un **aéronef civil certifié**. L’appareil satisfait donc au critère de certification indiqué dans la partie 3.

Le DT5 réserve aussi l’héliport aux hélicoptères de la Sécurité civile ou de la Gendarmerie. La série F-H ne renseigne pas sur le service qui exploite l’appareil. **L’autorisation d’atterrir reste donc à confirmer**, par exemple en vérifiant que F-HAGE figure sur la liste des appareils de ces deux services.

## Partie 4 — La batterie du système Hélilock est-elle suffisamment dimensionnée ?

**Rappel de cours.** Une chaîne de puissance se lit de la source vers l’action mécanique. Pour une rotation, la puissance est le produit du couple par la vitesse angulaire. Le rendement d’un bloc est le rapport de sa puissance utile à sa puissance reçue. En série, la sortie d’un bloc alimente le suivant, ce qui permet de multiplier les rendements.

### Q4.1

> [!INDICATION]
> Suivre les flèches du DR5 en partant de la batterie. Repérer dans quel bloc le flux passe de l’électrique au mécanique.

#### Solution

La batterie met l’énergie à disposition. La carte de commande module sa fourniture au moteur. Le moteur la convertit en mouvement, qui est transmis aux mors par le système vis–écrou. Les trois cases du DR5 se complètent donc dans l’ordre **Alimenter / Stocker → Distribuer → Convertir**. Elles sont suivies de **Transmettre**, déjà inscrit sur le document.

### Q4.2

> [!INDICATION]
> Repérer l’organe qui commande l’alimentation du moteur et celui qui transforme sa rotation en déplacement des mors.

#### Solution

| Fonction | Organe et action |
|---|---|
| Alimenter / Stocker | **Batterie 24 V** qui fournit l’énergie électrique à la chaîne. |
| Distribuer | **Carte de commande** qui pilote la fourniture d’énergie électrique au moteur. |
| Convertir | **Moteur électrique** qui fournit un couple sur un arbre en rotation. |
| Transmettre | **Ensemble vis trapézoïdale et écrou** qui transforme la rotation en déplacement des mors. |

Pour les deux cases de Q4.2 sur le DR5, inscrire **Moteur électrique** sous Convertir et **Système vis–écrou** sous Transmettre.

### Q4.3

> [!INDICATION]
> Entre la batterie et le moteur, suivre le trajet de l’alimentation. Après le moteur, distinguer la rotation de l’arbre du déplacement des mors.

#### Solution

| Liaison | Flux d’énergie | Grandeur indiquée par le DR5 |
|---|---|---|
| Batterie → carte de commande | **Électrique** | Première case à compléter |
| Carte de commande → moteur | Électrique | $P_1$ |
| Moteur → vis–écrou | **Mécanique de rotation** | Deuxième case à compléter, au niveau de $P_2$ |
| Vis–écrou → mors | Mécanique de translation | $P_3$ |

Le couple $C_2$ et la vitesse angulaire $\omega_2$ décrivent le flux de rotation qui entre dans le système vis–écrou.

### Q4.4

> [!INDICATION]
> À chaque tour, le système avance de la longueur du pas. Isoler la vitesse angulaire dans la relation fournie.

#### Solution

Pour retrouver la vitesse angulaire, on multiplie la vitesse de translation par $2\pi$, puis on divise par le pas.

$$
\omega_2 = \frac{2\pi v}{p}
$$

Le rapport $v/p$ vaut $2{,}5$ tours par seconde. Un tour correspondant à $2\pi$ radians, on trouve

$$
\boxed{\omega_2 \approx 15{,}7\,\mathrm{rad}\,\mathrm{s}^{-1}}
$$

### Q4.5

> [!INDICATION]
> Utiliser le produit d’une grandeur d’effort et d’une grandeur de mouvement adapté à la rotation de l’arbre.

#### Solution

Sur l’arbre qui entraîne la vis, l’effort est décrit par le couple $C_2$ et le mouvement par la vitesse angulaire $\omega_2$. La puissance vaut

$$
P_2 = C_2\omega_2
$$

En utilisant $7{,}3\,\mathrm{N}\,\mathrm{m}$ et environ $15{,}71\,\mathrm{rad}\,\mathrm{s}^{-1}$, on obtient

$$
\boxed{P_2 \approx 114{,}7\,\mathrm{W}}
$$

### Q4.6

> [!INDICATION]
> Sur le DR5, relever les puissances avant et après le bloc Transmettre. Placer la puissance utile au numérateur.

#### Solution

Le système vis–écrou reçoit la puissance mécanique de rotation $P_2$ et délivre aux mors la puissance utile $P_3$.

$$
\eta_3 = \frac{P_3}{P_2}
$$

Avec $40\,\mathrm{W}$ en sortie et environ $114{,}7\,\mathrm{W}$ en entrée, on obtient un rapport sans unité.

$$
\boxed{\eta_3 \approx 0{,}35}
$$

Un rendement de 0,35 correspond ici à environ 35 % de la puissance reçue transformée en puissance utile pour déplacer les mors.

### Q4.7

> [!INDICATION]
> Chaque bloc délivre une fraction de ce qu’il reçoit. Suivre successivement la carte, le moteur et le système vis–écrou, dans le périmètre du rendement global du DR5.

#### Solution

On applique d’abord le rendement 0,95 de la carte à la puissance fournie par la batterie. Le rendement 0,90 du moteur s’applique à la sortie de la carte et le rendement 0,35 de la transmission à la sortie du moteur. Le rendement global est donc

$$
\eta = \eta_1\eta_2\eta_3
$$

$$
\eta = 0{,}29925
$$

**Le rendement global est d’environ 0,30.** La suite de l’étude retient cette valeur arrondie.

### Q4.8

> [!INDICATION]
> Calculer l’énergie pour les cycles, puis remonter de la sortie utile à l’énergie délivrée par la batterie à l’aide du rendement.

#### Solution

Pour appliquer le rendement prescrit, on interprète les $60\,\mathrm{Wh}$ d’un cycle comme l’énergie utile nécessaire au serrage, au desserrage et à l’escamotage. Pour 20 cycles, l’énergie utile demandée est

$$
E_{\mathrm{20\,cycles}} = 20E_{\mathrm{cycle}}
$$

$$
E_{\mathrm{20\,cycles}} = 1\,200\,\mathrm{Wh}
$$

L’énergie utile représente 30 % de l’énergie fournie. Pour calculer celle que les batteries doivent délivrer, on divise l’énergie utile par le rendement.

$$
E_{\mathrm{bat}} = \frac{E_{\mathrm{20\,cycles}}}{\eta}
$$

$$
\boxed{E_{\mathrm{bat}} = 4\,000\,\mathrm{Wh}}
$$

> [!METHODE]
> Avant d’appliquer un rendement, préciser de quel côté de la chaîne chaque énergie est mesurée. Pour remonter vers la source, on divise par le rendement.

### Q4.9

> [!INDICATION]
> Comparer l’énergie que doivent délivrer les batteries à ce que l’une d’elles peut stocker. Tester l’entier immédiatement inférieur et l’entier immédiatement supérieur au quotient.

#### Solution

Chaque batterie de 24 V et 40 Ah fournit une capacité nominale de $960\,\mathrm{Wh}$. Le nombre théorique de batteries obtenu par la division est

$$
\frac{E_{\mathrm{bat}}}{960\,\mathrm{Wh}} \approx 4{,}17
$$

Avec 4 batteries, l’énergie stockée serait de $3\,840\,\mathrm{Wh}$. Avec 5 batteries, elle est de $4\,800\,\mathrm{Wh}$, ce qui couvre les $4\,000\,\mathrm{Wh}$ calculés en Q4.8. **Avec l’hypothèse de Q4.8, le minimum est de 5 batteries. Les 6 batteries présentes assurent donc les 20 cycles sans recharge dans le modèle de l’exercice.**

Le sujet ne précise pas où sont mesurés les $60\,\mathrm{Wh}$ « consommés » par cycle. Si cette valeur est déjà prélevée sur les batteries, elle inclut les pertes de la chaîne. Les 20 cycles demandent alors $1\,200\,\mathrm{Wh}$ à la source, sans nouvelle division par le rendement. Comme $1\,200/960=1{,}25$, deux batteries suffiraient dans ce cas. Les six batteries conviennent dans les deux cas.

## Partie A — La structure métallique proposée est-elle correctement dimensionnée pour assurer la stabilité et la sécurité de l’hélistation ?

**Rappel de cours.** La surface d’influence d’une poutre désigne la portion de plancher dont elle reprend les charges. Une charge surfacique en kilonewtons par mètre carré multipliée par cette aire donne une force en kilonewtons. Répartir cette force uniformément le long de la poutre donne une charge linéique. Le contrôle de la flèche à l’ELS compare un déplacement à une limite de service. Le contrôle de la contrainte utilise les caractéristiques de la section et du matériau.

### QA.1

> [!INDICATION]
> Prendre la ligne « Permanentes » du DTS1. Appliquer cette charge surfacique à la portion de plateforme portée par B40.

#### Solution

Le DTS1 donne une charge permanente surfacique $g$ de $0{,}4\,\mathrm{kN}\,\mathrm{m}^{-2}$ pour le platelage. La surface d’influence $S$ de B40 est de $57\,\mathrm{m}^2$.

$$
G = gS
$$

$$
\boxed{G = 22{,}8\,\mathrm{kN}}
$$

### QA.2

> [!INDICATION]
> Reprendre la même surface d’influence avec la ligne du DTS1 qui représente l’utilisation de la plateforme.

#### Solution

La ligne « Exploitation » regroupe le personnel, les équipements et l’hélicoptère dans la charge surfacique $q$ de $0{,}7\,\mathrm{kN}\,\mathrm{m}^{-2}$. On l’applique aux $57\,\mathrm{m}^2$ attribués à la poutre.

$$
Q = qS
$$

$$
\boxed{Q = 39{,}9\,\mathrm{kN}}
$$

> [!PIEGE]
> Employer directement le modèle de charge donné au DTS1. La charge d’exploitation surfacique y inclut l’hélicoptère.

### QA.3

> [!INDICATION]
> Additionner les forces de même unité suivant la combinaison ELS donnée. Pour calculer la charge par mètre, chercher sur quelle longueur cette force totale se répartit.

#### Solution

Les trois termes sont la charge permanente, la charge d’exploitation et les $57\,\mathrm{kN}$ dus à la neige. La combinaison imposée est

$$
P_{\mathrm{ELS}} = G+Q+S_{\mathrm{n}}
$$

$$
\boxed{P_{\mathrm{ELS}} = 119{,}7\,\mathrm{kN}}
$$

Le schéma répartit la charge sur la longueur totale $L_{\mathrm{B40}}$ de $18{,}80\,\mathrm{m}$. Pour retrouver le chargement d’un mètre de poutre, on divise la charge totale par cette longueur.

$$
p_{\mathrm{ELS}} = \frac{P_{\mathrm{ELS}}}{L_{\mathrm{B40}}}
$$

$$
\boxed{p_{\mathrm{ELS}} \approx 6{,}37\,\mathrm{kN}\,\mathrm{m}^{-1}}
$$

### QA.4

> [!INDICATION]
> Dans le DTS2, identifier la liaison à gauche. Examiner ce qu’elle suffit à bloquer et l’effet des appuis placés le long de la poutre continue.

#### Solution

L’encastrement de gauche empêche les translations et la rotation dans le plan du schéma. À lui seul, il suffit donc au maintien du corps supposé rigide. La poutre repose aussi sur cinq appuis qui ajoutent des réactions verticales. Ces réactions redondantes nécessitent de tenir compte de la déformation de la poutre pour être déterminées. **La poutre est hyperstatique.**

### QA.5

> [!INDICATION]
> Chercher le point où la courbe s’écarte le plus de la ligne de référence. Repérer les deux appuis qui encadrent ce point.

#### Solution

D’après la courbe de flèche du DTS3, le creux maximal est vers l’abscisse $9{,}043\,\mathrm{m}$. Sa profondeur, mesurée en valeur absolue, donne

$$
\boxed{f_{\max} = 1{,}76\times10^{-3}\,\mathrm{m}}
$$

La travée concernée relie les appuis 3 et 4. Sa longueur est la différence de leurs abscisses.

$$
L = x_4-x_3
$$

$$
\boxed{L \approx 7{,}2\,\mathrm{m}}
$$

Sur le diagramme de flèche du DTS3, la différence $12{,}6-5{,}44$ donne $7{,}16\,\mathrm{m}$ avant arrondi. L’abscisse de l’appui 4 n’y est donnée qu’au dixième de mètre. Sur le diagramme de moment du même document, on lit $12{,}64\,\mathrm{m}$ pour cet appui. Les deux lectures donnent la même portée au dixième de mètre.

### QA.6

> [!INDICATION]
> Repérer l’exigence « Poutre IPE500 » sur le DTS4. Appliquer le rapport indiqué à la longueur entre les deux appuis de la question A.5 et comparer dans une unité commune.

#### Solution

L’exigence 6.3 fixe une flèche maximale admissible de $L/350$. Pour le calcul, on utilise les abscisses des appuis 3 et 4 cotées au centimètre sur le schéma mécanique du DTS2. La portée vaut donc $(12{,}63-5{,}44)\,\mathrm{m}$, soit $7{,}19\,\mathrm{m}$.

$$
f_{\mathrm{lim}} = \frac{L}{350}
$$

$$
f_{\mathrm{lim}} \approx 0{,}0205\,\mathrm{m}
$$

La limite vaut environ $20{,}5\,\mathrm{mm}$. La simulation donne $1{,}76\,\mathrm{mm}$. **La flèche simulée est sous la limite et satisfait donc l’exigence.**

> [!PIEGE]
> Utiliser la longueur de la travée entre les appuis 3 et 4. La longueur totale de la poutre a servi à la répartition du chargement à la question A.3.

### QA.7

> [!INDICATION]
> Passer au diagramme de moment du DTS3. Lire le sommet en travée et vérifier l’unité du moment avant de le diviser par le module de flexion donné.

#### Solution

Le maximum en travée se lit au sommet de la courbe de moment entre les appuis 3 et 4, vers l’abscisse $9{,}054\,\mathrm{m}$.

$$
M_{\max} = 4{,}265\times10^4\,\mathrm{N}\,\mathrm{m}
$$

Le calcul demandé emploie le module de flexion plastique $W_{\mathrm{pl},x}$ de $2{,}19\times10^{-3}\,\mathrm{m}^3$.

$$
\sigma_{\max} = \frac{M_{\max}}{W_{\mathrm{pl},x}}
$$

$$
\sigma_{\max} \approx 1{,}95\times10^7\,\mathrm{Pa}
$$

En divisant par $10^6$ pour passer des pascals aux mégapascals, on obtient **environ $19{,}5\,\mathrm{MPa}$**.

### QA.8

> [!INDICATION]
> Placer la limite d’élasticité et la contrainte calculée dans la même unité. Former le rapport de la valeur limite à la valeur sollicitante et reprendre la conclusion du contrôle de flèche.

#### Solution

Pour l’acier S275, la limite d’élasticité $R_{\mathrm{e}}$ est de $275\,\mathrm{MPa}$. On la compare à $\sigma_{\max}$ calculée en travée.

$$
s = \frac{R_{\mathrm{e}}}{\sigma_{\max}}
$$

$$
\boxed{s \approx 14{,}1}
$$

Ce rapport est supérieur à 1 et traduit une marge sur la contrainte calculée. La flèche respecte aussi le rapport $L/350$. **La poutre B40 satisfait les deux vérifications demandées dans le scénario d’atterrissage étudié.**

## Partie B — En quoi la mise en place d’un système de dégivrage de la piste permet la sécurité des usagers ?

**Rappel de cours.** Dans un circuit d’eau chaude, $C_p\Delta T$ mesure l’énergie que libère un kilogramme d’eau en se refroidissant du départ au retour. La puissance est cette énergie par kilogramme multipliée par la masse d’eau qui circule chaque seconde. Pour le choix d’une pompe, le débit volumique indique le volume d’eau à déplacer par unité de temps et la hauteur manométrique représente la pression que la pompe doit fournir pour vaincre les pertes de charge, exprimée en hauteur de fluide.

### QB.1

> [!INDICATION]
> Chercher un dispositif capable de chauffer le platelage par une autre forme d’apport d’énergie. Réfléchir aux grandeurs qui doivent déclencher la chauffe.

#### Solution

Une solution consiste à **intégrer des câbles chauffants électriques** au platelage. La résistance des câbles transforme l’énergie électrique en chaleur par effet Joule. La chaleur se transmet jusqu’à la surface. Des capteurs de température et d’humidité permettent de déclencher et de réguler la chauffe en cas de risque de givre afin de viser $3\,^\circ\mathrm{C}$ à la surface.

### QB.2

> [!INDICATION]
> Repérer l’exigence « Dégivrage » du DTS4. La grandeur donnée est par mètre carré. Utiliser la surface totale pour trouver la puissance à installer.

#### Solution

L’exigence 6.4 prévoit **$300\,\mathrm{W}\,\mathrm{m}^{-2}$** pour maintenir la surface à $3\,^\circ\mathrm{C}$. En multipliant la puissance surfacique $p_s$ par les $315\,\mathrm{m}^2$ de la plateforme, on obtient

$$
P = p_sS
$$

$$
P = 94\,500\,\mathrm{W}
$$

Un kilowatt vaut mille watts. La puissance à installer est donc **$94{,}5\,\mathrm{kW}$**. Le sujet impose ensuite une puissance globale arrondie à $95\,\mathrm{kW}$ pour calculer le débit.

### QB.3

> [!INDICATION]
> Isoler le débit massique dans la relation fournie. Convertir la puissance en watts et prendre l’écart entre la température de départ et celle de retour.

#### Solution

Pour le départ à $60\,^\circ\mathrm{C}$ et le retour à $40\,^\circ\mathrm{C}$, l’écart est

$$
\Delta T = 20\,\mathrm{K}
$$

La relation thermique donne

$$
q_m = \frac{P}{C_p\Delta T}
$$

On utilise $P=95\,000\,\mathrm{W}$ et $C_p=4\,185\,\mathrm{J}\,\mathrm{kg}^{-1}\,\mathrm{K}^{-1}$. Le dénominateur vaut $83\,700\,\mathrm{J}\,\mathrm{kg}^{-1}$. Diviser une énergie par seconde par une énergie par kilogramme donne bien un débit en kilogrammes par seconde.

$$
\boxed{q_m \approx 1{,}135\,\mathrm{kg}\,\mathrm{s}^{-1}}
$$

### QB.4

> [!INDICATION]
> Passer de la masse au volume avec la masse volumique de l’eau. Calculer ensuite quel volume s’écoule pendant une heure.

#### Solution

La masse volumique $\rho$ vaut $1\,000\,\mathrm{kg}\,\mathrm{m}^{-3}$. Le produit de $q_v$ par $\rho$ donne le débit massique, d’où

$$
q_v = \frac{q_m}{\rho}
$$

Dans les unités de départ, le débit est d’environ $1{,}135\times10^{-3}\,\mathrm{m}^3\,\mathrm{s}^{-1}$. Une heure contient $3\,600$ secondes. On multiplie donc la valeur par $3\,600$ pour trouver le nombre de mètres cubes qui s’écoulent en une heure.

$$
\boxed{q_v \approx 4{,}09\,\mathrm{m}^3\,\mathrm{h}^{-1}}
$$

### QB.5

> [!INDICATION]
> Consulter l’exigence « Pompe de circulation » du DTS4. Repérer l’axe du débit et celui de la hauteur manométrique sur le DRS1.

> [!INDICATION]
> Reporter le point demandé avec une verticale et une horizontale. Utiliser la légende de la zone grisée pour vérifier le choix.

#### Solution

Le DTS4 donne une hauteur manométrique totale de **$2\,\mathrm{m}$** dans l’exigence 6.4.1. Sur l’axe horizontal du DRS1, placer $4{,}09\,\mathrm{m}^3\,\mathrm{h}^{-1}$, juste à droite de $4\,\mathrm{m}^3\,\mathrm{h}^{-1}$, et tracer la verticale correspondante. Tracer l’horizontale passant par $2\,\mathrm{m}$ sur l’axe vertical de gauche. Le point à marquer est à l’intersection des deux traits.

Cette intersection est à l’intérieur de la zone grisée, qui représente l’ensemble des couples débit–hauteur que la pompe peut fournir. **La MAGNA3 32-40, modèle D, convient donc au point de fonctionnement demandé.**

> [!PIEGE]
> Lire la hauteur sur la graduation de gauche en mètres. La graduation de droite de l’abaque sert au rendement en pourcentage.

### QB.6

> [!INDICATION]
> Repérer par quelle face la chaleur s’échappe vers l’air sous la plateforme. Chercher comment augmenter la résistance thermique dans cette direction.

#### Solution

On peut **poser un isolant thermique continu en sous-face du platelage**. L’isolant augmente la résistance thermique entre le réseau chaud et l’air se trouvant sous la plateforme. Pour une même température de service, le flux thermique perdu par le dessous diminue. Une mise en œuvre continue et adaptée à l’humidité de la sous-face préserve cet effet.

### QB.7

> [!INDICATION]
> Relier la présence de verglas à l’adhérence aux interfaces avec le platelage. Penser à l’appareil et aux personnes qui assurent les transferts.

#### Solution

En maintenant la surface à $3\,^\circ\mathrm{C}$, le dispositif limite la formation de givre et de verglas. **Une surface qui conserve son adhérence réduit les risques de glissement** à l’atterrissage et lors des déplacements des soignants, équipages et brancards. Elle sécurise ainsi la prise en charge des patients sur la plateforme en période hivernale.

## Bilan

- **Lire un document technique.** Pour comparer les trajectoires, associer chaque valeur de bruit à la population exposée. Pour une courbe ou un abaque, relever les deux coordonnées, leurs unités et l’exigence à vérifier.
- **Faire un bilan de puissance et d’énergie.** Distinguer une puissance absorbée, une énergie sur une durée et un prix par kilowattheure. Repérer l’entrée et la sortie quand un rendement intervient et arrondir un nombre de composants à l’entier qui satisfait l’exigence.
- **Décoder une trame.** Lire d’abord le signal dans le sens du temps, écarter les bits de cadrage et reconstituer chaque octet avant de passer par la table ASCII.
- **Dimensionner une structure.** Passer de la charge surfacique à la force, puis à la charge linéique. Pour la flèche admissible, prendre la portée de la travée concernée. Pour la contrainte en flexion, conserver des unités cohérentes jusqu’au calcul du coefficient de sécurité.
- **Dimensionner un circuit thermique.** Passer de la puissance surfacique à la puissance totale, puis au débit massique et au débit volumique. La pompe doit couvrir simultanément le débit calculé et la hauteur manométrique imposée.

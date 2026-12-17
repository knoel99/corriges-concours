# Bac technologique STI2D — Bac STI2D 2026 - ITEC - Centre Hospitalier Sens - Métropole Réunion Mayotte 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/52f931dac68c4983fbff819102cc39ef3d77a67d#diff-6ed1d4ccb9fa9954361cd82ef48053b8d1b4026038f5ef6074c11d3de80437af) |

## Présentation du sujet

L’épreuve du 17 juin 2026 dure **3 h 30**. Le centre hospitalier de Sens a installé une hélistation sur le toit de son extension. Le sujet examine comment limiter les nuisances et sécuriser l’accueil d’un hélicoptère, puis comment maintenir ses patins avec le dispositif Hélilock. La calculatrice est autorisée avec le mode examen actif, ou sans mémoire.

- **Partie commune, 2 h 30 et 14 points.** Les parties 1 à 4 portent sur les trois piliers du développement durable, le choix d’une trajectoire, le balisage et son bilan énergétique, le décodage FSK et ASCII, puis la chaîne de puissance et l’autonomie.
- **Partie spécifique ITEC, 1 h et 6 points.** La partie A passe des vues d’ensemble aux classes d’équivalence, au graphe puis au schéma cinématique. La partie B utilise les efforts de serrage pour calculer la contrainte axiale, la puissance utile et le couple moteur.

Composez sur deux copies séparées et rendez tous les documents réponses, même vierges. Les parties sont indépendantes. Gardez le temps indicatif de chacune en tête. En cas de blocage sur une figure, les fonctions de l’éclairage et de la chaîne de puissance, ou la contrainte calculée sur le DRS4, restent accessibles avec les données fournies.

## Partie commune

## Partie 1 — Quelle trajectoire doit suivre l’hélicoptère pour limiter les nuisances sonores causées aux riverains ?

Le DT1 permet de comparer des trajectoires. Le DT2 sert à interpréter le niveau relevé aux abords de l’hélistation. Pour juger une nuisance, tenez compte à la fois du niveau sonore, des personnes exposées et du moment de l’exposition.

### Q1.1

> [!INDICATION]
> Relevez dans la charte une mesure qui agit sur les ressources, une mesure qui bénéficie aux personnes et une mesure qui agit sur les coûts du chantier ou du bâtiment.

#### Solution

- **Pilier environnemental.** Le tri des déchets de chantier facilite leur valorisation et la réduction des consommations d’eau et d’énergie préserve les ressources.
- **Pilier social.** La charte exige la sécurité des ouvriers et l’accessibilité des installations pour les usagers.
- **Pilier économique.** L’optimisation des ressources et le choix de matériaux durables réduisent les besoins d’entretien et de renouvellement à long terme.

> [!METHODE]
> Pour chaque pilier, reliez l’exemple à son effet. Un matériau durable peut avoir plusieurs avantages. Ici, l’effet économique se justifie par les remplacements et l’entretien sur la durée.

### Q1.2

> [!INDICATION]
> Formulez le besoin du point de vue du patient et du service hospitalier. Le dispositif décrit dans le sujet est un moyen de répondre à ce besoin.

> [!INDICATION]
> Dans le DR1, repérez l’acteur relié à l’ovale supérieur et les cas d’utilisation qui dépendent de l’ovale inférieur.

#### Solution

Le besoin fondamental est **d’assurer le service médical d’urgence en permettant aux hélicoptères médicalisés d’atterrir et de décoller à l’hôpital pour transférer rapidement les patients, en sécurité**.

| Emplacement sur le DR1 | Élément à inscrire |
| --- | --- |
| Ovale central, avec le point d’extension | **N° 1 — Assurer le service médical d’urgence** |
| Ovale supérieur gauche, relié au patient | **N° 2 — Accueillir les patients** |
| Ovale inférieur, au-dessus des deux cas de sécurisation | **N° 3 — Assurer la sécurité** |

> [!METHODE]
> Un cas d’utilisation se formule avec un verbe à l’infinitif. Repérez d’abord les acteurs extérieurs, puis associez chaque ovale à l’action attendue du système.

### Q1.3

> [!INDICATION]
> Relisez le titre de la partie 1 et les données opérationnelles. Repérez la grandeur chiffrée en décibels.

#### Solution

La nuisance principale est **le bruit produit par les rotors et la motorisation** lors du survol, de l’approche, de l’atterrissage et du décollage. Les rotations peuvent également gêner les riverains la nuit.

### Q1.4

> [!INDICATION]
> Comparez les niveaux sonores en dB dans le tableau du DT1, puis identifiez les personnes exposées par chaque survol.

> [!INDICATION]
> Vérifiez si l’itinéraire favorable selon le niveau sonore présente aussi un avantage pour les lieux les plus sensibles.

#### Solution

| Trajectoire | Niveau du DT1 | Bilan |
| --- | --- | --- |
| A | 81 dB | L’approche est dégagée et évite la zone résidentielle. Elle survole l’école et la maison de retraite, soit environ 330 personnes sensibles. |
| B | 79 dB | Le trajet est direct et court. Il survole une zone dense d’environ 500 habitations, avec une gêne possible en soirée et la nuit. |
| C | 75 dB | Le survol concerne surtout la zone commerciale. Le trajet évite le survol des zones sensibles et suit le vent dominant. Il est un peu plus long et passe relativement près de l’école. |

**La trajectoire C est à retenir.** Elle donne le niveau sonore le plus faible et expose principalement une zone d’activités.

> [!PIEGE]
> Le nombre d’habitations et le nombre de personnes relèvent de deux unités différentes. Utilisez-les pour caractériser la zone exposée de chaque trajectoire.

### Q1.5

> [!INDICATION]
> Prenez la valeur mesurée dans la question. Placez-la entre deux graduations du DT2 et lisez la zone colorée à la même hauteur.

#### Solution

Le niveau mesuré de **65 dB** se situe dans la zone **« fatigue »** du DT2, sous le seuil de haut risque de 85 dB indiqué par l’échelle. Les passages répétés peuvent gêner le repos et fatiguer les riverains, en particulier lorsque les rotations ont lieu la nuit.

La valeur à classer est le niveau relevé chez les riverains lors de la Q1.5. Le niveau de 75 dB du DT1 intervient dans la comparaison des itinéraires de la Q1.4.

## Partie 2 — Comment la sécurité des usagers de la plateforme de l’héliport est assurée tout en réduisant son impact énergétique ?

**Rappel de cours.** À puissance constante, ou à partir d’une puissance moyenne sur la durée considérée, l’énergie est le produit de la puissance par le temps. Une puissance en kilowatts et une durée en heures donnent une énergie en kilowattheures.

$$E=Pt$$

L’analyse de l’éclairage associe la fonction de chaque équipement, son implantation et la durée pendant laquelle il est alimenté.

### Q2.1

> [!INDICATION]
> Dans le DT3, repérez l’équipement qui éclaire la surface, puis celui qui indique les limites de la zone.

#### Solution

- Les **projecteurs à LED** éclairent l’aire de prise de contact et d’envol. Le pilote peut apprécier l’état de la surface et repérer un obstacle, de la neige ou du sable, sans être ébloui.
- Les **balises vertes, fixes et omnidirectionnelles** matérialisent le pourtour de cette aire et repèrent la zone d’atterrissage et de décollage.

### Q2.2

> [!INDICATION]
> Calculez la longueur du contour avec le rayon fourni.

> [!INDICATION]
> Imaginez le tour complet de la zone. Comptez le dernier intervalle entre la dernière balise et la première, puis comparez la valeur nécessaire au minimum donné dans le DT3.

#### Solution

Le périmètre $L$ de la zone circulaire de rayon $r$ vaut

$$L=2\pi r$$

$$\boxed{L\approx 61{,}6\ \mathrm{m}}$$

Avec $N$ balises autour d’un cercle, il y a $N$ intervalles. Pour limiter chaque intervalle à 3 m et respecter le minimum de 10 balises, il faut

$$N_{\min}=\max\left(10,\left\lceil\frac{L}{3\ \mathrm{m}}\right\rceil\right)$$

$$\boxed{N_{\min}=21\ \text{balises}}$$

Pour contrôler l’arrondi, on peut essayer 20 balises. Un écart maximal de 3 m entre chacune ne couvrirait que 60 m, alors que le périmètre est plus grand. Avec 21 balises régulièrement espacées, l’intervalle vaut environ 2,93 m.

> [!METHODE]
> Le symbole de plafond indique l’arrondi à l’entier supérieur. On s’en sert pour satisfaire une contrainte de minimum. Le contrôle se fait ensuite en redivisant le périmètre par le nombre retenu.

### Q2.3

> [!INDICATION]
> Appliquez séparément le critère d’espacement des balises et le critère de nombre des projecteurs.

#### Solution

Pour 26 balises régulièrement espacées, la distance le long du périmètre entre deux balises vaut

$$d=\frac{L}{26}$$

$$d\approx 2{,}37\ \mathrm{m}$$

Les **26 balises** sont en nombre suffisant et, avec cette répartition, l’intervalle est inférieur à 3 m. Les **6 projecteurs** atteignent le minimum du DT3. **Les deux minima sont satisfaits.** La vérification des espacements réels nécessite de mesurer chaque intervalle sur l’implantation.

> [!METHODE]
> Sur un plan d’implantation, comparez au seuil l’écart le plus grand. La division du périmètre par le nombre de balises donne l’espacement de chacune lorsque la répartition est régulière.

### Q2.4

> [!INDICATION]
> Multipliez la puissance unitaire de chaque appareil par son effectif. Convertissez la puissance totale et calculez les heures de fonctionnement sur une année.

#### Solution

En additionnant les puissances unitaires des balises et des projecteurs du DT4, on obtient la puissance maximale de l’éclairage.

$$P_{\max}=26P_{\text{balise}}+6P_{\text{projecteur}}$$

$$P_{\max}=26\times 10\ \mathrm{W}+6\times 45\ \mathrm{W}$$

$$P_{\max}=0{,}530\ \mathrm{kW}$$

Sur 365 nuits, la durée annuelle à pleine puissance vaut 2 920 h.

$$E_{100}=P_{\max}t_{100}$$

$$\boxed{E_{100}=1\,547{,}6\ \mathrm{kWh}}$$

Les balises représentent 260 W et les projecteurs 270 W. Sur 2 920 h, les énergies correspondantes valent 759,2 kWh et 788,4 kWh. Leur somme donne le même total.

> [!PIEGE]
> La candela mesure une intensité lumineuse. Pour ce bilan, utilisez la ligne « Puissance absorbée » du DT4, exprimée en watts.

### Q2.5

> [!INDICATION]
> Reprenez la puissance de l’ensemble et déterminez la puissance moyenne pilotée. Recalculez aussi la durée annuelle.

#### Solution

Le pilotage ramène la puissance moyenne à un quart de la puissance maximale.

$$P_{25}=0{,}25P_{\max}$$

$$P_{25}=0{,}1325\ \mathrm{kW}$$

Sur 365 nuits à 3 h par nuit, la durée annuelle vaut 1 095 h.

$$E_{25}=P_{25}t_{25}$$

$$\boxed{E_{25}\approx 145{,}1\ \mathrm{kWh}}$$

> [!METHODE]
> Quand les deux facteurs du produit $Pt$ changent, recalculez l’énergie en appliquant le coefficient de puissance et le coefficient de durée. Ici, les deux s’appliquent à l’éclairage complet.

### Q2.6

> [!INDICATION]
> Calculez le nombre de kilowattheures évités, puis appliquez le tarif à cette différence.

#### Solution

$$\Delta E=E_{100}-E_{25}$$

$$\Delta E\approx 1\,402{,}5\ \mathrm{kWh}$$

Avec un prix unitaire $c$ de 0,20 € par kWh, l’économie annuelle est

$$\Delta C=c\,\Delta E$$

$$\boxed{\Delta C\approx 280{,}50\ \text{euros}}$$

> [!PIEGE]
> Pour un résultat en euros, exprimez 20 centimes par kilowattheure sous la forme 0,20 € par kilowattheure. Gardez les chiffres pendant le calcul et arrondissez la somme au centime à la fin.

### Q2.7

> [!INDICATION]
> Mobilisez une fonction de sécurité pour chaque équipement, puis appuyez le bilan énergétique sur les valeurs annuelles calculées.

#### Solution

**Les balises délimitent l’aire et les projecteurs rendent les obstacles visibles**, ce qui sécurise les manœuvres, notamment la nuit. Le pilotage à distance permet d’ajuster l’éclairage en fonction du besoin. Le passage à **25 % de puissance moyenne pendant 3 h au lieu de 8 h à pleine puissance** réduit la consommation annuelle d’environ **90,6 %**.

La baisse en pourcentage se calcule en rapportant l’énergie économisée à la consommation classique. Avec les durées et les puissances moyennes du sujet, on obtient

$$\frac{\Delta E}{E_{100}}=1-0{,}25\frac{3}{8}$$

$$\frac{\Delta E}{E_{100}}=90{,}625\ \%$$

## Partie 3 — Comment identifier l’hélicoptère pour lui permettre d’accéder à l’hélistation en toute sécurité ?

**Rappel de cours.** Le codage FSK, ou codage par décalage de fréquence, associe une fréquence à chaque valeur de bit. Le signal détermine les bits dans l’ordre d’émission. Le poids de chaque bit détermine la valeur de l’octet à convertir en hexadécimal et à lire dans la table ASCII.

### Q3.1

> [!INDICATION]
> Découpez le tracé du DR2 en intervalles avec les traits verticaux. Comptez les oscillations dans chaque intervalle.

> [!INDICATION]
> Reliez le nombre d’oscillations à la fréquence par comparaison avec l’exemple du DT6. Servez-vous des bits de début et de fin pour vérifier le sens du décodage.

#### Solution

D’après le DT6, dans chaque intervalle du DR2, les oscillations serrées correspondent à **0** (29 kHz) et les oscillations espacées à **1** (9 kHz). La lecture de gauche à droite donne les cases suivantes.

| Mot transmis | Start | b₀ | b₁ | b₂ | b₃ | b₄ | b₅ | b₆ | b₇ | Stop |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 |
| 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |

Dans le premier mot transmis, les oscillations espacées apparaissent sur les créneaux de $b_3$, de $b_6$ et du stop. Dans le second, elles apparaissent sur les créneaux de $b_0$, de $b_6$ et du stop.

### Q3.2

> [!INDICATION]
> Isolez les huit bits de données de chaque mot. Le DT6 précise quel poids est envoyé en premier.

#### Solution

On retire les bits de start et de stop, puis on écrit chaque octet du poids fort $b_7$ au poids faible $b_0$. Les deux octets gardent leur ordre d’arrivée dans le DR3.

| Octet | Bits reçus dans l’ordre $b_0$ à $b_7$ | Bits à inscrire dans le DR3 |
| --- | --- | --- |
| 1 | `00010010` | **`01001000`** |
| 2 | `10000010` | **`01000001`** |

> [!PIEGE]
> Le renversement se fait à l’intérieur de chaque octet. Les positions d’Octet 1 et d’Octet 2 suivent la chronologie du DR2.

### Q3.3

> [!INDICATION]
> Coupez chaque octet, écrit avec le bit de poids fort à gauche, en deux groupes de quatre. Associez à chaque quartet une valeur de 0 à 15.

> [!INDICATION]
> Utilisez la ligne « Hex » du DT7 pour trouver chaque lettre. Reportez-les dans les cases laissées vides par le DR4.

#### Solution

On convertit chaque groupe de quatre bits en un chiffre hexadécimal, puis on lit le caractère correspondant dans le DT7.

| Octet regroupé | Hexadécimal | Caractère ASCII |
| --- | --- | --- |
| `0100 1000` | `48` | **H** |
| `0100 0001` | `41` | **A** |

Dans le DR4, on inscrit **`4 8 4 1`** dans les cases hexadécimales et **F-HAGE** dans les cases de l’immatriculation.

Le groupe `0100` vaut 4 dans les deux octets. Les groupes de droite valent respectivement 8 et 1. Les deux lettres décodées complètent l’immatriculation entre le tiret et les lettres G et E déjà imprimées.

### Q3.4

> [!INDICATION]
> Dans le DT5, cherchez la ligne correspondant à la première lettre qui suit le tiret. Distinguez le classement de l’appareil de l’authentification prévue dans le sujet.

#### Solution

**L’hélicoptère est admissible selon le critère de catégorie du sujet.** Le préfixe **F-H** de F-HAGE désigne un aéronef civil certifié selon le DT5. Ce document réserve toutefois l’héliport aux hélicoptères de la sécurité civile et de la gendarmerie. **L’immatriculation seule ne permet donc pas de confirmer l’autorisation d’atterrir.** Il reste à authentifier l’appareil et à vérifier son appartenance à l’un de ces deux services.

> [!METHODE]
> Le DR4 fournit l’identifiant décodé et le DT5 indique la catégorie. Pour valider le droit d’accès individuel, il faudrait également disposer de la liste des appareils du service autorisé.

## Partie 4 — La batterie du système Hélilock est-elle suffisamment dimensionnée ?

**Rappel de cours.** Une chaîne de puissance suit l’énergie de la source jusqu’à l’action mécanique. Le rendement d’un étage est le rapport entre sa puissance de sortie et sa puissance d’entrée. Pour un bilan d’énergie, le même rapport s’applique aux énergies mesurées sur un cycle dans le modèle du sujet.

$$\eta=\frac{E_{\text{utile}}}{E_{\text{entrée}}}$$

### Q4.1

> [!INDICATION]
> Suivez le chemin de l’énergie sur le DR5. Repérez la source, l’organe qui alimente le moteur sur commande et le passage à l’énergie mécanique.

#### Solution

Dans le DR5, de l’entrée vers les mors, les blocs sont **Alimenter / Stocker → Distribuer → Convertir → Transmettre**. Le dernier bloc est déjà indiqué sur le document.

### Q4.2

> [!INDICATION]
> Retrouvez dans la mise en situation l’organe qui produit la rotation et le mécanisme qui transforme cette rotation en déplacement des mors.

#### Solution

| Fonction | Solution technique du DR5 |
| --- | --- |
| Alimenter / Stocker | **Batterie 24 V** |
| Distribuer | **Carte de commande** |
| Convertir | **Moteur électrique** |
| Transmettre | **Système vis–écrous qui déplace les mors** |

### Q4.3

> [!INDICATION]
> Repérez à quel étage la nature de l’énergie change. Examinez ensuite le type de mouvement de part et d’autre de la transmission.

#### Solution

- De la **batterie à la carte de commande**, puis de la **carte au moteur** ($P_1$), le flux est **électrique**.
- Du **moteur à la vis** ($P_2$), le flux est **mécanique de rotation**, caractérisé par le couple $C_2$ et la vitesse angulaire $\omega_2$.
- Vers les **mors** ($P_3$), le flux est **mécanique de translation**, caractérisé par une force et une vitesse linéaire pour chaque mors.

> [!METHODE]
> Un flux de puissance électrique s’associe à une tension et à une intensité. En mécanique, utilisez le couple et la vitesse angulaire en rotation, la force et la vitesse linéaire en translation. Ces grandeurs se retrouvent dans les calculs qui suivent.

### Q4.4

> [!INDICATION]
> Isolez la vitesse angulaire dans la relation fournie. Vérifiez que le pas et la vitesse linéaire utilisent la même unité de longueur.

#### Solution

La relation entre vitesse de translation et vitesse de rotation donnée par le sujet conduit à

$$\omega_2=\frac{2\pi v}{p}$$

$$\omega_2=\frac{2\pi\times 0{,}01}{0{,}004}\ \mathrm{rad\cdot s^{-1}}$$

$$\boxed{\omega_2\approx 15{,}7\ \mathrm{rad\cdot s^{-1}}}$$

Le rapport de la vitesse linéaire au pas donne 2,5 tours par seconde. Chaque tour représente $2\pi$ radians, ce qui permet de retrouver la vitesse angulaire.

### Q4.5

> [!INDICATION]
> Le point repéré $P_2$ est la sortie motrice. Utilisez la relation de puissance d’un mouvement de rotation.

#### Solution

La puissance mécanique de rotation en sortie du moteur vaut

$$P_2=C_2\omega_2$$

$$P_2\approx 7{,}3\times 15{,}708\ \mathrm{W}$$

$$\boxed{P_2\approx 115\ \mathrm{W}}$$

> [!PIEGE]
> Dans $P=C\omega$, la vitesse s’exprime en rad·s⁻¹. Si le calcul part de tours par minute, il faut d’abord convertir cette valeur.

### Q4.6

> [!INDICATION]
> Prenez le bloc de transmission seul sur le DR5. Repérez sa puissance reçue et sa puissance fournie avant de former le rendement.

#### Solution

Le rendement de la transmission est le rapport de la puissance de translation des mors à la puissance de rotation de la vis.

$$\eta_3=\frac{P_3}{P_2}$$

$$\eta_3\approx\frac{40}{114{,}67}$$

$$\boxed{\eta_3\approx 0{,}35}$$

Le quotient vaut environ 0,349 avant arrondi. Cela signifie que le modèle transfère environ 35 % de la puissance de rotation reçue sous forme de puissance utile aux mors.

### Q4.7

> [!INDICATION]
> Écrivez la puissance fournie par un bloc comme le produit de la puissance reçue et de son rendement. Suivez le chemin des trois blocs successifs.

#### Solution

Les trois étages de la chaîne de puissance ont des rendements qui se multiplient.

$$\eta=\eta_1\eta_2\eta_3$$

$$\eta=0{,}95\times 0{,}90\times 0{,}35$$

$$\boxed{\eta\approx 0{,}30}$$

> [!METHODE]
> Dans le produit des trois rapports sortie sur entrée, les puissances intermédiaires s’éliminent. Il reste le rapport entre la puissance fournie aux mors et celle reçue à l’entrée de la carte.

### Q4.8

> [!INDICATION]
> Calculez d’abord le besoin pour vingt cycles avec la donnée par cycle.

> [!INDICATION]
> Indiquez à quel endroit vous placez ce besoin dans le bilan énergétique. Utilisez le rendement pour remonter jusqu’à la batterie.

#### Solution

On prend les 60 Wh par cycle comme énergie utile au mécanisme pour appliquer le rendement fourni dans l’étude. Pour 20 cycles, avec $e$ l’énergie utile par cycle, on obtient

$$E_{\text{utile},20}=20e$$

$$E_{\text{utile},20}=1\,200\ \mathrm{Wh}$$

L’énergie que doivent fournir les batteries est donc

$$E_{\text{batteries},20}=\frac{E_{\text{utile},20}}{\eta}$$

$$\boxed{E_{\text{batteries},20}=4\,000\ \mathrm{Wh}}$$

Si « consomme 60 Wh » désigne l’énergie déjà prélevée sur les batteries par cycle, les 20 cycles demandent **1 200 Wh aux batteries**. Diviser cette valeur par le rendement compterait deux fois les pertes.

> [!PIEGE]
> Avec le besoin placé en sortie, le calcul de l’énergie d’entrée consiste à diviser par le rendement. Le produit par le rendement sert à calculer la part utile d’une énergie fournie.

### Q4.9

> [!INDICATION]
> Comparez le besoin à l’énergie nominale d’une batterie. Cherchez le premier nombre entier de batteries qui couvre ce besoin.

#### Solution

Pour 60 Wh utiles par cycle, on retient le besoin de 4 000 Wh aux batteries. Si $E_{\text{bat}}$ désigne l’énergie disponible d’une batterie, le nombre minimal est le plus petit entier supérieur ou égal au rapport des énergies.

$$N_{\min}=\left\lceil\frac{E_{\text{batteries},20}}{E_{\text{bat}}}\right\rceil$$

$$N_{\min}=\left\lceil\frac{4\,000}{960}\right\rceil$$

$$\boxed{N_{\min}=5\ \text{batteries}}$$

Les **6 batteries** fournissent ensemble **5 760 Wh**, soit 1 760 Wh de plus que le besoin calculé. **Le parc est suffisamment dimensionné pour 20 cycles selon le bilan énergétique.**

Quatre batteries apporteraient 3 840 Wh. Cinq en apportent 4 800 Wh et franchissent le seuil de 4 000 Wh.

Si les 60 Wh sont mesurés à la batterie, le rapport $1\,200/960=1{,}25$ donne un minimum de **2 batteries**. Les six batteries suffisent donc dans les deux cas.

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — Comment modéliser le système Hélilock afin de représenter les mouvements et les liaisons entre ses composants, et vérifier la transformation du mouvement de rotation du moteur en mouvement de translation symétrique des mors ?

**Rappel de cours.** Une classe d’équivalence cinématique regroupe des pièces sans mouvement relatif dans le modèle retenu. Le graphe indique quelles classes sont reliées. Le schéma cinématique place en plus les liaisons et leurs axes par rapport aux pièces.

### QA.1

> [!INDICATION]
> Prenez le châssis comme référence. Repérez les pièces qui tournent ensemble et celles qui se déplacent en translation ensemble.

> [!INDICATION]
> Distinguez l’arbre du moteur de son corps fixé au support. Suivez aussi la remarque du DTS1 au sujet des pièces 8 et 9.

#### Solution

| Classe | Éléments associés à reporter sur le DRS1 | Rôle fonctionnel |
| --- | --- | --- |
| **E0** | Châssis (11), support moteur (12), corps du moteur (1), corps des paliers (10) et éléments de guidage (8 et 9, pris fixes selon le DTS1). | Constituer le bâti, tenir la vis et porter les guidages. |
| **E1** | Arbre tournant du moteur (1), accouplement (2) et vis trapézoïdale (3). | Entraîner la vis en rotation. |
| **E2** | Noix gauche (4) solidaire du mors gauche (6). | Traduire la rotation de la vis en déplacement du mors gauche. |
| **E3** | Noix droite (5) solidaire du mors droit (7). | Traduire la rotation de la vis en déplacement du mors droit. |
| **E4** | Patin d’hélicoptère. | Constituer l’élément extérieur à immobiliser. |

> [!METHODE]
> Une même référence de nomenclature peut désigner un sous-ensemble. Pour le moteur, attribuez chaque partie à la classe qui partage son mouvement. Le repère 1 correspond ainsi au corps dans E0 et à l’arbre dans E1.

### QA.2

> [!INDICATION]
> Parcourez le trajet des efforts, des paliers jusqu’au patin. Repérez pour chaque interface les deux classes en contact et la forme des surfaces en regard.

#### Solution

| Liaison entre classes | Nature des surfaces de contact à reporter sur le DRS2 |
| --- | --- |
| **E0–E1** | Portées cylindriques dans les paliers BK12/BF12 avec maintien axial de la vis. |
| **E1–E2** | Flancs du filetage trapézoïdal gauche (LH). |
| **E1–E3** | Flancs du filetage trapézoïdal droit (RH). |
| **E0–E2** | Guidage du chariot gauche sur les surfaces cylindriques des deux rails parallèles à $x$. |
| **E0–E3** | Guidage du chariot droit sur les surfaces cylindriques des deux rails parallèles à $x$. |
| **E2–E4** | Contact linéaire entre le V du mors gauche et le cylindre du patin. |
| **E3–E4** | Contact linéaire entre le V du mors droit et le cylindre du patin. |

Le bâti intervient à trois endroits. Il porte la vis et guide séparément chacun des deux mors. Le patin d’hélicoptère appartient à la classe extérieure E4, distincte des éléments de guidage repérés 9 dans la nomenclature.

### QA.3

> [!INDICATION]
> Avec le DTS3, comparez les mouvements du palier, du guidage rectiligne et du filetage sur l’axe de la vis.

> [!INDICATION]
> Dans le filetage, demandez-vous si un dispositif pourrait translater librement à angle fixé. Gardez la convention déjà imprimée sur les lignes mors–patin du DRS2.

#### Solution

| Liaison | Translations à cocher | Rotations à cocher | Type de liaison |
| --- | --- | --- | --- |
| E0–E1 | Aucune | $R_x$ | **Pivot d’axe $x$** |
| E1–E2 | $T_x$ | $R_x$ | **Hélicoïdale d’axe $x$, LH** |
| E1–E3 | $T_x$ | $R_x$ | **Hélicoïdale d’axe $x$, RH** |
| E0–E2 | $T_x$ | Aucune | **Glissière d’axe $x$** |
| E0–E3 | $T_x$ | Aucune | **Glissière d’axe $x$** |
| E2–E4 | 0 (non permanent) | 0 (non permanent) | **Appui linéaire de serrage** |
| E3–E4 | 0 (non permanent) | 0 (non permanent) | **Appui linéaire de serrage** |

Dans chaque liaison hélicoïdale, $T_x$ et $R_x$ sont liées par le pas du filetage. Le DRS2 indique « 0 (non permanent) » pour les appuis mors–patin, qui correspondent à l’état serré du modèle.

> [!PIEGE]
> Pour la liaison hélicoïdale, deux cases sont cochées sur le même axe. Le pas fixe le déplacement associé à une rotation donnée. Cela donne un seul degré de liberté.

### QA.4

> [!INDICATION]
> Dessinez un sommet par classe d’équivalence. Transformez chaque ligne du DRS2 en une arête portant le nom de la liaison.

#### Solution

Graphe des liaisons, toutes les liaisons de guidage et d’entraînement étant d’axe $x$.

```text
                                  E4
        ┌─────────────────────────┴─────────────────────────┐
  appui linéaire                                      appui linéaire
        │                                                   │
        E2 ─── hélicoïdale LH ─── E1 ─── hélicoïdale RH ─── E3
        │                         │                         │
    glissière                   pivot                   glissière
        │                         │                         │
        └──────────────────────── E0 ───────────────────────┘
```

Les deux arêtes vers E4 représentent les contacts temporaires lors du serrage.

> [!METHODE]
> Les deux boucles E0–E1–E2–E0 et E0–E1–E3–E0 rendent visible le rôle des guidages. Ajoutez ensuite le patin, qui reçoit un contact de chaque mors lorsqu’ils se ferment.

### QA.5

> [!INDICATION]
> Repérez sur le DRS3 les lignes qui portent la vis, le bâti et les mors. Associez à chaque case la paire de classes qu’elle relie.

> [!INDICATION]
> Utilisez dans le DTS3 les symboles plans qui font apparaître l’axe de la liaison. Vérifiez que le mouvement peut passer du moteur aux deux mors.

#### Solution

Sur le DRS3, la **ligne horizontale du milieu** représente la **vis E1** et la **ligne du bas** représente le **bâti E0**. Placer les symboles du DTS3 aux emplacements suivants.

| Emplacement sur le DRS3 | Symbole à placer |
| --- | --- |
| Sur la vis, sous le mors gauche E2 | Hélicoïdale $x$ (filetage LH, entre E1 et E2) |
| Sur la vis, sous le mors droit E3 | Hélicoïdale $x$ (filetage RH, entre E1 et E3) |
| Sur la vis, près du moteur, vers le bâti | Pivot $x$ (entre E1 et E0) |
| Sur le bâti, sous E2 et sous E3 | Une glissière $x$ pour chaque mors (entre E0 et E2, puis entre E0 et E3) |

```text
                  E4
          ┌──────⟨○⟩──────┐
          │ E2         E3 │
       ┌──┴──┐         ┌──┴──┐           ┌─────┐
E1 ────┤~~~~~├─────────┤~~~~~├─────────┼─┼─────┼─┼── Moteur
       └──┬──┘         └──┬──┘           └──┬──┘
          │               │                 │
       ┌──┴──┐         ┌──┴──┐              │
E0 ────┤     ├─────────┤     ├──────────────┘
       └─────┘         └─────┘
```

L’arbre du **moteur** entraîne la **vis E1** par l’accouplement. La vis entraîne chaque **noix**, solidaire de son **mors** E2 ou E3. Les deux V s’appuient sur le **patin E4** lorsque les mors se referment.

Pour recopier le DRS3, alignez les axes des deux liaisons hélicoïdales et du pivot sur l’axe horizontal de la vis. Orientez les deux glissières dans cette même direction. Les contacts avec E4 sont représentés en haut par les deux V au niveau du patin.

### QA.6

> [!INDICATION]
> Imaginez un seul tour de la vis, avec les noix guidées en translation. Comparez l’avance donnée par chaque filetage et le signe du déplacement.

#### Solution

La vis tourne d’un seul bloc et les guidages empêchent les noix de tourner avec elle. Les filetages LH et RH ont des pas de même valeur, $p=4\ \mathrm{mm}$, et de sens opposés. Pour $n$ tours comptés dans le sens du serrage et un axe $x$ orienté de gauche à droite,

$$\Delta x_{E2}=pn$$

$$\Delta x_{E3}=-pn$$

**Chaque tour fait avancer chaque mors de 4 mm vers le centre et réduit l’écartement de 8 mm.** En inversant la rotation, les mors s’écartent de façon symétrique.

> [!METHODE]
> Pour contrôler la symétrie, examinez la moyenne des positions des deux mors. Deux variations de même valeur et de signes opposés la maintiennent constante.

### QA.7

> [!INDICATION]
> Utilisez les déplacements obtenus à la question A.6 pour comparer le mouvement de chaque mors et celui du milieu entre eux.

#### Solution

**Oui, le système réalise un serrage symétrique.** Une même rotation de la vis impose aux deux mors des translations simultanées, opposées et de même amplitude. Le milieu entre les mors reste fixe, ce qui maintient le serrage centré sur le patin lorsque les mors sont positionnés symétriquement au départ.

## Partie B — Comment vérifier que les éléments mécaniques du système sont correctement dimensionnés pour assurer le maintien des patins de l’hélicoptère ?

**Rappel de cours.** Une force axiale sollicite une section perpendiculairement. En translation, la puissance d’une force parallèle au mouvement se calcule à partir de cette force et de la vitesse linéaire. En rotation, on utilise le couple et la vitesse angulaire. Ces deux expressions permettent de vérifier la cohérence du choix du moteur.

### QB.1

> [!INDICATION]
> Regardez la direction de la flèche appliquée au mors droit. Imaginez l’effort symétrique à gauche et isolez le tronçon de la vis compris entre les noix.

#### Solution

La figure de la partie B montre un effort dirigé vers l’extérieur sur le mors droit. Par symétrie, l’effort sur le mors gauche est de sens opposé. Les noix transmettent ces efforts suivant l’axe $x$ et tirent de part et d’autre du tronçon de vis qui les relie. **Ce tronçon est sollicité en traction axiale.** La vis est aussi sollicitée en torsion lorsqu’elle transmet le couple d’entraînement. Le DRS4 porte sur la contrainte axiale.

> [!METHODE]
> Deux actions axiales dirigées vers l’extérieur des extrémités du tronçon le tendent. Pour trouver l’effort interne sur une section, isolez un côté de la section et appliquez l’équilibre axial.

### QB.2

> [!INDICATION]
> Écrivez l’aire d’un disque à partir du diamètre fourni. Divisez ensuite l’effort à la section par l’aire et vérifiez l’unité.

#### Solution

Le DRS4 assimile la vis à une section circulaire de diamètre nominal $D$.

$$S=\frac{\pi D^2}{4}$$

$$\boxed{S\approx 201{,}1\ \mathrm{mm^2}}$$

L’effort axial dans le tronçon entre les noix a pour valeur $F$. L’unité $\mathrm{N/mm^2}$ correspond au MPa.

$$\sigma=\frac{F}{S}$$

$$\sigma\approx \frac{2\,000}{201{,}06}\ \mathrm{MPa}$$

$$\boxed{\sigma\approx 9{,}95\ \mathrm{MPa}}$$

> [!PIEGE]
> La formule de l’aire peut s’écrire avec le rayon. Si vous utilisez le diamètre, pensez au facteur 4 au dénominateur. Conserver les millimètres pour le diamètre conduit directement à des N/mm² pour la contrainte.

### QB.3

> [!INDICATION]
> Calculez la puissance mécanique fournie par un mors qui avance. Cherchez combien de mors travaillent en même temps.

#### Solution

Chaque mors se déplace à la vitesse de norme $v$ et fournit une force de norme $F$ suivant son mouvement. La puissance utile du système est la somme des puissances fournies par les deux mors.

$$P_{\text{utile}}=2Fv$$

$$P_{\text{utile}}=2\times 2\,000\times 0{,}01\ \mathrm{W}$$

$$\boxed{P_{\text{utile}}=40\ \mathrm{W}}$$

Chaque mors fournit 20 W. Dans le repère du bâti, les forces délivrées et les déplacements sont opposés d’un côté à l’autre. Pour chaque mors, la force qu’il fournit et sa propre vitesse sont de même sens. Les deux puissances utiles sont donc positives.

### QB.4

> [!INDICATION]
> Dans le DTS4, identifiez la force qui apparaît dans la formule, convertissez le pas et relevez le rendement de la vis.

> [!INDICATION]
> Servez-vous du bilan de puissance de la question B.3 pour vérifier combien de contributions au couple sont nécessaires lorsque le moteur entraîne les deux mors.

#### Solution

Le DTS4 donne le couple correspondant au serrage par un mors. Avec le pas $p$ en mètres et le rendement $\eta_{\text{vis–noix}}$ de 0,35,

$$C_{\text{un mors}}=\frac{Fp}{2\pi\eta_{\text{vis–noix}}}$$

$$\boxed{C_{\text{un mors}}\approx 3{,}64\ \mathrm{N\cdot m}}$$

Les deux mors chargent simultanément la même vis. Les deux couples résistants s’ajoutent, puisque la vis doit fournir la puissance calculée à la question B.3.

$$C_{\text{moteur}}=2C_{\text{un mors}}$$

$$\boxed{C_{\text{moteur}}\approx 7{,}28\ \mathrm{N\cdot m}}$$

On peut retrouver le couple total en remontant le bilan de puissance. La vis reçoit au moteur une puissance de rotation égale au produit du couple moteur par $\omega_2$. Le mécanisme n’en délivre qu’une fraction de 0,35 aux mors.

$$C_{\text{moteur}}=\frac{P_{\text{utile}}}{\eta_{\text{vis–noix}}\omega_2}$$

Avec 40 W et 15,7 rad·s⁻¹, on retrouve environ 7,28 N·m, cohérent avec les 7,3 N·m utilisés dans la partie commune.

### QB.5

> [!INDICATION]
> Comparez la colonne des couples admissibles aux résultats de la question B.4, en précisant le nombre de mors entraînés.

#### Solution

Pour entraîner les deux mors, il faut un couple admissible d’au moins 7,28 N·m. **Le FY56ED420A (8,00 N·m)** est le modèle du DTS5 qui satisfait ce critère, avec une marge d’environ 0,72 N·m. Pour la seule charge d’un mors (3,64 N·m), le premier modèle suffisant serait le FY56EC350A (4,40 N·m).

> [!PIEGE]
> Effectuez le choix avec une précision suffisante. Même pour un seul mors, 3,60 N·m reste inférieur au résultat de 3,64 N·m. Avec les deux mors, le tableau donne un seul modèle admissible.

### QB.6

> [!INDICATION]
> Utilisez des valeurs de limite élastique et de contrainte dans la même unité. Comparez leur rapport au coefficient conseillé.

#### Solution

Le coefficient de sécurité réel demandé sur le DRS4 est le rapport entre la limite élastique de l’acier et la contrainte axiale calculée.

$$S_{\text{réel}}=\frac{R_e}{\sigma}$$

$$S_{\text{réel}}\approx\frac{350}{9{,}95}$$

$$\boxed{S_{\text{réel}}\approx 35{,}2}$$

Ce coefficient est supérieur à 3. **La vis satisfait le critère de résistance axiale du DRS4** sur la section nominale retenue.

Le coefficient est sans unité. On peut vérifier le même critère en divisant la limite élastique par le coefficient conseillé. La contrainte admissible ainsi obtenue est d’environ 117 MPa, bien supérieure à la valeur calculée pour la vis.

## Bilan

Sur une étude de plateforme, justifiez une décision avec un critère chiffré et son effet sur l’usage. Le cas des trajectoires illustre la prise en compte des populations exposées. Le balisage montre comment vérifier un nombre minimal, un espacement puis une consommation.

- Pour une **trame série**, repérez les bits d’encadrement, reconstituez le poids des bits de données et convertissez chaque octet avant d’interpréter le caractère.
- Pour une **chaîne de puissance**, indiquez sur quel maillon vous raisonnez, puis utilisez les rendements pour passer de la sortie à l’entrée. Cette démarche s’applique autant au nombre de batteries qu’au dimensionnement du moteur.
- Pour une **modélisation cinématique**, retrouvez d’abord les ensembles qui se déplacent d’un seul bloc. Reportez ensuite les liaisons et leurs axes. Deux filetages opposés peuvent imposer des translations symétriques à partir d’une rotation unique.
- Pour une **vérification mécanique**, justifiez l’effort dans une section et précisez l’aire utilisée. Additionnez les puissances des branches simultanément entraînées, puis comparez le couple obtenu et le coefficient de sécurité à leurs critères respectifs.

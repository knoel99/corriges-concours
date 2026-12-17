# DNB Générale — Sciences 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/19efb64870fc6dc176fad325748767f0809e5eab#diff-53faab2f03632a9a5b856a03ab1a647d429ffb2116a81cb836d0bec389a1e3d7) |

## Présentation du sujet

L’épreuve dure une heure et compte pour 50 points. Les sciences de la vie et de la Terre et la technologie disposent chacune de 30 minutes et valent chacune 25 points. Les deux disciplines sont traitées sur la même copie, avec les deux annexes de technologie à rendre.

En SVT, le sujet étudie la symbiose des coraux et les conséquences du réchauffement des eaux. En technologie, il porte sur le fonctionnement d’un robot collecteur de déchets flottants et sur le choix du matériau de sa coque.

## Sciences de la vie et de la Terre

### Q1

#### Solution

Les zooxanthelles vivent dans les cellules des polypes. Grâce à la photosynthèse, elles fournissent aux polypes des molécules riches en carbone et du dioxygène. Les polypes leur offrent un milieu protégé des prédateurs et des conditions stables pour se multiplier. Les algues utilisent aussi les déchets azotés et phosphatés des polypes comme source d’éléments minéraux.

**Cette association est une symbiose car chacun des deux partenaires en tire un bénéfice.**

### Q2

#### Solution

On lit la hauteur des barres du document 2 sur l’axe gradué en millions de zooxanthelles par cm² de polype. Le graphique donne environ **0,51 million par cm² à 27 °C**, **0,47 million par cm² à 30 °C** et **0,20 million par cm² à 32 °C**.

**Le nombre de zooxanthelles par cm² de polype diminue quand l’eau se réchauffe**, avec une baisse particulièrement marquée entre 30 et 32 °C.

### Q3

#### Solution

Pour chacun des types de coraux, hébergeant des zooxanthelles A, B ou C, répartir des fragments comparables et initialement sains entre deux aquariums d’eau de mer. Maintenir un aquarium à **32 °C** et l’aquarium témoin à **27 °C**, température de référence prise dans le document 2. Utiliser les bains thermostatés et vérifier la température à l’aide des thermomètres. Garder les autres conditions identiques, notamment l’éclairage et la salinité.

Suivre pendant plusieurs semaines la coloration des coraux et la survie des polypes. Comparer chaque lot chauffé avec son témoin de même type, puis comparer les lots chauffés entre eux. **Retenir les coraux restés vivants et colorés à 32 °C lorsque le témoin correspondant est lui aussi resté en bon état.**

### Q4

#### Solution

Le réchauffement climatique élève la température des eaux de surface. Le document 2 montre que le nombre de zooxanthelles diminue quand l’eau se réchauffe. Si les coraux perdent leurs algues, ils blanchissent et reçoivent moins de molécules riches en carbone issues de la photosynthèse. Si cette situation persiste, les polypes peuvent mourir et le récif se dégrader.

- **Pêche.** À La Réunion, la dégradation des récifs liée au réchauffement réduit les lieux où les poissons se reproduisent et où leurs jeunes grandissent. Les populations de poissons pêchés peuvent alors diminuer, ce qui menace les prises et les revenus des familles qui vivent de la pêche.
- **Plongée.** Le réchauffement menace les coraux qui abritent des espèces marines, dont certaines sont rares ou menacées. Avec une faune marine moins diversifiée, les sites de plongée peuvent perdre de leur attrait et les clubs qui en dépendent peuvent avoir moins de clients.

L’expérience proposée avec le matériel du document 3 vise à repérer des coraux capables de supporter une eau plus chaude afin de pouvoir les multiplier et les réintroduire.

## Technologie

### Q1

#### Solution

**Fonction d’usage** — Collecter de façon autonome les déchets flottant à la surface de l’eau.

Le tri et le recyclage des déchets collectés contribuent à économiser des ressources naturelles non renouvelables, à limiter les émissions de gaz à effet de serre et à protéger la faune et la flore aquatiques de la pollution par les déchets.

### Q2

#### Solution

| Emplacement dans l’annexe 1 | Terme à inscrire |
| --- | --- |
| À gauche, en face de « Déchets » | Capteur de mesure de courant |
| À gauche, en face d’« Intensité lumineuse » | Capteur de luminosité |
| Grand bloc vertical au centre | Interface programmable |
| En bas, à l’entrée « Énergie » | Batterie |
| Premier bloc à droite du module de puissance | Moteurs électriques |
| Dernier bloc à droite, avant « Eau » | Hélices |

Les capteurs transmettent leurs mesures à l’interface, qui commande le module de puissance. La batterie fournit l’énergie électrique distribuée par ce module aux moteurs. Les moteurs entraînent les hélices.

### Q3

#### Solution

| Case à compléter dans l’annexe 2 | Réponse |
| --- | --- |
| Grandeur comparée à 80 | `VarA` |
| Destination du premier bloc « aller à » | `Base` |
| Premier message envoyé à tous | « vider les déchets » |
| Seuil du test `VarB < …` | `50` |
| Action sur le signal lumineux si `VarB < 50` | `Activer` |
| Second message envoyé à tous | « intensité lumineuse insuffisante » |
| Dernier « sinon » | Effectuer le cycle de déplacement |

Le programme teste d’abord le courant. Il examine la luminosité lorsque le courant est inférieur ou égal à 80 A.

### Q4

#### Solution

La masse $m$ de la coque s’obtient avec le volume $V$ de la pièce et la masse volumique $\rho$ du matériau.

$$
m = \rho V
$$

La masse obtenue est en grammes. On la convertit en kilogrammes avant de calculer les émissions $E$ à partir des émissions $e$ par kilogramme de matière.

$$
E = m_{\mathrm{kg}}\,e
$$

| Calcul demandé | Aluminium recyclé | Composite (fibre de carbone) |
| --- | ---: | ---: |
| Masse en g | $2\,500 \times 2{,}7$ soit 6 750 g | $1\,800 \times 1{,}7$ soit 3 060 g |
| Masse en kg | **6,75 kg** | **3,06 kg** |
| Calcul des émissions en g | $6{,}75 \times 560$ | $3{,}06 \times 2\,600$ |
| Émissions pour la coque | **3 780 g** | **7 956 g** |

**On choisit l’aluminium recyclé.** Ses émissions de gaz à effet de serre pour la coque entière sont inférieures à celles du composite.

## Bilan

Le réchauffement de l’eau peut fragiliser la symbiose des coraux, puis affecter la biodiversité des récifs et les activités qui en dépendent. L’essai avec témoins teste la résistance des coraux à 32 °C. Pour le robot, les mesures de courant et de luminosité commandent le retour à la base, et le calcul des émissions pour la coque entière conduit au choix de l’aluminium recyclé.

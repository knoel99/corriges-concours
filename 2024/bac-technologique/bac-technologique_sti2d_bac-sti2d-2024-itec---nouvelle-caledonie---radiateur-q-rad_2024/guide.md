# Bac technologique STI2D — Bac STI2D 2024 ITEC - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6af3824d685031b69678007019e6e27e14a8b943#diff-7e4363e09c55070975c9e55a8c18eaa56af13035a636f010c826dea36e8803b4) |

## Présentation du sujet

Cette épreuve de 4 heures comporte 26 questions. La calculatrice est autorisée selon les modalités de l’énoncé. Les deux parties se traitent dans l’ordre de son choix, sur des copies séparées. Les documents réponses sont à rendre.

- **Partie commune, 12 points et 2 h 30 conseillées.** Le Q.RAD transforme la chaleur dégagée par les processeurs en service de chauffage. L’étude enchaîne analyse fonctionnelle, modélisation des pertes par la fenêtre, régulation par seuils, décodage d’un relevé de consommation et comparaison des dissipateurs.
- **Partie spécifique ITEC, 8 points et 1 h 30 conseillée.** Le drone d’intérieur sert de support à un bilan de forces, au tracé de la montée, à l’étude des rendements et au dimensionnement d’une grille de protection.

Les questions de calcul direct Q2.2, Q2.6 et QB.1 permettent d’avancer rapidement. Prévoir du temps pour compléter les tracés de Q2.5 et QB.2 et pour compléter le schéma cinématique de QA.2. Les résultats tributaires d’une lecture graphique sont donnés à la précision permise par les courbes du sujet.

## Partie commune — Le radiateur numérique Q.RAD, une solution de chauffage innovante

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

Cette partie suit deux points de vue du DT1.3, celui de l’occupant qui règle le chauffage et celui du client qui demande du calcul. Le tableau comparatif s’appuie sur leurs usages, puis la chaîne de puissance explique comment cette chaleur arrive dans la pièce.

### Q1.1

> [!INDICATION]
> Repérer dans le DT1.1 les effets du radiateur sur la consommation de ressources, le coût des services et le confort dans le logement.

#### Solution

- **Pilier environnemental** — La chaleur dégagée par les processeurs sert au chauffage du logement. Pour les calculs déportés, ce réemploi réduit à la fois les besoins de refroidissement en centre de données et les besoins d’un chauffage séparé.
- **Pilier économique** — Carnot Computing vend du temps de calcul. Le DT1.1 indique un tarif de 0,25 € par heure, inférieur à celui des centres de données dans le cadre de l’étude. Les occupants bénéficient du remboursement de la consommation électrique du Q.RAD.
- **Pilier social** — Les occupants disposent d’une chaleur douce et silencieuse et peuvent régler le chauffage au moyen d’un écran tactile ou de l’application.

### Q1.2

> [!INDICATION]
> Pour estimer une surface moyenne, prendre le milieu de chacune des deux plages annoncées.

> [!INDICATION]
> Pour chaque signe, préciser le service évalué. Comparer la puissance de chauffe, la dépense électrique à l’usage et le prix d’achat selon leurs unités respectives.

#### Solution

Dans le DR1.1, la ligne « Puissance » compare la puissance de chauffe disponible. Le bilan énergétique porte sur la fourniture conjointe du chauffage et du calcul.

| Critère du DR1.1 | Radiateur numérique | Radiateur basse consommation |
| --- | --- | --- |
| Puissance maximale de chauffe | − (500 W) | + (1 500 W) |
| Chaleur douce | = | = |
| Pilotage à distance | = (application dédiée) | = (option fréquente, DT1.2) |
| Surface de chauffage moyenne | + (20,5 m², milieu de la plage 14 à 27 m²) | − (17 m², milieu de la plage 15 à 19 m²) |
| Économies d’énergie pour le chauffage et le calcul | + (chaleur de calcul réemployée) | − (chauffage séparé du calcul) |
| Prix d’achat | − (4 000 €) | + (400 à 2 000 €) |

**Pour l’occupant, le Q.RAD offre une plage de surface annoncée plus étendue et une consommation électrique remboursée.** La comparaison des kWh consommés dans une même pièce demanderait des durées de marche ou des relevés dans les mêmes conditions.

> [!PIEGE]
> Une puissance maximale élevée donne plus de marge pour chauffer une pièce très déperditive. Une puissance appelée faible est avantageuse si elle couvre les besoins. Pour comparer les consommations du seul chauffage, il faut tenir compte du temps de fonctionnement et des déperditions de la même pièce. Les signes du tableau supposent la convention annoncée pour chaque critère.

### Q1.3

> [!INDICATION]
> Suivre la puissance dans le diagramme de blocs internes. Repérer le composant qui dégage la chaleur et celui qui est relié à la pièce chauffée.

#### Solution

Dans le DR1.2, **Convertir** est assuré par **les processeurs des cartes mères**, qui dégagent de la chaleur en exécutant les calculs. **Transmettre** est assuré par **le dissipateur thermique**, qui évacue cette chaleur vers la pièce.

> [!METHODE]
> Dans une chaîne de puissance, « convertir » fait passer d’une forme de puissance à une autre. « Transmettre » l’achemine vers l’élément sur lequel le système agit.

### Q1.4

> [!INDICATION]
> Placer d’abord la conversion au bon endroit dans la chaîne. Identifier ensuite la puissance portée par chaque flèche de part et d’autre de ce bloc.

#### Solution

| Flèche du DR1.2 | Nature du flux de puissance |
| --- | --- |
| Réseau électrique → Alimenter | Électrique |
| Alimenter → Distribuer | Électrique |
| Distribuer → Convertir | Électrique |
| Convertir → Transmettre | Thermique |

La puissance transmise par le dissipateur au local est également **thermique**.

> [!PIEGE]
> Les ordres du microcontrôleur et les données Internet appartiennent à la chaîne d’information. La question demande d’étiqueter les flèches de puissance, en suivant le chemin depuis le réseau électrique jusqu’au local.

### Q1.5

> [!INDICATION]
> Pour distinguer amélioration et rupture, examiner quels services les deux types d’usagers obtiennent du même appareil.

#### Solution

Le Q.RAD utilise les processeurs à la fois comme unités de calcul et comme sources de chaleur. Le calcul vendu aux clients finance le chauffage dont bénéficie l’occupant. Cette association de deux usages dans un seul système constitue **une innovation de rupture pour le produit de chauffage**.

> [!METHODE]
> Une innovation incrémentale améliore un service existant par étapes. Pour argumenter ici, relier la qualification à la fonction de calcul distribuée et au réemploi de sa chaleur dans la pièce. La forme du radiateur et le réglage de la température décrivent des caractéristiques complémentaires.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

Les premières questions relient la géométrie d’une paroi à ses pertes thermiques et les températures à une commande par seuils. La seconde moitié suit un relevé de consommation puis compare des matériaux. Vérifier à chaque changement de document la grandeur mesurée et l’unité utilisée.

### Q2.1

> [!INDICATION]
> Descendre du bloc « Mur 2 » au bloc « Conduction 1 » dans le DT1.5. Lire le nom des variables dans la fenêtre des paramètres.

#### Solution

Le bloc « Conduction 1 » du Mur 2 (DT1.5) utilise les paramètres suivants.

| Champ du modèle | Paramètre du Mur 2 |
| --- | --- |
| Surface | `long_mur*haut_mur` |
| Épaisseur | `larg_beton` |
| Conductivité thermique | `coef_cond_beton` |

> [!METHODE]
> Ouvrir le bon sous-système est la première étape d’un paramétrage. Les intitulés des champs restent les mêmes pour le mur et la fenêtre, mais les variables qui les renseignent dépendent de la paroi. Identifier les unités du masque du bloc permet de distinguer longueur, aire et conductivité.

### Q2.2

> [!INDICATION]
> Repérer la fenêtre dans le DT1.6 et convertir ses dimensions si nécessaire. Identifier la couche de vitrage représentée par un bloc de conduction.

#### Solution

La surface est le produit de la largeur de la fenêtre, 1,70 m, par sa hauteur, 1,10 m.

$$S = L_\mathrm{f}\,h_\mathrm{f}$$

$$\boxed{S = 1{,}87\ \mathrm{m^2}}$$

L’épaisseur à renseigner pour cette conduction à travers une vitre vaut **0,04 m**. Le champ de conductivité du DR1.3 porte déjà `coef_cond`.

Le modèle de la fenêtre du DT1.5 contient deux blocs de conduction. Dans « Conduction 1 », l’épaisseur correspond à la vitre modélisée par ce seul bloc. Le calcul d’aire s’appuie sur les deux dimensions de la fenêtre. Les dimensions de la porte vitrée servent à un autre sous-système.

### Q2.3

> [!INDICATION]
> Comparer d’abord les amplitudes des courbes, puis la position de la courbe intérieure par rapport à la consigne au cours de la journée.

> [!INDICATION]
> Écrire la puissance conduite en fonction des trois paramètres du DR. Déterminer leur effet un par un pour le même écart de température.

#### Solution

Dans le DT1.7, **la température intérieure reste proche de la consigne tracée**, voisine de 19 °C. Elle lui est légèrement inférieure une grande partie de la journée et la dépasse un peu au milieu de l’après-midi. Elle varie entre 18 et 19,5 °C environ. Les 19,5 °C souhaités par l’occupant ne sont donc pas maintenus toute la journée.

La température extérieure varie davantage. Elle descend vers 3 à 4 °C au petit matin et avoisine 19,5 °C au maximum, moment où les courbes intérieure et extérieure se rejoignent presque.

Pour la conduction dans une vitre, la puissance thermique transférée en valeur absolue, à écart de température $|\Delta\theta|$ fixé entre ses faces, s’écrit avec la conductivité $\lambda$, la surface $S$ et l’épaisseur $e$.

$$|\Phi| = \frac{\lambda S}{e}\,|\Delta\theta|$$

| Paramètre du DR1.3 | Sens | Justification |
| --- | --- | --- |
| Conductivité thermique | **−** | Une conductivité plus faible réduit le transfert de chaleur. |
| Épaisseur | **+** | Une vitre plus épaisse augmente la résistance à la conduction. |
| Surface | **−** | Une surface vitrée plus petite réduit le flux thermique associé. |

La résistance thermique de conduction d’une paroi homogène augmente avec l’épaisseur et diminue lorsque la conductivité ou la surface augmente.

$$R_\mathrm{th} = \frac{e}{\lambda S}$$

> [!METHODE]
> Pour lire une simulation de température, relever au moins une période où la sollicitation extérieure est forte et une période où elle est faible. Comparer la réponse intérieure à la consigne tracée, puis distinguer cette observation du réglage de 19,5 °C demandé dans la mise en situation.

### Q2.4

> [!INDICATION]
> Placer les tests du seuil le plus élevé au plus bas. Un « non » impose déjà une borne supérieure à l’écart.

> [!INDICATION]
> Repérer sur le DR1.4 le chemin suivi lorsqu’aucun des tests n’est vérifié. Examiner aussi ce qui se passe exactement à chaque seuil.

#### Solution

Après lecture de $\theta_a$ et de $\theta_c$, le DR1.4 calcule leur écart.

$$\varepsilon = \theta_c-\theta_a$$

| Test effectué si les précédents ont donné « non » | Affectation à la fréquence d’utilisation |
| --- | --- |
| $\varepsilon > 2\,^\circ\mathrm{C}$ | $F_u = 1\,F_\mathrm{max}$ |
| $\varepsilon > 1\,^\circ\mathrm{C}$ | $F_u = 0{,}80\,F_\mathrm{max}$ |
| $\varepsilon > 0{,}5\,^\circ\mathrm{C}$ | $F_u = 0{,}60\,F_\mathrm{max}$ |
| Dernière branche « non » | $F_u = 0{,}40\,F_\mathrm{max}$ |

La dernière branche du DR1.4 couvre tout écart inférieur ou égal à 0,5 °C, y compris une température ambiante supérieure à la consigne. Elle fixe ainsi le traitement des faibles écarts positifs, que la dernière ligne du tableau de l’énoncé laisse indéterminé.

Le second losange peut se limiter au seuil de 1 °C, car la borne de 2 °C est déjà acquise. À l’égalité avec le seuil testé, suivre la branche « non ».

> [!PIEGE]
> Prendre la valeur absolue de l’écart commanderait une fréquence élevée dans une pièce trop chaude. Le signe de l’écart indique si la température ambiante est en dessous ou au-dessus de la consigne.

### Q2.5

> [!INDICATION]
> À une heure donnée, lire la consigne sur les marches et la température ambiante sur la courbe pointillée. Calculer un écart signé.

> [!INDICATION]
> Entre deux sauts de consigne, exprimer la température ambiante correspondant à un seuil d’écart. Reporter l’heure à laquelle la courbe franchit ce niveau.

#### Solution

On lit les deux températures aux heures du DR1.5. La différence « désirée moins ambiante » fixe la fréquence par la règle de Q2.4. Les valeurs ambiantes lues sur la courbe sont approchées.

| Heure | Température désirée (°C) | Température ambiante (°C) | Écart (°C) | Fréquence |
| --- | ---: | ---: | ---: | ---: |
| 6 h 15 | 16,5 | 16,3 | 0,2 | 40 % |
| 6 h 45 | 19,5 | 16,3 | 3,2 | 100 % |
| 7 h 15 | 19,5 | 17,2 | 2,3 | 100 % |
| 7 h 45 | 19,5 | 18,6 | 0,9 | 60 % |
| 8 h | 19,5 | 19,0 | 0,5 | 40 % |
| 8 h 30 | 19,5 | 19,5 | 0,0 | 40 % |
| 9 h | 16,5 | 19,7 | −3,2 | 40 % |
| 9 h 30 | 16,5 | 19,3 | −2,8 | 40 % |
| 10 h 30 | 16,5 | 17,5 | −1,0 | 40 % |

Entre les deux changements de consigne, les températures ambiantes de bascule sont 17,5 °C, 18,5 °C et 19,0 °C. Le chronogramme se trace en paliers horizontaux séparés par des sauts verticaux.

| Intervalle sur le DR1.5 | Palier |
| --- | ---: |
| De 6 h à 6 h 45 | 40 % |
| De 6 h 45 à environ 7 h 20 | 100 % |
| D’environ 7 h 20 à environ 7 h 43 | 80 % |
| D’environ 7 h 43 à environ 8 h | 60 % |
| D’environ 8 h à 11 h, dernière consigne prolongée | 40 % |

**La fréquence la plus utilisée est 40 % de la fréquence maximale.** La baisse de consigne à 9 h maintient le radiateur sur ce palier.

Le palier à 80 % se trouve entre deux heures du tableau. Il apparaît quand on exploite la courbe continue de température ambiante pour repérer les franchissements de seuil.

Le palier à 40 % occupe environ 45 minutes en début de matinée puis environ 3 heures en fin de matinée, soit environ 3 h 45 au total. Cette durée permet de conclure à partir du chronogramme.

> [!METHODE]
> Un chronogramme se lit sur l’axe du temps. Pour comparer la durée passée dans deux états, additionner la longueur de leurs intervalles. Les colonnes d’un tableau de points peuvent être irrégulièrement espacées.

### Q2.6

> [!INDICATION]
> Identifier la durée de calcul et exprimer la puissance moyenne en kilowatts pour obtenir l’énergie en kWh.

> [!INDICATION]
> Traiter ensuite la consommation par jour comme un débit d’énergie. Chercher la durée qui donne l’énergie totale calculée.

#### Solution

À puissance moyenne $P$ pendant la durée $t$, l’énergie d’un radiateur s’obtient par la relation suivante.

$$E = Pt$$

Avec 0,425 kW pendant 5 000 h, on obtient la consommation suivante.

$$\boxed{E = 2\,125\ \mathrm{kWh}}$$

En utilisant les 10 kWh consommés par jour indiqués dans la question, le nombre de jours $N$ vaut le quotient de cette énergie par la consommation journalière $E_\mathrm{jour}$.

$$N = \frac{E}{E_\mathrm{jour}}$$

$$\boxed{N = 212{,}5\ \text{jours}}$$

Il faut donc **environ 213 jours** pour un radiateur.

> [!METHODE]
> Une puissance moyenne de 425 W correspond à une énergie de 0,425 kWh pour une heure de fonctionnement. Les 5 000 heures se rapportent au temps de calcul. Les 10 kWh par jour forment une autre donnée du sujet, arrondie, qui sert à l’estimation de la durée en jours.

### Q2.7

> [!INDICATION]
> Compter toutes les combinaisons du dernier octet. Examiner le rôle des deux configurations où ses bits sont tous égaux.

> [!INDICATION]
> Dans le DT1.8, repérer le champ source. Convertir chaque octet séparément en utilisant les positions de poids 16 et 1.

#### Solution

Seul le dernier octet identifie la machine, soit $2^8$ combinaisons. L’adresse **192.168.23.0** désigne le réseau et **192.168.23.255** est réservée à la diffusion. Le nombre maximal de machines adressables se calcule ainsi.

$$N_\mathrm{max} = 2^8-2$$

Il y a **254 adresses utilisables** de .1 à .254. Les **240 radiateurs sont adressables**.

Dans le DT1.8, l’adresse source est codée par `C0 A8 00 16`. Chaque octet comporte deux chiffres en base 16.

| Octet hexadécimal | Calcul en base 10 | Octet décimal |
| --- | --- | ---: |
| `C0` | $12\times16$ | 192 |
| `A8` | $10\times16+8$ | 168 |
| `00` | $0$ | 0 |
| `16` | $1\times16+6$ | 22 |

L’adresse source de la trame est **192.168.0.22**. La trame d’exemple et le réseau d’installation ont des troisièmes octets différents.

Le masque correspondant est 255.255.255.0. Une fois les 240 radiateurs installés, 14 adresses d’hôtes restent disponibles pour d’autres équipements.

> [!PIEGE]
> Le réseau cible est décrit dans le texte, tandis que l’adresse source se lit dans la trame. Conserver la troisième valeur décodée de la trame quand on écrit cette adresse.

### Q2.8

> [!INDICATION]
> Suivre le champ de type 07 dans le DT1.8. L’octet suivant indique combien d’octets de données doivent être lus.

> [!INDICATION]
> Convertir le compteur en base 10, puis exprimer une énergie à partir du nombre d’impulsions par kWh. Dans le calcul du taux, choisir la consommation avant le changement comme référence.

#### Solution

Le champ de comptage énergétique sur quatre octets, après l’en-tête `07 04`, vaut **`00 00 07 62`** en hexadécimal. Le nombre d’impulsions $n$ se calcule en base 16.

$$n = 7\times16^2 + 6\times16 + 2$$

$$n = 1\,890$$

Avec $k$ le facteur de comptage de 300 impulsions par kWh, on calcule la consommation du nouveau relevé journalier.

$$E_\mathrm{nouvelle} = \frac{n}{k}$$

$$\boxed{E_\mathrm{nouvelle} = 6{,}3\ \mathrm{kWh}\ \text{par jour}}$$

Le gain relatif se calcule par rapport aux 10 kWh par jour de départ.

$$g = \frac{E_\mathrm{initiale}-E_\mathrm{nouvelle}}{E_\mathrm{initiale}}$$

$$\boxed{g = 37\,\%}$$

Les zéros de tête préservent le format de quatre octets. L’écart d’énergie de 3,7 kWh par jour, rapporté à la référence, donne le gain relatif affiché.

### Q2.9

> [!INDICATION]
> Tracer mentalement une horizontale au seuil de conductivité et une verticale au seuil de prix. Chercher leur région commune.

> [!INDICATION]
> Si les domaines sont difficiles à distinguer, recouper les étiquettes près de cette région avec les familles documentées dans le DT1.10.

#### Solution

Sur le DT1.9, les deux critères se traduisent par une sélection **à gauche de 10 €/kg** et **au niveau ou au-dessus de 100 W·m⁻¹·°C⁻¹**. Les trois familles attendues, identifiables par recoupement des étiquettes du DT1.9 avec le tableau DT1.10, sont **les alliages d’aluminium, de magnésium et de cuivre**. Les limites graphiques des domaines, notamment près de 10 €/kg, restent illisibles sur le document disponible.

> [!METHODE]
> Les axes du diagramme d’Ashby sont logarithmiques. Deux graduations principales successives correspondent à un facteur dix. On retient les domaines qui rencontrent la région admissible, puis on vérifie les deux propriétés pour la nuance choisie. Le DT1.10 permet le calcul carbone par famille à l’étape suivante.

### Q2.10

> [!INDICATION]
> Utiliser la masse volumique pour passer du volume d’un dissipateur à sa masse. Appliquer ensuite le facteur d’émission par kilogramme.

#### Solution

Pour le volume imposé $V$ de 2,5 dm³, la masse $m$ dépend de la masse volumique $\rho$. L’empreinte $I_c$ se calcule ensuite avec le facteur d’émission massique $f_c$ du DT1.10.

$$m = \rho V$$

$$I_c = m f_c$$

| Alliage | Masse volumique (kg/dm³) | Facteur (kg CO₂/kg) | Masse (kg) | Empreinte (kg CO₂) |
| --- | ---: | ---: | ---: | ---: |
| Aluminium | 2,7 | 12,5 | 6,75 | 84,4 |
| Magnésium | 1,8 | 23,5 | 4,50 | 105,8 |
| Cuivre | 8,9 | 5,3 | 22,25 | 117,9 |

**L’alliage d’aluminium minimise l’empreinte carbone du dissipateur**, sur la base du volume donné et de l’indicateur du DT1.10.

> [!PIEGE]
> À volume fixé, la masse varie d’un matériau à l’autre. Le cuivre a le facteur d’émission massique le plus faible des trois. Sa masse volumique élevée entraîne l’empreinte par dissipateur la plus forte dans ce calcul.

### Q2.11

> [!INDICATION]
> Pour chaque type de logement, mettre en relation déperditions, puissance requise et fréquence de calcul. Distinguer l’intérêt pour l’occupant et pour l’exploitant.

#### Solution

Dans un **logement neuf bien isolé**, la demande de chauffage est plus faible. Les 500 W du Q.RAD ont davantage de chances de couvrir le besoin de la pièce, et la dépense électrique de chauffage baisse. La régulation sollicite toutefois moins souvent les fréquences élevées, ce qui réduit le débit de calcul disponible pour l’exploitant.

Dans un **logement ancien plus déperditif**, la chaleur récupérée rend davantage de service et les processeurs peuvent fonctionner plus souvent à fréquence élevée. Il faut comparer les déperditions de la pièce à la puissance du Q.RAD pour déterminer si un appoint ou une isolation complémentaire est nécessaire.

Le Q.RAD peut aussi équiper **des bureaux, des établissements scolaires ou des bibliothèques** disposant d’une connexion réseau et d’un besoin de chauffage.

Le palier à 40 % assure encore une activité informatique. Pour estimer la rentabilité, il faudrait rapprocher les heures de calcul facturées des dépenses d’électricité remboursées au fil de la saison.

## Partie spécifique — Innovation technologique et éco-conception du drone de surveillance d’intérieur

## Partie A — Comment se comporte le drone en vol stationnaire ?

Un schéma cinématique indique les mouvements autorisés entre solides. Un bilan de forces se construit ensuite sur le drone complet. Au repos, la somme des forces et la somme de leurs moments doivent être nulles. Une poussée supérieure au poids donne une résultante ascendante.

### QA.1

> [!INDICATION]
> Associer une solution à chaque besoin. Chercher dans les diagrammes ce qui filme, transmet les images, permet de se déplacer et protège les personnes.

#### Solution

La **caméra embarquée** filme en vol et la transmission **Wi-Fi** permet de communiquer les vidéos. Les rondes paramétrables et le déclenchement automatique en cas d’intrusion répondent au besoin de surveiller plusieurs pièces. Le DTS2.1 indique une vidéo en 720p à 60 images par seconde.

La **cage de protection** limite le risque de contact avec les hélices. Le lidar contribue à la détection des obstacles et le DTS2.2 prévoit un déplacement à faible vitesse. La connexion protégée par mot de passe est une exigence de sécurisation de l’accès aux images.

L’envoi des vidéos et le visionnage en direct servent à vérifier une alerte à distance. Le DTS2.1 indique aussi un gyroscope, un accéléromètre et un altimètre qui fournissent des mesures pour le pilotage autonome.

> [!METHODE]
> Le diagramme d’exigences décrit le résultat demandé, comme le vol à faible vitesse. Le diagramme de définition de blocs inventorie les solutions matérielles, comme la caméra et le lidar. Justifier un choix consiste à relier ces deux lectures.

### QA.2

> [!INDICATION]
> Regrouper les stators fixés avec le châssis. Identifier le seul mouvement relatif d’un ensemble hélice-rotor en observant son axe.

> [!INDICATION]
> Pour le poids, utiliser la masse en kilogrammes et préciser le point d’application, la direction et le sens de la force.

#### Solution

Sur le DRS2.1, les stators sont solidaires de la base $D$. Chacun des ensembles hélice-rotor est en **liaison pivot avec la base**, suivant un axe vertical passant par le centre de son moteur et parallèle à $Oy$.

Sur chacun des quatre cylindres déjà dessinés, tracer l’axe du rotor et marquer les deux arrêts axiaux par un trait transversal de chaque côté du cylindre, comme sur le symbole de pivot du DTS2.3. Indiquer le sens de rotation par une flèche courbe en prenant pour référence la flèche du DRS2.1.

| Ensemble | Emplacement en projection sur le plan horizontal | Sens de rotation indiqué |
| --- | --- | --- |
| H1 | Côté $x$ négatif, $z$ positif | Positif |
| H2 | Côté $x$ négatif, $z$ négatif | Négatif |
| H3 | Côté $x$ positif, $z$ négatif | Positif |
| H4 | Côté $x$ positif, $z$ positif | Négatif |

La masse indiquée par le DTS2.1 pour le drone est de 550 g, soit 0,550 kg. On calcule son poids avec $g$ de 9,81 m·s⁻².

$$P = mg$$

$$\boxed{P \simeq 5{,}40\ \mathrm{N}}$$

Le DRS2.1 ne repère pas le centre de gravité $G$. Avec les cotes du DTS2.4, on le place dans le plan $(Oxy)$, à 9 mm vers les $x$ négatifs et à 18 mm vers le bas à partir de $O$.

Sur le schéma, tracer **depuis le centre de gravité $G$** une flèche verticale dirigée vers le bas, dans le sens opposé à $\vec{y}$.

$$\vec{P} = -mg\,\vec{y}$$

Un pivot laisse une seule mobilité, la rotation autour de l’axe du rotor.

> [!METHODE]
> L’origine $O$ définit le repère. Une force se représente depuis son point d’application. Placer la flèche du poids en $G$ et l’orienter avec la verticale du schéma. Pour le modèle centré des deux questions suivantes, la ligne d’action du poids suit l’axe $Oy$.

### QA.3

> [!INDICATION]
> Lire la surface d’une pale sur le DTS2.4 et convertir cette aire dans l’unité utilisée dans la formule.

> [!INDICATION]
> Identifier ce que représente la force obtenue avec le modèle du document, puis compter les pales d’une hélice.

#### Solution

La surface $S$ d’une pale est de 259,94 mm² sur le DTS2.4, soit $2{,}5994\times10^{-4}\ \mathrm{m^2}$. La poussée $F_p$ d’une pale se calcule avec la masse volumique de l’air $\rho$ de 1,225 kg·m⁻³, le coefficient $C_p$ de 0,8 et la vitesse $V$ de 80 m·s⁻¹.

$$F_p = \frac{1}{2}\rho C_p S V^2$$

$$F_p \simeq 0{,}815\ \mathrm{N}$$

Les deux pales contribuent à la poussée d’une hélice.

$$F_\mathrm{h} = 2F_p$$

$$\boxed{F_\mathrm{h} \simeq 1{,}63\ \mathrm{N}}$$

L’échelle de conversion d’une aire se déduit de celle d’une longueur. Comme un millimètre vaut un millième de mètre, un millimètre carré vaut un millionième de mètre carré.

$$1\ \mathrm{mm^2} = 10^{-6}\ \mathrm{m^2}$$

> [!PIEGE]
> La surface du DTS2.4 est celle d’une seule pale. Garder la distinction entre poussée d’une pale, poussée d’une hélice et poussée des quatre hélices lors des multiplications.

### QA.4

> [!INDICATION]
> Additionner les poussées, puis projeter la résultante des forces sur l’axe vertical orienté vers le haut. Interpréter son signe.

#### Solution

Les quatre hélices fournissent ensemble une poussée verticale ascendante de norme $F_\mathrm{tot}$.

$$F_\mathrm{tot} = 4F_\mathrm{h}$$

$$\boxed{F_\mathrm{tot} \simeq 6{,}52\ \mathrm{N}}$$

Le poids vaut environ 5,40 N. La résultante verticale est dirigée vers le haut et sa norme est d’environ 1,13 N. **Le drone accélère vers le haut, donc s’élève s’il part du repos.**

Avec l’axe orienté vers le haut, la relation entre la résultante verticale et les deux actions est la suivante.

$$\sum F_y = F_\mathrm{tot}-P$$

Dans le modèle centré et symétrique, la poussée résultante passe par la verticale de $G$. Pour maintenir le vol stationnaire, il faudrait que la poussée totale soit égale au poids.

### QA.5

> [!INDICATION]
> Les deux équations donnent des résultantes aux points $A$ et $B$. Faire le lien entre chaque point et les repères d’hélices cités dans l’énoncé.

> [!INDICATION]
> Comparer les distances horizontales entre $G$ et les deux lignes de poussée. Utiliser l’équilibre des moments pour expliquer la différence.

#### Solution

Les relations données, avec des coefficients arrondis au dixième, fixent les poussées totales aux points $A$ et $B$. Chaque poussée de paire est partagée également entre ses deux hélices dans le modèle symétrique suivant $z$.

| Point et ensembles | Poussée totale de la paire | Poussée par hélice |
| --- | --- | --- |
| $A$ (H1 et H2) | $0{,}6\,mg$, soit 3,24 N | **1,62 N** pour H1 et pour H2 |
| $B$ (H3 et H4) | $0{,}4\,mg$, soit 2,16 N | **1,08 N** pour H3 et pour H4 |

Le déplacement de $G$ vers $A$ raccourcit le bras de levier de la poussée en $A$ par rapport à $G$. **La poussée en $A$ doit donc être plus forte** pour équilibrer les moments.

On peut observer l’équilibre des moments autour de $G$. Si $d_A$ et $d_B$ sont les distances horizontales à chacune des lignes de poussée, les moments des deux paires ont des signes opposés. Leur équilibre s’écrit ainsi.

$$F_A d_A = F_B d_B$$

D’après le DTS2.4, $G$ est décalé horizontalement de 9 mm vers $A$. Les bras de levier sont donc $d_A = 33{,}4\ \mathrm{mm}$ et $d_B = 51{,}4\ \mathrm{mm}$.

Puisque $F_A+F_B=mg$, l’équilibre des moments donne la part de la poussée totale fournie en $A$.

$$\frac{F_A}{mg} = \frac{d_B}{d_A+d_B}$$

On obtient environ 0,606 en $A$ et 0,394 en $B$. On retrouve ainsi les coefficients arrondis de l’énoncé.

La répartition égale à l’intérieur d’une paire s’appuie sur la symétrie conservée de part et d’autre du plan $(Oxy)$.

## Partie B — Mise en mouvement du drone

Prendre l’axe vertical positif vers le haut. La pente du graphe de vitesse est l’accélération et l’aire sous la courbe de vitesse donne le déplacement. Pour la chaîne de puissance, identifier les composants dans le SysML avant de calculer le rendement.

### QB.1

> [!INDICATION]
> Pour la première phase, utiliser les relations valables à partir du repos. Sur la deuxième phase, obtenir la vitesse à partir de la distance et de la durée.

#### Solution

Le drone part du repos avec une accélération de 0,1 m·s⁻² pendant 2 s. En notant $\Delta t_1$ la durée de la première phase, on obtient les résultats suivants.

$$v_1 = a_1\Delta t_1$$

$$\boxed{v_1 = 0{,}20\ \mathrm{m\,s^{-1}}}$$

$$d_1 = \frac{1}{2}a_1(\Delta t_1)^2$$

$$\boxed{d_1 = 0{,}20\ \mathrm{m}}$$

Sur la phase suivante, 1 m en 5 s donne le même résultat pour la vitesse.

$$v_2 = \frac{d_2}{\Delta t_2}$$

$$\boxed{v_2 = 0{,}20\ \mathrm{m\,s^{-1}}}$$

À vitesse constante, **l’accélération est nulle**.

> [!METHODE]
> À accélération constante, la vitesse varie linéairement. La distance parcourue est l’aire sous la courbe de vitesse. Ici l’aire d’un triangle de base 2 s et de hauteur 0,20 m·s⁻¹ donne aussi la distance de la première phase.

### QB.2

> [!INDICATION]
> Placer les trois fins de phase sur le même axe des temps. La vitesse à la fin d’une phase donne le point de départ de la suivante.

> [!INDICATION]
> À accélération constante, le graphe de la vitesse est un segment dont la pente porte le signe de l’accélération.

#### Solution

Les durées successives de 2 s, 5 s et 0,5 s placent les transitions à **2 s**, **7 s** et **7,5 s**. La variation de vitesse sur la dernière phase, avec l’axe vertical orienté vers le haut, est la suivante.

$$\Delta v = a_3\Delta t_3$$

Avec une accélération de −0,40 m·s⁻² pendant 0,5 s, la variation vaut −0,20 m·s⁻¹ et ramène la vitesse à zéro.

| Intervalle sur le DRS2.2 | Tracé de la vitesse (m·s⁻¹) | Palier d’accélération (m·s⁻²) |
| --- | --- | ---: |
| 0 à 2 s | Segment de 0 à 0,20 | +0,10 |
| 2 à 7 s | Palier à 0,20 | 0 |
| 7 à 7,5 s | Segment de 0,20 à 0 | −0,40 |
| Après 7,5 s, à altitude stable | Palier à 0 | 0 |

Dans le graphique d’accélération, le palier de freinage se place quatre graduations de 0,1 m·s⁻² sous l’axe.

> [!PIEGE]
> La décélération indiquée est une grandeur positive de 0,4 m·s⁻². Dans le repère orienté vers le haut, l’accélération de freinage vaut −0,4 m·s⁻² alors que la vitesse est encore ascendante jusqu’à la fin du freinage.

### QB.3

> [!INDICATION]
> Repérer le composant où apparaît la rotation de l’arbre moteur. Identifier ce qui est électrique en amont et mécanique en aval.

> [!INDICATION]
> Écrire chaque rendement comme un rapport de puissances. Examiner comment la puissance de sortie d’un bloc devient l’entrée du suivant.

#### Solution

| Fonction du DRS2.3 | Composant | Rendement | Flux en sortie |
| --- | --- | ---: | --- |
| Alimenter | Batterie LiPo | 0,85 | Puissance électrique |
| Distribuer | Variateur de la carte mère | 0,90 | Puissance électrique commandée |
| Convertir | Moteurs | 0,80 | Puissance mécanique de rotation |
| Transmettre | Hélices | 0,75 | Puissance mécanique communiquée à l’air pour créer la poussée |

À l’entrée de la batterie, l’énergie est **chimique**. Les rendements des quatre fonctions successives se multiplient.

$$\eta_\mathrm{global} = \eta_\mathrm{bat}\eta_\mathrm{var}\eta_\mathrm{mot}\eta_\mathrm{h}$$

$$\boxed{\eta_\mathrm{global} = 45{,}9\,\%}$$

**Moins de la moitié de la puissance d’entrée est utile à la propulsion** dans le modèle. Les quatre couples moteur-hélice fonctionnent en parallèle avec les mêmes rendements.

Par définition, le rendement est le rapport de la puissance utile de sortie à la puissance reçue en entrée.

$$\eta = \frac{P_\mathrm{utile}}{P_{\text{entrée}}}$$

Chaque étage prélève sa fraction sur la puissance reçue du précédent. Avec plusieurs branches moteur-hélice identiques, on additionne les puissances utiles des branches et on les rapporte à la somme de leurs puissances reçues. Le taux de la conversion reste le même que pour une branche, à rendements égaux.

## Partie C — Optimisation du choix des matériaux

Le dimensionnement porte d’abord sur le jeu disponible face à la déformation, puis sur deux propriétés du matériau. La limite élastique borne la contrainte admissible et la masse volumique permet de contrôler la masse pour le volume de structure imposé.

### QC.1

> [!INDICATION]
> Lire les valeurs aux extrémités hautes des deux échelles du DTS2.5. Repérer dans la coupe A-A la cote associée à la position de la grille par rapport à la fixation.

#### Solution

En haut des échelles du DTS2.5, on lit une contrainte maximale de von Mises de $1{,}032\times10^7\ \mathrm{Pa}$ et un déplacement maximal résultant de $5{,}187\times10^{-1}\ \mathrm{mm}$.

$$\boxed{\sigma_\mathrm{max} = 10{,}32\ \mathrm{MPa}}$$

$$\boxed{u_\mathrm{max} = 0{,}5187\ \mathrm{mm}}$$

La cote entre la grille et la fixation des hélices sur la coupe A-A du DTS2.3 est de 5 mm. Le déplacement maximal laisse une marge d’environ 4,48 mm par rapport à cette cote. **Dans le cas de charge simulé, le déplacement reste compatible avec le jeu disponible.**

Le haut de l’échelle des déplacements donne la norme du déplacement résultant. La comparer au jeu initial donne un contrôle conservatif du risque de contact. L’échelle de von Mises fournit une grandeur distincte, utilisée à la question suivante pour la résistance du matériau.

> [!METHODE]
> Lire l’intitulé de l’échelle avec sa borne. Un déplacement se compare à une longueur. Une contrainte en N·m⁻² se convertit en pascals, avec un mégapascal pour un million de pascals.

### QC.2

> [!INDICATION]
> Appliquer le coefficient de sécurité à la contrainte subie. Pour la borne sur la masse volumique, convertir le volume en mètres cubes avant d’utiliser la masse maximale.

> [!INDICATION]
> Placer les deux seuils sur le diagramme. Vérifier le sens de chaque inégalité avant de choisir une famille dans la zone commune.

#### Solution

Le coefficient de sécurité $s$ vaut 3. La limite élastique $R_e$ du matériau doit donc être au moins égale à la contrainte maximale multipliée par ce coefficient.

$$R_e \ge s\,\sigma_\mathrm{max}$$

$$\boxed{R_e \ge 30{,}96\ \mathrm{MPa}}$$

Le volume de 132 185 mm³ vaut $1{,}32185\times10^{-4}\ \mathrm{m^3}$. Avec une masse admissible $m_\mathrm{max}$ de 0,14 kg, on obtient la borne suivante.

$$\rho_\mathrm{max} = \frac{m_\mathrm{max}}{V}$$

$$\boxed{\rho_\mathrm{max} \simeq 1{,}06\times10^3\ \mathrm{kg\,m^{-3}}}$$

Dans le DTS2.6, la zone admissible se situe à droite d’environ 31 MPa et en dessous d’environ 1 059 kg·m⁻³. **Un polymère** dont la nuance satisfait les deux seuils convient à la réalisation de la structure légère et de ses ailettes.

Un millimètre cube vaut $10^{-9}\ \mathrm{m^3}$. Le volume converti rend la masse volumique directement comparable à l’axe vertical du DTS2.6. La valeur calculée se situe juste au-dessus de la graduation de 1 000 kg·m⁻³. Le seuil d’environ 31 MPa se situe juste à droite du repère 30 MPa. Une partie du domaine des polymères se trouve dans cette zone. Il faut choisir au sein de cette famille une nuance qui vérifie les deux bornes.

> [!PIEGE]
> Une augmentation du coefficient de sécurité relève la limite élastique requise. La masse maximale impose pour sa part un plafond de masse volumique, puisque toutes les nuances sont comparées pour le même volume de structure.

## Bilan

- **Transferts thermiques, Q2.1 à Q2.3.** Relever les trois données de la couche traversée, puis retrouver le sens de variation à partir de sa résistance thermique. Relire les axes et les légendes avant de commenter un modèle simulé.
- **Régulation, Q2.4 et Q2.5.** Poser le signe de l’écart et tester les seuils dans l’ordre. Pour tracer le signal de commande, chercher les heures de bascule sur la courbe de température ambiante et calculer les durées par palier.
- **Énergie et données, Q2.6 à Q2.8.** Convertir les watts en kilowatts pour obtenir des kWh avec une durée en heures. Dans une trame, identifier la longueur du champ, décoder la valeur et appliquer le facteur qui relie le compteur à la grandeur physique.
- **Forces et mouvement, QA.2 à QB.2.** Vérifier le sens des forces et le nombre de pales ou d’hélices pris en compte. Dans un graphique vertical, l’accélération est la pente de la vitesse. En statique, la répartition des efforts dépend aussi des bras de levier.
- **Rendement et matériaux, QB.3, Q2.9, Q2.10, QC.1 et QC.2.** Suivre les puissances en série et multiplier leurs rendements. Convertir le volume avant de comparer une empreinte ou une masse. Reporter simultanément les seuils de performance sur le diagramme de choix de matériaux.

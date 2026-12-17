# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - EE - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/50c21bde3bf2f1499629450501b5cd3904a5a633#diff-4bc3ef55922d44a3044e8f210b50ff4758e3a70c27a9d6c3aea02f4a22af9228) |

## Présentation du sujet

L’épreuve de spécialité STI2D de la session 2026 dure 3 h 30. Les calculatrices prévues par l’énoncé sont autorisées. Les deux parties sont indépendantes, se traitent sur des copies séparées et comportent des documents réponses à rendre. Le temps indicatif est de 2 h 30 pour la partie commune (14 points) et de 1 h pour la partie spécifique Énergies et environnement (6 points).

Les 20 questions communes partent des exigences de la station, calculent la réserve d’énergie de la STEP, mesurent les résultats de production et d’émissions, puis examinent l’appoint que fourniraient les batteries des véhicules et le réseau qui supervise les éoliennes. Les 12 questions de spécialité utilisent des abaques de machines hydrauliques et des chronogrammes pour étudier le cycle d’un véhicule électrique.

Les relevés des Q1.2, Q3.1 et Q5.1 ainsi que le calcul de proportion de QA.4 sont courts. Garder du temps pour les tableaux du DR2 et du DRS4 et pour les tracés des DRS1, DRS2, DRS4 et DRS5. Sur les graphes, relever d’abord les unités et le sens des axes. Sur les questions de validation, reporter la valeur calculée et le seuil de l’exigence avant de conclure.

## Partie commune (14 points)

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

Le DT1 indique les objectifs et leurs critères quantifiés. Les DT2 et DT3 donnent respectivement le volume de conception et les dimensions mesurées. Pour estimer la capacité, on assimile le bassin à un prisme de profondeur constante.

### Q1.1

> [!INDICATION]
> Associer chaque pilier à l’effet de l’installation sur les émissions, les besoins des habitants ou les dépenses de l’île.

#### Solution

| Pilier | Exigence du DT1 | Argument |
| --- | --- | --- |
| Environnemental | **1.1** | Diminuer les émissions de CO₂ associées à la production d’électricité. |
| Sociétal | **1.2** | Mettre de l’eau douce à disposition en altitude pour irriguer les terres agricoles de l’île. |
| Économique | **1.4** | Réduire les coûts de transport du diesel vers l’île. |

> [!METHODE]
> Pour justifier le choix d’une exigence, recopier son identifiant et expliciter l’effet concret. Le besoin d’irrigation rattache le stockage de l’eau à l’activité des habitants.

### Q1.2

> [!INDICATION]
> Repérer le réservoir haut sur le DT2. Chercher ensuite la sous-exigence du DT1 qui chiffre les besoins agricoles.

#### Solution

Le DT2 indique un volume prévu de **$556\,000\ \mathrm{m^3}$** pour le réservoir supérieur. L’exigence 1.2.1 du DT1 fixe le besoin annuel de l’agriculture à $350\,000\ \mathrm{m^3}$. Le volume prévu dépasse ce besoin de $206\,000\ \mathrm{m^3}$.

> [!METHODE]
> Exprimer les deux valeurs dans la même unité et calculer leur écart. Ici, la comparaison porte sur une capacité de stockage et un volume demandé sur l’année.

### Q1.3

> [!INDICATION]
> Utiliser les deux mesures affichées sur les vues du DT3 pour estimer la surface du bassin.

> [!INDICATION]
> Passer de la surface au volume à l’aide de la profondeur indiquée. Reprendre le critère agricole de la question précédente.

#### Solution

Dans le modèle d’un réservoir parallélépipédique de longueur $L$, de largeur $\ell$ et de profondeur $d$, le volume vaut

$$V_{\mathrm{Sup}} = L\ell d$$

Le DT3 donne $L = 264{,}19\ \mathrm{m}$ et $\ell = 113{,}78\ \mathrm{m}$. Avec une profondeur de $12\ \mathrm{m}$, on obtient

$$V_{\mathrm{Sup}} = 264{,}19\times113{,}78\times12\ \mathrm{m^3}$$

$$\boxed{V_{\mathrm{Sup}} \approx 3{,}61\times10^5\ \mathrm{m^3}}$$

**Le volume estimé dépasse le besoin agricole de $350\,000\ \mathrm{m^3}$ d’environ $11\,000\ \mathrm{m^3}$. L’exigence est respectée avec ce modèle.**

> [!PIEGE]
> La longueur et la largeur du DT3 sont des mesures au sol. Le produit des deux donne une aire en mètres carrés. La multiplication par la profondeur donne un volume en mètres cubes. La marge obtenue dépend de l’approximation rectangulaire.

## Partie 2 — La centrale hydroélectrique de la station répond-t-elle aux appels de puissance électrique de l’île ?

La STEP emmagasine une énergie potentielle quand l’eau monte et en restitue une partie à la descente. L’énergie mesure la réserve disponible. La puissance indique le rythme auquel on peut puiser dans cette réserve.

**Rappel de cours.** Pour une puissance constante, l’énergie est le produit de la puissance par la durée. Une puissance en mégawatts et une durée en heures donnent une énergie en mégawattheures. En unités SI, le watt correspond à un joule par seconde.

### Q2.1

> [!INDICATION]
> Suivre le trajet de l’eau lorsque la centrale produit de l’électricité.

> [!INDICATION]
> Repérer successivement l’endroit où l’eau est stockée, ce qui l’achemine, ce qu’elle met en rotation et l’organe qui produit le courant.

#### Solution

Dans le DR1, on place les éléments ci-dessous de gauche à droite.

| Fonction | Constituant | Énergie en sortie |
| --- | --- | --- |
| Stocker / alimenter | Réservoir supérieur | Potentielle de pesanteur |
| Distribuer | Conduite forcée | Hydraulique |
| Convertir | Turbine | Mécanique de rotation |
| Convertir | Alternateur | Électrique |
| Transmettre | Réseau électrique | Électrique vers les usagers |

> [!METHODE]
> Entre deux blocs, nommer la forme d’énergie qui circule. Dans le cas d’une conversion, la forme inscrite à l’entrée diffère de la forme inscrite à la sortie.

### Q2.2

> [!INDICATION]
> Soustraire les altitudes des deux réservoirs. Parmi les deux capacités, choisir celle qui limite le transfert.

> [!INDICATION]
> Convertir ce volume en masse avec la masse volumique. Calculer d’abord l’énergie en joules, puis utiliser la valeur d’un mégawattheure en joules.

#### Solution

Les altitudes des réservoirs supérieur et inférieur lues sur le DT2 sont de $714\ \mathrm{m}$ et $54\ \mathrm{m}$. La hauteur de chute vaut

$$h = z_{\mathrm{sup}} - z_{\mathrm{inf}}$$

$$\boxed{h = 660\ \mathrm{m}}$$

Le volume d’eau turbinable est limité par le réservoir inférieur, de capacité $V_{\mathrm{inf}} = 150\,000\ \mathrm{m^3}$. Avec $m = \rho V_{\mathrm{inf}}$, on obtient

$$W_{p,\mathrm{max}} = \rho V_{\mathrm{inf}} g h$$

$$W_{p,\mathrm{max}} = 9{,}7119\times10^{11}\ \mathrm{J}$$

Un mégawattheure vaut $3{,}6\times10^9\ \mathrm{J}$, d’où

$$\boxed{W_{p,\mathrm{max}} \approx 269{,}8\ \mathrm{MWh}}$$

> [!METHODE]
> Pour comprendre le choix du volume, suivre le même mètre cube depuis le bassin amont jusqu’au bassin aval. Le transfert est limité par la capacité du plus petit bassin dans le modèle de l’énoncé.

### Q2.3

> [!INDICATION]
> Écrire la définition d’un rendement comme un rapport entre l’énergie utile et l’énergie reçue. Identifier la place de la valeur calculée en Q2.2 dans ce rapport.

#### Solution

Le rendement de turbinage vaut $\eta = 0{,}85$. L’énergie électrique restituée est donc

$$W_{e,\mathrm{max}} = \eta W_{p,\mathrm{max}}$$

$$\boxed{W_{e,\mathrm{max}} \approx 229{,}3\ \mathrm{MWh}}$$

> [!PIEGE]
> Un rendement inférieur à 1 réduit l’énergie lorsqu’on passe de l’entrée à la sortie. Vérifier que l’énergie électrique calculée est inférieure à l’énergie potentielle disponible.

### Q2.4

> [!INDICATION]
> Ramener la consommation annuelle à une journée moyenne. Choisir la même unité que celle de l’énergie de turbinage fixée par l’énoncé.

#### Solution

Sur une année de 365 jours, la consommation moyenne par jour s’obtient en divisant la consommation annuelle de $42\,000\ \mathrm{MWh}$ par le nombre de jours $n_j$.

$$W_{\mathrm{jour}} = \frac{W_{\mathrm{an}}}{n_j}$$

$$\boxed{W_{\mathrm{jour}} \approx 115\ \mathrm{MWh}}$$

Les $230\ \mathrm{MWh}$ restituables représentent **environ deux jours de consommation moyenne** si le stockage est plein et que la STEP couvre seule la demande.

> [!METHODE]
> Diviser la réserve par l’énergie consommée en une journée donne le nombre de journées équivalentes. Cette durée s’applique à la demande moyenne et suppose que le stockage est disponible au départ.

### Q2.5

> [!INDICATION]
> Chercher la puissance d’une turbine et le nombre de turbines sur le DT2. Calculer la puissance qu’elles peuvent fournir ensemble.

#### Solution

Le DT2 indique quatre turbines de puissance unitaire $P_u = 2{,}83\ \mathrm{MW}$.

$$P_{\mathrm{max}} = 4P_u$$

$$\boxed{P_{\mathrm{max}} = 11{,}32\ \mathrm{MW}}$$

Cette puissance dépasse la pointe de $7{,}5\ \mathrm{MW}$. **La STEP peut satisfaire l’appel de puissance maximal tant qu’elle dispose de suffisamment d’eau pour turbiner.**

> [!PIEGE]
> Comparer deux puissances en mégawatts. Pour obtenir une durée de fonctionnement en heures, il faudrait diviser la réserve d’énergie en mégawattheures par la puissance demandée en mégawatts, supposée constante.

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

Le DR2 demande un indicateur de composition du mix électrique. Les deux questions suivantes demandent un bilan d’émissions et une comparaison à production identique. Les valeurs annuelles se lisent sur la dernière ligne du DT5.

### Q3.1

> [!INDICATION]
> Délimiter les deux années sur le DT4. Pour chacune, projeter le point le plus haut et le point le plus bas sur l’axe des mois.

#### Solution

Les points extrêmes du DT4, lus séparément pour chaque année, donnent les mois suivants.

| Année | Plus forte production éolienne | Plus faible production éolienne |
| --- | --- | --- |
| 2023 | **Août** | **Octobre** |
| 2024 | **Août** | **Novembre** |

> [!METHODE]
> L’axe affiche une étiquette tous les trois mois. Compter les points depuis l’étiquette la plus proche et conserver un mois par point du tracé.

### Q3.2

> [!INDICATION]
> Pour chaque ligne du DR2, relever dans le DT5 l’énergie éolienne et l’énergie totale sur la même période.

> [!INDICATION]
> Former un pourcentage avec les deux énergies, puis comparer les trois résultats au critère d’exigence.

#### Solution

Dans le bilan du DT5, la part renouvelable en pourcentage est le rapport entre la production éolienne $W_{\text{éol}}$ et la production totale $W_{\mathrm{tot}}$, multiplié par 100.

$$r_{\%} = 100\frac{W_{\text{éol}}}{W_{\mathrm{tot}}}$$

| Période du DR2 | Production totale (MWh) | Production éolienne (MWh) | Part renouvelable (%) |
| --- | ---: | ---: | ---: |
| Juillet 2024 | 6 119 | 4 911 | **80,26** |
| Décembre 2024 | 4 560 | 1 921 | **42,13** |
| Année 2024 | 63 677 | 31 845 | **50,01** |

L’exigence 1.3.1 demande 80 % d’énergies renouvelables tout au long de l’année. Le seuil est atteint en juillet. **La valeur de décembre et le bilan annuel montrent que l’exigence n’est pas satisfaite.**

> [!PIEGE]
> La part annuelle se calcule à partir des deux totaux annuels. Une moyenne simple des pourcentages mensuels donnerait le même poids à chaque mois, y compris ceux où les productions totales diffèrent.

### Q3.3

> [!INDICATION]
> Associer à chaque production annuelle du DT5 l’intensité carbone du même mode dans le DT6.

> [!INDICATION]
> Calculer les émissions de chaque mode avant de les additionner. Vérifier les conversions entre mégawattheures et kilowattheures, puis entre grammes et tonnes.

#### Solution

Le DT6 donne **$956\ \mathrm{g\,CO_2e/kWh}$ pour le diesel** et **$13\ \mathrm{g\,CO_2e/kWh}$ pour l’éolien**. Le DT5 indique $31\,832\ \mathrm{MWh}$ de production diesel et $31\,845\ \mathrm{MWh}$ de production éolienne.

Avec les énergies $W_i$ en mégawattheures et les intensités $I_i$ en grammes par kilowattheure, le facteur $10^{-3}$ convertit le résultat en tonnes.

$$M_{2024} = 10^{-3}\left(W_{\mathrm{diesel}} I_{\mathrm{diesel}} + W_{\text{éol}} I_{\text{éol}}\right)$$

$$M_{2024} = 10^{-3}\left(31\,832\times956 + 31\,845\times13\right)\ \mathrm{t\,CO_2e}$$

$$\boxed{M_{2024} \approx 30\,845\ \mathrm{t\,CO_2e}}$$

> [!METHODE]
> Multiplier des kilowattheures par des grammes par kilowattheure donne des grammes. En partant d’une valeur en mégawattheures, le premier facteur de conversion vaut $10^3$. Pour passer ensuite aux tonnes, le facteur vaut $10^{-6}$.

### Q3.4

> [!INDICATION]
> Reprendre la quantité totale d’électricité de l’année étudiée et appliquer un seul facteur d’émission au scénario entièrement diesel.

> [!INDICATION]
> Faire la différence avec le bilan réel, puis retrouver le seuil annuel de réduction sur le DT1.

#### Solution

Pour une année 2024 entièrement au diesel, on conserve la production totale du DT5, soit $63\,677\ \mathrm{MWh}$.

$$M_{\mathrm{tout\ diesel}} = 10^{-3}W_{\mathrm{tot}}I_{\mathrm{diesel}}$$

$$M_{\mathrm{tout\ diesel}} \approx 60\,875\ \mathrm{t\,CO_2e}$$

L’économie d’émissions est la différence entre les deux bilans.

$$\Delta M = M_{\mathrm{tout\ diesel}} - M_{2024}$$

$$\boxed{\Delta M \approx 30\,030\ \mathrm{t\,CO_2e}}$$

**Le gain dépasse $17\,500$ tonnes, ce qui valide l’exigence 1.1.1.**

> [!METHODE]
> À production totale identique, chaque mégawattheure éolien remplace un mégawattheure diesel dans la comparaison. Leur différence d’intensité permet aussi de retrouver le gain à partir de la production éolienne seule.

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

Le V2G (vehicle-to-grid) consiste à restituer au réseau une partie de l’énergie de batteries de véhicules branchés. On calcule d’abord l’énergie consacrée à un aller-retour avant de changer d’échelle pour étudier les besoins de l’île.

**Rappel de cours.** À vitesse constante, la somme des forces projetées selon le mouvement est nulle. En montée, l’effort moteur compense les résistances au déplacement et la composante du poids dirigée vers le bas de la pente.

### Q4.1

> [!INDICATION]
> Convertir le pourcentage de pente en tangente de l’angle, puis retrouver l’angle avec la touche arctan de la calculatrice.

> [!INDICATION]
> Calculer la composante longitudinale du poids avec le sinus. Relever les résistances du DT7 et appliquer le bilan sur la direction de déplacement.

#### Solution

Une pente de 5 % correspond à $\tan\alpha = 0{,}05$.

$$\alpha = \arctan(0{,}05)$$

On obtient un angle d’environ $2{,}86^\circ$. Avec $m = 1\,500\ \mathrm{kg}$ et $g = 9{,}81\ \mathrm{m\,s^{-2}}$, la composante du poids qui s’oppose à la montée a pour valeur

$$P_x = mg\sin\alpha$$

$$\boxed{P_x \approx 735\ \mathrm{N}}$$

En ajoutant les résistances au roulement ($178\ \mathrm{N}$) et à la traînée ($55{,}5\ \mathrm{N}$), on obtient

$$F_{\mathrm{motrice}} = F_{\text{traînée}} + F_{\mathrm{roulement}} + P_x$$

$$\boxed{F_{\mathrm{motrice}} \approx 968\ \mathrm{N}}$$

> [!PIEGE]
> Cinq pour cent signifie cinq mètres gagnés en altitude pour cent mètres horizontaux. Vérifier que le calcul traite cette donnée comme une pente et que la calculatrice utilise la bonne unité d’angle.

### Q4.2

> [!INDICATION]
> Utiliser la force donnée pour cette question. Convertir d’abord la vitesse en mètres par seconde.

> [!INDICATION]
> Repérer la sortie mécanique et l’entrée électrique de la chaîne de traction dans la définition du rendement.

#### Solution

Avec la valeur de $F = 1\,000\ \mathrm{N}$ imposée pour cette question et la vitesse $v = 40/3{,}6\ \mathrm{m\,s^{-1}}$, la puissance mécanique vaut

$$P = Fv$$

$$\boxed{P \approx 11{,}1\ \mathrm{kW}}$$

Le rendement global batterie–roues est de 0,80. Dans le modèle de l’énoncé, la puissance électrique à fournir à la chaîne de traction est donc

$$P_e = \frac{P}{\eta}$$

$$\boxed{P_e \approx 13{,}9\ \mathrm{kW}}$$

> [!METHODE]
> Le produit d’une force en newtons par une vitesse en mètres par seconde est une puissance en watts. Pour remonter de la puissance utile à la puissance absorbée par la chaîne de traction, diviser par le rendement.

### Q4.3

> [!INDICATION]
> Pour l’aller, utiliser la puissance moyenne mesurée et exprimer la durée en heures. Au retour, déterminer la fraction de l’énergie de l’aller qui est consommée.

> [!INDICATION]
> Calculer la quantité prélevable avant l’aller-retour en retranchant la réserve de protection à la capacité totale. Déduire ensuite la consommation des deux trajets.

#### Solution

Sur le trajet aller, la puissance électrique moyenne mesurée est de $14\ \mathrm{kW}$.

$$W_{\mathrm{aller}} = P_{e,\mathrm{moy}}t_{\mathrm{aller}}$$

$$W_{\mathrm{aller}} = 14\times\frac{25}{60}\ \mathrm{kWh}$$

$$\boxed{W_{\mathrm{aller}} \approx 5{,}83\ \mathrm{kWh}}$$

Le retour consomme 65 % de l’énergie de l’aller.

$$W_{\mathrm{retour}} = 0{,}65\,W_{\mathrm{aller}}$$

$$\boxed{W_{\mathrm{retour}} \approx 3{,}79\ \mathrm{kWh}}$$

En partant d’une batterie pleine, l’énergie totale prélevable est limitée à 80 % de sa capacité $W_{\mathrm{bat}}$ de $41\ \mathrm{kWh}$. Le solde disponible pour le réseau après les deux trajets vaut

$$W_{\mathrm{rest}} = 0{,}80\,W_{\mathrm{bat}} - W_{\mathrm{aller}} - W_{\mathrm{retour}}$$

$$\boxed{W_{\mathrm{rest}} \approx 23{,}2\ \mathrm{kWh}}$$

> [!PIEGE]
> Une baisse de 35 % correspond à multiplier l’énergie de référence par 0,65. La profondeur de décharge de 80 % s’applique à la capacité totale de la batterie. Elle fixe une réserve de 20 % à préserver.

### Q4.4

> [!INDICATION]
> Multiplier la puissance moyenne consommée par la durée supplémentaire, en utilisant des kilowatts et des heures.

> [!INDICATION]
> Diviser l’énergie à fournir par l’énergie disponible par véhicule. Choisir un entier qui couvre toute la demande, puis comparer l’ordre de grandeur à la population.

#### Solution

Deux jours supplémentaires représentent $48\ \mathrm{h}$. Avec une puissance moyenne $P_{\mathrm{moy}} = 5\,200\ \mathrm{kW}$, il faut fournir

$$W_{\mathrm{supp}} = P_{\mathrm{moy}}\Delta t$$

$$\boxed{W_{\mathrm{supp}} = 249\,600\ \mathrm{kWh}}$$

Chaque voiture pouvant fournir $W_{\mathrm{V2G}} = 23\ \mathrm{kWh}$, le nombre minimal de véhicules est l’entier supérieur ou égal au quotient.

$$n_{\mathrm{voitures}} = \left\lceil\frac{W_{\mathrm{supp}}}{W_{\mathrm{V2G}}}\right\rceil$$

$$\boxed{n_{\mathrm{voitures}} = 10\,853}$$

Pour une population de $11\,000$ personnes, cela représente presque un véhicule V2G mobilisable par habitant. **Le V2G peut apporter un appoint. Couvrir à lui seul ces deux jours paraît peu réaliste à l’échelle de l’île.**

> [!METHODE]
> Le calcul donne le nombre de véhicules qui doivent rendre l’énergie annoncée. La disponibilité réelle dépend du nombre de véhicules compatibles, de leurs horaires de branchement et de la puissance de restitution de la flotte.

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

Le DT8 distingue les réseaux installateur, exploitant et gestion. Le même équipement peut avoir une adresse dans plusieurs réseaux. Le préfixe IPv4 indique combien de bits identifient le sous-réseau. Les bits restants distinguent les hôtes et les adresses réservées.

### Q5.1

> [!INDICATION]
> Identifier sur le DT8 le type de trait utilisé pour le réseau exploitant. Suivre ce trait jusqu’à l’interface appropriée de l’éolienne 5.

#### Solution

Le DT8 porte deux adresses IPv4 pour l’éolienne 5. Celle de son interface sur le réseau exploitant est **172.16.32.25/20**.

> [!METHODE]
> Une adresse IPv4 est inscrite sous forme de quatre nombres décimaux séparés par des points. Le préfixe placé après la barre oblique donne le nombre de bits de réseau.

### Q5.2

> [!INDICATION]
> Écrire les bits de réseau à 1 dans le masque, puis regrouper les bits par octets et convertir.

> [!INDICATION]
> Dans l’adresse de diffusion, garder le préfixe et mettre tous les bits hôte à 1. Les deux machines extrêmes ont les adresses utilisables voisines des deux bornes.

#### Solution

Après réservation des adresses de réseau et de diffusion, onze bits d’hôte permettent d’adresser $2^{11}-2 = 2\,046$ machines et douze bits en permettent $2^{12}-2 = 4\,094$. Pour accueillir les $2\,500$ machines prévues par l’exigence 1.5.1 du DT1, le préfixe le plus long possible est donc de $32-12 = 20$ bits.

Le réseau exploitant est 172.16.32.0/20 sur le DT8. Le masque comporte vingt bits à 1 suivis de douze bits à 0. Les deux premiers octets valent 255 et le troisième est 11110000 en binaire, soit 240. Le quatrième est nul. On retrouve le masque **255.255.240.0**.

L’adresse de diffusion a ses douze bits hôte à 1. Les adresses utilisables se trouvent entre l’adresse de réseau et celle de diffusion.

| Adresse recherchée | Valeur |
| --- | --- |
| Première machine | **172.16.32.1** |
| Dernière machine | **172.16.47.254** |
| Diffusion (broadcast) | **172.16.47.255** |

> [!METHODE]
> Un bloc de 16 valeurs du troisième octet commence à 32. Le dernier troisième octet du bloc est donc 47. Pour chacune de ces seize valeurs, le quatrième octet s’étend de 0 à 255.

### Q5.3

> [!INDICATION]
> Compter les bits laissés libres par le préfixe et le nombre de valeurs binaires qu’ils peuvent former. Enlever les deux adresses réservées.

#### Solution

Un préfixe de 20 bits laisse 12 bits pour la partie hôte. Deux adresses sont réservées, l’adresse du réseau et celle de diffusion.

$$n_{\text{hôtes}} = 2^{32-20} - 2$$

$$\boxed{n_{\text{hôtes}} = 4\,094}$$

**La capacité d’adressage permet de connecter les $2\,500$ machines prévues au maximum par l’exigence 1.5.1.**

> [!METHODE]
> Comparer la capacité du sous-réseau aux besoins indiqués dans le DT1. La capacité d’adressage décrit le nombre d’adresses utilisables. Le nombre de machines effectivement branchées relève de l’exploitation.

### Q5.4

> [!INDICATION]
> Numéroter les positions des bits à partir de zéro en partant de la droite. Additionner les poids des bits à 1.

> [!INDICATION]
> Utiliser la droite du DT9 pour convertir la valeur décimale en température et retrouver le seuil d’alerte dans l’énoncé.

#### Solution

La conversion de l’octet en base dix donne

$$n = 2^6 + 2^5 + 2^2 + 2^1 + 2^0$$

$$\boxed{n = 103}$$

Sur le DT9, la droite passe par l’origine et atteint $100\ ^\circ\mathrm{C}$ pour le code 200. La température correspondant au code $n$ vaut

$$T = \frac{100}{200}\,n\ ^\circ\mathrm{C}$$

$$\boxed{T = 51{,}5\ ^\circ\mathrm{C}}$$

**La température reste sous le seuil de $80\ ^\circ\mathrm{C}$. Elle ne déclenche pas d’alerte d’échauffement.**

> [!METHODE]
> Deux points bien lisibles suffisent pour déterminer la pente d’une droite d’étalonnage. Comme celle-ci passe par l’origine, le calcul revient à multiplier le code par un coefficient de proportionnalité.

## Partie spécifique (6 points) — Énergies et environnement

## Partie A — Comment valider les solutions techniques en turbinage et en pompage de la centrale hydroélectrique ?

Le DTS1 donne des valeurs unitaires et le nombre de machines. Les abaques DRS1 et DRS2 associent des couples hauteur–débit à des familles de machines. Le bilan des puissances installées sert ensuite à vérifier ce que la centrale peut fournir ou absorber.

### QA.1

> [!INDICATION]
> Lire les valeurs unitaires dans le bloc « Turbine » du DTS1.

> [!INDICATION]
> Repérer la hauteur de chute sur l’axe horizontal et le débit sur l’axe vertical. Identifier la zone qui contient leur intersection.

#### Solution

D’après le DTS1, les valeurs unitaires sont

$$\boxed{Q_t = 0{,}50\ \mathrm{m^3\,s^{-1}}}$$

$$\boxed{P = 2{,}83\ \mathrm{MW}}$$

Sur le DRS1, tracer la verticale de hauteur de chute $H = 660\ \mathrm{m}$ et l’horizontale de débit $Q = 0{,}50\ \mathrm{m^3\,s^{-1}}$. Leur intersection est dans la zone des **turbines Pelton**.

> [!PIEGE]
> L’abaque du DRS1 utilise des graduations logarithmiques. Placer la hauteur entre les graduations voisines et suivre un trait parallèle à l’axe vertical. Les diagonales correspondent aux puissances et les zones indiquent les familles de turbines.

### QA.2

> [!INDICATION]
> Relever la multiplicité du bloc « Turbine » et sommer les puissances des turbines en service. Comparer la puissance totale à la pointe indiquée.

#### Solution

Le DTS1 indique **quatre turbines**. La puissance totale installée est

$$P_{\text{installée}} = n_{\mathrm{turbines}}P$$

$$\boxed{P_{\text{installée}} = 11{,}32\ \mathrm{MW}}$$

**Les quatre turbines permettent de couvrir la demande de $7{,}5\ \mathrm{MW}$.**

> [!METHODE]
> Pour un critère de puissance nominale du site, additionner les contributions des machines qui peuvent fonctionner simultanément. Le DTS1 donne cette multiplicité dans le diagramme de définition des blocs.

### QA.3

> [!INDICATION]
> Dans le bloc « Pompe », lire les débits unitaires en tenant compte de l’ordre annoncé sous le DTS1.

> [!INDICATION]
> Chercher sur le DRS2 la hauteur de refoulement et placer les deux débits en abscisse pour comparer les zones rencontrées.

#### Solution

Le DTS1 donne les débits pompés unitaires sous la forme maximum puis minimum.

$$\boxed{Q_{p,\mathrm{min}} = 0{,}138\ \mathrm{m^3\,s^{-1}}}$$

$$\boxed{Q_{p,\mathrm{max}} = 0{,}46\ \mathrm{m^3\,s^{-1}}}$$

Sur le DRS2, tracer l’horizontale de hauteur manométrique $H_m = 660\ \mathrm{mCE}$ et les deux verticales aux débits lus. Les deux points obtenus appartiennent au domaine des **pompes centrifuges**.

> [!PIEGE]
> Le DRS2 porte le débit à l’horizontale et la hauteur manométrique à la verticale. Le choix à faire pour une pompe utilise son débit unitaire. La hauteur se lit en mètres de colonne d’eau.

### QA.4

> [!INDICATION]
> La puissance éolienne se répartit entre l’injection directe et le pompage. Calculer la fraction de la production consacrée au second usage.

#### Solution

La part affectée au pompage est le solde de 40 % de la puissance éolienne disponible.

$$P_e = 0{,}40\,P_{\text{éol}}$$

$$\boxed{P_e = 4{,}60\ \mathrm{MW}}$$

### QA.5

> [!INDICATION]
> Additionner les puissances nominales des deux groupes de pompes selon leurs effectifs.

> [!INDICATION]
> Comparer des puissances prises du même côté de la conversion. Si la puissance indiquée est utile, calculer la puissance absorbée à l’aide de la définition du rendement.

#### Solution

La somme des puissances nominales des huit pompes vaut

$$P_{\mathrm{nom,tot}} = 6P_{\mathrm{petite}} + 2P_{\mathrm{grande}}$$

$$\boxed{P_{\mathrm{nom,tot}} = 6{,}0\ \mathrm{MW}}$$

Le rendement de l’ensemble moteur-pompe indiqué dans le DTS1 vaut **0,72**. Si les $6{,}0\ \mathrm{MW}$ représentent la puissance électrique nominale absorbée, les $4{,}60\ \mathrm{MW}$ disponibles sont déjà insuffisants. Si les $6{,}0\ \mathrm{MW}$ représentent une puissance utile en sortie de l’ensemble, il faudrait fournir en entrée

$$P_{\mathrm{abs}} = \frac{P_{\mathrm{utile}}}{\eta}$$

$$P_{\mathrm{abs}} \approx 8{,}33\ \mathrm{MW}$$

**Dans les deux cas, le solde éolien ne permet pas d’alimenter simultanément les huit pompes à leur régime nominal.**

> [!PIEGE]
> Avec $4{,}60\ \mathrm{MW}$ électriques et un rendement de 0,72, l’ensemble délivrerait environ $3{,}31\ \mathrm{MW}$ utiles. La multiplication de la puissance nominale de $6{,}0\ \mathrm{MW}$ par le rendement donnerait une puissance en sortie si les $6{,}0\ \mathrm{MW}$ étaient électriques. Pour juger l’alimentation, la comparaison porte sur les puissances électriques disponibles et requises.

## Partie B — Comment caractériser la réversibilité de la chaîne de puissance d’un véhicule électrique lors d’un trajet urbain tout en évitant une décharge profonde de sa batterie ?

La fréquence de rotation, le couple et le courant sont suivis au cours des 100 secondes du cycle. Le signe de la puissance mécanique indique dans quel sens la machine transfère l’énergie. Pour relier les grandeurs électriques et mécaniques, utiliser la même abscisse de temps sur les différents graphes.

### QB.1

> [!INDICATION]
> Suivre le chemin de l’énergie de la batterie vers les roues. Attribuer à chaque composant la fonction qu’il assure, puis nommer la forme de puissance qui en sort.

#### Solution

Sur le DRS3, les blocs et leurs puissances de sortie se placent dans l’ordre suivant.

| Fonction (composant) | Puissance en sortie |
| --- | --- |
| **Alimenter** (batterie haute tension) | Électrique |
| **Moduler** (variateur électronique de puissance) | Électrique modulée |
| **Convertir** (moteur électrique) | Mécanique de rotation |
| **Adapter** (réducteur) | Mécanique de rotation adaptée |

> [!METHODE]
> Le variateur adapte l’alimentation électrique du moteur à la commande. Le réducteur agit sur le couple et la vitesse de rotation après la conversion électromécanique.

### QB.2

> [!INDICATION]
> Pour chaque liaison, retrouver le couple effort–flux dont le produit caractérise la puissance dans le domaine considéré.

#### Solution

| Puissance | Grandeur d’effort | Grandeur de flux |
| --- | --- | --- |
| Électrique | Tension $U_{\mathrm{bat}}$ (V) | Courant $I_{\mathrm{bat}}$ (A) |
| Électrique modulée | Tension en sortie du variateur (V) | Courant en sortie du variateur (A) |
| Mécanique de rotation | Couple moteur $C$ (N·m) | Vitesse angulaire moteur $\Omega$ (rad·s⁻¹) |
| Mécanique de rotation adaptée | Couple en sortie du réducteur (N·m) | Vitesse angulaire en sortie du réducteur (rad·s⁻¹) |

> [!METHODE]
> Le produit $UI$ caractérise la puissance électrique dans le modèle simple. En mécanique de rotation, le produit est $C\Omega$. L’effort est la tension ou le couple et le flux est le courant ou la vitesse angulaire.

### QB.3

> [!INDICATION]
> Repérer les deux maxima locaux marqués sur le tracé du courant. Sur chacun, relever l’abscisse et l’ordonnée avant de comparer ces instants au tracé de la vitesse.

#### Solution

Sur la courbe de $I_{\mathrm{bat}}$ du DTS2, les deux pics principaux atteignent **environ $65\ \mathrm{A}$ vers $13{,}5\ \mathrm{s}$** et **$175\ \mathrm{A}$ vers $28{,}5\ \mathrm{s}$**. Ils coïncident avec les deux phases d’accélération, qui commencent respectivement à 10 et à 25 s.

> [!METHODE]
> Reporter l’abscisse de chaque pic du courant sur la courbe de vitesse permet d’identifier la phase du mouvement. Les temps cités dans le texte repèrent les débuts des phases. Les maximums du courant s’observent à l’intérieur de ces phases.

### QB.4

> [!INDICATION]
> Relever au début et à la fin du cycle la charge sur la courbe en ampères-heures. Calculer la perte nette en proportion de la charge initiale.

> [!INDICATION]
> Comparer la décharge cumulée au maximum autorisé. Pour contrôler aussi le dernier trajet en cours de cycle, repérer à quel niveau descend la charge avant la fin du freinage régénératif.

#### Solution

Sur le DTS2, la charge passe d’environ $Q_0 = 123{,}53\ \mathrm{Ah}$ au départ à $Q_f = 123{,}11\ \mathrm{Ah}$ en fin de cycle. La décharge nette estimée est

$$\Delta Q = Q_0 - Q_f$$

$$\Delta Q \approx 0{,}42\ \mathrm{Ah}$$

En prenant la charge initiale comme référence, le taux de décharge en fin de trajet est

$$\mathrm{DoD}_{\mathrm{trajet}} = \frac{\Delta Q}{Q_0}$$

$$\boxed{\mathrm{DoD}_{\mathrm{trajet}} \approx 0{,}34\,\%}$$

Avec une batterie initialement pleine et des trajets identiques sans recharge externe, le bilan en fin de trajet impose d’arrondir le quotient à l’entier inférieur.

$$n_{\mathrm{fin}} = \left\lfloor\frac{0{,}80Q_0}{\Delta Q}\right\rfloor$$

soit **environ 235 trajets** pour cette lecture graphique. Pour respecter le seuil à chaque instant, on tient aussi compte du minimum de charge en cours de trajet, lu à environ $122{,}91\ \mathrm{Ah}$. La baisse maximale sur un cycle vaut alors $\Delta Q_{\mathrm{pic}}\approx0{,}62\ \mathrm{Ah}$.

$$n_{\mathrm{cycle}} = 1+\left\lfloor\frac{0{,}80Q_0-\Delta Q_{\mathrm{pic}}}{\Delta Q}\right\rfloor$$

Cela donne **environ 234 trajets** si la limite est vérifiée pendant tout le dernier cycle. Ces estimations dépendent de la précision de lecture de la courbe.

> [!PIEGE]
> Pour un contrôle pendant tout le dernier trajet, les $n-1$ premiers trajets ont déjà prélevé leur perte nette. Au point le plus bas du trajet $n$, ajouter la perte maximale d’un cycle à cette décharge cumulée. Le quotient dépend de l’écart entre deux valeurs voisines sur le graphe, ce qui explique la sensibilité du nombre de trajets à la lecture.

### QB.5

> [!INDICATION]
> Pour chacune des cases vides, utiliser l’abscisse du temps sur la courbe « Motor Speeds » du DTS2 et lire le régime en tours par minute.

> [!INDICATION]
> Passer des tours aux radians et des minutes aux secondes. Calculer ensuite la puissance mécanique avec le couple signé du DRS4.

#### Solution

Lire $N$ sur la courbe de vitesse du moteur du DTS2 aux temps du tableau. La vitesse angulaire puis la puissance mécanique en kilowatts se calculent par

$$\Omega = \frac{2\pi N}{60}$$

$$P_{\text{méca}} = \frac{C\Omega}{1\,000}$$

Le DRS4 complété est donné ci-dessous. Les valeurs des points 1 et 3 sont celles déjà inscrites sur le document réponse.

| Point | Temps (s) | $C$ (N·m) | $N$ (tr·min⁻¹) | $\Omega$ (rad·s⁻¹) | $P_{\text{méca}}$ (kW) | Signe |
| --- | ---: | ---: | ---: | ---: | ---: | :---: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 12,5 | 162 | 800 | 83 | 13,4 | + |
| 2 | 20 | 12,5 | ≈ 1 400 | ≈ 147 | ≈ 1,8 | + |
| 3 | 28 | 190 | 2 300 | 240 | 45,6 | + |
| 4 | 30 | 78 | ≈ 3 200 | ≈ 335 | ≈ 26,1 | + |
| 5 | 45 | 19 | ≈ 5 000 | ≈ 524 | ≈ 9,9 | + |
| 6 | 55 | 0 | ≈ 4 850 | ≈ 508 | 0 | 0 |
| 7 | 70 | −17 | ≈ 3 600 | ≈ 377 | ≈ −6,4 | − |
| 8 | 80 | −54 | ≈ 2 000 | ≈ 209 | ≈ −11,3 | − |

> [!METHODE]
> Un tour représente $2\pi$ radians. Au point 7 par exemple, le régime d’environ $3\,600\ \mathrm{tr\,min^{-1}}$ donne $\Omega \approx 377\ \mathrm{rad\,s^{-1}}$. Le produit par le couple de $-17\ \mathrm{N\,m}$ vaut environ $-6\,410\ \mathrm{W}$, soit $-6{,}4\ \mathrm{kW}$. Le signe indique le sens du transfert mécanique.

### QB.6

> [!INDICATION]
> Choisir l’abscisse et l’ordonnée d’après les légendes du DRS4, puis utiliser le tableau de la QB.5 pour placer les points.

> [!INDICATION]
> Comparer les signes de chacune des coordonnées avec ceux du DTS3 pour nommer les quadrants.

#### Solution

Sur le DRS4, le couple se lit en abscisse et la vitesse angulaire en ordonnée. Reporter les coordonnées des points 0, 2, 4, 5, 6, 7 et 8 données par le tableau de QB.5.

| Position sur le DRS4 | Points | Mode selon le DTS3 |
| --- | --- | --- |
| Au-dessus de l’axe horizontal, à droite de l’axe vertical | 1, 2, 3, 4 et 5 | **Quadrant 1**, moteur en marche avant |
| Au-dessus de l’axe horizontal, à gauche de l’axe vertical | 7 et 8 | **Quadrant 4**, générateur en marche avant |
| Origine puis demi-axe vertical positif | 0 puis 6 | Puissance mécanique nulle |

Les quadrants sont nommés d’après les signes de $C$ et de $\Omega$ du DTS3. Les axes du DRS4 sont intervertis par rapport au DTS3.

> [!PIEGE]
> Le DTS3 porte la vitesse en abscisse, tandis que le DRS4 y porte le couple. Un point situé en haut à gauche sur le DRS4 correspond à un couple négatif et une vitesse positive. Le numéro de quadrant se lit avec ces signes sur le DTS3.

### QB.7

> [!INDICATION]
> Suivre le signe du courant sur le DRS5 et le sens des échanges de puissance sur le DTS2. Repérer l’intervalle où la machine rend de l’énergie à la batterie.

> [!INDICATION]
> Reporter les changements d’état à la même abscisse de temps sur les deux lignes du DRS5. Associer les couleurs demandées aux modes obtenus.

#### Solution

Le **freinage régénératif pendant la décélération** entraîne la machine par les roues. La vitesse angulaire reste positive tandis que le couple devient négatif. La machine fonctionne alors en générateur et recharge la batterie, ce que confirme le courant négatif du DRS5.

| Intervalle à reporter sur le DRS5 | Ligne « Batterie » | Ligne « Motorisation » |
| --- | --- | --- |
| Départ à l’arrêt, jusqu’à environ 10 s | Pas de trait coloré | Pas de trait coloré |
| D’environ 10 s au passage par zéro vers 55 s | **Rouge**, décharge | **Rouge**, moteur |
| Du passage par zéro à l’arrêt final, vers 93 s | **Vert**, recharge | **Vert**, générateur |
| Fin du cycle à l’arrêt | Pas de trait coloré | Pas de trait coloré |

Le passage au vert se place au changement de signe du courant pour la batterie et au changement de signe de la puissance mécanique pour la motorisation. La décélération commence vers 50 s, quelques secondes avant le passage en générateur.

> [!METHODE]
> En mode moteur, la batterie fournit de l’énergie électrique à la machine, qui fournit une puissance mécanique aux roues. En mode générateur, les roues entraînent la machine, qui fournit une puissance électrique à la batterie. Le changement de signe de la puissance mécanique repère cette inversion.

## Bilan

Pour valider une exigence, relever le seuil dans le diagramme, utiliser les données qui correspondent au périmètre demandé, puis écrire une comparaison avec l’unité et le verdict. Dans ce sujet, la réserve d’énergie, la puissance maximale et la part des renouvelables répondent chacune à un critère différent.

Les méthodes à réutiliser sont la conversion entre joules et mégawattheures, le calcul d’une puissance utile par le rendement, le bilan d’émissions par mode de production et la détermination des adresses extrêmes à partir d’un préfixe IPv4. Pour une chaîne réversible, lire les chronogrammes à la même abscisse, garder le signe du couple et repérer le sens du transfert d’énergie avant de tracer les états de la batterie et de la motorisation.

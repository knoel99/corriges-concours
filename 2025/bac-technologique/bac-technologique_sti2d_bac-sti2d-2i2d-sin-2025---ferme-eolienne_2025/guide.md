# Bac technologique STI2D — bac STI2D 2I2D SIN 2025 - Ferme éolienne 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/751e16fb02f7f41968353d39752f9ed15530a079#diff-ea7e62993b001b13d505d01d226c653e1a237327861c93ab2b9d9467d631c2d4) |

## Présentation du sujet

L’épreuve de spécialité 2I2D du 18 juin 2025 (25-2D2IDSINME1) porte sur un parc éolien terrestre de cinq machines. Les 44 questions se répartissent en deux études indépendantes.

- La **partie commune** vaut 12 points. Elle fait passer du choix d’un site au bilan d’énergie, au financement, à la chaîne de puissance, au dimensionnement du mât, puis à l’adressage et au codage d’une mesure.
- La **partie spécifique SIN** vaut 8 points. Elle aborde le codeur de position, la conversion du Gray en binaire, l’acquisition analogique de la direction du vent, la décision d’orientation et le délai de rafraîchissement d’un poste de supervision.

L’épreuve dure 4 h. Le sujet propose 2 h 30 pour la partie commune et 1 h 30 pour la partie spécifique. Les deux parties se rédigent sur des copies séparées et tous les documents réponses sont à rendre. Les bilans d’énergie, le coefficient de sécurité et le nombre de positions du codeur sont des calculs courts. Repérez tôt les questions qui demandent un tracé ou une lecture graphique pour reporter les réponses sur le bon document.

Pour travailler une question, essayez d’abord à partir de l’énoncé, puis ouvrez une indication si nécessaire. Les références aux plans, courbes, schémas et trames renvoient aux figures du PDF du sujet, plusieurs de ces données ayant disparu dans l’extraction texte.

## Partie commune — Projet de ferme éolienne

Les six parties suivent les choix du bureau d’études puis la surveillance en exploitation. Les données de production sont recalculées avec les hypothèses propres à chaque étude.

## Partie 1 — Comment choisir le lieu d’implantation des éoliennes ?

Le recul réglementaire est un critère à vérifier sur la carte. La grille d’impact permet ensuite de comparer les implantations admissibles à partir du milieu naturel, des usages du site et du paysage.

### Q1.1

> [!INDICATION]
> Transformez le recul imposé en une longueur sur le plan à l’aide de la barre d’échelle.

> [!INDICATION]
> Répétez la construction autour de chaque éolienne et vérifiez quels symboles d’habitation se trouvent à l’intérieur.

#### Solution

Sur le DR1, prendre pour rayon **2,5 fois la longueur de la barre de 200 m**. Tracer un cercle de ce rayon centré sur chacune des six éoliennes du projet 1, puis sur chacune des cinq éoliennes du projet 2. Sur les deux plans, les symboles d’habitation restent à l’extérieur des disques. **Le recul minimal de 500 m est respecté pour les deux projets.**

La distance à l’habitation la plus proche suffit à vérifier la condition pour une éolienne. Un symbole sur le cercle serait à la limite autorisée.

### Q1.2

> [!INDICATION]
> Dans le DT1, repérez pour chaque critère si l’effet décrit réduit ou accentue une nuisance.

> [!INDICATION]
> Faites le total de chaque ligne du DR2 après avoir attribué tous les signes.

#### Solution

| Critère du projet 1 | Pondération | Critère du projet 2 | Pondération |
| --- | ---: | --- | ---: |
| C1.1 | −1 | C2.1 | +1 |
| C1.2 | +1 | C2.2 | +1 |
| C1.3 | −1 | C2.3 | +1 |
| C1.4 | −1 | C2.4 | +1 |
| C1.5 | +1 | C2.5 | +1 |
| C1.6 | −1 | C2.6 | +1 |
| C1.7 | −1 | C2.7 | +1 |
| **Total** | **−3** | **Total** | **+7** |

Pour le projet 1, les critères favorables sont l’évitement des zones à enjeu écologique et l’usage des chemins existants, compatible avec les pratiques agricoles. La ligne de six machines, le surcroît d’emprise et la proximité des secteurs sensibles expliquent les autres signes. Le projet 2 retient aussi les deux avantages communs et améliore les critères sur lesquels le projet 1 est défavorable.

### Q1.3

> [!INDICATION]
> Vérifiez d’abord que chaque projet est admissible au regard du recul, puis utilisez les écarts entre les critères d’impact.

#### Solution

**Retenir le projet 2.** Comme le projet 1, il respecte le recul réglementaire. Son score est supérieur. Avec cinq éoliennes, dont une décalée au nord, il réduit l’emprise au sol, l’effet barrière pour les oiseaux et l’impact visuel. Il éloigne également les éoliennes des secteurs sensibles proches de la Mâtre.

Le DT1 indique que la largeur du parc passe de 1 600 m à 1 100 m. Les espacements augmentent, ce qui réduit l’effet barrière lors des migrations. Les deux machines les plus à l’est du projet 1 sont retirées et l’éolienne E5 du projet 2 est placée au nord. Ces choix expliquent le gain dans le milieu naturel et dans le paysage.

## Partie 2 — L’augmentation de cette production « verte » permet-elle d’assurer l’équivalent des besoins en énergie électrique des communes environnantes ?

Une puissance, en MW, donne l’énergie par unité de temps. En multipliant par une durée en heures, on obtient des MWh. Le facteur de charge rapporte l’énergie produite à celle que donnerait un fonctionnement nominal continu.

### Q2.1

> [!INDICATION]
> Prenez le facteur de charge correspondant à la filière étudiée dans le DT2, puis calculez l’énergie nominale du parc sur une année.

> [!INDICATION]
> Exprimez la durée en heures et appliquez le facteur de charge à la production nominale.

#### Solution

La puissance nominale totale est de 12 MW pour cinq machines de 2,4 MW. Le DT2 donne un facteur de charge éolien de 22 %. Sur une année de 365 jours, la durée considérée est de 8 760 h.

$$
E_{\mathrm{an}} = f_c P_{\mathrm{parc}} T
$$

$$
E_{\mathrm{an}} = 0{,}22 \times 12 \times 8\,760\ \mathrm{MWh}
$$

La production annuelle ainsi estimée vaut **23 126,4 MWh**, soit environ 23,1 GWh.

On peut aussi calculer la durée équivalente de fonctionnement à pleine puissance.

$$
T_{\text{équiv.}} = f_c T
$$

Avec les données du sujet, elle vaut 1 927,2 h. Ce produit résume l’effet des périodes de production à puissance variable sur l’énergie totale.

### Q2.2

> [!INDICATION]
> Pour diviser l’énergie du parc par celle d’un foyer, exprimez les deux valeurs dans la même unité et pour la même durée.

#### Solution

La consommation de référence par foyer est de 3 200 kWh par an, soit 3,2 MWh par an.

$$
N_{\mathrm{foyers}} = \frac{E_{\mathrm{an}}}{E_{\mathrm{foyer}}}
$$

$$
N_{\mathrm{foyers}} = \frac{23\,126{,}4}{3{,}2}
$$

La production équivaut à la consommation annuelle de **7 227 foyers**, hors eau chaude sanitaire et chauffage.

### Q2.3

> [!INDICATION]
> Comparez production et besoins à l’échelle de l’année, puis reliez cette substitution d’énergie à l’objectif climatique.

#### Solution

$$
E_{\mathrm{besoins}} = 7\,000 \times 3{,}2\ \mathrm{MWh}
$$

Les besoins annuels retenus s’élèvent à **22 400 MWh**, un volume inférieur à la production estimée. Le parc produit donc l’équivalent annuel des besoins d’électricité des 7 000 foyers sur le périmètre étudié. Cette production renouvelable sans combustion contribue à réduire les émissions de gaz à effet de serre lorsqu’elle se substitue à des sources fossiles.

La marge annuelle dans ce bilan est de 726,4 MWh. La production varie avec le vent et les besoins varient avec l’heure et la saison. Le réseau équilibre les écarts instantanés entre production et consommation.

## Partie 3 — Ce projet est-il économiquement viable ?

Il faut distinguer les sommes versées une fois à l’installation et les flux annuels. Un montant cumulé à l’année $t$ comprend les flux de toutes les années jusqu’à $t$.

### Q3.1

> [!INDICATION]
> Associez chaque tarif du DT3 à la grandeur correspondante et repérez à quelle somme s’applique le pourcentage annuel.

> [!INDICATION]
> Convertissez la puissance dans l’unité de facturation, puis les montants en k€.

#### Solution

La puissance installée est de 12 000 kW. L’investissement $I$ est le produit du coût par kW par cette puissance. La maintenance annuelle $M$ représente 3 % de $I$. La recette annuelle $R$ est le produit du tarif de rachat par la production de 25 000 MWh prévue dans cette partie.

| Rubrique du DR3 | Calcul en k€ | Montant en k€ |
| --- | ---: | ---: |
| Investissement initial | $1\,500 \times 12\,000 / 1\,000$ | **18 000** |
| Exploitation, entretien et maintenance sur un an | $0{,}03 \times 18\,000$ | **540** |
| Recette de vente sur un an | $100 \times 25\,000 / 1\,000$ | **2 500** |

Le DT3 inclut le démantèlement dans le prix d’investissement. Le coût de 540 k€ couvre l’ensemble exploitation, entretien et maintenance pour une année. Le modèle reconduit ce coût et la recette annuelle sans changer leur montant.

### Q3.2

> [!INDICATION]
> Pour chaque droite, déterminez la somme déjà engagée au départ et celle qui s’ajoute chaque année.

> [!INDICATION]
> Placez les deux ordonnées à l’origine puis calculez un second point, de préférence vers la fin de l’axe des années.

#### Solution

Pour $t$ en années, les montants cumulés en k€ sont donnés par

$$
R(t) = 2\,500t
$$

$$
D(t) = 18\,000 + 540t
$$

Tracer sur le DR4 les deux droites à partir de ces points.

| Droite | Tracé du DR4 | À l’année 0 | À l’année 15 |
| --- | --- | ---: | ---: |
| Recettes | Trait plein | 0 k€ | 37 500 k€ |
| Dépenses | Trait discontinu à tirets | 18 000 k€ | 26 100 k€ |

L’ordonnée à l’origine représente le cumul avant la première année de production. La pente est exprimée en k€ par an. La pente des recettes étant la plus forte, leur droite finit par rattraper celle des dépenses.

> [!PIEGE]
> Le DR4 représente les cumuls. Un montant annuel constant ajoute la même somme chaque année, ce qui donne une droite croissante.

### Q3.3

> [!INDICATION]
> Au croisement des deux droites, quel est l’écart entre les cumuls ?

> [!INDICATION]
> Rapportez l’investissement de départ au gain net d’une année, puis comparez la durée trouvée à la durée de vie.

#### Solution

Au seuil de rentabilité, le gain annuel (recettes moins maintenance) cumulé compense l’investissement.

$$
t_{\mathrm{seuil}} = \frac{I}{R-M}
$$

$$
t_{\mathrm{seuil}} = \frac{18\,000}{2\,500-540}\ \mathrm{ans}
$$

Le seuil est franchi après **environ 9,18 ans, au cours de la dixième année**. À la fin de la neuvième année, les recettes restent en deçà des dépenses. À la fin de la dixième, elles les dépassent. La durée d’exploitation prévue étant de 25 ans, **le projet est viable selon le modèle du sujet**.

Les cumuls aux années entières encadrent le point d’intersection.

| Fin d’année | Recettes cumulées | Dépenses cumulées | Solde |
| ---: | ---: | ---: | ---: |
| 9 | 22 500 k€ | 22 860 k€ | −360 k€ |
| 10 | 25 000 k€ | 23 400 k€ | +1 600 k€ |

Sur les 25 ans du DT3, le solde cumulé vaut 31 000 k€ dans le même modèle à flux annuels constants.

## Partie 4 — Les éoliennes choisies conviennent-elles au regard des objectifs de la production visée ?

Le diagramme des blocs internes permet de suivre deux types de flux. Les flux de puissance transfèrent de l’énergie entre composants. Les flux d’information transportent des mesures ou des commandes. Le rendement d’un bloc est le rapport entre sa puissance utile en sortie et sa puissance reçue.

### Q4.1

> [!INDICATION]
> Pour chaque étiquette en trait plein, identifiez ce qui transporte l’énergie sur la liaison visée. Cherchez l’organe qui transforme la rotation en électricité.

#### Solution

| Étiquette en traits pleins du DR5 | Forme d’énergie |
| --- | --- |
| Sortie du rotor à pales vers l’arbre principal | **Mécanique** |
| Sortie du multiplicateur vers la génératrice | **Mécanique** |
| Sortie de la génératrice vers le convertisseur | **Électrique** |

L’énergie reste électrique en sortie du convertisseur et du transformateur.

Le multiplicateur modifie la vitesse de rotation transmise par les arbres. La génératrice transforme la puissance mécanique qu’elle reçoit. L’étage électrique adapte ensuite la puissance aux caractéristiques du réseau.

### Q4.2

> [!INDICATION]
> Comparez l’origine de l’énergie à l’entrée de l’éolienne et le stade auquel se trouve l’électricité au point de raccordement.

#### Solution

- **A — énergie primaire**. Le vent apporte une énergie mécanique disponible dans la nature.
- **B — énergie secondaire**. L’électricité est issue de la conversion et livrée au réseau à la sortie du transformateur.

L’énergie finale est celle qui est livrée au consommateur. L’énergie utile correspond au service produit par son appareil, par exemple la lumière émise par une lampe. Sur le DR5, la frontière étudiée englobe la production de l’électricité jusqu’à son injection.

### Q4.3

> [!INDICATION]
> Suivez la liaison qui transmet la puissance depuis le vent jusqu’au réseau. Repérez ensuite les liaisons associées aux mesures et aux commandes.

#### Solution

En **rouge**, suivre le trajet **A (vent) → rotor à pales → arbre principal → multiplicateur → génératrice asynchrone → convertisseur → transformateur → B (réseau électrique)**. Dans le multiplicateur, le trajet passe par le train épicycloïdal puis le train classique. Dans la génératrice, relier en rouge le rotor au stator.

En **vert**, repasser les liaisons fines de l’unité de contrôle-commande. Elle reçoit les positions angulaires des pales et de la nacelle et échange des informations avec le groupe hydraulique, le système de lubrification, le convertisseur et le transformateur.

Les liaisons épaisses qui desservent le groupe hydraulique et la lubrification sont des branches auxiliaires. Du côté information, relevez les deux retours repérés par leur position angulaire avant de suivre les autres connexions de l’unité de contrôle-commande.

### Q4.4

> [!INDICATION]
> Construisez le point de la courbe à l’aide d’une verticale depuis la vitesse donnée. Lisez ensuite l’ordonnée grâce à une horizontale.

#### Solution

Sur le DR6, partir de **5,5 m/s** en abscisse, monter à la courbe, puis reporter son ordonnée. La puissance du vent à l’entrée d’une éolienne est d’environ **1 000 kW**.

> [!PIEGE]
> L’ordonnée du DR6 donne la puissance du vent avant les conversions. Pour obtenir la puissance électrique à partir de cette lecture, il faut tenir compte du rendement de la chaîne.

### Q4.5

> [!INDICATION]
> Faites correspondre les cinq étiquettes de rendement du DR5 avec les désignations du tableau DT4.

#### Solution

| Bloc du DR5 | Rendement fourni par le DT4 |
| --- | ---: |
| Pales ($\eta_p$) | **80 %** |
| Multiplicateur ($\eta_m$) | **85 %** |
| Génératrice asynchrone ($\eta_g$) | **90 %** |
| Convertisseur ($\eta_c$) | **99 %** |
| Transformateur ($\eta_t$) | **95 %** |

Dans le synoptique DT4, on retrouve dans l’ordre les organes 17, 13, 10, 18 et 21. Les cinq cases du DR5 correspondent à ces organes.

### Q4.6

> [!INDICATION]
> Pour deux blocs en série, la puissance disponible après le premier est la puissance reçue par le suivant.

> [!INDICATION]
> Convertissez les rendements en nombres décimaux. Puis calculez la puissance électrique et passez de la puissance à l’énergie annuelle.

#### Solution

$$
\eta = \eta_p \eta_m \eta_g \eta_c \eta_t
$$

$$
\eta = 0{,}80 \times 0{,}85 \times 0{,}90 \times 0{,}99 \times 0{,}95
$$

Le rendement global est d’environ **57,6 %**. Avec une puissance moyenne du vent $P_v$ de 1 MW par éolienne pendant 8 760 h, on obtient

$$
E_{\text{éolienne}} = \eta P_v T
$$

$$
E_{\text{éolienne}} \simeq 5\,042\ \mathrm{MWh}
$$

Chaque rendement s’applique à ce qui reste de la puissance après le bloc précédent. Le produit obtenu donne, pour la puissance du vent fixée dans l’énoncé,

$$
P_{\text{élec.}} = 0{,}575586\ \mathrm{MW}
$$

C’est cette valeur non arrondie qui est multipliée par la durée annuelle. Le pourcentage arrondi est adapté à la présentation du rendement.

### Q4.7

> [!INDICATION]
> Calculez d’abord la production des cinq machines. Comparez l’écart au chiffre du bureau d’études pour apprécier son importance relative.

#### Solution

En conservant le rendement non arrondi, on obtient

$$
E_{\mathrm{parc}} = 5 E_{\text{éolienne}}
$$

$$
E_{\mathrm{parc}} \simeq 25\,211\ \mathrm{MWh}
$$

L’écart avec les 25 000 MWh annoncés est d’environ 211 MWh, soit 0,84 % de cette estimation. **L’estimation du bureau d’études est cohérente avec les hypothèses du calcul.**

> [!METHODE]
> Les hypothèses du calcul doivent rester celles de la partie en cours. Le facteur de charge régional s’applique à la puissance nominale dans la partie 2. Le rendement s’applique à la puissance moyenne du vent dans la partie 4.

## Partie 5 — Le mât des éoliennes peut-il résister aux actions mécaniques qu’il subit tout en limitant son impact environnemental ?

Le mât est modélisé par une structure verticale fixée au sol. On identifie d’abord le mode de sollicitation, puis on compare la contrainte calculée dans le matériau à la limite élastique en tenant compte du coefficient de sécurité demandé.

### Q5.1

> [!INDICATION]
> Imaginez une tige verticale fixée au sol, poussée horizontalement. Identifiez la déformation dominante.

#### Solution

**Le mât est principalement sollicité en flexion.** Les efforts horizontaux du vent sont transversaux à son axe et provoquent sa flexion par rapport à l’encastrement au sol.

Sous cette sollicitation, les fibres longitudinales sont étirées d’un côté du mât et comprimées de l’autre, ce qui caractérise la flexion.

### Q5.2

> [!INDICATION]
> Sur le mât isolé, repérez la zone qui concentre les contraintes les plus fortes. Quel rôle joue la distance entre une section du mât et l’effort appliqué sur le rotor ?

#### Solution

**Entourer la zone 1**, au pied du mât. La simulation du DR7 y montre les contraintes les plus élevées, ce qui correspond à la section où le moment de flexion est maximal.

Pour un effort donné, le moment de flexion augmente avec le bras de levier. La force exercée au niveau du rotor a son bras de levier maximal par rapport au pied du mât.

### Q5.3

> [!INDICATION]
> Appliquez le rapport indiqué en mettant les deux contraintes dans la même unité.

#### Solution

$$
s = \frac{R_e}{\sigma_{\max}}
$$

$$
s = \frac{6{,}204 \times 10^8}{7{,}056 \times 10^7}
$$

Le coefficient de sécurité vaut **environ 8,79**, sans unité.

Le calcul peut se faire en pascals ou en mégapascals. Dans cette dernière unité, le numérateur vaut 620,4 MPa et le dénominateur 70,56 MPa. L’unité se simplifie dans le quotient.

### Q5.4

> [!INDICATION]
> Le coefficient de sécurité demandé est une valeur minimale. Comparez-la à la valeur obtenue.

#### Solution

Avec un coefficient de sécurité de 8,79, supérieur au seuil de 3, **le mât résiste aux efforts du vent considérés**. La marge permet d’envisager une optimisation pour cette sollicitation.

Le même contrôle peut s’écrire en raisonnant sur la contrainte admissible.

$$
\sigma_{\mathrm{adm}} = \frac{R_e}{3}
$$

Elle vaut 206,8 MPa, ce qui est supérieur aux 70,56 MPa relevés dans la simulation de flexion.

### Q5.5

> [!INDICATION]
> Cherchez une modification de la répartition de la matière en tenant compte de la zone critique.

> [!INDICATION]
> En gardant à l’esprit le rapport calculé en Q5.3, trouvez un second levier lié au matériau.

#### Solution

- Adapter la géométrie à la flexion, par exemple en adoptant un mât conique creux plus large au pied, afin de placer davantage de matière dans la zone la plus sollicitée.
- À géométrie inchangée, choisir une nuance d’acier moins coûteuse, même si sa limite élastique est plus basse, à condition de conserver un coefficient de sécurité d’au moins 3.

À géométrie et contrainte maximale inchangées, un acier doit garder une limite élastique d’au moins 211,68 MPa pour atteindre le coefficient 3.

$$
R_{\min} = 3 \sigma_{\max}
$$

Après un changement de géométrie, la contrainte maximale est à recalculer. La marge initiale indique la possibilité d’étudier un allègement et le nouveau calcul permet de le valider.

### Q5.6

> [!INDICATION]
> Prenez le cylindre comme référence du pourcentage. Reliez ensuite la réduction de volume à la matière et aux coûts qu’elle représente.

#### Solution

Le volume économisé est de 6,92 m³ d’acier par mât.

$$
g = \frac{V_{\mathrm{cylindrique}}-V_{\mathrm{conique}}}{V_{\mathrm{cylindrique}}} \times 100\,\%
$$

$$
g = \frac{34{,}7-27{,}78}{34{,}7} \times 100\,\%
$$

**Le gain est d’environ 20 %.** Le pilier **environnemental** est concerné par la diminution de la masse d’acier à produire et des ressources associées. Le pilier **économique** l’est par la réduction de la quantité d’acier à acheter et à transporter.

À matériau identique, la masse d’acier est proportionnelle au volume. Son gain relatif est donc lui aussi d’environ 20 %.

## Partie 6 — Comment surveiller à distance et de façon fiable le fonctionnement des éoliennes ?

Dans un sous-réseau IPv4, le masque sépare la partie réseau, commune aux équipements, de la partie hôte. Dans la trame de surveillance, la valeur d’un octet s’obtient en additionnant les puissances de deux correspondant aux bits à 1.

### Q6.1

> [!INDICATION]
> Lisez le masque du DR8. Conservez la partie réseau commune et repérez les adresses occupées avant de choisir les valeurs de la partie hôte.

#### Solution

Le DR8 donne le masque `255.255.255.0`, donc le sous-réseau `210.119.73.0/24`. Sur ce LAN, le routeur utilise `210.119.73.1` et le serveur local `210.119.73.5`.

| Éolienne | Adresse IPv4 proposée |
| --- | --- |
| E1 | `210.119.73.6` |
| E2 | `210.119.73.7` |
| E3 | `210.119.73.8` |
| E4 | `210.119.73.9` |
| E5 | `210.119.73.10` |

Avec le masque indiqué, les trois premiers octets sont les mêmes pour les cinq éoliennes et la partie hôte tient dans le quatrième. Le choix proposé est un exemple. Toute série de cinq adresses hôtes libres et distinctes du même sous-réseau convient.

### Q6.2

> [!INDICATION]
> Comptez toutes les combinaisons de la partie hôte, puis enlevez les deux adresses réservées et les adresses des appareils déjà présents.

#### Solution

Les huit bits de la partie hôte donnent $2^8$ possibilités. Retirer l’adresse réseau `210.119.73.0` et l’adresse de diffusion `210.119.73.255`, puis les sept adresses utilisées par le routeur, le serveur et les cinq éoliennes.

$$
N_{\mathrm{libres}} = 2^8 - 2 - 7
$$

**Il reste 247 adresses hôtes disponibles sur le LAN représenté.**

Le réseau offre 254 adresses utilisables avant équipement. Le routeur est compté une fois, par son interface LAN. Son adresse côté WAN appartient à l’autre réseau.

### Q6.3

> [!INDICATION]
> Attribuez le poids 1 au bit de droite, puis doublez ce poids à chaque rang vers la gauche.

> [!INDICATION]
> Une fois la valeur entière trouvée, appliquez en sens inverse la règle de codage donnée dans l’énoncé.

#### Solution

$$
N = 2^6 + 2^5 + 2^3 + 2^0
$$

L’octet vaut **105 en décimal**. Comme $N$ représente dix fois la valeur réelle, on obtient

$$
\boxed{f = 10{,}5\ \mathrm{tr\cdot min^{-1}}}
$$

Le poids d’un bit est fixé par sa position, même lorsque le bit vaut zéro. La fréquence se déduit de la valeur entière selon la relation suivante.

$$
f = \frac{N}{10}\ \mathrm{tr\cdot min^{-1}}
$$

### Q6.4

> [!INDICATION]
> Distinguez le nombre de machines à relier au centre et l’espace d’adressage nécessaire à chacun des sites.

> [!INDICATION]
> Examinez à la fois la plus grande valeur à coder et le changement de mesure représenté par un incrément de l’octet.

#### Solution

Les cinq éoliennes de chaque site peuvent être adressées sur leur réseau local. Le routeur de chaque site permet la remontée vers la supervision distante. L’installation à surveiller comprend **100 éoliennes**, réparties sur 20 sites.

Le codage non signé sur un octet offre des codes de 0 à 255, soit une plage de 0 à 25,5 tr/min avec un pas de 0,1 tr/min. À 13,2 tr/min, le code est 132 et tient sur un octet. **L’adressage et le format de la mesure sont compatibles avec la surveillance demandée.**

Un code supplémentaire correspond à un dixième de tour par minute. Le réseau permet d’identifier les équipements et le codage représente les valeurs de la mesure. La partie D vérifie séparément que le délai de transfert suffit au rafraîchissement demandé.

> [!PIEGE]
> On interprète ici les huit bits comme un entier non signé. Un entier signé sur huit bits aurait une borne supérieure de 127.

## Partie spécifique — Systèmes d’information et numérique

L’orientation combine une mesure de position, une mesure de direction du vent et une règle de décision. La dernière étude évalue le débit de rafraîchissement dans la salle de supervision.

## Partie A — Comment acquérir l’orientation de la nacelle ?

Un capteur acquiert une grandeur physique et la traduit en signal. Pour choisir un codeur, on examine séparément la plage de mesure, le nombre de positions discernables et l’interface de communication.

### QA.1

> [!INDICATION]
> Repérez les blocs qui reçoivent directement une grandeur physique, celui qui en tire les consignes et celui qui assure la liaison vers le réseau.

#### Solution

| Bloc du DRS1 | Fonction |
| --- | --- |
| Codeur | **Acquérir** la position angulaire de la nacelle |
| Girouette | **Acquérir** l’orientation du vent |
| Unité de traitement | **Traiter** les données et élaborer les consignes |
| Carte réseau | **Communiquer** les informations |

La carte réseau reçoit des informations par la liaison série et les transmet sur Ethernet. Le variateur, qui reçoit les consignes de vitesse et de sens, agit sur l’alimentation du moteur.

### QA.2

> [!INDICATION]
> À chaque point, demandez-vous si la grandeur existe déjà dans le système physique, si c’est une tension variable, un état binaire ou un échange de données.

#### Solution

| Point du DRS1 | Nature |
| --- | --- |
| 1 | **Grandeur physique**. Position angulaire de la nacelle, à l’entrée du codeur. |
| 2 | **Tension analogique**. Image de l’orientation du vent à la sortie de la girouette. |
| 3 | **Signal logique**. Consigne de sens de rotation sur deux états, 0 (avant) ou 1 (arrière). |
| 4 | **Information numérique**. Données échangées sur la liaison série avec la carte réseau. |

Au point 4, les données numériques sont des suites de bits envoyés les uns à la suite des autres. Au point 2, la mesure est représentée par l’amplitude de la tension.

### QA.3

> [!INDICATION]
> Calculez le nombre de tours réellement parcourus par l’axe du codeur pendant la course maximale de la nacelle.

> [!INDICATION]
> Dans le DTS1, filtrez les modèles selon le caractère absolu, l’étendue et l’interface requise.

#### Solution

Le nombre de tours du codeur vaut le nombre de tours de la nacelle multiplié par $20/3$.

$$
n_{\max} = 3 \times \frac{20}{3}
$$

Il faut couvrir **20 tours du codeur** et connaître la position dès la lecture. Le **RM8003** du DTS1 est un codeur absolu multitours, d’étendue 4 096 tours, doté de l’interface SSI. Il répond aux trois critères.

Le RO3101 est incrémental et utilise IO-Link. La position d’un codeur incrémental se reconstruit à partir d’une référence et d’un comptage. Le RN6066 dispose du SSI, mais sa mesure absolue se répète à chaque tour. Le choix doit pouvoir distinguer deux positions identiques sur un tour lorsqu’elles sont atteintes à des tours différents.

### QA.4

> [!INDICATION]
> Chaque bit offre deux états. Combien de combinaisons obtient-on en prenant douze bits indépendants ?

#### Solution

Un code sur 12 bits comporte $2^{12}$ combinaisons. Le codeur mesure donc **4 096 positions distinctes par tour**.

Avec un entier non signé sur 12 bits, le premier code vaut 0 et le dernier 4 095. Le code 0 compte parmi les 4 096 positions.

### QA.5

> [!INDICATION]
> Divisez un tour du codeur par le nombre de positions qu’il distingue.

> [!INDICATION]
> Ramenez l’angle ainsi obtenu à la nacelle en utilisant le rapport entre les nombres de tours.

#### Solution

Le rapport $r$ du nombre de tours du codeur à celui de la nacelle vaut $20/3$.

$$
\Delta\theta_{\mathrm{nacelle}} = \frac{360^\circ}{2^{12}r}
$$

$$
\boxed{\Delta\theta_{\mathrm{nacelle}} \simeq 0{,}0132^\circ}
$$

Le pas sur l’axe du codeur est d’environ 0,0879°.

$$
\Delta\theta_{\mathrm{codeur}} = \frac{360^\circ}{4\,096}
$$

Le codeur tourne plus vite que la nacelle. Un incrément du codeur correspond donc à une variation de l’angle de la nacelle encore plus petite.

### QA.6

> [!INDICATION]
> Vérifiez séparément la course autorisée et le pas de mesure demandé par le cahier des charges.

#### Solution

Le pas de mesure ramené à la nacelle, d’environ 0,0132°, est inférieur aux 2° requis. Les 20 tours du codeur correspondant aux trois tours de la nacelle entrent dans sa plage multitours. **Le système convient en résolution et en étendue de mesure.**

La résolution caractérise l’écart entre deux positions distinguables. Avant exploitation, l’exactitude d’un montage se vérifie aussi par les caractéristiques du capteur et du système couronne-pignon. Le calcul du sujet établit la résolution théorique et l’étendue disponibles.

## Partie B — Comment obtenir une information exploitable de la position angulaire de la nacelle ?

Un mot Gray change d’un seul bit d’une position à la suivante. Le binaire naturel, lui, associe à chaque position du mot un poids qui est une puissance de deux. La conversion permet d’utiliser ces poids pour retrouver la valeur numérique.

### QB.1

> [!INDICATION]
> Séparez le signal d’horloge du signal de données. Délimitez le champ de position à partir des repères de l’oscillogramme.

> [!INDICATION]
> Lisez un niveau par période, au milieu de chaque bit sur le dessin, et respectez l’ordre du poids fort au poids faible.

#### Solution

Sur l’oscillogramme, lire le niveau de données CH2 pendant les douze périodes d’horloge CH1 du champ « position angulaire sur un tour », après le départ de trame. Reporter les bits du poids fort au poids faible dans la ligne supérieure du DRS2.

| Indice | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gray | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 |

Sur la capture, les douze bits de position peuvent se relire en trois groupes de quatre, soit `1010 1000 1010`. Le champ suivant sert à coder le nombre de tours. Les repères de début et de fin de trame servent au découpage.

### QB.2

> [!INDICATION]
> Faites partir la conversion du poids fort. À chaque étape, une entrée du OU exclusif provient du bit Gray courant et l’autre de l’étape binaire précédente.

> [!INDICATION]
> Le résultat d’un OU exclusif vaut 1 lorsque les deux entrées diffèrent.

#### Solution

Copier le bit de poids fort, puis effectuer chaque OU exclusif avec le bit binaire déjà calculé, en descendant de l’indice 10 vers 0.

$$
B_{11} = G_{11}
$$

$$
B_i = G_i \oplus B_{i+1}
$$

| Indice | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Binaire | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 |

Pour l’indice 10, un Gray nul conserve le bit binaire précédent, qui vaut 1. Pour l’indice 9, un Gray égal à 1 l’inverse.

$$
B_{10} = 0 \oplus 1
$$

$$
B_9 = 1 \oplus 1
$$

Chaque sortie binaire sert ensuite d’entrée au OU exclusif de la colonne suivante du DRS2.

### QB.3

> [!INDICATION]
> Le DRS3 utilise l’indice 0 du tableau pour le poids fort. Séparez la copie de ce premier bit de la boucle sur les onze autres.

> [!INDICATION]
> Traduisez l’opération du DTS3 avec l’opérateur `^` et la valeur mémorisée à l’étape précédente.

#### Solution

Compléter les trois zones grisées du DRS3 avec la copie du bit de poids fort, le parcours des indices 1 à 11 et le calcul par OU exclusif.

```text
tab_b[0] = tab_g[0];

POUR (octet i = 1; tant que i < 12; par pas de 1) {
    booléen memo = tab_b[i - 1];
    tab_b[i] = tab_g[i] ^ memo;
}
```

Pour obtenir une fonction opérationnelle à partir de l’extrait, **charger d’abord les 12 bits de `nbre_a_conv` dans `tab_g`, poids fort à l’indice 0**, et initialiser le mot `nbre_bin` avant sa recomposition.

L’initialisation à ajouter avant la conversion peut s’écrire dans le style du DRS3.

```text
mot binaire nbre_bin = 0;
mot binaire valeur = nbre_a_conv;
POUR (octet i = 0; tant que i < 12; par pas de 1) {
    tab_g[11 - i] = valeur MOD 2;
    valeur = valeur DIV 2;
}
```

À chaque étape, le reste de la division par 2 (`MOD 2`) donne le bit de poids faible de `valeur`. On poursuit avec le quotient entier (`DIV 2`). Le bit de poids $2^i$ du mot initial est ainsi rangé à l’indice `11 - i` de `tab_g`. Dans la boucle de recomposition imprimée, `tab_b[11 - i]` est lu à l’envers pour remplir le mot à partir du poids faible.

### QB.4

> [!INDICATION]
> Inversez la règle qui transforme le nombre renvoyé en angle affiché. Décomposez l’entier en puissances de deux et comparez les douze bits au logigramme.

#### Solution

Avec l’échelle d’affichage donnée, la valeur brute est **3 315**.

$$
n = 10 \times 331{,}5
$$

$$
3\,315 = 2^{11} + 2^{10} + 2^7 + 2^6 + 2^5 + 2^4 + 2^1 + 2^0
$$

Le mot attendu est **`110011110011`** comme en QB.2. **La conversion Gray vers binaire est validée pour cette trame**, avec le mot d’entrée chargé dans le tableau.

Le facteur dix est l’échelle d’affichage imposée pour ce contrôle. L’égalité des deux mots teste la conversion sur la capture étudiée. L’initialisation décrite en QB.3 relie ce test à l’exécution effective de la fonction.

## Partie C — Comment orienter l’éolienne face au vent ?

La girouette fournit une tension qui dépend de l’angle. Le convertisseur analogique-numérique transforme cette tension en un entier. On peut ensuite calculer un écart angulaire et le comparer à une bande de tolérance.

### QC.1

> [!INDICATION]
> Repérez dans la documentation le fil de sortie de mesure et les deux fils d’alimentation. Recherchez ensuite la borne analogique demandée sur le DRS4.

#### Solution

D’après le DTS4, câbler le capteur du DRS4 ainsi.

| Fil de la girouette CS024A | Borne de l’unité de traitement |
| --- | --- |
| Noir, alimentation positive | **24 V CC** |
| Blanc, alimentation négative | **Gnd (0 V)** |
| Rouge, sortie analogique 0 à 10 V | **`I-A_03`** |

Le 24 V continu appartient à la plage d’alimentation de 4,5 à 30 V du capteur. Le fil blanc fournit la référence commune pour la tension de sortie mesurée sur le fil rouge.

### QC.2

> [!INDICATION]
> Placez les deux acquisitions avant le calcul de l’écart. Sur la vue de dessus, repérez le sens dans lequel les angles positifs sont comptés.

> [!INDICATION]
> Suivez les deux tests du DRS5 pour identifier les cas où une rotation est demandée et le cas où le chemin atteint directement la fin.

#### Solution

Placer les deux lectures dans les premiers parallélogrammes, le calcul de l’écart dans le rectangle, puis une commande dans chaque branche « oui ».

```text
Cap_Sens_Vent = Lecture capteur sens vent
Cap_Or_Eol = Lecture capteur orientation éolienne
α = Cap_Sens_Vent - Cap_Or_Eol

Si α > 6° :
    Tourner dans le sens trigonométrique
Sinon, si α < −6° :
    Tourner dans le sens horaire
Sinon :
    Fin, sans rotation
```

La nacelle est considérée comme alignée pour un écart compris entre **−6° et +6°**, bornes incluses.

L’ordre des deux lectures est indifférent, pourvu qu’elles précèdent le calcul. Les inégalités des losanges sont strictes. Aux bornes de la bande, le chemin de l’algorigramme atteint la fin.

> [!METHODE]
> Pour calculer un écart entre deux angles de part et d’autre de l’origine, ramenez la différence sur un tour signé avant la comparaison. Une direction de 1° face à une nacelle orientée à 359° donne un écart court de +2°. Le DRS5 demande de placer la soustraction telle qu’elle est fournie.

### QC.3

> [!INDICATION]
> Déterminez le nombre de codes permis par la résolution, puis répartissez la largeur de la plage de tension entre les intervalles.

#### Solution

La plage de 10 V est divisée en $2^{10}$ intervalles de quantification.

$$
q = \frac{10\ \mathrm{V}}{2^{10}}
$$

$$
\boxed{q \simeq 9{,}77\ \mathrm{mV}}
$$

Le quantum est la largeur d’un pas de quantification. Le calcul adopte la convention de 1 024 intervalles sur la pleine échelle. Les codes obtenus sont numérotés de 0 à 1 023.

### QC.4

> [!INDICATION]
> Remontez du code à la tension, en conservant le quantum exact. Utilisez ensuite successivement la courbe de tension et celle d’orientation dans le DTS4.

#### Solution

$$
U_{\mathrm{e}} = Nq
$$

$$
\boxed{U_{\mathrm{e}} = 7{,}5\ \mathrm{V}}
$$

D’après le DTS4, 7,5 V correspond à 75 % de la course du potentiomètre, soit à 75 % de 360°. **L’orientation du vent est de 270°, vers le sud dans le repère du sujet.**

Les deux courbes sont linéaires et démarrent à zéro. On retrouve directement l’angle par proportionnalité.

$$
\theta_{\mathrm{vent}} = 360^\circ \frac{U_{\mathrm{e}}}{10\ \mathrm{V}}
$$

Dans le repère du sujet, l’ordre dans le sens trigonométrique est est, nord, ouest, sud, puis de nouveau est.

### QC.5

> [!INDICATION]
> Calculez l’écart signé vent moins nacelle, puis situez-le par rapport aux deux seuils du DRS5.

#### Solution

$$
\alpha = 270^\circ - 264{,}7^\circ
$$

L’écart calculé vaut **+5,3°**. Il appartient à la bande de tolérance de ±6°. **La nacelle est considérée comme alignée et le système ne commande aucune rotation dans ce cas.**

La marge avant déclenchement est de 0,7°. Compte tenu de l’exactitude de ±2° de la girouette (DTS4), un vent à 272° peut être mesuré à 270°. Si la nacelle est bien à 264,7°, l’écart réel serait alors de 7,3°. L’alignement physique n’est donc pas garanti par cette seule mesure.

Dans la chaîne de mesure du vent, le pas angulaire associé au convertisseur est

$$
q_\theta = \frac{360^\circ}{1\,024}
$$

Il vaut environ 0,352°. Ce pas est inférieur aux 2° de précision demandés. La résolution du convertisseur ne suffit pas à garantir cette précision pour l’ensemble de la chaîne de mesure.

## Partie D — Comment afficher les paramètres de chaque éolienne en temps réel dans la salle de supervision ?

Un rafraîchissement par seconde fixe un budget de temps pour l’ensemble des transferts. On commence par calculer la taille d’un fichier, puis on utilise le dialogue mesuré pour estimer combien de fichiers le poste peut récupérer dans ce budget.

### QD.1

> [!INDICATION]
> Additionnez les tailles des champs pour un paramètre, puis utilisez le nombre maximal de paramètres d’une éolienne.

> [!INDICATION]
> Prenez la définition du kilo-octet indiquée dans la question.

#### Solution

Un enregistrement contient l’horodatage (8 octets), l’identifiant du site (1), l’identifiant de l’éolienne (1), l’identifiant du paramètre (2) et sa valeur (4), soit 16 octets.

$$
L = 300 \times 16\ \text{octets}
$$

Pour 300 paramètres, le fichier occupe 4 800 octets, soit **4,6875 ko** avec la convention du sujet.

L’horodatage et les identifiants font partie de chaque enregistrement. Les 4 800 octets sont donc à diviser par 1 024 pour obtenir la taille exprimée en ko.

### QD.2

> [!INDICATION]
> Délimitez dans la capture le dialogue complet, de la première requête au dernier acquittement. Soustrayez les deux temps.

> [!INDICATION]
> Calculez combien de durées identiques tiennent dans une seconde entière, sans compter un transfert inachevé.

#### Solution

La capture de la page 23 commence par la requête du PC n°2 à 0 s et se termine par son dernier acquittement à 0,003601 s. **Un transfert complet dure 3,601 ms.**

$$
n_{\max} = \left\lfloor \frac{1\ \mathrm{s}}{0{,}003601\ \mathrm{s}}\right\rfloor
$$

Le PC peut donc traiter **277 transferts complets par seconde**, à durée de dialogue identique et pour des transferts successifs. À raison d’un fichier par éolienne et par seconde, cela permet de superviser **277 éoliennes**.

La dernière trame de données est reçue à 3,429 ms. Le dernier acquittement porte la fin du dialogue à 3,601 ms. À 278 transferts, il faudrait 1,001078 s, d’où l’arrondi à l’entier inférieur.

### QD.3

> [!INDICATION]
> Effectuez le bilan pour l’ensemble des sites. Comparez la durée totale ou le nombre de fichiers à la capacité calculée.

#### Solution

Pour les cinq éoliennes de la ferme étudiée, le transfert prend $5 \times 3{,}601\ \mathrm{ms}$, soit **18,005 ms**.

Les 20 sites de 5 éoliennes représentent 100 fichiers par rafraîchissement. Le temps correspondant est

$$
T_{\mathrm{total}} = 100 \times 0{,}003601\ \mathrm{s}
$$

Soit **0,3601 s pour les 100 éoliennes**, en reprenant la durée mesurée par fichier sur le réseau local de supervision. **Le rafraîchissement de l’écran chaque seconde est faisable dans ces conditions.**

Le tableau chronomètre l’accès du PC n°2 au serveur de la salle de supervision. L’arrivée des données des sites à chaque seconde est une donnée de l’énoncé. Le calcul vérifie que le poste peut lire les 100 fichiers sur le LAN dans le temps alloué.

## Bilan

- **Implantation et production.** Utiliser l’échelle de la carte avant d’arbitrer entre les impacts des projets. Passer de la puissance à l’énergie avec la durée adaptée et expliciter les usages retenus dans un bilan annuel.
- **Financement et chaîne de puissance.** Placer le coût d’investissement à l’origine du cumul. Lire le retour sur investissement au croisement des droites. Multiplier les rendements pour suivre la puissance utile jusqu’à la sortie.
- **Mécanique.** Relier les contraintes au mode de sollicitation, puis comparer le coefficient de sécurité au seuil. Après un changement de forme du mât, recalculer les contraintes pour vérifier l’économie de matière proposée.
- **Acquisition de données.** Distinguer la résolution, l’étendue et le type de code. Conserver l’ordre des bits sur la trame et utiliser le rapport d’entraînement lorsqu’un capteur mesure sur un autre axe que celui du système étudié.
- **Commande et supervision.** Convertir le code de mesure en tension puis en angle avant la décision. Appliquer les deux seuils de déclenchement. Identifier le début et la fin d’un dialogue dans la capture pour relier un temps mesuré à une capacité de rafraîchissement.

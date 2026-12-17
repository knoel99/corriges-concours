# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - SIN - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cb85415fcc37bd037101af40239cb2b9c3d19d94#diff-65ff7ac8a3ff27f32403656cf04e341c2517bae949aa2b1c30c8c3cd48b5e6dc) |

## Présentation du sujet

L’île d’El Hierro possède un réseau électrique isolé. Les éoliennes produisent quand le vent le permet. La station de transfert d’énergie par pompage (STEP) stocke une partie de cette production en remontant de l’eau, puis turbine cette eau quand le réseau a besoin d’électricité.

La **partie commune** vaut 14 points et la durée indicative est de 2 h 30. Ses cinq études portent sur le volume d’eau disponible (Q1.1 à Q1.3), la puissance et l’énergie de la STEP (Q2.1 à Q2.5), le bilan éolien et carbone (Q3.1 à Q3.4), les batteries des véhicules (Q4.1 à Q4.4) et la supervision du parc (Q5.1 à Q5.4). Les calculs mobilisent surtout des conversions d’unités, des proportions, un bilan de forces et l’adressage IPv4.

La **partie spécifique SIN** vaut 6 points et la durée indicative est de 1 h. Elle enchaîne la mesure et le traitement du vent (Q A.1 à Q A.7), puis les protocoles et les liaisons série (Q B.1 à Q B.5). Le calcul des deux composantes du vent et le choix de la carte d’extension série demandent de croiser plusieurs documents.

Les deux parties sont indépendantes et se rendent sur des copies séparées. L’épreuve dure **3 h 30** et autorise la calculatrice en mode examen ou le modèle sans mémoire. Les lectures directes de données, la chaîne d’énergie et le classement OSI donnent des résultats rapides. Les valeurs imposées dans l’énoncé, comme les 230 MWh de Q2.4 et les 23 kWh de Q4.4, permettent de reprendre le fil d’une étude après une difficulté. Garder le temps de compléter les DR et DRS, notamment la rose des vents et le code Arduino.

## Partie commune (14 points)

**Station hydro-éolienne de l’île d’El Hierro**

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

Le diagramme d’exigences relie un objectif général à des critères vérifiables. Pour un réservoir assimilé à un prisme droit, on calcule le volume en multipliant l’aire de la base par la profondeur. La capacité prévue se lit sur le DT2, tandis que l’estimation après terrassement repose sur les dimensions du DT3.

### Q1.1

> [!INDICATION]
> Dans le DT1, lire la description sous chaque identifiant pour repérer la conséquence concrète de l’exigence.

> [!INDICATION]
> Relier une exigence à l’effet sur l’environnement, une autre à un besoin des habitants et une troisième à une dépense de l’île.

#### Solution

D’après le diagramme des exigences DT1, l’exploitation de la station répond aux trois piliers suivants.

| Pilier | Exigence et argument |
|---|---|
| Environnemental | **Id 1.1** — diminuer les émissions de CO₂ liées à la production d’électricité. |
| Sociétal | **Id 1.2** — assurer l’autonomie en eau douce en la rendant disponible en altitude pour l’irrigation des terres agricoles. |
| Économique | **Id 1.4** — réduire les coûts liés au transport du diesel jusqu’à l’île. |

> [!METHODE]
> Pour justifier un pilier, associer l’identifiant de l’exigence à un effet concret sur le territoire. Un mot comme « autonomie » peut désigner des objectifs différents selon la ressource concernée.

### Q1.2

> [!INDICATION]
> Chercher la capacité du bloc « Réservoir Haut » dans le DT2, puis le besoin chiffré rattaché à l’autonomie en eau douce dans le DT1.

#### Solution

Le DT2 donne une capacité prévue de **556 000 m³** pour le réservoir supérieur. L’exigence 1.2.1 du DT1 fixe le besoin annuel d’eau douce pour l’agriculture à **350 000 m³**. La capacité prévue dépasse ce besoin de **206 000 m³**.

### Q1.3

> [!INDICATION]
> Sur les deux captures du DT3, repérer quelle mesure donne la longueur du rectangle équivalent et laquelle donne sa largeur.

> [!INDICATION]
> Calculer l’aire du rectangle, appliquer la profondeur imposée, puis reprendre le critère agricole de Q1.2.

#### Solution

Le DT3 donne une longueur de 264,19 m et une largeur de 113,78 m. Avec une profondeur constante $e$ de 12 m, le modèle rectangulaire donne

$$
V_{\mathrm{Sup}} = L\,\ell\,e
$$

$$
V_{\mathrm{Sup}} = (264{,}19\times113{,}78\times12)\,\mathrm{m^3}
$$

$$
\boxed{V_{\mathrm{Sup}}\approx3{,}61\times10^5\,\mathrm{m^3}}
$$

Le volume estimé dépasse de près de 11 000 m³ les 350 000 m³ demandés. **L’exigence 1.2.1 est satisfaite avec le modèle proposé.**

L’estimation dépasse le besoin d’environ 3 %. La conclusion dépend donc de l’approximation demandée, en particulier de la profondeur supposée constante sur toute la surface.

## Partie 2 — La centrale hydroélectrique de la station répond-elle aux appels de puissance électrique de l’île ?

Une puissance mesure un débit d’énergie. Un watt délivré pendant une heure correspond à un wattheure, soit 3 600 joules. En turbinage, la hauteur de chute détermine la variation d’énergie potentielle par kilogramme d’eau et le rendement fixe la fraction finalement livrée sous forme d’électricité.

### Q2.1

> [!INDICATION]
> Suivre le trajet de l’eau en turbinage, puis celui de l’énergie jusqu’à l’île.

> [!INDICATION]
> Entre deux blocs du DR1, identifier ce qui transporte l’énergie à cet endroit, par exemple l’eau, un arbre en rotation ou le courant électrique.

#### Solution

DR1 complété dans l’ordre du turbinage.

| Fonction | Constituant | Énergie en sortie du constituant |
|---|---|---|
| Stocker / alimenter | **Réservoir supérieur** | **Potentielle** |
| Distribuer | **Conduite forcée** | **Hydraulique** |
| Convertir | Turbine | Mécanique |
| Convertir | **Alternateur** | **Électrique** |
| Transmettre | **Réseau électrique** | Électrique vers l’île |

### Q2.2

> [!INDICATION]
> Utiliser la différence entre les altitudes du DT2. Quel volume limite la quantité que l’on peut transférer d’un réservoir à l’autre ?

> [!INDICATION]
> Convertir le volume en masse avec la masse volumique. Calculer d’abord en joules, puis passer au MWh en tenant compte du préfixe méga.

#### Solution

Le DT2 donne 714 m pour le réservoir supérieur et 54 m pour le réservoir inférieur. La hauteur de chute est la différence des altitudes.

$$
h = z_{\mathrm{sup}}-z_{\mathrm{inf}}
$$

$$
\boxed{h = 660\,\mathrm{m}}
$$

Le plus petit réservoir est celui du bas, de volume $V_{\mathrm{inf}}$ égal à 150 000 m³. La masse d’eau turbinable vaut $\rho V_{\mathrm{inf}}$.

$$
W_{\mathrm{pmax}} = \rho V_{\mathrm{inf}} g h
$$

L’application numérique donne $9{,}7119\times10^{11}\,\mathrm{J}$. Un mégawattheure correspond à $3{,}6\times10^9\,\mathrm{J}$.

$$
\boxed{W_{\mathrm{pmax}}\approx269{,}8\,\mathrm{MWh}}
$$

Pour contrôler l’ordre de grandeur, 1 m³ d’eau représente une tonne. Les 150 000 m³ correspondent donc à $1{,}50\times10^8$ kg. La hauteur $h$ mesure le dénivelé entre les deux surfaces d’eau prises dans le modèle, même si la conduite qui les relie est plus longue.

> [!PIEGE]
> Le volume d’eau transférable est borné par la capacité du bassin d’arrivée et par l’eau disponible au départ. Pour passer des joules aux MWh, diviser par 3 600 pour obtenir des Wh, puis par un million pour obtenir des MWh.

### Q2.3

> [!INDICATION]
> Placer l’énergie électrique à la sortie du turbinage et l’énergie potentielle à son entrée. Écrire le rapport qui définit le rendement.

#### Solution

Le rendement du turbinage est le rapport de l’énergie électrique produite à l’énergie potentielle utilisée.

$$
W_{\mathrm{emax}}=\eta W_{\mathrm{pmax}}
$$

$$
W_{\mathrm{emax}}\approx(0{,}85\times269{,}775)\,\mathrm{MWh}
$$

$$
\boxed{W_{\mathrm{emax}}\approx229{,}3\,\mathrm{MWh}}
$$

> [!METHODE]
> Écrire le rapport utile sur absorbé avant de décider s’il faut multiplier ou diviser par le rendement. La sortie d’une conversion de rendement inférieur à 1 a une énergie plus faible que l’entrée.

### Q2.4

> [!INDICATION]
> Convertir l’énergie annuelle dans l’unité utilisée pour la réserve, puis ramener la consommation à une journée.

> [!INDICATION]
> Diviser l’énergie stockée par la consommation d’une journée moyenne pour donner un sens à la comparaison.

#### Solution

Sur une année de 365 jours, on divise l’énergie annuelle consommée par le nombre de jours $N_{\mathrm{j}}$.

$$
W_{\mathrm{jour}}=\frac{W_{\mathrm{an}}}{N_{\mathrm{j}}}
$$

$$
W_{\mathrm{jour}}=\frac{42\,000\,\mathrm{MWh}}{365}
$$

$$
\boxed{W_{\mathrm{jour}}\approx115\,\mathrm{MWh}}
$$

Les 230 MWh retenus pour la suite représentent **environ deux jours de consommation moyenne**.

### Q2.5

> [!INDICATION]
> Repérer dans le DT2 le nombre d’unités qui turbinent et la puissance de chacune. Comparer à l’appel de pointe.

#### Solution

Le DT2 indique quatre turbines Pelton d’une puissance unitaire de 2,83 MW.

$$
P_{\mathrm{max}}=nP_{\mathrm{unitaire}}
$$

$$
\boxed{P_{\mathrm{max}}=11{,}32\,\mathrm{MW}}
$$

Cette puissance dépasse les 7,5 MW demandés en pointe. **La STEP peut satisfaire les appels de puissance en turbinage tant que la réserve d’eau le permet.**

> [!PIEGE]
> Comparer la demande de pointe à une puissance en MW. Une réserve en MWh permet de calculer une durée pour une puissance donnée.

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

Pour calculer une part de production, rapporter l’énergie du mode étudié au total de la même période. Sur un an, les totaux d’énergie donnent une part annuelle pondérée par les productions mensuelles. Pour le carbone, chaque énergie est multipliée par l’intensité de sa filière avant d’additionner les masses obtenues.

### Q3.1

> [!INDICATION]
> Isoler les deux séries de douze points dans le DT4. Compter les positions des mois en prenant les repères trimestriels comme points de départ.

#### Solution

On relève les points d’ordonnée maximale et minimale du DT4 pour chaque année.

| Année | Production maximale | Production minimale |
|---|---|---|
| 2023 | **Août** | **Octobre** |
| 2024 | **Août** | **Novembre** |

### Q3.2

> [!INDICATION]
> Pour chaque période, relever dans le DT5 la production totale et la production éolienne, puis les reporter sur la ligne correspondante du DR2.

> [!INDICATION]
> Former le quotient production renouvelable sur production totale, puis lire la condition de durée attachée au seuil dans le DT1.

#### Solution

Dans le bilan du DT5, la production renouvelable est comptée dans la colonne éolienne. La part en pourcentage est

$$
p_{\mathrm{ENR}}=100\,\frac{W_{\text{éolien}}}{W_{\mathrm{total}}}
$$

| Période du DR2 | Production totale (MWh) | Production éolienne (MWh) | Part renouvelable (%) |
|---|---:|---:|---:|
| Juillet 2024 | 6 119 | 4 911 | **80,26** |
| Décembre 2024 | 4 560 | 1 921 | **42,13** |
| Année 2024 | 63 677 | 31 845 | **50,01** |

Le seuil de 80 % est atteint en juillet. Le résultat de décembre suffit à établir que **l’exigence 1.3.1 n’est pas satisfaite sur l’année**.

> [!METHODE]
> Une exigence valable tout au long de l’année peut être invalidée par une seule période sous le seuil. Pour calculer une moyenne annuelle pondérée, travailler avec les totaux annuels.

### Q3.3

> [!INDICATION]
> Relever les deux filières dans le DT5 et retrouver leurs facteurs d’émission dans le DT6.

> [!INDICATION]
> Commencer par exprimer chaque énergie en kWh pour qu’elle corresponde au dénominateur du facteur d’émission. Additionner les masses après les deux produits.

#### Solution

Le DT6 donne **956 g éq. CO₂ par kWh pour le diesel** et **13 g éq. CO₂ par kWh pour l’éolien**. En notant $I_{\mathrm{D}}$ et $I_{\mathrm{E}}$ les intensités en g éq. CO₂ par kWh, on utilise les productions du DT5, exprimées en kWh, pour calculer une masse en grammes.

$$
M_{2024}=W_{\mathrm{D}} I_{\mathrm{D}} + W_{\mathrm{E}} I_{\mathrm{E}}
$$

$$
M_{2024}=(31\,832\,000\times956 + 31\,845\,000\times13)\,\mathrm{g}
$$

$$
\boxed{M_{2024}\approx30\,845\,\mathrm{t}}
$$

Les contributions sont d’environ 30 431 t pour le diesel et 414 t pour l’éolien. Le DT5 donne des productions annuelles assez proches pour ces deux filières. Le fort écart entre les deux masses provient de celui entre leurs intensités carbone.

> [!PIEGE]
> Avec des intensités en grammes par kWh, une énergie saisie en MWh doit d’abord être multipliée par 1 000. La conversion finale des grammes en tonnes divise la masse par un million.

### Q3.4

> [!INDICATION]
> Dans le scénario de référence, quelle énergie la centrale diesel doit-elle produire pour remplacer à la fois le diesel réel et l’éolien ?

> [!INDICATION]
> Retirer les émissions réelles de cette valeur de référence, puis repérer le niveau de réduction demandé dans le DT1.

#### Solution

Le scénario tout diesel fournit la même production totale de 63 677 MWh. Sa masse émise est

$$
M_{\mathrm{diesel}}=W_{\mathrm{total}} I_{\mathrm{D}}
$$

$$
M_{\mathrm{diesel}}=(63\,677\,000\times956)\,\mathrm{g}
$$

$$
M_{\mathrm{diesel}}\approx60\,875\,\mathrm{t}
$$

Le gain en équivalent CO₂ s’obtient par différence.

$$
\Delta M=M_{\mathrm{diesel}}-M_{2024}
$$

$$
\boxed{\Delta M\approx30\,030\,\mathrm{t}}
$$

Ce gain dépasse les 17 500 t exigées dans le DT1. **L’exigence 1.1.1 est satisfaite.**

On peut vérifier le calcul en considérant uniquement les 31 845 MWh qui changent de mode de production dans le scénario. Par kWh éolien produit à la place d’un kWh diesel, l’économie vaut $956-13$, soit 943 g éq. CO₂. Le produit de cette économie par la production éolienne donne le même gain.

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

La technologie V2G (Vehicle-to-Grid) permet aux véhicules branchés de restituer au réseau une partie de l’énergie stockée dans leurs batteries. La montée augmente l’effort à fournir et la récupération d’énergie au retour limite le prélèvement sur la batterie. L’énergie à restituer dépend ensuite de la réserve minimale que la batterie doit conserver.

### Q4.1

> [!INDICATION]
> La pente en pourcentage est 100 fois la tangente de l’angle. Utiliser la fonction réciproque de la tangente avant de projeter le poids.

> [!INDICATION]
> Faire le bilan des efforts dans le sens du déplacement. À vitesse constante, leur somme algébrique vaut zéro.

#### Solution

L’angle de la pente de 5 % est

$$
\alpha = \arctan\!\left(\frac{5}{100}\right)
$$

$$
\alpha\approx2{,}86^\circ
$$

La valeur de la composante du poids qui s’oppose à la montée vaut

$$
P_x=mg\sin\alpha
$$

$$
\boxed{P_x\approx735\,\mathrm{N}}
$$

À vitesse constante, la force motrice compense cette composante, le roulement (178 N) et la traînée (55,5 N), d’après le DT7.

$$
F_{\mathrm{motrice}}=F_{\text{traînée}}+F_{\mathrm{roulement}}+P_x
$$

$$
\boxed{F_{\mathrm{motrice}}\approx968\,\mathrm{N}}
$$

> [!PIEGE]
> La pente en pourcentage est liée à la tangente. La projection longitudinale du poids, elle, fait intervenir le sinus de l’angle.

### Q4.2

> [!INDICATION]
> Pour obtenir des watts à partir des newtons, convertir la vitesse en mètres par seconde.

> [!INDICATION]
> Identifier la puissance utile dans le rapport de rendement et isoler la puissance fournie en amont.

#### Solution

On retient désormais la force de 1 000 N fixée par l’énoncé. La vitesse de 40 km/h correspond à environ 11,11 m/s.

$$
P=Fv
$$

$$
\boxed{P\approx11{,}1\,\mathrm{kW}}
$$

Avec un rendement global $\eta$ de 0,80, la puissance à fournir électriquement vaut

$$
P_{\mathrm{e}}=\frac{P}{\eta}
$$

$$
\boxed{P_{\mathrm{e}}\approx13{,}9\,\mathrm{kW}}
$$

### Q4.3

> [!INDICATION]
> Associer puissance en kW et durée en heures pour calculer l’énergie de l’aller. Appliquer ensuite le pourcentage de réduction au retour.

> [!INDICATION]
> Raisonner à partir de la quantité totale que l’on est autorisé à prélever lors d’une décharge. Les trajets puis le réseau utilisent ce même budget.

#### Solution

Au trajet aller, $P_{\mathrm{e,aller}}$ vaut 14 kW et $t_{\mathrm{aller}}$ vaut $25/60$ d’heure.

$$
W_{\mathrm{aller}}=P_{\mathrm{e,aller}}\,t_{\mathrm{aller}}
$$

$$
\boxed{W_{\mathrm{aller}}\approx5{,}83\,\mathrm{kWh}}
$$

Le retour consomme 65 % de l’énergie de l’aller.

$$
W_{\mathrm{retour}}=(1-0{,}35)\,W_{\mathrm{aller}}
$$

$$
\boxed{W_{\mathrm{retour}}\approx3{,}79\,\mathrm{kWh}}
$$

La profondeur de décharge maximale autorise à prélever 80 % de la capacité nominale de 41 kWh. Les deux trajets sont déjà compris dans ce prélèvement.

$$
W_{\mathrm{rest}}=0{,}80\,W_{\mathrm{batterie}}-W_{\mathrm{aller}}-W_{\mathrm{retour}}
$$

$$
\boxed{W_{\mathrm{rest}}\approx23{,}2\,\mathrm{kWh}}
$$

Le plafond de prélèvement représente 32,8 kWh et laisse 8,2 kWh en réserve dans la batterie. Les deux trajets consomment ensemble 9,625 kWh en gardant les chiffres intermédiaires. Le réseau peut utiliser la différence entre le plafond de prélèvement et cette consommation.

> [!METHODE]
> Un taux de décharge maximal de 80 % fixe un plancher de charge de 20 %. Un bilan d’énergie suivi depuis la pleine charge permet de tenir compte de tous les usages de la batterie.

### Q4.4

> [!INDICATION]
> Traduire deux jours en heures et utiliser la puissance moyenne propre à cette question pour calculer l’énergie à fournir.

> [!INDICATION]
> À partir de l’énergie disponible par voiture, choisir le plus petit nombre de voitures qui permet de couvrir le besoin. Comparer cet effectif à la population.

#### Solution

Deux jours correspondent à 48 h et la puissance moyenne est de 5 200 kW.

$$
W_{\mathrm{supp}}=P_{\mathrm{moy}}\,\Delta t
$$

$$
\boxed{W_{\mathrm{supp}}=249\,600\,\mathrm{kWh}}
$$

On retient 23 kWh restituables par voiture. Il faut arrondir le quotient à l’entier supérieur pour disposer d’assez d’énergie.

$$
N_{\min}=\left\lceil\frac{W_{\mathrm{supp}}}{W_{\mathrm{voiture}}}\right\rceil
$$

$$
\boxed{N_{\min}=10\,853}
$$

Il faudrait **au moins 10 853 voitures disponibles et raccordées**, soit près d’une voiture par habitant pour 11 000 habitants. La technologie peut apporter du stockage, mais atteindre les deux jours supplémentaires avec ce seul moyen paraît peu réaliste à cette échelle.

Le quotient avant arrondi vaut environ 10 852,17. L’effectif retenu est le premier qui atteint 249 600 kWh. Le calcul porte sur un besoin d’énergie collectif et suppose que chaque véhicule compté est en mesure de rendre ses 23 kWh dans la période considérée.

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

Une adresse IPv4 est composée de quatre octets. Le masque ou son préfixe fixe les bits de réseau, ce qui permet de calculer la plage d’adresses et sa capacité. Pour la température, le calcul suit une autre chaîne, de l’octet reçu à sa valeur décimale puis à la grandeur physique donnée par la courbe d’étalonnage.

### Q5.1

> [!INDICATION]
> Sur le DT8, suivre depuis l’éolienne 5 le contour correspondant au réseau exploitant. Identifier la ligne qui porte l’adresse IPv4 de cette interface.

#### Solution

Le DT8 indique l’adresse **`172.16.32.25/20`** pour l’interface de l’éolienne 5 reliée au réseau exploitant.

L’éolienne porte deux interfaces dans le schéma. Le lien vers 172.16.32.0/20 est tracé en tirets et correspond au côté exploitant du parc.

### Q5.2

> [!INDICATION]
> Traduire le préfixe en quatre octets de masque. Les 1 codent la partie réseau et les 0 la partie hôte.

> [!INDICATION]
> Partir de l’adresse du réseau exploitant. Mettre les bits d’hôte à 1 pour obtenir l’adresse de diffusion, puis repérer les deux bornes attribuables à des machines.

#### Solution

Le préfixe /20 du DT8 fixe 20 bits du masque à 1. En binaire, il s’écrit `11111111.11111111.11110000.00000000`, soit **`255.255.240.0`**. Il laisse 12 bits d’hôte. Avec 11 bits, on obtiendrait 2 046 adresses utilisables, en deçà des 2 500 machines du DT1. Les 12 bits permettent ce dimensionnement.

Le sous-réseau commence à `172.16.32.0`. Les quatre bits d’hôte du troisième octet font varier celui-ci de 32 à 47.

| Adresse demandée | IPv4 |
|---|---|
| Première machine | **`172.16.32.1`** |
| Dernière machine | **`172.16.47.254`** |
| Diffusion (Broadcast) | **`172.16.47.255`** |

Le troisième octet du masque a quatre bits à 1. Ils pèsent respectivement 128, 64, 32 et 16, soit 240 au total. Pour l’adresse de diffusion, les quatre bits restants de cet octet et les huit du dernier octet sont tous à 1. Le troisième octet augmente donc de 15 (il passe de 32 à 47) et le quatrième vaut 255.

> [!METHODE]
> Dans un masque IPv4, les bits d’hôte sont contigus à droite. Pour obtenir les adresses extrêmes du bloc, les mettre successivement tous à zéro et tous à un.

### Q5.3

> [!INDICATION]
> Compter les valeurs possibles avec les bits d’hôte du masque. Retirer les adresses qui ont un rôle particulier dans le sous-réseau.

#### Solution

Pour $b$ bits d’hôte, on exclut l’adresse de réseau et celle de diffusion des $2^b$ combinaisons.

$$
N_{\max}=2^b-2
$$

$$
\boxed{N_{\max}=4\,094}
$$

Le sous-réseau peut accueillir jusqu’à **4 094 machines**, ce qui couvre les 2 500 machines prévues par l’exigence 1.5.1.

### Q5.4

> [!INDICATION]
> Décomposer l’octet en puissances de deux à partir des positions des bits à 1.

> [!INDICATION]
> Lire la température correspondant à la valeur décimale sur le DT9. L’allure de la courbe permet aussi une interpolation par proportionnalité.

#### Solution

Chaque bit actif apporte le poids de sa position dans l’octet.

$$
(01100111)_2=2^6+2^5+2^2+2^1+2^0
$$

$$
\boxed{(01100111)_2=(103)_{10}}
$$

La droite DT9 passe par l’origine et associe la valeur 200 à 100 °C. Si $n$ désigne la valeur de l’octet, la température est donc

$$
T(n)=\frac{100}{200}\,n\,{}^\circ\mathrm{C}
$$

$$
\boxed{T(103)=51{,}5\,{}^\circ\mathrm{C}}
$$

La température est inférieure au seuil de 80 °C. **Aucune alerte d’échauffement n’est déclenchée à cet instant.**

La graduation du DT9 donne 1 °C pour deux unités de codage. Le seuil de 80 °C correspond à 160 en décimal et l’alerte intervient au-delà de cette valeur.

## Partie spécifique (6 points)

**Systèmes d’information et numérique — Système d’information du parc éolien**

## Partie A — Comment acquérir et traiter la vitesse et la direction du vent ?

Sur chaque axe, les ultrasons sont émis dans deux sens. Le vent raccourcit le temps de propagation lorsqu’il accompagne l’onde et le rallonge quand il s’y oppose. Deux composantes orthogonales suffisent pour retrouver la norme et la direction du vent, que le module peut ensuite encoder ou afficher.

### QA.1

> [!INDICATION]
> Dans la fiche DTS1, repérer ce que l’appareil mesure, ce qu’il calcule lui-même et ce qu’il transmet.

#### Solution

L’anémomètre ultrasonique du DTS1 mesure **la vitesse et la direction deux fois par seconde**. Il calcule localement les grandeurs utiles, dont les moyennes sur 2 et 10 minutes et les maxima, puis transmet ses données via **CIBus**. Il assure ainsi acquisition, traitement et communication pour la supervision. Son réchauffage permet aussi l’utilisation en conditions de givrage.

### QA.2

> [!INDICATION]
> Utiliser les deux temps d’un même axe dans la formule du DTS1 après les avoir convertis dans l’unité compatible avec le mètre par seconde.

> [!INDICATION]
> Sur la figure de la page 19, suivre la flèche de chaque parcours pris comme aller. Elle fixe le sens positif associé au résultat obtenu avec la formule.

#### Solution

Pour chaque axe, on convertit les durées de microsecondes en secondes et on applique la formule du DTS1 avec la distance $L$ de 0,20 m.

$$
V=\frac{L}{2}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)
$$

| Axe du DRS1 | $T_1$ (µs) | $T_2$ (µs) | Composante (m/s) |
|---|---:|---:|---:|
| N–S | 576,53 | 600,42 | **6,90** |
| E–W | 568,26 | 609,66 | **11,95** |

Les résultats positifs correspondent aux sens des parcours $T_1$, du nord vers le sud et de l’est vers l’ouest.

La relation se retrouve en notant $v$ la composante du vent dans le sens de $T_1$ et $c$ la vitesse du son dans l’air. Les deux trajets de longueur $L$ donnent

$$
\frac{L}{T_1}=c+v
$$

$$
\frac{L}{T_2}=c-v
$$

La différence élimine $c$. La moitié de cette différence donne $v$. On peut aussi contrôler le signe physiquement. Les trajets vers le sud et l’ouest sont les plus courts en durée, donc le vent accompagne ces deux trajets.

### QA.3

> [!INDICATION]
> Reporter les longueurs entières supérieures sur la rose du DRS1. Choisir le sens des vecteurs d’après les parcours pris comme références.

> [!INDICATION]
> Faire la somme graphique de deux vecteurs d’origine commune par le parallélogramme.

#### Solution

Sur le DRS1, depuis le centre $O$, tracer $\vec V_{\mathrm{NS}}$ sur **7 graduations vers le sud** et $\vec V_{\mathrm{EW}}$ sur **12 graduations vers l’ouest**. La résultante $\vec V_{\mathrm r}$ est la diagonale issue de $O$ du rectangle construit sur ces deux vecteurs. Avec l’est en abscisse positive et le nord en ordonnée positive, la diagonale aboutit au point **$(-12\,;\,-7)$**.

```text
                             N
                             │             ·
                             │  θ      ·
                             │      ·
     12 m/s                  │  ·
W    ◄───────────────────────O────────────── E
     ┆                    ╱  │
     ┆                ╱      │
     ┆             ╱         │
     ┆         ╱             │
     ┆      ╱                │
     ┆  ╱                    │
   R ↙┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄▼ 7 m/s
                             S
```

### QA.4

> [!INDICATION]
> Utiliser pour les calculs les deux composantes avant l’arrondi de tracé. Elles forment les deux côtés de l’angle droit.

> [!INDICATION]
> Pour la direction météorologique, repérer le côté d’où vient le vent. Dans le triangle, exprimer la tangente de l’angle avec le nord par le rapport du côté opposé au côté adjacent.

#### Solution

Les axes sont perpendiculaires. On utilise les valeurs calculées à la Q A.2 avant l’arrondi graphique.

$$
V_{\mathrm r}=\sqrt{V_{\mathrm{NS}}^2+V_{\mathrm{EW}}^2}
$$

$$
\boxed{V_{\mathrm r}\approx13{,}80\,\mathrm{m/s}}
$$

Pour exprimer la vitesse en km/h, on multiplie sa valeur en m/s par 3,6.

$$
\boxed{V_{\mathrm r}\approx49{,}7\,\mathrm{km/h}}
$$

La direction du vent désigne sa provenance. Ici, on prolonge la résultante en sens inverse dans le quadrant nord-est et on mesure l’angle depuis le nord vers l’est.

$$
\theta=\arctan\!\left(\frac{V_{\mathrm{EW}}}{V_{\mathrm{NS}}}\right)
$$

$$
\boxed{\theta\approx60{,}0^\circ}
$$

Sur le DRS1, inscrire **60° depuis le nord, côté est**, pour le vent venant du nord-est. La flèche de la vitesse pointe vers le sud-ouest, d’azimut 240°.

La diagonale construite sur 7 et 12 graduations mesure environ 14 m/s. Le calcul de la norme est plus précis puisqu’il utilise les composantes avant l’arrondi.

### QA.5

> [!INDICATION]
> Dans le DTS3, repérer la fenêtre de calcul correspondant aux deux minutes, puis repérer la case du même rang dans la trame.

> [!INDICATION]
> Découper le champ en deux chiffres et trois chiffres. Lire dans le DTS3 l’échelle propre à chacun des deux groupes.

#### Solution

Le DTS3 définit `DDVV3` comme le champ du vent moyen sur les deux dernières minutes. Dans la trame de la page 19, c’est le troisième champ de vent après `VSS`, donc **`31128`**. Le préfixe `31` compte des dizaines de degrés et le suffixe `128` des dixièmes de m/s.

**Direction moyenne de 310° et vitesse moyenne de 12,8 m/s.**

Les deux groupes qui le précèdent sont 30113, la moyenne sur dix minutes, et 22165, le maximum sur cette même fenêtre.

> [!METHODE]
> Pour décoder une trame, repérer les champs selon leur fonction et leur position. Lire ensuite les unités et facteurs d’échelle propres à chaque champ.

### QA.6

> [!INDICATION]
> Repérer quelles grandeurs conserver et choisir un type capable d’en représenter les valeurs décimales.

> [!INDICATION]
> Traduire les deux dernières cases avec les opérations de DTS4. Penser à l’unité attendue pour l’angle après l’arctangente.

#### Solution

Pseudo-code du DRS2 complété pour le cas étudié. Les fonctions de lecture fournies mesurent les durées en microsecondes. La conversion du résultat de `arctan` en degrés utilise la constante `pi`.

```text
FONCTION Calcul
    distance ← 0.2
    V : réel
    D : réel

    T_NS_aller ← lireTempsNordSud()
    T_NS_retour ← lireTempsSudNord()
    T_EW_aller ← lireTempsEstOuest()
    T_EW_retour ← lireTempsOuestEst()

    T1 ← T_NS_aller / 1000000
    T2 ← T_NS_retour / 1000000
    T3 ← T_EW_aller / 1000000
    T4 ← T_EW_retour / 1000000

    V_NS ← ((distance / T1) - (distance / T2)) / 2
    V_EW ← ((distance / T3) - (distance / T4)) / 2

    V ← racine(V_NS^2 + V_EW^2)
    D ← arctan(V_EW / V_NS) * 180 / pi
FIN FONCTION
```

Le rapport utilisé dans le DRS2 suppose une composante nord-sud non nulle et un quadrant connu. Pour exploiter des mesures dans tous les quadrants, une fonction à deux arguments comme `atan2(V_EW, V_NS)` garde le signe de chaque composante. Son résultat se convertit ensuite en degrés puis se ramène entre 0° et 360° pour la direction de provenance. En l’absence de vent, la direction est indéterminée.

### QA.7

> [!INDICATION]
> Lire dans les commentaires du DRS3 les deux numéros de broches et le débit des liaisons. Placer les paramètres dans l’ordre indiqué pour la réception et l’émission.

> [!INDICATION]
> Après avoir isolé la vitesse et la direction, placer les instructions d’affichage entre le libellé et l’unité. Convertir la durée d’attente dans l’unité de la fonction Arduino.

#### Solution

Le DRS3 reçoit la vitesse et la direction sous forme de champs textuels `SPD:` et `DIR:`. Les deux liaisons sont réglées à 9 600 bauds. Le programme complété extrait les deux champs et les affiche sur le moniteur série.

```cpp
#include <SoftwareSerial.h>

SoftwareSerial capteurSerial(10, 11);

void setup() {
    Serial.begin(9600);
    capteurSerial.begin(9600);
    Serial.println("Demarrage du capteur de vent...");
}

void loop() {
    if (capteurSerial.available()) {
        String trame = capteurSerial.readStringUntil('\n');
        int indexSPD = trame.indexOf("SPD:");
        int indexDIR = trame.indexOf("DIR:");

        String vitesse = trame.substring(indexSPD + 4, indexDIR - 1);
        String direction = trame.substring(indexDIR + 4);

        Serial.print("Vitesse : ");
        Serial.print(vitesse);
        Serial.println(" m/s");
        Serial.print("Direction : ");
        Serial.print(direction);
        Serial.println("°");
    }

    delay(1000);
}
```

Les broches 10 et 11 remplissent respectivement les rôles RX et TX de la liaison logicielle. L’indice de fin de `substring` est exclu. Le gabarit suppose un seul séparateur juste avant `DIR:`. Les champs sont déjà préparés dans le format du DRS3, qui diffère de la trame CIBus décodée en Q A.5.

> [!METHODE]
> Employer print pour garder le nombre sur la même ligne que son unité, puis println pour terminer la ligne. La fonction delay attend une durée en millisecondes.

## Partie B — Comment assurer la communication des données dans une éolienne ?

On distingue le rôle du protocole dans le modèle OSI, les caractéristiques électriques de la liaison et la manière dont les équipements obtiennent le droit d’émettre. Les tableaux du dossier donnent les critères de choix, notamment le nombre de récepteurs par ligne et le nombre de ports par carte.

### QB.1

> [!INDICATION]
> Retrouver Modbus dans la colonne « Protocoles » du DTS2 et relever l’intitulé de la couche au même niveau.

#### Solution

D’après le classement du DTS2, **Modbus relève de la couche 7 du modèle OSI, Application**. Il définit les échanges de requêtes et de réponses. RTU désigne le mode de transmission des trames sur la liaison série.

### QB.2

> [!INDICATION]
> Compter les équipements sur chacune des deux liaisons du DRS4.

> [!INDICATION]
> Pour le choix demandé, comparer ce nombre à la capacité de chaque type de liaison du DTS5.

#### Solution

Le DRS4 distingue deux lignes. On compare leurs nombres d’équipements à la capacité en récepteurs par ligne du DTS5.

| Liaison vers le PC104 Top Control Panel | Choix selon le DTS5 |
|---|---|
| Nacelle (12 accéléromètres et 1 microphone) | **RS-485**. Il y a 13 équipements. La RS-422 admet 10 récepteurs et la RS-485 en admet 32. |
| Tour (5 accéléromètres) | **RS-422** suffit pour cinq récepteurs selon le tableau, qui en autorise dix. La **RS-485** a aussi une capacité suffisante. |

En pratique, pour des échanges Modbus RTU où plusieurs esclaves répondent sur une même paire, **RS-485 convient aux deux bus**.

Le RS-232 accepte un récepteur selon le DTS5. Il convient donc à une liaison point à point. Le nombre de pilotes actifs et le sens des échanges comptent aussi lors du choix d’un bus dont les capteurs transmettent des réponses.

### QB.3

> [!INDICATION]
> Repérer le type de connecteur du calculateur et le nombre de ports nécessaires. Rassembler les types de liaison de Q B.2 et le repère de la liaison du nez.

> [!INDICATION]
> Lire les références exactes et le nombre de ports dans la rubrique de commande du DTS6. Deux variantes proches peuvent prendre des interfaces différentes.

#### Solution

Si l’on suit le repère « RS485 » de la liaison vers le nez (p. 20), on retient **le module PCM-3680**. Son interface PC/104 convient au calculateur et la rubrique « Ordering Information » du DTS6 lui attribue **quatre ports RS-422/485** pour les trois liaisons. La PCM-3680I est la variante PCI-104 à deux ports CAN isolés.

Ce choix reste conditionnel. La ligne « Ports » de la même colonne du DTS6 indique seulement deux ports. De plus, le schéma désigne aussi la liaison vers le nez comme un bus CAN. Un port RS-485 seul ne permet pas de communiquer en CAN natif. Le DTS6 ne confirme donc pas qu’une seule carte puisse gérer les deux liaisons Modbus et une liaison CAN native.

> [!METHODE]
> Pour choisir une carte d’extension, vérifier sur la référence exacte le format d’enfichage, le standard de chaque port et le nombre total de ports utilisables.

### QB.4

> [!INDICATION]
> Rechercher CAN-Bus dans le DTS2 et regarder quelle couche traite l’accès au bus et le transport local des trames.

#### Solution

Le DTS2 place le **CAN-Bus dans la couche 2 du modèle OSI, Liaison de données**. Cette couche gère notamment les trames et l’accès au bus.

### QB.5

> [!INDICATION]
> Pour chaque liaison du DRS5, déterminer qui peut initier un échange d’après le mode de communication indiqué.

#### Solution

On renseigne les trois lignes du DRS5.

| Liaison | Type de communication | Justification |
|---|---|---|
| PC104 Top Control Panel et capteurs de la nacelle (Modbus RTU) | **Hiérarchique** | Le calculateur maître interroge les esclaves. |
| PC104 Top Control Panel et accéléromètres de la tour (Modbus RTU) | **Hiérarchique** | Le calculateur maître initie les échanges avec les cinq capteurs. |
| PC104 Top Control Panel et PC104 Hub (CAN-Bus) | **Distribuée** | Les deux calculateurs peuvent prendre l’initiative d’émettre sur le bus multi-maître. |

## Bilan

- **Énergie et puissance.** Les Q2.2 à Q2.5 font passer d’une énergie potentielle à l’électricité restituable, puis traitent séparément le besoin en puissance. Réutiliser ces calculs pour comparer des durées à puissance moyenne et des appels de pointe.
- **Bilan environnemental.** Les Q3.2 à Q3.4 associent des statistiques de production et des facteurs d’émission. Pour mesurer un gain, conserver la même énergie totale dans les deux scénarios et comparer les masses à l’objectif du cahier des charges.
- **Dimensionnement V2G.** Les Q4.1 à Q4.4 relient l’effort en pente, la dépense d’un trajet et l’énergie mobilisable par voiture. Pour dimensionner une flotte, garder les chiffres intermédiaires jusqu’à l’arrondi à l’entier supérieur.
- **Traitement de l’information.** Les Q5.2 à Q5.4 et Q A.2 à Q A.7 mobilisent l’adressage binaire, la conversion d’une mesure, les composantes d’un vecteur et l’extraction de champs d’une trame. Pour les liaisons de la partie B, vérifier à la fois le protocole, le support et l’organisation des échanges.

Les prérequis à revoir sont les conversions entre joules, Wh et MWh, la trigonométrie du triangle rectangle, la lecture des bits d’un masque et l’interprétation d’un document technique de liaison série.

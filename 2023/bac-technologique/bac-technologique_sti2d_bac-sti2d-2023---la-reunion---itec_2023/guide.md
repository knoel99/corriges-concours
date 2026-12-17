# Bac technologique STI2D — bac STI2D 2023 - La Réunion - ITEC 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bc0c608671325717afb1d96bad83acc053061125#diff-73ad76e8415dc2c476f44d3f9d848e86b1ceb3217814e4eb483f130fac71397f) |

## Présentation du sujet

L’épreuve de 4 heures porte sur le Trambus du Pays Basque, un bus électrique à batteries rechargé au dépôt et aux terminus. La partie commune (12 points, 2 h 30 indicatives) étudie son intérêt sociétal, écologique et économique, son alimentation électrique et la stabilité de la borne de recharge. La partie ITEC (8 points, 1 h 30 indicative) étudie le pantographe de recharge, ses mouvements, ses ressorts, son vérin et la résistance de son bras. Les deux parties sont indépendantes et se traitent sur des copies séparées.

Les questions communes alternent lecture de documents et calculs courts. Le point le plus délicat est le décompte des recharges par rapport aux trajets. En ITEC, la construction du contacteur s’enchaîne de A.3 à A.7, et le choix du vérin exige de croiser deux documents. Les questions sur les ressorts et les contraintes offrent des calculs indépendants. Respecter les durées indicatives permet de réserver du temps aux tracés sur les documents réponses, à rendre avec les copies.

## Partie commune — Le Trambus du Pays Basque

## Partie 1 — Le Trambus est-il pertinent d’un point de vue sociétal ?

**Rappel de cours** — Le report modal est le passage d’un mode de transport à un autre. Un parc relais placé sur un axe d’entrée peut capter des déplacements avant le centre urbain. Une variation en pourcentage rapporte l’écart à l’effectif de départ.

### Q1.1

> [!INDICATION]
> Dans le DT1, repérer la projection du nombre de voitures et ses conséquences pour la circulation.

> [!INDICATION]
> Chercher ensuite les objectifs de l’offre collective dans les trois puces. Appuyer chaque objectif sur un exemple de nuisance ou de besoin.

#### Solution

L’étude de mobilité du DT1 prévoit **30 % de voitures supplémentaires en dix ans** sans action publique, avec un risque d’engorgement de la voirie. Les pics d’affluence estivaux et la forte part de la voiture chez les touristes accentuent la pression sur le réseau.

Le programme vise à **favoriser le report de la voiture vers les transports collectifs**, préserver la qualité de vie en réduisant bruit, pollution et embouteillages, proposer un service fiable aux heures de pointe et en été, et maîtriser le budget des déplacements. La complémentarité avec le bus, la marche et le vélo élargit les possibilités de trajet.

> [!METHODE]
> Une projection statistique justifie le besoin d’agir. Les objectifs du Trambus décrivent la réponse envisagée. Présenter l’augmentation de 30 % comme une projection conditionnelle à la date de l’étude.

### Q1.2

> [!INDICATION]
> Lire les deux effectifs sur le diagramme en barres. Pour exprimer la hausse en pourcentage, prendre la population hors saison comme référence.

> [!INDICATION]
> Dans le diagramme circulaire, associer le secteur le plus large au pictogramme correspondant.

#### Solution

Le DT1 indique 365 274 personnes présentes du 1er au 15 août et 160 000 hors saison. La hausse est la différence entre les deux effectifs.

$$\Delta N = 365\,274 - 160\,000$$

Cela représente **205 274 personnes supplémentaires**, soit environ **128 %** de la population hors saison. La **voiture** est le mode de transport privilégié par les touristes pour venir dans l’agglomération, avec **81 %** des arrivées.

> [!PIEGE]
> Les deux effectifs d’habitants et de visiteurs servent au calcul de la hausse. Le diagramme circulaire donne une part parmi les touristes qui viennent dans l’agglomération. Les populations de référence diffèrent.

### Q1.3

> [!INDICATION]
> Sur le DT1, classer les flux à l’aide de l’épaisseur des flèches et repérer ceux déjà desservis par les trois parcs du DR1.

> [!INDICATION]
> Chercher sur l’axe d’entrée encore peu couvert un point de correspondance avec le tracé de transport en site propre.

#### Solution

Sur le DR1, placer le quatrième parc relais **près de la gare de Biarritz**, à la jonction du tracé de transport en site propre et de l’accès depuis Bidart, Guéthary et Saint-Jean-de-Luz. Il intercepterait le principal flux du DT1, d’environ **30 000 véhicules par jour** au sud-ouest, avant l’entrée dans les zones les plus denses.

Les trois parcs déjà entourés captent d’autres flux à la périphérie, vers Tarnos Mairie au nord, Navarre au nord-est et le secteur de Bassussarry–Villefranque au sud. Chacun correspond à un axe qui représente de l’ordre de **15 000 véhicules par jour** sur le DT1. La proximité du Trambus permet aux automobilistes d’y poursuivre leur trajet en transport collectif.

> [!METHODE]
> Faire coïncider trois éléments sur la carte réponse, à savoir l’origine des véhicules, le flux à intercepter et la proximité d’un arrêt. La gare présente en outre un point de correspondance repérable sur le DR1.

### Q1.4

> [!INDICATION]
> Prendre en compte à la fois la circulation en ville et la possibilité pour les habitants et les visiteurs de poursuivre un trajet en transport collectif.

#### Solution

Le Trambus est **pertinent d’un point de vue sociétal**. Il offre aux habitants et aux touristes une alternative à la voiture en période de forte fréquentation. Les parcs relais facilitent la correspondance en périphérie. Le report vers le transport collectif peut ainsi réduire les embouteillages et améliorer la qualité de vie.

## Partie 2 — Le Trambus en agglomération est-il pertinent d’un point de vue écologique ?

**Rappel de cours** — Une analyse du cycle de vie agrège les émissions des phases prises en compte, par exemple la fabrication et l’usage. Un facteur exprimé par kilomètre doit être multiplié par une distance pour obtenir une masse. L’équivalent CO₂ exprime dans une unité commune l’effet de différents gaz à effet de serre.

### Q2.1

> [!INDICATION]
> Calculer le nombre de jours en douze ans, puis utiliser la distance moyenne parcourue en une journée.

#### Solution

La distance est le produit de la distance journalière par le nombre de jours d’exploitation pris en compte.

$$d = 200\times365\times12\ \mathrm{km}$$

$$\boxed{d = 876\,000\ \mathrm{km}}$$

### Q2.2

> [!INDICATION]
> Sélectionner la barre VTH Diesel du DT2 et vérifier l’unité avant de multiplier par la distance de Q2.1.

> [!INDICATION]
> Utiliser le fait qu’une tonne correspond à un million de grammes.

#### Solution

Le DT2 donne **1 544 g d’équivalent CO₂ par kilomètre** pour le bus diesel. On multiplie ce facteur par la distance et on divise par $10^6$ pour passer des grammes aux tonnes.

$$M_{\mathrm{diesel}} = \frac{1\,544\times876\,000}{10^6}\ \text{t d’équivalent } \mathrm{CO_2}$$

$$\boxed{M_{\mathrm{diesel}}\simeq1\,353\ \text{t d’équivalent } \mathrm{CO_2}}$$

> [!METHODE]
> Écrire la chaîne d’unités sur le brouillon. Le produit de grammes d’équivalent CO₂ par kilomètre et de kilomètres est une masse en grammes. La division par $10^6$ intervient seulement lors de la conversion finale.

### Q2.3

> [!INDICATION]
> Repérer le VEB dans le glossaire. Reprendre le calcul de Q2.2 avec la valeur de la barre correspondante.

#### Solution

Le DT2 donne **244 g d’équivalent CO₂ par kilomètre** pour le véhicule électrique à batteries (VEB).

$$M_{\mathrm{VEB}} = \frac{244\times876\,000}{10^6}\ \text{t d’équivalent } \mathrm{CO_2}$$

$$\boxed{M_{\mathrm{VEB}}\simeq214\ \text{t d’équivalent } \mathrm{CO_2}}$$

### Q2.4

> [!INDICATION]
> Faire l’écart entre les deux bilans. On peut aussi calculer d’abord les émissions évitées à chaque kilomètre, puis passer à la distance totale.

#### Solution

On calcule l’écart à partir des facteurs du DT2 pour conserver les valeurs avant arrondi.

$$\Delta M = \frac{(1\,544-244)\times876\,000}{10^6}\ \text{t d’équivalent } \mathrm{CO_2}$$

$$\boxed{\Delta M = 1\,138{,}8\ \text{t d’équivalent } \mathrm{CO_2}}$$

Cela correspond à une **réduction d’environ 84 %** par rapport au diesel sur le cycle de vie étudié.

> [!METHODE]
> Pour chiffrer un gain relatif, rapporter la diminution au diesel, véhicule de référence. On peut le faire directement avec les facteurs du DT2, car la distance parcourue est commune.

### Q2.5

> [!INDICATION]
> Dans le DT2, distinguer les effets du roulage sur les riverains et le résultat du graphique à l’échelle du cycle de vie.

#### Solution

En service, le bus électrique évite les rejets de gaz d’échappement en ville et réduit le bruit de la motorisation. Ces avantages améliorent le confort et réduisent les nuisances pour les riverains. D’après le DT2, le VEB coûte aussi moins cher à la collectivité que le diesel si l’on tient compte des coûts sanitaires liés au bruit et à la pollution de l’air ainsi que de l’impact sur le climat. Sur l’ensemble du cycle de vie comparé dans le DT2, **son empreinte carbone est nettement inférieure à celle du diesel**. Le choix est donc écologiquement pertinent dans les conditions de l’analyse.

> [!PIEGE]
> Réserver l’absence de gaz d’échappement à la phase de roulage du VEB. Pour conclure sur le climat, utiliser les émissions résiduelles indiquées par le bilan de cycle de vie.

## Partie 3 — Le Trambus est-il la meilleure solution d’un point de vue économique ?

**Rappel de cours** — Sur une courbe du coût en fonction de la fréquentation, une valeur donnée de la fréquentation fixe une abscisse commune aux scénarios. L’unité de l’ordonnée indique ici un coût moyen par voyageur.

### Q3.1

> [!INDICATION]
> Diviser la fréquentation annuelle par le nombre de jours de l’année. Chercher sur le DR2 la graduation qui porte l’unité voyageurs par jour.

#### Solution

$$N_{\mathrm{jour}} = \frac{8\,000\,000}{365}$$

On obtient environ **21 918 voyageurs par jour**. Placer cette valeur sur l’axe horizontal du DR2, à peu près au premier cinquième de l’intervalle entre 18 000 et 36 000 voyageurs par jour.

### Q3.2

> [!INDICATION]
> À partir de l’abscisse trouvée en Q3.1, aller verticalement jusqu’aux deux courbes. Revenir horizontalement vers l’axe des ordonnées en conservant l’identité des courbes.

#### Solution

À l’abscisse de Q3.1, tracer une verticale jusqu’aux deux courbes, puis projeter les intersections sur l’axe des coûts. On lit environ **3,4 € par voyageur en tramway** et **2,9 € par voyageur en Trambus**.

> [!METHODE]
> Lire d’abord les points en vis-à-vis des graduations voisines et estimer une ordonnée entre les deux. La précision du tracé justifie ici un arrondi au dixième d’euro.

### Q3.3

> [!INDICATION]
> Comparer les deux coûts unitaires au même nombre de voyageurs et calculer leur écart.

#### Solution

Pour la fréquentation attendue, le **Trambus coûte environ 0,5 € de moins par voyageur** à l’agglomération. C’est l’option la moins coûteuse des deux selon le DR2 à cette fréquentation.

> [!PIEGE]
> Les courbes comparent des coûts pour l’agglomération. Le coût par voyageur peut inclure des charges supportées par la collectivité indépendamment du prix du billet.

## Partie 4 — Les apports d’énergie électrique sont-ils suffisants pour que les véhicules puissent effectuer les trajets aller-retour quotidiens ?

**Rappel de cours** — Une puissance est un débit d’énergie. À puissance constante, l’énergie transférée est $E=P\Delta t$. Le produit d’une puissance en kW par une durée en heures donne une énergie en kW·h. Pour suivre la réserve du véhicule, soustraire la dépense du trajet à chaque arrivée, puis ajouter l’énergie de la recharge lorsqu’elle a lieu.

### Q4.1

> [!INDICATION]
> Lire la colonne valable le vendredi et convertir chacune de ses plages horaires en minutes.

> [!INDICATION]
> Sur chaque plage, diviser la durée par l’intervalle entre deux départs. Décompter une seule fois les départs aux changements de fréquence, puis associer un trajet dans chaque sens.

#### Solution

D’après le DT4, le vendredi, par sens, on compte trois départs entre 6 h et 7 h à raison d’un départ toutes les 20 min, 48 entre 7 h et 19 h avec un intervalle de 15 min, et dix entre 19 h et minuit avec un intervalle de 30 min.

$$N_{\mathrm{sens}} = \frac{60}{20} + \frac{12\times60}{15} + \frac{5\times60}{30}$$

Les **61 trajets par sens** correspondent à **environ 61 allers-retours pour l’ensemble des véhicules**.

### Q4.2

> [!INDICATION]
> Répartir les allers-retours entre les véhicules. Arrondir par excès avant de multiplier par la distance d’un aller-retour.

#### Solution

On répartit les 61 allers-retours entre les huit véhicules et on arrondit par excès, ce qui donne **huit allers-retours par véhicule** pour le dimensionnement. Un aller simple mesure 13,3 km.

$$d_{\text{véhicule}} = 8\times 2\times 13{,}3\ \mathrm{km}$$

$$\boxed{d_{\text{véhicule}} = 212{,}8\ \mathrm{km}}$$

> [!PIEGE]
> Le DT4 permet d’estimer 61 allers-retours pour la flotte. L’arrondi à huit allers-retours par véhicule dimensionne une journée chargée pour un véhicule.

### Q4.3

> [!INDICATION]
> Sélectionner la colonne du DT5 qui cumule la température la plus élevée et la pleine charge. Utiliser la distance journalière arrondie donnée dans l’énoncé.

#### Solution

Le DT5 donne $3{,}7\ \mathrm{kW\cdot h\cdot km^{-1}}$ à pleine charge par plus de 35 °C. L’énoncé retient 200 km pour le bilan.

$$E_{\mathrm{jour}} = 3{,}7\times200\ \mathrm{kW\cdot h}$$

$$\boxed{E_{\mathrm{jour}} = 740\ \mathrm{kW\cdot h}}$$

> [!PIEGE]
> Pour Q4.3, suivre l’hypothèse de 200 km donnée après Q4.2. À partir de Q4.6, l’énoncé fixe directement l’énergie d’un trajet simple à 47 kW·h. Chaque donnée appartient à son propre bilan.

### Q4.4

> [!INDICATION]
> Comparer le besoin total à la capacité d’un seul module. L’entier choisi doit permettre de stocker au moins l’énergie calculée.

#### Solution

$$N_{\text{théorique}} = \frac{740}{50}$$

Il faut arrondir 14,8 à l’entier supérieur. **Quinze batteries** de 50 kW·h seraient nécessaires pour stocker toute l’énergie du jour en une seule fois.

### Q4.5

> [!INDICATION]
> Comparer les dimensions du rectangle de la zone 5 et celles du gabarit de batterie du DT6. Chercher combien de fois le gabarit tient dans une rangée.

> [!INDICATION]
> Comparer ensuite l’énergie stockable dans cette zone et le besoin calculé en Q4.3.

#### Solution

Sur le DT6, reporter le rectangle à l’échelle de la batterie dans la zone 5. On peut en juxtaposer **trois**, grand côté dans le sens de la largeur du véhicule. La zone a une aire d’un peu plus de trois empreintes, ce qui exclut quatre batteries quelle que soit leur orientation. La capacité maximale est donc de **150 kW·h**, inférieure aux 740 kW·h à fournir sur la journée. **Les recharges partielles aux terminus sont nécessaires.**

### Q4.6

> [!INDICATION]
> Exprimer l’arrêt en heures avant de multiplier par la puissance. Comparer l’énergie reçue à la dépense pour un aller simple.

#### Solution

La borne fournit 500 kW pendant cinq minutes. Avec une durée exprimée en heures, l’énergie apportée, dans le modèle idéal de l’énoncé, vaut

$$E_{\mathrm{recharge}} = 500\times\frac{5}{60}\ \mathrm{kW\cdot h}$$

$$\boxed{E_{\mathrm{recharge}}\simeq41{,}7\ \mathrm{kW\cdot h}}$$

Un trajet consomme 47 kW·h. **Le déficit est d’environ 5,3 kW·h par trajet suivi d’une recharge.**

> [!METHODE]
> Garder la valeur exacte issue du produit pour le bilan cumulé. Une erreur d’arrondi sur un arrêt est multipliée par le nombre d’arrêts dans le calcul de la journée.

### Q4.7

> [!INDICATION]
> Écrire dans l’ordre un trajet simple et sa recharge. Calculer les variations à partir de la réserve en début de journée.

> [!INDICATION]
> Compter séparément le nombre de trajets et le nombre de recharges selon l’instant choisi pour arrêter le bilan.

#### Solution

Huit allers-retours représentent 16 trajets simples. Avec une recharge à chaque arrivée, y compris la dernière, l’énergie restante est

$$E_{\mathrm{fin}} = \left[150 - 16\left(47 - 500\times\frac{5}{60}\right)\right]\ \mathrm{kW\cdot h}$$

$$\boxed{E_{\mathrm{fin}}\simeq64{,}7\ \mathrm{kW\cdot h}}$$

À la dernière arrivée, **avant** son éventuelle recharge, il reste 23 kW·h. Cette valeur correspond aussi au bilan de fin de service si l’on compte uniquement les quinze recharges entre trajets.

> [!METHODE]
> Pour contrôler la valeur à la dernière arrivée, prendre 16 dépenses et 15 recharges. On a $E_{\text{arrivée}} = E_{\mathrm{fin}}-E_{\mathrm{recharge}}$ lorsque le bilan après la dernière recharge est déjà établi.

### Q4.8

> [!INDICATION]
> Chercher à quel instant la réserve est minimale. Tester le bilan jusqu’à l’arrivée du dernier trajet avant de conclure.

#### Solution

Chaque cycle trajet–recharge prélève de l’énergie sur la réserve. L’énergie minimale est donc atteinte **à l’arrivée du dernier trajet, avant recharge**, avec encore **23 kW·h**. Le véhicule peut ainsi effectuer **les huit allers-retours quotidiens** avec une charge initiale complète et les recharges intermédiaires prévues.

> [!METHODE]
> À chaque trajet suivi d’une recharge, la réserve baisse d’un petit déficit net. Les minima se lisent juste avant la recharge et décroissent d’un terminus au suivant. Examiner le dernier minimum valide donc les trajets précédents.

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

**Rappel de cours** — Le poids d’un objet est une force de norme $mg$, appliquée à son centre de gravité. Le moment d’une force autour d’un point mesure sa tendance à faire tourner le solide. Sa norme dans le plan est le produit de la force par la distance perpendiculaire du point à la droite d’action.

### Q5.1

> [!INDICATION]
> Convertir les coordonnées en longueurs à l’échelle indiquée sur le DR3 et chercher le point le plus proche de la position obtenue.

#### Solution

À l’échelle 1/20 du DR3, l’abscisse de 1 830 mm et l’ordonnée de 2 090 mm placent $G$ à 9,15 cm à droite de $O$ et 10,45 cm plus haut. Seul **$G_1$** est proche de cette position. La graduation verticale de 3 500 mm est décalée sur le dessin.

### Q5.2

> [!INDICATION]
> Additionner les masses de l’enveloppe et des éléments internes, puis appliquer la relation entre masse et poids.

> [!INDICATION]
> Diviser la force par le nombre de newtons représentés par un centimètre de flèche.

#### Solution

$$P = (144+120)\times9{,}81\ \mathrm{N}$$

$$\boxed{P\simeq2\,590\ \mathrm{N}}$$

Sur le DR3, tracer depuis $G_1$ une flèche **verticale vers le bas**, de longueur **5,18 cm** à l’échelle de 500 N par centimètre.

> [!PIEGE]
> Une flèche d’action mécanique et une cote du dessin peuvent obéir à deux échelles différentes. La longueur de la flèche se calcule en divisant la force par 500 N par centimètre.

### Q5.3

> [!INDICATION]
> Projeter les deux points sur l’axe horizontal. La cote est la distance entre leurs projections.

#### Solution

$$d_x = |x_A-x_G|$$

$$\boxed{d_x = 670\ \mathrm{mm}}$$

Sur le DR3, coter horizontalement **670 mm** entre la verticale passant par $G_1$ et celle passant par $A$. La distance sur le dessin au 1/20 vaut **3,35 cm**.

### Q5.4

> [!INDICATION]
> Isoler la borne et prendre les moments autour de A. Le poids passe-t-il par ce point ?

> [!INDICATION]
> Identifier une liaison capable de transmettre à la fois une force et un couple dans le plan étudié.

#### Solution

Le poids agit à 0,670 m à gauche de $A$. Son moment autour de $A$ a une intensité d’environ **1,74 kN·m** et tend à faire basculer la borne dans le sens antihoraire sur le DR3. Le sol doit transmettre une force verticale vers le haut et un moment opposé. Une **liaison encastrement** au pied, par exemple par une platine ancrée au sol, permet de transmettre ces deux actions.

> [!METHODE]
> Pour choisir la liaison, identifier l’effort et le moment qu’elle doit transmettre. Par exemple, pour cette borne, un pivot dans le plan permettrait la rotation que le poids tend à provoquer. L’ancrage reprend le couple créé par le porte-à-faux.

## Partie 6 — Le Trambus s’inscrit-il dans une démarche de développement durable ?

La synthèse mobilise une preuve pour chaque dimension du développement durable. La conclusion technique relie ensuite la fréquence des recharges à la capacité installée et à la continuité du service.

### Q6.1

> [!INDICATION]
> Pour chacun des volets sociétal, environnemental et économique, choisir un résultat déjà établi.

> [!INDICATION]
> Expliquer comment la recharge aux terminus modifie le besoin de stockage embarqué. Le DT7 renseigne sur la supervision du service.

#### Solution

Le Trambus répond aux trois dimensions du développement durable. Sur le plan **sociétal**, la desserte et les parcs relais favorisent le report modal et limitent la congestion. Sur le plan **environnemental**, la traction électrique réduit les nuisances locales et, d’après le DT2, les émissions de gaz à effet de serre sur le cycle de vie comparé au diesel. Sur le plan **économique**, le coût par voyageur est inférieur à celui du tramway à la fréquentation prévue.

Le **biberonnage** met à profit les arrêts de cinq minutes pour restituer une grande partie de l’énergie consommée entre deux terminus. Les trois batteries embarquées suffisent ainsi à assurer le service étudié, avec moins de masse et de place occupée qu’un stockage dimensionné pour la journée entière. Le DT7 montre par ailleurs un réseau qui relie les équipements embarqués à un poste de supervision par des relais Wi-Fi.

> [!METHODE]
> Relier un résultat à une conséquence de service. L’écart d’émissions étaye le bilan climatique, le coût par voyageur le bilan économique, et la réserve calculée la capacité du système à maintenir la desserte.

## Partie d’enseignement spécifique — Innovation technologique et éco-conception

## Partie A — La cinématique du mécanisme permet-elle le respect du cahier des charges ?

**Rappel de cours** — En rotation autour d’un axe fixe, un point hors de l’axe décrit un cercle dans un plan perpendiculaire à l’axe. En translation, l’orientation du solide reste constante. Pour retrouver la position d’un solide plan, on peut reporter les distances entre des points qui lui sont attachés.

### QA.1

> [!INDICATION]
> Identifier sur le DTS2 les liaisons de la tringle et du bras avec le bâti, puis celle de la tige avec le corps du vérin.

#### Solution

| Mouvement | Nature |
|---|---|
| 6/0, tringle droite par rapport au bâti | **Rotation** autour de l’axe du pivot passant par $G_2$, parallèle à $\vec y$ |
| 1/0, bras par rapport au bâti | **Rotation** autour de l’axe du pivot passant par $D$, parallèle à $\vec y$ |
| 5/4, tige par rapport au corps du vérin | **Translation** suivant l’axe longitudinal du vérin |

### QA.2

> [!INDICATION]
> Repérer sur la vue en coupe du DTS1 la surface de contact entre l’embout de tringle et le contacteur.

> [!INDICATION]
> Chercher les mouvements compatibles avec le maintien d’un centre commun. Un tableau de liaison décrit les libertés de la liaison isolée.

#### Solution

La liaison 6/2 est une **rotule de centre $B_1$**. Le DTS1 montre une portée sphérique à l’extrémité de la tringle. Cette articulation maintient le centre commun aux deux pièces et autorise les rotations autour de ce centre.

| Axe | Translation | Rotation |
|---|---|---|
| $x$ | Bloquée | Libre |
| $y$ | Bloquée | Libre |
| $z$ | Bloquée | Libre |

> [!PIEGE]
> L’épure décrit un mouvement plan pour une étude de trajectoire. Le tableau du DRS1 se remplit à partir de la géométrie réelle de la liaison 6/2 représentée en trois dimensions dans le DTS1.

### QA.3

> [!INDICATION]
> Retrouver pour chacun des deux points le pivot de sa pièce avec le bâti. Porter le rayon correspondant au compas sur le DRS2.

#### Solution

Sur le DRS2, tracer l’arc de **centre $D$ et de rayon $DA$** pour la trajectoire $T_{A\,1/0}$. Pour la trajectoire $T_{B_1\,6/0}$, tracer l’arc de **centre $G_2$ et de rayon $G_2B_1$**. Les rayons sont conservés par les rotations autour des pivots respectifs.

### QA.4

> [!INDICATION]
> Tracer la demi-droite de la position déployée depuis le pivot du bras. Déterminer où elle coupe la trajectoire trouvée en Q A.3.

#### Solution

Prolonger depuis $D$ la direction du bras déployé, à **60° au-dessus de l’horizontale**. Le point **$A'$** est l’intersection de cette demi-droite avec l’arc de centre $D$ passant par $A$.

> [!PIEGE]
> La figure de départ représente une ouverture d’environ 30°. Les 60° de la pose déployée sont mesurés par rapport à l’horizontale du bâti, qui sert de référence aux deux poses.

### QA.5

> [!INDICATION]
> Le point cherché reste à distance fixe de deux points, l’un solidaire du bâti et l’autre placé à la question précédente.

> [!INDICATION]
> La position c du DTS2 permet de choisir l’intersection compatible avec le sens d’ouverture.

#### Solution

Tracer un arc de centre $A'$ et de rayon $AB_1$, longueur fixe du contacteur. Le point **$B'_1$** est son intersection avec $T_{B_1\,6/0}$ sur la branche de déploiement, **en bas à droite de $A'$** sur l’épure. Cette position conserve aussi la longueur de la tringle $G_2B_1$.

> [!METHODE]
> Dans une boucle cinématique, une longueur fixe devient un rayon de cercle sur l’épure. Deux longueurs imposent deux cercles. Suivre la configuration physique du mécanisme pour lever l’ambiguïté entre les intersections.

### QA.6

> [!INDICATION]
> Une fois deux sommets du triangle rigide placés, reporter les longueurs des deux autres côtés.

> [!INDICATION]
> La figure initiale fixe de quel côté du segment commun doit se trouver le troisième sommet. On peut aussi utiliser l’angle repéré sur le document.

#### Solution

Reporter au compas le triangle rigide $AB_1C$. Tracer un premier arc de centre $A'$ et de rayon $AC$. Tracer un second arc de centre $B'_1$ et de rayon $B_1C$.

Le point **$C'$** est l’intersection située au-dessus de $A'$ et qui conserve l’orientation du triangle. On peut aussi reporter l’angle de 121,5° du DRS2 de $A'B'_1$ vers $A'C'$, puis la longueur $AC$.

### QA.7

> [!INDICATION]
> Choisir sur le contacteur l’axe dont les deux points viennent d’être construits. Mesurer son inclinaison avec la ligne du bâti.

#### Solution

Mesurer l’angle entre la droite $A'C'$ et l’horizontale du bâti. Il est **voisin de 90°**, soit environ **0° par rapport à la verticale**. L’épure valide la verticalité du contacteur en position déployée à la précision du tracé, conformément à la position c du DTS2.

> [!METHODE]
> Pour annoncer une verticalité, indiquer la référence de la mesure. Le même axe fait un angle proche de 90° avec l’horizontale et proche de 0° avec la verticale. Un tracé au compas et au rapporteur fournit une lecture approchée.

### QA.8

> [!INDICATION]
> Identifier l’organe qui commande le mouvement. Examiner comment évolue chacune des trois vitesses sur le DTS3.

> [!INDICATION]
> Déterminer quel paramètre est directement imposable à l’actionneur sur toute la durée du repliement.

#### Solution

Sur le DTS3, **la vitesse de la tige est constante**, au voisinage de 22 mm/s, alors que la vitesse verticale du contacteur et la vitesse angulaire du bras évoluent durant le repli. Le vérin est l’actionneur commandé. La vitesse de sa tige est une entrée directement imposable dans le modèle et la géométrie du mécanisme détermine les deux autres vitesses.

## Partie B — Quelle est l’utilité des ressorts pour le fonctionnement du pantographe ?

**Rappel de cours** — Un ressort de traction étiré exerce deux forces opposées sur ses ancrages, le long de la ligne qui les relie. Sa force croît avec son allongement $\Delta L$. À vitesse donnée, la puissance mécanique de l’actionneur est proportionnelle à l’effort qu’il exerce dans la direction du mouvement.

### QB.1

> [!INDICATION]
> Sur le DRS3, repérer les deux ancrages et comparer la longueur représentée à la longueur libre. Appliquer le sens de traction d’un ressort étiré.

#### Solution

Les ressorts sont étirés entre leur ancrage sur le bras en $E_2$ et leur ancrage sur le bâti en $K$. Ils exercent donc une traction suivant **la droite $(E_2K)$**, à tracer sur le DRS3. L’effort appliqué au bras est dirigé **de $E_2$ vers $K$**.

### QB.2

> [!INDICATION]
> Calculer la variation de longueur en millimètres. Utiliser la raideur d’un seul ressort, puis additionner les forces des deux ressorts parallèles.

#### Solution

Sur le DRS3, $L=325\ \mathrm{mm}$, $L_0=267\ \mathrm{mm}$ et $k=27\ \mathrm{N\cdot mm^{-1}}$.

$$F_{\mathrm{ressort}} = k(L-L_0)$$

$$\boxed{F_{\mathrm{ressort}} = 1\,566\ \mathrm{N}}$$

Les deux ressorts identiques agissent dans le même sens. Leurs efforts s’additionnent.

$$F_{3\to1} = 2F_{\mathrm{ressort}}$$

Dans la case « Intensité de l’effort » de la colonne $F_{3\to1}$, reporter

$$\boxed{F_{3\to1} = 3\,132\ \mathrm{N}}$$

> [!PIEGE]
> L’allongement vaut la différence entre longueur étirée et longueur libre. Calculer d’abord l’effort d’un ressort, puis la résultante des deux ressorts.

### QB.3

> [!INDICATION]
> Convertir l’intensité trouvée en longueur de flèche avec l’échelle du DRS3. Reprendre le point d’application, la direction et le sens de Q B.1.

#### Solution

À raison de 1 cm pour 1 000 N, tracer en **$E_2$** une flèche de **3,13 cm** suivant $(E_2K)$, **orientée vers $K$**.

### QB.4

> [!INDICATION]
> Expliquer comment la sortie de la tige modifie l’allongement des ressorts et l’effort que le vérin doit vaincre.

> [!INDICATION]
> Relier ensuite effort, vitesse et puissance. Regarder quel facteur est maintenu constant dans la simulation.

#### Solution

Au repliement, la tige sort et la distance $E_2K$ augmente. L’allongement des ressorts augmente, donc leur traction croît. **Le vérin doit fournir un effort croissant** pour poursuivre le mouvement contre cette action.

La puissance mécanique de translation est le produit de l’effort axial par la vitesse de la tige. Avec une vitesse positive et constante dans le modèle, **la puissance augmente avec l’effort**, comme le montre le DTS3.

> [!METHODE]
> En translation sur l’axe du vérin, on utilise $P=Fv$ pour l’effort moteur pendant la sortie de tige. Avec un effort en newtons et une vitesse en mètres par seconde, le produit donne une puissance en watts. La comparaison demandée porte sur l’évolution de cette puissance.

### QB.5

> [!INDICATION]
> Envisager le trajet inverse de la tige et le devenir de l’énergie emmagasinée par les ressorts à la fermeture.

#### Solution

Au déploiement, **la tige rentre et le vérin accompagne et freine le mouvement**. Les ressorts se raccourcissent en restituant l’énergie emmagasinée au repliement. Leur traction aide le bras à se relever et le vérin maîtrise la vitesse du mouvement.

> [!METHODE]
> Au repliement, la traction des ressorts résiste au mouvement et emmagasine de l’énergie. Au déploiement, cette énergie se libère et aide la rotation du bras. La tige rentre en contrôlant ce retour.

### QB.6

> [!INDICATION]
> Distinguer la fonction des ressorts pendant le déploiement de leur fonction quand le contact électrique est établi.

#### Solution

Les ressorts **aident au déploiement puis maintiennent l’appui du contacteur sur les rails de recharge**. Ils permettent de viser l’effort presseur minimal de 250 N en position déployée, où le vérin n’exerce plus d’action dans le modèle. Le DRS3 indique un effort vertical de 256 N transmis en $A$ entre bras et contacteur.

> [!PIEGE]
> La force des ressorts est appliquée au bras en E₂. La valeur de 256 N est l’action du contacteur sur le bras en A dans la simulation. Pour identifier une force précise sur les rails, il faudrait isoler le contacteur avec toutes les actions qu’il subit.

## Partie C — Quel vérin choisir pour assurer la fermeture du pantographe ?

Une référence se choisit à partir de l’effort, de la vitesse sous charge, de la course et de la tension. La vitesse de translation d’un vérin catalogue dépend de l’effort demandé au point de fonctionnement.

### QC.1

> [!INDICATION]
> Lire l’abscisse finale sur la courbe de course dans le DTS3. Comparer cette durée aux deux bornes du cahier des charges.

#### Solution

Sur le DTS3, la phase de repliement s’achève à **4,28 s**, valeur comprise entre 3 et 5 s. Le temps de repliement simulé satisfait le cahier des charges.

> [!PIEGE]
> Le graphe du DTS3 simule le repliement. La durée de déploiement se vérifierait avec le mouvement correspondant.

### QC.2

> [!INDICATION]
> Relever le maximum de l’ordonnée du graphe d’effort. Vérifier le moment où il est atteint.

#### Solution

La courbe d’effort du DTS3 est croissante et atteint son maximum en fin de repliement, à **4 474 N**, soit environ 4,47 kN.

### QC.3

> [!INDICATION]
> Sur le DTS4, retenir les courbes qui atteignent au moins la charge déterminée en Q C.2. Vérifier la capacité limite dans le tableau catalogue.

#### Solution

Le DTS4 donne trois familles capables de supporter cet effort.

| Famille | Effort maximal admissible |
|---|---|
| **DAxx-10B65** | 4 500 N |
| **DAxx-20B65** | 4 500 N |
| **DAxx-21B65** | 6 800 N |

### QC.4

> [!INDICATION]
> Sur le DTS3, lire la vitesse sur sa courbe et déduire la course de l’écart entre les deux positions extrêmes.

> [!INDICATION]
> Comparer les vitesses sous charge des modèles retenus en Q C.3. Choisir ensuite la première course standard suffisante et coder la tension et la course dans la référence.

#### Solution

Le DTS3 donne une vitesse de tige **d’environ 22 mm/s**. La course est la différence entre les positions extrêmes du graphe de déplacement, $-21{,}5\ \mathrm{mm}$ au départ et $61{,}7\ \mathrm{mm}$ à l’arrivée.

$$c = \bigl[61{,}7 - (-21{,}5)\bigr]\ \mathrm{mm}$$

La course utile vaut **83,2 mm**. Le premier standard qui la couvre est **100 mm**, soit le suffixe **M10**.

Pour parcourir 83,2 mm en 3 à 5 s, la vitesse moyenne doit être comprise entre $83{,}2/5=16{,}64\ \mathrm{mm/s}$ et $83{,}2/3\simeq27{,}7\ \mathrm{mm/s}$. Parmi les familles retenues, **10B65** est la plus rapide dans la plage de charge du repliement, environ 19 à 26 mm/s. Les vitesses indiquées sur le DTS4 pour les familles 20B65 et 21B65 ne dépassent pas 16 mm/s, ce qui est insuffisant.

Avec l’alimentation de **24 V**, la référence complète est **DA24-10B65M10**. La vitesse sur catalogue varie avec la charge et descend sous 22 mm/s en fin de repliement.

> [!METHODE]
> Sur l’abaque, les vitesses du modèle 10B65, de l’ordre de 19 à 26 mm/s pour les charges de la simulation, conduisent à un temps de parcours d’environ 3,2 à 4,4 s sur 83,2 mm. Ce contrôle s’appuie sur des lectures approchées. Le graphe de déplacement du DTS3 donne une vitesse moyenne voisine de 19,4 mm/s, tandis que le graphe de vitesse affiche environ 22 mm/s. Retenir la lecture directe de chaque grandeur. La charge maximale admissible du modèle 10B65 dépasse l’effort simulé de 26 N.

## Partie D — Comment dimensionner le bras du pantographe ?

**Rappel de cours** — La limite d’élasticité fixe un seuil pour comparer la contrainte au risque de déformation permanente. La rigidité se compare par les déplacements sous un même chargement. La lecture des simulations exige de contrôler la grandeur, l’unité et l’échelle de chaque carte.

### QD.1

> [!INDICATION]
> Repérer la propriété du matériau indiquée par la flèche sous chaque échelle de contraintes. Traduire l’écriture scientifique en MPa.

#### Solution

L’annotation du DTS5 donne une limite d’élasticité de $2{,}827\times 10^2\ \mathrm{MPa}$. Reporter **282,7 MPa** dans le DRS4 pour le matériau des deux bras.

### QD.2

> [!INDICATION]
> Lire le haut de chaque échelle de couleurs après avoir repéré le nom de la grandeur. Compléter la ligne de masse à partir des mentions sous les cartes.

> [!INDICATION]
> Pour chaque bras, rapporter la limite d’élasticité à la contrainte maximale. Les unités du rapport doivent se simplifier.

#### Solution

Le coefficient de sécurité est le rapport entre la limite d’élasticité et la contrainte maximale de von Mises.

$$s = \frac{R_e}{\sigma_{\max}}$$

Les valeurs à reporter sur le DRS4 sont les suivantes.

| Grandeur | Bras en tôle pleine, 1,5 mm | Bras en tôle ajourée, 2 mm |
|---|---:|---:|
| Contrainte maximale | 74,23 MPa | 71,98 MPa |
| Déplacement maximal | 2,196 mm | 1,794 mm |
| Masse | 23 kg | 19 kg |
| Coefficient de sécurité | **3,81** | **3,93** |

> [!PIEGE]
> Sur le DRS4, la ligne « Déformation maxi » correspond ici au déplacement maximal en millimètres de la simulation DTS5. Le coefficient de sécurité est sans unité car les deux contraintes du rapport sont en MPa.

### QD.3

> [!INDICATION]
> Comparer d’abord les coefficients de sécurité, puis les déplacements maximaux à chargement identique. Inclure la masse dans le choix final.

#### Solution

Dans le cas simulé, les deux bras restent dans le domaine élastique. Le **bras ajouré de 2 mm** présente une contrainte maximale légèrement plus faible, donc une meilleure marge à la limite d’élasticité. Sous le même chargement, son déplacement maximal est plus faible, signe d’une rigidité supérieure. Il est aussi **plus léger de 4 kg**. C’est la solution la plus pertinente au vu de ces résultats.

> [!METHODE]
> Un coefficient de sécurité compare les marges en résistance. Le déplacement sous la même sollicitation compare les rigidités. Le gain de masse du bras ajouré est d’environ 17 % par rapport au bras plein.

## Bilan

Les deux parties relient des exigences de service à des critères mesurables. Le Trambus présente un intérêt sociétal, climatique et économique dans les conditions de l’étude. La recharge aux terminus permet de tenir le service avec trois batteries et exige une borne ancrée au sol. La géométrie du pantographe oriente le contacteur, les ressorts assurent l’appui, et le dimensionnement conduit au vérin DA24-10B65M10 et au bras ajouré.

Pour reprendre le sujet en autonomie, refaire la construction de A.3 à A.7 en masquant les solutions. Ensuite, vérifier trois choix à partir de leurs unités et de leurs critères.

- Pour un bilan d’énergie comme en Q4.6 à Q4.8, distinguer la puissance, la recharge par arrêt et la réserve minimale sur l’ensemble du service.
- Pour un choix d’actionneur comme en Q C.3 et Q C.4, filtrer les références sur la force puis confronter les vitesses en charge à la course et au temps.
- Pour deux variantes mécaniques comme en Q D.2 et Q D.3, retrouver séparément les éléments qui justifient la résistance, la rigidité et la masse.

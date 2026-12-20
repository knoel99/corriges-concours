# Bac technologique STI2D — Le sujet Bac STI2D ETT Métropole Septembre 2019 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2019/bac-technologique/bac-technologique_sti2d_le-sujet-bac-sti2d-ett-metropole-septembre-2019_2019/guide.md) |

## Présentation du sujet

L’épreuve du 12 septembre 2019 (19ET2DMLR3, 4 h, coefficient 8, calculatrice autorisée) suit le biogaz produit dans le centre de stockage d’Éteignières, depuis le captage jusqu’au chauffage de serres maraîchères. Le travail exploite quinze documents techniques (DT1 à DT15) et cinq documents réponse (DR1 à DR5).

- **Partie 1, 3 h (Q1.1 à Q1.25).** Identifier la filière de traitement, dimensionner le groupe aéraulique, contrôler les fixations de la tour de désulfuration et calculer l’efficacité de la cogénération. Le dernier groupe de questions porte sur la continuité du chauffage après l’arrêt d’un moteur. Le raisonnement associe bilans de puissance, lecture d’abaques, statique et résistance des matériaux.
- **Partie 2, 1 h (Q2.1 à Q2.7).** Suivre une mesure de température depuis la sonde jusqu’à l’automate, puis utiliser un diagramme d’états pour compléter les signaux de commande. La dernière étude mobilise la fréquence d’échantillonnage et la capacité mémoire.

Les deux parties sont indépendantes. Les questions Q1.3, Q1.8 à Q1.11 et Q2.6 permettent de poser rapidement des calculs courts. Pour les tracés, repérer les axes, les unités et les courbes avant de lire une valeur. Réserver du temps pour vérifier les sens de circulation du DR4 et les fronts des deux signaux du DR5. Pour travailler avec ce corrigé, chercher chaque question avant d’ouvrir son indication, puis reprendre le calcul ou le tracé avant de lire la solution.

## Partie 1 — Unité de méthanisation

### Intérêt de la valorisation énergétique sur le site d’Éteignières

Les documents décrivent le parcours de la matière et celui de l’énergie. Une filière de traitement se caractérise par l’opération réalisée sur les déchets et par ce qu’on récupère ensuite. Pour comparer la production et la consommation, une quantité annuelle d’énergie s’exprime en Wh et en multiples du Wh. Une puissance en W mesure un débit d’énergie.

### Q1.1

> [!INDICATION]
> Suivre les flèches de la figure à partir de la collecte et relever l’opération effectuée sur les déchets pour chaque branche.

> [!INDICATION]
> Sur le DT1, remonter depuis le groupe de cogénération. Dans quelle installation le gaz qui l’alimente se forme-t-il ?

#### Solution

La figure présente quatre filières de traitement des déchets ménagers.

| Filière | Valorisation indiquée |
|---|---|
| Tri suivi du recyclage | Production de matières premières secondaires |
| Incinération | Production de vapeur ou d’électricité |
| Centre de stockage | Combustion ou valorisation énergétique du biogaz |
| Compostage | Apport de matière organique |

**L’étude concerne le stockage avec captage et valorisation du biogaz.** Le DT1 montre que le gaz produit par la fermentation des déchets enfouis est capté, nettoyé puis envoyé aux groupes de cogénération.

### Q1.2

> [!INDICATION]
> Repérer un effet sur l’emploi, un flux d’argent et un effet sur l’environnement. Choisir pour chacun une donnée tirée du texte.

#### Solution

| Pilier | Argument |
|---|---|
| Social | Le site emploie 12 salariés à temps plein et génère des emplois indirects dans le transport ou la maintenance. |
| Économique | La valorisation du biogaz rapporte 750 000 € par an, ce qui allège la facture des ordures ménagères et contribue à financer les procédés du site. |
| Environnemental | Le captage du biogaz évite le rejet direct de méthane dans l’atmosphère et permet d’en tirer de l’énergie. |

> [!METHODE]
> Dans un tableau sur le développement durable, donner un fait précis pour chaque pilier. Le nombre d’emplois caractérise ici l’effet social, tandis que les recettes décrivent la viabilité économique.

### Q1.3

> [!INDICATION]
> Suivre séparément les liaisons portant l’électricité et celles qui transportent la chaleur. Repérer leurs destinataires dans les DT1 et DT2.

> [!INDICATION]
> Puisque la consommation d’un foyer est donnée par an, chercher la production annuelle de même nature et ramener les deux données à la même unité.

#### Solution

**L’électricité est vendue à Enedis et injectée sur le réseau.** La chaleur alimente les serres et les équipements de traitement des lixiviats du site, dont le bassin biologique et l’évapo-concentrateur.

Le DT2 annonce une production électrique annuelle de 8,25 GWh, soit 8 250 MWh. En divisant cette production $E_{\mathrm{an}}$ par la consommation annuelle $e_{\mathrm{foyer}}$ d’un foyer, on obtient le nombre de foyers équivalents.

$$
N = \frac{E_{\mathrm{an}}}{e_{\mathrm{foyer}}}
$$

$$
\boxed{N \simeq 2\,578\ \text{foyers}}
$$

> [!PIEGE]
> Le nombre de foyers est un équivalent calculé sur l’année à partir de l’énergie produite. La puissance nominale des génératrices ne permettrait à elle seule de calculer cette énergie qu’en connaissant la durée de fonctionnement à cette puissance.

### Compresseur du groupe de circulation aéraulique

Une pression relative a pour référence la pression atmosphérique. Sa valeur est négative en dépression et positive en surpression. Pour un écoulement idéal à débit volumique constant, la puissance utile transmise au fluide par le compresseur s’écrit

$$
P_{\mathrm{fluide}} = \Delta p\,Q_v
$$

L’application numérique donne une puissance en watts lorsque $\Delta p$ est en pascals et $Q_v$ en mètres cubes par seconde.

### Q1.4

> [!INDICATION]
> Combiner les deux pressions avec leur signe. Regarder dans le DT3 le domaine de débit et de différence de pression des deux familles de machines.

> [!INDICATION]
> Convertir l’écart en bar. Sur le DR3, utiliser les subdivisions entre 100 et 1 000 pour placer le débit, puis chercher le domaine qui contient le point.

#### Solution

La pression différentielle est la différence entre les pressions relatives de refoulement et d’aspiration.

$$
\Delta p = p_{\mathrm{sortie}} - p_{\mathrm{entrée}}
$$

$$
\Delta p = \bigl(80-(-70)\bigr)\ \mathrm{mbar}
$$

$$
\boxed{\Delta p = 0{,}15\ \mathrm{bar}}
$$

**Un compresseur centrifuge est adapté** d’après le DT3, car il s’agit d’un débit élevé sous une faible élévation de pression. Sur le DR3, la verticale d’abscisse 800 m³/h, lue sur l’échelle logarithmique entre 100 et 1 000 m³/h, coupe l’horizontale d’ordonnée 0,15 bar dans la zone **031**, à proximité de sa limite avec la zone 020. Cette référence peut être retenue.

> [!METHODE]
> Une différence de pressions relatives est égale à celle des pressions absolues prises aux mêmes points, puisque la référence atmosphérique s’élimine. Un bar vaut 100 000 Pa et 1 000 mbar. Sur un axe logarithmique, utiliser les graduations intermédiaires de la décennie plutôt qu’un partage linéaire de sa largeur.

### Q1.5

> [!INDICATION]
> Dans la zone « Résultats » du DT4, repérer la grandeur qui correspond à la puissance reçue par l’arbre de la machine.

#### Solution

Le champ « Puissance absorbée » de la simulation du DT4 donne la puissance mécanique demandée à l’entraînement du compresseur.

$$
\boxed{P_{\mathrm{sim}} \simeq 11{,}11\ \mathrm{kW}}
$$

On peut contrôler la cohérence de cette lecture avec le rendement fixé à 30 % dans le DT4. La différence de pression est de 15 000 Pa et le débit de 800 m³/h correspond à environ 0,222 m³/s.

$$
P_{\mathrm{fluide}} \simeq 3{,}33\ \mathrm{kW}
$$

$$
P_{\mathrm{sim}} = \frac{P_{\mathrm{fluide}}}{\eta}
$$

Les 3,33 kW correspondent au transfert utile au fluide. La puissance à l’arbre couvre aussi les pertes décrites par le rendement du modèle.

### Q1.6

> [!INDICATION]
> Utiliser la même valeur de débit sur les deux abscisses. Projeter verticalement jusqu’à la courbe choisie, puis horizontalement jusqu’à son axe d’ordonnées.

> [!INDICATION]
> Pour le second graphique, choisir la courbe dont la légende correspond à la température d’aspiration. Comparer des puissances de même nature entre le DT4 et le DR1.

#### Solution

Sur le DR1, tracer la verticale d’abscisse 800 m³/h jusqu’à la courbe de puissance, puis une horizontale jusqu’à l’axe des ordonnées. On relève **environ 13,8 kW**. La puissance mesurée dépasse donc la puissance simulée de 11,11 kW d’environ **2,7 kW**.

Refaire le tracé sur le second graphique, en prenant la courbe correspondant à une entrée à 25 °C. On relève une **température de sortie d’environ 60 °C**.

### Q1.7

> [!INDICATION]
> Comparer les températures à l’aspiration et au refoulement. Reprendre les hypothèses du DT4 une par une et chercher celles qui simplifient le comportement du gaz.

#### Solution

$$
\Delta\theta = \theta_s-\theta_e
$$

$$
\boxed{\Delta\theta \simeq 35\ ^\circ\mathrm{C}}
$$

Le DT4 utilise une température de 25 °C et suppose un débit volumique constant ainsi qu’un gaz incompressible sans variation de température. Cette différence n’a donc pas été paramétrée : l’échauffement mesuré est absent du modèle. La compression réelle modifie l’état du gaz et l’écoulement présente des frottements. Le rendement du modèle est fixé à 30 %. Ces simplifications rendent compte de l’écart entre la puissance estimée et celle mesurée.

> [!PIEGE]
> Même sans échange de chaleur avec l’extérieur, le travail reçu par un gaz lors de sa compression peut l’échauffer. La température constante est une hypothèse supplémentaire de la simulation du DT4.

### Tour de désulfuration

Trois grandeurs interviennent dans la vérification. La force représente une action mécanique. Son moment par rapport à un point mesure sa capacité à faire tourner le solide. La pression sur le sol ou la contrainte dans le tirant se mesure en pascals. Le bras de levier d’une force est la distance perpendiculaire à sa ligne d’action.

### Q1.8

> [!INDICATION]
> Appliquer la répartition uniforme indiquée par la simulation. Identifier l’action physique qui donne le sens et la direction des flèches.

#### Solution

On répartit la charge totale de 151 kN uniformément entre les $n$ points de fixation. Pour $n$ égal à 12, la force sur un point vaut

$$
F_{\mathrm{fix}} = \frac{F_{\mathrm{tot}}}{n}
$$

$$
\boxed{F_{\mathrm{fix}} \simeq 12{,}6\ \mathrm{kN}}
$$

Les 151 kN résultent du poids de la tour et de ses charges d’exploitation. La tour transmet ce chargement de pesanteur au radier par des **forces verticales dirigées vers le bas**.

> [!METHODE]
> Isoler le solide qui reçoit l’action pour orienter les flèches. Le radier reçoit de la tour l’effort descendant. La réaction exercée sur la tour est de sens opposé.

### Q1.9

> [!INDICATION]
> Convertir le mètre en kilomètre et la seconde en heure. Qualifier ensuite la vitesse obtenue par rapport aux conditions ordinaires de vent.

#### Solution

Pour convertir une vitesse exprimée en mètres par seconde en kilomètres par heure, on multiplie sa valeur numérique par 3,6.

$$
\boxed{v_{\mathrm{vent}} \simeq 151\ \mathrm{km\,h^{-1}}}
$$

**La probabilité est faible** en conditions ordinaires, car une telle vitesse correspond à un vent de tempête exceptionnel. L’énoncé permet une appréciation qualitative.

### Q1.10

> [!INDICATION]
> Vérifier l’unité de la charge donnée. Quelle longueur faut-il lui associer pour obtenir la résultante sur toute la tour ?

#### Solution

La charge linéique uniforme $q$ agit sur toute la hauteur $H$ de 15 m du DT5.

$$
F_{\mathrm{vent}} = qH
$$

$$
\boxed{F_{\mathrm{vent}} = 37{,}5\ \mathrm{kN}}
$$

La résultante est horizontale et s’applique à mi-hauteur de la tour.

> [!METHODE]
> Une charge uniforme sur une hauteur est représentée par un rectangle dont l’aire donne la force totale. Le milieu de la hauteur est la position de la résultante qui conserve le moment de cette charge.

### Q1.11

> [!INDICATION]
> Repérer la droite d’action de la résultante. Mesurer le bras de levier entre cette droite et O sur le modèle à force ponctuelle du DT5.

> [!INDICATION]
> Le DT5 permet de retrouver cette distance avec la hauteur totale. Utiliser des mètres avec la force exprimée en kilonewtons.

#### Solution

La distance perpendiculaire de $O$ à la ligne d’action de la force horizontale vaut 7,5 m. La valeur du moment de renversement est

$$
\lvert M_O\rvert = F_{\mathrm{vent}}\frac{H}{2}
$$

$$
\boxed{\lvert M_O\rvert \simeq 281\ \mathrm{kN\,m}}
$$

### Q1.12

> [!INDICATION]
> Imaginer un basculement dans le sens du vent. Suivre ce que chaque bord du pied de la tour tend alors à faire par rapport au radier.

#### Solution

**Le vent crée un moment de renversement.** Du côté au vent, le pied de la tour tend à se soulever et tire sur les ancrages vers le haut. Du côté sous le vent, le pied tend à appuyer davantage sur le radier et transmet des efforts vers le bas.

### Q1.13

> [!INDICATION]
> Repérer l’effort d’arrachement maximal en regardant le sens des flèches autant que leur valeur.

> [!INDICATION]
> Choisir la traction comme sens positif. Attribuer un signe à chacune des trois contributions demandées avant de les additionner.

#### Solution

Le plus grand effort ascendant de la simulation vaut **25,8 kN**. En comptant positivement la traction du tirant et en superposant les contributions demandées, on ajoute l’effet du vent à la précontrainte de 30 kN et on retranche les 12,6 kN de charge verticale descendante.

$$
F_{\mathrm{res}} = F_{\text{précontrainte}} + F_{\mathrm{vent,fix}} - F_{\mathrm{fix}}
$$

$$
\boxed{F_{\mathrm{res}} = 43{,}2\ \mathrm{kN}}
$$

**Le tirant est sollicité en traction.**

> [!PIEGE]
> Le mot « arrachement » impose de chercher parmi les flèches ascendantes. La précontrainte de serrage tend le tirant. Le signe de la force résultante traduit la sollicitation calculée avec la superposition demandée.

### Q1.14

> [!INDICATION]
> La question renvoie à un résultat de simulation. Chercher la contrainte maximale sur l’échelle associée au tirant du DT5.

> [!INDICATION]
> Écrire le rapport entre la limite du matériau et la sollicitation. Faire la comparaison au seuil avant d’arrondir le coefficient.

#### Solution

La légende du DT5 donne une **contrainte maximale de von Mises de 326,4 MPa**. Avec la limite d’élasticité $R_e$ de 640 MPa, le coefficient de sécurité est

$$
s = \frac{R_e}{\sigma_{\max}}
$$

$$
\boxed{s \simeq 1{,}96}
$$

Le seuil de 2 exige une contrainte maximale de 320 MPa au plus. **La contrainte simulée dépasse cette valeur et le tirant choisi offre une marge de sécurité légèrement insuffisante.**

Avec les 460 mm² de section minimale et l’effort de Q1.13, la traction uniformément répartie donnerait une contrainte nominale de

$$
\sigma_{\mathrm{nom}} = \frac{F_{\mathrm{res}}}{S_{\mathrm{min}}}
$$

$$
\sigma_{\mathrm{nom}} \simeq 94\ \mathrm{MPa}
$$

Ce calcul est une moyenne sur la section. La carte de simulation fournit, elle, une contrainte locale maximale. C’est cette dernière qu’il faut comparer à la valeur admissible.

> [!PIEGE]
> Un arrondi à l’unité ferait apparaître un coefficient égal à 2. Le calcul avant arrondi permet de voir que le minimum demandé est légèrement manqué.

### Q1.15

> [!INDICATION]
> Relever le haut de l’échelle des pressions au contact du sol, puis exprimer la portance admissible dans une unité comparable. Quelle dimension changer pour étaler l’effort ?

#### Solution

La pression maximale indiquée sur le DT5 est de 39,3 kN/m².

$$
\boxed{p_{\max} = 0{,}0393\ \mathrm{MPa}}
$$

Cette valeur est inférieure aux 0,2 MPa admissibles. **Le sol supporte la pression dans le cas simulé.** Si la pression était trop grande, on pourrait augmenter la surface d’appui du radier afin de mieux répartir les efforts sur le sol.

On peut aussi travailler directement en kilopascals. Une pression de 39,3 kN/m² vaut 39,3 kPa et la portance annoncée vaut 200 kPa. Pour contrôler un nouveau radier, on reprend la répartition des pressions sous l’effet de la charge verticale et du moment de renversement.

### Valorisation énergétique du biogaz par la cogénération

Un bilan de puissance suit les conversions successives et les pertes. Pour un système en régime établi, le rendement rapporte la somme des puissances utiles à la puissance reçue.

$$
\eta = \frac{P_{\mathrm{utile}}}{P_{\mathrm{entrée}}}
$$

Il faut définir le périmètre du système. Le rendement d’un alternateur caractérise sa conversion mécanique-électrique. Le rendement global du groupe porte sur toute l’énergie prélevée au combustible.

### Q1.16

> [!INDICATION]
> Suivre le parcours du biogaz dans le moteur, puis les deux branches utiles. À quelle autre forme d’énergie profite la récupération ?

> [!INDICATION]
> Pour chaque flèche, identifier ce qui traverse l’interface. Penser à l’air nécessaire à la combustion et aux gaz qui quittent le moteur.

#### Solution

**La cogénération fournit de l’électricité et de la chaleur utile à partir du même combustible.** Les échangeurs valorisent une partie de la chaleur du refroidissement et des gaz d’échappement, ce qui augmente le rendement utile global.

| Flèche du DR2 | Flux à inscrire |
|---|---|
| Combustible vers le moteur | Biogaz, porteur de l’énergie chimique |
| Autre entrée du moteur, indiquée « Carburant » | Air, dont le dioxygène est le comburant |
| Moteur vers alternateur | Énergie mécanique de rotation |
| Sortie de l’alternateur | Énergie électrique utile |
| Moteur vers échangeurs | Énergie thermique du circuit de refroidissement et des gaz d’échappement |
| Sortie utile des échangeurs | Chaleur fournie à l’eau du réseau |
| Sortie des gaz d’échappement | Gaz brûlés, dont du CO₂ et de la vapeur d’eau |

> [!METHODE]
> Suivre le flux de matière jusqu’au moteur, puis nommer les formes d’énergie aux sorties. Le biogaz fournit le combustible. L’air apporte le dioxygène, qui joue le rôle de comburant. L’eau du réseau transporte la chaleur utile après échange.

### Q1.17

> [!INDICATION]
> Repérer la quantité d’énergie apportée par un mètre cube de biogaz, puis la quantité de biogaz consommée chaque heure. Vérifier l’unité du produit des deux données.

#### Solution

Le pouvoir calorifique volumique du biogaz vaut **6,5 kWh/m³** d’après le DT8. Le groupe 1 consomme **377,5 m³ en une heure** d’après le DT7, soit un débit $Q_v$ de 377,5 m³/h. La puissance du combustible est

$$
P_{\mathrm{biogaz}} = \mathrm{PCV}\,Q_v
$$

$$
\boxed{P_{\mathrm{biogaz}} \simeq 2\,454\ \mathrm{kW}}
$$

> [!METHODE]
> Pour utiliser des kWh/m³, garder le débit en m³/h. Après multiplication, les mètres cubes se simplifient et les kWh par heure donnent directement des kW.

### Q1.18

> [!INDICATION]
> Partir de la puissance mécanique déjà imprimée sur le DR3. Quel rendement du DT7 permet d’obtenir la sortie électrique ?

> [!INDICATION]
> Additionner les contributions thermiques récupérées, puis déterminer quelles deux sorties sont utiles à l’échelle du groupe entier.

#### Solution

Dans le DR3, reporter **2 454 kW** à l’entrée et conserver la puissance mécanique de **970 kW**. Avec le rendement de l’alternateur de 97,3 % donné au DT7, on obtient

$$
P_{\text{élec}} = \eta_{\mathrm{alt}} P_{\text{méc}}
$$

$$
\boxed{P_{\text{élec}} \simeq 944\ \mathrm{kW}}
$$

La puissance thermique utile est la somme des 656 kW du refroidissement et des 539 kW des gaz d’échappement.

$$
P_{\mathrm{th}} = P_{\mathrm{refroidissement}} + P_{\text{échappement}}
$$

$$
\boxed{P_{\mathrm{th}} = 1\,195\ \mathrm{kW}}
$$

$$
\eta_{\mathrm{global}} = \frac{P_{\text{élec}}+P_{\mathrm{th}}}{P_{\mathrm{biogaz}}}
$$

$$
\boxed{\eta_{\mathrm{global}} \simeq 87{,}2\ \%}
$$

> [!PIEGE]
> Le rendement de 97,3 % s’applique à la puissance mécanique reçue par l’alternateur. Le calcul du rendement global rapporte les deux sorties utiles à la puissance issue du biogaz. Ajouter les 970 kW mécaniques aux sorties compterait deux fois la branche électrique.

### Q1.19

> [!INDICATION]
> Garder la même puissance fournie par le combustible dans les deux calculs. Recenser les sorties valorisées dans chaque configuration.

#### Solution

Le DT9 donne 1 300 kW fournis par le biogaz et 537 kW électriques utiles. Sans récupération thermique, seule cette sortie électrique entre au numérateur.

$$
\eta_{\mathrm{sans}} = \frac{P_{\text{élec}}}{P_{\mathrm{biogaz}}}
$$

$$
\boxed{\eta_{\mathrm{sans}} \simeq 41{,}3\ \%}
$$

Avec récupération, les échangeurs fournissent en plus 456 kW thermiques, soit 993 kW utiles au total.

$$
\eta_{\mathrm{avec}} = \frac{P_{\text{élec}}+P_{\mathrm{th}}}{P_{\mathrm{biogaz}}}
$$

$$
\boxed{\eta_{\mathrm{avec}} \simeq 76{,}4\ \%}
$$

**La récupération valorise la chaleur à consommation de combustible identique**, ce qui augmente le rendement de 35,1 points de pourcentage.

### Q1.20

> [!INDICATION]
> Lire dans le DT8 l’unité du facteur d’émission. À quelle énergie du DT9 s’applique-t-il ?

> [!INDICATION]
> Examiner aussi le devenir du méthane si le biogaz n’était pas capté. Distinguer cet effet de la masse de CO₂ produite lors de la combustion.

#### Solution

Dans le DT9, les deux modes utilisent une puissance de combustible de 1 300 kW. En une heure, chacun reçoit donc 1 300 kWh de combustible. Si $f$ est le facteur d’émission du DT8, la masse de dioxyde de carbone se calcule par

$$
m_{\mathrm{CO_2}} = f P_{\mathrm{combustible}}\,t
$$

| Mode | Facteur du DT8 (kg de CO₂ par kWh de combustible) | Masse en une heure |
|---|---:|---:|
| Gaz naturel | 0,206 | **267,8 kg** |
| Biogaz | 0,270 | **351 kg** |

Les rejets directs de CO₂ sont plus élevés en mode biogaz dans cette comparaison. Le biogaz contient déjà du CO₂, rejeté avec celui issu de la combustion du méthane. **Valoriser le biogaz permet de produire de l’électricité et de la chaleur avec une ressource issue des déchets et d’éviter le rejet direct du méthane capté.** Selon l’énoncé, le potentiel de réchauffement global du méthane est 25 fois celui du CO₂ ; ce rapport s’entend à masse égale.

> [!PIEGE]
> Les deux combustibles fournissent ici la même puissance d’entrée et le même service utile. Multiplier le facteur d’émission par les 993 kWh utiles en une heure donnerait donc un mauvais résultat. Le facteur du DT8 s’applique à l’énergie du combustible. Le facteur 25 concerne le pouvoir de réchauffement d’un rejet de méthane rapporté à la même masse de CO₂.

### Analyse des flux d’énergie sur le réseau de chaleur pour différentes configurations

Le circuit primaire apporte de la chaleur et le secondaire la distribue. La bouteille permet aux deux ensembles de fonctionner à des débits différents. Pour un circuit d’eau, en notant $c_p$ la capacité thermique massique de l’eau et $\Delta T$ l’écart de température dans le sens qui donne une puissance transférée positive, on utilise

$$
P = \rho c_p Q_v\,\Delta T
$$

Avec le débit volumique $Q_v$ en m³/s, le produit $\rho Q_v$ donne le débit massique en kg/s. L’écart de température a la même valeur numérique en kelvins et en degrés Celsius. Le signe du bilan global des puissances indique si la bouteille accumule ou cède de l’énergie.

### Q1.21

> [!INDICATION]
> Utiliser le DT10 pour repérer les piquages chauds et les retours. Sur le DR4, retrouver la branche du moteur 1 à l’aide de ses repères.

> [!INDICATION]
> Procéder de même pour le bassin biologique. De quel équipement part l’eau chaude du primaire ? De quel équipement part-elle au secondaire ?

#### Solution

Les piquages chauds sont en haut de la bouteille et les piquages de retour en bas. Sur le DR4, dessiner les flèches selon le tableau.

| Branche | Couleur | Sens de circulation |
|---|---|---|
| Aller primaire du moteur 1 | Rouge | Échangeur du moteur 1 → $Q_{\mathrm{M1}}$ et $\theta_{\mathrm{A\_M1}}$ → haut de la bouteille |
| Retour primaire du moteur 1 | Bleu | Bas de la bouteille → $\theta_{\mathrm{R\_M1}}$ et pompe $P_{\mathrm{M1}}$ → échangeur du moteur 1 |
| Aller secondaire du bassin biologique | Rouge | Haut de la bouteille → pompe $P_{\mathrm{Bb}}$ et $\theta_{\mathrm{D\_Bb}}$ → échangeur du bassin biologique |
| Retour secondaire du bassin biologique | Bleu | Échangeur du bassin biologique → $\theta_{\mathrm{R\_Bb}}$ → bas de la bouteille |

> [!METHODE]
> Suivre une boucle complète. Côté moteur, l’eau gagne de la chaleur dans l’échangeur primaire. Côté bassin, elle en cède dans l’échangeur secondaire. Cette différence explique le sens des flèches aux deux piquages hauts.

### Q1.22

> [!INDICATION]
> Comparer les trois puissances et les trois débits dans les deux tableaux. Examiner aussi les écarts entre température de départ et de retour.

> [!INDICATION]
> Après l’arrêt, comparer la puissance totale fournie par les générateurs et celle absorbée par les récepteurs. Quel élément compense provisoirement la différence ?

#### Solution

| Récepteur | Avant l’arrêt | Après l’arrêt |
|---|---:|---:|
| Bassin biologique | 260 kW | 131 kW |
| Évapo-concentrateur | 490 kW | 245 kW |
| Serres | 127 kW | 64 kW |
| Total | 877 kW | 440 kW |

**Les puissances sont environ divisées par deux.** Le technicien agit sur le débit d’eau des circuits secondaires en commandant les circulateurs. Les écarts de température entre départ et retour varient peu.

Le moteur 2 fournit seul 387 kW. Les récepteurs absorbent 440 kW. La bouteille fournit la différence de 53 kW en puisant dans sa réserve d’énergie, comme le montre le DT11. **L’eau de départ refroidit et finirait par passer sous le seuil de 50 °C.**

En fixant les signes positifs pour les puissances utiles de chaque groupe, le bilan de la bouteille en phase dégradée s’écrit

$$
P_{\mathrm{stockage}} = P_{\mathrm{générateurs}}-P_{\mathrm{récepteurs}}
$$

$$
P_{\mathrm{stockage}} = -53\ \mathrm{kW}
$$

Une puissance de stockage négative signifie que l’énergie emmagasinée diminue. L’inertie de la bouteille retarde la baisse de température et laisse un délai à l’exploitant.

### Q1.23

> [!INDICATION]
> Relever une dimension du réservoir d’eau qui influe sur l’énergie stockable. Faire ensuite correspondre les deux puissances d’entrée du DT11 aux deux groupes d’équipements du tableau 2.

> [!INDICATION]
> Sur la courbe, partir de la température minimale autorisée. Projeter le point correspondant sur l’axe du temps et vérifier son unité.

#### Solution

Le paramètre de construction est le **volume d’eau de la bouteille, 1,5 m³**. Il détermine la quantité de chaleur stockée pour une variation de température donnée.

- Le modèle reçoit 387 kW des générateurs, soit la puissance du moteur 2 seul dans le tableau 2.
- Il débite 440 kW vers les récepteurs, somme des 131 kW, 245 kW et 64 kW du tableau 2.
- La température de départ initiale de 79,1 °C est celle prise pour la simulation. Elle correspond au départ vers les serres du tableau 2.

Sur la courbe du DT11, on trace l’horizontale à 50 °C, puis on projette le point d’intersection sur l’axe du temps. On lit environ 2 500 s, soit **environ 42 min après l’arrêt du moteur 1**. La chaudière doit être mise en service avant de franchir le seuil.

> [!METHODE]
> Le volume est une caractéristique de la bouteille. Les puissances des générateurs et des récepteurs sont des conditions d’exploitation. À déficit fixé, davantage d’eau offre une réserve thermique plus grande pour un même écart admissible de température.

### Q1.24

> [!INDICATION]
> Utiliser la courbe de la deuxième phase et son origine propre. Procéder par projection à partir de la température de départ recherchée.

> [!INDICATION]
> À la température visée, quel bilan de puissance permet de cesser de réchauffer la bouteille tout en continuant à alimenter les récepteurs ?

#### Solution

Sur le DT12, on projette l’intersection de la courbe avec l’horizontale à 85 °C sur l’axe du temps. On trouve **environ 1 130 s**, soit **environ 19 min** depuis la mise en service de la Biochaude.

À 85 °C, le technicien doit adapter la puissance de la chaudière aux besoins pour stabiliser la température. Si les récepteurs restent à 440 kW et le moteur 2 à 387 kW, **un appoint de 53 kW suffit dans le bilan sans pertes**. Il peut aussi relever progressivement les débits des récepteurs si leurs besoins le justifient, puis ajuster l’appoint au nouveau bilan.

Au début de cette phase, le DT12 affiche 664 kW fournis aux mêmes récepteurs de 440 kW. La puissance excédentaire charge la réserve de la bouteille et explique la pente positive. À la température cible, la stabilisation correspond, dans le modèle sans pertes, à

$$
P_{\mathrm{générateurs}} = P_{\mathrm{récepteurs}}
$$

Le temps indiqué par le DT12 se compte à partir du démarrage de la chaudière. Pour connaître la durée depuis l’arrêt du moteur 1, il faudrait aussi connaître l’instant effectif de mise en service de la chaudière.

### Q1.25

> [!INDICATION]
> Relier les deux formes d’énergie produites, le rôle de l’appoint et les réglages que le technicien maîtrise lorsqu’un moteur s’arrête.

#### Solution

**Les deux groupes de cogénération valorisent le biogaz en électricité et en chaleur. La Biochaude assure un appoint thermique et prend le relais d’une partie de la production en cas d’arrêt d’un moteur.** La bouteille de découplage fournit un tampon pendant la transition. Le technicien traduit les besoins en consignes de débit, surveille la température de départ et décide du démarrage puis de la modulation de la chaudière. Ces réglages permettent de continuer à valoriser le biogaz tout en alimentant les équipements du site et les serres.

## Partie 2 — Gestion climatique des serres

### Acquisition et transmission de la température ambiante

La sonde PT100 mesure la température par variation de sa résistance. La boucle de courant transporte une image de cette mesure, puis un convertisseur fournit la tension d’entrée du convertisseur analogique-numérique. Le réseau CAN transporte la valeur déjà numérisée vers le module principal. Le DT15 précise comment retrouver la grandeur physique à partir des octets reçus.

### Q2.1

> [!INDICATION]
> Repérer les trois liaisons auxquelles pointent les étiquettes du DR4. Pour chacune, déterminer si le signal peut varier continûment ou s’il représente une valeur codée.

#### Solution

| Position de l’étiquette sur le DR4 | Support | Nature |
|---|---|---|
| Sortie du conditionneur | Courant de 4 à 20 mA | Analogique |
| Sortie du convertisseur courant-tension | Tension aux bornes de la résistance | Analogique |
| Sortie du convertisseur analogique-numérique | Nombre image de la température | Numérique |

La conversion courant-tension suit la loi d’Ohm. Pour une résistance de valeur $R$, on a

$$
U_s = RI_s
$$

À cette étape, la valeur reste analogique. La conversion suivante attribue un nombre à cette tension. Ce nombre constitue la donnée utile pour l’automate.

### Q2.2

> [!INDICATION]
> Calculer l’amplitude de l’échelon et appliquer le pourcentage à cette amplitude. Sur une courbe décroissante, par quel bord de la bande la réponse entre-t-elle ?

> [!INDICATION]
> Reporter ce seuil sur le graphique de la sonde. Comparer ensuite le temps lu et l’échelle de l’évolution de la température ambiante du DR5.

#### Solution

La température passe de 77,9 °C à 1,7 °C lors de l’essai.

$$
\Delta S = \lvert\theta_f-\theta_i\rvert
$$

$$
\boxed{\Delta S = 76{,}2\ ^\circ\mathrm{C}}
$$

La courbe étant décroissante, le seuil à tracer est la limite supérieure de la bande à 5 %.

$$
\theta_{5\%} = \theta_f+0{,}05\,\Delta S
$$

$$
\boxed{\theta_{5\%} \simeq 5{,}5\ ^\circ\mathrm{C}}
$$

L’horizontale à 5,5 °C coupe la courbe du DR5 vers **22 s**. La température ambiante du second chronogramme évolue sur plusieurs minutes. **Le temps de réponse du capteur est suffisamment court à cette échelle.**

> [!METHODE]
> Le temps de réponse à 5 % est l’instant à partir duquel la mesure reste dans la bande autour de la valeur finale. Sa demi-largeur vaut 5 % de l’amplitude de l’échelon. Avec une réponse monotone comme ici, un seul franchissement suffit pour le déterminer.

### Q2.3

> [!INDICATION]
> Utiliser l’identificateur de zone et les numéros d’octets dans le tableau du DT15. Repérer l’octet de poids fort.

> [!INDICATION]
> Assembler les deux octets, convertir le mot en décimal, puis seulement appliquer la relation de conversion en degrés Celsius.

#### Solution

On lit la trame d’identifiant `0B6h`. Le DT15 affecte les octets 2 et 3 du champ Data à la température ambiante de la zone 1, octet fort en premier. Les octets `19` et `14` donnent **`1914h`**.

$$
N = 1\times 16^3 + 9\times 16^2 + 1\times 16 + 4
$$

$$
\boxed{N = 6\,420}
$$

$$
T_{\mathrm{amb}} = 0{,}01N-50
$$

$$
\boxed{T_{\mathrm{amb}} = 14{,}20\ ^\circ\mathrm{C}}
$$

> [!METHODE]
> Pour contrôler l’ordre des octets, convertir séparément l’octet de poids fort et celui de poids faible. Leur combinaison s’écrit $N=256N_{\mathrm{fort}}+N_{\mathrm{faible}}$ puisque chaque octet contient huit bits. La relation du DT15 transforme ensuite ce nombre en température.

### Commande de chauffage par aérothermes

Dans un diagramme d’états, les commandes dépendent de l’état actif. Une transition s’effectue quand sa condition est remplie. Avec deux seuils d’ambiance distincts, la commande présente une hystérésis. Entre les seuils, connaître la température seule laisse plusieurs états possibles selon l’évolution précédente.

### Q2.4

> [!INDICATION]
> Partir de l’état de repos. Dans le DT14, noter la condition de sortie de chaque état ainsi que les valeurs de ses deux commandes.

> [!INDICATION]
> Sur le DR5, relever successivement les franchissements qui satisfont ces conditions. Pour chaque état, tracer un niveau constant entre deux transitions.

#### Solution

Sur le DR5, relever les trois franchissements utiles et tracer les signaux en créneaux. Les temps sont des lectures graphiques.

| Instant | Événement | CIRCU après | VENTIL après |
|---|---|---:|---:|
| Début | État de repos | 0 | 0 |
| Vers 90 s | La température ambiante descend sous 14 °C. | 1 | 0 |
| Vers 200 s | L’eau de retour dépasse 60 °C. | 1 | 1 |
| Vers 400 s | La température ambiante remonte au-dessus de 16 °C. | 0 | 0 |

Le seuil utilisé pour l’eau par la machine d’états est 60 °C. Chaque état actif représenté dure moins de 15 min, de sorte que l’alarme temporisée reste inactive.

> [!PIEGE]
> Au début, la descente sous 16 °C laisse l’installation au repos. À la remontée, le franchissement de 14 °C laisse la ventilation active. La même courbe peut franchir plusieurs fois un seuil, et l’état actif détermine quelle transition est possible.

### Q2.5

> [!INDICATION]
> Imaginer ce que souffle le ventilateur quand l’eau circule depuis trop peu de temps pour réchauffer l’échangeur.

#### Solution

La circulation d’eau réchauffe d’abord la batterie d’échange de l’aérotherme. La sonde sur le retour confirme que l’eau chaude a parcouru le circuit. **Attendre que l’eau de retour dépasse 60 °C évite de souffler de l’air froid ou trop peu chauffé dans la serre.**

### Stockage des messages d’alarme

L’échantillonnage prélève des valeurs du son à intervalles réguliers. La fréquence en hertz compte les échantillons par seconde et par canal. Le codage indique combien de bits représentent chaque échantillon.

### Q2.6

> [!INDICATION]
> Pour un message, déterminer le nombre d’échantillons avec la fréquence et la durée. Utiliser le nombre d’octets par échantillon et multiplier par le nombre de messages.

#### Solution

Pour $n$ messages mono, de durée $t$ chacun, échantillonnés à la fréquence $f_e$ avec $b$ octets par échantillon, le volume de données vaut

$$
N_{\mathrm{octets}} = nf_etb
$$

Pour 4 messages de 10 s à 8 000 Hz sur un octet par échantillon, on obtient

$$
\boxed{N_{\mathrm{octets}} = 320\,000\ \text{octets}}
$$

**Les 512 ko de mémoire suffisent** pour ces 320 ko de données audio.

Le contrôle peut se faire message par message. On obtient 80 000 échantillons pour un enregistrement, soit 80 000 octets avec le codage donné. Le calcul en bits serait huit fois plus grand. La comparaison avec la mémoire se fait en octets.

### Q2.7

> [!INDICATION]
> Transformer la consigne de température et sa tolérance en une bande. Placer les seuils de déclenchement et d’arrêt par rapport à ses deux bords.

> [!INDICATION]
> Observer ce que fait la température ambiante pendant la mise en circulation de l’eau et à la fin de la chauffe. Quel réglage permettrait d’agir plus tôt ?

#### Solution

L’exigence de 15 °C à 1 °C près correspond à l’intervalle de 14 à 16 °C. La pompe démarre lorsque la température descend sous 14 °C et l’eau doit encore chauffer avant que la ventilation puisse démarrer. À la remontée, la ventilation s’arrête au-dessus de 16 °C et l’inertie thermique peut prolonger la hausse. **Les seuils choisis permettent de sortir de la plage exigée, comme le montre le DR5.** Un réglage avec des seuils à l’intérieur de la plage, ajustés en fonction des délais constatés et séparés par un différentiel suffisant, permet d’anticiper ces écarts.

> [!METHODE]
> Pour évaluer une régulation à seuils, confronter l’exigence au chronogramme réel ou simulé. Un différentiel évite de commuter trop souvent autour d’un seul seuil. Son réglage doit tenir compte du temps de mise en chauffe et de l’évolution qui se poursuit après l’arrêt.

## Bilan

- Pour choisir une machine et valider un modèle, identifier le point de fonctionnement avec ses unités, distinguer les puissances utile et absorbée, puis comparer prévision et mesure.
- Pour vérifier une structure, passer de la charge répartie à la résultante et à son moment. En résistance des matériaux, comparer la contrainte pertinente au seuil avant d’arrondir. Pour le sol, convertir la pression simulée et la portance dans la même unité.
- Pour une chaîne d’énergie, compter les sorties utiles sur le bon périmètre. Sur un réseau à stockage, le signe de la différence entre la puissance fournie et la puissance consommée explique le sens d’évolution de la température.
- Pour une chaîne d’information, repérer la conversion analogique-numérique, retrouver le rang et l’ordre des octets, puis appliquer la loi d’étalonnage. Dans un chronogramme de commande, suivre l’état actif jusqu’à son prochain changement et contrôler ensuite le respect de la plage de température.

Les questions sur le rendement global, la lecture d’un temps de réponse et la commande à deux seuils se transposent à d’autres installations. Les rappels sur les unités de puissance, de pression et de fréquence sont à revoir en priorité si les résultats numériques paraissent incohérents.

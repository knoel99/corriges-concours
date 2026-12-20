# Bac technologique STI2D — Corrigé — Le sujet au format pdf 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/49127e39d5820220b9b91e3da9a70c6f5f2b0696#diff-387f26cba5c861470393827af602297ac22a56e12d67be61f79078b820f17e0f) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux de la session 2016, intitulée **Centrale biomasse**, dure 4 heures, a un coefficient 8 et autorise la calculatrice. Elle étudie la centrale de cogénération de Metz.

La partie 1, prévue pour 3 heures, comporte 22 questions sur le bilan environnemental et énergétique, l’approvisionnement en bois, puis la détection et la localisation d’un départ de feu. La partie 2, prévue pour 1 heure, comporte 8 questions sur la structure porteuse et les fondations du groupe turbo-alternateur.

Dans la première partie, suivre d’abord les puissances depuis le combustible jusqu’aux deux productions utiles. Passer ensuite du mouvement du tambour au volume de combustible livré. Dans l’étude incendie, le détecteur et la caméra utilisent deux réseaux distincts. Dans la seconde partie, suivre la charge depuis la dalle jusqu’au sol.

Les bilans de puissance, les conversions de débit et les lectures de documents alternent. Les calculs courts de Q1.3, Q1.6, Q1.10, Q1.16 et Q2.4 peuvent servir de points d’appui. Garder du temps pour les deux conclusions argumentées de la première partie (Q1.9 et Q1.22) et celle sur la structure (Q2.8). Les indications aident à choisir la méthode avant d’ouvrir chaque solution.

## Partie 1 — Problématique 1 · Impact environnemental et performance énergétique

Un bilan carbone suit les flux de CO₂ sur le périmètre choisi. Un bilan énergétique suit les puissances absorbées, utiles et perdues. En régime établi, le rendement rapporte la puissance utile à la puissance absorbée. En cogénération, on compte deux productions utiles, la chaleur et l’électricité.

### Q1.1

> [!INDICATION]
> Distinguer les effets sur le climat, la gestion forestière et les rejets lors de la combustion. Relever les conditions associées à ces bénéfices dans le DT1.

#### Solution

Le bois est une ressource renouvelable lorsque les peuplements se renouvellent. Le carbone libéré à la combustion correspond, dans le cycle simplifié décrit par le DT1, au carbone fixé par les arbres au cours de leur croissance. Utiliser du bois à la place d’une énergie fossile évite de mobiliser le carbone de cette dernière et contribue ainsi à la lutte contre l’effet de serre. Une exploitation raisonnée favorise aussi le renouvellement et l’entretien des peuplements, la protection des sols contre l’érosion et la préservation des milieux naturels et de la biodiversité.

Selon le DT1, le bois utilisé ne contient ni chlore ni soufre et des équipements modernes et efficaces limitent les rejets de monoxyde de carbone, d’oxydes d’azote, de composés organiques volatils et de poussières. Le recours à la filière bois évite par ailleurs les risques propres aux hydrocarbures : réchauffement du climat, marées noires et pollutions urbaines.

> [!METHODE]
> Pour exploiter un document argumentatif, rattacher chaque avantage à son mécanisme. Le renouvellement de la ressource relève de la gestion forestière, et le CO₂ rejeté relève du cycle du carbone. La réduction des rejets de fumées relève des équipements de combustion et de traitement.

### Q1.2

> [!INDICATION]
> Suivre les plaquettes du site de production à la chaudière. À quelles étapes utilise-t-on des machines ou des véhicules ?

#### Solution

Le broyage du bois en plaquettes, leur transport et leur manutention, ainsi que les opérations liées à la combustion des résidus, font partie du bilan réel de la filière. Les broyeurs, les véhicules d’acheminement et les chargeurs constituent notamment des sources d’émissions supplémentaires par rapport au cycle simplifié du carbone du bois. **Un approvisionnement local réduit les distances de transport et donc les émissions associées à l’acheminement.**

> [!PIEGE]
> Dans le modèle de l’énoncé, le carbone biogénique libéré par le bois brûlé a déjà été rapproché de celui capté pendant la croissance. Pour expliquer l’excès, il faut élargir le bilan aux opérations de la filière. L’énoncé estime cet excès à 5 % du CO₂ capté par l’arbre.

### Q1.3

> [!INDICATION]
> Calculer d’abord les émissions annuelles d’une voiture. Exprimer ensuite l’économie totale et les émissions unitaires dans la même unité.

#### Solution

Pour un véhicule, la masse de CO₂ émise sur un an est le produit des émissions par kilomètre par la distance annuelle.

$$m_{\mathrm{véh}}=127\times15\,000\ \mathrm{g}$$

$$m_{\mathrm{véh}}=1{,}905\ \mathrm{t}$$

On divise l’économie de CO₂ par la masse émise par véhicule.

$$N=\frac{57\,000}{1{,}905}$$

$$\boxed{N\approx30\,000\ \mathrm{véhicules}}$$

Cela correspond aux émissions d’environ 30 000 véhicules parcourant chacun 15 000 km pendant un an.

> [!METHODE]
> Le quotient avant arrondi vaut environ 29 921. Une tonne contient un million de grammes. Le résultat est un équivalent d’émissions sur la distance donnée.

### Q1.4

> [!INDICATION]
> Repérer dans le second extrait du DT1 les deux familles de polluants et le procédé qu’une chaufferie collective peut mettre en œuvre.

#### Solution

Les deux principaux polluants cités sont **les particules fines et les oxydes d’azote (NOₓ)**. La centrale traite les fumées avant leur rejet, ce qui réduit les émissions de particules et de NOₓ. D’après le DT1, un tel traitement est systématique dans les chaufferies de forte puissance, alors que les installations individuelles ne disposent généralement pas de ces équipements.

> [!METHODE]
> Les deux extraits du DT1 se lisent ensemble. La qualité de l’air dépend à la fois des polluants produits lors de la combustion et de la quantité qui subsiste après le traitement des fumées.

### Q1.5

> [!INDICATION]
> Suivre la vapeur haute pression jusqu’à l’organe qui entraîne l’alternateur. Suivre ensuite la vapeur basse pression jusqu’au réseau de chauffage.

> [!INDICATION]
> Rattacher chaque perte au phénomène mis en jeu par le composant correspondant.

#### Solution

| Emplacement à compléter dans le DR1 | Réponse |
| --- | --- |
| Flux d’entrée de la chaudière | Bois et plaquettes |
| Organe entraînant l’alternateur | Turbine à vapeur |
| Organe alimentant le chauffage urbain | Échangeur de chaleur |
| Pertes au niveau de la chaudière | Pertes thermiques |
| Pertes au niveau de l’alternateur | Pertes mécaniques |

La chaudière produit la vapeur haute pression qui entraîne la turbine. La turbine fournit le couple moteur à l’alternateur. À la sortie de la turbine, la vapeur basse pression cède de la chaleur à l’eau du réseau urbain dans l’échangeur.

> [!METHODE]
> Dans un schéma énergétique, les flèches indiquent ce qui circule entre les organes. Distinguer un flux de matière comme la vapeur, un transfert mécanique par l’arbre et un transfert de chaleur vers l’eau.

### Q1.6

> [!INDICATION]
> Le PCI est une énergie par kilogramme. Quelle unité faut-il donner au débit massique pour obtenir directement une puissance en kilowatts ?

#### Solution

La puissance enfournée est le produit du débit massique de combustible par son pouvoir calorifique inférieur (PCI). Le débit de 21,72 t/h vaut 21 720 kg/h.

$$P_{\mathrm{abs}}=\dot m\,\mathrm{PCI}$$

$$P_{\mathrm{abs}}=21\,720\times2{,}36\ \mathrm{kW}$$

$P_{\mathrm{abs}}=51\,259{,}2\ \mathrm{kW}$

$\boxed{P_{\mathrm{abs}}\approx51{,}3\ \mathrm{MW}}$

> [!METHODE]
> En multipliant des kWh/kg par des kg/h, les kilogrammes s’éliminent et les heures se simplifient. Le PCI exprime l’énergie fournie par la combustion d’un kilogramme de combustible sans récupération de la chaleur de condensation de la vapeur d’eau des fumées.

### Q1.7

> [!INDICATION]
> Additionner les pertes thermiques du GTA relevées sur le DT2. Quel dénominateur rend comparables ces pertes, la puissance des auxiliaires et le rendement de la chaudière ?

#### Solution

D’après le DT2, les pertes thermiques du GTA sont de 553 kW et de 74,2 kW. Les auxiliaires consomment 1 085 kW. Avec la puissance enfournée arrondie à 51 300 kW et le rendement chaudière exprimé sous forme décimale, on obtient

$$\eta_{\mathrm{cog}}=\eta_{\mathrm{chaudière}}-\frac{P_{\mathrm{pertes\ GTA}}}{P_{\mathrm{abs}}}-\frac{P_{\mathrm{aux}}}{P_{\mathrm{abs}}}$$

$$\eta_{\mathrm{cog}}=0{,}8778-\frac{553+74{,}2+1\,085}{51\,300}$$

$$\boxed{\eta_{\mathrm{cog}}\approx84{,}4\,\%}$$

> [!PIEGE]
> Mettre les puissances en kW et le rendement de la chaudière sous forme décimale avant les soustractions. Les pertes à retrancher représentent ici environ 3,34 points de rendement.

### Q1.8

> [!INDICATION]
> Pour chaque filière séparée, partir de la puissance utile et remonter au combustible en utilisant le rendement de la machine correspondante.

#### Solution

Pour une filière de rendement $\eta$, la puissance de combustible nécessaire à une puissance utile $P_{\mathrm{utile}}$ est

$$P_{\mathrm{comb}}=\frac{P_{\mathrm{utile}}}{\eta}$$

La centrale électrique fournit 9 500 kW avec un rendement de 50 %.

$P_{\mathrm{comb,élec}}=\frac{9\,500}{0{,}50}\ \mathrm{kW}$

$\boxed{P_{\mathrm{comb,élec}}=19\,000\ \mathrm{kW}}$

La chaudière fournit 34 105 kW avec un rendement de 93 %.

$P_{\mathrm{comb,chaleur}}=\frac{34\,105}{0{,}93}\ \mathrm{kW}$

$\boxed{P_{\mathrm{comb,chaleur}}\approx36\,672\ \mathrm{kW}}$

La somme des puissances de départ des deux filières séparées vaut

$$\boxed{P_{\mathrm{comb,sép}}\approx55\,672\ \mathrm{kW}}$$

Le DR1 donne 51 300 kW pour la cogénération aux mêmes puissances utiles, soit **environ 4,37 MW de puissance de combustible économisée**.

> [!METHODE]
> Pour comparer deux systèmes de production, fixer les mêmes services rendus. Ici, chaque scénario doit fournir 9 500 kW d’électricité et 34 105 kW de chaleur. L’écart représente environ 7,9 % de la puissance d’entrée des filières séparées.

> [!PIEGE]
> Le DR1 affiche un rendement de 85 % avec ses propres puissances. Le calcul de Q1.7 utilise le bilan de pertes du DT2 et donne 84,4 %. Utiliser les données du document demandé à chaque question.

### Q1.9

> [!INDICATION]
> Choisir des résultats qui couvrent le climat, la qualité de l’air et la performance énergétique. Préciser à quel service rendu la comparaison énergétique s’applique.

#### Solution

La centrale à bois valorise une ressource renouvelable issue d’une gestion forestière raisonnée. L’approvisionnement local réduit les émissions de transport et l’économie annoncée par rapport au charbon équivaut aux émissions annuelles d’environ 30 000 voitures. Le traitement des fumées limite les rejets de particules fines et de NOₓ. Avec un rendement global d’environ 84,4 %, la cogénération demande 51,3 MW de combustible contre 55,7 MW pour deux filières séparées aux mêmes productions utiles. **La centrale répond donc, dans les conditions étudiées, aux critères environnementaux et énergétiques de l’étude.**

> [!METHODE]
> Une conclusion argumentée relie chaque constat à un critère. Les émissions de CO₂ et le traitement des fumées répondent à deux enjeux environnementaux différents. L’écart de puissance de combustible établit le gain énergétique.

## Partie 1 — Problématique 2 · Approvisionnement en bois

Lorsque la bande adhère au tambour, sa vitesse égale la vitesse tangentielle au bord de celui-ci. Un débit volumique indique un volume transporté par unité de temps. Les capacités s’expriment ici en m³/h pour être comparées à la consommation de la chaudière.

### Q1.10

> [!INDICATION]
> Lire dans quel sens le rapport du réducteur est défini. Le tambour tourne-t-il plus vite ou moins vite que le moteur ?

#### Solution

Le rapport de réduction $r=\frac{1}{30}$ (donné sur la chaîne cinématique) est le quotient de la fréquence de rotation du tambour par celle du moteur. Donc

$$N_{\mathrm{tambour}}=rN_{\mathrm{moteur}}$$

$N_{\mathrm{tambour}}=\frac{1\,470}{30}\ \mathrm{tr/min}$

$\boxed{N_{\mathrm{tambour}}=49\ \mathrm{tr/min}}$

> [!METHODE]
> Le rapport de réduction est sans dimension et multiplie la vitesse de l’entrée pour donner celle de la sortie. On peut garder les tours par minute des deux côtés.

### Q1.11

> [!INDICATION]
> Sans glissement, la bande parcourt un périmètre de tambour à chaque tour. Convertir la durée dans l’unité voulue.

#### Solution

La vitesse de la bande est la vitesse tangentielle du tambour. Un tour correspond à $2\pi$ radians.

$$\omega_{\mathrm{tambour}}=\frac{2\pi N_{\mathrm{tambour}}}{60}$$

$$v_{\mathrm{bande}}=\omega_{\mathrm{tambour}}R_{\mathrm{tambour}}$$

$$v_{\mathrm{bande}}=\frac{2\pi\times49\times0{,}20}{60}\ \mathrm{m/s}$$

$$\boxed{v_{\mathrm{bande}}\approx1{,}03\ \mathrm{m/s}}$$

L’énoncé prend ensuite 1 m/s pour le calcul du débit.

> [!PIEGE]
> La formule de vitesse tangentielle requiert la vitesse angulaire en rad/s et le rayon en mètres. Le facteur 60 convertit les minutes en secondes.

### Q1.12

> [!INDICATION]
> Compter les carreaux pleins dans la zone grisée puis regrouper les fractions de carreaux en carreaux équivalents. Utiliser l’aire d’un carreau.

#### Solution

On estime la section grisée du DT3 en comptant les carreaux entiers et en additionnant les fractions de carreaux sur le contour. Un carreau de 0,06 m de côté couvre $0{,}0036\ \mathrm{m^2}$. La surface représente environ 12 à 14 carreaux équivalents. On retient donc l’encadrement estimatif

$$\boxed{S\in[0{,}0432\,;\,0{,}0504]\ \mathrm{m^2}}$$

> [!METHODE]
> Une estimation à 13 carreaux donne $0{,}0468\ \mathrm{m^2}$. Les deux bornes traduisent l’incertitude du comptage au bord de la section.

### Q1.13

> [!INDICATION]
> Imaginer le volume de plaquettes qui franchit une coupe fixe en une seconde. Comment passer d’un débit par seconde à un débit par heure ?

#### Solution

Le débit volumique est le produit de la section occupée par les plaquettes par la vitesse de la bande, fixée à 1 m/s pour cette question.

$$Q_{\mathrm{bande}}=S\,v_{\mathrm{bande}}$$

Avec les bornes de Q1.12, le débit varie d’environ 0,0432 à 0,0504 m³/s. Une heure contient 3 600 secondes, d’où

$$\boxed{Q_{\mathrm{bande}}\in[155{,}52\,;\,181{,}44]\ \mathrm{m^3/h}}$$

Compte tenu du comptage graphique, on retient un ordre de grandeur de **156 à 181 m³/h**.

> [!METHODE]
> La relation entre section, vitesse et débit fait intervenir le volume d’une tranche de longueur parcourue en une seconde. L’estimation basse est celle qui compte pour vérifier la capacité d’approvisionnement.

### Q1.14

> [!INDICATION]
> Calculer combien de godets sont déversés en une heure. Comparer séparément le débit moyen du chargeur et le débit estimé du convoyeur au besoin de la chaudière.

#### Solution

Le chargeur déverse 12 godets par heure à la cadence prescrite.

$$Q_{\mathrm{chargeur}}=9\times\frac{60}{5}\ \mathrm{m^3/h}$$

$$\boxed{Q_{\mathrm{chargeur}}=108\ \mathrm{m^3/h}}$$

Ce débit dépasse de 18 m³/h les besoins de la chaudière, qui sont de 90 m³/h. Même l’estimation basse de la capacité du convoyeur, environ 156 m³/h, est supérieure au débit du chargeur. **Les équipements permettent donc l’approvisionnement au rythme nominal prévu.**

> [!METHODE]
> Dans une chaîne d’approvisionnement, comparer les capacités successives et retenir la plus faible. Ici, le chargeur fixe le débit moyen maximal en amont. La cadence de remplissage arrive par godets et la chaudière consomme en continu, d’où l’intérêt d’une réserve intermédiaire.

## Partie 1 — Problématique 3 · Surveillance des départs de feu

Une fonction logique ET renvoie 1 lorsque toutes ses entrées valent 1. L’adresse binaire du détecteur identifie le nœud qui signale l’alarme. Les caméras transmettent leurs images sur Ethernet avec un adressage IPv4. Le masque indique la partie commune aux adresses d’un sous-réseau.

### Q1.15

> [!INDICATION]
> Sur le DT5, comparer la bande infrarouge centrale aux deux bandes latérales. Repérer la condition logique nécessaire au déclenchement de l’alarme.

#### Solution

**Le spectre 2 correspond au feu carboné.** Il présente un maximum vers 4,3 µm, dans la bande du filtre 2, et deux minima vers 4,1 et 4,5 µm, dans les bandes des filtres 1 et 3. Les trois sorties logiques de détection sont à l’état haut, ce qui active l’alarme par la fonction ET. Dans le spectre 1, les trois conditions ne sont pas simultanément satisfaites, et le rayonnement perturbateur ne déclenche pas l’alarme.

> [!PIEGE]
> Un minimum sur la courbe du rayonnement représente une intensité plus faible dans une bande spectrale. La sortie logique correspondante vaut 1 lorsqu’elle reconnaît la condition attendue, y compris lorsque cette condition porte sur un minimum.

### Q1.16

> [!INDICATION]
> Donner au commutateur 1 le poids du bit de rang zéro. Additionner les poids associés aux commutateurs fermés et comparer le résultat aux bornes du DT6.

#### Solution

Les commutateurs 1, 3, 4, 6 et 7 sont sur ON. Dans l’ordre des commutateurs, leurs poids sont 1, 4, 8, 32 et 64.

$$A=1+4+8+32+64$$

$$\boxed{A=109}$$

**L’adresse LON 109 est conforme**, car elle appartient à la plage autorisée, de 5 à 250.

> [!METHODE]
> Avec le bit de poids faible en position 1, le poids de la position $i$ est $2^{i-1}$. Pour vérifier l’addition, on peut lire le mot binaire du commutateur 8 au commutateur 1. On obtient $01101101_2$.

### Q1.17

> [!INDICATION]
> Sur le diagramme des exigences, partir de « Surveiller le stockage biomasse » et suivre la relation de satisfaction jusqu’au bloc matériel.

#### Solution

Le DT7 associe à l’exigence 1.2 « Surveiller le stockage biomasse » une **caméra IP de type dôme**. Son balayage panoramique de 0 à 350° et son zoom optique 18× répondent à l’exigence de visibilité du stockage.

> [!PIEGE]
> Chercher d’abord la zone visée par la question. L’exigence 1.1 concerne le bâtiment d’alimentation automatisée, que le DT7 associe aux caméras fixes.

### Q1.18

> [!INDICATION]
> Comparer les supports raccordés aux deux côtés du convertisseur et identifier le protocole commun.

#### Solution

Le convertisseur fait passer les trames Ethernet entre la **liaison électrique sur paires torsadées (10/100BASE-T)** utilisée en sortie des caméras et la **liaison sur fibre optique (1000BASE-SX)** vers la salle de conduite. Il adapte le signal et le support de transmission.

> [!METHODE]
> L’architecture combine des liaisons cuivre côté caméras et un transport optique vers le poste. Le changement de support se situe au niveau de la transmission Ethernet. Le paramétrage IPv4 et la compression vidéo remplissent d’autres fonctions.

### Q1.19

> [!INDICATION]
> Repérer le début de l’en-tête IPv4 dans la trame Ethernet II. Compter ensuite les octets qui précèdent le champ « Adresse IP source » sur le DT9.

> [!INDICATION]
> Appliquer le masque du sous-réseau aux adresses de la caméra et du poste, puis retrouver l’adresse de la caméra sur le plan du DR2.

#### Solution

Dans la capture, le champ d’adresse IP source suit les 14 octets de l’en-tête Ethernet II et les 12 premiers octets de l’en-tête IPv4. Il commence donc au 27ᵉ octet de la capture, à l’offset hexadécimal `001A`, en l’absence des huit octets de synchronisation. On lit `C8 C8 28 0A`. Les valeurs décimales de ces octets sont 200, 200, 40 et 10. **L’adresse source est donc `200.200.40.10`.**

Le poste de supervision a pour adresse `200.200.40.1/24`. Avec le masque `/24`, soit `255.255.255.0`, la caméra et le poste appartiennent tous deux au réseau `200.200.40.0` et ont des adresses d’hôte différentes. **Le paramétrage IPv4 permet la communication sur ce sous-réseau.**

Le DR2 associe la caméra d’adresse `200.200.40.10` à la **cellule 3**, à entourer.

> [!METHODE]
> Pour convertir un octet hexadécimal à deux chiffres, multiplier la valeur du chiffre de gauche par 16 et ajouter celle du chiffre de droite. Par exemple, `C8` vaut $12\times16+8$, soit 200. Avec un masque `/24`, les trois premiers octets forment le préfixe réseau.

> [!PIEGE]
> Les offsets de la capture commencent à zéro. L’offset `001A` vaut 26 en décimal, ce qui correspond au 27ᵉ octet. Le champ source identifie l’émetteur. Le champ destination indique ici le poste.

### Q1.20

> [!INDICATION]
> Calculer d’abord le nombre de bits d’une image, puis tenir compte du nombre d’images par seconde. Comparer le résultat au mode le plus rapide de la liaison cuivre.

#### Solution

Une image de 640 par 480 pixels avec 24 bits par pixel occupe

$$I=640\times480\times24\ \mathrm{bits}$$

$$I=7\,372\,800\ \mathrm{bits}$$

À 30 images par seconde, le débit vidéo brut est

$$D_{\mathrm{brut}}=I\,f_{\mathrm{images}}$$

$$D_{\mathrm{brut}}=221\,184\,000\ \mathrm{bit/s}$$

$$\boxed{D_{\mathrm{brut}}=221{,}184\ \mathrm{Mbit/s}}$$

La liaison 10/100BASE-T plafonne à 100 Mbit/s. **Le flux brut dépasse cette capacité**, même avant d’ajouter les données nécessaires à son transport.

> [!METHODE]
> Vérifier les unités en multipliant la définition en pixels par image, la profondeur en bits par pixel et la cadence en images par seconde. Pour un débit réseau, un Mbit/s vaut un million de bit/s.

### Q1.21

> [!INDICATION]
> Former le quotient du débit avant compression par le débit après compression, en les exprimant dans la même unité.

#### Solution

Le rapport de compression au débit comprimé maximal de 6 Mbit/s est

$$C=\frac{D_{\mathrm{brut}}}{D_{\mathrm{comprimé,max}}}$$

$$C=\frac{221{,}184}{6}$$

$$\boxed{C\approx37}$$

Au débit maximal indiqué, le flux H.264 représente environ un trente-septième du débit brut.

> [!PIEGE]
> Un facteur 37 signifie que le débit est divisé par 37. Si l’on choisit une expression en pourcentage, la baisse du débit est d’environ 97,3 %.

### Q1.22

> [!INDICATION]
> Reconstituer la chronologie de l’événement. Distinguer le trajet de l’alarme et le trajet des images, puis préciser le rôle du personnel.

#### Solution

Le détecteur infrarouge reconnaît la signature d’un feu carboné et produit une alarme. Le réseau LON transmet cette alarme à la salle de conduite, où l’adresse 109 identifie le détecteur. L’opérateur visualise la zone signalée et peut zoomer pour examiner le foyer. Le flux de la caméra IP, comprimé en H.264, rejoint le poste de supervision via Ethernet sur cuivre puis sur fibre optique. Après confirmation par un agent sur place, l’arrosage est déclenché manuellement.

> [!METHODE]
> Une chaîne d’information relie ici l’acquisition par le détecteur, le traitement qui décide de l’alarme et la transmission au poste. La vidéo apporte une information complémentaire et la confirmation sur place précède l’action manuelle.

## Partie 2 — Structure porteuse du groupe turbo-alternateur

Une charge surfacique s’exprime en force par unité de surface. Sur une bande de largeur donnée, elle devient une charge par unité de longueur. Pour la fondation, la division de la force verticale par la surface donne une pression moyenne. La présence d’un moment impose de vérifier la pression maximale.

### Q2.1

> [!INDICATION]
> Relier la rotation du turbo-alternateur à l’excitation de la table. Rechercher dans le DT10 deux façons d’agir sur l’amplitude ou la transmission des vibrations.

#### Solution

La rotation du groupe turbo-alternateur (GTA) impose des sollicitations périodiques. L’amplitude peut devenir importante si leur fréquence est proche d’une fréquence propre de la structure. **La masse de la table en béton armé permet de décaler les fréquences propres** et de réduire le risque de résonance. **Les boîtes à ressorts intercalées entre la table et les têtes des poteaux jouent le rôle d’étouffeurs de vibration (absorbeurs dynamiques) et assurent une isolation vibratoire**, ce qui limite la transmission aux poteaux dans les conditions de fonctionnement prévues.

> [!METHODE]
> Dans un modèle simple à un degré de liberté, la fréquence propre dépend de la masse et de la raideur. À raideur inchangée, augmenter la masse abaisse cette fréquence. Les ressorts modifient la souplesse de l’appui et leur choix doit tenir compte de la fréquence à laquelle la machine excite la structure.

### Q2.2

> [!INDICATION]
> Reprendre la profondeur de la zone déjà hachurée sur le DR3. Partager les deux travées longitudinales à mi-longueur pour trouver les limites des zones voisines.

#### Solution

Sur la vue en plan, délimiter la bande inférieure par un trait parallèle au grand côté de la dalle, à **2,25 m du bord inférieur**. Prendre l’abscisse $x$ depuis le bord gauche. Tracer les deux limites transversales à mi-longueur des travées de 6,00 m et de 4,50 m. Elles se trouvent à $x=3{,}00\ \mathrm{m}$ et $x=8{,}25\ \mathrm{m}$.

| Poteau | Bande à hachurer sur le DR3 | Cotes |
| --- | --- | --- |
| **P1** | En bleu, du bord gauche à la première limite | **3,00 m × 2,25 m** |
| **P2** | En vert, entre les deux limites | **5,25 m × 2,25 m** |
| P3 | Zone fournie, de la seconde limite au bord droit | 2,25 m × 2,25 m |

La zone de P2 couvre 3,00 m en longueur côté turbine et 2,25 m côté alternateur.

> [!METHODE]
> Repérer d’abord les bords de la bande étudiée, puis les limites longitudinales de reprise. Les longueurs des trois rectangles s’additionnent à la longueur totale de la dalle, 10,50 m. La largeur de la bande est la moitié de la largeur totale de 4,50 m.

### Q2.3

> [!INDICATION]
> Transformer la charge par mètre carré en charge par mètre de poutre en utilisant la largeur de la demi-dalle. Lire ensuite les variations de l’effort tranchant aux nœuds.

#### Solution

Pour une bande de largeur $b$, la charge linéique $q_\ell$ se déduit de la charge surfacique $q_s$ par

$$q_\ell=q_s b$$

Ici, la largeur chargée vaut 2,25 m. Pour la travée P1–P2 sous la turbine et la travée P2–P3 sous l’alternateur, on obtient

$q_{\ell,12}=48{,}6\times2{,}25\ \mathrm{kN/m}$

$\boxed{q_{\ell,12}=109{,}35\ \mathrm{kN/m}}$

$q_{\ell,23}=77{,}3\times2{,}25\ \mathrm{kN/m}$

$\boxed{q_{\ell,23}\approx173{,}9\ \mathrm{kN/m}}$

Le diagramme des efforts tranchants du DT11 donne les réactions d’appui par les modules des sauts. Les sauts aux extrémités N1 et N3 valent 247,2 kN et 283,5 kN. En N2, l’effort tranchant passe de +408,9 kN à −499,0 kN.

$$R_{P2}=\lvert-499{,}0-408{,}9\rvert\ \mathrm{kN}$$

Les réactions verticales vers le haut valent donc **247,2 kN en P1, 907,9 kN en P2 et 283,5 kN en P3**.

> [!METHODE]
> Une charge répartie fait varier l’effort tranchant le long de la travée. Une force ponctuelle se lit comme un saut du diagramme. En P2, les valeurs de part et d’autre sont de signes opposés, donc le module du saut est la somme de leurs modules. Pour contrôler les lectures, la somme des réactions, 1 438,6 kN, coïncide à l’arrondi près avec la charge totale sur les deux travées.

### Q2.4

> [!INDICATION]
> Calculer le volume de béton à partir de la section et de toute la hauteur donnée sur le DT11. Utiliser ensuite le poids volumique.

#### Solution

Le poteau a une section carrée de 0,70 m de côté. La hauteur en béton vaut 4,60 m, en comptant les 4,30 m et les 0,30 m figurés au DT11.

$$\mathcal{V}_{P2}=0{,}70\times0{,}70\times(4{,}30+0{,}30)\ \mathrm{m^3}$$

$$P_{P2}=\gamma_{\mathrm{béton}}\mathcal{V}_{P2}$$

$P_{P2}=25\times0{,}70\times0{,}70\times4{,}60\ \mathrm{kN}$

$\boxed{P_{P2}=56{,}35\ \mathrm{kN}}$

> [!PIEGE]
> Le poids volumique est fourni en kN/m³. Il inclut déjà l’effet de la pesanteur. Une multiplication par le volume donne directement un poids en kN.

### Q2.5

> [!INDICATION]
> Isoler le poteau. Ajouter les forces verticales et repérer le bras de levier de la force horizontale par rapport à l’encastrement.

#### Solution

La charge verticale transmise à la fondation inclut la charge de tête imposée de 910 kN et le poids du poteau.

$$V_{\mathrm{fond}}=(910+56{,}35)\ \mathrm{kN}$$

$$\boxed{V_{\mathrm{fond}}\approx966{,}4\ \mathrm{kN}}$$

La force horizontale imposée en tête est intégralement transmise à l’encastrement.

$$\boxed{H_{\mathrm{fond}}=136\ \mathrm{kN}}$$

Dans le modèle, les charges verticales sont centrées sur le poteau. Le moment en pied provient de la force horizontale appliquée avec un bras de levier de 4,60 m.

$$M_{\mathrm{fond}}=H_{\mathrm{fond}}h$$

$M_{\mathrm{fond}}=136\times4{,}60\ \mathrm{kN}\cdot\mathrm{m}$

$\boxed{M_{\mathrm{fond}}=625{,}6\ \mathrm{kN}\cdot\mathrm{m}}$

> [!METHODE]
> Le poids propre et l’effort vertical de tête suivent l’axe du poteau dans le schéma étudié. Leur bras de levier par rapport au centre de la section d’encastrement est nul. Les charges de tête de cette étude sont celles imposées par l’énoncé pour l’étude sous charges totales.

### Q2.6

> [!INDICATION]
> Supposer la charge verticale centrée. Diviser la charge totale donnée pour la semelle par son aire et comparer la pression à la portance du sol.

#### Solution

La semelle de 3 m × 3 m a une aire de 9 m². Sous la charge verticale centrée pondérée de 1 130 kN donnée dans l’énoncé, la pression uniforme est

$$\sigma=\frac{N}{S}$$

$$\sigma=\frac{1\,130}{9}\ \mathrm{kN/m^2}$$

$$\boxed{\sigma\approx0{,}126\ \mathrm{MPa}}$$

Cette valeur est inférieure à la portance de 0,15 MPa. **La semelle de 3 m × 3 m suffit donc pour la charge verticale centrée seule.**

> [!METHODE]
> Un kN/m² vaut un kPa et 1 000 kPa valent 1 MPa. L’effort total prescrit comprend déjà le poids propre de la semelle. La pression moyenne ainsi obtenue sert de critère tant que la pression est supposée uniforme.

### Q2.7

> [!INDICATION]
> Sur les deux schémas du DT11, le moment rend la pression non uniforme. Quelle valeur de chaque diagramme faut-il comparer à la portance ?

#### Solution

Le moment d’encastrement déséquilibre la répartition des pressions sous la semelle. On compare la contrainte maximale lue sur chaque diagramme du DT11 à la portance admissible de 0,15 MPa.

| Semelle | Contrainte maximale au sol | Vérification |
| --- | --- | --- |
| 3 m × 3 m | 0,264 MPa | Supérieure au seuil |
| 4 m × 4 m | 0,133 MPa | Inférieure au seuil |

**Il faut choisir la semelle de 4 m × 4 m.**

> [!METHODE]
> Un moment accroît la pression vers un bord et la réduit vers l’autre. Le diagramme de la semelle de 3 m × 3 m montre un décollement partiel. Pour la semelle de 4 m × 4 m, la contrainte minimale reste positive, à 0,02 MPa. Dans les deux cas, le critère de portance se vérifie au point le plus comprimé.

### Q2.8

> [!INDICATION]
> Organiser la conclusion de la source des vibrations jusqu’au sol en passant par la table, les appuis et la fondation.

#### Solution

La rotation du GTA génère des vibrations qui peuvent amplifier les oscillations de la structure porteuse. Une table massive en béton armé permet de décaler ses fréquences propres. Les boîtes à ressorts limitent la transmission des vibrations aux poteaux. Dans le modèle de calcul, l’effort horizontal de tête crée un moment en pied, ce qui concentre la pression vers un bord de la semelle. **La semelle de 4 m × 4 m permet de respecter la portance sous les charges combinées étudiées.**

> [!METHODE]
> Distinguer la réponse vibratoire, traitée par la table et ses appuis, de la vérification de la fondation, conduite avec les actions retenues par le prescripteur. Le choix final combine ces deux vérifications.

## Bilan

La centrale produit simultanément chaleur et électricité avec un rendement calculé de 84,4 %. Aux puissances utiles du DR1, elle requiert environ 4,37 MW de combustible de moins que les deux filières séparées. Le chargeur et le convoyeur satisfont le besoin nominal de la chaudière. La détection infrarouge et la vidéosurveillance permettent de localiser puis de vérifier un départ de feu. Pour le GTA, la semelle de 4 m × 4 m vérifie le critère de portance avec la répartition de pression sous charges combinées.

- **Bilans et rendements.** Comparer les entrées de combustible à productions utiles égales. Dans un bilan par pertes, rapporter tous les termes à la même puissance de référence (Q1.6 à Q1.8).
- **Cinématique et débit.** Convertir les tours par minute en radians par seconde et la section balayée en volume par unité de temps. Comparer le débit de chaque équipement au besoin aval (Q1.10 à Q1.14).
- **Chaîne d’information.** Lire la condition de déclenchement, décoder l’identifiant, puis vérifier l’adresse de l’émetteur et son sous-réseau. Évaluer le débit brut avant de juger la capacité du support ou l’effet de la compression (Q1.15 à Q1.22).
- **Structure et fondations.** Passer d’une charge surfacique à une charge linéique par la largeur reprise. Lire une réaction dans le saut d’effort tranchant. Comparer au sol la pression maximale lorsque la charge et le moment se combinent (Q2.2 à Q2.7).

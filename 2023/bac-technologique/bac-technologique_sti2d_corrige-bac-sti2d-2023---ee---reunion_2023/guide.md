# Bac technologique STI2D — Le Trambus du Pays Basque · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/09cf2218f59ae4a7ead262ff5996c74a6351c1ee#diff-875dba8a721da0f0247c2fabcb5d38d3ec5d455cf13a76b4b550b7d19ac41610) |

## Présentation du sujet

Le **Trambus du Pays Basque** relie Bayonne, Anglet et Biarritz par deux lignes de bus électriques. Peut-il réduire la circulation automobile et assurer tous les trajets du vendredi avec les seules batteries qui tiennent sur le toit ?

L’épreuve de 4 h comprend une partie commune de 2 h 30 (12 points) et une partie spécifique **Énergies et environnement** de 1 h 30 (8 points). La première étudie les besoins de mobilité, les émissions, les coûts et les conditions d’exploitation. La seconde vérifie la puissance de traction, l’effet du freinage sur l’autonomie et les caractéristiques de la station de recharge.

**Organisation du travail.** Les deux parties sont indépendantes et se rédigent sur des copies séparées. Les lectures de cartes et de courbes des parties 1 à 3, puis le tableau des phases en QB.3, sont de bons points de départ. Prévoir du temps pour les deux bilans d’autonomie, en Q4.7 et QB.10. Leur difficulté tient à l’ordre des opérations entre deux terminus. Garder quelques minutes pour vérifier les unités et les reports sur les documents réponses, tous à rendre.

**Repère pour les calculs.** Un trajet va d’un terminus à l’autre. Un aller-retour comprend deux trajets. Le « biberonnage » désigne la recharge partielle au terminus entre deux trajets.

**Repérage des questions.** Le PDF fourni est la correction de la session 2022 (code 22-2D2IDEEME2C). Les réponses ci-dessous suivent ses repères. L’énoncé de La Réunion 2023 (code 23-2D2IDEELR1) porte sur le même cas d’étude. Il donne les repères QA.1 et QB.1 pour les travaux du DRS1 et du DRS2. Le tableau indique les différences entre les deux documents.

| Travail | Énoncé Réunion 2023 | Présent corrigé |
|---|---|---|
| Poids de la borne | Q5.2 | Q5.3 |
| Bras de levier | Q5.3 | Q5.4 |
| Liaison avec le sol | Q5.4 | Q5.5 |
| Réseau embarqué | Seul le plan DT7 est fourni | Q6.1 à Q6.4 |
| Synthèse sur le développement durable | Q6.1 | Q7.1 |

## Partie commune — Le Trambus du Pays Basque

L’étude porte sur l’intérêt du projet pour l’agglomération et sur les moyens techniques nécessaires au service quotidien.

## Partie 1 — Le Trambus est-il pertinent d’un point de vue sociétal ?

L’étude de mobilité de 2015 fournit trois informations différentes. Le texte décrit une évolution possible, les graphiques mesurent la fréquentation estivale et la carte localise les flux de véhicules. Chaque information permet de justifier un choix d’aménagement.

### Q1.1

> [!INDICATION]
> Séparer ce qui risque de se produire sans intervention de ce que les élus cherchent à obtenir. Chercher un phénomène durable et un pic saisonnier dans le DT1.

#### Solution

Sans nouvelle offre de transport, le DT1 prévoit **30 % de voitures supplémentaires en dix ans**. Les voies risquent de saturer, en particulier l’été lorsque la population présente augmente fortement.

Le Trambus doit limiter les embouteillages, le bruit et la pollution. Il doit offrir une **alternative fiable et à coût maîtrisé**, même aux heures de pointe et en haute saison, et favoriser la complémentarité du bus, du vélo et de la marche.

Le passage d’une partie des déplacements en voiture vers le bus constitue un **report modal**. Un même usager peut ainsi conserver sa voiture pour rejoindre un parc relais et poursuivre son déplacement en bus.

### Q1.2

> [!INDICATION]
> Pour mesurer la hausse, choisir d’abord la population de référence. Sur le diagramme circulaire, vérifier qui sont les personnes interrogées et quel déplacement est étudié.

#### Solution

Pendant la première quinzaine d’août, le DT1 recense 365 274 personnes dans l’agglomération contre 160 000 hors saison. L’augmentation et son taux valent

$$
\begin{aligned}
\Delta N &= N_{\text{août}}-N_{\text{hors saison}} \\
&= 365\,274-160\,000 \\
&= \boxed{205\,274\ \text{personnes}} \\
t &= \frac{\Delta N}{N_{\text{hors saison}}} \\
&\approx \boxed{128{,}3\,\%}
\end{aligned}
$$

D’après le DT1, **81 % des touristes viennent en voiture**. C’est le mode d’arrivée majoritaire.

> [!PIEGE]
> Le rapport entre les deux populations donne environ 2,28. La population estivale représente donc 228 % de l’effectif habituel, ce qui correspond à une hausse de 128 %. Les 81 % concernent les touristes à leur arrivée dans l’agglomération.

### Q1.3

> [!INDICATION]
> Comparer l’épaisseur des flèches du DT1 aux symboles des trois parcs déjà entourés sur le DR1.

> [!INDICATION]
> Suivre l’axe principal encore sans parc jusqu’à sa rencontre avec le tracé rouge du transport en commun.

#### Solution

Sur le DR1, je place le quatrième parc **à l’entrée sud-ouest de l’agglomération, près de la gare de Biarritz**, sur l’axe venant de Saint-Jean-de-Luz par Guéthary et Bidart. Le DT1 y indique le flux le plus important, de l’ordre de **30 000 véhicules par jour**.

Les trois parcs entourés sur le DR1 desservent des flux d’environ 15 000 véhicules par jour chacun. Tarnos Mairie capte les arrivées du nord, Navarre celles du nord-est et Harguin celles du sud, près de Bassussarry. Le quatrième permet aux automobilistes du sud-ouest de rejoindre le Trambus avant de traverser le centre.

Pour le report, entourer le secteur où la ligne rouge rejoint « Biarritz gare », au sud de « Biarritz mairie ». Le site proposé réunit deux conditions utiles, l’accès depuis l’axe routier fréquenté et une correspondance directe avec le transport collectif. La carte ne permet pas de choisir une parcelle précise.

### Q1.4

> [!INDICATION]
> Relier un constat chiffré à un changement concret dans le déplacement d’un habitant ou d’un visiteur.

#### Solution

**Le projet est pertinent sur le plan sociétal.** Alors que la population fait plus que doubler début août et que la voiture domine les arrivées, les parcs relais donnent aux usagers la possibilité de terminer leur trajet en bus. Ce report peut réduire l’encombrement des centres et les nuisances subies par les riverains.

Le bénéfice dépend de la fréquentation du service. Une desserte régulière, y compris aux heures de pointe, rend cette correspondance intéressante pour l’usager.

## Partie 2 — Le Trambus en agglomération est-il pertinent d’un point de vue écologique ?

**Rappel de cours.** Une analyse du cycle de vie comptabilise les émissions de la fabrication à la fin de vie, en incluant l’utilisation du véhicule. Le DT2 exprime le total moyen par kilomètre en grammes d’équivalent CO₂ (CO₂e). Pour comparer deux motorisations, il faut leur faire parcourir la même distance.

### Q2.1

> [!INDICATION]
> Repérer la distance journalière de référence et compter tous les jours de la durée de vie fixée.

#### Solution

Avec 200 km par jour pendant douze années de 365 jours, la distance parcourue par un bus est

$$
\begin{aligned}
D &= d_{\text{jour}}\times n_{\text{jours par an}}\times n_{\text{années}} \\
&= 200\times365\times12\ \mathrm{km} \\
&= \boxed{876\,000\ \mathrm{km}}
\end{aligned}
$$

Le calcul intermédiaire donne 73 000 km par an. La convention de 365 jours s’applique à chacune des douze années.

### Q2.2

> [!INDICATION]
> Chercher la colonne « VTH Diesel » du DT2. Déterminer l’unité obtenue en multipliant sa valeur par le kilométrage.

> [!INDICATION]
> Utiliser le nombre de grammes dans une tonne pour effectuer une seule conversion.

#### Solution

Pour le diesel, le DT2 donne **1 544 g CO₂e par kilomètre**. En notant $f_{\text{D}}$ ce facteur en grammes par kilomètre, la masse en tonnes vaut

$$
\begin{aligned}
M_{\text{D}} &= \frac{f_{\text{D}}D}{10^6} \\
&= \frac{1\,544\times876\,000}{10^6}\ \mathrm{t\ CO_2e} \\
&\approx \boxed{1\,352{,}5\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

On peut contrôler l’ordre de grandeur en passant par les kilogrammes. Le bus émet en moyenne un peu plus de 1,5 kg CO₂e par kilomètre. Sur presque un million de kilomètres, le résultat doit dépasser un million de kilogrammes.

> [!METHODE]
> Une tonne contient mille kilogrammes et chaque kilogramme contient mille grammes. Le facteur de conversion de grammes en tonnes est donc un millionième.

### Q2.3

> [!INDICATION]
> Le sigle VEB identifie le véhicule électrique à batteries. Conserver la distance et l’unité finale de la question précédente.

#### Solution

Pour le véhicule électrique à batteries (VEB), le DT2 donne **244 g CO₂e par kilomètre**. Sur la même durée de vie,

$$
\begin{aligned}
M_{\text{VEB}} &= \frac{f_{\text{VEB}}D}{10^6} \\
&= \frac{244\times876\,000}{10^6}\ \mathrm{t\ CO_2e} \\
&\approx \boxed{213{,}7\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

La colonne du VEB intègre déjà les différentes étapes de son cycle de vie. Ajouter séparément les émissions de fabrication des batteries les compterait deux fois.

### Q2.4

> [!INDICATION]
> Écrire la différence de façon à obtenir un gain positif quand le remplacement du diesel réduit les émissions. On peut soustraire les facteurs avant de multiplier par la distance.

#### Solution

Pour un bus remplacé, la masse d’émissions évitées sur douze ans est

$$
\begin{aligned}
\Delta M &= \frac{(f_{\text{D}}-f_{\text{VEB}})D}{10^6} \\
&= \frac{(1\,544-244)\times876\,000}{10^6}\ \mathrm{t\ CO_2e} \\
&= \boxed{1\,138{,}8\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

Le passage à l’électrique évite donc environ **1 139 tonnes de CO₂e par bus**. L’économie de 1 300 g CO₂e par kilomètre représente environ **84 %** des 1 544 g CO₂e par kilomètre du diesel.

Rapporté au diesel pris comme référence, ce gain représente

$$
\begin{aligned}
r &= \frac{f_{\text{D}}-f_{\text{VEB}}}{f_{\text{D}}} \\
&\approx 84{,}2\,\%
\end{aligned}
$$

Comme les deux bus parcourent la même distance, celle-ci se simplifie dans le rapport.

### Q2.5

> [!INDICATION]
> Distinguer ce qu’un riverain subit au passage d’un bus et ce que mesure le graphique de cycle de vie.

#### Solution

En circulation, le VEB ne rejette pas de CO₂ à l’échappement. Sa motorisation est plus silencieuse et améliore le confort. La baisse des nuisances sonores et de la pollution locale réduit aussi les coûts associés pour la collectivité.

**Le choix électrique est écologiquement pertinent** dans les conditions du DT2. Même en intégrant la fabrication et la fourniture d’électricité, le bilan sur douze ans est inférieur d’environ 84 % à celui du diesel.

> [!PIEGE]
> L’absence de combustion à bord permet de conclure sur les rejets directs. Le cycle de vie entraîne tout de même des émissions, notamment parce qu’il faut fabriquer le véhicule et produire l’électricité.

## Partie 3 — Le Trambus est-il la meilleure solution d’un point de vue économique ?

Le DR2 donne un coût pour la collectivité par voyageur en fonction de la fréquentation quotidienne. Une comparaison valable impose de lire les deux courbes à la même abscisse.

### Q3.1

> [!INDICATION]
> Observer l’unité de l’axe horizontal du DR2, puis convertir la prévision annuelle en fréquentation moyenne. Pour placer le point, repérer les deux graduations qui l’encadrent.

#### Solution

Avec huit millions de voyageurs par an, la moyenne quotidienne est

$$
\begin{aligned}
N_{\text{jour}} &= \frac{N_{\text{an}}}{365} \\
&= \frac{8\,000\,000}{365} \\
&\approx \boxed{21\,918\ \text{voyageurs par jour}}
\end{aligned}
$$

Sur le DR2, placer cette abscisse entre 18 000 et 36 000, à un peu plus d’un cinquième de l’intervalle depuis 18 000.

On divise l’écart à la première graduation par la largeur de l’intervalle.

$$
\begin{aligned}
p &= \frac{21\,918-18\,000}{36\,000-18\,000} \\
&\approx 0{,}218
\end{aligned}
$$

La verticale se trace donc nettement plus près de 18 000 que du milieu du segment.

### Q3.2

> [!INDICATION]
> Tracer une verticale depuis la fréquentation obtenue. Projeter horizontalement les deux points d’intersection sur l’axe des coûts, puis vérifier la légende.

#### Solution

À l’abscisse 21 918, la verticale coupe la courbe orange du **tramway vers 3,40 € par voyageur** et la courbe bleue du **Trambus vers 2,90 € par voyageur**. Ce sont des lectures approchées du DR2.

L’axe vertical est gradué de 0,50 € en 0,50 €. La première intersection se situe juste en dessous de 3,50 €, la seconde juste en dessous de 3 €. Ces valeurs représentent le coût supporté par l’agglomération. Le prix du ticket payé par l’usager ne figure pas sur ce graphique.

### Q3.3

> [!INDICATION]
> Exprimer la différence de coût par voyageur. Préciser pour quelle fréquentation la conclusion est valable.

#### Solution

Pour l’agglomération, l’économie par voyageur, exprimée en euros, vaut

$$
\begin{aligned}
\Delta c &= c_{\text{tramway}}-c_{\text{Trambus}} \\
&\approx 3{,}40-2{,}90 \\
&\approx \boxed{0{,}50}
\end{aligned}
$$

À la fréquentation prévue, **le Trambus coûte environ 0,50 € de moins par voyageur que le tramway**.

Les courbes se rapprochent quand la fréquentation augmente. On ne peut donc pas appliquer la même économie unitaire à toutes les fréquentations du graphique.

## Partie 4 — Les apports d’énergie électrique sont-ils suffisants pour que les véhicules puissent effectuer les trajets aller-retour quotidiens ?

La ligne T2 relie Bayonne Marrac à Tarnos Garròs. Les huit bus partent le matin avec leurs batteries chargées au dépôt. On dimensionne d’abord le stockage pour une journée sans recharge, puis on suit l’énergie à bord lorsqu’une borne intervient à chaque terminus.

**Rappel de cours.** Une puissance indique la quantité d’énergie transférée par unité de temps. À puissance constante, l’énergie en kWh s’obtient en multipliant la puissance en kW par la durée en heures. Pour une consommation donnée en kWh par kilomètre, le multiplicateur est une distance en kilomètres.

### Q4.1

> [!INDICATION]
> Dans le DT4, utiliser la colonne du vendredi et convertir la durée de chaque plage en minutes.

> [!INDICATION]
> Compter les départs depuis un seul terminus. Attribuer chaque changement d’horaire à la plage qui commence.

#### Solution

Pour un intervalle régulier, on divise la durée de la plage par le temps entre deux départs. Le vendredi, le DT4 donne le décompte suivant depuis un terminus.

| Plage | Durée (min) | Intervalle (min) | Départs |
|---|---:|---:|---:|
| 6 h à 7 h | 60 | 20 | 3 |
| 7 h à 19 h | 720 | 15 | 48 |
| 19 h à minuit | 300 | 30 | 10 |

On ne compte pas de départ à minuit. À chaque aller correspond un retour.

$$
\begin{aligned}
N_{\text{AR}} &= 3+48+10 \\
&= \boxed{61}
\end{aligned}
$$

L’ensemble des véhicules assure donc **61 allers-retours le vendredi**.

De 6 h à 7 h, les bus partent à 6 h, 6 h 20 et 6 h 40. Le départ de 7 h est le premier de la plage suivante. Le même raisonnement s’applique au changement de cadence de 19 h.

> [!PIEGE]
> Les départs de l’autre terminus correspondent aux retours. Additionner les deux sens donnerait le nombre de trajets simples.

### Q4.2

> [!INDICATION]
> Répartir le service entre huit bus. Dimensionner la journée du bus qui fait le plus de trajets, puis tenir compte des deux sens de circulation.

#### Solution

Le nombre moyen d’allers-retours par véhicule vaut

$$
\begin{aligned}
\overline n &= \frac{N_{\text{AR}}}{N_{\text{bus}}} \\
&= \frac{61}{8} \\
&= 7{,}625
\end{aligned}
$$

L’arrondi supérieur fixe la journée de référence à **8 allers-retours par bus**, soit 16 trajets de 13,3 km. La distance quotidienne atteint environ **213 km**.

$$
\begin{aligned}
d_{\text{jour}} &= 2n\,d_{\text{trajet}} \\
&= 2\times8\times13{,}3\ \mathrm{km} \\
&= \boxed{212{,}8\ \mathrm{km}}
\end{aligned}
$$

Une répartition possible des 61 allers-retours affecte huit rotations à cinq bus et sept aux trois autres. Pour le bilan énergétique, l’énoncé impose ensuite une distance simplifiée de 200 km.

### Q4.3

> [!INDICATION]
> Lire dans le DT5 la colonne qui cumule forte chaleur et pleine charge. Reprendre la distance arrondie imposée après Q4.2.

#### Solution

À pleine charge et au-dessus de 35 °C, le DT5 indique 3,7 kWh par kilomètre. Pour les 200 km retenus dans la suite de l’étude, le besoin sans recharge est

$$
\begin{aligned}
E_{\text{jour}} &= c\,d \\
&= 3{,}7\times200\ \mathrm{kWh} \\
&= \boxed{740\ \mathrm{kWh}}
\end{aligned}
$$

Les kilomètres se simplifient dans le produit. Le résultat est une énergie à fournir sur toute la journée, indépendamment de la vitesse à laquelle elle sera délivrée.

### Q4.4

> [!INDICATION]
> Diviser le besoin journalier par l’énergie d’une batterie. Vérifier si la partie entière suffirait à couvrir la journée.

#### Solution

Chaque batterie stocke 50 kWh. Le rapport du besoin à l’énergie unitaire vaut

$$
\begin{aligned}
\frac{E_{\text{jour}}}{E_{\text{unitaire}}} &= \frac{740}{50} \\
&= 14{,}8
\end{aligned}
$$

Il faut donc **15 batteries**, qui stockeraient 750 kWh.

Quatorze batteries ne fourniraient que 700 kWh. Il manquerait 40 kWh, ce qui impose d’ajouter une batterie complète.

### Q4.5

> [!INDICATION]
> Comparer le gabarit d’une batterie à la zone 5 du DT6 en gardant la même échelle. Les batteries doivent se trouver dans un seul plan.

> [!INDICATION]
> Vérifier qu’une batterie supplémentaire ne tient pas dans la surface restante. Comparer ensuite l’énergie embarquée au besoin journalier.

#### Solution

Sur la vue de dessus du DT6, le grand côté du gabarit occupe la largeur utile de la zone 5. On peut juxtaposer **trois batteries au maximum** le long du bus. La zone représente un peu plus de trois fois l’aire d’un gabarit et moins de quatre fois. Une quatrième batterie ne peut donc pas y tenir.

$$
\begin{aligned}
E_{\max} &= n_{\max} E_{\text{unitaire}} \\
&= 3\times50\ \mathrm{kWh} \\
&= \boxed{150\ \mathrm{kWh}}
\end{aligned}
$$

Les 15 batteries nécessaires pour rouler sans recharge ne tiennent pas sur le toit. **Il faut recharger en cours de journée**, d’où le biberonnage aux terminus.

La comparaison se fait directement sur le dessin, car le constructeur a placé la vue du toit et le gabarit à la même échelle. Les zones de refroidissement et celle du pantographe restent occupées. On ne peut donc utiliser que le rectangle blanc repéré 5.

> [!METHODE]
> Pour prouver un maximum, décrire une disposition réalisable puis expliquer pourquoi l’élément suivant ne tient plus. Le seul calcul du besoin énergétique ne suffit pas à établir la faisabilité géométrique.

### Q4.6

> [!INDICATION]
> Écrire la durée de l’arrêt en fraction d’heure, puis utiliser la puissance de la borne rapide du DT3.

> [!INDICATION]
> Pour mesurer le prélèvement net sur les batteries, reprendre la consommation par trajet indiquée juste avant la question.

#### Solution

À puissance constante pendant cinq minutes, la borne apporte

$$
\begin{aligned}
E_{\text{recharge}} &= P_{\text{borne}}\,\Delta t \\
&= 500\times\frac{5}{60}\ \mathrm{kWh} \\
&\approx \boxed{41{,}7\ \mathrm{kWh}}
\end{aligned}
$$

Un trajet exige 47 kWh. **La recharge laisse un déficit d’environ 5,3 kWh** par trajet suivi d’un arrêt.

La recharge compense près de 89 % de la consommation d’un trajet. Le complément est prélevé sur la réserve constituée la nuit. Pour le calcul suivant, on peut conserver la valeur exacte de la recharge, soit $125/3$ kWh.

> [!PIEGE]
> Les 47 kWh sont une nouvelle donnée par trajet. Les 740 kWh précédents provenaient d’une estimation sur une distance journalière arrondie. Les deux modèles ne donnent pas nécessairement le même total.

### Q4.7

> [!INDICATION]
> Dessiner les deux premiers trajets en séparant les instants « départ », « arrivée » et « fin de recharge ». À quel instant le stock est-il le plus bas ?

> [!INDICATION]
> Pour la dernière arrivée, compter les trajets déjà effectués et les arrêts de recharge déjà terminés. Traiter à part l’arrêt qui vient ensuite.

#### Solution

Le véhicule part avec 150 kWh. À la fin du seizième trajet, il n’a bénéficié que de quinze recharges. En gardant la valeur non arrondie de Q4.6, le stock à cette dernière arrivée vaut

$$
\begin{aligned}
E_{\text{arrivée}} &= E_0-16E_{\text{trajet}}+15E_{\text{recharge}} \\
&= \left(150-16\times47+15\times\frac{125}{3}\right)\mathrm{kWh} \\
&= \boxed{23\ \mathrm{kWh}}
\end{aligned}
$$

Après la dernière recharge au terminus, il reste

$$
\begin{aligned}
E_{\text{fin}} &= E_{\text{arrivée}}+E_{\text{recharge}} \\
&= \left(23+\frac{125}{3}\right)\mathrm{kWh} \\
&\approx \boxed{64{,}7\ \mathrm{kWh}}
\end{aligned}
$$

Avec l’arrondi de 41,7 kWh à chaque recharge, les seize trajets, recharges comprises, prélèvent 84,8 kWh sur la réserve initiale. On retrouve alors **23,5 kWh avant** et **65,2 kWh après** le dernier biberonnage.

La chronologie se vérifie sur les premiers trajets. Les valeurs du tableau sont arrondies seulement à l’affichage.

| Trajet | Départ (kWh) | Arrivée avant recharge (kWh) | Après recharge (kWh) |
|---|---:|---:|---:|
| 1 | 150,0 | 103,0 | 144,7 |
| 2 | 144,7 | 97,7 | 139,3 |
| 15 | 75,3 | 28,3 | 70,0 |
| 16 | 70,0 | 23,0 | 64,7 |

Un arrondi de 0,033 kWh par recharge se traduit par un écart de 0,5 kWh après quinze arrêts.

> [!METHODE]
> Pour le trajet de rang $n$, l’énergie disponible au départ est le stock initial diminué des déficits des $n-1$ trajets précédents. Pour tester si le bus peut atteindre la borne, soustraire à ce stock le coût entier du trajet.

### Q4.8

> [!INDICATION]
> Comparer les stocks aux arrivées successives. Choisir celui qui permet de vérifier toutes les autres arrivées en même temps.

#### Solution

Chaque recharge apporte moins d’énergie qu’un trajet n’en consomme. Les stocks à l’arrivée diminuent donc d’un terminus au suivant. Le minimum, atteint à la seizième arrivée, reste positif avec **23 kWh**. **Les huit allers-retours sont réalisables** avec les recharges prévues.

On peut aussi se placer au départ du dernier trajet. Les batteries contiennent encore 70 kWh et doivent en fournir 47. La dernière recharge n’intervient donc pas dans la preuve de faisabilité.

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

**Rappel de cours.** Le poids s’applique au centre de gravité et sa direction est verticale. Son effet de rotation autour du point de fixation dépend de la distance perpendiculaire entre ce point et la droite d’action du poids. Le DR3 emploie une échelle pour les longueurs et une autre pour la représentation de la force.

### Q5.1

> [!INDICATION]
> Projeter chaque point proposé sur l’axe horizontal. S’aider de l’abscisse connue de la fixation pour placer celle du centre de gravité.

#### Solution

Sur le DR3 annoté, on lit une abscisse de 1 830 mm et une ordonnée de 2 050 mm. L’intersection des deux lignes de projection désigne **le point $G_1$ comme centre de gravité de la borne**. L’ordonnée de 2 090 mm indiquée dans l’énoncé de 2023 conduit au même choix.

L’abscisse de la fixation est de 2 500 mm. Le centre de gravité se projette à environ 73 % du segment $OA$ en partant de l’origine. Les points $G_2$ et $G_3$ se projettent beaucoup plus près de l’origine, ce qui suffit pour les écarter.

### Q5.3

> [!INDICATION]
> Additionner les masses des constituants de la borne, puis appliquer la relation entre la masse et le poids.

> [!INDICATION]
> Pour représenter une force sur le DR3, déterminer son point d’application, sa direction, son sens et la longueur de la flèche correspondant à l’échelle des efforts.

#### Solution

L’enveloppe de 144 kg et les éléments internes de 120 kg donnent une masse totale de 264 kg. Le poids vaut

$$
\begin{aligned}
P &= (m_{\text{enveloppe}}+m_{\text{intérieur}})\,g \\
&= (144+120)\times9{,}81\ \mathrm{N} \\
&= \boxed{2\,589{,}84\ \mathrm{N}}
\end{aligned}
$$

On retient **2 590 N** pour la représentation. À raison de 500 N par centimètre, la longueur à tracer est

$$
\begin{aligned}
\ell &= \frac{P}{500\ \mathrm{N/cm}} \\
&\approx \boxed{5{,}2\ \mathrm{cm}}
\end{aligned}
$$

Sur le DR3, tracer **depuis $G_1$ une flèche verticale vers le bas**, de cette longueur, et la nommer $\vec P$.

Une longueur voisine de 5 cm représente une force voisine de 2 500 N. Ce contrôle permet de repérer une confusion entre la masse en kilogrammes et le poids en newtons.

> [!PIEGE]
> La réduction au 1/20 concerne les dimensions de la borne. L’appliquer une seconde fois à la flèche du poids fausserait la représentation de l’effort.

### Q5.4

> [!INDICATION]
> La droite d’action du poids est verticale. Chercher la distance la plus courte entre cette droite et le point de fixation, puis identifier les coordonnées utiles.

#### Solution

Le bras de levier du poids par rapport à $A$ est la différence des abscisses de la fixation et du centre de gravité.

$$
\begin{aligned}
d &= \lvert x_A-x_G\rvert \\
&= (2\,500-1\,830)\ \mathrm{mm} \\
&= \boxed{670\ \mathrm{mm}}
\end{aligned}
$$

Sur le DR3, tracer depuis $G_1$ une **cote horizontale à double flèche** jusqu’à la verticale en pointillés passant par $A$. L’inscription portée sur la cote est « 670 mm ».

Au 1/20, la longueur théorique du segment sur le dessin est de 33,5 mm. La cote inscrite indique toujours la grandeur réelle. La longueur oblique du segment $AG_1$ inclurait aussi la différence de hauteur et ne donnerait pas le bras de levier.

### Q5.5

> [!INDICATION]
> Imaginer que le pied de la borne puisse tourner librement. Quelle action du sol doit compléter la réaction verticale pour maintenir la borne en équilibre ?

#### Solution

Le poids agit à gauche de la verticale de $A$. Son moment en ce point a pour valeur absolue

$$
\begin{aligned}
\lvert M_A(\vec P)\rvert &= P\,d \\
&= 2\,589{,}84\times0{,}670\ \mathrm{N\,m} \\
&\approx \boxed{1{,}74\ \mathrm{kN\,m}}
\end{aligned}
$$

Le sol doit exercer une force verticale ascendante et un moment opposé à celui du poids. **Une liaison encastrement réalisée par ancrage dans une fondation** permet cet équilibre.

Avec l’axe horizontal vers la droite, le poids tend à faire tourner la borne dans le sens antihoraire autour de $A$. L’encastrement fournit le couple horaire nécessaire. Une liaison pivot idéale en $A$ laisserait cette rotation libre et ne transmettrait pas ce couple.

## Partie 6 — Le réseau informatique du Trambus

Le DT7 permet de compter les adresses IPv4 déjà utilisées à bord. **Rappel de cours.** Une adresse IPv4 comporte 32 bits. Dans une notation avec barre oblique, le nombre qui suit la barre indique le nombre de bits communs aux adresses du réseau.

### Q6.1

> [!INDICATION]
> Délimiter le réseau du bus sur le DT7. Compter uniquement les appareils embarqués qui portent une adresse dans ce réseau.

#### Solution

Le DT7 identifie **quatre équipements embarqués ayant une adresse IPv4**.

| Équipement | Adresse IPv4 |
|---|---|
| Modem Wi-Fi | 192.168.16.1 |
| Ordinateur de bord | 192.168.16.2 |
| Badgeuse | 192.168.16.9 |
| Afficheur | 192.168.16.10 |

Les antennes relais et le poste de supervision sont extérieurs au bus. Le dernier numéro observé, 10, ne signifie pas que dix adresses sont occupées. Le schéma montre quatre affectations.

### Q6.2

> [!INDICATION]
> Traduire le préfixe /24 en octets de masque. Pour obtenir l’adresse du réseau, mettre à zéro les bits de la partie hôte.

#### Solution

Le préfixe /24 fixe les trois premiers octets et laisse le dernier pour les hôtes. Le **masque est 255.255.255.0**. En annulant le dernier octet de l’adresse du modem, on obtient le **réseau 192.168.16.0/24**.

Un octet contient huit bits. Les vingt-quatre bits à 1 du masque forment trois octets valant chacun 255. Les huit bits restants sont à 0. Ce même masque appliqué à l’adresse de la badgeuse donne bien la même adresse de réseau.

### Q6.3

> [!INDICATION]
> Dénombrer les combinaisons du dernier octet. Réserver les deux adresses particulières du sous-réseau avant de prendre en compte les appareils installés.

#### Solution

Avec huit bits d’hôte, on dispose de 256 adresses. L’adresse du réseau 192.168.16.0 et l’adresse de diffusion 192.168.16.255 sont réservées. Il reste 254 adresses d’hôte, dont quatre sont déjà attribuées.

$$
\begin{aligned}
N_{\text{libres}} &= 2^{32-24}-2-N_{\text{équipements}} \\
&= 256-2-4 \\
&= \boxed{250}
\end{aligned}
$$

Les hôtes peuvent prendre les valeurs de 1 à 254 sur le dernier octet. En retirant 1, 2, 9 et 10, on retrouve six valeurs de 3 à 8 et 244 valeurs de 11 à 254, soit 250 adresses libres.

### Q6.4

> [!INDICATION]
> Comparer la capacité d’adressage encore disponible à l’effectif maximal du bus dans le DTS2. Préciser combien d’appareils sont comptés par passager.

#### Solution

À pleine charge, le bus transporte 155 passagers. À raison d’un appareil par personne, les 250 adresses libres permettent **d’attribuer une adresse à chaque passager**. La réserve est de

$$
\begin{aligned}
N_{\text{réserve}} &= N_{\text{libres}}-N_{\text{passagers}} \\
&= 250-155 \\
&= \boxed{95\ \text{adresses}}
\end{aligned}
$$

Il s’agit d’une vérification de la capacité d’adressage. Le débit disponible pour chaque appareil et le nombre de connexions simultanées effectivement gérées par le modem ne sont pas précisés.

## Partie 7 — Le Trambus s’inscrit-il dans une démarche de développement durable ?

La synthèse doit réunir les trois dimensions du développement durable et expliquer le rôle précis des recharges en ligne.

### Q7.1

> [!INDICATION]
> Choisir un résultat sur la mobilité, un sur les émissions et un sur le coût. Relier chacun à une conséquence pour les usagers ou la collectivité.

> [!INDICATION]
> Comparer le stockage qu’exigerait une journée sans arrêt de recharge à celui réellement embarqué. En déduire les effets sur la fabrication et sur les déplacements du bus.

#### Solution

Le Trambus permet aux voyageurs de laisser leur voiture en périphérie et de poursuivre en transport collectif. Il peut ainsi limiter les encombrements. Sa motorisation réduit le bruit et supprime les rejets directs de CO₂ en circulation. Sur douze ans, chaque bus électrique évite environ **1 139 t de CO₂e** par rapport au diesel. À la fréquentation visée, il coûte aussi à l’agglomération environ **0,50 € de moins par voyageur** que le tramway.

Grâce au biberonnage, **trois batteries suffisent au lieu des quinze nécessaires sans recharge en ligne**. Cela réduit la quantité de batteries à fabriquer et la masse à déplacer, donc l’énergie nécessaire aux accélérations. Avec les recharges prévues et une conduite souple, les huit allers-retours sont assurés. **Le projet répond ainsi aux enjeux sociaux, environnementaux et économiques étudiés.**

> [!METHODE]
> Donner à chaque comparaison son terme de référence. Le diesel sert à évaluer le gain carbone, le tramway à évaluer le coût par voyageur et le même bus sans biberonnage à évaluer le besoin de stockage.

## Enseignement spécifique — Énergies et environnement

Sur la ligne T2, le moteur doit assurer la montée à pleine charge et les stations de recharge doivent permettre aux véhicules de poursuivre leur service.

## Partie A — La puissance du moteur est-elle suffisante pour déplacer le véhicule dans les conditions les plus sévères ?

La chaîne de puissance du DRS1 donne la puissance utile du moteur. On cherche d’un côté ce qui parvient aux roues et de l’autre ce que les batteries doivent fournir.

**Rappel de cours.** Pour un constituant de rendement $\eta$, le rapport de la puissance utile à la puissance absorbée est

$$
\eta=\frac{P_{\text{utile}}}{P_{\text{absorbée}}}
$$

Dans le sens du transfert, on multiplie la puissance par le rendement. Pour remonter vers la source, on divise par ce rendement.

### QA.1

> [!INDICATION]
> Repérer le composant où le courant électrique entraîne la rotation d’un arbre. Déterminer ensuite la forme d’énergie de chaque côté de ce composant.

#### Solution

Sur le DRS1, repasser les flèches horizontales dans le sens de la traction.

| Couleur | Énergie transférée | Liaisons à repasser |
|---|---|---|
| **Rouge** | Électrique | Batteries → variateur → entrée du moteur |
| **Vert** | Mécanique | Sortie du moteur → boîte à vitesses → essieux et roues → déplacement du véhicule |

**Le moteur réalise la conversion électromécanique.**

Le variateur modifie les caractéristiques de l’alimentation électrique. La boîte modifie la vitesse de rotation et le couple transmis. La forme de l’énergie utile reste la même à l’entrée et à la sortie de chacun de ces deux constituants.

### QA.2

> [!INDICATION]
> Partir de la flèche portant 240 kW sur le DRS1. Identifier uniquement les pertes rencontrées entre cette flèche et les roues.

#### Solution

En sortie du moteur, la puissance utile est de 240 kW. La boîte à vitesses transmet 90 % de cette puissance, puis les essieux et roues en transmettent 94 %.

$$
\begin{aligned}
P_{\text{roues}} &= P_{\text{utile moteur}}\,\eta_{\text{boîte}}\,\eta_{\text{essieux}} \\
&= 240\times0{,}90\times0{,}94\ \mathrm{kW} \\
&= \boxed{203{,}04\ \mathrm{kW}}
\end{aligned}
$$

Inscrire **203 kW** sur la flèche de sortie des roues du DRS1.

La boîte fournit 216 kW aux essieux. La puissance baisse encore en traversant les essieux et les roues. On retrouve bien une puissance inférieure aux 240 kW disponibles sur l’arbre moteur.

> [!PIEGE]
> Les 240 kW sont déjà mesurés après conversion dans le moteur. Appliquer de nouveau son rendement à cette valeur compterait deux fois ses pertes.

### QA.3

> [!INDICATION]
> Remonter la chaîne en deux étapes depuis l’arbre moteur. À chaque étape, la puissance reçue doit couvrir la puissance transmise et les pertes.

> [!INDICATION]
> Le variateur alimente le moteur. Sa puissance utile correspond donc à la puissance absorbée par le moteur.

#### Solution

Avec les rendements de 95 % pour le moteur et de 98 % pour le variateur, on obtient

$$
\begin{aligned}
P_{\text{abs moteur}} &= \frac{P_{\text{utile moteur}}}{\eta_{\text{moteur}}} \\
&= \frac{240}{0{,}95}\ \mathrm{kW} \\
&\approx \boxed{252{,}6\ \mathrm{kW}} \\
P_{\text{batt}} &= \frac{P_{\text{utile moteur}}}{\eta_{\text{moteur}}\eta_{\text{variateur}}} \\
&= \frac{240}{0{,}95\times0{,}98}\ \mathrm{kW} \\
&\approx \boxed{257{,}8\ \mathrm{kW}}
\end{aligned}
$$

Sur le DRS1, inscrire **252,6 kW entre le variateur et le moteur** et **environ 258 kW entre les batteries et le variateur**.

Le tableau permet de vérifier toutes les flèches de la chaîne en mode traction.

| Sortie du constituant | Puissance (kW) |
|---|---:|
| Batteries | 257,8 |
| Variateur | 252,6 |
| Moteur | 240 |
| Boîte à vitesses | 216 |
| Essieux et roues | 203,04 |

L’écart entre les extrémités de la chaîne représente environ 55 kW de pertes au régime nominal.

### QA.4

> [!INDICATION]
> Utiliser la force de traction donnée pour la côte de 18 %. Exprimer la vitesse en mètres par seconde pour que le produit d’une force et d’une vitesse donne des watts.

#### Solution

À pleine charge, la force de traction de 53 150 N est dirigée dans le sens du déplacement. À la vitesse de 12 km/h, la puissance à développer aux roues est

$$
\begin{aligned}
P_{\text{roue max}} &= F_{\text{traction}}\,v \\
&= 53\,150\times\frac{12}{3{,}6}\ \mathrm{W} \\
&\approx \boxed{177{,}2\ \mathrm{kW}}
\end{aligned}
$$

Le déplacement est de 12 000 m en 3 600 s, soit environ 3,33 m chaque seconde. On conserve le quotient exact dans le calcul. La force annoncée correspond déjà à la pente et à la masse maximales. Rajouter une force liée au dénivelé reviendrait à compter deux fois l’effet de la pente.

### QA.5

> [!INDICATION]
> Comparer la puissance disponible et la puissance exigée au même endroit de la chaîne. Calculer la marge en kilowatts.

#### Solution

Les roues peuvent fournir environ 203 kW pour un besoin de 177,2 kW. La marge, calculée avant arrondi des puissances, vaut

$$
\begin{aligned}
\Delta P &= P_{\text{roues}}-P_{\text{roue max}} \\
&\approx \boxed{25{,}9\ \mathrm{kW}}
\end{aligned}
$$

**La puissance du moteur est suffisante** pour atteindre 12 km/h en côte de 18 % à pleine charge dans les hypothèses de l’étude.

> [!METHODE]
> Les valeurs inscrites sur une même chaîne correspondent à des endroits différents. Pour conclure sur une exigence aux roues, il faut avoir retranché toutes les pertes de transmission en amont des roues.

## Partie B — Les caractéristiques des batteries sélectionnées admettent-elles une conduite saccadée dans les conditions les plus sévères ?

On compare les batteries, puis on suit le transfert d’énergie à trois échelles. Un freinage se calcule en Wh, un trajet complet en kWh et le service quotidien en nombre de trajets possibles. Les mesures sur tout un trajet intègrent déjà les différents freinages.

### QB.1

> [!INDICATION]
> Dans le DTS1, distinguer l’énergie stockée par kilogramme de la puissance de pointe par kilogramme.

> [!INDICATION]
> Comparer les trois lignes demandées au DRS2. Pour l’autodécharge, déterminer si une valeur élevée est favorable ou défavorable.

#### Solution

Le DRS2 se complète à partir des performances données dans le DTS1.

| Technologie | Avantages | Inconvénients |
|---|---|---|
| Plomb-acide | Faible autodécharge, 5 % par mois | Faible énergie massique, 30 à 50 Wh/kg. Pointe de 700 W/kg et durée de vie de 400 à 1 200 cycles. |
| Lithium-ion | Énergie massique élevée, 150 à 190 Wh/kg. Puissance de pointe intermédiaire, 1 500 W/kg. | 500 à 1 000 cycles seulement. Autodécharge de 10 % par mois. |
| Lithium-titanate | Forte puissance de pointe, 3 000 W/kg. Jusqu’à 30 000 cycles. | Énergie massique de 80 Wh/kg, inférieure à celle du lithium-ion. Autodécharge de 10 % par mois. |

**Rappel de cours.** À énergie stockée identique, une énergie massique plus élevée permet d’alléger le stockage. La puissance massique de pointe caractérise la capacité à fournir brièvement une forte puissance. Une faible autodécharge limite l’énergie perdue lors du stationnement.

> [!PIEGE]
> La puissance de pointe du tableau concerne la décharge. Pour justifier une recharge rapide, utiliser la précision donnée sous le tableau du DTS1 sur les courants de charge admissibles.

### QB.2

> [!INDICATION]
> Identifier les deux contraintes imposées par des arrêts de quelques minutes, répétés tout au long de la journée. Chercher les propriétés correspondantes sous le tableau du DTS1.

#### Solution

Les recharges partielles sont fréquentes et durent chacune cinq minutes au terminus. D’après le DTS1, les accumulateurs **lithium-titanate** acceptent de forts courants de charge et des recharges rapides en moins de six minutes. Ils supportent jusqu’à **30 000 cycles de charge et de décharge**. Ces propriétés conviennent au biberonnage répété malgré une énergie massique inférieure à celle du lithium-ion.

Un branchement de cinq minutes ne constitue pas un cycle complet. La vérification chiffrée du courant admissible se fait en QC.4.

### QB.3

> [!INDICATION]
> Observer d’abord la pente de la courbe de vitesse du DTS3. Examiner ensuite le signe du courant et le sens de variation de l’énergie prélevée.

#### Solution

Les quatre phases à reporter sur le DRS3 sont les suivantes.

| Phase | Action du bus | Indice sur le DTS3 |
|---|---|---|
| 1 | **Arrêt en station** | Vitesse et courant de traction nuls |
| 2 | **Accélération** | Vitesse croissante et courant positif important |
| 3 | **Déplacement à vitesse constante** | Vitesse en plateau, courant positif plus faible |
| 4 | **Décélération avec récupération d’énergie** | Vitesse décroissante, courant négatif et retour d’énergie vers les batteries |

Le cycle se termine par un nouvel arrêt en phase 1.

Pendant la phase 3, le moteur fournit encore de l’énergie pour vaincre les résistances au déplacement. En phase 4, les roues entraînent le moteur, qui fonctionne alors en générateur. L’énergie cumulée prélevée aux batteries diminue, ce qui confirme le sens du transfert indiqué par le courant.

### QB.4

> [!INDICATION]
> Les données de masse du DTS2 concernent un seul bus à pleine charge. Vérifier combien d’essieux supportent cette masse.

#### Solution

Les trois essieux supportent l’intégralité de la masse du véhicule chargé. Le DTS2 donne

$$
\begin{aligned}
m_{\max} &= m_{\text{avant}}+m_{\text{milieu}}+m_{\text{arrière}} \\
&= (8\,200+10\,000+13\,000)\ \mathrm{kg} \\
&= \boxed{31\,200\ \mathrm{kg}}
\end{aligned}
$$

Les valeurs sont déjà exprimées en kilogrammes et comprennent les passagers. Il n’y a à ajouter ni la masse des voyageurs ni celle des batteries.

### QB.5

> [!INDICATION]
> Sur route horizontale, comparer l’énergie cinétique à 50 km/h et à l’arrêt. Convertir la vitesse avant de l’élever au carré.

> [!INDICATION]
> Un watt correspond à un joule transféré en une seconde. En déduire combien de joules contient un wattheure.

#### Solution

À l’arrêt, l’énergie cinétique est nulle. L’énergie disponible lors de la décélération est donc l’énergie cinétique initiale.

$$
\begin{aligned}
E_{\text{c}} &= \frac{1}{2}m_{\max}v^2 \\
&= \frac{1}{2}\times31\,200\times\left(\frac{50}{3{,}6}\right)^2\ \mathrm{J} \\
&\approx \boxed{3{,}01\times10^6\ \mathrm{J}}
\end{aligned}
$$

Un wattheure vaut 3 600 joules. La conversion donne

$$
\begin{aligned}
E_{\text{c}}\ (\mathrm{Wh}) &= \frac{E_{\text{c}}\ (\mathrm{J})}{3\,600} \\
&\approx \boxed{836\ \mathrm{Wh}}
\end{aligned}
$$

La vitesse initiale est d’environ 13,89 m/s. Pour éviter un écart lié aux arrondis, on peut garder le quotient exact jusqu’à la conversion. L’énergie totale vaut alors environ 835,91 Wh, soit un peu moins de 1 kWh pour un freinage.

> [!PIEGE]
> C’est la vitesse en mètres par seconde qui est au carré. En utilisant directement 50 dans la formule, on multiplierait l’énergie calculée par un facteur de 12,96.

### QB.6

> [!INDICATION]
> Décomposer le freinage souple en deux transferts successifs. Quelle fraction échappe aux freins mécaniques ? Sur quelle énergie le rendement de récupération s’applique-t-il ?

#### Solution

En conduite souple, 93 % des 836 Wh de QB.5 passent dans la chaîne de puissance. Celle-ci restitue aux batteries 78 % de l’énergie reçue.

$$
\begin{aligned}
E_{\text{c, souple}} &= f_{\text{souple}}E_{\text{c}} \\
&= 0{,}93\times836\ \mathrm{Wh} \\
&\approx \boxed{777{,}5\ \mathrm{Wh}} \\
E_{\text{bat, souple}} &= \eta_{\text{global}}E_{\text{c, souple}} \\
&= 0{,}78\times0{,}93\times836\ \mathrm{Wh} \\
&\approx \boxed{606{,}4\ \mathrm{Wh}}
\end{aligned}
$$

Les freins mécaniques dissipent les 7 % restants dès la première étape. La chaîne électrique et mécanique a ensuite ses propres pertes. La fraction de l’énergie cinétique effectivement récupérée est le produit des deux fractions successives, soit environ 72,5 %.

> [!METHODE]
> Inscrire les énergies dans leur ordre de passage, des roues jusqu’aux batteries. Pour chaque flèche, appliquer son pourcentage à la valeur qui arrive sur cette flèche.

### QB.7

> [!INDICATION]
> Reprendre les deux étapes de QB.6. Distinguer la part dirigée vers la chaîne de puissance de la part dissipée sous forme de chaleur.

#### Solution

En conduite saccadée, seuls 30 % de l’énergie cinétique atteignent la chaîne de puissance. Le rendement de récupération reste de 78 %.

$$
\begin{aligned}
E_{\text{c, saccadée}} &= f_{\text{saccadée}}E_{\text{c}} \\
&= 0{,}30\times836\ \mathrm{Wh} \\
&= \boxed{250{,}8\ \mathrm{Wh}} \\
E_{\text{bat, saccadée}} &= \eta_{\text{global}}E_{\text{c, saccadée}} \\
&= 0{,}78\times250{,}8\ \mathrm{Wh} \\
&\approx \boxed{195{,}6\ \mathrm{Wh}}
\end{aligned}
$$

Les batteries récupèrent 23,4 % de l’énergie initiale. Pour le même freinage depuis 50 km/h, anticiper l’arrêt permet de récupérer environ **411 Wh de plus**. La différence provient de l’importance du freinage mécanique.

### QB.8

> [!INDICATION]
> Sur le premier graphique du DRS4, repérer ce que représentent la hauteur maximale, la descente et la hauteur finale. La mesure finale tient déjà compte des freinages.

#### Solution

En conduite souple, les batteries ont finalement fourni 47 kWh après avoir récupéré 14 kWh. L’énergie de traction délivrée avant récupération vaut donc

$$
\begin{aligned}
E_{\text{traction}} &= E_{\text{trajet, souple}}+E_{\text{récup, souple}} \\
&= (47+14)\ \mathrm{kWh} \\
&= \boxed{61\ \mathrm{kWh}}
\end{aligned}
$$

Sur le premier tracé du DRS4, inscrire **61 kWh au sommet**, **14 kWh sur la baisse** et **47 kWh à l’arrivée**.

Le graphique représente l’énergie cumulée prélevée aux batteries en regroupant les phases de traction, puis celles de récupération. Lors de la descente du tracé, de l’énergie revient dans les batteries. Le prélèvement total diminue donc.

> [!PIEGE]
> En QB.6, on étudiait un seul arrêt depuis 50 km/h. Ici, les 14 kWh sont mesurés sur tout le trajet. Multiplier la valeur d’un freinage type par un nombre supposé de stations ne permettrait pas de retrouver rigoureusement cette mesure.

### QB.9

> [!INDICATION]
> La même énergie brute est demandée pour la traction dans les deux modes de conduite. Sur le deuxième graphique du DRS4, modifier uniquement la baisse due à la récupération.

#### Solution

L’énergie de traction reste de 61 kWh. En conduite saccadée, les batteries ne récupèrent que 4,6 kWh.

$$
\begin{aligned}
E_{\text{trajet, saccadée}} &= E_{\text{traction}}-E_{\text{récup, saccadée}} \\
&= (61-4{,}6)\ \mathrm{kWh} \\
&= \boxed{56{,}4\ \mathrm{kWh}}
\end{aligned}
$$

Sur le deuxième tracé du DRS4, inscrire **61 kWh au sommet**, **4,6 kWh sur la baisse** et **56,4 kWh à l’arrivée**.

La différence de consommation nette entre les deux conduites est de 9,4 kWh par trajet. Elle coïncide avec la différence d’énergie récupérée, puisque l’énergie brute est identique.

| Conduite | Traction (kWh) | Récupération (kWh) | Consommation nette (kWh) |
|---|---:|---:|---:|
| Souple | 61 | 14 | 47 |
| Saccadée | 61 | 4,6 | 56,4 |

### QB.10

> [!INDICATION]
> Se placer à la fin du seizième trajet, avant la recharge. Combien de recharges le véhicule a-t-il déjà pu utiliser ?

> [!INDICATION]
> Comparer le stock au départ aux deux bilans du trajet. Quel stock couvre même la traction brute ? Quel stock est insuffisant dès le bilan net ?

> [!INDICATION]
> Pour modifier les horaires sans changer les batteries, répartir le complément d’énergie indispensable sur les seuls arrêts qui précèdent la dernière arrivée.

#### Solution

**Les seize trajets ne sont pas réalisables en conduite saccadée avec des recharges de 42 kWh.** Chaque trajet suivi d’une recharge diminue le stock de

$$
\begin{aligned}
d &= E_{\text{trajet}}-E_{\text{recharge}} \\
&= (56{,}4-42)\ \mathrm{kWh} \\
&= 14{,}4\ \mathrm{kWh}
\end{aligned}
$$

Avant le trajet de rang $n$, le stock est

$$
\begin{aligned}
E_{\text{départ}}(n) &= E_0-(n-1)d \\
&= \bigl(150-(n-1)\times14{,}4\bigr)\ \mathrm{kWh}
\end{aligned}
$$

Le septième départ se fait avec 63,6 kWh, de quoi fournir les 61 kWh bruts de traction même avant toute récupération. Il reste 7,2 kWh à l’arrivée, puis 49,2 kWh après recharge. Ce stock est inférieur aux 56,4 kWh nets nécessaires au huitième trajet. **Le bus peut donc achever sept trajets.** Diviser la réserve de départ par le seul déficit net de 14,4 kWh donnerait dix trajets entiers, en comptant à tort des recharges que le bus ne peut plus atteindre.

Pour maintenir la conduite saccadée, on peut allonger les arrêts. Les quinze recharges utiles doivent compléter les 150 kWh initiaux. Le bilan à la dernière arrivée impose le seuil d’apport suivant par arrêt

$$
\begin{aligned}
E_{\text{seuil}} &= \frac{16E_{\text{trajet}}-E_0}{15} \\
&= \frac{16\times56{,}4-150}{15}\ \mathrm{kWh} \\
&= \boxed{50{,}16\ \mathrm{kWh}}
\end{aligned}
$$

On peut par exemple porter les arrêts à **6 min 30 s**. À 500 kW constants, chaque recharge apporterait

$$
\begin{aligned}
E_{\text{apport}} &= P_{\text{borne}}\,\Delta t \\
&= 500\times\frac{6{,}5}{60}\ \mathrm{kWh} \\
&\approx \boxed{54{,}2\ \mathrm{kWh}}
\end{aligned}
$$

Cet apport reste inférieur à la dépense nette d’un trajet. Le stock disponible au départ diminue donc après chaque trajet suivi d’une recharge. Il vaut encore 116,5 kWh au seizième départ, assez pour couvrir les 61 kWh bruts de traction. Les seize trajets seraient réalisables sans augmenter la capacité des batteries.

Pour vérifier cette proposition, calculons la réserve minimale avec quinze arrêts prolongés. Comme chaque trajet prélève davantage que la recharge suivante, la dernière arrivée est la plus défavorable.

$$
\begin{aligned}
E_{\text{arrivée 16}} &= E_0-16E_{\text{trajet}}+15P_{\text{borne}}\,\Delta t \\
&= \left(150-16\times56{,}4+15\times500\times\frac{6{,}5}{60}\right)\mathrm{kWh} \\
&= \boxed{60{,}1\ \mathrm{kWh}}
\end{aligned}
$$

Si les horaires sont fixes, le conducteur peut **adopter une conduite souple**. Avec les 42 kWh imposés dans cette partie, le stock au dernier départ est de 75 kWh, supérieur aux 61 kWh bruts de traction. Il reste 28 kWh à la dernière arrivée.

> [!PIEGE]
> Le quotient $150/14{,}4$ vaut environ 10,4. Il mesure combien de fois on pourrait prélever le déficit net sur la réserve. Pour atteindre la borne, il faut aussi pouvoir fournir l’énergie de traction au moment où le moteur la demande, avant qu’une partie soit récupérée par le freinage.

## Partie C — Les caractéristiques des composants constituant les stations de recharge aux terminus permettent-elles de délivrer la puissance de charge nécessaire ?

Le pantographe établit le contact avec le bus. Le transformateur et le redresseur adaptent l’alimentation électrique. Pour chaque appareil, distinguer les caractéristiques d’entrée de celles de sortie.

**Rappel de cours.** En courant continu, la puissance en watts est le produit de la tension en volts par l’intensité en ampères. À tension supposée constante, l’énergie en Wh est le produit de la tension par la capacité en Ah. Les fiches des appareils triphasés indiquent aussi la puissance apparente, exprimée en kVA.

### QC.1

> [!INDICATION]
> Pour chaque disposition du DTS4, localiser le mécanisme mobile. Examiner la masse à transporter et le nombre de bus qui dépendent du même mécanisme.

#### Solution

| Solution | Avantage | Inconvénient |
|---|---|---|
| **Pantographe embarqué** | Une panne du pantographe ne touche que le véhicule qui le porte. | Il faut équiper chaque bus, ce qui accroît le coût et ajoute 80 kg sur chaque toit. |
| **Pantographe inversé** | Le mécanisme reste au terminus. Le bus ne transporte qu’un connecteur de 4 kg, ce qui réduit la masse à déplacer. | La panne du pantographe commun prive tous les bus de la recharge à ce terminus. |

L’écart de masse embarquée est de 76 kg par bus. Le pantographe inversé favorise donc l’allègement. Le pantographe embarqué limite les conséquences d’une panne du mécanisme mobile.

### QC.2

> [!INDICATION]
> Sur la ligne T2, raisonner sur les huit véhicules en imaginant une seule panne du mécanisme de connexion. Quel service peut encore être assuré ?

#### Solution

Le **pantographe embarqué** privilégie la continuité du service. Si l’un des huit pantographes tombe en panne, les **sept autres bus** peuvent encore se recharger aux deux terminus. L’exploitant accepte donc le surcoût et la masse supplémentaire pour limiter les conséquences d’une panne du mécanisme de connexion.

La justification porte sur une panne du pantographe. L’indisponibilité du chargeur fixe resterait un problème commun à tous les bus qui utilisent cette station.

### QC.3

> [!INDICATION]
> Dans le DTS2, relever la tension nominale et l’énergie de l’ensemble des batteries. Convertir cette énergie en Wh avant d’isoler la capacité.

#### Solution

Pour l’ensemble des batteries, l’énergie nominale est de 150 kWh sous 625 V. À partir de $E=U C$, on obtient

$$
\begin{aligned}
C_{\text{tot}} &= \frac{E_{\text{tot}}}{U_{\text{nom}}} \\
&= \frac{150\times10^3}{625}\ \mathrm{Ah} \\
&= \boxed{240\ \mathrm{Ah}}
\end{aligned}
$$

On peut vérifier ce résultat par batterie. Les 50 000 Wh d’un module sous 625 V correspondent à 80 Ah. Les trois modules contribuent donc à hauteur de 240 Ah au total sous la même tension.

> [!PIEGE]
> La capacité en Ah mesure une quantité de charge électrique. Pour la convertir en énergie, il faut connaître la tension. Une valeur exprimée en ampères seuls est une intensité.

### QC.4

> [!INDICATION]
> Interpréter le taux 4C à partir de l’exemple de l’énoncé. Exprimer le courant admissible en ampères.

> [!INDICATION]
> Pour le calcul demandé avec le DTS2, utiliser la tension nominale des batteries et la puissance de recharge rapide.

#### Solution

Au taux de 4C, le courant maximal théorique vaut

$$
\begin{aligned}
I_{4\mathrm{C}} &= 4\ \mathrm{h^{-1}}\times C_{\text{tot}} \\
&= 4\times240\ \mathrm{A} \\
&= \boxed{960\ \mathrm{A}}
\end{aligned}
$$

À la tension nominale du DTS2, la borne de 500 kW délivre

$$
\begin{aligned}
I_{\text{borne}} &= \frac{P_{\text{borne}}}{U_{\text{nom}}} \\
&= \frac{500\times10^3}{625}\ \mathrm{A} \\
&= \boxed{800\ \mathrm{A}}
\end{aligned}
$$

**Le courant est admissible**, avec une marge de 160 A par rapport à la limite de 4C.

À 1C, une capacité de 240 Ah correspond à 240 A. Un courant de 800 A représente environ 3,33C. Il dépasse le taux conseillé de 1C mais reste inférieur au taux admissible de 4C. Le calcul sous la tension de charge de 700 V est précisé en QC.6.

### QC.5

> [!INDICATION]
> Dans la branche « charge rapide au terminus » du DTS5, observer les deux symboles de part et d’autre de la diagonale du bloc A2. Identifier la nature du courant côté batterie.

#### Solution

**A2 est un redresseur.** Il convertit l’alimentation alternative triphasée issue du transformateur en une alimentation continue adaptée à la recharge des batteries par le pantographe.

Le signe sinusoïdal indique l’alternatif du côté réseau. Les deux traits parallèles indiquent le continu du côté véhicule. En traction, le variateur embarqué intervient dans une autre chaîne de conversion.

### QC.6

> [!INDICATION]
> Lire dans le DTS6 le tableau de la charge rapide. Relever la plage de tension, le courant maximal et la puissance nominale de sortie.

> [!INDICATION]
> Le texte fixe maintenant une tension de charge différente de la tension nominale utilisée en QC.4. Recalculer l’intensité à puissance constante avant de conclure.

#### Solution

Pour A2, le DTS6 donne une tension continue comprise **entre 450 et 875 V**, un courant maximal de **1 000 A** et une puissance nominale de **500 kW**. La tension de charge de 700 V appartient à cette plage. À cette tension, le courant nécessaire est

$$
\begin{aligned}
I_{\text{charge}} &= \frac{P_{\text{borne}}}{U_{\text{charge}}} \\
&= \frac{500\times10^3}{700}\ \mathrm{A} \\
&\approx \boxed{714\ \mathrm{A}}
\end{aligned}
$$

Cette intensité est inférieure aux 1 000 A du redresseur et aux 960 A admissibles par les batteries. **A2 convient pour fournir 500 kW sous 700 V.** Les 800 A de QC.4 correspondent à 625 V. Les maintenir sous 700 V demanderait 560 kW et dépasserait la puissance nominale.

Les limites de tension et de courant doivent être respectées en même temps que la puissance nominale. En associant les 800 A de QC.4 à 700 V, on demanderait

$$
\begin{aligned}
P &= U_{\text{charge}}\,I \\
&= 700\times800\ \mathrm{W} \\
&= 560\ \mathrm{kW}
\end{aligned}
$$

Ce calcul donne 60 kW de plus que la puissance nominale. Deux valeurs admissibles prises séparément ne sont donc pas nécessairement utilisables ensemble.

> [!METHODE]
> Quand une tension de charge remplace une tension nominale, commencer par repérer la grandeur qui reste imposée. Ici, à puissance constante, une tension plus élevée entraîne un courant plus faible.

### QC.7

> [!INDICATION]
> Suivre la branche de recharge rapide du DTS5 depuis le réseau. Comparer la nature et la valeur des tensions des deux côtés de T2.

#### Solution

**T2 est un transformateur triphasé abaisseur.** Il fait passer la tension alternative de 15 kV à 400 V triphasés pour alimenter l’entrée du redresseur A2.

Les deux enroulements figurés sur le schéma repèrent le transformateur. La fréquence reste de 50 Hz. La conversion en courant continu se fait ensuite dans A2.

### QC.8

> [!INDICATION]
> Placer côte à côte les caractéristiques du secondaire de T2 et celles de l’entrée de A2. Vérifier les unités avant de comparer les puissances.

#### Solution

Les DTS5 et DTS6 donnent les valeurs suivantes pour la station rapide.

| Interface | Tension alternative | Puissance apparente |
|---|---|---:|
| Sortie de T2 | 400 V triphasés | 650 kVA disponibles |
| Entrée de A2 | 400 V triphasés avec neutre | 550 kVA au maximum |

Les tensions concordent. La réserve de puissance apparente est

$$
\begin{aligned}
\Delta S &= S_{\text{T2}}-S_{\text{A2 max}} \\
&= (650-550)\ \mathrm{kVA} \\
&= \boxed{100\ \mathrm{kVA}}
\end{aligned}
$$

**T2 convient pour alimenter A2** au regard des tensions et des puissances demandées.

La réserve de 100 kVA concerne l’entrée du redresseur. Elle ne modifie pas la puissance nominale de recharge, qui reste fixée par la sortie de A2.

> [!PIEGE]
> Les 500 kW sont la puissance active délivrée en continu à la sortie de A2. Pour dimensionner T2, la donnée pertinente est la puissance apparente maximale absorbée à l’entrée alternative de A2, exprimée en kVA.

## Bilan

Au niveau de fréquentation envisagé, le Trambus coûte environ **0,50 € de moins par voyageur** que le tramway. Il évite environ **1 139 tonnes de CO₂e par bus** sur douze ans par rapport au diesel.

La puissance aux roues et les caractéristiques électriques de la borne répondent aux besoins étudiés. **La conduite détermine l’autonomie.** Avec trois batteries et cinq minutes d’arrêt à chaque terminus, une conduite souple permet les seize trajets. En conduite saccadée, le huitième trajet devient impossible sans augmenter l’énergie reçue aux arrêts.

**Trois vérifications à réutiliser**

- **Sur une carte ou une courbe**, repérer la grandeur, son unité et la légende. Pour le DR2, une seule verticale donne les deux coûts à comparer. Pour le DR3, séparer l’échelle des longueurs de celle des forces.
- **Dans une chaîne de puissance**, placer la donnée à la bonne interface. Partir de la puissance de l’arbre moteur pour calculer celle des roues, ou remonter jusqu’à la batterie. Pour le chargeur, vérifier la tension, le courant et leur produit au même point de fonctionnement.
- **Dans un bilan d’autonomie**, dresser deux colonnes, avant et après recharge. À l’arrivée du dernier trajet, il y a une recharge de moins que de trajets. Ce raisonnement s’applique aussi à une navette ou à un véhicule de livraison qui se recharge pendant ses arrêts.

**Pour s’entraîner**, reprendre Q4.7 puis QB.10 en traçant les stocks successifs. La comparaison des minima explique pourquoi une même batterie peut suffire dans un mode de conduite et se révéler insuffisante dans l’autre.

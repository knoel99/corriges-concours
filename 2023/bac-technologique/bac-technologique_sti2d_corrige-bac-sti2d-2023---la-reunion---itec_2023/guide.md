# Bac technologique STI2D — Corrigé — bac STI2D 2023 - La Réunion - ITEC 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.3 Astra Max standard

## Présentation du sujet

Le Trambus peut-il remplacer une partie des déplacements en voiture tout en assurant son service du matin au soir ? L’étude commence à l’échelle de l’agglomération de Bayonne, Anglet et Biarritz. Elle se poursuit sur le toit du bus, où quatre contacts doivent s’appliquer contre les rails d’un portique à chaque terminus.

Les deux parties sont indépendantes. Sur les **4 heures** de l’épreuve, on peut répartir le travail ainsi.

- **Partie commune, 2 h 30 pour 12 points.** Les parties 1 à 3 se traitent par lectures de cartes, pourcentages et conversions. Réserver du temps au bilan d’énergie de la partie 4, où l’instant de la dernière recharge compte. Terminer par l’équilibre de la borne, l’adressage et la synthèse.
- **Partie ITEC, 1 h 30 pour 8 points.** Commencer par les mouvements et les liaisons. Garder le compas pour l’épure de la partie A, puis exploiter le tableau des forces et les courbes de simulation en B et C. La comparaison des deux bras en D peut se faire indépendamment si la construction bloque.

Les documents techniques sont désignés par DT ou DTS et les documents réponses par DR ou DRS. Les tracés sont décrits par leurs points de départ, leurs directions et les longueurs à reporter.

**Repères de lecture.** Les 50 questions suivent la correction fournie, dont la couverture porte « session 2022 ». Voici comment retrouver les questions de l’énoncé de La Réunion 2023 sur le même Trambus.

- Les questions **1.1 à 5.1** et **A.1 à D.3** gardent les mêmes numéros.
- Pour le poids, le bras de levier et la fixation de la borne, les questions **5.2, 5.3 et 5.4** de 2023 correspondent respectivement à **Q5.3, Q5.4 et Q5.5** ci-dessous.
- La correction fournie ajoute quatre questions sur le réseau embarqué, **Q6.1 à Q6.4**. La synthèse, numérotée **6.1** dans l’énoncé 2023, figure donc en **Q7.1**.

## Partie commune — Le Trambus du Pays Basque

Le projet associe le transport collectif à des parcs relais. Pour le juger, il faut distinguer le service rendu aux habitants, les émissions sur la durée de vie du bus et le coût d’un voyage pour la collectivité.

## Partie 1 — Le Trambus est-il pertinent d’un point de vue sociétal ?

**Rappel de cours.** Une augmentation se mesure par rapport à la situation de départ. Une part se mesure par rapport à l’ensemble étudié. Les deux pourcentages du DT1 portent sur des populations de référence différentes.

### Q1.1
> [!INDICATION]
> Séparer les deux causes de congestion des objectifs que les élus assignent au réseau.

#### Solution
Selon l’étude de mobilité de 2015 (DT1), sans nouvelle offre de transport, le nombre de voitures augmenterait de **30 % en dix ans**. Les arrivées touristiques concentrent en outre la demande en été. Les voies de l’agglomération risquent donc de saturer.

Le projet vise à **réduire la dépendance à la voiture** pour limiter le bruit, la pollution et les embouteillages. Il doit offrir un service fiable même aux heures de pointe et en saison, à budget maîtrisé, et faciliter les correspondances avec les autres bus, le vélo et la marche.

### Q1.2
> [!INDICATION]
> Lire les deux hauteurs de l’histogramme avant de consulter le diagramme circulaire.

> [!INDICATION]
> Pour calculer le taux d’augmentation, diviser la différence des effectifs par l’effectif hors saison.

#### Solution
Du 1er au 15 août, on passe de 160 000 à 365 274 personnes. En notant $N_0$ l’effectif hors saison et $N_1$ celui de la première quinzaine, on obtient

$$
\begin{aligned}
\Delta N &= N_1-N_0 \\
&= 365\,274-160\,000 \\
&= 205\,274
\end{aligned}
$$

$$
\begin{aligned}
t &= \frac{\Delta N}{N_0}\times 100 \\
&\approx 128{,}3\,\%
\end{aligned}
$$

L’agglomération accueille donc **205 274 personnes de plus**, soit environ **128 % d’augmentation**. La **voiture** est le mode d’arrivée privilégié par **81 % des touristes**.

> [!PIEGE]
> Une hausse supérieure à 100 % est possible. Ici, le seul supplément de population dépasse déjà l’effectif hors saison. Diviser directement $365\,274$ par $160\,000$ donnerait le rapport des deux populations.

### Q1.3
> [!INDICATION]
> Sur la carte de la seconde page du DT1, comparer la largeur des flèches à la légende.

> [!INDICATION]
> Superposer mentalement les trois parcs entourés sur le DR1 et les quatre axes principaux. Chercher un arrêt desservi sur l’axe restant.

#### Solution
Les parcs de Tarnos, de Navarre et du secteur de Bassussarry interceptent les grands flux du nord, du nord-est et du sud. Le quatrième axe arrive du sud-ouest, depuis Saint-Jean-de-Luz, Guéthary et Bidart. C’est le plus chargé, avec **environ 30 000 véhicules par jour** pour l’ensemble de l’axe.

Sur le DR1, je placerais le quatrième symbole de parc relais **près de Biarritz Gare, sur l’axe venant de Bidart**, au contact du tracé de transport collectif. Les automobilistes pourraient y laisser leur véhicule avant de rejoindre les secteurs les plus encombrés.

> [!METHODE]
> Pour justifier une implantation, donner deux repères sur la carte. L’axe routier indique quels usagers on intercepte. L’arrêt voisin indique comment ils poursuivent leur trajet.

### Q1.4
> [!INDICATION]
> Relier un chiffre de fréquentation à une possibilité concrète de changer de moyen de transport.

#### Solution
**Le projet est pertinent sur le plan sociétal.** La population fait plus que doubler dans la première quinzaine d’août et la voiture domine les arrivées. Les parcs relais permettent de venir jusqu’en périphérie en voiture puis de poursuivre en bus. Le report d’une partie des trajets réduit la circulation en centre-ville et les nuisances pour les riverains.

La fiabilité aux heures de pointe est décisive. Un automobiliste qui laisse sa voiture en entrée de ville doit pouvoir compter sur la correspondance pour la fin de son trajet.

## Partie 2 — Le Trambus en agglomération est-il pertinent d’un point de vue écologique ?

**Rappel de cours.** L’analyse du cycle de vie prend en compte la fabrication, l’utilisation et la fin de vie. Le DT2 ramène l’ensemble des émissions à un kilomètre parcouru. L’unité $\mathrm{gCO_2e}$ désigne le gramme d’équivalent $\mathrm{CO_2}$.

### Q2.1
> [!INDICATION]
> Commencer par le nombre total de jours de service retenu dans l’étude.

#### Solution
Pour une distance journalière $d$ et une durée de $n$ années de 365 jours, le parcours d’un bus vaut

$$
\begin{aligned}
D &= d\times 365\times n \\
&= 200\times 365\times 12 \\
&= \boxed{876\,000\ \mathrm{km}}
\end{aligned}
$$

Le parcours annuel est de $73\,000\ \mathrm{km}$. Les deux motorisations sont comparées sur douze ans pour un même service.

### Q2.2
> [!INDICATION]
> Lire le sommet de la barre « VTH Diesel ». Vérifier dans quelle unité est exprimée la masse avant de passer aux tonnes.

#### Solution
Le DT2 donne pour le diesel un facteur $f_{\mathrm{d}}$ de **1 544 g d’équivalent CO₂ par kilomètre**. Avec $D$ en kilomètres et un million de grammes par tonne, la masse en tonnes vaut

$$
\begin{aligned}
M_{\mathrm{d}} &= \frac{f_{\mathrm{d}}D}{10^6} \\
&= \frac{1\,544\times876\,000}{10^6} \\
&= \boxed{1\,352{,}544\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

> [!METHODE]
> Vérifier l’ordre de grandeur avant de valider la conversion. Un peu plus de 1,5 kg par kilomètre sur près d’un million de kilomètres conduit à plus d’un million de kilogrammes, donc à plus de mille tonnes.

### Q2.3
> [!INDICATION]
> Repérer le sigle du véhicule qui stocke l’électricité dans des batteries. Garder la distance de Q2.1.

#### Solution
Pour le véhicule électrique à batteries (VEB), le DT2 indique **244 g d’équivalent CO₂ par kilomètre**. On obtient sur la même durée

$$
\begin{aligned}
M_{\mathrm{e}} &= \frac{f_{\mathrm{e}}D}{10^6} \\
&= \frac{244\times876\,000}{10^6} \\
&= \boxed{213{,}744\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

Le graphique comporte aussi deux barres « VEH ». Elles concernent les véhicules à hydrogène. Le choix de la barre vient de la technologie de stockage du Trambus.

### Q2.4
> [!INDICATION]
> Prendre le diesel comme situation de départ. On peut calculer l’économie au kilomètre avant de revenir à douze ans.

#### Solution
La masse d’équivalent CO₂ évitée en remplaçant un bus diesel par un VEB vaut

$$
\begin{aligned}
\Delta M &= M_{\mathrm{d}}-M_{\mathrm{e}} \\
&= 1\,352{,}544-213{,}744 \\
&= \boxed{1\,138{,}8\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

Le gain atteint donc **environ 1 139 tonnes par bus en douze ans**, soit 84,2 % des émissions du diesel.

En effet, les deux distances se simplifient dans le calcul du pourcentage.

$$
\begin{aligned}
g &= \frac{f_{\mathrm{d}}-f_{\mathrm{e}}}{f_{\mathrm{d}}}\times100 \\
&= \frac{1\,300}{1\,544}\times100 \\
&\approx 84{,}2\,\%
\end{aligned}
$$

> [!PIEGE]
> Diviser par les émissions du VEB répondrait à une autre question, celle du surcroît d’émissions du diesel par rapport au VEB.

### Q2.5
> [!INDICATION]
> Distinguer les effets dans une rue lors du passage du véhicule et les effets cumulés sur douze ans.

#### Solution
Le bus électrique n’émet **aucun CO₂ à l’échappement** et sa motorisation est moins bruyante. Ces avantages améliorent le confort des voyageurs et des riverains et réduisent les nuisances dont la collectivité supporte le coût.

La fabrication des batteries et la production d’électricité ont une empreinte. Le DT2 les prend en compte et le gain sur la durée de vie reste important. **Le choix du VEB est donc favorable au climat et à la qualité de vie en ville.**

> [!METHODE]
> Pour expliquer l’intérêt d’un usage intensif, distinguer la part liée à la fabrication, répartie sur l’ensemble des kilomètres, et les émissions ajoutées à chaque trajet. Une distance accrue ne fait pas diminuer à elle seule la masse totale émise.

## Partie 3 — Le Trambus est-il la meilleure solution d’un point de vue économique ?

**Rappel de cours.** Un coût moyen par voyageur rapporte le coût du service au nombre de voyages. La part des dépenses fixes par voyage diminue quand la fréquentation augmente. Il faut donc comparer les deux modes à la même abscisse.

### Q3.1
> [!INDICATION]
> Comparer l’unité de la prévision de fréquentation à celle de l’axe horizontal du DR2.

#### Solution
La fréquentation journalière moyenne du réseau est

$$
\begin{aligned}
N_{\mathrm{jour}} &= \frac{N_{\mathrm{an}}}{365} \\
&= \frac{8\,000\,000}{365} \\
&\approx \boxed{21\,918\ \text{voyageurs par jour}}
\end{aligned}
$$

Sur le DR2, cette abscisse est située à environ **22 % de l’intervalle** allant de 18 000 à 36 000 voyageurs par jour, à partir de la première graduation.

Pour placer le trait sur le graphique, on utilise la fraction de l’intervalle déjà parcourue.

$$
\frac{21\,918-18\,000}{36\,000-18\,000}\approx 0{,}218
$$

La fréquentation est celle des deux lignes réunies. Il n’y a donc aucune division par le nombre de bus.

### Q3.2
> [!INDICATION]
> Monter verticalement depuis le repère de Q3.1 et projeter chaque intersection sur l’axe des coûts.

#### Solution
À cette fréquentation, le DR2 donne les coûts suivants pour l’agglomération.

- La courbe orange du tramway indique **environ 3,40 € par voyageur**.
- La courbe bleue du Trambus indique **environ 2,90 € par voyageur**.

> [!PIEGE]
> L’ordonnée indique la dépense de la collectivité par voyage. Le graphique ne donne aucun tarif de billet. La précision de lecture est de l’ordre du dixième d’euro.

### Q3.3
> [!INDICATION]
> Fixer la fréquentation à la valeur prévue et calculer l’écart vertical entre les courbes.

#### Solution
En notant $c$ le coût par voyageur, l’économie unitaire vaut

$$
\begin{aligned}
\Delta c &= c_{\mathrm{tramway}}-c_{\mathrm{Trambus}} \\
&\approx 3{,}40-2{,}90 \\
&\approx \boxed{0{,}50\ \text{euro par voyageur}}
\end{aligned}
$$

**Le Trambus est le moins coûteux des deux modes** pour la fréquentation envisagée.

Les deux courbes se rapprochent quand le nombre de voyageurs augmente. On ne peut donc pas appliquer ce même écart à n’importe quelle fréquentation.

## Partie 4 — Les apports d’énergie électrique suffisent-ils pour les trajets aller-retour quotidiens ?

Le vendredi, huit véhicules desservent la ligne T2 entre Bayonne Marrac et Tarnos Garròs, distants de 13,3 km. L’étude commence par dimensionner une réserve d’énergie pour la journée entière. Elle examine ensuite ce qui change quand on recharge à chaque terminus.

**Rappel de cours.** La puissance est un débit d’énergie. À puissance constante, $E=P\Delta t$. Le produit de kilowatts par des heures donne des kilowattheures. La capacité de stockage fixe la quantité maximale d’énergie disponible à bord.

### Q4.1
> [!INDICATION]
> Dans la colonne du vendredi, convertir chaque plage horaire en minutes.

> [!INDICATION]
> Compter les départs d’un seul terminus, avec la borne de début incluse et celle de fin exclue.

#### Solution
Le nombre de départs par plage est le quotient de sa durée par l’intervalle entre deux départs. Pour un sens de la ligne T2, on obtient les départs suivants à partir du DT4.

```text
Plage horaire       Durée    Intervalle    Départs
De 6 h à 7 h       60 min      20 min          3
De 7 h à 19 h     720 min      15 min         48
De 19 h à minuit  300 min      30 min         10
```

En associant à chaque aller un retour et sans compter de départ à minuit, on obtient

$$
\begin{aligned}
N_{\mathrm{AR}} &= 3+48+10 \\
&= \boxed{61\ \text{allers-retours}}
\end{aligned}
$$

> [!PIEGE]
> Les trois premiers départs ont lieu à 6 h, 6 h 20 et 6 h 40. Celui de 7 h inaugure la plage suivante. Le compter aussi dans la première ajouterait un trajet fictif.

### Q4.2
> [!INDICATION]
> Répartir les allers-retours sur le parc de véhicules, puis distinguer la longueur d’un aller de celle d’un aller-retour.

#### Solution
Le nombre moyen d’allers-retours par véhicule est

$$
\begin{aligned}
\overline n &= \frac{N_{\mathrm{AR}}}{N_{\text{véhicules}}} \\
&= \frac{61}{8} \\
&= 7{,}625
\end{aligned}
$$

On dimensionne donc le service pour **8 allers-retours** par véhicule. Avec une longueur $L$ de 13,3 km par aller, le parcours journalier correspondant est

$$
\begin{aligned}
d &= 2nL \\
&= 2\times 8\times 13{,}3 \\
&= \boxed{212{,}8\ \mathrm{km}}
\end{aligned}
$$

La valeur arrondie par excès couvre les véhicules les plus sollicités. Par exemple, cinq bus assurant huit allers-retours et trois bus en assurant sept totaliseraient bien 61 allers-retours. La distance obtenue est d’environ **213 km** pour un bus assurant le maximum.

### Q4.3
> [!INDICATION]
> Employer la distance arrondie imposée pour la suite et la colonne du DT5 correspondant à la pleine charge par forte chaleur.

#### Solution
Pour ce calcul, le sujet fixe $d$ à 200 km. Au-dessus de 35 °C et à pleine charge, le DT5 donne une consommation $c$ de $3{,}7\ \mathrm{kWh/km}$. L’énergie nécessaire sans recharge intermédiaire vaut

$$
\begin{aligned}
E_{\mathrm{jour}} &= cd \\
&= 3{,}7\times200 \\
&= \boxed{740\ \mathrm{kWh}}
\end{aligned}
$$

> [!METHODE]
> Écrire les unités du produit permet de vérifier l’opération. Le kilomètre du parcours se simplifie avec le kilomètre au dénominateur de la consommation spécifique.

### Q4.4
> [!INDICATION]
> Tester si le nombre entier de batteries immédiatement inférieur au quotient suffit.

#### Solution
On note $E_{\mathrm{bat}}$ la capacité d’une batterie, soit 50 kWh. Le besoin, exprimé en nombre de batteries, vaut

$$
\begin{aligned}
\frac{E_{\mathrm{jour}}}{E_{\mathrm{bat}}} &= \frac{740}{50} \\
&= 14{,}8
\end{aligned}
$$

Il faut donc **15 batteries** pour disposer d’au moins 740 kWh sans recharge.

Quatorze batteries fourniraient 700 kWh. La quinzième porte la capacité à 750 kWh. C’est la contrainte de capacité minimale qui impose l’arrondi supérieur.

### Q4.5
> [!INDICATION]
> Reporter le rectangle représentant une batterie dans la zone 5 du DT6. Les batteries sont posées côte à côte sur un seul niveau.

#### Solution
Sur le DT6, le grand côté d’une batterie occupe la largeur de la zone 5. Dans la longueur disponible, on peut aligner trois petits côtés. Une quatrième batterie dépasserait. Le toit reçoit donc **trois batteries au maximum**, pour une capacité

$$
\begin{aligned}
E_{\max} &= 3E_{\mathrm{bat}} \\
&= \boxed{150\ \mathrm{kWh}}
\end{aligned}
$$

Cette capacité est insuffisante pour la journée entière. Il faut **recharger en cours de service** aux terminus, par biberonnage.

Le gabarit et la zone étant dessinés à la même échelle, on peut les comparer directement. La surface de la zone représente un peu plus de trois surfaces de batterie et moins de quatre. Changer l’orientation des batteries ne permettrait donc pas d’en placer une quatrième.

### Q4.6
> [!INDICATION]
> Exprimer la durée de l’arrêt en heures. Utiliser la puissance de la borne au terminus et l’énergie donnée pour un trajet simple.

#### Solution
À la puissance de 500 kW indiquée sur le DT3, on obtient pour cinq minutes de charge sans pertes

$$
\begin{aligned}
E_{\mathrm{r}} &= P\Delta t \\
&= 500\times \frac{5}{60} \\
&= \frac{125}{3}\ \mathrm{kWh} \\
&\approx \boxed{41{,}7\ \mathrm{kWh}}
\end{aligned}
$$

Le trajet consomme 47 kWh. **La recharge est partielle** et il manque environ **5,3 kWh** pour compenser chaque trajet.

La recharge restitue près de 89 % de l’énergie du trajet. Le complément provient de la réserve constituée au dépôt pendant la nuit.

> [!PIEGE]
> Le DT3 décrit deux chargeurs. Le chargeur de 50 kW fonctionne au dépôt. Le calcul d’un arrêt de cinq minutes concerne la borne rapide. À partir de cette question, la donnée de 47 kWh par trajet remplace l’estimation journalière de Q4.3.

### Q4.7
> [!INDICATION]
> Écrire la suite des événements du premier départ jusqu’à la dernière arrivée. Quel événement a lieu juste après chaque trajet ?

> [!INDICATION]
> Compter séparément les trajets déjà effectués et les recharges déjà reçues à l’instant de la dernière arrivée.

#### Solution
Huit allers-retours représentent seize trajets simples. À la dernière arrivée, quinze recharges ont déjà eu lieu. Les batteries sont pleines au départ. On note $E_0$ leur énergie initiale de 150 kWh et $E_{\mathrm{t}}$ les 47 kWh nécessaires par trajet. Il reste alors

$$
\begin{aligned}
E_{\text{arrivée}} &= E_0-16E_{\mathrm{t}}+15E_{\mathrm{r}} \\
&= 150-16\times47+15\times\frac{125}{3} \\
&= \boxed{23\ \mathrm{kWh}}
\end{aligned}
$$

Après la recharge au dernier terminus, il reste

$$
\begin{aligned}
E_{\mathrm{fin}} &= E_{\text{arrivée}}+E_{\mathrm{r}} \\
&= 23+\frac{125}{3} \\
&\approx \boxed{64{,}7\ \mathrm{kWh}}
\end{aligned}
$$

En arrondissant chaque apport à 41,7 kWh dès le départ, on retrouve les valeurs de la correction fournie, **23,5 kWh avant et 65,2 kWh après la dernière recharge**.

Le tableau permet de contrôler le décompte. Les valeurs affichées y sont arrondies au dixième après calcul.

```text
Instant               Trajets   Recharges   Énergie (kWh)
Départ du dépôt          0          0            150
Première arrivée         1          0            103
Après la 1re recharge    1          1            144,7
Dernier départ          15         15             70
Dernière arrivée        16         15             23
Après le dernier arrêt  16         16             64,7
```

> [!METHODE]
> Conserver la fraction exacte en mémoire sur la calculatrice. Un arrondi de quelques centièmes de kilowattheure sur un arrêt se répète à chacun des seize arrêts.

### Q4.8
> [!INDICATION]
> Le véhicule doit pouvoir atteindre chaque borne. Repérer le niveau d’énergie le plus bas de la journée.

#### Solution
Chaque recharge restitue moins d’énergie que le trajet précédent n’en a consommé. Les niveaux à l’arrivée diminuent donc d’un trajet au suivant. Le minimum est atteint avant la dernière recharge et vaut encore **23 kWh**. **Les huit allers-retours sont réalisables** dans les conditions de charge retenues.

> [!PIEGE]
> Un bilan positif après la dernière recharge ne prouverait pas, à lui seul, que le bus avait l’énergie nécessaire pour atteindre la borne. Le dernier départ se fait ici avec 70 kWh pour un besoin de 47 kWh.

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

**Rappel de cours.** Un solide immobile doit être en équilibre à la fois en translation et en rotation. Le moment d’une force par rapport à un point s’obtient, en valeur absolue, en multipliant son intensité par la distance perpendiculaire de ce point au support de la force.

Le repère 5.2 est absent de la correction fournie. Pour la question 5.2 de l’énoncé 2023, se reporter à Q5.3 ci-dessous.

### Q5.1
> [!INDICATION]
> Projeter chacun des trois points proposés sur l’axe horizontal. Vérifier ensuite la hauteur.

#### Solution
Le point d’abscisse $1\,830\ \mathrm{mm}$ situé à environ $2{,}1\ \mathrm{m}$ du sol est **$G_1$**. C’est le centre de gravité de la borne. Les deux autres points sont plus à gauche sur le DR3.

L’énoncé 2023 indique une ordonnée de 2 090 mm. Le dessin annoté de la correction porte 2 050 mm. Les deux lectures désignent le même point et le calcul du moment du poids ne dépendra que de l’abscisse.

### Q5.3
> [!INDICATION]
> Additionner les masses de l’enveloppe et des éléments internes.

> [!INDICATION]
> Pour tracer la force, utiliser l’échelle en newtons par centimètre donnée pour le vecteur.

#### Solution
La borne complète a une masse de 264 kg. Son poids vaut

$$
\begin{aligned}
P &= (m_{\mathrm{env}}+m_{\mathrm{int}})g \\
&= (144+120)\times9{,}81 \\
&= 2\,589{,}84\ \mathrm{N} \\
&\approx \boxed{2\,590\ \mathrm{N}}
\end{aligned}
$$

À l’échelle de 500 N par centimètre, la longueur de la flèche est

$$
\ell_P=\frac{2\,589{,}84}{500}\ \mathrm{cm}
$$

Sur le DR3, tracer en **$G_1$ une flèche verticale vers le bas de 5,2 cm**, notée $\vec P$.

> [!PIEGE]
> Le dessin de la borne est au 1/20. Cette échelle réduit les longueurs de la structure. La flèche du poids possède sa propre échelle. Lui appliquer de nouveau le facteur 1/20 la rendrait vingt fois trop courte.

### Q5.4
> [!INDICATION]
> Chercher la distance entre les deux verticales, l’une passant par le centre de gravité et l’autre par la fixation.

#### Solution
Pour le poids vertical, le bras de levier par rapport à $A$ est horizontal. On calcule

$$
\begin{aligned}
d &= x_A-x_G \\
&= 2\,500-1\,830 \\
&= \boxed{670\ \mathrm{mm}}
\end{aligned}
$$

Tracer sur le DR3 la cote **670 mm** entre $G_1$ et la verticale passant par $A$, avec une ligne de cote horizontale à deux flèches.

Au 1/20, la longueur graphique est de $33{,}5\ \mathrm{mm}$. La cote inscrite indique toujours la dimension réelle. La longueur oblique $AG_1$ serait plus grande et ne donnerait pas le bras de levier du poids.

### Q5.5
> [!INDICATION]
> Une réaction verticale en A permet-elle à elle seule de compenser l’effet de rotation du poids ?

#### Solution
La ligne d’action du poids passe à gauche de la fixation. Le poids crée autour de $A$ un moment de valeur

$$
\begin{aligned}
\lvert M_A(\vec P)\rvert &= Pd \\
&= 2\,589{,}84\times0{,}670\ \mathrm{N\,m} \\
&\approx 1{,}74\ \mathrm{kN\,m}
\end{aligned}
$$

Le sol doit transmettre une force verticale ascendante et un moment opposé à celui du poids. Il faut **une liaison encastrement en A, réalisée par ancrage dans une fondation**.

Dans le plan du DR3, le poids tend à faire tourner la borne dans le sens antihoraire. Une force appliquée en A a un moment nul en A, quelle que soit son intensité. La fixation doit donc aussi exercer un couple horaire.

## Partie 6 — Réseau informatique du Trambus

Ces quatre questions de la correction fournie exploitent le DT7. **Rappel de cours.** Une adresse IPv4 contient 32 bits. Le nombre placé après la barre oblique indique combien de bits appartiennent au préfixe du réseau. Les autres bits distinguent les interfaces dans ce réseau.

### Q6.1
> [!INDICATION]
> Délimiter le réseau à bord d’un seul véhicule et relever les adresses inscrites à côté des équipements.

#### Solution
Le DT7 identifie **quatre équipements dotés d’une adresse IP dans le bus**.

```text
Équipement            Adresse IPv4
Modem Wi-Fi           192.168.16.1
Ordinateur de bord    192.168.16.2
Badgeuse              192.168.16.9
Afficheur             192.168.16.10
```

Les antennes relais et le poste de supervision sont à l’extérieur du véhicule. Seuls les quatre équipements du tableau sont indiqués comme occupants du sous-réseau embarqué.

### Q6.2
> [!INDICATION]
> Écrire le masque associé à la longueur du préfixe. Pour obtenir l’adresse du réseau, annuler les bits réservés aux hôtes.

#### Solution
Le préfixe `/24` fixe les trois premiers octets. Le masque est **`255.255.255.0`**. En mettant le dernier octet à zéro, on obtient l’adresse de réseau **`192.168.16.0`**.

Chaque octet du masque situé entièrement dans le préfixe est formé de huit chiffres binaires égaux à 1. Sa valeur décimale est $2^8-1$, soit 255. Pour l’adresse du modem, le calcul bit à bit donne

```text
Adresse     192.168.16.1
Masque      255.255.255.0
ET logique  192.168.16.0
```

### Q6.3
> [!INDICATION]
> Compter les combinaisons des bits d’hôte. Écarter les deux adresses spéciales avant de déduire les équipements déjà présents.

#### Solution
Les huit bits d’hôte donnent 256 combinaisons. On réserve `192.168.16.0` au réseau et `192.168.16.255` à la diffusion. Parmi les 254 adresses d’hôte, quatre sont occupées.

$$
\begin{aligned}
N_{\mathrm{libres}} &= 2^8-2-N_{\text{occupées}} \\
&= 254-4 \\
&= \boxed{250}
\end{aligned}
$$

> [!PIEGE]
> L’afficheur porte le numéro 10. Cela ne signifie pas que les dix premières adresses sont prises. Les numéros 3 à 8 restent disponibles d’après le plan.

### Q6.4
> [!INDICATION]
> Comparer le nombre d’adresses disponibles à l’effectif maximal, en précisant le nombre d’appareils par personne.

#### Solution
Avec un appareil par voyageur, les 155 voyageurs demandent 155 adresses. Il en restera

$$
\begin{aligned}
N_{\mathrm{restantes}} &= N_{\mathrm{libres}}-N_{\mathrm{voyageurs}} \\
&= 250-155 \\
&= \boxed{95}
\end{aligned}
$$

**Tous les voyageurs peuvent donc recevoir une adresse IPv4 simultanément.**

Ce calcul vérifie la capacité d’adressage. Le plan seul ne renseigne ni le débit disponible ni le nombre de connexions radio que le modem peut gérer.

## Partie 7 — Le Trambus s’inscrit-il dans une démarche de développement durable ?

Cette synthèse correspond à la question 6.1 de l’énoncé 2023. Les résultats des études précédentes permettent d’argumenter sur les trois dimensions du développement durable.

### Q7.1
> [!INDICATION]
> Associer un résultat à chaque dimension du projet. Expliquer ensuite ce que la recharge au terminus change dans la conception du bus.

#### Solution
Les parcs relais et les deux lignes offrent une solution de remplacement à la voiture pour entrer dans l’agglomération. **La qualité de vie** bénéficie de la réduction du trafic et du bruit de motorisation. **Pour la collectivité**, le Trambus coûte environ 0,50 € de moins par voyageur que le tramway à la fréquentation prévue.

**Sur le plan environnemental**, le bus ne rejette pas de CO₂ à l’échappement et évite environ 1 139 t d’équivalent CO₂ sur douze ans par rapport au diesel. Le biberonnage permet d’assurer le service avec **trois batteries au lieu des quinze qu’exigerait une autonomie journalière**. Cela limite la quantité de batteries à fabriquer pour équiper le bus et la masse à déplacer. Le service dépend en contrepartie de la disponibilité des bornes à chaque terminus.

> [!METHODE]
> Pour justifier une plus-value technique, relier une fonction à une conséquence mesurable. Ici, la recharge en ligne réduit la capacité à embarquer. L’allègement qui en découle tend aussi à réduire l’énergie nécessaire aux démarrages.

## Enseignement spécifique — Innovation technologique et éco-conception

Sur le Trambus de Bayonne, le pantographe doit se déployer sous le portique, maintenir ses quatre contacts sur les rails pendant la recharge et se replier sur le toit. Les quatre études portent sur l’orientation du contacteur, l’action des ressorts, le choix du vérin et la conception du bras.

## Partie A — La cinématique du mécanisme permet-elle le respect du cahier des charges ?

**Rappel de cours.** Dans une rotation autour d’un axe fixe, chaque point extérieur à l’axe décrit un cercle dans un plan perpendiculaire à cet axe. Dans un solide indéformable, la distance entre deux points reste constante. Ces deux propriétés suffisent pour construire l’épure du DRS2.

### QA.1
> [!INDICATION]
> Lire le premier numéro comme celui du solide étudié et le second comme celui du solide de référence. Rechercher leurs liaisons sur le DTS2.

#### Solution
Le schéma cinématique du DTS2 conduit aux mouvements suivants.

- **Tringle 6 par rapport au bâti 0.** Le pivot en $G_2$ permet une **rotation autour de l’axe $(G_2,\vec y)$**.
- **Bras 1 par rapport au bâti 0.** Le pivot en $D$ permet une **rotation autour de l’axe $(D,\vec y)$**.
- **Tige 5 par rapport au corps 4.** La glissière permet une **translation rectiligne suivant $(FH)$**.

> [!PIEGE]
> Le corps du vérin peut lui-même pivoter par rapport au bâti. Pour le mouvement $5/4$, on observe la tige depuis le corps. Le déplacement de l’ensemble par rapport au toit n’intervient donc pas.

### QA.2
> [!INDICATION]
> Examiner la surface de contact dans la coupe agrandie du DTS1.

> [!INDICATION]
> Pour le tableau du DRS1, examiner séparément le déplacement du centre et la possibilité de tourner autour de chaque axe.

#### Solution
La coupe du DTS1 montre une surface sphérique logée dans une portée de même centre à l’extrémité de la tringle. Le centre reste commun aux pièces 6 et 2 tandis que la tringle peut changer d’orientation. La liaison $L_{6/2}$ est donc une **rotule de centre $B_1$**.

Le tableau du DRS1 se complète avec 0 pour une mobilité bloquée et 1 pour une mobilité permise.

```text
Axe     Translation    Rotation
 x           0             1
 y           0             1
 z           0             1
```

La liaison isolée possède trois degrés de liberté. Le reste du mécanisme contraint le mouvement d’ensemble. Le fait de tracer les positions dans un plan ne réduit pas à un seul le nombre de rotations permises par la rotule isolée.

### QA.3
> [!INDICATION]
> Pour chaque point mobile, choisir le solide qui le relie directement à un pivot fixe du bâti.

#### Solution
Sur le DRS2, les axes des deux pivots sont perpendiculaires au plan du dessin. On trace au compas deux arcs dans le sens du déploiement.

- **$T_{A,1/0}$** est l’arc de centre **$D$** et de rayon **$DA$** passant par A.
- **$T_{B_1,6/0}$** est l’arc de centre **$G_2$** et de rayon **$G_2B_1$** passant par l’extrémité mobile de la tringle.

Les deux points se déplacent vers le haut et la gauche sur la vue du DRS2.

> [!METHODE]
> Le rayon de la seconde trajectoire est la distance en ligne droite entre les articulations de la tringle. Même si la tringle est coudée, il suffit d’ouvrir le compas de $G_2$ à $B_1$.

### QA.4
> [!INDICATION]
> Repérer l’origine de l’angle de déploiement et le rayon qui reste constant pendant la montée.

#### Solution
Dans la position intermédiaire du DRS2, le bras fait $30^\circ$ avec l’horizontale. En position déployée, il fait $60^\circ$. Tracer depuis $D$ la demi-droite montante à $60^\circ$ vers la droite. **Son intersection avec l’arc de centre $D$ tracé en QA.3 est $A'$.**

$$
DA'=DA
$$

Le bras tourne donc encore de $30^\circ$. Une vérification graphique consiste à projeter $A'$ sur l’horizontale de $D$. La distance horizontale obtenue doit être la moitié de $DA$, puisque $\cos 60^\circ=0{,}5$.

### QA.5
> [!INDICATION]
> Le point recherché appartient à la fois à la tringle et au contacteur. Quelle longueur conserve chacune de ces pièces ?

> [!INDICATION]
> Utiliser le point qui vient d’être construit comme centre d’un second arc. Choisir l’intersection compatible avec le montage initial.

#### Solution
La tringle 6 impose la première distance et le contacteur rigide 2 impose la seconde.

$$
G_2B'_1=G_2B_1
$$

$$
A'B'_1=AB_1
$$

Tracer l’arc de centre $A'$ et de rayon $AB_1$. À son intersection avec la trajectoire de $B_1$, retenir **$B'_1$ à droite et légèrement au-dessous de $A'$**, comme sur la position déployée du DTS2.

> [!METHODE]
> Deux distances fixées à partir de deux centres distincts conduisent en général à deux intersections. Suivre le mouvement depuis la position intermédiaire permet d’écarter celle qui demanderait de changer le montage.

### QA.6
> [!INDICATION]
> La remarque du DRS2 décrit le triangle solidaire du contacteur. Quelles distances peut-on reporter depuis ses deux sommets déjà placés ?

> [!INDICATION]
> Conserver le même côté de la droite orientée qui relie les deux premiers sommets.

#### Solution
Le triangle $AB_1C$ est indéformable. Tracer un premier arc de centre $A'$ et de rayon $AC$. Tracer ensuite un arc de centre $B'_1$ et de rayon $B_1C$.

**L’intersection située au-dessus de $A'$ donne $C'$**. Ce choix conserve l’orientation du triangle initial. On y retrouve l’angle $\widehat{C'A'B'_1}$ de $121{,}5^\circ$ indiqué sur le DRS2.

On peut aussi reporter au rapporteur l’angle de $121{,}5^\circ$ à partir de la demi-droite $[A'B'_1)$, du côté du contacteur. Il reste alors à placer $C'$ à la distance $AC$ de $A'$.

> [!PIEGE]
> Tracer directement une verticale par $A'$ imposerait à l’avance la propriété que la question suivante demande de vérifier.

### QA.7
> [!INDICATION]
> Comparer la droite passant par les deux points de l’axe du contacteur à l’horizontale du bâti.

#### Solution
Sur l’épure obtenue, $C'$ se trouve à la verticale de $A'$ à la précision du tracé. La droite $(A'C')$ fait **environ $90^\circ$ avec l’horizontale**, soit un écart à la verticale voisin de $0^\circ$. **Le contacteur est vertical en position déployée**, conformément à l’exigence de connexion.

L’angle de $60^\circ$ concerne le bras $DA'$. Celui de $121{,}5^\circ$ est un angle intérieur du contacteur. La grandeur à contrôler ici est l’orientation du contacteur par rapport au bâti.

### QA.8
> [!INDICATION]
> Comparer les trois courbes de vitesse du DTS3. Repérer la grandeur que l’actionneur peut directement imposer pendant le repliement.

#### Solution
Au repliement, le vérin électrique entraîne le mécanisme. Le DTS3 montre que la **vitesse de translation de la tige est constante**, alors que la vitesse angulaire du bras et la vitesse verticale du contacteur varient avec la position. Il est donc logique d’imposer la vitesse de la tige à la simulation et de calculer les deux autres vitesses à partir de la géométrie du mécanisme.

La courbe de vitesse angulaire passe par un minimum, tandis que la vitesse verticale du contacteur devient de plus en plus négative. Une même avance de tige pendant deux intervalles de temps égaux peut ainsi produire deux descentes différentes du contacteur.

## Partie B — Quelle est l’utilité des ressorts pour le fonctionnement du pantographe ?

En position déployée, le vérin n’exerce aucun effort sur le bras. Le cahier des charges impose un effort presseur d’au moins 250 N au contact avec le portique.

**Rappel de cours.** Pour un solide de poids négligeable en équilibre sous deux forces, celles-ci ont le même support, la même intensité et des sens opposés. Pour un ressort de traction dans son domaine linéaire, l’intensité de l’effort est proportionnelle à l’allongement.

### QB.1
> [!INDICATION]
> Isoler un ressort, puis identifier ses deux attaches sur le DRS3.

#### Solution
Un ressort est en équilibre sous les actions de ses deux attaches, son poids étant négligé. Ces actions sont opposées et colinéaires. Leur support commun passe donc par les deux attaches.

Sur le DRS3, tracer **la droite $(E_2K)$**, direction de la résultante $\vec F_{3\to1}$ des deux ressorts sur le bras dans le plan de l’étude.

> [!METHODE]
> L’équilibre des forces impose deux vecteurs opposés. Si leurs droites d’action étaient parallèles et distinctes, il subsisterait un couple. L’équilibre en rotation impose donc le même support.

### QB.2
> [!INDICATION]
> Lire la cote de longueur sur le DRS3 et la comparer à la longueur libre.

> [!INDICATION]
> Garder les longueurs en millimètres avec la raideur donnée. Les deux ressorts identiques subissent le même allongement.

#### Solution
Le ressort passe de sa longueur libre $L_0$ de 267 mm à une longueur $L$ de 325 mm. Son allongement est de 58 mm. Avec la raideur $k$ de 27 N/mm, un ressort exerce

$$
\begin{aligned}
F_{\mathrm{un}} &= k(L-L_0) \\
&= 27\times(325-267)\ \mathrm{N} \\
&= \boxed{1\,566\ \mathrm{N}}
\end{aligned}
$$

Les deux actions de même direction et de même sens s’ajoutent. L’intensité à inscrire en bas de la colonne des ressorts du DRS3 est

$$
\begin{aligned}
F_{3\to1} &= 2F_{\mathrm{un}} \\
&= \boxed{3\,132\ \mathrm{N}}
\end{aligned}
$$

> [!PIEGE]
> La longueur à vide est celle pour laquelle le ressort n’exerce aucune traction dans ce modèle. La formule qui multiplierait la raideur par la longueur totale donnerait une force non nulle même au repos.

### QB.3
> [!INDICATION]
> Un ressort étiré tend à rapprocher ses deux extrémités. Sur quelle pièce faut-il représenter son action ?

> [!INDICATION]
> Pour contrôler le sens, examiner le signe de la composante horizontale de la réaction du bâti.

#### Solution
Le ressort étiré tire l’attache du bras vers l’attache fixe. À l’échelle de 1 000 N par centimètre, la longueur à tracer est

$$
\begin{aligned}
\ell_F &= \frac{F_{3\to1}}{1\,000\ \mathrm{N/cm}} \\
&= 3{,}132\ \mathrm{cm}
\end{aligned}
$$

En **$E_2$**, tracer sur $(E_2K)$ une flèche de **3,13 cm orientée vers $K$**, vers la droite et légèrement vers le haut. La composante horizontale positive compense celle du bâti, de $-3\,130\ \mathrm{N}$.

On peut contrôler les deux composantes avec le tableau du DRS3. En position déployée, l’équilibre du bras impose

$$
\vec F_{3\to1}+\vec F_{0\to1}+\vec F_{2\to1}=\vec 0
$$

Dans les axes du tableau, on déduit des valeurs arrondies

$$
\begin{aligned}
F_{3\to1,x} &\approx 3\,130\ \mathrm{N} \\
F_{3\to1,y} &\approx (256-169)\ \mathrm{N} \\
&\approx 87\ \mathrm{N}
\end{aligned}
$$

Ce résultat confirme le sens de la traction. La flèche rouge dirigée vers la gauche sur le DRS3 de la correction fournie est inversée.

### QB.4
> [!INDICATION]
> Suivre l’évolution de la distance entre les attaches pendant le repliement.

> [!INDICATION]
> En translation, exprimer la puissance mécanique en fonction de l’effort axial et de la vitesse de la tige.

#### Solution
Pendant le repliement, la distance $KE_2$ augmente. Les ressorts s’allongent et leur traction augmente. Le vérin travaille contre cette traction. La simulation confirme que **l’effort moteur augmente** pendant la fermeture.

Pour une force dans le sens du déplacement de la tige, la puissance mécanique est

$$
P_{\text{méc}}=F_{\text{vérin}}v_{\mathrm{tige}}
$$

La vitesse de tige étant constante dans le modèle, **la puissance augmente avec l’effort**.

Pour calculer une puissance en watts, il faudrait exprimer la vitesse en mètres par seconde et la force en newtons. Ici, la tendance des courbes suffit. L’énergie que le vérin fournit sert notamment à étirer les ressorts.

### QB.5
> [!INDICATION]
> Chercher quel élément peut restituer l’énergie accumulée au repliement et quel élément règle la durée de la montée.

#### Solution
Au déploiement, les ressorts se raccourcissent et entraînent le bras. **Le vérin accompagne et régule la montée** en contrôlant la vitesse de sa tige, supposée constante dans le modèle. Une fois le contact établi, le vérin n’a plus à fournir l’effort de maintien.

Sans régulation, la détente des ressorts risquerait de produire une arrivée brutale au contact des rails.

### QB.6
> [!INDICATION]
> Examiner successivement la montée et le maintien en position haute. Sur le DRS3, identifier l’action mécanique au contacteur.

#### Solution
**Les ressorts assurent le déploiement puis le maintien du contact électrique.** Le DRS3 donne en $A$ une action verticale du contacteur sur le bras de 256 N vers le bas. Par action réciproque, le bras pousse le contacteur vers le haut avec 256 N. Dans le modèle, l’effort presseur satisfait l’exigence de 250 N avec **6 N de marge**.

> [!PIEGE]
> La traction de 3 132 N est appliquée près du pivot du bras, en $E_2$. L’effort transmis en $A$ s’exerce beaucoup plus loin du pivot. Les bras de levier diffèrent. C’est la force transmise au contacteur qu’il faut comparer au seuil de 250 N.

## Partie C — Quel vérin choisir pour assurer la fermeture du pantographe ?

**Rappel de cours.** Un vérin se choisit en tenant compte de sa charge admissible, de sa vitesse sous charge, de sa course et de son alimentation. Le DTS3 décrit le mouvement simulé. Le DTS4 donne les performances des modèles disponibles.

### QC.1
> [!INDICATION]
> Lire l’abscisse finale de la courbe de course du DTS3. La comparer aux deux bornes de l’intervalle imposé.

#### Solution
La course de la tige s’achève à **4,28 s**. Cette durée est supérieure à 3 s et inférieure à 5 s. **Le repliement simulé respecte le cahier des charges.**

Il reste 0,72 s avant la limite supérieure. Le DTS3 décrit le repliement seul. La durée de déploiement devrait être vérifiée sur la phase correspondante.

### QC.2
> [!INDICATION]
> Choisir la courbe dont l’ordonnée est en newtons, puis chercher son point le plus haut.

#### Solution
L’effort du vérin croît pendant le repliement. Il est maximal à la fin de la course, à 4,28 s. Le DTS3 donne

$$
\boxed{F_{\max}=4\,474\ \mathrm{N}}
$$

La valeur initiale est voisine de 2 023 N. Dimensionner le vérin sur cette seule valeur conduirait à retenir des modèles incapables d’achever la fermeture.

### QC.3
> [!INDICATION]
> Dans le tableau du DTS4, lire séparément les charges admissibles des vis de type A et B.

> [!INDICATION]
> À ce stade, ne filtrer que sur l’effort maximal. Contrôler les deux colonnes annonçant la même charge.

#### Solution
La charge admissible doit atteindre au moins $4\,474\ \mathrm{N}$. La correction fournie retient **`DAxx-10B65` et `DAxx-21B65`**. Le tableau du DTS4 de 2023 permet aussi de retenir `DAxx-20B65` sur le seul critère d’effort.

```text
Famille       Charge admissible     Marge
DAxx-10B65          4 500 N            26 N
DAxx-20B65          4 500 N            26 N
DAxx-21B65          6 800 N         2 326 N
```

Les autres modèles du tableau ne dépassent pas 2 250 N.

Les colonnes 10 et 20 donnent deux charges selon le type de vis. Il faut lire la ligne B pour la vis à billes. Le tableau des charges indique quelles familles supportent l’effort. La courbe vitesse-charge sert ensuite à les départager.

### QC.4
> [!INDICATION]
> Sur le DTS3, distinguer la plus grande ordonnée de déplacement et l’écart entre les deux positions extrêmes.

> [!INDICATION]
> Calculer aussi la course correspondant à la vitesse constante annoncée. Chercher la plus petite course standard qui couvre le déplacement.

> [!INDICATION]
> Sur le DTS4, relever la vitesse près de la charge maximale. Compléter le code avec la tension et la course divisée par dix.

#### Solution
La courbe de vitesse du DTS3 indique **22 mm/s**. La courbe de déplacement passe de $-21{,}5\ \mathrm{mm}$ à un maximum de $61{,}7\ \mathrm{mm}$. La course lue sur cette seconde courbe est donc

$$
\begin{aligned}
c &= x_{\max}-x_{\min} \\
&= \bigl(61{,}7-(-21{,}5)\bigr)\ \mathrm{mm} \\
&= \boxed{83{,}2\ \mathrm{mm}}
\end{aligned}
$$

Les deux courbes ne concordent pas exactement. À vitesse constante de 22 mm/s pendant 4,28 s, on obtiendrait

$$
\begin{aligned}
c_v &= v\Delta t \\
&= 22\times4{,}28\ \mathrm{mm} \\
&= 94{,}16\ \mathrm{mm}
\end{aligned}
$$

Dans les deux cas, la plus petite course standard suffisante est **100 mm**, soit le suffixe `M10`. Les familles 20B65 et 21B65 restent sous 16 mm/s. Parmi les modèles compatibles avec l’effort, seul le 10B65 atteint 22 mm/s sur une partie de la plage de charge. Sous 24 V, le choix proposé est donc **`DA24-10B65M10`**.

**Réserve sur la vitesse.** À 4 474 N, la courbe du 10B65 donne environ 19 à 20 mm/s. Le catalogue ne garantit donc pas 22 mm/s constants jusqu’à l’effort maximal.

Le contrôle par la pente du graphe de déplacement fournit une autre indication.

$$
\begin{aligned}
v_{\mathrm{moy}} &= \frac{c}{\Delta t} \\
&= \frac{83{,}2}{4{,}28}\ \mathrm{mm/s} \\
&\approx 19{,}4\ \mathrm{mm/s}
\end{aligned}
$$

Une telle vitesse moyenne est compatible avec la course lue et le temps de fermeture demandé. Pour vérifier la durée réelle avec le vérin choisi, il faudrait tenir compte de la variation de vitesse avec la charge tout au long du mouvement.

> [!METHODE]
> Lire la référence par groupes. Le groupe `24` indique la tension, `10B65` désigne la famille à vis à billes et `M10` code une course disponible de 100 mm. La tige n’a pas à parcourir toute cette course à chaque cycle.

## Partie D — Comment dimensionner le bras du pantographe ?

Le DTS5 compare deux bras en U, l’un en tôle pleine de 1,5 mm, l’autre en tôle ajourée de 2 mm. L’augmentation de l’épaisseur compense en partie l’enlèvement de matière.

**Rappel de cours.** Pour vérifier la résistance à la plastification, on compare la contrainte maximale à la limite d’élasticité de l’acier. Pour comparer les rigidités sous un même chargement, on examine les déplacements. Un déplacement maximal plus faible traduit ici une plus grande rigidité.

### QD.1
> [!INDICATION]
> Chercher la valeur repérée par la flèche sous les cartes de contraintes. Décoder l’écriture scientifique.

#### Solution
L’acier est commun aux deux bras. La valeur indiquée sous les échelles de contraintes du DTS5 est à reporter en tête du DRS4.

$$
\begin{aligned}
R_e &= 2{,}827\times10^2\ \mathrm{MPa} \\
&= \boxed{282{,}7\ \mathrm{MPa}}
\end{aligned}
$$

> [!PIEGE]
> Le haut de la barre colorée correspond à la contrainte maximale atteinte lors de cette simulation. La limite d’élasticité caractérise le matériau et reste la même pour les deux géométries.

### QD.2
> [!INDICATION]
> Lire les maxima sur les échelles de chaque simulation en vérifiant les unités.

> [!INDICATION]
> Calculer combien de fois la contrainte maximale est contenue dans la limite d’élasticité.

#### Solution
Le coefficient de sécurité vis-à-vis de la limite d’élasticité est

$$
s=\frac{R_e}{\sigma_{\max}}
$$

Pour les deux formes, on obtient

$$
\begin{aligned}
s_{\mathrm{plein}} &= \frac{282{,}7}{74{,}23} \\
&\approx 3{,}81 \\
s_{\text{ajouré}} &= \frac{282{,}7}{71{,}98} \\
&\approx 3{,}93
\end{aligned}
$$

**Tableau du DRS4 complété**

```text
Grandeur                 Tôle pleine    Tôle ajourée
Contrainte maximale        74,23 MPa       71,98 MPa
Déplacement maximal        2,196 mm        1,794 mm
Masse du DRS4 fourni          15 kg           14 kg
Masse du DTS5 de 2023         23 kg           19 kg
Coefficient de sécurité      3,8             3,9
```

Les deux versions donnent les mêmes contraintes et déplacements. **Pour remplir le DRS4 de l’épreuve 2023, les masses à relever sur son DTS5 sont 23 kg et 19 kg.**

Les cartes « von Mises » donnent les contraintes en mégapascals, celles marquées « URES » le déplacement résultant en millimètres. Les deux contraintes intervenant dans le quotient ont la même unité. Le coefficient de sécurité est donc sans dimension.

> [!METHODE]
> Pour comparer deux cartes, lire les valeurs des légendes. La zone rouge de chaque modèle désigne son propre maximum et les deux échelles peuvent différer.

### QD.3
> [!INDICATION]
> Comparer successivement les coefficients de sécurité, les déplacements à charge égale et les masses d’un même document.

#### Solution
Les deux bras travaillent dans le domaine élastique, avec des coefficients de sécurité proches. Le bras ajouré est légèrement moins contraint. Sous le même chargement, son déplacement maximal diminue de

$$
\begin{aligned}
\Delta u &= u_{\mathrm{plein}}-u_{\text{ajouré}} \\
&= (2{,}196-1{,}794)\ \mathrm{mm} \\
&= 0{,}402\ \mathrm{mm}
\end{aligned}
$$

Cette baisse représente **18,3 %** du déplacement du bras plein. Le bras ajouré est donc plus rigide. Il est aussi plus léger de 1 kg selon le DRS4 fourni, ou de 4 kg selon le DTS5 de 2023. **Je retiens le bras en tôle ajourée de 2 mm**, plus léger et plus rigide à résistance comparable.

On calcule la réduction relative du déplacement en prenant le bras plein comme référence.

$$
\begin{aligned}
r_u &= \frac{\Delta u}{u_{\mathrm{plein}}}\times100 \\
&= \frac{0{,}402}{2{,}196}\times100 \\
&\approx 18{,}3\,\%
\end{aligned}
$$

> [!PIEGE]
> Ce pourcentage mesure la baisse du déplacement. La rigidité varie en sens inverse du déplacement à effort donné. Le gain observé concerne le bras ajouré de 2 mm dans son ensemble, car l’épaisseur et la forme ont changé simultanément.

## Bilan

**Pour juger le projet**, rapporter les données au bon service rendu. Le coût du Trambus se compare à celui du tramway pour une même fréquentation. Son empreinte se compare à celle du diesel pour le même kilométrage. Ces deux comparaisons sont favorables au Trambus.

**Pour vérifier l’autonomie**, dresser la chronologie des trajets et des recharges. Les 23 kWh encore disponibles à la dernière arrivée valident le service dans le modèle. Cette méthode s’applique à tout véhicule dont on recharge la batterie en cours de journée.

**Pour contrôler le mécanisme**, reporter les longueurs des solides avant de mesurer un angle, puis isoler le bras pour identifier la force à comparer au cahier des charges. Les 256 N transmis au contacteur assurent le maintien requis. Les 4,28 s simulées satisfont l’exigence de durée du repliement. Le choix du vérin demande encore de vérifier la vitesse sous charge.

**Pour comparer deux conceptions**, examiner séparément la résistance, la rigidité et la masse. La tôle ajourée conserve une marge élastique proche de celle de la tôle pleine tout en réduisant le déplacement maximal et la masse.

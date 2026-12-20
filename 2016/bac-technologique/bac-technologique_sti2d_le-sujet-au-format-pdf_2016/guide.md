# Bac technologique STI2D — Le sujet au format pdf 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c5a69723cbdad70091adbd3621b1b66a6cc49cba#diff-67e524d3d8ecd8f5f1180033a8c5063d97362928b65a0eb74c4f902836ea22f7) |

## Présentation du sujet

Comment une même installation peut-elle alimenter un réseau de chauffage urbain et produire de l’électricité ? L’épreuve d’**enseignements technologiques transversaux** (16ET2DMLR3, coefficient 8) prend pour exemple la centrale biomasse de Metz, qui couvre les besoins en électricité de 10 000 ménages et en chauffage de l’équivalent de 20 000 logements.

Les deux parties sont indépendantes. L’épreuve dure **4 h**, calculatrice autorisée, sans document personnel. On peut répartir le temps ainsi.

| Étude | Questions | Temps proposé | Travail principal |
|---|---|---|---|
| Environnement et cogénération | Q1.1 à Q1.9 | 1 h 10 | Exploiter le DT1, établir un bilan de puissance et compléter le DR1 |
| Transport des plaquettes | Q1.10 à Q1.14 | 35 min | Passer de la rotation à un débit volumique |
| Alarme et télésurveillance | Q1.15 à Q1.22 | 1 h 15 | Lire deux spectres, décoder une adresse, reporter la cellule sur le DR2 et calculer un débit vidéo |
| Support du groupe turbo-alternateur | Q2.1 à Q2.8 | 1 h | Coter le DR3, lire les efforts d’appui et vérifier la pression au sol |

Les questions documentaires Q1.1, Q1.4 et Q1.17 sont accessibles directement. Les passages délicats sont le changement d’unités en Q1.6, le repérage de l’adresse source en Q1.19 et la lecture du saut d’effort tranchant en Q2.3. Une difficulté sur ce dernier point n’empêche pas de poursuivre, car le sujet fixe les charges de tête pour la suite. Prévoir de relire les trois conclusions de cinq lignes et de joindre **DR1 à DR3** à la copie.

## Partie 1 — L’impact environnemental

**Rappel de cours.** Un bilan carbone dépend des étapes incluses dans l’étude. La croissance de l’arbre retire du carbone de l’atmosphère, puis la combustion du bois en restitue. Les engins qui préparent et transportent le combustible consomment aussi de l’énergie. La qualité de l’air, quant à elle, dépend notamment des particules et des gaz rejetés localement.

### Q1.1

> [!INDICATION]
> Relever dans le premier article du DT1 ce qui concerne la gestion de la forêt, puis ce qui concerne la combustion. Repérer les conditions auxquelles ces avantages sont annoncés.

#### Solution

Une exploitation raisonnée permet **l’entretien et le renouvellement des boisements**. Les arbres protègent du vent et limitent l’érosion des sols. Les peuplements contribuent aussi à l’épuration des eaux chargées en nitrates et peuvent être entretenus en préservant la biodiversité.

En remplaçant une partie des hydrocarbures, le bois évite de mobiliser autant de carbone fossile. Les arbres qui repoussent absorbent à nouveau du $\mathrm{CO_2}$. Ce bénéfice suppose le renouvellement de la ressource.

Le DT1 décrit le bois propre comme dépourvu de chlore et de soufre. Il indique qu’une **combustion bien maîtrisée dans un équipement moderne** limite les émissions de monoxyde de carbone, d’oxydes d’azote, de composés organiques volatils et de poussières.

### Q1.2

> [!INDICATION]
> Suivre les plaquettes depuis la forêt jusqu’au foyer de la chaudière. À quelles étapes faut-il faire fonctionner un moteur ?

#### Solution

Une tronçonneuse ou une abatteuse coupe le bois. Des engins le débardent, puis il faut le broyer, le charger et le transporter. À la centrale, le chargeur reprend et mélange les résidus avant de remplir le hall. Le fonctionnement de ces machines, en particulier la combustion de carburants fossiles, ajoute des émissions à celles du bois.

L’excédent de 5 % se rapporte à la quantité de $\mathrm{CO_2}$ captée par l’arbre durant sa croissance. Pour 100 unités captées, le bilan annoncé correspond ainsi à 105 unités rejetées sur l’ensemble du cycle.

**Réduire la distance de livraison diminue la consommation de carburant des camions** à tonnage transporté égal. C’est l’intérêt des plaquettes forestières collectées dans un rayon de 100 km autour de Metz.

> [!PIEGE]
> Les 5 % concernent le bilan du cycle de vie. Le sujet ne précise pas la part de cet excédent imputable à chaque opération.

### Q1.3

> [!INDICATION]
> Chercher dans l’exemple de l’ADEME la donnée qui permet de calculer l’émission annuelle d’une seule voiture.

> [!INDICATION]
> Exprimer les deux masses dans la même unité avant de chercher combien de fois la plus petite est contenue dans la plus grande.

#### Solution

Chaque kilomètre parcouru produit en moyenne 127 g de $\mathrm{CO_2}$ dans l’exemple du DT1. La distance annuelle par véhicule est de 15 000 km. Une tonne contient un million de grammes.

$$
\begin{aligned}
m_{\mathrm{auto}} &= e\,d \\
&= 127\times15\,000\ \mathrm{g} \\
&= 1\,905\,000\ \mathrm{g} \\
&= 1{,}905\ \mathrm{t}
\end{aligned}
$$

Le nombre d’équivalents véhicules vaut alors

$$
\begin{aligned}
N &= \frac{m_{\text{évitée}}}{m_{\mathrm{auto}}} \\
&= \frac{57\,000}{1{,}905} \\
&\approx 29\,921
\end{aligned}
$$

L’économie équivaut donc aux émissions d’**environ 30 000 voitures pendant un an** à raison de 15 000 km chacune.

> [!METHODE]
> Un contrôle mental suffit pour l’ordre de grandeur. Chaque voiture émet un peu moins de 2 tonnes par an. Le nombre trouvé doit donc être légèrement supérieur à la moitié de 57 000. L’exemple du DT1 donne déjà un nombre de véhicules arrondi.

### Q1.4

> [!INDICATION]
> Dans le dernier extrait du DT1, distinguer les polluants cités de l’équipement qui limite leur rejet.

#### Solution

L’article de l’AFP rapporte le rôle des **particules fines** et des **oxydes d’azote** dans la pollution de l’air. Les fumées du bois doivent donc être traitées même lorsque le bilan carbone est favorable.

Une chaufferie collective concentre les fumées en un lieu où l’on peut installer, exploiter et entretenir un dispositif de traitement performant. Le coût du même équipement pour chaque logement explique l’avantage de la **production centralisée avec distribution de la chaleur par réseau**.

## Partie 1 (suite) — La performance énergétique

**Rappel de cours.** Une puissance exprime une énergie transférée par unité de temps. Le rendement rapporte la puissance utile à la puissance absorbée. La cogénération fournit deux produits utiles, l’électricité et la chaleur livrée aux usagers. Pour comparer des installations, il faut conserver les deux productions demandées.

### Q1.5

> [!INDICATION]
> Partir de la vapeur haute pression sur le DR1. Quel organe possède à la fois une sortie mécanique et une sortie de vapeur à plus basse pression ?

> [!INDICATION]
> Suivre ensuite la vapeur détendue jusqu’au réseau de chauffage. Pour chaque perte, rechercher un échauffement ou un frottement.

#### Solution

La chaudière reçoit du bois et fournit de la vapeur haute pression. En se détendant dans la turbine, la vapeur met l’arbre en rotation. L’alternateur reçoit le couple moteur et produit l’électricité. La vapeur en sortie de turbine est encore chaude. L’échangeur transfère cette chaleur à l’eau du chauffage urbain, puis l’eau du circuit de production revient vers la chaudière.

| Case du DR1 | Réponse à inscrire | Justification |
|---|---|---|
| Flèche d’entrée de la chaudière | **Biomasse, bois et plaquettes** | Le combustible fournit l’énergie chimique. |
| À gauche de l’alternateur | **Turbine à vapeur** | Elle entraîne l’arbre. |
| Avant le réseau de chauffage | **Échangeur de chaleur** | Il transfère de l’énergie entre deux circuits. |
| Sous la chaudière | **Pertes thermiques** | Les fumées et les parois cèdent de la chaleur. |
| Sous l’alternateur | **Pertes thermiques et mécaniques** | Les bobinages chauffent par effet Joule et les pièces en rotation subissent des frottements. |

> [!METHODE]
> Dans un schéma de conversion, lire l’entrée et la sortie de chaque bloc. La vapeur basse pression qui alimente l’échangeur constitue une ressource pour le chauffage. La classer parmi les pertes de la turbine ferait disparaître l’intérêt de la cogénération.

### Q1.6

> [!INDICATION]
> Le PCI indique l’énergie fournie par un kilogramme de mélange. Chercher combien de kilogrammes entrent dans la chaudière pendant une heure.

> [!INDICATION]
> Observer ce qui reste après simplification des kilogrammes et des heures dans le produit des unités.

#### Solution

On appelle PCI l’énergie libérée par la combustion d’une unité de masse sans récupération de la chaleur de condensation de la vapeur d’eau. Il est donné ici en kWh par kilogramme. Le débit horaire de bois doit donc être exprimé en kilogrammes par heure.

$$
\begin{aligned}
\dot m &= 21{,}72\times1\,000\ \mathrm{kg/h} \\
&= 21\,720\ \mathrm{kg/h}
\end{aligned}
$$

Chaque kilogramme apportant 2,36 kWh, on obtient la puissance absorbée par la chaudière.

$$
\begin{aligned}
P_{\mathrm{abs}} &= \mathrm{PCI}\times\dot m \\
&= 2{,}36\times21\,720\ \mathrm{kW} \\
&= 51\,259{,}2\ \mathrm{kW} \\
&\approx \boxed{51{,}3\ \mathrm{MW}}
\end{aligned}
$$

Le DT2 reprend cette valeur arrondie. Le rendement de la chaudière s’applique ensuite pour déterminer ce qui est transmis à la vapeur.

> [!PIEGE]
> Le kWh est une unité d’énergie. Un apport de 1 kWh chaque heure correspond à une puissance de 1 kW. Diviser encore par 3 600 introduirait une conversion en trop.

### Q1.7

> [!INDICATION]
> Repérer dans le DT2 les deux termes de pertes du groupe turbo-alternateur et la consommation des auxiliaires. Ramener toutes les puissances en kW.

> [!INDICATION]
> Partir du rendement de la chaudière indiqué dans la question. Quelle part de la puissance du combustible les postes précédents représentent-ils ?

#### Solution

Sur 100 unités d’énergie du combustible, la chaudière en transmet 87,78 à la vapeur. Les 12,22 unités perdues à la chaudière sont donc déjà déduites. Le calcul demandé retranche ensuite les pertes du GTA et la consommation des auxiliaires, en les rapportant à la même puissance de départ.

Le DT2 distingue une perte de 553 kW et une perte de 74,2 kW liée aux fuites aux garnitures.

$$
\begin{aligned}
P_{\mathrm{pertes\,GTA}} &= (553+74{,}2)\ \mathrm{kW} \\
&= 627{,}2\ \mathrm{kW}
\end{aligned}
$$

Avec 1 085 kW pour les auxiliaires et 51 300 kW de puissance absorbée, on applique l’expression de la page 5.

$$
\begin{aligned}
\eta_{\mathrm{cog}} &= \eta_{\text{chaudière}}-\frac{P_{\mathrm{pertes\,GTA}}+P_{\mathrm{aux}}}{P_{\mathrm{abs}}} \\
&= 0{,}8778-\frac{627{,}2+1\,085}{51\,300} \\
&\approx 0{,}8444
\end{aligned}
$$

**La formule du sujet conduit à 84,44 %.** Le rendement de 85 % imprimé sur le DR1 peut aussi se retrouver en utilisant les puissances utiles qui y sont inscrites.

$$
\begin{aligned}
\eta_{\mathrm{DR1}} &= \frac{P_{\text{électricité}}+P_{\text{chaleur}}}{P_{\mathrm{abs}}} \\
&= \frac{9\,500+34\,105}{51\,300} \\
&= 0{,}85
\end{aligned}
$$

L’écart atteint environ 0,56 point de pourcentage. On conserve le résultat de la formule pour la Q1.7 et les puissances du DR1 pour la comparaison de la Q1.8.

### Q1.8

> [!INDICATION]
> Pour chacune des deux filières, le DR1 donne la sortie et le rendement. Remonter la flèche depuis la sortie pour retrouver l’entrée.

#### Solution

Un rendement inférieur à un indique que la puissance de départ est plus grande que la puissance utile. En isolant la puissance de départ dans la définition du rendement, on obtient

$$
P_{\text{départ}}=\frac{P_{\text{utile}}}{\eta}
$$

Pour l’électricité, la centrale séparée transforme la moitié de la puissance du combustible en puissance électrique. Pour le chauffage, la chaudière en restitue 93 %.

| Case du DR1 | Puissance utile | Rendement | Calcul en kW | Inscription |
|---|---|---|---|---|
| Combustible de la centrale | 9 500 kW | 50 % | $9\,500/0{,}50$ | **19 000 kW** |
| Combustible de la chaudière | 34 105 kW | 93 % | $34\,105/0{,}93$ | **36 672 kW** |
| Total des entrées | | | $19\,000+36\,672$ | **55 672 kW** |

Pour les mêmes usagers, les filières séparées mobilisent donc 55 672 kW, contre 51 300 kW en cogénération. Le gain s’évalue en prenant la production séparée comme référence.

$$
\begin{aligned}
\Delta P &= P_{\text{séparé}}-P_{\mathrm{cog}} \\
&\approx (55\,672-51\,300)\ \mathrm{kW} \\
&\approx 4\,372\ \mathrm{kW}
\end{aligned}
$$

$$
\begin{aligned}
g &= \frac{\Delta P}{P_{\text{séparé}}} \\
&\approx \frac{4\,372}{55\,672} \\
&\approx \boxed{7{,}85\,\%}
\end{aligned}
$$

> [!METHODE]
> Vérifier l’économie à partir des pertes. Chaque système livre 43 605 kW utiles au total. Les pertes atteignent donc environ 12 067 kW en filières séparées et 7 695 kW en cogénération. On retrouve une différence de 4 372 kW.

### Q1.9

> [!INDICATION]
> Préparer cinq phrases. Relier la provenance du bois au transport, puis distinguer climat et qualité de l’air. Finir par un mécanisme de récupération de chaleur et une comparaison chiffrée à productions égales.

#### Solution

Le recours aux résidus de bois locaux réduit les trajets et valorise une ressource renouvelable.  
L’économie annoncée face au charbon atteint 57 000 tonnes de $\mathrm{CO_2}$.  
La chaufferie collective permet de traiter les fumées pour limiter la pollution de l’air.  
La chaleur récupérée après la turbine porte le rendement global au-delà de 84 %.  
Pour les mêmes services, la cogénération réduit de **7,85 %** la puissance demandée au combustible.

## Partie 1 (suite) — Approvisionnement en bois du hall de stockage jusqu’à la chaudière

**Rappel de cours.** Un tour de tambour entraîne une longueur de bande égale à sa circonférence, en l’absence de glissement. Chaque mètre de bande transporte un volume de plaquettes qui dépend de l’aire de leur section transversale. Les trois convoyeurs se succèdent entre le hall et la chaudière.

### Q1.10

> [!INDICATION]
> Le rapport du réducteur relie la fréquence de rotation en sortie à celle du moteur. Vérifier dans quel sens la fréquence doit évoluer.

#### Solution

Le rapport de réduction est le quotient de la fréquence de sortie par la fréquence d’entrée. Ici, le tambour effectue un tour lorsque le moteur en effectue trente. Les deux fréquences peuvent rester en tours par minute.

$$
\begin{aligned}
N_{\mathrm{tambour}} &= r\,N_{\mathrm{moteur}} \\
&= \frac{1}{30}\times1\,470\ \mathrm{tr/min} \\
&= \boxed{49\ \mathrm{tr/min}}
\end{aligned}
$$

### Q1.11

> [!INDICATION]
> Passer des tours par minute aux tours par seconde. Combien de radians le tambour parcourt-il en un tour ?

#### Solution

La relation fournie fait intervenir la vitesse angulaire en radians par seconde. Un tour vaut $2\pi$ radians et une minute dure 60 s.

$$
\begin{aligned}
\omega_{\mathrm{tambour}} &= \frac{2\pi N_{\mathrm{tambour}}}{60} \\
&= \frac{2\pi\times49}{60}\ \mathrm{rad/s} \\
&\approx 5{,}13\ \mathrm{rad/s}
\end{aligned}
$$

Le point de contact sur le tambour et le point correspondant de la bande avancent à la même vitesse, puisque le glissement est nul.

$$
\begin{aligned}
V_{\mathrm{bande}} &= \omega_{\mathrm{tambour}}\,R_{\mathrm{tambour}} \\
&= \frac{2\pi\times49}{60}\times0{,}20\ \mathrm{m/s} \\
&\approx \boxed{1{,}03\ \mathrm{m/s}}
\end{aligned}
$$

> [!METHODE]
> Pour contrôler la valeur, imaginer la bande déroulée sur le sol. À chaque tour elle avance d’environ 1,26 m. Le tambour fait un peu moins d’un tour par seconde, donc la vitesse trouvée est cohérente.

### Q1.12

> [!INDICATION]
> Sur la coupe du DT3, utiliser le quadrillage coté dans les deux directions. Séparer la zone grisée en deux bandes horizontales.

> [!INDICATION]
> Pour le bas, faire la moyenne des largeurs du fond et de la ligne médiane. Pour le haut, regrouper les parties de carreaux symétriques sous l’arrondi.

#### Solution

Un carreau mesure 6 cm de côté, soit 0,06 m. Il représente donc l’aire suivante.

$$
\begin{aligned}
S_{\mathrm{carreau}} &= a^2 \\
&= (0{,}06)^2\ \mathrm{m^2} \\
&= 0{,}0036\ \mathrm{m^2}
\end{aligned}
$$

La section est haute de deux carreaux environ. On ne compte que le bois grisé, au-dessus du trait épais qui représente la bande.

| Portion du DT3 | Estimation sur le dessin | Équivalent en carreaux |
|---|---|---|
| Rangée inférieure | Trapèze haut d’un carreau, large d’environ 4,9 carreaux au fond et 8,5 à mi-hauteur | Environ 6,7 |
| Rangée supérieure | Sur chaque moitié, le carreau central presque plein et les fractions de carreaux voisins occupent environ 2,9 carreaux | Environ 5,8 |

On retient environ 12,5 carreaux pour la section maximale.

$$
\begin{aligned}
S &\approx n S_{\mathrm{carreau}} \\
&\approx 12{,}5\times0{,}0036\ \mathrm{m^2} \\
&\approx \boxed{0{,}045\ \mathrm{m^2}}
\end{aligned}
$$

> [!PIEGE]
> La lecture est graphique. Un comptage de 12 à 13 carreaux donne une aire comprise entre 0,0432 et 0,0468 m². La précision à retenir dépend du contour, même si le côté du carreau est connu exactement.

### Q1.13

> [!INDICATION]
> Imaginer le volume qui franchit la coupe du DT3 en une seconde. Employer la vitesse fixée dans cette question, puis changer d’unité de temps.

#### Solution

Pendant une durée $\Delta t$, la bande avance de $V_{\mathrm{bande}}\Delta t$. Le volume transporté est celui d’un prisme de cette longueur et de section $S$. En divisant ce volume par la durée, on obtient le débit volumique.

La question impose de prendre $1\ \mathrm{m/s}$. Pour une bande chargée jusqu’au contour grisé, on obtient

$$
\begin{aligned}
Q_v &= S\,V_{\mathrm{bande}} \\
&\approx 0{,}045\times1\ \mathrm{m^3/s} \\
&\approx 0{,}045\times3\,600\ \mathrm{m^3/h} \\
&\approx \boxed{162\ \mathrm{m^3/h}}
\end{aligned}
$$

Il s’agit de la capacité pour la section maximale. Le débit effectif dépend du remplissage de la bande.

### Q1.14

> [!INDICATION]
> Comparer tous les volumes sur la même durée. Combien de fois le chargeur peut-il vider son godet en une heure ?

> [!INDICATION]
> Le même bois passe successivement sur les trois bandes. Quel maillon limite le débit moyen ? Où le bois peut-il attendre entre deux apports ?

#### Solution

Le chargeur effectue un cycle de 5 min pour un godet de 9 m³. Sa capacité moyenne est donc

$$
\begin{aligned}
Q_{\mathrm{chargeur}} &= V_{\mathrm{godet}}\frac{60}{\Delta t_{\mathrm{min}}} \\
&= 9\times\frac{60}{5}\ \mathrm{m^3/h} \\
&= 108\ \mathrm{m^3/h}
\end{aligned}
$$

Les trois convoyeurs ont le même débit et sont disposés en série. La capacité de transport estimée à 162 m³/h dépasse celle du chargeur, et même un comptage de 12 carreaux donnerait encore environ 156 m³/h.

En cinq minutes, la chaudière consomme $90\times5/60$ m³, soit **7,5 m³ pour un apport possible de 9 m³**. Le chargeur offre ainsi une marge de 18 m³/h, soit 20 % du besoin. Les fonds mobiles assurent l’extraction régulière du hall et la trémie tampon absorbe les décalages. **Le débit suffit à une alimentation continue à la cadence prévue**, avec une réserve constituée entre les apports.

## Partie 1 (suite) — Détection de flammes

**Rappel de cours.** Une porte ET délivre un 1 lorsque toutes ses entrées valent 1. Dans un capteur à plusieurs filtres, il faut distinguer l’intensité lumineuse mesurée de la réponse binaire de chaque filtre. Un filtre peut signaler par un 1 qu’il a bien reconnu un minimum d’intensité.

### Q1.15

> [!INDICATION]
> Comparer chaque courbe en trait plein au spectre de référence en haut du DT5. Utiliser les trois traits verticaux et les graduations d’intensité.

> [!INDICATION]
> Vérifier en particulier la hauteur du pic central par rapport aux perturbations. Suivre ensuite les sorties des filtres dans les deux portes logiques successives.

#### Solution

Le spectre de référence d’un feu carboné présente deux creux, vers 4,1 et 4,5 µm, de part et d’autre d’un pic très marqué vers 4,3 µm. La courbe en pointillés représente les perturbations.

- Sur le **spectre 1**, le faible maximum vers 4,3 µm atteint environ 0,3 unité d’intensité. Il reste très au-dessous des perturbations et du pic de référence. Le filtre 2 ne reconnaît donc pas le pic attendu.
- Sur le **spectre 2**, le pic à 4,3 µm dépasse 2 unités, au-dessus des perturbations. Les deux minima latéraux sont présents aux longueurs d’onde attendues.

Si $F_1$, $F_2$ et $F_3$ représentent les trois réponses binaires, la première porte traite les filtres 1 et 2. La seconde prend en compte le filtre 3.

$$
A=(F_1\land F_2)\land F_3
$$

Pour le spectre 2, les trois entrées valent 1 et l’alarme passe à 1. **Le spectre 2 signale donc le feu carboné.**

### Q1.16

> [!INDICATION]
> Sur le DT6, repérer la position « ON ». Lire le poids inscrit sous chaque commutateur fermé.

> [!INDICATION]
> Le commutateur 1 porte le bit de poids faible. Pour écrire le mot binaire dans l’ordre habituel, commencer par le commutateur 8.

#### Solution

Chaque commutateur fermé contribue pour son poids binaire. Un commutateur ouvert contribue pour zéro. La lecture de gauche à droite de la barrette donne le tableau suivant.

| Numéro | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Poids | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 |
| État | ON | OFF | ON | ON | OFF | ON | ON | OFF |
| Contribution | 1 | 0 | 4 | 8 | 0 | 32 | 64 | 0 |

En écrivant le poids fort à gauche, on lit `01101101`. L’addition des contributions donne

$$
\begin{aligned}
A_{\mathrm{LON}} &= 2^6+2^5+2^3+2^2+2^0 \\
&= 64+32+8+4+1 \\
&= \boxed{109}
\end{aligned}
$$

L’adresse décimale **109 est conforme** à la plage du constructeur, de 5 à 250 inclus.

> [!PIEGE]
> Le détecteur possède une adresse sur le réseau LON. La caméra possède une adresse IP sur le réseau vidéo. Pour retrouver la cellule sur le DR2, il faudra exploiter l’adresse indiquée à côté de l’image de la caméra.

## Partie 1 (suite) — Télésurveillance d’un départ de feu

**Rappel de cours.** Un support transporte un signal, une trame Ethernet transporte ici un datagramme IP et l’en-tête de ce datagramme identifie l’émetteur et le destinataire. Le débit d’une vidéo dépend du nombre de pixels transmis par seconde et du nombre de bits de codage par pixel.

### Q1.17

> [!INDICATION]
> Repérer dans le DT7 le bâtiment décrit par l’exigence de stockage. Remonter la flèche « satisfy » jusqu’au bloc matériel et relever l’exigence de visibilité associée.

#### Solution

Le DT7 distingue deux lieux. L’exigence 1.1 vise le hall couvert qui alimente la chaudière, surveillé par les caméras fixes. L’exigence 1.2 vise le **stockage non couvert** où l’on dépose différentes essences de plaquettes.

Le bloc qui satisfait l’exigence 1.2 est la **caméra IP dôme**. L’exigence 1.2.1 demande un balayage panoramique de 0° à 350°, un zoom optique ×18 et une sensibilité de 0,031 lux en couleur. Le balayage permet de couvrir la zone étendue et le zoom de détailler un foyer.

### Q1.18

> [!INDICATION]
> Suivre sur le DT8 la liaison d’une caméra jusqu’au poste. Quels sont les supports de chaque côté du convertisseur ? Comparer leur portée à l’échelle du DT12.

#### Solution

La caméra transmet les trames Ethernet par un câble à paires torsadées muni d’un connecteur RJ45. D’après le DT9, le convertisseur transforme le signal électrique en signal lumineux pour la fibre optique et assure la conversion inverse au retour.

| Tronçon du DT8 | Support | Débit nominal | Portée indiquée |
|---|---|---|---|
| À la sortie de la caméra | Cuivre 10/100Base-T | 10 ou 100 Mbit/s | 100 m |
| Entre les locaux | Fibre optique 1000Base-SX | 1 Gbit/s | 500 m |

Sur le DT12, la distance entre le hall et le poste de supervision dépasse la longueur de la barre d’échelle de 100 m. **Le passage du cuivre à la fibre permet de franchir cette distance** en conservant les trames Ethernet et les adresses IP. Au poste, la liaison reste en fibre 1000Base-SX depuis le concentrateur (DT8) : les convertisseurs se trouvent du côté des caméras.

### Q1.19

> [!INDICATION]
> Utiliser la capture de la page 8 pour les valeurs et le DT9 pour la taille des champs. Les deux adresses placées tout au début sont des adresses physiques.

> [!INDICATION]
> Après les deux champs MAC et le type, compter les octets de l’en-tête IP qui précèdent l’adresse source. Numéroter le premier octet visible à partir de zéro.

> [!INDICATION]
> Convertir chaque octet séparément. Appliquer ensuite le masque aux deux adresses et rechercher la caméra sur le plan du DR2.

#### Solution

**Repérage de l’adresse.** La capture omet le préambule et le délimiteur de début. Les deux adresses MAC occupent chacune six octets, puis le type `08 00` en occupe deux. L’en-tête IPv4 débute donc à l’octet de décalage 14, repéré par `45`. Avant l’adresse source, le schéma du DT9 fait compter douze octets supplémentaires.

$$
\begin{aligned}
i_{\mathrm{source}} &= 6+6+2+12 \\
&= 26
\end{aligned}
$$

Le décalage 26 s’écrit `001A` en hexadécimal. La source se lit aux positions `001A` à `001D` de la ligne commençant par `0010`. La destination commence juste après et se termine sur la ligne suivante.

| Champ | Octets hexadécimaux | Écriture décimale |
|---|---|---|
| IP source | **`C8 C8 28 0A`** | **200.200.40.10** |
| IP destination | `C8 C8 28 01` | **200.200.40.1** |

**Conversion.** En base seize, C vaut 12 et A vaut 10. Chaque octet comprend deux chiffres, le premier de poids 16 et le second de poids 1.

$$
\begin{aligned}
(\mathrm{C8})_{16} &= 12\times16+8 \\
&= 200 \\
(28)_{16} &= 2\times16+8 \\
&= 40 \\
(\mathrm{0A})_{16} &= 0\times16+10 \\
&= 10
\end{aligned}
$$

**Communication.** Le DR2 donne le préfixe `/24` pour la caméra et le DT8 donne le même pour le poste. Le masque `255.255.255.0` conserve les trois premiers octets et met le dernier à zéro. Les deux adresses ont donc le même réseau `200.200.40.0/24`. Les identifiants d’hôte 10 et 1 sont distincts. Le paramétrage permet une **communication directe sur le réseau local**.

**Report sur DR2.** Les caméras portent, de gauche à droite, les terminaisons `.10`, `.11` et `.12`. Leurs cellules sont numérotées dans l’ordre 3, 2, 1. Il faut **entourer la cellule 3, tout à gauche**.

> [!PIEGE]
> La ligne `0010` commence au décalage 16 en décimal. Les quatre derniers octets de cette ligne appartiennent à deux adresses différentes. Se fier à la taille des champs pour fixer les limites.

### Q1.20

> [!INDICATION]
> Calculer le nombre de pixels par image, puis le nombre de bits par image. Quelle quantité d’information faut-il transmettre en une seconde ?

> [!INDICATION]
> Examiner d’abord le câble qui quitte la caméra. C’est par ce tronçon que toutes les données doivent passer avant de rejoindre la fibre.

#### Solution

Une image VGA comporte 640 pixels par ligne et 480 lignes. Chaque pixel couleur est déjà entièrement décrit par les 24 bits annoncés.

$$
\begin{aligned}
n_{\mathrm{pixels}} &= L H \\
&= 640\times480 \\
&= 307\,200
\end{aligned}
$$

$$
\begin{aligned}
B_{\mathrm{image}} &= n_{\mathrm{pixels}}\,b \\
&= 307\,200\times24\ \mathrm{bits} \\
&= 7\,372\,800\ \mathrm{bits}
\end{aligned}
$$

Pour 30 images par seconde, avec un million de bits par mégabit, le débit vaut

$$
\begin{aligned}
D_{\mathrm{brut}} &= B_{\mathrm{image}}\,f \\
&= 7\,372\,800\times30\ \mathrm{bit/s} \\
&= 221\,184\,000\ \mathrm{bit/s} \\
&= \boxed{221{,}184\ \mathrm{Mbit/s}}
\end{aligned}
$$

Ce débit représente 2,21 fois le débit maximal de 100 Mbit/s de la sortie cuivre de la caméra. **La transmission brute est impossible**, même en négligeant la place occupée par les en-têtes. La capacité supérieure de la fibre en aval ne change pas cette limite.

### Q1.21

> [!INDICATION]
> Pour une même durée de vidéo, comparer le nombre de bits avant et après compression. Préciser le sens du rapport choisi et ce que représente un éventuel pourcentage.

#### Solution

Au débit maximal de la caméra, une seconde de vidéo occupe 6 Mbit après compression H.264. Les mêmes images occuperaient 221,184 Mbit sans compression.

$$
\begin{aligned}
F &= \frac{D_{\mathrm{brut}}}{D_{\mathrm{H.264}}} \\
&= \frac{221{,}184}{6} \\
&= \boxed{36{,}864}
\end{aligned}
$$

Le débit est donc **divisé par environ 37**. La fraction du débit initial conservée vaut

$$
\begin{aligned}
t &= \frac{D_{\mathrm{H.264}}}{D_{\mathrm{brut}}} \\
&= \frac{6}{221{,}184} \\
&\approx 2{,}71\,\%
\end{aligned}
$$

La réduction correspondante est de **97,29 %**. Le débit comprimé maximal reste inférieur à la capacité de la liaison 100Base-T.

> [!METHODE]
> Pour lever l’ambiguïté du terme « taux de compression », nommer le rapport calculé. Le facteur de compression indique combien de fois le flux est plus petit. La part conservée et la part économisée s’expriment en pourcentage et leur somme vaut 100 %.

### Q1.22

> [!INDICATION]
> Distinguer les deux informations reçues par l’opérateur. Pour chacune, préciser la source et le moyen de transmission. Terminer par ce que peut faire l’opérateur avec les images.

#### Solution

Le détecteur infrarouge reconnaît le feu carboné quand ses trois filtres concordent.  
Le nœud 109 envoie l’alarme par le réseau LON au poste de supervision.  
La caméra fixe de la cellule 3 transmet la vidéo en H.264 à 6 Mbit/s au plus.  
Le convertisseur relaie les trames du cuivre vers la fibre, puis le concentrateur les achemine.  
En salle de conduite, le technicien visualise le foyer et demande confirmation avant l’arrosage.

## Partie 2 — Structure porteuse du groupe turbo-alternateur

La table du groupe turbo-alternateur repose sur six poteaux par l’intermédiaire de boîtes à ressorts. On étudie d’abord l’effet de cet assemblage sur les vibrations, puis le trajet des efforts depuis la table jusqu’au sol.

### Q2.1

> [!INDICATION]
> Relire la définition de la résonance du DT10. Quelles sont les deux fréquences dont le rapprochement pose problème ?

> [!INDICATION]
> Observer la coupe du bâtiment. Repérer la pièce qui apporte de l’inertie et celle qui permet un mouvement relatif de la table par rapport aux poteaux.

#### Solution

Le GTA en fonctionnement exerce des efforts périodiques sur son support. Si leur fréquence se rapproche d’une fréquence propre du support, l’amplitude des oscillations augmente fortement. C’est la **résonance**, susceptible d’endommager la structure.

La **table épaisse en béton armé** augmente la masse mise en mouvement. Son inertie limite l’accélération produite par un effort donné. À raideur inchangée, l’augmentation de masse abaisse la fréquence propre du système.

Les **six boîtes à ressorts**, placées entre la table et la tête des poteaux, introduisent une liaison souple. En choisissant la raideur des ressorts pour placer la fréquence propre suffisamment en dessous de la fréquence de fonctionnement, on limite les efforts vibratoires transmis aux poteaux. La désolidarisation de l’ensemble protège aussi le reste du bâtiment.

> [!PIEGE]
> Un ressort idéal emmagasine puis restitue de l’énergie. L’isolation vibratoire dépend du choix de la masse et de la raideur par rapport à la fréquence d’excitation. Le DT10 ne donne pas de coefficient d’amortissement.

## Partie 2 (suite) — Étude de la structure porteuse du GTA sous charges verticales

**Rappel de cours.** Une charge surfacique indique une force par mètre carré. En considérant une bande de dalle de largeur déterminée, on passe à une force par mètre de longueur. Enfin, le diagramme d’effort tranchant permet de lire les forces ponctuelles aux appuis.

### Q2.2

> [!INDICATION]
> Prolonger la limite horizontale du hachurage de P3. Comparer la largeur de ce hachurage à la longueur de la zone alternateur.

> [!INDICATION]
> Appliquer le même partage à la zone turbine. Le poteau du milieu reçoit une partie de chacune des deux zones.

#### Solution

On prend le coin inférieur gauche du DR3 comme origine. Toutes les cotes du croquis sont en millimètres.

1. Tracer la médiane horizontale à la moitié des 4 500 mm de largeur, soit à **2 250 mm** du bord inférieur. Les trois poteaux P1, P2 et P3 se partagent la bande inférieure.
2. Dans la zone turbine, tracer la limite à mi-longueur des 6 000 mm, donc à **3 000 mm** du bord gauche.
3. Dans la zone alternateur, le bord gauche du hachurage de P3 est déjà placé à mi-longueur des 4 500 mm, soit à **8 250 mm** du bord gauche de la dalle.

```text
0         3 000       6 000    8 250  10 500
+-----------+-----------.--------+--------+  médiane
|///////////|+++++++++++.++++++++|////////|
|  P1 bleu  |      P2 vert       |   P3   |  2 250
|///////////|+++++++++++.++++++++|////////|
+-----------+-----------'--------+--------+  bord inférieur
    3 000       3 000     2 250    2 250
```

Le pointillé repère la séparation entre turbine et alternateur. Le hachurage vert se poursuit de part et d’autre de cette ligne.

| Poteau | Part côté turbine | Part côté alternateur | Rectangle à tracer et à coter |
|---|---|---|---|
| **P1, bleu** | 3 000 mm | 0 mm | **3 000 × 2 250 mm** |
| **P2, vert** | 3 000 mm | 2 250 mm | **5 250 × 2 250 mm** |
| P3, donné | 0 mm | 2 250 mm | 2 250 × 2 250 mm |

> [!METHODE]
> Additionner les longueurs hachurées. On retrouve 10 500 mm, longueur totale de la dalle. Le tracé respecte ainsi la zone donnée pour P3 et ne laisse ni vide ni recouvrement.

### Q2.3

> [!INDICATION]
> Imaginer une tranche de la demi-dalle mesurant un mètre dans le sens longitudinal. Quelle surface de dalle charge ce mètre de barre ?

> [!INDICATION]
> Sur le diagramme du DT11, lire l’ordonnée juste avant et juste après chaque appui. À l’extérieur des extrémités, prendre un effort tranchant nul.

#### Solution

**Charges linéiques.** Les barres B1 et B2 modélisent la demi-dalle entière dans le sens de la longueur. Pour un mètre de barre, la largeur reprise est la moitié de 4,50 m, soit 2,25 m. Multiplier une charge en kN/m² par cette largeur en mètres donne une charge en kN/m.

$$
\begin{aligned}
p_{B1} &= q_{\mathrm{turb}}\,b \\
&= 48{,}6\times2{,}25\ \mathrm{kN/m} \\
&= 109{,}35\ \mathrm{kN/m}
\end{aligned}
$$

$$
\begin{aligned}
p_{B2} &= q_{\mathrm{alt}}\,b \\
&= 77{,}3\times2{,}25\ \mathrm{kN/m} \\
&= 173{,}925\ \mathrm{kN/m}
\end{aligned}
$$

On retrouve à moins de 0,1 kN/m les valeurs **109,3 et 173,9 kN/m** inscrites sur le schéma de chargement du DT11.

**Actions d’appui.** Une force concentrée se traduit par un saut sur le diagramme de l’effort tranchant. Si $T^-$ et $T^+$ sont les ordonnées de part et d’autre de l’appui, le module de la force est

$$
R=\lvert T^+-T^-\rvert
$$

| Nœud | À gauche en kN | À droite en kN | Charge transmise au poteau |
|---|---|---|---|
| N1 | 0 | −247,2 | **P1 reçoit 247,2 kN** |
| N2 | +408,9 | −499,0 | **P2 reçoit 907,9 kN** |
| N3 | +283,5 | 0 | **P3 reçoit 283,5 kN** |

Au droit de P2, le diagramme franchit l’axe zéro. La hauteur du saut comprend donc les deux segments.

$$
\begin{aligned}
R_2 &= \lvert -499{,}0-408{,}9\rvert\ \mathrm{kN} \\
&= \boxed{907{,}9\ \mathrm{kN}}
\end{aligned}
$$

Les poteaux exercent ces forces vers le haut sur la dalle. La dalle exerce les mêmes forces en sens inverse, vers le bas, sur les poteaux.

> [!METHODE]
> Vérifier l’équilibre vertical sur la demi-dalle. La somme des trois charges vaut 1 438,6 kN. Les charges réparties du DT11 donnent $109{,}3\times6+173{,}9\times4{,}5$ kN, soit 1 438,35 kN. Les deux totaux concordent à la précision du graphique.

> [!PIEGE]
> Le découpage de la Q2.2 donne des zones géométriques. La dalle modélisée est continue sur trois appuis. La charge transmise à l’appui intermédiaire se lit donc sur le diagramme d’effort tranchant.

## Partie 2 (suite) — Étude de la structure porteuse du GTA sous charges totales

Pour la suite, l’énoncé fixe à **910 kN** l’effort vertical en tête de P2 et à **136 kN** l’effort horizontal qui représente l’effet des vibrations. La Q2.5 porte sur l’action du poteau sur la semelle. La Q2.6 porte sur l’action de la semelle sur le sol.

### Q2.4

> [!INDICATION]
> Sur le dessin de gauche du DT11, suivre le poteau depuis sa tête jusqu’à la face supérieure de la semelle. Le niveau zéro coïncide-t-il avec le bas du poteau ?

#### Solution

Le poteau dépasse le niveau zéro de 4 300 mm et se prolonge de 300 mm sous ce niveau jusqu’à son encastrement. Sa hauteur est donc

$$
\begin{aligned}
h &= (4\,300+300)\times10^{-3}\ \mathrm{m} \\
&= 4{,}60\ \mathrm{m}
\end{aligned}
$$

Les deux côtés de sa section mesurent 700 mm chacun. Le volume de béton vaut

$$
\begin{aligned}
\mathcal V &= a^2 h \\
&= 0{,}70^2\times4{,}60\ \mathrm{m^3} \\
&= 2{,}254\ \mathrm{m^3}
\end{aligned}
$$

Le poids volumique du béton armé donne directement le poids de ce volume.

$$
\begin{aligned}
G_{P2} &= \gamma_{\mathrm{BA}}\,\mathcal V \\
&= 25\times2{,}254\ \mathrm{kN} \\
&= \boxed{56{,}35\ \mathrm{kN}}
\end{aligned}
$$

> [!PIEGE]
> Le poids volumique est déjà exprimé en kN/m³. Une multiplication supplémentaire par l’accélération de la pesanteur ne se justifierait que pour convertir une masse en poids.

### Q2.5

> [!INDICATION]
> Isoler le poteau. Recenser les actions extérieures verticales, puis les actions horizontales. Utiliser les valeurs de tête fixées page 10.

> [!INDICATION]
> Prendre les moments au centre de la section de pied. Quelle force a une ligne d’action qui ne passe pas par ce point ?

#### Solution

**Forces transmises à la semelle.** Le poids propre et la charge verticale de tête sont tous deux dirigés vers le bas. La résultante verticale non pondérée vaut

$$
\begin{aligned}
V_{\mathrm{fond}} &= V_{P2}+G_{P2} \\
&= (910+56{,}35)\ \mathrm{kN} \\
&= \boxed{966{,}35\ \mathrm{kN}}
\end{aligned}
$$

Aucune autre charge horizontale ne s’applique le long du poteau. Il transmet donc à la semelle une force vers la gauche sur le DT11, de module

$$
\begin{aligned}
H_{\mathrm{fond}} &= H_{P2} \\
&= \boxed{136\ \mathrm{kN}}
\end{aligned}
$$

**Moment transmis.** Le moment d’une force a pour module le produit de son intensité par la distance perpendiculaire entre le centre de calcul et sa droite d’action. Le poids du poteau et l’effort vertical de tête passent par l’axe du poteau. Leur bras de levier est nul. L’effort horizontal est appliqué à une hauteur de 4,60 m au-dessus de la semelle.

$$
\begin{aligned}
\lvert M_{\mathrm{fond}}\rvert &= H_{P2}\,h \\
&= 136\times4{,}60\ \mathrm{kN\,m} \\
&= \boxed{625{,}6\ \mathrm{kN\,m}}
\end{aligned}
$$

> [!METHODE]
> Préciser le système étudié avant d’orienter les flèches. Les actions exercées par la fondation sur le poteau sont opposées à celles que le poteau transmet à la fondation.

### Q2.6

> [!INDICATION]
> Utiliser la charge verticale totale donnée pour cette question. Pour une charge centrée, comment obtenir la force supportée par un mètre carré de sol ?

#### Solution

Le sujet donne directement **1 130 kN**, poids propre de la semelle inclus et pondération appliquée. Sous cette seule force verticale centrée, on modélise la pression par une valeur uniforme. Le carré de 3 m de côté offre une aire de 9 m².

$$
\begin{aligned}
\sigma &= \frac{V_{\mathrm{total}}}{S} \\
&= \frac{1\,130}{3^2}\ \mathrm{kN/m^2} \\
&\approx 125{,}6\ \mathrm{kPa} \\
&\approx 0{,}126\ \mathrm{MPa}
\end{aligned}
$$

La pression admissible est de 0,15 MPa, soit 150 kPa. La pression calculée est plus faible. **La semelle de 3 m × 3 m convient pour les charges verticales seules.**

> [!METHODE]
> On peut retrouver le résultat en calculant l’aire minimale. Une portance de 150 kN/m² impose une surface d’au moins $1\,130/150$ m², soit environ 7,53 m². Les 9 m² disponibles suffisent.

### Q2.7

> [!INDICATION]
> Observer le profil des contraintes au-dessous de chaque semelle du DT11. À quel endroit la compression est-elle la plus forte ? Comparer cette valeur à la portance.

#### Solution

L’effort horizontal appliqué en tête crée un moment à la base. Une rive de la semelle appuie davantage sur le sol tandis que la rive opposée se décharge. La pression moyenne de la question précédente ne permet plus à elle seule de conclure. Il faut comparer **la pression maximale** à 0,15 MPa.

| Cas du DT11 | Maximum lu | Conséquence |
|---|---|---|
| 1, semelle de 3 m × 3 m | 0,264 MPa | Dépassement de 0,114 MPa |
| 2, semelle de 4 m × 4 m | 0,133 MPa | Marge de 0,017 MPa |

**On choisit le cas 2, soit 4 m × 4 m.** La pression au bord le moins chargé est encore de 0,02 MPa. Toute la base reste donc comprimée.

### Q2.8

> [!INDICATION]
> Construire une chaîne de causes et de conséquences. Partir du risque lié à la rotation du groupe, expliquer le rôle du support, puis montrer ce que change l’effort horizontal pour la fondation.

#### Solution

La rotation du groupe peut amplifier les oscillations du support par résonance.  
La masse de la table et les ressorts limitent la transmission des vibrations.  
Sur P2, les vibrations sont modélisées par 136 kN horizontaux, soit 625,6 kN·m au pied.  
Sous la semelle de 3 m, la pression passe de 0,126 MPa en charge centrée à 0,264 MPa au bord chargé.  
La **semelle de 4 m** limite le maximum à 0,133 MPa et respecte la portance de 0,15 MPa.

## Bilan

- **Comparer à service identique.** En cogénération, la chaleur livrée au réseau compte parmi les sorties utiles. Les deux productions étant fixées, la comparaison porte sur les puissances d’entrée. La réduction atteint 7,85 %.
- **Vérifier un débit de bout en bout.** Le chargeur délivre 108 m³/h pour 90 m³/h nécessaires. En vidéo, le débit brut de 221,184 Mbit/s excède la capacité du premier tronçon. La compression à 6 Mbit/s au plus résout cette difficulté.
- **Identifier l’information recherchée.** L’adresse LON 109 identifie le détecteur. L’adresse IP source, lue dans la capture, désigne sur le DR2 la caméra de la cellule 3.
- **Suivre les charges jusqu’au sol.** Une largeur transforme une charge surfacique en charge linéique. Le saut d’effort tranchant donne la réaction, puis le bras de levier de l’action horizontale explique le moment de pied. C’est la pression au bord chargé qui impose la semelle de 4 m de côté.

Pour reprendre les points les plus délicats, refaire le comptage des carreaux du DT3, le découpage de la trame de la page 8 et la lecture du diagramme du DT11 en cachant les résultats. Vérifier ensuite la marge de débit disponible, la concordance de l’adresse de destination avec celle du poste et l’équilibre vertical de la demi-dalle.

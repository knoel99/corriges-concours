# Bac technologique STI2D — SIN — Le Trambus du Pays Basque · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c964e6ea51891c8d243d529a30c3de7e47657263#diff-0d7fc3b972e75639a92b90731b8550d31eb263302a6afee9c453832d4dd82e08) |

## Présentation du sujet

Peut-on attirer les automobilistes vers les transports collectifs et assurer une journée complète de service avec les batteries que peut porter un bus ? L’étude suit les deux lignes du Trambus qui desservent Bayonne, Anglet et Biarritz.

**Organisation des 4 heures.** Les deux parties sont indépendantes, sur copies séparées. Tous les documents réponses sont à rendre.

- **Partie commune, 2 h 30 pour 12 points.** Les lectures de Q1.2 et Q3.2 et les calculs d’émissions permettent d’avancer vite. Réserver du temps au bilan d’énergie de Q4.7, puis aux tracés de statique et à la synthèse. Le document de correction comporte aussi une étude du réseau.
- **Enseignement spécifique SIN, 1 h 30 pour 8 points.** On étudie le capteur, la liaison LIN puis l’algorithme de recharge. Le décodage est l’étape délicate. Découper la trame au brouillon avant de remplir le DRS2 et garder quelques minutes pour tester la boucle de charge.

**Repères de lecture.** Le PDF fourni est un document de correction de la session 2022, de code `22-2D2IDSINME2C`. Les 41 repères de ce document sont conservés. L’énoncé Réunion 2023 (`23-2D2IDSINLR1`) complète les consignes et les figures. Le tableau donne la correspondance des repères qui diffèrent.

| Travail demandé | Repère dans ce corrigé | Repère dans l’énoncé 2023 |
|---|---|---|
| Calculer et tracer le poids | Q5.3 | Q5.2 |
| Coter le bras de levier | Q5.4 | Q5.3 |
| Choisir la liaison au sol | Q5.5 | Q5.4 |
| Étudier le réseau embarqué | Q6.1 à Q6.4 | Questions absentes de cette version |
| Conclure sur le développement durable | Q7.1 | Q6.1 |

## Partie commune — Le Trambus du Pays Basque

L’enjeu est de vérifier si la collectivité peut réduire l’usage de la voiture tout en assurant un service fiable, y compris lors des pointes estivales.

## Partie 1 — Le Trambus est-il pertinent d’un point de vue sociétal ?

Le DT1 confronte une prévision de trafic à dix ans à des mesures de fréquentation estivale.

**Rappel de cours.** Une variation absolue est une différence d’effectifs. Pour déterminer une variation relative, on divise cette différence par l’effectif pris comme référence. La part d’un mode de transport se calcule, elle, dans la population interrogée.

### Q1.1

> [!INDICATION]
> Séparer ce qui arriverait sans intervention et ce que les élus souhaitent obtenir grâce au réseau.

> [!INDICATION]
> Chercher dans le DT1 une évolution de longue durée, puis un phénomène qui se répète à une période particulière de l’année.

#### Solution

L’étude de 2015 prévoit **30 % de voitures supplémentaires en dix ans** si les habitudes de déplacement restent les mêmes. Ce trafic risque de saturer les voies de l’agglomération. En été, l’arrivée de nombreux touristes renforce encore la demande de déplacements.

Le programme poursuit trois objectifs complémentaires.

- **Préserver la qualité de vie** en réduisant les embouteillages, les émissions polluantes et le bruit.
- **Offrir un service fiable** pendant les pointes de trafic et la saison estivale, avec un budget de déplacement maîtrisé.
- **Permettre de combiner plusieurs modes** de déplacement. Un voyageur peut, par exemple, rejoindre le réseau à vélo puis poursuivre en bus.

### Q1.2

> [!INDICATION]
> Pour la hausse en pourcentage, se demander à quel effectif correspond la base 100. Pour le mode de transport, lire la légende illustrée du second graphique.

#### Solution

La population passe de 160 000 personnes hors saison à 365 274 au cours de la première quinzaine d’août. L’augmentation absolue est

$$\Delta N=N_{\text{août}}-N_{\text{hors saison}}$$

$$365\,274-160\,000=\boxed{205\,274\ \text{personnes}}$$

Le dénominateur du taux d’augmentation est l’effectif de départ.

$$t=\frac{\Delta N}{N_{\text{hors saison}}}$$

$$t=\frac{205\,274}{160\,000}$$

$$\boxed{t\approx128{,}3\,\%}$$

La population a donc plus que doublé. Sur le diagramme circulaire du DT1, le secteur associé à la voiture est le plus grand. **La voiture est le moyen d’accès choisi par 81 % des touristes.**

> [!PIEGE]
> Les deux pourcentages portent sur des ensembles différents. Les 81 % concernent le mode d’arrivée des touristes. Les appliquer à l’ensemble des personnes présentes en août inclurait aussi les habitants.

### Q1.3

> [!INDICATION]
> Sur la carte du DT1, repérer les flèches les plus larges. Sur le DR1, retrouver les directions déjà desservies par les trois parcs entourés.

> [!INDICATION]
> Chercher un lieu où un automobiliste peut quitter l’axe d’arrivée et prendre le Trambus avant de traverser le centre.

#### Solution

Les quatre principaux flux arrivent du nord, du nord-est, du sud et du sud-ouest. Les trois parcs signalés sur le DR1 desservent les trois premières directions. L’axe de Saint-Jean-de-Luz et de Bidart, au sud-ouest, attire l’attention par la largeur de sa flèche. La légende du DT1 lui associe environ **30 000 véhicules par jour**.

Sur le DR1, **on peut placer le quatrième parc relais près de la gare de Biarritz**, dans le secteur où cette voie d’accès rencontre la ligne de transport en commun. Les automobilistes venant de Bidart peuvent y stationner et rejoindre l’agglomération en Trambus. Le tracé du DR1 permet de proposer un secteur, sans délimiter une parcelle.

> [!METHODE]
> Pour justifier une implantation, associer un indice de demande à une contrainte d’accès. Ici, l’épaisseur de la flèche indique l’importance du flux et le tracé de la ligne détermine où la correspondance est possible.

### Q1.4

> [!INDICATION]
> Suivre le trajet d’une famille venue en voiture sur la côte. Quelle partie du déplacement peut-elle faire en transport collectif grâce au projet ?

#### Solution

**Le projet est pertinent pour les habitants et les visiteurs.** Alors que la population fait plus que doubler en août, une famille venue en voiture peut stationner en périphérie et gagner le centre en Trambus. Ce report vers les transports collectifs peut limiter la congestion et le bruit aux heures de pointe.

## Partie 2 — Le Trambus en agglomération est-il pertinent d’un point de vue écologique ?

On compare un diesel et un véhicule électrique à batteries (VEB) sur douze ans.

**Rappel de cours.** Un facteur d’émission en grammes de CO₂ équivalent par kilomètre, multiplié par la distance, donne une masse. Les facteurs du DT2 couvrent le cycle de vie du bus.

### Q2.1

> [!INDICATION]
> Calculer le nombre de journées de service sur toute la durée de vie, puis utiliser le kilométrage quotidien.

#### Solution

Chaque année de l’étude compte 365 jours de service. La distance totale est le produit du kilométrage quotidien $d$ par le nombre de jours de fonctionnement.

$$D=d\times365\times n_{\text{années}}$$

$$D=200\times365\times12\ \mathrm{km}$$

$$\boxed{D=876\,000\ \mathrm{km}}$$

Un contrôle rapide consiste à retrouver 73 000 km pour une année et à multiplier cette valeur par douze.

### Q2.2

> [!INDICATION]
> Repérer la colonne « VTH Diesel ». Avant de multiplier, écrire l’unité obtenue en faisant le produit du facteur d’émission par des kilomètres.

> [!INDICATION]
> Passer des grammes aux kilogrammes, puis des kilogrammes aux tonnes.

#### Solution

La première barre du DT2 indique **1 544 g de CO₂e par kilomètre**. Les kilomètres se simplifient quand on multiplie le facteur d’émission $f_{\mathrm{diesel}}$ par la distance $D$.

$$M_{\mathrm{diesel}}=f_{\mathrm{diesel}}D$$

$$M_{\mathrm{diesel}}=1\,544\times876\,000\ \mathrm{g\,CO_2e}$$

$$M_{\mathrm{diesel}}=1\,352\,544\,000\ \mathrm{g\,CO_2e}$$

Une tonne contient un million de grammes. On divise donc cette masse par $10^6$ pour l’exprimer en tonnes.

$$\boxed{M_{\mathrm{diesel}}\approx1\,352{,}5\ \mathrm{t\,CO_2e}}$$

> [!METHODE]
> Estimer l’ordre de grandeur. Chaque kilomètre représente environ 1,5 kg de CO₂e. Sur près d’un million de kilomètres, on attend plus d’un million de kilogrammes, donc plus d’un millier de tonnes.

### Q2.3

> [!INDICATION]
> Identifier la motorisation dans le glossaire du DT2. Garder la distance de Q2.1 pour que le changement de motorisation soit la seule différence entre les deux calculs.

#### Solution

Le véhicule roule grâce à l’électricité stockée dans ses batteries. La barre VEB donne **244 g de CO₂e par kilomètre**. Avec le facteur $f_{\mathrm{VEB}}$ en grammes par kilomètre, la masse en tonnes vaut

$$M_{\mathrm{VEB}}=\frac{f_{\mathrm{VEB}}D}{10^6}$$

$$M_{\mathrm{VEB}}=\frac{244\times876\,000}{10^6}\ \mathrm{t\,CO_2e}$$

$$\boxed{M_{\mathrm{VEB}}\approx213{,}7\ \mathrm{t\,CO_2e}}$$

La valeur avant arrondi est de 213,744 tonnes. Elle reste positive puisque le bilan comprend notamment la fabrication du véhicule et la production de son électricité.

### Q2.4

> [!INDICATION]
> Partir des émissions de la solution que l’on remplace. Pour limiter les arrondis, effectuer la soustraction sur les facteurs kilométriques.

#### Solution

Le gain est la différence entre la masse émise par le bus diesel et celle émise par le VEB. Les deux véhicules parcourent la même distance. On peut donc factoriser par $D$.

$$G=M_{\mathrm{diesel}}-M_{\mathrm{VEB}}$$

$$G=\frac{(f_{\mathrm{diesel}}-f_{\mathrm{VEB}})D}{10^6}$$

$$G=\frac{(1\,544-244)\times876\,000}{10^6}\ \mathrm{t\,CO_2e}$$

$$\boxed{G=1\,138{,}8\ \mathrm{t\,CO_2e}}$$

En remplaçant un bus diesel par un VEB, **on évite environ 1 139 tonnes de CO₂e sur douze ans**.

### Q2.5

> [!INDICATION]
> Distinguer l’effet ressenti dans la rue au passage d’un bus et le bilan établi pour toute sa durée de vie. Chercher un argument pour chacune de ces échelles.

#### Solution

En ville, l’entraînement électrique ne rejette pas de CO₂ à l’échappement et réduit le bruit du moteur. Ces avantages améliorent le confort des passagers et des riverains. Le DT2 invite aussi à tenir compte des coûts sanitaires liés au bruit et à la pollution atmosphérique.

À l’échelle du cycle de vie, le taux de réduction se calcule par rapport au diesel.

$$r=\frac{f_{\mathrm{diesel}}-f_{\mathrm{VEB}}}{f_{\mathrm{diesel}}}$$

$$\frac{1\,544-244}{1\,544}\approx\boxed{84{,}2\,\%}$$

**L’économie d’émissions sur le cycle de vie confirme l’intérêt écologique du VEB pour le service étudié.**

> [!PIEGE]
> L’absence de CO₂ à l’échappement concerne la phase de roulage. Conclure à une empreinte totale nulle contredirait la valeur de la barre VEB.

## Partie 3 — Le Trambus est-il la meilleure solution d’un point de vue économique ?

Il faut ramener l’objectif annuel de fréquentation à l’unité de l’axe horizontal du DR2.

### Q3.1

> [!INDICATION]
> Lire l’unité de l’axe horizontal. Après la conversion, repérer les deux graduations qui encadrent la valeur calculée.

#### Solution

L’objectif est de huit millions de voyageurs par an. La moyenne quotidienne est

$$N_{\mathrm{jour}}=\frac{N_{\mathrm{an}}}{365}$$

$$\frac{8\,000\,000}{365}\approx\boxed{21\,918\ \text{voyageurs par jour}}$$

Pour placer ce nombre sur le DR2, on prend comme origine locale la graduation 18 000 et comme extrémité la graduation 36 000. La fraction de l’intervalle à parcourir vaut

$$p=\frac{N_{\mathrm{jour}}-18\,000}{36\,000-18\,000}$$

$$p\approx0{,}218$$

Il faut donc marquer **21 918 sur l’axe horizontal, un peu au-delà du premier cinquième de l’intervalle**, puis tracer une verticale.

### Q3.2

> [!INDICATION]
> Utiliser la même verticale pour les deux modes de transport. Depuis chaque intersection, rejoindre l’axe vertical par une horizontale.

#### Solution

À la fréquentation calculée en Q3.1, on relève les deux ordonnées suivantes.

| Courbe du DR2 | Position sur l’axe vertical | Coût par voyageur |
|---|---|---:|
| Tramway, orange | Un peu en dessous de 3,50 € | **Environ 3,40 €** |
| Trambus, bleue | Un peu en dessous de 3,00 € | **Environ 2,90 €** |

La graduation verticale vaut 0,50 €. Une lecture au dixième d’euro convient à la précision du tracé.

### Q3.3

> [!INDICATION]
> Calculer l’écart entre les deux ordonnées en précisant qui supporte le coût comparé.

#### Solution

La différence de coût pour l’agglomération à fréquentation égale est

$$\Delta c=c_{\mathrm{tramway}}-c_{\mathrm{Trambus}}$$

$$3{,}40-2{,}90=0{,}50$$

À près de 22 000 voyageurs par jour, **la collectivité économise environ 0,50 € par voyageur** en choisissant le Trambus. C’est donc le choix économique le plus favorable parmi les deux solutions étudiées.

> [!PIEGE]
> Le DR2 indique le coût supporté par l’agglomération. Le prix du billet payé par l’usager demanderait une donnée tarifaire supplémentaire.

## Partie 4 — Les apports d’énergie électrique sont-ils suffisants pour que les véhicules puissent effectuer les trajets aller-retour quotidiens ?

On calcule le stockage nécessaire pour une journée sans recharge, puis on étudie l’apport des recharges partielles aux terminus. Ce procédé s’appelle le **biberonnage**.

**Rappel de cours.** À puissance constante, le produit d’une puissance en kW par une durée en heures donne une énergie en kWh. Les recharges s’ajoutent au stock et les consommations s’en retranchent.

### Q4.1

> [!INDICATION]
> Choisir la colonne qui comprend le vendredi. Pour chaque plage, diviser sa durée par l’intervalle entre deux départs, dans la même unité.

> [!INDICATION]
> Imaginer un observateur placé à un seul terminus. Il ne doit compter qu’une fois le départ situé à la jonction de deux plages.

#### Solution

Dans le DT4, la colonne « Du lundi au vendredi » distingue trois cadences. On compte les départs à partir du début de chaque plage, jusqu’à l’heure de fin exclue.

| Plage | Durée en minutes | Fréquence de départ | Départs comptés |
|---|---:|---|---:|
| 6 h à 7 h | 60 | Toutes les 20 min | $60/20=3$ |
| 7 h à 19 h | 720 | Toutes les 15 min | $720/15=48$ |
| 19 h à minuit | 300 | Toutes les 30 min | $300/30=10$ |

La première plage comprend les départs de 6 h, 6 h 20 et 6 h 40. Le départ de 7 h appartient à la deuxième. Le dernier départ du soir a lieu à 23 h 30. À chaque aller depuis le terminus choisi correspond un retour.

$$N_{\mathrm{AR}}=3+48+10$$

$$\boxed{N_{\mathrm{AR}}=61\ \text{allers-retours pour la flotte}}$$

### Q4.2

> [!INDICATION]
> Répartir les rotations entre les huit véhicules. Se placer ensuite dans le cas du véhicule qui en assure le plus et compter les trajets simples correspondants.

#### Solution

En divisant les 61 allers-retours par l’effectif de la flotte, on obtient la moyenne par véhicule.

$$\overline{n}=\frac{N_{\mathrm{AR}}}{N_{\text{véhicules}}}$$

$$\frac{61}{8}=7{,}625$$

L’arrondi à l’entier supérieur conduit à **huit allers-retours**. Par exemple, cinq véhicules peuvent effectuer huit allers-retours et les trois autres sept, ce qui donne bien 61 au total.

Entre Bayonne Marrac et Tarnos Garròs, un aller mesure 13,3 km. Le retour double la distance.

$$D_{\mathrm{jour}}=2n_{\mathrm{AR}}\,d_{\mathrm{aller}}$$

$$2\times8\times13{,}3=\boxed{212{,}8\ \mathrm{km}}$$

Le véhicule le plus sollicité parcourt donc environ **213 km**.

### Q4.3

> [!INDICATION]
> Relever la distance que l’énoncé fixe pour la suite et identifier la colonne du DT5 qui conduit à la consommation maximale.

#### Solution

La distance de calcul retenue pour cette étape est de 200 km. Dans le DT5, la situation la plus sévère correspond à la pleine charge et à une température supérieure à 35 °C. La consommation kilométrique est alors de 3,7 kWh/km.

$$E_{\mathrm{jour}}=c\,D_{\mathrm{jour}}$$

$$E_{\mathrm{jour}}=3{,}7\ \mathrm{kWh/km}\times200\ \mathrm{km}$$

$$\boxed{E_{\mathrm{jour}}=740\ \mathrm{kWh}}$$

Il faudrait disposer de cette énergie au départ si aucune borne ne pouvait alimenter le véhicule en journée.

### Q4.4

> [!INDICATION]
> Diviser le besoin par l’énergie stockable dans un bloc. Vérifier si l’entier immédiatement inférieur au quotient suffirait.

#### Solution

Chaque batterie stocke 50 kWh. Le rapport du besoin à la capacité d’un bloc est

$$\frac{E_{\mathrm{jour}}}{E_{\mathrm{bloc}}}=\frac{740}{50}$$

On obtient 14,8. Quatorze batteries stockeraient seulement 700 kWh. Quinze en stockent 750. **Il faut donc au minimum 15 batteries** pour assurer toute la journée sans apport intermédiaire.

> [!METHODE]
> Un nombre de composants nécessaires pour couvrir un besoin s’arrondit à l’entier supérieur. Pour un nombre de composants qui tiennent dans un espace donné, on compte les emplacements complets.

### Q4.5

> [!INDICATION]
> Utiliser le rectangle représentant une batterie à la même échelle que la vue de dessus. Repérer la seule zone réservée aux batteries et y reporter ce gabarit sans empiler les blocs.

#### Solution

Dans la zone 5 du DT6, le grand côté d’un bloc occupe pratiquement toute la largeur disponible. On répète donc le petit côté dans la longueur du bus. Trois gabarits tiennent côte à côte et l’espace restant ne permet pas d’en ajouter un quatrième.

La capacité maximale embarquée est

$$E_{\mathrm{max}}=N_{\mathrm{max}}E_{\mathrm{bloc}}$$

$$3\times50=\boxed{150\ \mathrm{kWh}}$$

**Le toit reçoit trois batteries au maximum.** Les 150 kWh stockables couvrent à peine plus d’un cinquième des 740 kWh nécessaires. Une partie de l’énergie doit entrer dans les batteries en cours de service. C’est la fonction des bornes de recharge aux terminus.

### Q4.6

> [!INDICATION]
> Choisir dans le DT3 la puissance de la borne rapide et convertir le temps d’arrêt en heures. Comparer l’apport obtenu à la dépense d’un trajet simple.

#### Solution

Le pantographe reçoit 500 kW pendant cinq minutes, soit un douzième d’heure. Le modèle suppose que toute l’énergie délivrée est stockée.

$$E_{\mathrm r}=P\,\Delta t$$

$$E_{\mathrm r}=500\times\frac{5}{60}\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm r}\approx41{,}7\ \mathrm{kWh}}$$

La dépense imposée pour un trajet est de 47 kWh. Le déficit après un trajet suivi d’une recharge vaut

$$\delta E=E_{\mathrm t}-E_{\mathrm r}$$

$$47-\frac{500}{12}\approx\boxed{5{,}3\ \mathrm{kWh}}$$

**Le biberonnage restitue un peu moins que la consommation d’un trajet.** La différence est fournie par la réserve constituée la nuit.

> [!PIEGE]
> La puissance de 500 kW est celle de la borne pour l’ensemble du bus. Multiplier l’énergie reçue par le nombre de blocs compterait trois fois le même apport.

### Q4.7

> [!INDICATION]
> Écrire sur une ligne les trois premiers événements de la journée, du départ à la première recharge. Repérer l’instant où la réserve est la plus faible.

> [!INDICATION]
> Compter séparément les trajets et les recharges effectués juste avant le dernier branchement. Établir ensuite un second bilan après ce branchement.

#### Solution

Le bus quitte le dépôt avec 150 kWh. Après le premier trajet, il reste 103 kWh. La première recharge porte la réserve à environ 144,7 kWh. La suite répète cette alternance de consommation puis d’apport.

Pour huit allers-retours, il y a seize trajets simples. On utilise maintenant les **47 kWh par trajet** fournis pour cette étude, ce qui représente 752 kWh pour les seize trajets. Les 740 kWh de Q4.3 correspondaient au kilométrage conventionnel de 200 km.

**À la dernière arrivée**, le véhicule vient de consommer pour la seizième fois, mais la seizième recharge reste à faire. Le bilan est

$$E_{\mathrm{arr}}=E_0-16E_{\mathrm t}+15E_{\mathrm r}$$

**Après le dernier arrêt de cinq minutes**, on ajoute l’énergie d’une recharge.

$$E_{\mathrm{fin}}=E_{\mathrm{arr}}+E_{\mathrm r}$$

Avec les 41,7 kWh arrondis de Q4.6, le calcul donne

$$150-16\times47+15\times41{,}7=\boxed{23{,}5\ \mathrm{kWh}}$$

$$23{,}5+41{,}7=\boxed{65{,}2\ \mathrm{kWh}}$$

En gardant $500/12$ kWh à chaque recharge jusqu’à la fin du calcul, on obtient

$$150-16\times47+15\times\frac{500}{12}=\boxed{23\ \mathrm{kWh}}$$

$$23+\frac{500}{12}\approx\boxed{64{,}7\ \mathrm{kWh}}$$

**La réserve passe ainsi de 23 kWh à l’arrivée à environ 64,7 kWh après recharge** si on arrondit seulement le résultat final.

> [!METHODE]
> Arrondir à 41,7 kWh ajoute environ 0,033 kWh à chaque apport. Sur quinze recharges, cet écart atteint 0,5 kWh. Conserver la fraction dans la calculatrice évite ce cumul.

### Q4.8

> [!INDICATION]
> Comparer deux arrivées successives. À quel moment doit-on vérifier que la batterie ne s’est jamais vidée ?

#### Solution

Entre deux arrivées, la dépense d’un trajet dépasse le gain d’une recharge. Chaque arrivée se fait donc avec une réserve plus faible que la précédente.

Le minimum de la journée est atteint juste avant la dernière recharge. Sans arrondi intermédiaire, le dernier départ s’effectue avec 70 kWh, ce qui permet de dépenser 47 kWh et d’arriver avec **23 kWh en réserve**. Le véhicule peut donc **assurer les huit allers-retours quotidiens**, sous les hypothèses de recharge de l’étude.

> [!PIEGE]
> Une réserve positive après branchement ne prouverait pas, à elle seule, que le véhicule a pu atteindre la borne. C’est la réserve juste avant branchement qui permet de conclure.

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

La borne surplombe la voie. Où passe la droite d’action de son poids par rapport à sa fixation ?

**Rappel de cours.** Le poids est vertical et s’applique au centre de gravité. Son moment mesure son effet de rotation. Sa valeur est le produit de la force par la distance perpendiculaire entre le point de fixation et la droite d’action.

### Q5.1

> [!INDICATION]
> Localiser d’abord l’abscisse de $G$ en utilisant l’abscisse connue de $A$. Vérifier ensuite la hauteur du point retenu sur le DR3.

#### Solution

L’axe horizontal part de $O$ et atteint 2 500 mm au droit du pied $A$. L’abscisse cherchée, 1 830 mm, représente un peu moins des trois quarts de cette distance.

$$\frac{x_G}{x_A}=\frac{1\,830}{2\,500}$$

Le rapport vaut 0,732. Sur le DR3, la verticale correspondante passe par $G_1$. Les deux autres points sont beaucoup plus proches de l’axe des ordonnées. Le DR3 corrigé indique 2 050 mm de hauteur et l’énoncé 2023 donne 2 090 mm. Ces deux valeurs désignent le même point parmi les trois proposés.

$$\boxed{G=G_1}$$

### Q5.3

> [!INDICATION]
> Inventorier les masses qui constituent la borne complète. Distinguer l’échelle de longueur du dessin et l’échelle choisie pour représenter les forces.

#### Solution

L’enveloppe de 144 kg et les éléments internes de 120 kg forment un ensemble de 264 kg. On multiplie sa masse par l’intensité de la pesanteur.

$$P=(m_{\mathrm{env}}+m_{\mathrm{int}})\,g$$

$$P=(144+120)\times9{,}81\ \mathrm N$$

$$P=2\,589{,}84\ \mathrm N$$

On retient **2 590 N**. Un centimètre de flèche représentant 500 N, la longueur à tracer est

$$\ell=\frac{P}{500\ \mathrm{N/cm}}$$

$$\ell\approx\boxed{5{,}2\ \mathrm{cm}}$$

Sur le DR3, **placer l’origine du vecteur en $G_1$, tracer une verticale de 5,2 cm vers le bas et la terminer par une pointe de flèche**. On peut inscrire $\vec P$ à côté du vecteur.

> [!PIEGE]
> Le dessin de la borne est au 1/20. Cette échelle sert pour une cote géométrique. Le vecteur poids possède sa propre échelle en newtons par centimètre.

### Q5.4

> [!INDICATION]
> Tracer la droite d’action du poids et sa parallèle passant par le pied. Dans quelle direction mesure-t-on l’écart le plus court entre ces deux droites ?

#### Solution

Le poids est vertical. Pour mesurer son bras de levier autour de $A$, il suffit donc de projeter $G$ et $A$ sur l’axe horizontal. L’abscisse de $A$ est supérieure à celle de $G$.

$$d=x_A-x_G$$

$$d=(2\,500-1\,830)\ \mathrm{mm}$$

$$\boxed{d=670\ \mathrm{mm}}$$

Sur le dessin à l’échelle 1/20, la longueur correspondante est

$$\ell_{\mathrm{dessin}}=\frac{d}{20}$$

$$\frac{670}{20}=33{,}5\ \mathrm{mm}$$

Tracer une double flèche horizontale entre la verticale de $G_1$ et la verticale en pointillés de $A$. **Inscrire la cote réelle de 670 mm** au-dessus de ce segment.

### Q5.5

> [!INDICATION]
> Imaginer que le pied de la borne puisse tourner autour de $A$. Une force verticale exercée en $A$ suffirait-elle à empêcher cette rotation ?

#### Solution

Le poids est appliqué à gauche du point de fixation. Il tend à faire basculer la borne dans le sens inverse des aiguilles d’une montre sur le dessin. En convertissant le bras de levier en mètres, on trouve la valeur de ce moment.

$$\lvert M_A(\vec P)\rvert=P\,d$$

$$2\,589{,}84\ \mathrm N\times0{,}670\ \mathrm m\approx1\,735\ \mathrm{N\,m}$$

Pour équilibrer la borne, le sol doit exercer deux actions.

- Une force verticale d’environ **2 590 N vers le haut** équilibre le poids.
- Un couple d’environ **1,74 kN·m dans le sens horaire** équilibre son moment.

**Une liaison encastrement obtenue par ancrage dans une fondation convient.** La forme de la borne seule laisse subsister le moment de basculement.

## Partie 6 — Le réseau informatique du Trambus (document de correction 2022)

Le DT7 et le DTS3 donnent le plan du réseau. On cherche combien de passagers peuvent recevoir une adresse.

**Rappel de cours.** Une adresse IPv4 comporte 32 bits répartis en quatre octets. Le préfixe indique le nombre de bits qui identifient le réseau. Les autres bits identifient les hôtes.

### Q6.1

> [!INDICATION]
> Se limiter aux équipements à bord du véhicule. Repérer ceux auxquels le schéma attribue explicitement une adresse du réseau local.

#### Solution

Le modem relie les équipements embarqués entre eux et assure la communication avec l’extérieur. Dans le véhicule, on relève les adresses suivantes.

| Équipement | Adresse avec préfixe |
|---|---|
| Modem Wi-Fi | `192.168.16.1/24` |
| Ordinateur de bord | `192.168.16.2/24` |
| Badgeuse | `192.168.16.9/24` |
| Afficheur | `192.168.16.10/24` |

**Quatre adresses sont déjà attribuées à bord.** Les antennes relais et le poste de supervision sont extérieurs au bus. Les capteurs des batteries échangent avec l’ordinateur de bord par le bus LIN.

### Q6.2

> [!INDICATION]
> Dans le masque, écrire autant de bits à 1 que l’indique le préfixe. Compléter les autres positions par des 0 et regrouper les bits par octets.

#### Solution

Le préfixe `/24` correspond à trois octets de huit bits à 1, puis un octet à 0. Un octet formé de huit bits à 1 vaut 255. Le masque est donc **`255.255.255.0`**.

Pour trouver l’adresse du réseau, on effectue un ET bit à bit entre une adresse du véhicule et ce masque. Avec l’adresse de la badgeuse, l’opération donne

```text
Adresse de la badgeuse    192.168.16.9
Masque                    255.255.255.0
Résultat du ET            192.168.16.0
```

Les trois premiers octets sont conservés. **Le réseau est `192.168.16.0/24`.**

### Q6.3

> [!INDICATION]
> Dénombrer les combinaisons possibles sur les bits laissés aux hôtes. Retirer les adresses réservées au fonctionnement du sous-réseau, puis celles déjà affectées.

#### Solution

Il reste huit bits pour identifier les hôtes. Ils donnent $2^8$ combinaisons, soit 256 adresses. On réserve `192.168.16.0` pour le réseau et `192.168.16.255` pour la diffusion.

La plage utilisable va donc de `192.168.16.1` à `192.168.16.254` inclus. Les quatre équipements de Q6.1 y occupent déjà une adresse chacun.

$$N_{\mathrm{libres}}=2^{32-24}-2-N_{\text{équipements}}$$

$$254-4=\boxed{250\ \text{adresses disponibles}}$$

### Q6.4

> [!INDICATION]
> Considérer un véhicule rempli à sa capacité maximale et une seule connexion par personne. Comparer le besoin à la réserve obtenue en Q6.3.

#### Solution

Le modèle étudié peut transporter 155 personnes. Avec une adresse par personne, le nombre d’adresses encore disponibles après attribution vaut

$$N_{\mathrm{restantes}}=N_{\mathrm{libres}}-N_{\mathrm{passagers}}$$

$$250-155=\boxed{95}$$

**Chaque passager peut obtenir une adresse IPv4.** Le plan d’adressage laisse même 95 adresses libres dans cette situation.

> [!PIEGE]
> Le nombre d’adresses permet de vérifier la capacité d’adressage. Pour estimer le débit accessible à chaque passager, il faudrait aussi connaître les performances des liaisons et leur utilisation simultanée.

## Partie 7 — Le Trambus s’inscrit-il dans une démarche de développement durable ?

La synthèse doit relier les choix techniques à leurs effets sur les usagers, le coût et l’environnement.

### Q7.1

> [!INDICATION]
> Préparer une phrase par dimension du développement durable. Choisir un résultat chiffré pour chaque comparaison en précisant ce que remplace le Trambus.

> [!INDICATION]
> Relier l’existence des bornes à la quantité de matériel à embarquer, puis à la masse que le moteur doit mettre en mouvement.

#### Solution

Les parcs relais des grandes voies d’arrivée donnent aux automobilistes la possibilité de **poursuivre leur trajet en bus**. Cette organisation peut réduire la congestion estivale. Le moteur électrique limite le bruit et les rejets locaux.

Le Trambus coûte à la collectivité **2,90 € par voyageur contre 3,40 € pour le tramway** à la fréquentation attendue. Sur 876 000 km, il évite **environ 1 139 tonnes de CO₂e par rapport au diesel**.

**Le biberonnage limite à trois le nombre de blocs embarqués** contre quinze pour stocker l’énergie de la journée. On réduit ainsi les impacts de fabrication des batteries et la masse à mettre en mouvement. Cette solution suppose que les bornes soient disponibles aux arrêts prévus.

## Enseignement spécifique — Systèmes d’information et numérique

**ie_Tram — Un tramway sur le bitume**

Chaque bloc de batteries possède un capteur intelligent (IBS). L’ordinateur de bord interroge séparément les trois capteurs pour suivre l’état du véhicule.

## Partie A — Comment détecter une défaillance des batteries ?

**Rappel de cours.** Une grandeur analogique varie de façon continue. Un convertisseur analogique-numérique (CAN) lui associe un code binaire parmi un nombre fini de codes. Le **quantum** est l’écart entre deux niveaux successifs de la grandeur mesurée.

### QA.1

> [!INDICATION]
> Suivre d’abord le courant depuis le shunt jusqu’à l’ordinateur de bord. Pour chaque composant, choisir dans la liste du DRS1 le verbe qui décrit son rôle.

> [!INDICATION]
> Repérer où les trois grandeurs mesurées deviennent des nombres utilisables par le contrôleur. En déduire la nature des informations de part et d’autre de ce composant.

#### Solution

Les trois voies d’entrée mesurent des grandeurs physiques différentes. Elles remplissent la même fonction. Le DRS1 se complète ainsi.

| Élément | Fonction | Rôle dans l’IBS |
|---|---|---|
| Résistance shunt | **Acquérir** | Fournir une tension proportionnelle au courant |
| Pont diviseur de tension | **Acquérir** | Fournir une image de la tension de batterie |
| Capteur de température | **Acquérir** | Mesurer la température du bloc |
| CAN | **Adapter** | Coder les tensions en nombres |
| Contrôleur | **Traiter** | Calculer les états de santé et de charge |
| Émetteur-récepteur LIN | **Communiquer** | Recevoir les demandes et transmettre la réponse |

Les cinq zones grisées se lisent de gauche à droite.

| Position dans le DRS1 | Nature de l’information |
|---|---|
| Grandeurs d’entrée de l’IBS | Analogique |
| Sorties des trois voies de mesure vers le CAN | Analogique |
| Sorties du CAN vers le contrôleur | Numérique |
| Échanges entre contrôleur et émetteur-récepteur | Numérique |
| Échanges sur le bus LIN | Numérique |

### QA.2

> [!INDICATION]
> Lire sur le DTS1 la valeur de la résistance parcourue par le courant de batterie. Appliquer la loi d’Ohm aux deux extrémités de la plage de courant.

#### Solution

Le shunt est une résistance de faible valeur. Le DTS1 donne **12 mΩ**, soit 0,012 Ω. L’IBS déduit le courant de la tension mesurée à ses bornes.

$$U_{\mathrm{Ibat}}=R_{\mathrm{shunt}}I_{\mathrm{bat}}$$

À 0 A, la tension est nulle. À 400 A, elle atteint

$$U_{\mathrm{max}}=12\times10^{-3}\times400\ \mathrm{V}$$

$$\boxed{U_{\mathrm{max}}=4{,}8\ \mathrm{V}}$$

Le convertisseur admet des tensions de 0 à 5 V. La part de son étendue effectivement utilisée vaut

$$u=\frac{U_{\mathrm{max}}}{U_{\mathrm{PE}}}$$

$$\frac{4{,}8}{5}=\boxed{96\,\%}$$

**Le courant maximal est mesurable sans saturation.** Il reste une marge de 0,2 V avant la pleine échelle.

### QA.3

> [!INDICATION]
> Déterminer le nombre de codes que l’on peut former sur 12 bits, puis répartir la plage du convertisseur entre ces codes.

> [!INDICATION]
> Reprendre la relation du shunt pour une variation de tension d’un seul quantum. Exprimer le résultat dans l’unité du cahier des charges.

#### Solution

Avec $n$ bits, le CAN dispose de $2^n$ codes. Son quantum de tension se calcule sur toute sa plage d’entrée de 5 V, soit 5 000 mV.

$$q_U=\frac{U_{\mathrm{PE}}}{2^n}$$

$$q_U=\frac{5\,000}{2^{12}}\ \mathrm{mV}$$

$$\boxed{q_U\approx1{,}221\ \mathrm{mV}}$$

Pour remonter au courant, on divise cette variation de tension par la résistance du shunt. Une tension en millivolts divisée par une résistance en ohms donne un courant en milliampères.

$$q_I=\frac{q_U}{R_{\mathrm{shunt}}}$$

$$q_I=\frac{5\,000}{4\,096\times0{,}012}\ \mathrm{mA}$$

$$\boxed{q_I\approx101{,}7\ \mathrm{mA}}$$

Un écart de 500 mA représente presque cinq pas de conversion. **La résolution est suffisante au regard du seuil de 500 mA.**

> [!PIEGE]
> Les 4,8 V de QA.2 représentent la tension produite par le courant maximal du bloc. Le quantum dépend de la pleine échelle du CAN, qui reste de 5 V. Ce calcul vérifie la finesse du codage. Une étude de l’erreur totale demanderait aussi les tolérances du shunt et du convertisseur.

## Partie B — Comment communiquer les informations à l’ordinateur de bord ?

**Rappel de cours.** Sur le bus LIN, le maître lance l’échange en émettant un en-tête. Le capteur interrogé fournit la réponse. Le débit indique combien de bits sont transmis par seconde, y compris ceux qui servent à délimiter ou à contrôler les données.

### QB.1

> [!INDICATION]
> Dessiner les champs du DTS2 en séparant l’en-tête de la réponse. Repérer le champ qui a un format particulier et compter, pour chaque octet, les bits qui l’encadrent.

#### Solution

Le Break comporte treize bits à 0 et un bit à 1. Les autres champs sont composés d’octets. Chaque octet occupe dix temps de bit sur la ligne, puisqu’il est encadré par un bit de début et un bit de fin.

| Émetteur | Champ | Composition | Bits |
|---|---|---|---:|
| Ordinateur de bord | Break | Début de trame | 14 |
| Ordinateur de bord | Sync | Octet de synchronisation encadré | 10 |
| Ordinateur de bord | Id | Six bits d’identifiant, deux de parité et deux d’encadrement | 10 |
| IBS | Data1 et Data2 | SoH puis SoC, chacun encadré | 20 |
| IBS | Checksum | Octet de contrôle encadré | 10 |

$$N=N_{\text{en-tête}}+N_{\text{réponse}}$$

$$14+10+10+20+10=\boxed{64\ \text{bits}}$$

> [!PIEGE]
> Les bits de parité sont déjà compris dans l’octet Id. Les ajouter au-delà de ses huit bits allongerait artificiellement la trame.

### QB.2

> [!INDICATION]
> Convertir le débit en bits par seconde. Déterminer la durée d’une interrogation puis tenir compte du nombre de capteurs distincts.

#### Solution

Le débit de 1 kbit/s correspond à 1 000 bit/s. Pour une trame de $N$ bits, la durée de transmission est

$$t_{\mathrm{trame}}=\frac{N}{D}$$

$$t_{\mathrm{trame}}=\frac{64}{1\,000}\ \mathrm{s}$$

$$\boxed{t_{\mathrm{trame}}=64\ \mathrm{ms}}$$

Chaque bloc est interrogé séparément. Pour trois échanges successifs sans temps mort,

$$t_{\mathrm{total}}=3t_{\mathrm{trame}}$$

$$3\times64=\boxed{192\ \mathrm{ms}}$$

**Les trois états sont transmis en moins de 500 ms.** Si des délais supplémentaires s’ajoutent, leur somme doit rester strictement inférieure à 308 ms pour conserver cette conformité.

### QB.3

> [!INDICATION]
> Sur le DRS2, partir du premier front descendant après le repos. Le long palier bas sert de repère. Utiliser ensuite les longueurs de champs déterminées en QB.1.

#### Solution

Au repos, la ligne reste au niveau 1. Les deux 1 dessinés à chacune des extrémités de la capture sont donc extérieurs aux 64 bits de la trame. En comptant à partir du premier 0, on obtient ce découpage du DRS2.

| Bits de la trame | Champ | Bits dans l’ordre de transmission |
|---|---|---|
| 1 à 14 | Break | `00000000000001` |
| 15 à 24 | Sync | `0 10101010 1` |
| 25 à 34 | Id et parité | `0 110101 ?? 1` |
| 35 à 44 | Data1, SoH | `0 11010010 1` |
| 45 à 54 | Data2, SoC | `0 01001100 1` |
| 55 à 64 | Checksum | `0 10111110 1` |

Pour annoter la capture, placer les séparations après les bits **14, 24, 34, 44, 54 et 64**. Le Break, Sync et Id forment l’en-tête envoyé par l’ordinateur. Les deux données et le contrôle forment la réponse de l’IBS. Dans Id, les deux `?` sont réservés à $P_0$ et $P_1$.

> [!METHODE]
> Vérifier le découpage avec Sync. Une fois son premier 0 et son dernier 1 retirés, le motif alterne régulièrement. Lu du poids fort au poids faible, il donne `01010101`, soit `55` en hexadécimal comme annoncé dans le DTS2.

### QB.4

> [!INDICATION]
> Écarter les bits d’encadrement de chaque champ. Dans Id, isoler aussi les positions de parité. Quel bit le protocole transmet-il le premier ?

> [!INDICATION]
> Placer les poids 1, 2, 4, 8 et ainsi de suite sous les bits utiles dans leur ordre d’arrivée. Additionner les poids placés sous des 1.

#### Solution

Le bus transmet le bit de poids faible en premier. Pour écrire un nombre binaire dans l’ordre usuel, on inverse l’ordre des bits utiles **à l’intérieur de chaque champ**, en conservant l’ordre des champs.

| Information | Bits dans l’ordre d’arrivée | Écriture usuelle, poids fort à gauche |
|---|---|---|
| Identifiant sur 6 bits | `110101` | **`101011`** |
| SoH sur 8 bits | `11010010` | **`01001011`** |
| SoC sur 8 bits | `01001100` | **`00110010`** |

L’identifiant vaut 43 en décimal. Pour les deux octets de données, la décomposition en puissances de deux donne

$$(01001011)_2=2^6+2^3+2^1+2^0$$

$$64+8+2+1=\boxed{75}$$

$$(00110010)_2=2^5+2^4+2^1$$

$$32+16+2=\boxed{50}$$

Sur le DRS2, on inscrit donc **75 pour le SoH et 50 pour le SoC**.

### QB.5

> [!INDICATION]
> Dans les deux rapports du DTS1, comparer les dénominateurs. Imaginer un bloc qui pourrait stocker 100 kWh à l’état neuf pour suivre les deux pourcentages.

#### Solution

Le **SoH de 75 %** décrit le vieillissement. L’énergie maximale que le bloc peut encore stocker représente 75 % de sa capacité énergétique à neuf. Le **SoC de 50 %** indique la fraction encore disponible de cette capacité réduite.

On note $E_0$ l’énergie maximale du bloc neuf, $E_{\mathrm{max}}$ son énergie maximale actuelle et $E$ l’énergie disponible.

$$E_{\mathrm{max}}=0{,}75\,E_0$$

$$E=0{,}50\,E_{\mathrm{max}}$$

$$\frac{E}{E_0}=0{,}50\times0{,}75$$

Ainsi, **le bloc est à moitié chargé et contient 37,5 % de sa capacité énergétique à neuf**. Un bloc qui pouvait stocker 100 kWh à neuf aurait une capacité actuelle de 75 kWh et contiendrait 37,5 kWh au moment de la mesure.

### QB.6

> [!INDICATION]
> Numéroter les bits en partant de la droite dans l’écriture usuelle de l’identifiant. Pour chaque expression, compter les 1 aux positions sélectionnées.

> [!INDICATION]
> Observer jusqu’où s’étend la barre de négation dans la seconde formule. Appliquer cette opération après les OU exclusifs.

#### Solution

L’écriture `101011` donne les bits dans l’ordre $id_5$ à $id_0$. On les range ici selon l’ordre de transmission.

| $id_0$ | $id_1$ | $id_2$ | $id_3$ | $id_4$ | $id_5$ |
|---|---|---|---|---|---|
| 1 | 1 | 0 | 1 | 0 | 1 |

Un OU exclusif de plusieurs bits vaut 1 si le nombre de 1 est impair. Pour le premier bit de parité, deux des quatre bits valent 1.

$$P_0=id_0\oplus id_1\oplus id_2\oplus id_4$$

$$1\oplus1\oplus0\oplus0=\boxed{0}$$

Pour le second bit, il y a trois 1. Le OU exclusif vaut donc 1, puis la négation inverse le résultat.

$$P_1=\overline{id_1\oplus id_3\oplus id_4\oplus id_5}$$

$$\overline{1\oplus1\oplus0\oplus1}=\boxed{0}$$

Sur le DRS2, faire descendre le signal après $id_5$, tracer **deux temps de bit à 0**, puis remonter à 1 pour le bit de fin. Le champ Id complet se lit `0 110101 00 1` dans l’ordre temporel.

Les deux valeurs coïncident avec celles de l’ordinateur. **Aucune erreur de parité n’est détectée sur l’identifiant.**

> [!PIEGE]
> Ces deux parités portent sur les six bits d’identifiant. Elles ne permettent pas à elles seules de garantir l’intégrité des deux octets de données.

## Partie C — Comment gérer le biberonnage ?

Le système arbitre entre ponctualité et autonomie après avoir vérifié l’état des batteries.

**Rappel de cours.** Avec ET, les deux conditions doivent être vraies. Avec OU, une seule suffit. Une boucle `TANT QUE` vérifie sa condition avant chaque passage.

### QC.1

> [!INDICATION]
> Écrire séparément la règle qui dépend de l’horaire et celle qui s’applique même si le bus est en retard. Déterminer si chacune peut suffire à déclencher la charge.

> [!INDICATION]
> Remplacer le test sur la moyenne par un test sur la somme des trois pourcentages. Penser à multiplier aussi le seuil.

#### Solution

Pour un véhicule fonctionnel et à l’heure, l’énoncé 2023 demande la charge tant que les batteries ne sont pas chargées en moyenne à plus de 90 %. Pour la somme $S$ des trois états de charge exprimés en pourcentage, le test s’écrit

$$\frac{S}{3}\le 90$$

En multipliant par trois, on obtient

$$S\le 270$$

L’autre motif de charge est le manque d’énergie pour le prochain trajet. Il suffit à lui seul, même en cas de retard. L’expression à utiliser est donc

```text
(NON Retard ET (SOC1 + SOC2 + SOC3 ≤ 270)) OU (EBatt < Emin)
```

Le document de correction de 2022 utilise $S<270$. À 90 % exactement, la condition liée à l’horaire est donc satisfaite selon l’énoncé 2023 et fausse avec le test de 2022.

| Énergie disponible | Horaire | Demande de charge |
|---|---|---|
| Inférieure au minimum | Quelconque | Oui |
| Au moins égale au minimum | En retard | Non |
| Au moins égale au minimum | À l’heure | Oui si la moyenne vaut au plus 90 % |

> [!PIEGE]
> Si `NON Retard` portait sur l’ensemble de l’expression, le véhicule en retard ne pourrait jamais demander de charge, même à court d’énergie. Les parenthèses doivent garder ce deuxième motif indépendant.

### QC.2

> [!INDICATION]
> Sur l’algorigramme du DTS4, distinguer le test de fonctionnement, la boucle de charge et les deux chemins de sortie. Dans le DTS5, examiner les paramètres et la valeur renvoyée par chaque fonction.

> [!INDICATION]
> Comparer les informations disponibles avant la boucle et après une nouvelle lecture des batteries. Quelle grandeur doit être recalculée pour le prochain test ?

#### Solution

La ligne 3 utilise les trois SoH pour produire un booléen. Aux lignes 6 et 11, l’estimation de l’énergie nécessite les six valeurs dans l’ordre des couples santé-charge. La ligne 7 reprend la condition de QC.1 pour l’énoncé 2023. Les lignes 13 et 15 correspondent aux deux issues du DTS4.

```text
 1 Fonction gererBiberonnage(idTram)
 2   SOH1, SOC1, SOH2, SOC2, SOH3, SOC3 ← lectureDonnees(idTram)
 3   tramFonctionnel ← donnerEtatTram(SOH1, SOH2, SOH3)
 4   SI tramFonctionnel ALORS
 5     Retard ← horaireDepasse(idTram)
 6     EBatt ← estimerEnergie(SOH1, SOC1, SOH2, SOC2, SOH3, SOC3)
 7     TANT QUE (NON Retard ET (SOC1 + SOC2 + SOC3 ≤ 270))
                OU (EBatt < Emin) FAIRE
 8       demanderCharge(idTram)
 9       Retard ← horaireDepasse(idTram)
10       SOH1, SOC1, SOH2, SOC2, SOH3, SOC3 ← lectureDonnees(idTram)
11       EBatt ← estimerEnergie(SOH1, SOC1, SOH2, SOC2, SOH3, SOC3)
12     FIN TANT QUE
13     stopperCharge(idTram)
14   SINON
15     stopperTram(idTram)
16   FIN SI
```

- **Ligne 13.** Lorsque les deux motifs de recharge ont disparu, `stopperCharge` informe le conducteur qu’il peut interrompre la charge et repartir.
- **Ligne 15.** Si l’état général est insatisfaisant, la branche `SINON` mène à `stopperTram`. Le conducteur reçoit l’ordre de stopper définitivement le véhicule.

> [!METHODE]
> Pour vérifier une boucle, retrouver dans son corps les instructions qui actualisent son test. Ici, la ligne 9 actualise le retard, la ligne 10 les mesures et la ligne 11 l’énergie. Sans ces mises à jour, la décision pourrait rester inchangée malgré la recharge.

### QC.3

> [!INDICATION]
> Réévaluer séparément les deux termes du OU dès que le retard est constaté. Suivre ensuite la branche de l’algorigramme correspondant au résultat du test.

#### Solution

La moyenne de 50 % correspond à une somme de 150. Le test de charge moyenne est vrai, mais `NON Retard` est faux. Leur ET est donc faux. L’énergie disponible dépasse le minimum, donc `EBatt < Emin` est faux également.

La condition vaut `FAUX OU FAUX`. La boucle se termine à la prochaine évaluation. **La ligne 13 ordonne au conducteur de stopper la charge et de repartir.**

## Bilan

- **Pour comparer deux solutions**, fixer la même distance pour les émissions et la même fréquentation pour les coûts. Les gains de 1 139 tonnes de CO₂e par bus et de 0,50 € par voyageur portent sur des références différentes.
- **Pour vérifier l’autonomie**, chercher le minimum avant recharge. Ici, les 23 kWh restants prouvent que le dernier terminus est accessible.
- **Pour décoder une trame**, distinguer les 64 bits transmis des seuls bits utiles. Ôter l’encadrement de chaque octet avant de rétablir l’ordre des poids.
- **Pour tester une décision**, examiner le changement d’horaire et les seuils d’énergie et de charge. Un retard autorise à écourter la recharge seulement si l’énergie suffit pour le prochain trajet.

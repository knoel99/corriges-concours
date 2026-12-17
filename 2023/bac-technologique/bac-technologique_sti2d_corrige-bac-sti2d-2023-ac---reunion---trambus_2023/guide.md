# Bac technologique STI2D — Corrigé — Bac STI2D 2023 AC - Réunion - Trambus 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1e42a269818e6fd6520641e7d6ac65103454a196#diff-18da39def0367ecb0c5745f7dc51d2ba40006b3ea6fef43a13e2ff9a6e60c93c) |

## Présentation du sujet

Le Trambus du Pays basque peut-il réduire la circulation automobile tout en assurant le service du vendredi sur la ligne T2 ? Au terminus de Garròs, comment choisir un mur de soutènement et éclairer le parc relais ? Ces deux études indépendantes composent l’épreuve de 4 h d’ingénierie, innovation et développement durable, spécialité architecture et construction.

- **Partie commune, 2 h 30 et 12 points.** Les parties 1 à 3 comparent les modes de transport. Les parties 4 et 5 vérifient l’autonomie du bus et la stabilité de la borne. L’étude se termine par le réseau embarqué et une synthèse.
- **Enseignement spécifique, 1 h 30 et 8 points.** La partie A traite des quantités et des délais, la partie B du prix des travaux, la partie C de l’éclairage du parking.

Commencer par les lectures de documents et les conversions de Q1.2, Q2.1 à Q2.3 et QC.2. Réserver du temps au bilan entre deux recharges, aux cases du planning et au contrôle du devis. Sur les deux copies séparées, renvoyer aux documents réponses concernés et joindre toutes les feuilles demandées.

**Repères de lecture.** Le PDF fourni est la correction de la session 2022 (22-2D2IDACME2C). Ce corrigé en conserve les 43 repères et indique les écarts avec l’énoncé Réunion 2023 (23-2D2IDACLR1, 39 questions). Pour cet énoncé, lire les 5.2, 5.3 et 5.4 aux repères Q5.3, Q5.4 et Q5.5 ci-dessous. La synthèse 6.1 se trouve en Q7.1. Les quatre questions sur le réseau portent sur la correction de 2022.

## Partie commune — Le Trambus du Pays Basque

Les deux lignes totalisent 25,2 km. Les résultats de l’étude de mobilité concernent l’agglomération, tandis que le calcul d’autonomie porte sur un véhicule de la ligne T2.

## Partie 1 — Le Trambus est-il pertinent d’un point de vue sociétal ?

Le DT1 associe une prévision à dix ans, une mesure de fréquentation estivale et une carte des déplacements. Chacune de ces informations répond à une question différente.

### Q1.1

> [!INDICATION]
> Séparer ce qui risque de se produire sans intervention des objectifs que se donnent les élus.

#### Solution

Le DT1 distingue deux échelles de temps. La prévision à dix ans concerne l’évolution du parc automobile. Le diagramme en barres décrit l’écart saisonnier de population.

Sans changement, l’agglomération prévoit **30 % de voitures supplémentaires en dix ans**. La forte fréquentation touristique en été aggrave le risque de saturation des voies.

Le programme vise à réduire les embouteillages, le bruit et la pollution. Il doit offrir **une alternative fiable à la voiture**, y compris aux heures de pointe et en été, à un coût maîtrisé pour les usagers. Les correspondances entre voiture, bus, vélo et marche doivent faciliter le changement de mode de déplacement.

> [!METHODE]
> Pour chaque objectif, chercher un effet observable. Par exemple, réduire la dépendance à la voiture se traduirait par une baisse de la part des trajets accomplis entièrement en voiture.

### Q1.2

> [!INDICATION]
> Repérer les deux hauteurs de barres du DT1 puis choisir la population de référence.

> [!INDICATION]
> Sur le diagramme circulaire, associer chaque secteur à son pictogramme.

#### Solution

**Rappel de cours.** Un taux d’évolution rapporte une variation à la valeur initiale. Ici, la référence est la population présente hors saison.

La population passe de 160 000 personnes hors saison à 365 274 pendant la première quinzaine d’août.

$$
\begin{aligned}
\Delta N &= N_{\text{août}}-N_{\text{hors saison}} \\
&= 365\,274-160\,000 \\
&= 205\,274
\end{aligned}
$$

$$
\begin{aligned}
t &= \frac{\Delta N}{N_{\text{hors saison}}} \\
&= \frac{205\,274}{160\,000} \\
&\approx 128{,}3\,\%
\end{aligned}
$$

Il y a **205 274 personnes supplémentaires**, soit une augmentation d’environ **128 %**. La **voiture** arrive en tête avec **81 %** des arrivées de touristes.

> [!PIEGE]
> Une hausse supérieure à 100 % est possible. La population estivale représente environ 228 % de la population de départ. Les 81 % portent sur un autre ensemble, celui des touristes et de leur mode d’arrivée.

### Q1.3

> [!INDICATION]
> Superposer mentalement la carte des flux du DT1 et les trois parcs déjà entourés sur le DR1.

> [!INDICATION]
> Repérer la plus grosse flèche encore dépourvue de parc et chercher où elle rejoint une ligne de transport.

#### Solution

La largeur des flèches traduit le trafic journalier. La longueur d’une flèche donne surtout une indication géographique.

Sur le DR1, je place un quatrième symbole **P+R au sud-ouest de l’agglomération, vers la gare de Biarritz**, sur l’axe venant de Saint-Jean-de-Luz par Bidart, au contact du tracé de transport collectif.

Le DT1 indique environ **30 000 véhicules par jour** sur cet axe. Les trois autres parcs desservent déjà les grands flux du nord vers Tarnos, de l’est vers Navarre et du sud vers Bassussarry. Ces implantations périphériques permettent de laisser la voiture avant de gagner le centre.

> [!METHODE]
> Un parc relais doit intercepter un flux important avant la zone encombrée et permettre une correspondance courte. La carte justifie un secteur d’implantation. Le choix d’une parcelle demanderait une étude de terrain.

### Q1.4

> [!INDICATION]
> Relier le besoin de déplacement, la localisation des parcs et l’effet attendu dans le centre.

#### Solution

Le raisonnement porte sur l’usage quotidien. Un automobiliste doit pouvoir laisser son véhicule, attendre peu de temps et atteindre sa destination en transport collectif. C’est ce transfert d’une partie du trajet qui réduit la circulation urbaine.

**Le projet est pertinent sur le plan sociétal.** Habitants et visiteurs peuvent rejoindre les centres sans y conduire ni y chercher une place. En interceptant les principaux flux aux entrées de l’agglomération, le Trambus peut réduire la congestion et les nuisances, sous réserve d’une desserte suffisamment fréquente et fiable.

## Partie 2 — Le Trambus en agglomération est-il pertinent d’un point de vue écologique ?

On compare deux autobus sur le même kilométrage. **Rappel de cours.** Une analyse du cycle de vie inclut les émissions liées à la fabrication, à l’utilisation et à la fin de vie. Le DT2 les exprime en grammes d’équivalent CO₂ par kilomètre.

### Q2.1

> [!INDICATION]
> Utiliser le nombre de jours conventionnel indiqué pour chaque année de service.

#### Solution

Pour une distance journalière $d$, sur $n$ années de $j$ jours, la distance parcourue par un bus vaut

$$
\begin{aligned}
D &= d\,j\,n \\
&= 200\times365\times12 \\
&= \boxed{876\,000\ \mathrm{km}}
\end{aligned}
$$

> [!METHODE]
> Vérifier l’ordre de grandeur en passant par une année. Les 73 000 km annuels conduisent à un peu moins de 900 000 km en douze ans.

### Q2.2

> [!INDICATION]
> Identifier la barre « VTH Diesel ». Vérifier l’unité de l’axe vertical avant de convertir le total en tonnes.

#### Solution

Le produit du facteur kilométrique par la distance donne des grammes. Une tonne contient mille kilogrammes, chacun de mille grammes.

Le DT2 donne **1 544 g CO₂e/km** pour le diesel. Pour un facteur $f$ exprimé en g CO₂e/km et une distance $D$ en km, la masse en tonnes est

$$
\begin{aligned}
M_{\mathrm{diesel}} &= \frac{f_{\mathrm{diesel}}D}{10^6} \\
&= \frac{1\,544\times876\,000}{10^6} \\
&= \boxed{1\,352{,}544\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

> [!PIEGE]
> Le graphique donne déjà une moyenne par kilomètre sur toute la durée de vie. Les douze années figurent dans la distance calculée en Q2.1. Les compter à nouveau multiplierait le résultat par douze.

### Q2.3

> [!INDICATION]
> Choisir la barre du véhicule à batteries et garder la même distance qu’en Q2.2.

#### Solution

Le DT2 distingue le VEB des véhicules à hydrogène, désignés par VEH. L’énergie du Trambus est stockée dans des batteries rechargées par une prise ou un pantographe.

Le véhicule électrique à batteries (VEB) a une empreinte de **244 g CO₂e/km**.

$$
\begin{aligned}
M_{\mathrm{VEB}} &= \frac{f_{\mathrm{VEB}}D}{10^6} \\
&= \frac{244\times876\,000}{10^6} \\
&= \boxed{213{,}744\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

Le résultat équivaut à 213 744 kg CO₂e. Le rapport entre les deux masses est le même qu’entre les deux hauteurs de barres, puisque le kilométrage est commun.

### Q2.4

> [!INDICATION]
> Prendre le bus diesel comme référence et calculer la quantité évitée par le changement de motorisation.

#### Solution

Le gain est positif si le véhicule de remplacement réduit les émissions. On conserve les masses sans arrondir jusqu’à la soustraction.

Le gain par autobus sur douze ans est

$$
\begin{aligned}
\Delta M &= M_{\mathrm{diesel}}-M_{\mathrm{VEB}} \\
&= 1\,352{,}544-213{,}744 \\
&= 1\,138{,}8\ \mathrm{t\ CO_2e}
\end{aligned}
$$

Le VEB évite donc **environ 1 139 tonnes de CO₂e** par rapport au diesel.

> [!METHODE]
> On peut vérifier le résultat à partir du seul écart des facteurs. Chaque kilomètre économise 1,300 kg CO₂e. Rapportée aux émissions du diesel, la baisse atteint environ 84,2 %.

### Q2.5

> [!INDICATION]
> Distinguer les effets ressentis dans la rue de l’empreinte calculée sur douze ans.

#### Solution

La distance parcourue détermine le gain cumulé. Pour exprimer la réduction en pourcentage du bilan initial, on calcule

$$
\begin{aligned}
g &= \frac{\Delta M}{M_{\mathrm{diesel}}} \\
&= \frac{1\,138{,}8}{1\,352{,}544} \\
&\approx 84{,}2\,\%
\end{aligned}
$$

En circulation, le moteur électrique ne rejette **aucun CO₂ à l’échappement** et réduit le bruit de motorisation. Les voyageurs gagnent en confort. Le DT2 relève aussi un avantage économique pour la collectivité quand on tient compte des coûts sanitaires du bruit et de la pollution ainsi que de l’impact climatique de l’exploitation.

La fabrication des batteries et la production d’électricité contribuent au bilan. Sur les 876 000 km étudiés, le VEB réduit néanmoins l’empreinte d’environ **84 %** par rapport au diesel. **Le choix est donc écologiquement pertinent** dans les conditions du DT2.

## Partie 3 — Le Trambus est-il la meilleure solution d’un point de vue économique ?

Le DR2 donne le coût d’un voyage pour l’agglomération en fonction de la fréquentation quotidienne. Les deux courbes ont les mêmes axes, ce qui permet une comparaison directe.

### Q3.1

> [!INDICATION]
> Vérifier la période de référence indiquée en abscisse du DR2.

#### Solution

L’objectif de fréquentation concerne le réseau entier. On répartit les voyages entre les jours de l’année sans diviser par le nombre de lignes ou de véhicules.

Pour huit millions de voyageurs par an, la fréquentation quotidienne moyenne vaut

$$
\begin{aligned}
N_{\mathrm{jour}} &= \frac{N_{\mathrm{an}}}{365} \\
&= \frac{8\,000\,000}{365} \\
&\approx \boxed{21\,918\ \text{voyageurs par jour}}
\end{aligned}
$$

Sur le DR2, on place cette valeur en abscisse entre 18 000 et 36 000, près de 22 000, puis on trace la verticale correspondante.

> [!METHODE]
> L’intervalle entre les deux premières graduations vaut 18 000. L’abscisse cherchée se trouve à environ 22 % de cet intervalle à partir de 18 000, un peu avant le quart.

### Q3.2

> [!INDICATION]
> À l’abscisse retenue, projeter horizontalement chacune des deux intersections vers l’axe des coûts.

#### Solution

La légende associe les ronds au tramway et les losanges au Trambus. Sur l’axe vertical, deux lignes horizontales successives sont espacées de 0,50 €.

La lecture graphique du DR2 à 21 918 voyageurs par jour donne les coûts moyens suivants.

| Mode de transport | Coût pour l’agglomération par voyage |
|---|---:|
| Tramway, courbe orange | **environ 3,40 €** |
| Trambus, courbe bleue | **environ 2,90 €** |

> [!PIEGE]
> Ces montants sont des lectures approchées du coût supporté par l’agglomération. Le graphique ne donne pas le prix du billet payé par le voyageur.

### Q3.3

> [!INDICATION]
> Comparer le coût des deux modes pour un même nombre de voyages.

#### Solution

Les deux courbes baissent lorsque le nombre de voyageurs augmente. Il faut donc les comparer sur une même verticale.

À la fréquentation prévue, l’écart par voyage vaut

$$
\begin{aligned}
\Delta c &= c_{\text{tramway}}-c_{\text{Trambus}} \\
&\approx 3{,}40-2{,}90 \\
&\approx 0{,}50\ \text{euro}
\end{aligned}
$$

**Le Trambus est le plus économique des deux modes étudiés** pour l’agglomération à ce niveau de fréquentation.

À titre de contrôle, un écart de cinquante centimes sur huit millions de voyages représente un ordre de grandeur de quatre millions d’euros par an. Cette estimation dépend de la fréquentation effective et de la précision de lecture.

## Partie 4 — Les apports d’énergie électrique sont-ils suffisants pour que les véhicules puissent effectuer les trajets aller-retour quotidiens ?

On passe du service de la ligne T2 à la distance parcourue par un bus, puis à l’énergie qu’il doit emporter. **Rappel de cours.** Une puissance en kW multipliée par une durée en heures donne une énergie en kWh. La capacité de la batterie borne l’énergie stockée à un instant donné.

### Q4.1

> [!INDICATION]
> Lire la colonne du vendredi dans le DT4. Compter les départs depuis un seul terminus sans compter deux fois les changements de cadence.

#### Solution

Un aller-retour représente un départ à chaque extrémité. Compter les départs d’une seule extrémité donne le nombre de rotations complètes dans le modèle du sujet.

Sur chaque plage horaire du vendredi, on divise la durée de la plage par l’intervalle entre deux passages. Les plages incluent leur début et excluent leur fin.

| Plage horaire | Durée en minutes | Intervalle en minutes | Départs |
|---|---:|---:|---:|
| 6 h à 7 h | 60 | 20 | 3 |
| 7 h à 19 h | 720 | 15 | 48 |
| 19 h à minuit | 300 | 30 | 10 |

$$
\begin{aligned}
N_{\mathrm{AR}} &= 3+48+10 \\
&= \boxed{61\ \text{allers-retours}}
\end{aligned}
$$

Les huit véhicules assurent donc ensemble une soixantaine d’allers-retours.

> [!PIEGE]
> La première plage donne les départs de 6 h, 6 h 20 et 6 h 40. Celui de 7 h appartient à la plage suivante. Le dernier départ du soir est à 23 h 30.

### Q4.2

> [!INDICATION]
> Répartir les rotations entre les huit véhicules, puis appliquer l’arrondi demandé.

> [!INDICATION]
> Vérifier si les 13,3 km séparent les deux terminus ou correspondent à un circuit complet.

#### Solution

Le calcul porte sur une journée chargée. L’arrondi supérieur sert à déterminer le nombre de trajets que le véhicule doit pouvoir effectuer.

La moyenne par véhicule est

$$
\begin{aligned}
\overline n &= \frac{N_{\mathrm{AR}}}{N_{\mathrm{bus}}} \\
&= \frac{61}{8} \\
&= 7{,}625
\end{aligned}
$$

Le dimensionnement retient **8 allers-retours par bus**. Pour une distance $\ell$ entre terminus, on obtient

$$
\begin{aligned}
d &= 2n\ell \\
&= 2\times8\times13{,}3 \\
&= \boxed{212{,}8\ \mathrm{km}}
\end{aligned}
$$

Cela représente environ **213 km par jour** pour le véhicule le plus sollicité.

> [!METHODE]
> On peut répartir les 61 rotations entre cinq bus effectuant huit allers-retours et trois bus en effectuant sept. Cela explique pourquoi le cas dimensionnant peut correspondre à huit rotations sans que la ligne en effectue 64.

### Q4.3

> [!INDICATION]
> Reprendre la distance arrondie imposée pour la suite et chercher la colonne la plus défavorable du DT5.

#### Solution

À pleine charge et par plus de 35 °C, le DT5 indique une consommation de 3,7 kWh/km. Avec la distance conventionnelle de 200 km, le besoin journalier sans recharge intermédiaire vaut

$$
\begin{aligned}
E_{\text{jour}} &= c\,d_{\text{retenue}} \\
&= 3{,}7\times200 \\
&= \boxed{740\ \mathrm{kWh}}
\end{aligned}
$$

> [!PIEGE]
> La distance déduite de l’horaire sert à vérifier l’ordre de grandeur. Pour le calcul de capacité, le sujet fixe ensuite 200 km. La consommation de 2,55 kWh/km correspondrait à une charge et à une température différentes.

### Q4.4

> [!INDICATION]
> Chercher le plus petit nombre entier de batteries qui suffit pour la journée entière.

#### Solution

Les capacités des batteries s’ajoutent. Avec un nombre entier $n$ de modules, le stock d’énergie doit satisfaire la condition

$$
n E_{\text{batterie}}\geq E_{\text{jour}}
$$

Chaque batterie stocke 50 kWh. Le nombre théorique de batteries est

$$
\begin{aligned}
n_{\text{th}} &= \frac{E_{\text{jour}}}{E_{\text{batterie}}} \\
&= \frac{740}{50} \\
&= 14{,}8
\end{aligned}
$$

Il faut **15 batteries** pour disposer d’au moins 740 kWh.

Quatorze batteries fourniraient 700 kWh, soit un manque de 40 kWh. Quinze fournissent 750 kWh.

### Q4.5

> [!INDICATION]
> Reporter le gabarit de batterie à la même échelle dans la seule zone 5 du DT6. La superposition est interdite.

#### Solution

La vue de dessus et le rectangle de référence sont à la même échelle. Il suffit de comparer les encombrements sur le dessin. Le pantographe, les auxiliaires et les systèmes de refroidissement occupent déjà les autres zones.

La grande dimension d’une batterie occupe la largeur de la zone 5. Dans le sens de la longueur du bus, on peut juxtaposer trois gabarits. Une mesure sur le DT6, à taille d’origine, donne environ 29 mm sur 19 mm pour la zone et 9 mm sur 19 mm pour un gabarit. Quatre gabarits occuperaient donc une aire supérieure à celle de la zone, même en les faisant pivoter. Le toit reçoit donc **au maximum trois batteries**.

$$
\begin{aligned}
E_{\max} &= n_{\max}E_{\text{batterie}} \\
&= 3\times50 \\
&= \boxed{150\ \mathrm{kWh}}
\end{aligned}
$$

Les 15 batteries nécessaires pour la journée ne tiennent pas sur le toit. **Les recharges partielles aux terminus, ou biberonnages, sont indispensables.**

Une vérification par l’autonomie donne le même diagnostic. Avec 150 kWh et une consommation de 3,7 kWh/km, le bus pourrait parcourir environ 40,5 km sans apport extérieur.

### Q4.6

> [!INDICATION]
> Convertir la durée de l’arrêt en heures avant d’utiliser la puissance de la borne.

> [!INDICATION]
> Comparer l’apport à la consommation annoncée pour un trajet simple.

#### Solution

Le DT3 présente deux chargeurs. Celui du dépôt fonctionne pendant la nuit. Au terminus, le pantographe reçoit la puissance de la borne rapide durant les cinq minutes d’arrêt.

À puissance constante et en négligeant les pertes de charge, la borne apporte à l’ensemble des batteries

$$
\begin{aligned}
E_{\mathrm{r}} &= P\,\Delta t \\
&= 500\times\frac{5}{60}\ \mathrm{kWh} \\
&= \frac{125}{3}\ \mathrm{kWh} \\
&\approx \boxed{41{,}7\ \mathrm{kWh}}
\end{aligned}
$$

Un trajet consomme 47 kWh. Chaque arrêt compense presque toute cette dépense, avec un **déficit d’environ 5,3 kWh par trajet**.

> [!PIEGE]
> Les 500 kW sont fournis au véhicule entier. Les trois batteries se partagent cet apport. Conserver la fraction exacte pour les calculs répétitifs.

### Q4.7

> [!INDICATION]
> Dessiner les deux derniers trajets en plaçant les recharges entre les arrivées et les départs.

> [!INDICATION]
> À la dernière arrivée, compter séparément le nombre de consommations et le nombre de recharges déjà effectuées.

#### Solution

Suivre le stock à quelques instants permet de vérifier le nombre de recharges déjà reçues. Les valeurs du tableau sont arrondies après calcul.

| Instant | Trajets achevés | Recharges reçues en ligne | Stock |
|---|---:|---:|---:|
| Départ du matin | 0 | 0 | 150 kWh |
| Première arrivée | 1 | 0 | 103 kWh |
| Deuxième départ | 1 | 1 | 144,7 kWh |
| Départ du dernier trajet | 15 | 15 | 70 kWh |
| Dernière arrivée | 16 | 15 | 23 kWh |
| Fin de la dernière recharge | 16 | 16 | 64,7 kWh |

La première recharge ne sature pas les batteries. Comme l’apport est inférieur à la dépense d’un trajet, les recharges suivantes peuvent aussi être entièrement stockées.

Huit allers-retours représentent 16 trajets simples. À l’arrivée au dernier terminus, il y a eu 16 consommations et seulement 15 recharges intermédiaires. En partant du stock plein $E_0$, il reste donc

$$
\begin{aligned}
E_{\text{avant}} &= E_0-16E_{\text{trajet}}+15E_{\mathrm r} \\
&= 150-16\times47+15\times\frac{125}{3} \\
&= \boxed{23\ \mathrm{kWh}}
\end{aligned}
$$

Après le dernier biberonnage, la charge est

$$
\begin{aligned}
E_{\text{après}} &= E_{\text{avant}}+E_{\mathrm r} \\
&= 23+\frac{125}{3} \\
&\approx \boxed{64{,}7\ \mathrm{kWh}}
\end{aligned}
$$

Avec l’arrondi intermédiaire de 41,7 kWh par arrêt, les deux valeurs deviennent respectivement **23,5 kWh et 65,2 kWh**.

> [!METHODE]
> Pour contrôler le bilan, compter 16 trajets à 47 kWh, soit 752 kWh, et 15 arrêts de cinq minutes, soit 1 h 15 de charge à 500 kW. Les 625 kWh reçus s’ajoutent aux 150 kWh du matin. Les 740 kWh de Q4.3 relevaient d’une estimation différente.

### Q4.8

> [!INDICATION]
> Chercher à quel instant de la journée le stock d’énergie est le plus faible.

#### Solution

Une valeur positive après une recharge ne permet pas, à elle seule, d’affirmer que le bus a pu atteindre la borne. On compare les niveaux juste avant chacune des recharges.

Les stocks successifs à l’arrivée diminuent puisque la recharge compense moins de 47 kWh. Le minimum est atteint **avant la dernière recharge**. Il reste alors 23 kWh, donc le stock est resté positif toute la journée. **Les huit allers-retours sont réalisables** dans les conditions de l’étude.

> [!METHODE]
> On peut aussi vérifier le stock au départ du dernier trajet. Le bus dispose alors de 70 kWh. Il peut consommer les 47 kWh annoncés et atteindre le terminus avec la réserve calculée. La conclusion suppose que chaque arrêt permet bien cinq minutes de charge à la puissance retenue.

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

On étudie la borne dans le plan du DR3. **Rappel de cours.** À l’équilibre, la somme des forces et la somme de leurs moments sont nulles. Une force dont la droite d’action passe à distance du pied de la borne tend à la faire tourner.

### Q5.1

> [!INDICATION]
> Projeter successivement les trois points du DR3 sur les axes. Comparer d’abord leurs abscisses à celle de G.

#### Solution

L’origine est en bas à gauche du DR3. L’abscisse augmente vers la droite et l’ordonnée vers le haut. Le centre de gravité d’une borne courbe peut se situer en dehors de son enveloppe matérielle.

**Le centre de gravité est le point $G_1$.** Son abscisse de 1 830 mm représente environ les trois quarts de celle de $A$, qui vaut 2 500 mm. Parmi les trois points proposés, $G_1$ est à cette position, à gauche de la verticale passant par le pied $A$.

Dans l’énoncé 2023, l’ordonnée fournie est de 2 090 mm. Le DR3 annoté de la correction indique 2 050 mm. L’abscisse suffit pour identifier le point et calculer le moment du poids.

### Q5.3

> [!INDICATION]
> Additionner les masses de tous les éléments de la borne avant de calculer le poids.

> [!INDICATION]
> Utiliser l’échelle des forces pour tracer le vecteur à partir du centre de gravité.

#### Solution

**Rappel de cours.** La masse se mesure en kilogrammes. Le poids est une force d’intensité $mg$ en newtons. Sa représentation demande un point d’application, une direction, un sens et une longueur à l’échelle.

L’enveloppe de 144 kg et les éléments internes de 120 kg forment une masse totale de 264 kg. Le poids vaut

$$
\begin{aligned}
P &= (m_{\text{enveloppe}}+m_{\text{interne}})g \\
&= (144+120)\times9{,}81 \\
&= 2\,589{,}84\ \mathrm{N} \\
&\approx \boxed{2\,590\ \mathrm{N}}
\end{aligned}
$$

À l’échelle $s$ de 500 N par centimètre, la longueur de la flèche vaut

$$
\begin{aligned}
L_P &= \frac{P}{s} \\
&= \frac{2\,589{,}84}{500}\ \mathrm{cm} \\
&\approx 5{,}18\ \mathrm{cm}
\end{aligned}
$$

Sur le DR3, tracer **depuis $G_1$ une flèche verticale vers le bas de 5,2 cm**, notée $\vec P$.

> [!PIEGE]
> Le dessin porte deux échelles indépendantes. Celle de 1/20 sert à représenter les longueurs de la borne. Celle de 500 N par centimètre sert à représenter le poids.

### Q5.4

> [!INDICATION]
> Chercher la distance perpendiculaire entre la droite d’action du poids et le point A.

#### Solution

Les coordonnées sont données en millimètres réels. Le point $A$ se trouve plus à droite que $G_1$, d’où l’ordre de la soustraction.

Le poids est vertical. Son bras de levier par rapport à $A$ est la distance horizontale entre la verticale de $G_1$ et celle de $A$.

$$
\begin{aligned}
d &= x_A-x_G \\
&= 2\,500-1\,830 \\
&= \boxed{670\ \mathrm{mm}}
\end{aligned}
$$

Sur le DR3, tracer une **cote horizontale de 670 mm** entre ces deux verticales, à la hauteur de $G_1$. Elle mesure 33,5 mm sur un dessin au 1/20.

> [!PIEGE]
> Le segment oblique reliant $A$ à $G_1$ n’est pas le bras de levier. Déplacer le point d’application le long de la verticale de $G_1$ ne change pas le moment du poids en $A$.

### Q5.5

> [!INDICATION]
> Se demander si une réaction verticale appliquée en A suffit à annuler le moment du poids.

#### Solution

Une force appliquée en $A$ a un bras de levier nul par rapport à $A$. Même si elle équilibre le poids en intensité et en direction, il reste à empêcher la rotation.

Le poids décalé par rapport à $A$ produit un moment d’intensité

$$
\begin{aligned}
|\mathcal M_A(\vec P)| &= P\,d \\
&= 2\,589{,}84\times0{,}670\ \mathrm{N\,m} \\
&\approx 1{,}74\ \mathrm{kN\,m}
\end{aligned}
$$

Le sol doit exercer une réaction verticale ascendante et un couple de sens opposé à ce moment. **Un encastrement du pied dans une fondation** peut transmettre ces deux actions. La forme de la borne seule ne garantit donc pas son équilibre.

> [!METHODE]
> Dans le modèle plan, le poids situé à gauche du pied tend à faire tourner la borne dans le sens antihoraire. Le couple de réaction est horaire. Une liaison pivot idéale en $A$ laisserait cette rotation libre.

## Partie 6 de la correction 2022 — Réseau informatique du Trambus

Le DT7 représente les équipements à bord et les liaisons avec l’extérieur. On étudie la capacité d’adressage IPv4 du réseau à bord d’un seul véhicule.

### Q6.1

> [!INDICATION]
> Délimiter le véhicule sur le DT7. Ne compter que les équipements portant une adresse sur le réseau embarqué.

#### Solution

Le modem assure la liaison avec l’extérieur tout en possédant une adresse locale. Il compte donc parmi les équipements qui occupent une adresse à bord.

Le DT7 identifie **quatre équipements embarqués**.

| Équipement | Adresse IPv4 |
|---|---|
| Modem Wi-Fi | `192.168.16.1` |
| Ordinateur de bord | `192.168.16.2` |
| Badgeuse | `192.168.16.9` |
| Afficheur | `192.168.16.10` |

Les antennes relais et le poste de supervision sont extérieurs au bus.

### Q6.2

> [!INDICATION]
> Lire le préfixe qui suit chaque adresse. Regrouper les bits du masque par octets.

#### Solution

**Rappel de cours.** Une adresse IPv4 comporte 32 bits. Dans le masque, les bits du préfixe sont à 1 et les autres à 0. Un octet de huit bits à 1 représente 255 en décimal.

Le préfixe `/24` réserve les trois premiers octets au réseau. Le masque vaut **`255.255.255.0`**. En mettant à zéro le dernier octet d’une des adresses, on obtient l’adresse de réseau **`192.168.16.0`**.

> [!METHODE]
> Pour retrouver le réseau à partir d’un poste, appliquer le ET logique bit à bit de son adresse et du masque. Ici, les trois premiers octets restent inchangés et le dernier devient nul.

### Q6.3

> [!INDICATION]
> Distinguer les adresses réservées par le protocole et celles déjà occupées à bord.

#### Solution

Chaque bit peut prendre deux valeurs. Avec $b$ bits disponibles pour les hôtes, il existe $2^b$ combinaisons. Sur ce sous-réseau, les adresses des hôtes vont de `.1` à `.254`.

Les huit bits du dernier octet offrent 256 combinaisons. L’adresse du réseau `192.168.16.0` et celle de diffusion `192.168.16.255` sont réservées. Il reste 254 adresses attribuables, dont quatre sont occupées.

$$
\begin{aligned}
N_{\text{libres}} &= 2^8-2-N_{\text{occupées}} \\
&= 256-2-4 \\
&= \boxed{250\ \text{adresses}}
\end{aligned}
$$

> [!PIEGE]
> Les adresses ne sont pas attribuées dans un ordre nécessairement continu. Le fait que l’afficheur porte le numéro 10 ne signifie pas que les dix premières adresses sont prises.

### Q6.4

> [!INDICATION]
> Traduire le nombre d’utilisateurs en nombre d’adresses simultanément nécessaires.

#### Solution

Les quatre équipements fixes ont déjà été décomptés à la question précédente.

Les 155 utilisateurs ont besoin de 155 adresses s’ils connectent chacun un appareil. Le réseau en offre 250.

$$
\begin{aligned}
N_{\text{restantes}} &= N_{\text{libres}}-N_{\text{utilisateurs}} \\
&= 250-155 \\
&= 95
\end{aligned}
$$

**Tous les utilisateurs peuvent recevoir une adresse IP** et 95 adresses restent disponibles.

La capacité d’adressage suffit dans ce scénario. La qualité de connexion dépend aussi du débit partagé et de la capacité du point d’accès, absents du calcul.

## Partie 7 — Le Trambus s’inscrit-il dans une démarche de développement durable ?

La synthèse relie les besoins de déplacement aux résultats du bilan carbone, du coût par voyage et de l’étude d’autonomie.

### Q7.1

> [!INDICATION]
> Appuyer chaque avantage sur un résultat de l’étude. Expliquer séparément ce qu’apporte le choix du moteur et ce qu’apporte celui de la recharge.

#### Solution

Pour construire la réponse, associer le volet social aux usagers, le volet environnemental au territoire et le volet économique à la collectivité. Le rôle du biberonnage se justifie par la contrainte physique du toit.

**Le Trambus répond aux trois dimensions du développement durable.** Les parcs relais et les deux lignes offrent une alternative à la voiture dans les zones encombrées. La motorisation électrique réduit le bruit et supprime les émissions de CO₂ à l’échappement. Sur douze ans, chaque véhicule évite environ 1 139 t de CO₂e par rapport au diesel. À la fréquentation prévue, le coût pour la collectivité est inférieur d’environ 0,50 € par voyage à celui du tramway.

**Le biberonnage permet d’assurer huit allers-retours avec trois batteries embarquées** au lieu des quinze qu’exigerait une journée sans recharge. Il limite le nombre de batteries à fabriquer et la masse à déplacer, ce qui réduit les besoins de traction. Le service suppose que les bornes soient disponibles aux deux terminus.

> [!METHODE]
> Garder les deux comparaisons distinctes. Le gain de carbone a pour référence le bus diesel. Le gain de coût par voyage a pour référence le tramway.

## Enseignement spécifique — Architecture et construction

Au terminus de Garròs, la mise à niveau du parc relais crée un dénivelé par rapport à la route. Il faut retenir les terres, comparer deux solutions de mur, puis étudier l’éclairage des places et des cheminements.

## Partie A — La solution constructive du mur de soutènement impacte-t-elle la durée de réalisation ?

Le DRS1 sert à dénombrer les éléments, le DTS4 à calculer les durées et le DRS2 à situer les travaux dans le calendrier. Les deux solutions doivent couvrir la même longueur et la même hauteur.

### QA.1

> [!INDICATION]
> Passer de la longueur du plan à la longueur réelle en conservant d’abord la même unité.

> [!INDICATION]
> Pour chaque solution, déterminer le nombre d’éléments par rang puis le nombre de rangs. Vérifier la hauteur du bloc sur le DTS3.

#### Solution

**Rappel de cours.** Une échelle de réduction exprime un rapport entre deux longueurs dans la même unité. Un centimètre sur le plan de 2023 représente 1 200 cm sur le terrain.

À l’échelle $1/k$, la longueur réelle $L$ en mètres se déduit de la longueur $\ell$ en centimètres. Sur le plan de 2023, on obtient

$$
\begin{aligned}
L &= \frac{k\ell}{100} \\
&= \frac{1\,200\times2{,}5}{100} \\
&= \boxed{30\ \mathrm{m}}
\end{aligned}
$$

Sur le DRS1 de 2023, on inscrit **2,5 cm au 1/1 200, soit 30 m**. Le plan du DRS1 corrigé donne **3 cm au 1/1 000**, soit la même longueur réelle. La hauteur est de 4 m.

**Solution 1.** Un élément de 2,48 m de long couvre toute la hauteur.

$$
\begin{aligned}
n_1 &= \frac{L}{L_1} \\
&= \frac{30}{2{,}48} \\
&\approx 12{,}1
\end{aligned}
$$

Douze éléments couvrent 29,76 m. Pour atteindre 30 m sans compter de joints, prévoir **13 éléments**, avec une adaptation en extrémité. Le DRS1 corrigé admet aussi 12 éléments pour la longueur approchée.

**Solution 2.** Le DTS3 donne des blocs de 1,20 m de long et 0,80 m de haut. Il faut 25 blocs par rang et 5 rangs.

$$
\begin{aligned}
n_2 &= \frac{L}{L_2}\times\frac{H}{h_2} \\
&= \frac{30}{1{,}20}\times\frac{4}{0{,}80} \\
&= \boxed{125\ \text{blocs}}
\end{aligned}
$$

> [!PIEGE]
> La case « 80 mm » du DRS1 vierge est incompatible avec les 80 cm cotés sur le bloc. Les 800 mm du DRS1 rempli concordent avec le DTS3 et les 125 blocs annoncés en QA.3. Pour les panneaux, un arrondi à douze laisse un écart de 24 cm à traiter.

### QA.2

> [!INDICATION]
> Convertir les trois dimensions en mètres. Conserver le volume calculé avant d’arrondir.

> [!INDICATION]
> Comparer la masse d’un chargement entier à la charge utile du camion.

#### Solution

La masse volumique indique la masse d’un mètre cube. La multiplier par un volume en mètres cubes donne une masse en kilogrammes. Le volume de 0,77 m³ de la fiche technique est arrondi.

Le bloc est assimilé à un pavé de dimensions 1,20 m, 0,80 m et 0,80 m. Son volume et sa masse valent

$$
\begin{aligned}
V_b &= L_b\,l_b\,h_b \\
&= 1{,}20\times0{,}80\times0{,}80 \\
&= 0{,}768\ \mathrm{m^3}
\end{aligned}
$$

$$
\begin{aligned}
m_b &= \rho_{\text{béton}} V_b \\
&= 2\,700\times0{,}768 \\
&= \boxed{2\,073{,}6\ \mathrm{kg}}
\end{aligned}
$$

Pour 25 t de charge utile, le quotient de la charge par la masse d’un bloc vaut

$$
\begin{aligned}
q &= \frac{M_{\text{utile}}}{m_b} \\
&= \frac{25\,000}{2\,073{,}6} \\
&\approx 12{,}06
\end{aligned}
$$

On peut transporter **12 blocs par camion**.

> [!METHODE]
> Un chargement de douze blocs pèse 24 883,2 kg. Un treizième porterait ce total à 26 956,8 kg, au-delà de la charge utile. Le nombre d’unités transportables s’arrondit donc vers le bas.

### QA.3

> [!INDICATION]
> Répartir les blocs par chargements complets et déterminer combien de blocs restent après ces chargements.

#### Solution

La notation $\lceil x\rceil$ désigne le plus petit entier supérieur ou égal à $x$. Elle s’applique ici parce que tous les blocs doivent être livrés.

À raison de 12 blocs par chargement, le nombre minimal de rotations est

$$
\begin{aligned}
N_{\text{rotations}} &= \left\lceil\frac{n_2}{n_{\text{par camion}}}\right\rceil \\
&= \left\lceil\frac{125}{12}\right\rceil \\
&= \boxed{11}
\end{aligned}
$$

Dix chargements livrent 120 blocs et le onzième apporte les cinq derniers. Il faut **11 rotations**, ou 11 camions si chacun ne fait qu’un voyage.

> [!PIEGE]
> L’arrondi de QA.2 limitait la masse d’un chargement. Celui de QA.3 doit garantir la livraison du dernier bloc. La contrainte physique décide du sens de l’arrondi.

### QA.4

> [!INDICATION]
> Associer à chaque tâche la bonne unité de rendement du DTS4.

> [!INDICATION]
> Décaler le début de la pose d’un jour par rapport au début du fond de forme. Sauter les colonnes grisées.

#### Solution

Dans les lignes du DRS2 à compléter, chaque case non grisée correspond à une journée de travail disponible. Deux tâches peuvent être planifiées le même jour lorsque les équipes travaillent sur des portions différentes. L’installation et le terrassement sont communs aux deux solutions.

Pour la solution 2, la durée est le quotient de la quantité à réaliser par la production journalière. Le fond de forme avance à 15 m par jour et la pose à 21 blocs par jour.

$$
\begin{aligned}
t_{\text{fond}} &= \frac{L}{r_{\text{fond}}} \\
&= \frac{30}{15}\ \text{jours} \\
&= \boxed{2\ \text{jours}}
\end{aligned}
$$

$$
\begin{aligned}
t_{\text{pose}} &= \frac{n_2}{r_{\text{pose}}} \\
&= \frac{125}{21}\ \text{jours} \\
&\approx \boxed{6\ \text{jours}}
\end{aligned}
$$

Le fond de forme commence à J11 et la pose à J12. Le DTS4 prévoit ensuite six jours pour le drain, les remblais et le compactage, puis deux jours pour le repliement. Après les deux tâches communes déjà placées, les cases du DRS2 à remplir sont les suivantes.

| Tâche de la solution 2 | Jours travaillés | Durée |
|---|---|---:|
| Fond de forme en sable | J11 et J12 | 2 jours |
| Pose des blocs | J12 puis J15 à J19 | 6 jours |
| Drain, remblais et compactage | J22 à J26 puis J29 | 6 jours |
| Repliement du chantier | J30 et J31 | 2 jours |

Le repliement de la solution 1 s’achève à J30. **Le mur en panneaux préfabriqués est plus rapide d’un jour** sur le planning fourni. Ce planning prévoit quatre jours de pose à trois panneaux par jour, soit douze panneaux.

> [!METHODE]
> Vérifier le nombre de cases actives de chaque ligne, puis la date de fin. Les jours J13 et J14 interrompent la pose, J20 et J21 précèdent le drainage, J27 et J28 interrompent les remblais. Attendre la fin du fond de forme pour commencer la pose ajouterait à tort un jour.

Si l’adaptation en bout de mur exige la pose d’un treizième panneau, il faut vérifier si l’équipe peut la réaliser dans les quatre jours prévus. Une journée supplémentaire de pose pourrait annuler l’avantage de la solution 1.

## Partie B — La solution par blocs est-elle plus compétitive économiquement ?

Le métré de la longrine fournit les quantités de béton, puis le déboursé sec de la solution 1. On peut alors comparer les coûts directs des deux murs et passer au prix de vente hors taxes de la solution 2.

### QB.1

> [!INDICATION]
> Sur le schéma du prix de vente, distinguer les postes chiffrés à partir de quantités et ceux calculés en pourcentage.

#### Solution

**Rappel de cours.** Le déboursé sec regroupe les dépenses directement imputables à l’ouvrage. Les frais de chantier donnent ensuite le budget de chantier, puis les frais généraux conduisent au prix de revient. La dernière majoration couvre les bénéfices et aléas.

**Les coûts directs varient avec la technique** retenue. Le déboursé sec comprend les fournitures, les matériaux, la location des engins de levage et la main-d’œuvre de pose ou de préparation du béton.

Le DTS6 applique à chaque déboursé les **mêmes taux** de 10 % pour les frais de chantier, 15 % pour les frais généraux et 2 % pour les bénéfices et aléas. Les montants en euros dépendent du déboursé de chaque solution.

> [!METHODE]
> Pour comparer les solutions, se placer au même stade du calcul. Les taux étant identiques et positifs, la solution qui a le déboursé le plus faible a aussi le prix de vente le plus faible.

### QB.2

> [!INDICATION]
> Calculer le volume de la longrine seule à partir de sa section et de sa longueur.

> [!INDICATION]
> Pour chaque constituant, ramener le dosage à 1 m³ de béton puis multiplier par le volume obtenu. Utiliser le rapport eau/ciment en masse.

#### Solution

La coupe distingue la longrine coulée sur place de la semelle du panneau. Les cotes de 132 mm et 600 mm concernent le béton à préparer. Il faut les convertir en mètres pour utiliser les dosages du DRS3.

La longrine a une hauteur de 0,132 m, une largeur de 0,60 m et une longueur de 30 m. Son volume géométrique vaut

$$
\begin{aligned}
V &= h\,l\,L \\
&= 0{,}132\times0{,}60\times30 \\
&= \boxed{2{,}376\ \mathrm{m^3}}
\end{aligned}
$$

Pour les granulats, la masse par mètre cube de béton est le produit du volume dosé en litres par la masse volumique en kg/L. La masse d’eau vaut la moitié de celle du ciment, avec environ 1 kg par litre d’eau.

| Constituant du DRS3 | Calcul pour 1 m³ | Quantité pour 1 m³ | Quantité pour la longrine |
|---|---|---:|---:|
| Ciment CEM I 42,5 | Dosage donné | 350 kg | **832 kg** |
| Sable 0/5 | $460\times1{,}65$ | 759 kg | **1 803 kg** |
| Gravillons 5/25 | $680\times1{,}6$ | 1 088 kg | **2 585 kg** |
| Eau | $350\times0{,}5$ | 175 L | **416 L** |

Les valeurs de la dernière colonne sont les quantités unitaires multipliées par 2,376 et arrondies à l’unité.

Pour contrôler une ligne du tableau, la masse de sable s’obtient en deux étapes.

$$
\begin{aligned}
q_{\text{sable}} &= 460\times1{,}65\ \mathrm{kg/m^3} \\
&= 759\ \mathrm{kg/m^3}
\end{aligned}
$$

$$
\begin{aligned}
m_{\text{sable}} &= q_{\text{sable}}V \\
&= 759\times2{,}376\ \mathrm{kg} \\
&= 1\,803{,}384\ \mathrm{kg}
\end{aligned}
$$

> [!PIEGE]
> Le DRS3 demande la composition de la longrine géométrique. Le supplément de 3 % pour pertes intervient dans le chiffrage du DRS4. Garder le volume à trois décimales jusqu’à ce calcul.

### QB.3

> [!INDICATION]
> Repérer ce qui est facturé au mètre carré, au mètre cube et à l’heure.

> [!INDICATION]
> Le rendement du préparateur est un temps par unité de volume. L’appliquer au volume avec pertes avant de chiffrer sa main-d’œuvre.

#### Solution

Les panneaux sont vendus au mètre carré de mur fini. Le devis est donc établi pour la surface demandée, même si le nombre d’éléments nécessite un ajustement en bout de mur. Les pertes s’appliquent à la quantité de béton à approvisionner.

La surface des panneaux et le volume de béton à préparer, pertes comprises, sont

$$
\begin{aligned}
S &= L H \\
&= 30\times4 \\
&= 120\ \mathrm{m^2}
\end{aligned}
$$

$$
\begin{aligned}
V_{\text{réel}} &= V(1+p) \\
&= 2{,}376\times1{,}03 \\
&= 2{,}44728\ \mathrm{m^3}
\end{aligned}
$$

À raison de 1,3 h par mètre cube, le temps de préparation vaut

$$
\begin{aligned}
t_{\text{préparation}} &= r\,V_{\text{réel}} \\
&= 1{,}3\times2{,}44728 \\
&= 3{,}181464\ \mathrm{h}
\end{aligned}
$$

Chaque coût est le produit de la quantité facturée par le prix unitaire. Le tableau reprend les heures de levage et de manœuvres déjà chiffrées sur le DRS4.

| Poste de la solution 1 | Quantité du DRS4 | Calcul du coût en euros | Coût à l’euro près |
|---|---:|---:|---:|
| Panneaux préfabriqués | 120 m² | $120\times400$ | 48 000 € |
| Béton de longrine | 2,44728 m³ | $2{,}44728\times90$ | 220 € |
| Location du matériel de levage | 32 h | $32\times300$ | 9 600 € |
| Manœuvres | 32 h | $32\times22$ | 704 € |
| Préparateur béton | 2,44728 m³ | $2{,}44728\times1{,}3\times25$ | 80 € |
| **Déboursé sec** | | **Somme des cinq postes** | **58 604 €** |

Le béton coûte 220,2552 € et sa préparation 79,5366 € avant arrondi. En additionnant les cinq lignes sans arrondi intermédiaire, on trouve 58 603,7918 €, soit 58 603,79 € au centime et 58 604 € à l’euro.

> [!PIEGE]
> La mention « manœuvres (2) » décrit l’équipe. La ligne est déjà renseignée à 704 € sur le DRS4. La multiplier encore par deux modifierait une donnée du devis.

### QB.4

> [!INDICATION]
> Comparer d’abord les totaux de même nature, puis les lignes de matériaux, de levage et de main-d’œuvre. Vérifier le produit du nombre de blocs par leur prix.

#### Solution

La comparaison doit porter sur le même ouvrage de 30 m sur 4 m. Regrouper la préparation du béton avec les manœuvres permet de comparer toute la main-d’œuvre d’une solution à celle de l’autre.

On compare le déboursé calculé en QB.3 pour les panneaux au déboursé donné par le DTS5 pour les blocs.

| Poste | Solution 1, panneaux | Solution 2, blocs |
|---|---:|---:|
| Éléments du mur | 48 000 € | 12 500 € |
| Béton de longrine | 220 € | — |
| Levage | 9 600 € | 1 280 € |
| Main-d’œuvre, préparation comprise | 784 € | 1 408 € |
| **Déboursé sec** | **58 604 €** | **15 188 €** |

L’économie sur ces montants est de **43 416 €**. Elle provient surtout des éléments du mur et des 32 h de levage facturées 40 €/h pour les blocs contre 300 €/h pour les panneaux. Le surcoût de main-d’œuvre des blocs reste limité à 624 €.

Le prix unitaire affiché par le DTS5 conduit toutefois à un autre total.

$$
\begin{aligned}
C_{\text{blocs}} &= n_2 p_{\text{bloc}} \\
&= 125\times150\ \text{euros} \\
&= 18\,750\ \text{euros}
\end{aligned}
$$

$$
\begin{aligned}
D_{2,\text{recalculé}} &= C_{\text{blocs}}+C_{\text{levage}}+C_{\text{main-d’œuvre}} \\
&= 18\,750+1\,280+1\,408 \\
&= 21\,438\ \text{euros}
\end{aligned}
$$

Même avec ce déboursé, l’économie est de **37 166 €**. **Je retiens la solution 2 par blocs** si le chantier peut durer un jour de plus.

> [!METHODE]
> Un contrôle inverse aide à localiser l’incohérence. Pour obtenir 12 500 € avec 125 blocs, il faudrait un coût unitaire de 100 €. Le document indique 150 €. Calculer le coût dans les deux cas permet de vérifier si le choix économique dépend de cette donnée.

### QB.5

> [!INDICATION]
> Identifier dans le DTS6 la base de calcul de chacune des trois majorations.

> [!INDICATION]
> Factoriser le déboursé commun aux quatre termes du prix de vente.

#### Solution

Le DTS5 donne un total exploitable directement pour cette question. On commence par ce montant pour isoler le calcul des frais de l’erreur de la ligne « blocs ».

Les trois majorations sont toutes calculées sur le déboursé sec $D$. Le prix de vente hors taxes est donc

$$
\begin{aligned}
PV_{\mathrm{HT}} &= D+0{,}10D+0{,}15D+0{,}02D \\
&= 1{,}27D
\end{aligned}
$$

**Avec le total donné par le DTS5**, le prix demandé vaut

$$
\begin{aligned}
PV_{\mathrm{HT}} &= 1{,}27\times15\,188 \\
&= \boxed{19\,288{,}76\ \text{euros HT}}
\end{aligned}
$$

**Si le prix unitaire de 150 € par bloc est maintenu**, le déboursé recalculé en QB.4 donne

$$
\begin{aligned}
PV_{\mathrm{HT}}' &= 1{,}27\times21\,438 \\
&= \boxed{27\,226{,}26\ \text{euros HT}}
\end{aligned}
$$

Pour le déboursé imprimé, le détail est le suivant.

| Élément du prix | Montant |
|---|---:|
| Déboursé | 15 188,00 € |
| Frais de chantier | 1 518,80 € |
| Frais généraux | 2 278,20 € |
| Bénéfices et aléas | 303,76 € |
| **Prix de vente HT** | **19 288,76 €** |

> [!PIEGE]
> Chaque taux s’applique au montant de départ. Multiplier deux postes de frais entre eux donnerait des euros au carré. Appliquer les taux successivement à des sous-totaux reviendrait à majorer aussi les frais précédents.

## Partie C — En quoi le développement durable impacte-t-il l’éclairage d’un parking ?

L’objectif est d’éclairer les places et les cheminements en limitant les pertes de lumière. Les documents distinguent la direction du faisceau, le niveau moyen reçu par le sol et la disposition des mâts.

### QC.1

> [!INDICATION]
> Comparer la direction des flèches et l’ouverture des faisceaux sur le DTS7 en pensant à la surface à éclairer.

#### Solution

**Rappel de cours.** La classe photométrique décrit la répartition angulaire de la lumière. Un luminaire peut produire beaucoup de lumière et en envoyer une faible part là où elle est utile.

Je choisis **un éclairage direct extensif, dans les classes F à J**. Il dirige le flux vers le sol avec une grande ouverture. Il éclaire ainsi une zone étendue sans envoyer directement de lumière vers le ciel. Les classes A à E dirigent aussi la lumière vers le bas, avec un faisceau plus concentré.

Le choix est lié à l’usage du parking. Les personnes doivent rester visibles entre les places et dans les allées. Une tache très lumineuse au seul pied du mât répondrait mal à ce besoin.

### QC.2

> [!INDICATION]
> Dans la rubrique urbaine du DTS8, repérer la ligne consacrée au stationnement et lire la colonne de l’éclairement moyen.

#### Solution

La situation décrite est celle des déplacements à pied entre véhicules garés. Le tableau comporte aussi des lignes consacrées aux carrefours et aux aires de service routières.

Pour une **aire de stationnement** à priorité piétonne, le DTS8 donne les valeurs d’éclairement moyen suivantes.

| Niveau d’exigence | Éclairement moyen requis |
|---|---:|
| Faible | **7,5 lx** |
| Fort | **15 lx** |

> [!PIEGE]
> La dernière colonne indique les minimums ponctuels de 1,5 lx et 3 lx. L’éclairement moyen porte sur une surface. Un même parking peut satisfaire le critère moyen et conserver des zones trop sombres.

### QC.3

> [!INDICATION]
> Faire une coupe verticale du cône par son axe. Le triangle rectangle obtenu en le partageant en deux a pour côtés la hauteur du mât et le rayon au sol.

> [!INDICATION]
> Garder la valeur exacte du rayon pour le calcul de surface. Rapporter le flux du luminaire à cette surface.

#### Solution

**Rappel de cours.** Le flux lumineux $\Phi$ se mesure en lumens. Un lux correspond à un lumen reçu par mètre carré. La puissance électrique de 45 W ne peut donc pas remplacer le flux dans le calcul.

Dans le triangle formé par le sommet du mât, son pied et le bord du disque, le rayon est le côté opposé à l’angle au sommet. La hauteur est le côté adjacent. La tangente de l’angle est leur quotient.

Le demi-angle au sommet vaut 60°. Avec un mât de hauteur $h$ et un angle total $\theta$, le rayon de la zone éclairée est

$$
\begin{aligned}
R &= h\tan\left(\frac{\theta}{2}\right) \\
&= 4\tan(60^\circ)\ \mathrm{m} \\
&= 4\sqrt{3}\ \mathrm{m} \\
&\approx \boxed{6{,}93\ \mathrm{m}}
\end{aligned}
$$

La surface du disque au sol vaut

$$
\begin{aligned}
S &= \pi R^2 \\
&= 48\pi\ \mathrm{m^2} \\
&\approx \boxed{150{,}8\ \mathrm{m^2}}
\end{aligned}
$$

Si le disque reçoit les 5 100 lm du luminaire, l’éclairement moyen est

$$
\begin{aligned}
E_{\text{moy}} &= \frac{\Phi}{S} \\
&= \frac{5\,100}{48\pi}\ \mathrm{lx} \\
&\approx \boxed{33{,}8\ \mathrm{lx}}
\end{aligned}
$$

Cette moyenne dépasse 15 lx et 7,5 lx. **Les deux exigences de moyenne sont satisfaites sur le disque dans ce modèle.**

> [!METHODE]
> Conserver le rayon non arrondi pour l’éclairement. Passer ensuite aux 7 m imposés pour le dessin. Le modèle assimile la zone à un disque, alors que la fiche décrit une distribution asymétrique. La moyenne calculée ne garantit pas l’éclairement de chaque point du parking.

### QC.4

> [!INDICATION]
> Repérer les bandes séparant les rangées de places ainsi que le cheminement vers le terminus en bas du DRS5.

> [!INDICATION]
> Convertir le rayon imposé à l’échelle du plan, puis contrôler les bords des rangées et le passage vers le terminus.

#### Solution

Sur le DRS5 de 2023 au 1/500, les 7 m de rayon imposés pour le tracé deviennent

$$
\begin{aligned}
R_{\text{plan}} &= \frac{R_{\text{réel en cm}}}{500} \\
&= \frac{700}{500}\ \mathrm{cm} \\
&= \boxed{1{,}4\ \mathrm{cm}}
\end{aligned}
$$

**Implantation sur le DRS5 de 2023.** Prendre comme origine l’angle inférieur droit du parking, à l’intersection du bord droit et de la limite du bas. Tracer à partir de ce point un quadrillage de mailles carrées de 1,9 cm, parallèles aux bords de la feuille, vers le haut et la gauche. Dans chaque maille qui empiète sur une place, une allée ou le cheminement vers le terminus, placer une croix au centre et tracer un cercle de 1,4 cm de rayon autour de cette croix. Les voies extérieures et les espaces verts peuvent rester hors du quadrillage utile.

La distance du centre au coin d’une maille vaut $0{,}95\sqrt 2\ \mathrm{cm}$, soit environ 1,34 cm. Le disque de rayon 1,4 cm couvre donc toute la maille. Si un mât doit être décalé vers une bordure, vérifier sur le tracé que les places et les cheminements restent couverts. Cette vérification porte sur la couverture géométrique dans le modèle de l’exercice. L’éclairement ponctuel dépend aussi de la répartition réelle du flux.

**Repère pour le DRS5 de la correction 2022.** Sur sa vue d’ensemble, le rayon représente les sept dixièmes de l’intervalle entre 0 et 10 m sur l’échelle graphique. La proposition de 2022 comporte **10 lampadaires**. Le schéma ci-dessous restitue leur disposition sans échelle. Sur le plan de 2023, les axes des îlots sont espacés d’environ 3,4 cm, davantage que les 2,8 cm du diamètre d’une zone de diffusion. Des croix sur ces seuls axes laissent des intervalles non couverts.

```text
Haut du plan                           Voie du Trambus

              X        X               Îlot court

        X        X        X            Premier îlot long

        X        X        X            Second îlot long

                 X             X       Accès au terminus

Bas du plan
```

Dans la proposition de 2022, les deux premières croix sont sur la bande centrale de l’îlot court et les deux séries de trois sur les bandes des îlots longs. En bas, une croix est près des dernières places horizontales et l’autre, à droite, vers le passage d’accès au terminus.

> [!PIEGE]
> Un diamètre de 14 m correspond à 2,8 cm sur le dessin. Deux mâts espacés de ce diamètre donnent des disques simplement tangents. Lors du report sur le plan de 2023, contrôler en particulier les bords des allées et le cheminement vers le terminus.

### QC.5

> [!INDICATION]
> Relier un besoin de visibilité à un choix de technologie, puis à un choix d’implantation.

#### Solution

La visibilité dépend de l’emplacement des points lumineux autant que de leur flux total. L’éclairage doit rester utile lorsqu’un conducteur recule et qu’un piéton longe une rangée de véhicules.

**L’éclairage permet aux conducteurs et aux piétons de se voir**, notamment en sortie de place, dans les allées et sur le chemin du terminus. Il facilite les manœuvres et le repérage des obstacles.

Les luminaires à LED de 45 W dirigent le flux utile vers le sol. Un espacement adapté limite les zones d’ombre, l’éblouissement et les recouvrements excessifs. On cherche ainsi à **satisfaire les exigences d’éclairement en limitant la consommation et la lumière perdue**.

Pour les dix luminaires de la proposition de 2022, la puissance électrique installée est

$$
\begin{aligned}
P_{\text{totale}} &= n P_{\text{unitaire}} \\
&= 10\times45\ \mathrm{W} \\
&= 450\ \mathrm{W}
\end{aligned}
$$

Une heure de fonctionnement à pleine puissance demande donc 0,45 kWh. La durée d’allumage serait nécessaire pour estimer la consommation annuelle.

## Bilan

**Relier un calcul à la décision qu’il permet de prendre.** Le bus peut assurer son service parce que la réserve minimale reste positive. Les blocs restent moins coûteux dans les deux lectures du devis mais ajoutent un jour au chantier. Le calcul de 33,8 lx justifie le niveau moyen prévu sous un luminaire. L’implantation doit encore être examinée à l’échelle de l’ensemble du parking.

| Réflexe à retenir | Application dans l’étude |
|---|---|
| Choisir la bonne référence | Population hors saison, kilométrage commun aux deux bus, même fréquentation pour les deux courbes. |
| Conserver les valeurs exactes jusqu’au résultat | Addition de seize trajets et des recharges, volume de béton avant pertes, aire du disque lumineux. |
| Adapter l’arrondi à la contrainte | Capacité de chargement arrondie vers le bas, nombre de voyages arrondi vers le haut. |
| Contrôler ce que mesure chaque échelle | Longueur réelle et force sur le DR3, longueur du mur sur le DTS2, rayon du faisceau sur le DRS5. |
| Vérifier un tableau par une opération inverse | Retrouver un prix unitaire à partir du total et de la quantité avant de calculer les majorations. |

Pour s’entraîner, refaire le bilan à la dernière arrivée sans consulter la solution, puis expliquer pourquoi un écart de prix sur une ligne peut changer le devis sans changer le choix du mur.

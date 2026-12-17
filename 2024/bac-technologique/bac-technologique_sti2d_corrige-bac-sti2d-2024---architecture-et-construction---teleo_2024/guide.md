# Bac technologique STI2D — Corrigé — Bac STI2D 2024 - Architecture et Construction - Téléo 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9887ca8873a844b9c84f18cd613fe5b0b15b2f92#diff-4c6834a217c6b0650fb66e7a78d382ac376de5fff96b8394611353d10cab661d) |

## Présentation du sujet

Téléo relie l’université Paul Sabatier (UPS) à l’Oncopole (ONC) sur 3 km, avec un arrêt au CHU de Rangueil. Quel temps de trajet peut-on proposer aux voyageurs tout en réduisant la consommation électrique ? C’est l’un des arbitrages à justifier dans cette épreuve.

L’épreuve de **4 heures** comprend **43 questions** réparties en deux parties indépendantes, à traiter sur des copies distinctes. La calculatrice est autorisée en mode examen ou, pour un modèle de type collège, sans mémoire. Les documents réponses, même vierges, sont à rendre.

| Temps indicatif | Travail à mener | Documents à compléter |
|---|---|---|
| Partie commune, 2 h 30, 12 points | Comparer les trajets, étudier la motorisation, contrôler l’accès au quai et la qualité des images, programmer la ventilation | DR1 à DR6 |
| Architecture et Construction, 1 h 30, 8 points | Vérifier l’éclairage de la vigie, les échanges thermiques et le comportement d’une traverse de toiture | DRS1 et DRS2 |

La difficulté tient surtout aux changements d’unités et aux données qui varient d’une question à l’autre. Pour les 2 h 30 de la partie commune, on peut réserver 20 min à la mobilité, 45 min à l’énergie, 20 min à l’accessibilité, 25 min à la vidéoprotection, 30 min à la ventilation et 10 min à la relecture. Pour la seconde copie, prévoir 20 min pour l’éclairage, 25 min pour la thermique, 40 min pour la structure et 5 min pour vérifier les reports.

Les lectures de DT2, DT6, DT10 et DTS7 sont rapides. En cas de blocage sur une puissance ou une charge, les valeurs déjà inscrites sur DR3 et DRS2 permettent de poursuivre. Pour chaque question, chercher d’abord avec le document indiqué, puis ouvrir les indications une à une.

## Partie 1 — Le téléphérique de Toulouse Téléo est-il une solution de mobilité urbaine durable et environnementale ?

On confronte les caractéristiques de la ligne à deux attentes des voyageurs et de la collectivité, le temps gagné et les émissions évitées.

**Rappel de cours.** Une part modale mesure la proportion des déplacements réalisés avec un mode de transport. La différence de deux parts exprimées en pourcentage se lit en points de pourcentage. Pour comparer des émissions, il faut préciser à quelle distance et à combien de voyageurs elles se rapportent.

### Q1.1

> [!INDICATION]
> Sur DT2, repérer en 2019 le secteur le plus étendu. Relire ensuite les deux diagrammes dans l’ordre chronologique.

#### Solution

En 2019, **la voiture reste majoritaire** en France métropolitaine avec 63 % des déplacements. D’après DT2, sa part passe de 65 % en 2008 à 63 % en 2019, soit **une baisse de 2 points**. Celle des transports en commun passe de 8 % à 9 %, soit **une hausse de 1 point**.

> [!PIEGE]
> La hausse de 8 % à 9 % représente un point de part modale. Rapportée aux 8 % initiaux, la hausse relative serait de 12,5 %. Les diagrammes ne donnent pas le nombre total de voyages.

### Q1.2

> [!INDICATION]
> Rechercher le bloc « Permettre un débit » de DT1. Distinguer la capacité prévue au départ et son évolution possible.

> [!INDICATION]
> Dans DT3, vérifier successivement la capacité, la vitesse et la longueur. Un seul critère incompatible suffit à écarter une colonne.

#### Solution

L’exigence 11 de DT1 prévoit **1 500 voyageurs par heure et par sens**, avec passage possible à **2 000** par ajout de cabines. La vitesse maximale doit atteindre **7,5 m·s⁻¹** sur les **3 km** entre UPS et l’Oncopole.

D’après DT3, seule la **télécabine tricâble 3S** atteint les 3 000 m demandés. Le bicâble est limité à 1 500 m et les solutions monocâbles présentées couvrent des distances inférieures. Le 3S accepte jusqu’à 4 500 voyageurs par heure et par sens à une vitesse maximale de 7,5 m·s⁻¹. Ses deux câbles porteurs supportent les cabines et le troisième assure la traction.

> [!METHODE]
> Le débit d’une ligne et le nombre de personnes par cabine ont des unités différentes. On peut contrôler séparément la capacité d’une cabine en comparant les 34 places du projet aux 35 possibles en 3S.

### Q1.3

> [!INDICATION]
> Diviser la distance en mètres par la vitesse en mètres par seconde, puis ajouter le temps passé à l’arrêt en gare intermédiaire.

> [!INDICATION]
> Pour chaque situation routière, retrancher le temps de Téléo du temps de la voiture.

#### Solution

En notant $d$ la distance parcourue par la cabine et $t_a$ le temps d’arrêt au CHU, on obtient

$$
\begin{aligned}
t &= \frac{d}{v}+t_a \\
t &= \frac{3\,000}{7{,}5}+20 \\
t &= 420\ \mathrm{s}.
\end{aligned}
$$

Le trajet dure donc **7 min**. Le gain vaut $t_{\mathrm{voiture}}-t$.

| Circulation | Voiture | Gain avec Téléo | Durée du trajet en cabine |
|---|---:|---:|---|
| Normale | 14 min | **7 min** | Moitié du temps en voiture |
| Heure de pointe | 28 min | **21 min** | Quart du temps en voiture |

Ce calcul suppose la vitesse de 7,5 m·s⁻¹ maintenue en dehors de l’arrêt. Les courbes de la partie 2 incluent aussi les phases d’accélération et de ralentissement.

> [!PIEGE]
> Les 7,4 km correspondent au trajet routier. La distance à introduire dans le quotient est celle du parcours aérien. L’arrêt au CHU se compte une seule fois pour un aller simple.

### Q1.4

> [!INDICATION]
> Dans DT4, relever l’unité commune aux deux modes. Placer au numérateur le mode cité en premier, puis confronter le facteur obtenu à DT5.

#### Solution

Pour un kilomètre parcouru par un passager, DT4 indique 300 g de CO₂ en voiture et 10 g en téléphérique. Le rapport demandé est

$$
\begin{aligned}
r &= \frac{e_{\mathrm{voiture}}}{e_{\text{Téléo}}} \\
r &= \frac{300}{10} \\
r &= 30.
\end{aligned}
$$

**Les émissions par passager-kilomètre sont divisées par 30**, ce qui confirme le facteur annoncé par Tisséo dans DT5.

> [!METHODE]
> Les unités se simplifient dans un rapport de grandeurs comparables. Pour un bilan par trajet complet, il faudrait au contraire multiplier chaque facteur par la longueur de son propre itinéraire.

### Q1.5

> [!INDICATION]
> Associer un avantage mesuré à l’usager et un autre à la collectivité. Indiquer dans quel cas la circulation routière en bénéficie.

#### Solution

**Téléo offre une liaison rapide et peu émettrice entre les trois pôles.** Le trajet dessert le CHU sans emprunter la rocade, avec un gain pouvant atteindre 21 min en pointe dans le scénario étudié. Si des automobilistes choisissent cette liaison, le trafic sur la rocade peut diminuer. Le téléphérique présente aussi le plus faible facteur d’émission des modes comparés dans DT4. Ce report de la voiture vers Téléo contribue donc à réduire les émissions de gaz à effet de serre.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

Deux choix sont étudiés séparément. Le premier concerne les pertes entre le réseau électrique et la poulie. Le second consiste à adapter la vitesse à l’affluence. Le calcul d’exploitation porte sur un seul moteur actif.

**Rappel de cours.** Le rendement d’un convertisseur est le quotient de la puissance utile par la puissance absorbée. Si la sortie du premier étage alimente le deuxième, les puissances intermédiaires se simplifient dans le produit des rendements. Une énergie en kWh s’obtient en multipliant une puissance constante en kW par une durée en heures.

### Q2.1

> [!INDICATION]
> Dans DT6, suivre le câble tracteur d’un bout à l’autre du dessin. Distinguer les poulies reliées à un moteur de celle qui agit sur la tension.

#### Solution

À la gare UPS, l’entraînement principal comporte **deux moteurs**, M1 et M2. Le câble tracteur touche **trois poulies**, dont **deux peuvent être motrices**. La troisième est une poulie de déviation mobile qui maintient la tension et favorise l’adhérence du câble.

> [!PIEGE]
> Chaque moteur peut assurer seul l’entraînement. La présence de deux moteurs installés ne conduit donc pas à doubler la puissance calculée pour la suite.

### Q2.2

> [!INDICATION]
> Sur DR1, partir de l’alimentation et nommer la forme d’énergie de part et d’autre de chaque composant.

> [!INDICATION]
> Observer les deux flèches en pointillés issues de la dernière case. Quelle grandeur la poulie reçoit-elle dans chaque montage ?

#### Solution

Les quatre cases du **DR1** se remplissent de gauche à droite comme suit.

| Case | Nature du flux | Emplacement |
|---|---|---|
| 1 | Énergie électrique | Entrée des deux variateurs |
| 2 | Énergie électrique modulée | Du variateur à chaque moteur |
| 3 | Énergie mécanique de rotation | Du moteur asynchrone au réducteur du système 1 |
| 4 | Énergie mécanique de rotation adaptée | Sortie du réducteur du système 1 ou sortie directe du moteur sans balais du système 2 |

Dans le système 2, **le moteur fournit directement la rotation adaptée à la poulie**.

> [!METHODE]
> Le variateur module l’alimentation. Le moteur convertit l’énergie électrique en travail mécanique. Le réducteur adapte la vitesse et le couple en conservant la nature mécanique du flux.

### Q2.3

> [!INDICATION]
> Multiplier les rendements des blocs réellement traversés sur chaque ligne de DR1. Pour une même puissance mécanique utile, rechercher la chaîne qui absorbe le moins de puissance.

#### Solution

Les rendements des étages en série se multiplient. Pour le système 1 avec réducteur,

$$
\begin{aligned}
r_1 &= \eta_{\mathrm{var}}\eta_{\mathrm{asyn}}\eta_{\text{réd}} \\
r_1 &= 0{,}97\times0{,}96\times0{,}92 \\
r_1 &\approx 85{,}67\,\%.
\end{aligned}
$$

Pour le système 2 en prise directe,

$$
\begin{aligned}
r_2 &= \eta_{\mathrm{var}}\eta_{\mathrm{mot}} \\
r_2 &= 0{,}97\times0{,}95 \\
r_2 &= 92{,}15\,\%.
\end{aligned}
$$

**Le système 2, dit Direct Drive, est préférable.** Malgré le rendement légèrement inférieur du moteur seul, l’absence de réducteur apporte un gain global d’environ 6,48 points. À puissance utile égale, la consommation électrique diminue.

On peut le vérifier sur 100 kW absorbés par chaque chaîne. La première transmet environ 85,67 kW à la poulie et la seconde 92,15 kW. Les pertes valent alors respectivement 14,33 kW et 7,85 kW.

> [!PIEGE]
> Le moteur asynchrone seul a un rendement légèrement supérieur à celui du moteur sans balais. La comparaison doit aller jusqu’au même organe de sortie, la poulie.

### Q2.4

> [!INDICATION]
> Dans DT7, lire la hauteur du plateau, puis l’abscisse à laquelle la courbe rejoint définitivement l’axe du temps.

> [!INDICATION]
> Ramener les 14 minutes du trajet routier à l’unité de l’axe horizontal.

#### Solution

Le trajet de référence en voiture dure $14\times60$ secondes, soit **840 s**. Pour la vitesse 2, on lit sur DT7 la vitesse maximale et la durée du trajet. Les valeurs de la vitesse 1 sont déjà inscrites sur le DR3.

| Grandeur | Vitesse 1, heures normales | Vitesse 2, heures de pointe |
|---|---:|---:|
| Vitesse maximale | 6,0 m·s⁻¹ | **6,8 m·s⁻¹** |
| Durée jusqu’à ONC | 560 s | **Entre 500 et 510 s** |
| Comparaison avec 840 s | Inférieure | **Inférieure** |

Aux deux vitesses, le trajet reste plus court qu’en voiture en circulation normale.

Les graduations principales de l’axe horizontal sont espacées de 100 s. L’arrivée de la seconde courbe est juste après la graduation 500 s. Un encadrement rend compte de l’épaisseur du tracé. La première courbe donne entre 550 et 560 s, en accord avec les 560 s préremplis sur le DR3.

> [!PIEGE]
> Le premier retour à zéro correspond au CHU. Le temps passé à l’arrêt figure déjà sur l’axe horizontal. Ajouter les 20 secondes de la question 1.3 compterait deux fois cette phase.

### Q2.5

> [!INDICATION]
> En l’absence de glissement, la vitesse du câble est la vitesse tangentielle de la périphérie de la poulie. Quelle longueur relie cette vitesse à la vitesse angulaire ?

#### Solution

Le diamètre $D$ de la poulie vaut 4,55 m. Son rayon $R=D/2$ vaut donc 2,275 m. Sans glissement, $v_2=R\omega_2$. On en déduit

$$
\begin{aligned}
\omega_2 &= \frac{v_2}{R} \\
\omega_2 &= \frac{6{,}8}{2{,}275}\ \mathrm{rad\,s^{-1}} \\
\omega_2 &\approx 2{,}99\ \mathrm{rad\,s^{-1}}.
\end{aligned}
$$

On reporte **2,99 rad·s⁻¹** dans la colonne vitesse 2 du DR3.

> [!METHODE]
> En un tour, la poulie entraîne une longueur de câble de $2\pi R$ pour un angle de $2\pi$ radians. Diviser la longueur par l’angle donne le rayon. L’emploi du diamètre à sa place diviserait la vitesse angulaire par deux.

### Q2.6

> [!INDICATION]
> En prise directe, l’arbre et la poulie tournent à la même vitesse. Conserver le quotient de la question précédente en mémoire pour calculer la puissance.

#### Solution

La puissance mécanique en rotation est le produit du couple par la vitesse angulaire. Avec un couple de **307 kN·m** et la valeur non arrondie de $\omega_2$,

$$
\begin{aligned}
P_2 &= C\omega_2 \\
P_2 &= 307\times\frac{6{,}8}{2{,}275}\ \mathrm{kW} \\
P_2 &\approx 917{,}6\ \mathrm{kW}.
\end{aligned}
$$

**La valeur de 917,6 kW est vérifiée.**

> [!PIEGE]
> Un couple en N·m multiplié par une vitesse en rad·s⁻¹ donne des watts. Ici le préfixe kilo du couple donne directement des kilowatts. Utiliser 2,99 dans le produit donnerait 917,93 kW par arrondi intermédiaire.

### Q2.7

> [!INDICATION]
> Reprendre le rendement global fixé juste avant la question 2.7. Isoler la puissance d’entrée et contrôler son ordre de grandeur par rapport à la puissance de sortie.

#### Solution

Pour les deux plages d’exploitation, l’énoncé fixe le rendement de l’ensemble variateur-moteur à 95 %. La puissance utile vaut $P_2=\eta P_{a2}$, d’où

$$
\begin{aligned}
P_{a2} &= \frac{P_2}{\eta} \\
P_{a2} &\approx \frac{917{,}6}{0{,}95}\ \mathrm{kW} \\
P_{a2} &\approx 965{,}9\ \mathrm{kW}.
\end{aligned}
$$

La puissance électrique à inscrire sur DR3 est **965,9 kW**.

La puissance absorbée dépasse la puissance transmise d’environ 48,3 kW. Cette différence positive correspond aux pertes du système.

> [!PIEGE]
> Les 92,15 % de la question 2.3 servent à comparer les architectures. Le rendement de 95 % est l’hypothèse donnée pour le calcul d’exploitation et comprend déjà le variateur.

### Q2.8

> [!INDICATION]
> Repérer la durée quotidienne de la seule plage à vitesse 2. Choisir l’unité de temps qui donne directement une énergie en kWh.

#### Solution

La vitesse 2 est utilisée 2 h par jour. À puissance absorbée constante sur cette plage,

$$
\begin{aligned}
E_2 &= P_{a2}\Delta t_2 \\
E_2 &\approx 965{,}9\times2\ \mathrm{kWh} \\
E_2 &\approx 1\,931{,}8\ \mathrm{kWh}.
\end{aligned}
$$

La consommation quotidienne à vitesse 2 est donc **d’environ 1 932 kWh**.

On peut maintenant compléter la lecture du DR3. La colonne vitesse 1 était fournie.

| Grandeur | Vitesse 1 | Vitesse 2 |
|---|---:|---:|
| Vitesse angulaire en rad·s⁻¹ | 2,64 | 2,99 |
| Puissance mécanique en kW | 809,67 | 917,6 |
| Puissance absorbée en kW | 852,28 | 965,9 |
| Énergie sur la plage quotidienne en kWh | 13 636,55 | 1 931,8 |

La plage la plus lente consomme davantage sur la journée parce qu’elle dure beaucoup plus longtemps.

> [!METHODE]
> La durée de fonctionnement du moteur s’étend sur plusieurs passages de cabines. Multiplier par la durée d’un trajet calculerait l’énergie sur un autre intervalle.

### Q2.9

> [!INDICATION]
> Comparer les deux bilans journaliers donnés dans l’énoncé. Appliquer le tarif à la seule différence d’énergie.

#### Solution

On soustrait la consommation avec modulation de vitesse de celle à vitesse maximale constante.

$$
\begin{aligned}
\Delta E &= E_{\mathrm{max}}-E_{\text{modulé}} \\
\Delta E &= (19\,200-15\,569)\ \mathrm{kWh} \\
\Delta E &= 3\,631\ \mathrm{kWh}.
\end{aligned}
$$

Avec le tarif TTC de 0,075 € par kWh, l’économie journalière vaut

$$
\begin{aligned}
G &= \Delta E\times p_{\mathrm{kWh}} \\
G &= 3\,631\times0{,}075\ \text{euros} \\
G &= 272{,}325\ \text{euros}.
\end{aligned}
$$

**L’économie est de 272,33 € TTC par jour** après arrondi au centime.

Pour exprimer l’économie en pourcentage, on divise les 3 631 kWh économisés par les 19 200 kWh de la situation initiale. On obtient environ 18,9 %.

> [!METHODE]
> L’énoncé fournit directement le total à deux vitesses à utiliser pour cette comparaison. Une somme faite à partir des seules valeurs affichées dans DR3 donne 15 568,35 kWh, très près du total imposé.

### Q2.10

> [!INDICATION]
> Séparer ce qui modifie les pertes de conversion de ce qui modifie la puissance demandée. Pour juger le service, confronter les deux durées aux objectifs de DT1.

#### Solution

**La prise directe réduit les pertes et la modulation de vitesse économise 3 631 kWh par jour** par rapport à la marche permanente à vitesse maximale. À couple constant, une baisse de vitesse réduit la puissance mécanique nécessaire.

En heures normales, le trajet dure environ 560 s, sous le seuil de 12 min (720 s). En pointe, il dure moins de 510 s, sous le seuil de 10 min (600 s). **Le service reste satisfaisant pour les temps de trajet.** Le téléphérique est plus rapide que la voiture dans les deux cas, puisqu’il faut 14 min par la route en heures normales et 28 min en pointe.

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

Le contrôle porte sur le cheminement depuis le stationnement jusqu’au quai de l’Oncopole. Le plan DT8 permet de renseigner DR4 et le profil en long DT9 donne les cotes de la rampe nord.

**Rappel de cours.** Le dévers est la pente transversale. La pente longitudinale mesure la variation d’altitude dans le sens du parcours. Une pente de 1 % correspond à 1 cm de dénivelée pour 1 m de distance horizontale.

### Q3.1

> [!INDICATION]
> Sur DT8, distinguer le parc principal de l’arrêt minute et chercher les symboles PMR les plus proches de la gare.

> [!INDICATION]
> Pour chaque ligne de DR4, associer la valeur limite à une cote, à un comptage ou à une légende du plan.

#### Solution

Le minimum de places adaptées dans le parc principal est $N_{\min}=0{,}02N$, soit **10 places pour 500**. Le contrôle du DR4 donne les résultats suivants.

| Exigence | Conforme | Justification d’après DT8 |
|---|:---:|---|
| Situation | Oui | Les dix places adaptées sont proches des rampes d’accès au quai. |
| Repérage | Oui | Marquage au sol et panneaux verticaux sont prévus. |
| Nombre | Oui | Les deux rangées de cinq places couvrent les 2 % requis. L’arrêt minute possède une place adaptée supplémentaire. |
| Dévers | Oui | Le maximum de 1,75 % est inférieur à 2 %. |
| Largeur | Oui | Les 3,30 m prévus atteignent le minimum de 3,30 m. |
| Longueur | Oui | Les places mesurent 5 m. La place adaptée en épi de l’arrêt minute mesure 6,25 m, soit 1,25 m de plus que les 5 m de base. |
| Atteinte et usage | Oui | Aux accès, les interphones vidéo sur bornes basses permettent de voir le conducteur. |

**Les quatre rubriques à compléter sont validées**, ainsi que le repérage déjà renseigné. Pour la place en épi, la surlongueur dépasse les 1,20 m demandés.

Sur le plan, les dix symboles groupés à proximité de la gare permettent de vérifier le nombre de places indépendamment du calcul du minimum. Inclure d’emblée la place de l’arrêt minute dans ce compte masquerait un éventuel manque dans le parc de 500 places.

> [!PIEGE]
> La largeur et la longueur sont des minima. Une place dont la cote atteint exactement le minimum convient. Le dévers est soumis à un maximum, ce qui inverse le sens de la comparaison.

### Q3.2

> [!INDICATION]
> Soustraire les altitudes des profils extrêmes demandés, puis compter les intervalles horizontaux entre eux.

> [!INDICATION]
> Sur DT9, les altitudes et les distances horizontales sont cotées dans deux unités différentes. Les convertir avant la division.

#### Solution

Entre les profils 1N et 6N, la dénivelée $H$ et la longueur horizontale $L$ valent, en mètres,

$$
\begin{aligned}
H &= 145{,}649-144{,}414 \\
H &= 1{,}235\ \mathrm{m} \\
L &= 7{,}310+4{,}700+7{,}680+4{,}700+7{,}680 \\
L &= 32{,}070\ \mathrm{m}.
\end{aligned}
$$

La **pente moyenne de la rampe** est le rapport de la dénivelée à la longueur horizontale.

$$
\begin{aligned}
p &= \frac{H}{L} \\
p &= \frac{1{,}235}{32{,}070} \\
p &\approx 0{,}0385 \\
p &\approx 3{,}85\,\%.
\end{aligned}
$$

La pente obtenue équivaut à une montée de **3,85 cm par mètre horizontal**. Sur un peu plus de 32 m, on retrouve donc un dénivelé d’un peu plus de 1,23 m.

> [!PIEGE]
> Les six profils délimitent cinq intervalles. La cote totale de 39 658 mm va jusqu’au profil 7N et inclut une autre portion de passerelle.

### Q3.3

> [!INDICATION]
> Réunir les résultats du parking et de la rampe. Distinguer ce qui est mesurable sur le profil simplifié des détails qu’il ne représente pas.

#### Solution

**La zone de stationnement et la rampe nord sont conformes pour les critères examinés.** Les cinq rubriques du DR4 sont satisfaites et la pente moyenne de 3,85 % est inférieure à la limite de 6 %. Il reste à contrôler sur des documents de détail les éventuels ressauts et la hauteur des garde-corps.

## Partie 4 — Comment identifier une personne à distance ?

On vérifie d’abord que toutes les caméras peuvent recevoir une adresse distincte, puis que l’image contient assez de pixels à la distance des portes.

**Rappel de cours.** Une adresse IPv4 comprend 32 bits. La longueur du préfixe fixe le nombre de bits communs au réseau. Pour la partie optique, une coupe horizontale du champ de la caméra donne un triangle isocèle. Sa moitié est un triangle rectangle.

### Q4.1

> [!INDICATION]
> Lire le préfixe des adresses de la gare UPS sur DR2. Conserver la partie commune et réserver quatre adresses d’hôtes encore libres.

#### Solution

Avec le masque **/16**, soit 255.255.0.0, les deux premiers octets sont communs aux équipements du réseau. On lit 172.20 sur le DR2. On peut donc attribuer les adresses suivantes.

| Caméra | Adresse IPv4 avec préfixe |
|---|---|
| V_CHU01 | 172.20.0.31/16 |
| V_CHU02 | 172.20.0.32/16 |
| V_CHU03 | 172.20.0.33/16 |
| V_CHU04 | 172.20.0.34/16 |

Ces adresses sont distinctes et libres sur le schéma. **Elles appartiennent toutes au réseau 172.20.0.0/16.**

> [!METHODE]
> Le troisième octet peut lui aussi varier avec ce masque. La série choisie prolonge simplement les groupes 11 à 14 pour UPS et 21 à 24 pour l’Oncopole. Les adresses déjà utilisées par le routeur, le serveur et le poste de vigie sont ainsi préservées.

### Q4.2

> [!INDICATION]
> Compter les bits laissés aux hôtes. Parmi les combinaisons possibles, écarter l’adresse de réseau et celle de diffusion.

#### Solution

Le préfixe occupe 16 des 32 bits. Les 16 bits restants donnent $2^{16}$ combinaisons. On réserve 172.20.0.0 pour le réseau et 172.20.255.255 pour la diffusion.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{32-16}-2 \\
N_{\text{hôtes}} &= 65\,534.
\end{aligned}
$$

**Le masque /16 convient aux 280 caméras** et laisse largement de la place aux autres équipements du site.

### Q4.3

> [!INDICATION]
> Tracer l’axe optique jusqu’au milieu de la zone filmée. Exprimer par une tangente le rapport entre la demi-largeur et la distance caméra-portes.

#### Solution

L’axe optique partage l’angle horizontal $\alpha$ de 70° en deux angles de 35°. Si $d$ est la distance aux portes et $L$ la largeur totale,

$$
\begin{aligned}
\tan\left(\frac{\alpha}{2}\right) &= \frac{L/2}{d} \\
L &= 2d\tan\left(\frac{\alpha}{2}\right) \\
L &= 2\times6\tan(35^\circ)\ \mathrm{m} \\
L &\approx 8{,}40\ \mathrm{m}.
\end{aligned}
$$

**Le champ couvre environ 8,4 m de largeur** au niveau des portes.

> [!PIEGE]
> Le triangle rectangle utilise à la fois la moitié de l’angle et la moitié de la largeur. Une réponse voisine de 4,2 m correspond à un seul côté de l’axe optique. Régler la calculatrice en degrés.

### Q4.4

> [!INDICATION]
> Repartir de la largeur retenue dans l’énoncé après la question 4.3. La convertir en centimètres avant de la répartir sur les colonnes de l’image.

#### Solution

La largeur retenue pour la suite est de 8,5 m, soit 850 cm pour 2 688 pixels horizontaux. La largeur représentée par un pixel au niveau des portes est

$$
\begin{aligned}
\ell &= \frac{L}{N_x} \\
\ell &= \frac{850}{2\,688}\ \mathrm{cm/pixel} \\
\ell &\approx 0{,}316\ \mathrm{cm/pixel}.
\end{aligned}
$$

On retiendra **0,32 cm par pixel**.

> [!METHODE]
> Écrire l’unité recherchée aide à placer les grandeurs dans le bon ordre. En divisant les pixels par les centimètres, on obtiendrait une densité de pixels. Ici, on demande la longueur couverte par chacun.

### Q4.5

> [!INDICATION]
> Retrouver le libellé exact du besoin opérationnel dans DT1, puis lire la colonne de même nom dans DT10.

#### Solution

L’exigence 20 de DT1 demande une **identification dans de bonnes conditions**. DT10 fixe pour ce besoin un minimum de **40 pixels horizontaux sur la largeur d’un visage**.

> [!PIEGE]
> DT10 distingue la reconnaissance, à partir de 20 pixels, de l’identification. Le seuil de 80 pixels concerne l’identification en conditions difficiles.

### Q4.6

> [!INDICATION]
> Calculer combien de largeurs élémentaires tiennent dans la largeur d’un visage. Comparer ce nombre au seuil du besoin indiqué en 4.5.

#### Solution

Pour un visage de largeur $l_v$ égale à 16 cm, on obtient

$$
\begin{aligned}
N_v &= \frac{l_v}{\ell} \\
N_v &= \frac{16}{0{,}32} \\
N_v &= 50\ \text{pixels}.
\end{aligned}
$$

**Les 50 pixels dépassent les 40 requis.** Le critère de résolution pour l’identification dans de bonnes conditions est satisfait à cette distance.

> [!METHODE]
> On peut contrôler le résultat dans l’autre sens. Au seuil de 40 pixels, la largeur maximale admissible par pixel pour ce visage serait de 0,40 cm. La largeur trouvée en 4.4 est plus fine.

## Partie 5 — Comment assurer le confort thermique des passagers dans une cabine ?

On relie les trajets de l’air, la commande des ventilateurs et les températures mesurées. Les essais du DT11 permettent ensuite d’isoler l’effet des deux spoilers, qui canalisent l’air au niveau de la toiture.

**Rappel de cours.** Deux bits permettent de coder quatre modes. Pour chacun, le détecteur de présence peut encore prendre deux états. La table de vérité doit préciser la commande des deux types de ventilateurs dans chacune de ces situations.

### Q5.1

> [!INDICATION]
> Dans l’exigence 22 de DT1, repérer la température de référence et la différence tolérée dans chacun des deux régimes.

#### Solution

Par temps chaud, la surchauffe de la cabine est $\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$. Elle doit rester **au plus égale à 2 °C en fonctionnement normal et à 5 °C en arrêt prolongé**.

> [!METHODE]
> On peut ajouter la surchauffe tolérée à la température extérieure pour obtenir la température intérieure maximale. Cette méthode permet de contrôler directement les mesures du tableau de DT11.

### Q5.2

> [!INDICATION]
> Repérer l’avant sur DR5 grâce au sens de déplacement. Suivre séparément les grilles passives, les ventilateurs bas VB et l’extracteur de toiture VEX.

> [!INDICATION]
> Se demander par où l’air ressort lorsque la cabine ne se déplace plus.

#### Solution

Sur le DR5, l’avant est à gauche. VB désigne les ventilateurs bas et VEX l’extracteur en toiture. Avec des passagers, on oriente les flèches de chaque ouverture selon le tableau suivant.

| Ouverture ou appareil | Marche normale | Arrêt prolongé |
|---|---|---|
| Grilles avant, haute et basse | Air entrant | Air entrant |
| Grilles arrière, haute et basse | Air sortant | Air entrant |
| VB avant | Soufflage vers la droite, dans la cabine | Soufflage vers la droite, dans la cabine |
| VB arrière | Soufflage vers la gauche, dans la cabine | Soufflage vers la gauche, dans la cabine |
| VEX en toiture | À l’arrêt, croix sur le ventilateur | Extraction vers le haut, hors de la cabine |

**En marche, l’air ressort à l’arrière. À l’arrêt prolongé, il ressort par la toiture.**

Le déplacement de la cabine entretient une circulation naturelle de l’avant vers l’arrière. À l’arrêt prolongé, VEX extrait l’air intérieur. L’air extérieur entre alors par les grilles des deux côtés pour le remplacer.

> [!PIEGE]
> À l’arrière, la grille basse passive et le ventilateur bas sont deux passages distincts. En mouvement, le premier laisse sortir l’air tandis que le second souffle vers les passagers.

### Q5.3

> [!INDICATION]
> Conserver l’ordre des bits B1 puis B0 du DR5. Pour chaque code, examiner d’abord la cabine vide puis la cabine occupée.

> [!INDICATION]
> Identifier les modes pour lesquels l’état du détecteur DP ne change aucune sortie.

#### Solution

DP vaut 1 en présence de passagers. Un ventilateur commandé à 1 est en marche. Le DR5 complété est le suivant.

| Mode | B1 | B0 | DP | VB | VEX |
|---|:---:|:---:|:---:|:---:|:---:|
| Normal | 0 | 0 | 0 | **0** | 0 |
| Normal | 0 | 0 | 1 | **1** | 0 |
| Arrêt prolongé | 0 | 1 | 0 | **0** | 0 |
| Arrêt prolongé | 0 | 1 | 1 | **1** | 1 |
| Extraction | 1 | 0 | 0 | **1** | 1 |
| Extraction | 1 | 0 | 1 | **1** | 1 |
| Parking | 1 | 1 | 0 | **0** | 0 |
| Parking | 1 | 1 | 1 | **0** | 0 |

**VB suit DP en mode normal et en arrêt prolongé.** En extraction, VB est toujours actif. En parking, il est toujours arrêté.

On peut vérifier la colonne VB par une expression logique. Quand B1 vaut 0, seule la présence décide. Quand B1 vaut 1, il faut que B0 soit nul. Avec la barre pour NON, le produit pour ET et le signe $+$ pour OU, on obtient

$$
\mathrm{VB}=\overline{B_1}\cdot\mathrm{DP}+B_1\cdot\overline{B_0}.
$$

> [!METHODE]
> Regrouper les lignes par paires. Si seule l’entrée DP change et que la sortie garde la même valeur, la commande du mode concerné ne nécessite aucun test de présence.

### Q5.4

> [!INDICATION]
> Suivre dans l’ordre les tests de mode de DR6. Les sorties « non » mènent au test suivant.

> [!INDICATION]
> Repérer le bloc VEX commun aux deux branches de présence en fonctionnement normal. Vérifier chaque chemin à l’aide de la table de vérité.

#### Solution

Pour compléter le DR6, on place les actions **activer** et **arrêter** dans l’ordre suivant.

```text
Début
Répéter
    Si fonctionnement NORMAL alors
        Si présence de passagers alors
            Activer VB
        Sinon
            Arrêter VB
        Fin si
        Arrêter VEX
    Sinon si fonctionnement ARRÊT PROLONGÉ alors
        Si présence de passagers alors
            Activer VB
            Activer VEX
        Sinon
            Arrêter VB
            Arrêter VEX
        Fin si
    Sinon si fonctionnement EXTRACTION alors
        Activer VB
        Activer VEX
    Sinon
        Arrêter VB
        Arrêter VEX
    Fin si
Revenir au test du mode
```

La dernière branche correspond au **parking**.

Pour vérifier le tracé, choisir par exemple le mode arrêt prolongé sans passager. Le premier test de mode donne « non », le deuxième « oui », puis le test de présence donne « non ». Les deux arrêts sont alors commandés avant le retour en tête de boucle.

> [!PIEGE]
> Une commande absente peut conserver l’état du cycle précédent. Après une extraction, le retour en marche normale doit explicitement arrêter VEX, y compris lorsque la cabine reste occupée.

### Q5.5

> [!INDICATION]
> Pour chaque ligne de DT11, soustraire la température extérieure aux deux relevés. Comparer chaque écart à la limite de son propre régime.

> [!INDICATION]
> Ne retenir une configuration que si elle réussit les deux contrôles.

#### Solution

Pour une température extérieure de 37,5 °C, les températures intérieures limites valent 39,5 °C en marche et 42,5 °C en arrêt prolongé. Les écarts sont calculés par $\Delta T=T_{\mathrm{int}}-37{,}5$ avec les températures en degrés Celsius.

| Essai | Spoilers en place | Marche, mesure et écart | Arrêt prolongé, mesure et écart | Deux critères satisfaits |
|---|---|---|---|:---:|
| 1 | Aucun | 38,5 °C (+1,0 °C) | 44,0 °C (+6,5 °C) | Non |
| 2 | Arrière seul | 38,0 °C (+0,5 °C) | 42,7 °C (+5,2 °C) | Non |
| 3 | Avant seul | 38,5 °C (+1,0 °C) | 42,7 °C (+5,2 °C) | Non |
| 4 | Avant et arrière | 37,7 °C (+0,2 °C) | 42,0 °C (+4,5 °C) | **Oui** |

Les quatre essais respectent l’exigence en marche. À l’arrêt, seuls les deux spoilers réunis maintiennent l’écart sous 5 °C. **Seule la configuration de l’essai 4 convient dans les deux régimes.**

> [!METHODE]
> C’est à l’arrêt prolongé que les résultats départagent les quatre configurations. Avec un seul spoiler, la température dépasse la limite de 0,2 °C. Avec les deux, elle se situe 0,5 °C sous cette limite.

## Enseignement spécifique — Architecture et Construction

L’étude de la station UPS porte sur le local vigie, l’enveloppe du garage-atelier et une traverse intermédiaire de la toiture-terrasse.

## Partie A — Comment assurer le confort visuel des utilisateurs du « local vigie » tout en optimisant l’efficacité énergétique de l’éclairage ?

Le bureau d’études a retenu quatre luminaires à LED SMD 840. On vérifie d’abord ce que reçoit le plan de travail, puis on compare la lumière émise à l’électricité consommée.

**Rappel de cours.** Le flux lumineux, en lumens (lm), caractérise la lumière émise. L’éclairement, en lux (lx), est le flux reçu par unité de surface. L’efficacité lumineuse, en lm·W⁻¹, rapporte le flux émis à la puissance électrique absorbée. L’indice de rendu des couleurs (IRC) est sans unité.

### QA.1

> [!INDICATION]
> Relever dans DTS1 la ligne du code complet de la LED et la catégorie d’usage du local.

> [!INDICATION]
> Sur la courbe de Kruithof, croiser la verticale de la température de couleur avec l’horizontale de l’éclairement recherché.

#### Solution

La LED SMD 840 possède un **IRC de 82 à 85**, supérieur au minimum de confort de 80 et inférieur au maximum de 100. DTS1 lui associe une température de couleur de **4 000 K**, de type lumière du jour. L’éclairement moyen requis pour le local vigie est de **500 lx**.

Sur le diagramme de Kruithof, le point d’abscisse 4 000 K et d’ordonnée 500 lx se situe dans la **zone B de confort visuel**. La teinte choisie convient donc au niveau d’éclairement visé.

> [!METHODE]
> Le premier chiffre du code renseigne sur le rendu des couleurs. Les deux derniers renseignent sur la température de couleur. Deux sources dont l’IRC est identique peuvent donc correspondre à des ambiances différentes.

### QA.2

> [!INDICATION]
> Sur DTS2, lire les courbes d’égal éclairement du bord vers le centre. Chercher ensuite l’indice d’uniformité à la hauteur du plan de travail.

> [!INDICATION]
> Vérifier séparément le niveau d’éclairement moyen et le rapport du minimum à la moyenne.

#### Solution

Les courbes cotées du plan utile à 0,80 m du sol vont de **500 lx en périphérie à 600 lx vers le centre**, avec un niveau intermédiaire de 550 lx. Ce sont les valeurs extrêmes lisibles sur le dessin. Les extrema ponctuels exacts ne sont pas chiffrés.

Les niveaux repérés dépassent 500 lx sur la majeure partie du plan. Cette lecture est favorable à l’objectif de 500 lx en moyenne. Le DTS2 ne donne pas de moyenne chiffrée. Son tableau indique

$$
\begin{aligned}
U &= \frac{E_{\min}}{E_{\mathrm{moy}}} \\
U &= 0{,}759.
\end{aligned}
$$

Cet indice dépasse le minimum de 0,60. **Le critère d’uniformité est vérifié.**

À l’indice indiqué, une moyenne d’au moins 500 lx correspondrait à un minimum d’au moins $0{,}759\times500$, soit 379,5 lx. Le relevé numérique du minimum permettrait de faire ce contrôle.

> [!PIEGE]
> Les indices 0,577 et 0,526 concernent le sol et le plafond. Pour vérifier le travail en vigie, il faut lire la première ligne. Une courbe de niveau ne fournit pas la valeur exacte au point le plus sombre ou au point le plus lumineux.

### QA.3

> [!INDICATION]
> Dans le tableau des luminaires, associer à chaque flux la puissance de la même ligne. Comparer ce que produit la source et ce qui sort du luminaire.

#### Solution

Pour un dispositif de puissance électrique $P$ émettant le flux $\Phi$, l’efficacité lumineuse est $\eta_v=\Phi/P$. Pour une lampe LED SMD 840,

$$
\begin{aligned}
\eta_{v,\mathrm{lampe}} &= \frac{5\,190}{36}\ \mathrm{lm\,W^{-1}} \\
\eta_{v,\mathrm{lampe}} &\approx 144{,}2\ \mathrm{lm\,W^{-1}}.
\end{aligned}
$$

Pour le luminaire équipé,

$$
\begin{aligned}
\eta_{v,\mathrm{luminaire}} &= \frac{3\,992}{36}\ \mathrm{lm\,W^{-1}} \\
\eta_{v,\mathrm{luminaire}} &\approx 110{,}9\ \mathrm{lm\,W^{-1}}.
\end{aligned}
$$

Le diffuseur et les autres éléments optiques absorbent une partie du flux et redistribuent la lumière. **À puissance identique, le luminaire délivre 1 198 lm de moins que la source** et toute la lumière émise ne parvient pas directement au plan utile.

Le quotient $3\,992/5\,190$ vaut environ 0,769. Il indique que le flux sortant du luminaire représente 76,9 % du flux de la lampe. Ce rapport est sans unité, à la différence des deux efficacités calculées.

> [!METHODE]
> En utilisant les totaux des quatre appareils, le numérateur et le dénominateur sont tous deux multipliés par quatre. L’efficacité reste identique. Diviser le flux total par la puissance d’un seul appareil donnerait une valeur quatre fois trop élevée.

### QA.4

> [!INDICATION]
> Déterminer si la référence de 100 lm·W⁻¹ concerne une source ou un appareil complet. Rapporter l’écart à la technologie de référence.

#### Solution

On compare la lampe SMD à la lampe LED classique de référence, donnée pour 100 lm·W⁻¹. Le gain relatif d’efficacité vaut

$$
\begin{aligned}
g &= \frac{\eta_{\mathrm{SMD}}-\eta_{\text{réf}}}{\eta_{\text{réf}}} \\
g &\approx \frac{144{,}2-100}{100} \\
g &\approx 0{,}442.
\end{aligned}
$$

**Le choix du bureau d’études est justifié.** La source procure 44,2 % de flux supplémentaire à puissance égale. Même après les pertes optiques, le luminaire délivre environ 111 lm·W⁻¹. Le rendu des couleurs, l’ambiance et l’uniformité conviennent. La carte d’éclairement donne une appréciation favorable du niveau moyen, comme en A.2. À flux égal, une meilleure efficacité réduit la puissance nécessaire.

Par exemple, produire 5 190 lm avec la lampe de référence demanderait $5\,190/100$, soit 51,9 W. La SMD consomme 36 W pour ce même flux à la source. L’économie de puissance à flux identique est donc d’environ 30,6 %.

> [!PIEGE]
> Une augmentation d’efficacité de 44,2 % ne donne pas une baisse de consommation du même pourcentage. À flux fixé, la puissance varie comme l’inverse de l’efficacité.

## Partie B — La performance thermique de la station UPS est-elle conforme à la réglementation ?

On passe de l’étude de deux parois à celle du garage-atelier entier. Les premières valeurs de comparaison viennent des recommandations de fabricants. Les indicateurs du bâtiment proviennent de la simulation du DTS4.

**Rappel de cours.** La conductivité thermique $\lambda$ caractérise un matériau. La résistance thermique d’une couche tient aussi compte de son épaisseur. À écart de température égal, augmenter la résistance totale diminue le flux thermique traversant chaque mètre carré de paroi.

### QB.1

> [!INDICATION]
> Convertir les épaisseurs de DRS1 en mètres. Rechercher dans DTS3 le sens du flux à travers un mur puis à travers le plancher haut, tous deux en contact avec l’extérieur.

> [!INDICATION]
> Ajouter les résistances des couches et les deux résistances de surface avant de prendre l’inverse.

#### Solution

Pour chaque couche d’épaisseur $e_i$ exprimée en mètres, puis pour une paroi complète, on utilise les relations du DTS3.

$$
\begin{aligned}
R_i &= \frac{e_i}{\lambda_i} \\
R &= R_{si}+\sum_i R_i+R_{se} \\
U &= \frac{1}{R}.
\end{aligned}
$$

Le mur présente un flux horizontal et la toiture un flux ascendant. Les résistances de surface intérieures valent respectivement 0,13 et 0,10. La résistance extérieure vaut 0,04 dans les deux cas. On obtient le **DRS1** suivant, en négligeant les finitions.

| Résistance en m²·K·W⁻¹ | Mur extérieur | Toiture-terrasse |
|---|---:|---:|
| Béton armé de 20 cm | $0{,}20/0{,}800=0{,}25$ | $0{,}20/0{,}800=0{,}25$ |
| Laine minérale | $0{,}14/0{,}038\approx3{,}68$ | $0{,}20/0{,}038\approx5{,}26$ |
| $R_{si}+R_{se}$ | $0{,}13+0{,}04=0{,}17$ | $0{,}10+0{,}04=0{,}14$ |
| **Résistance totale** | **4,10** | **5,65** |

Les coefficients de transmission thermique sont alors

$$
\begin{aligned}
U_{\mathrm{mur}} &\approx \frac{1}{4{,}10}\ \mathrm{W\,m^{-2}\,K^{-1}} \\
U_{\mathrm{mur}} &\approx 0{,}24\ \mathrm{W\,m^{-2}\,K^{-1}} \\
U_{\mathrm{toit}} &\approx \frac{1}{5{,}65}\ \mathrm{W\,m^{-2}\,K^{-1}} \\
U_{\mathrm{toit}} &\approx 0{,}18\ \mathrm{W\,m^{-2}\,K^{-1}}.
\end{aligned}
$$

L’ordre de grandeur se contrôle en comparant les deux couches de 20 cm. Pour la même épaisseur, le béton apporte 0,25 m²·K·W⁻¹ et la laine environ 5,26 m²·K·W⁻¹. C’est donc l’épaisseur de laine qui explique l’essentiel de l’écart entre les deux parois.

> [!METHODE]
> Sur chaque face de la paroi, l’air échange de la chaleur avec la surface. Cela explique les deux termes superficiels à conserver, même si l’on néglige l’enduit ou la peinture. Un écart de 1 K a la même valeur numérique qu’un écart de 1 °C.

### QB.2

> [!INDICATION]
> Dans DTS3, choisir les lignes correspondant aux parois étudiées. Pour chaque ligne, examiner de quel côté du seuil se trouve le coefficient calculé.

#### Solution

Les recommandations sont des plafonds pour $U$, exprimés en W·m⁻²·K⁻¹.

| Paroi | Valeur obtenue | Maximum recommandé | Recommandation respectée |
|---|---:|---:|:---:|
| Mur extérieur | 0,24 | 0,25 | **Oui** |
| Toiture-terrasse | 0,18 | 0,125 | **Non** |

**Le mur convient. La toiture devrait être mieux isolée pour atteindre la recommandation.** Le DTS3 précise que la RT 2012 ne fixe pas ici de seuil individuel de transmission pour chaque paroi. Le dépassement en toiture ne suffit donc pas à conclure sur le bâtiment.

Pour quantifier l’effort à faire, la résistance totale visée en toiture vaut au minimum $1/0{,}125$, soit 8 m²·K·W⁻¹. Avec la même laine, toutes les autres couches étant conservées, l’épaisseur supplémentaire correspondante serait

$$
\begin{aligned}
e_{\mathrm{sup}} &= \lambda_{\mathrm{laine}}(R_{\text{visée}}-R_{\mathrm{toit}}) \\
e_{\mathrm{sup}} &\approx 0{,}038\times(8-5{,}65)\ \mathrm{m} \\
e_{\mathrm{sup}} &\approx 0{,}089\ \mathrm{m}.
\end{aligned}
$$

Environ 9 cm de laine en plus permettraient ainsi d’atteindre la recommandation dans ce modèle de paroi.

> [!PIEGE]
> La toiture transmet moins de chaleur par mètre carré que le mur à écart de température égal. Elle reste pourtant plus éloignée de son propre objectif, qui est plus exigeant.

### QB.3

> [!INDICATION]
> Dans le graphique supérieur de DTS4, comparer chaque barre du projet à son propre maximum. Dans le diagramme inférieur, repérer les deux plus grands postes.

> [!INDICATION]
> Distinguer une action qui réduit les besoins du bâtiment d’une action qui augmente le rendement d’un équipement.

#### Solution

La simulation thermique du garage-atelier donne un **besoin bioclimatique Bbio de 239,4 points pour 240 autorisés** et une **consommation d’énergie primaire Cep de 287,3 pour un maximum de 290** en kWh d’énergie primaire par m² et par an. Les deux indicateurs respectent les limites étudiées, avec de faibles marges de 0,6 point et de 2,7 kWh par m² et par an.

Le chauffage représente 46 % des consommations et les auxiliaires de ventilation 24 %, soit **70 % à eux deux**. Les actions prioritaires consistent à renforcer l’isolation de la toiture, à améliorer le rendement et la régulation du chauffage et à adapter les débits de ventilation à l’occupation en maintenant le renouvellement d’air nécessaire.

Les autres parts indiquées sont de 11 % pour l’éclairage, 11 % pour l’eau chaude sanitaire et 7 % pour le refroidissement. Leur somme avec les deux postes principaux atteint 99 % en raison des arrondis du graphique. Les 70 % indiquent l’importance des postes sur lesquels agir, sans préjuger du gain réalisable.

> [!METHODE]
> Le Bbio traduit le besoin lié à la conception du bâtiment. Le Cep tient aussi compte de la performance des systèmes. Une meilleure isolation limite le besoin de chauffage, tandis qu’un ventilateur plus efficace réduit la consommation électrique pour un même débit.

## Partie C — La structure porteuse de la station UPS garantit-elle la sécurité et le service attendus ?

La traverse en acier IPE 140 reçoit les charges du toit sur une largeur égale à l’entraxe des traverses. Après avoir modélisé ce chargement, on utilise les courbes du DTS8 pour contrôler sa résistance et sa déformation.

**Rappel de cours.** À l’état limite ultime (ELU), on vérifie ici la résistance en flexion sous des charges majorées. À l’état limite de service (ELS), on contrôle la flèche en service. Le sujet définit en outre une marge de conception à partir du rapport de deux charges au même endroit.

### QC.1

> [!INDICATION]
> Dessiner mentalement la bande de toiture reprise par un mètre de traverse. Sa largeur se lit sur DTS5. Quelle unité obtient-on en multipliant cette largeur par une charge surfacique ?

> [!INDICATION]
> Dans chaque zone, ajouter au revêtement les charges permanentes communes. Appliquer ensuite la combinaison ELU indiquée dans DTS6.

#### Solution

Pour une charge surfacique $p$ et un entraxe $a$ de 1,922 m, la charge linéique vaut $g=pa$. La bande végétalisée apporte donc

$$
\begin{aligned}
g_{\text{vég}} &= 1{,}18\times1{,}922\ \mathrm{kN\,m^{-1}} \\
g_{\text{vég}} &\approx 2{,}268\ \mathrm{kN\,m^{-1}}.
\end{aligned}
$$

On reprend les valeurs arrondies du DRS2. Le clos et le couvert apportent 0,750 kN·m⁻¹ et le poids propre de l’IPE 0,127 kN·m⁻¹ sur toute la longueur. La neige représente 0,692 kN·m⁻¹.

| Zone de la traverse | Charge permanente $G$ en kN·m⁻¹ | Total en kN·m⁻¹ |
|---|---|---:|
| Gravier aux deux extrémités | $1{,}442+0{,}750+0{,}127$ | 2,319 |
| Végétation au centre | $2{,}268+0{,}750+0{,}127$ | 3,145 |

La combinaison prépondérante de DTS6 donne

$$
\begin{aligned}
q_{\mathrm{ELU}} &= 1{,}35G+1{,}5S \\
q_{\mathrm{rives}} &= (1{,}35\times2{,}319+1{,}5\times0{,}692)\ \mathrm{kN\,m^{-1}} \\
q_{\mathrm{rives}} &\approx 4{,}169\ \mathrm{kN\,m^{-1}} \\
q_{\mathrm{centre}} &= (1{,}35\times3{,}145+1{,}5\times0{,}692)\ \mathrm{kN\,m^{-1}} \\
q_{\mathrm{centre}} &\approx 5{,}284\ \mathrm{kN\,m^{-1}}.
\end{aligned}
$$

Sur le schéma ELU du DRS2, les charges uniformes sont dirigées verticalement vers le bas.

| De A vers D | Longueur chargée | Intensité |
|---|---:|---:|
| De 0 à 3,530 m | 3,530 m | **4,169 kN·m⁻¹** |
| De 3,530 à 12,530 m | 9,000 m | **5,284 kN·m⁻¹** |
| De 12,530 à 16,060 m | 3,530 m | **4,169 kN·m⁻¹** |

On peut contrôler le schéma sans refaire le calcul. Les deux rives sont symétriques, les trois longueurs couvrent les 16,060 m et la charge centrale est la plus grande. Les changements de revêtement ne coïncident pas avec les appuis intermédiaires B et C. Ceux-ci se trouvent tous deux sous la bande végétalisée.

> [!PIEGE]
> Les 9 m donnent la longueur d’application sur la traverse. C’est l’entraxe de 1,922 m qui convertit les kN·m⁻² en kN·m⁻¹. Le poids propre, déjà en kN·m⁻¹, s’ajoute directement. La charge d’exploitation $Q$ n’intervient pas dans la combinaison prescrite ici.

### QC.2

> [!INDICATION]
> Croiser la ligne IPE 140 avec la colonne du module plastique autour de l’axe fort dans DTS7. Élever au cube le facteur de conversion des longueurs.

#### Solution

Pour l’IPE 140, la colonne $W_{\mathrm{pl},y}$ du DTS7 donne **88,34 cm³**. Un centimètre cube vaut $10^3$ mm³. On obtient

$$
\begin{aligned}
W_{\mathrm{pl},y} &= 88{,}34\times10^3\ \mathrm{mm^3} \\
W_{\mathrm{pl},y} &= 88\,340\ \mathrm{mm^3}.
\end{aligned}
$$

> [!PIEGE]
> Dans la même ligne, 77,31 cm³ correspond au module élastique et 541 cm⁴ au moment quadratique. La formule du moment résistant fait intervenir le module plastique selon l’axe fort $y$.

### QC.3

> [!INDICATION]
> Choisir le diagramme des moments à l’ELU dans DTS8. Comparer la valeur absolue des pics positifs en travée à celle des pics négatifs sur appui.

#### Solution

À l’ELU, on lit dans DTS8 un maximum positif de 9,64 kN·m en travée et un moment de −14,12 kN·m sur les appuis intermédiaires B et C. **La flexion dimensionnante se situe sur ces appuis.** En valeur absolue,

$$
\begin{aligned}
M_{Ed} &= 14{,}12\ \mathrm{kN\,m} \\
M_{Ed} &= 14\,120\,000\ \mathrm{N\,mm}.
\end{aligned}
$$

> [!METHODE]
> Le signe du moment indique le sens de la flexion. La comparaison avec une résistance positive se fait ici en valeur absolue. Pour changer d’unité, il faut multiplier par mille pour les forces puis par mille pour les longueurs.

### QC.4

> [!INDICATION]
> Dans DTS6, repérer la limite élastique de l’acier et le coefficient partiel. Vérifier que les unités du module plastique et de la contrainte sont compatibles.

> [!INDICATION]
> Former le quotient « moment solliciteur sur moment résistant » avec une seule unité de moment.

#### Solution

En prenant $f_y=235\ \mathrm{N\,mm^{-2}}$ et $\gamma_{M0}=1$, le moment résistant vaut

$$
\begin{aligned}
M_{c,Rd} &= \frac{W_{\mathrm{pl},y}f_y}{\gamma_{M0}} \\
M_{c,Rd} &= \frac{88\,340\times235}{1}\ \mathrm{N\,mm} \\
M_{c,Rd} &= 20\,759\,900\ \mathrm{N\,mm} \\
M_{c,Rd} &\approx 20{,}76\ \mathrm{kN\,m}.
\end{aligned}
$$

Le taux de travail en flexion est

$$
\begin{aligned}
\tau &= \frac{M_{Ed}}{M_{c,Rd}} \\
\tau &= \frac{14\,120\,000}{20\,759\,900} \\
\tau &\approx 0{,}68.
\end{aligned}
$$

Le taux de travail est inférieur à la limite de 1. **La résistance en flexion de l’IPE 140 est vérifiée à l’ELU.**

> [!METHODE]
> Le produit de mm³ par des N·mm⁻² donne des N·mm. Le rapport de deux moments est ensuite sans unité. Un résultat de 0,68 signifie qu’environ 68 % de la capacité de flexion calculée est sollicitée.

### QC.5

> [!INDICATION]
> Sur DRS2, localiser A à l’extrémité gauche. Lire les intensités des deux chargements à cette même abscisse.

> [!INDICATION]
> Appliquer la définition de la marge donnée par le sujet et conserver les décimales du quotient jusqu’à la fin.

#### Solution

Au droit de l’appui A, dans la bande gravillonnée, le DRS2 indique 4,169 kN·m⁻¹ à l’ELU et 3,069 kN·m⁻¹ à l’ELS. Avec ces valeurs du schéma,

$$
\begin{aligned}
s &= \frac{q_{\mathrm{ELU}}(A)}{q_{\mathrm{ELS}}(A)} \\
s &= \frac{4{,}169}{3{,}069} \\
s &\approx 1{,}3584.
\end{aligned}
$$

La marge de conception est alors

$$
\begin{aligned}
m &= s-1 \\
m &\approx 0{,}3584.
\end{aligned}
$$

**La marge vaut environ 35,8 %**, soit 14,2 points de moins que les 50 % habituellement recherchés dans le sujet. Cette cible de conception n’est donc pas atteinte.

Il existe un écart dans les données. En recomposant la charge de service avec les valeurs arrondies de la question C.1, on trouverait en rive $2{,}319+0{,}692$, soit 3,011 kN·m⁻¹. La question renvoie explicitement au DRS2, dont on conserve la valeur imprimée pour le calcul principal. Avec 3,011 kN·m⁻¹, on obtiendrait environ 38,5 %, toujours sous la cible.

> [!PIEGE]
> Le taux de travail de la question C.4 compare deux moments à l’ELU. Le coefficient demandé ici compare des intensités de charge à deux états limites. On ne retrouve pas la marge demandée en retranchant le taux de travail de 1.

### QC.6

> [!INDICATION]
> Choisir le tracé de déplacement à l’ELS dans DTS8. Repérer l’écart vertical le plus important par rapport à la ligne des appuis et relever son unité.

#### Solution

Le graphe de flèche à l’ELS donne un déplacement extrême de −15,53 mm dans les travées de rive AB et CD. Le signe négatif indique une déformation vers le bas. La flèche maximale en valeur absolue est donc

$$
\boxed{f_{\max}=15{,}53\ \mathrm{mm}}.
$$

> [!METHODE]
> Le deuxième et le troisième graphiques du DTS8 concernent tous deux l’ELS. Le deuxième est gradué en kN·m et le troisième en millimètres. Lire l’unité avant de relever un nombre évite de confondre moment et déplacement.

### QC.7

> [!INDICATION]
> Comparer la flèche maximale au plafond indiqué pour l’écoulement de la pluie. Reprendre ensuite séparément les conclusions sur le taux de travail et sur la marge de conception.

#### Solution

Le bureau d’études retient une flèche limite de 17 mm. L’écart disponible en service est

$$
\begin{aligned}
\Delta f &= f_{\mathrm{limite}}-f_{\max} \\
\Delta f &= (17-15{,}53)\ \mathrm{mm} \\
\Delta f &= 1{,}47\ \mathrm{mm}.
\end{aligned}
$$

| Contrôle | Comparaison | Conclusion |
|---|---|---|
| Résistance en flexion à l’ELU | Taux de 0,68 inférieur à 1 | Vérifiée |
| Marge de conception en A | 35,8 % pour une cible de 50 % | Inférieure à l’attendu |
| Déformation à l’ELS | 15,53 mm sous la limite de 17 mm | Vérifiée |

**La traverse résiste et respecte le critère de flèche fixé pour l’écoulement de l’eau.** La marge de conception reste en deçà de la valeur usuelle indiquée. La validation de ces deux contrôles mécaniques ne suffit donc pas à garantir la marge souhaitée.

Les 50 % représentent une valeur courante de conception dans ce sujet. L’écart à cette cible invite à revoir la marge souhaitée. Les contrôles de flexion et de flèche conservent chacun leur propre seuil.

> [!METHODE]
> Le formulaire donne aussi une limite générale égale à la portée divisée par 300. Pour une travée de 5 353 mm, elle vaut environ 17,84 mm. Le projet retient une valeur plus stricte de 17 mm pour la pluie. C’est celle à employer ici.

## Bilan

Pour reprendre le sujet sans aide, on peut reconstruire chaque décision à partir de la grandeur à comparer et de son unité.

| Étude | Résultat décisif | Ce qu’il permet de conclure |
|---|---|---|
| Mobilité | 7 min dans le modèle de départ, émissions divisées par 30 par passager-kilomètre | Le temps et les émissions plaident pour le report depuis la voiture. |
| Exploitation | 3 631 kWh économisés chaque jour, temps de parcours inférieurs aux objectifs | La modulation réduit la dépense sans dépasser les durées prévues. |
| Accessibilité | Dix places adaptées et pente de 3,85 % | Les critères vérifiés sur les plans sont satisfaits. |
| Vidéoprotection | 50 pixels pour un seuil de 40 | La résolution convient dans les conditions étudiées. |
| Ventilation | Écart de 4,5 °C à l’arrêt avec les deux spoilers | Seul le quatrième essai satisfait les deux exigences. |
| Éclairage | Uniformité de 0,759 et efficacité de 110,9 lm·W⁻¹ pour le luminaire | L’uniformité est suffisante et la carte d’éclairement est favorable. |
| Thermique du bâtiment | Bbio et Cep juste sous leurs plafonds | La toiture reste une piste d’amélioration malgré les résultats globaux. |
| Structure | Taux de travail de 0,68, flèche de 15,53 mm, marge de 35,8 % | Résistance et service sont vérifiés. La marge usuelle de 50 % reste hors d’atteinte avec les charges du schéma. |

**Trois méthodes à réutiliser**

- **Suivre les unités.** En énergie, passer du couple à la puissance, puis de la puissance à l’énergie. En construction, passer de la charge par mètre carré à la charge par mètre de traverse. Dans les deux cas, l’unité finale permet de retrouver l’opération.
- **Lire un dessin à partir de la question.** Choisir le bon trajet sur DT7, les bons profils sur DT9 ou le bon état limite sur DTS8. Identifier ensuite l’axe, le signe et la précision de lecture.
- **Adapter la conclusion au critère.** Une résolution est soumise à un minimum, une flèche à un maximum. Pour les parois et la structure, préciser si l’on compare à une recommandation, à une cible du projet ou à une condition de calcul.

**Pour s’entraîner**, refaire les calculs de Q2.5 à Q2.8 avec la vitesse 1 en prenant 16 h de fonctionnement, puis reconstruire les huit états du DR5 sans regarder le tableau. Sur la seconde copie, retrouver les deux résistances de paroi et expliquer pourquoi le moment et la flèche se lisent sur deux graphiques différents.

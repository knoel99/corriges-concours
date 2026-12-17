# Bac technologique STI2D — Bac STI2D 2024 - Innovation Technologique et Eco-Conception 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1079a6ac0b0af840d2b8402a1920e30e03d7621c#diff-bd1e569cbbfa2b79f0a902fa98635f4ff10f3d4ac2b2d75440fa6eb2a8b5faf8) |

## Présentation du sujet

Téléo est un téléphérique urbain reliant l’Université Paul Sabatier (UPS) à l’Oncopole via le CHU de Rangueil. Les 54 questions examinent la qualité du service rendu, puis les choix de conception qui permettent à l’installation de fonctionner.

L’épreuve dure **4 heures**. La partie commune vaut 12 points et le sujet lui réserve 2 h 30. La partie spécifique vaut 8 points et dispose de 1 h 30. Les deux parties sont indépendantes et se rendent sur des copies séparées. Le sujet autorise la calculatrice en mode examen actif ou une calculatrice sans mémoire et demande de rendre tous les documents réponses.

- **Partie commune, Q1.1 à Q5.5.** On commence par une comparaison des modes de mobilité puis on étudie la chaîne d’énergie et les deux vitesses d’exploitation. On vérifie ensuite les critères d’accessibilité, la résolution de la vidéoprotection et la commande de la ventilation.
- **Partie spécifique, QA.1 à QC.6.** On isole un véhicule sur une pente pour étudier le couple moteur, on dimensionne le câble tracteur en traction, puis on compare deux lanceurs de gare par leurs rapports de transmission.

Les lectures directes du DT2, du DT6 et du DT10, les calculs de durée et la lecture de la table de vérité offrent des points d’entrée rapides. Les séries Q2.5 à Q2.9, QB.1 à QB.6 et QC.2 à QC.6 demandent davantage de soin dans les unités et les arrondis. Sur une chaîne de calcul, conserver les résultats intermédiaires en mémoire et reporter sur le document réponse les valeurs demandées à mesure qu’elles sont obtenues.

Chercher chaque question avec l’énoncé et le document technique associé. Lorsqu’un raisonnement bloque, ouvrir la première indication, refaire un essai, puis consulter la solution.

## Partie commune — Téléo, le téléphérique urbain de Toulouse

## Partie 1 — Le téléphérique de Toulouse Téléo est-il une solution de mobilité urbaine durable et environnementale ?

Cette partie compare des parts de déplacements, des temps de trajet et des émissions rapportées à un kilomètre et un passager. Les graphiques et le diagramme d’exigences donnent des informations de nature différente. Identifier l’unité et le périmètre d’une comparaison avant de calculer.

### Q1.1

> [!INDICATION]
> Lire les secteurs des deux années pour chaque mode demandé. Exprimer l’évolution comme la valeur de 2019 diminuée de celle de 2008.

#### Solution

D’après le DT2, **la voiture est le moyen de transport majoritaire en 2019**, avec 63 % des déplacements. Sa part passe de 65 % en 2008 à 63 % en 2019, soit **une baisse de 2 points de pourcentage**. Celle des transports en commun passe de 8 % à 9 %, soit **une hausse de 1 point**.

> [!METHODE]
> Une part compare un effectif au total de la même année. La soustraction de deux parts exprimées en pourcentage mesure un écart en points de pourcentage.

### Q1.2

> [!INDICATION]
> Repérer dans le DT1 le bloc « Permettre un débit ». Y distinguer la capacité de départ, la capacité après ajout de cabines et les autres données figurant dans le bloc.

> [!INDICATION]
> Comparer au DT3 le débit, le nombre de places par cabine, la vitesse et la longueur. Chercher quelle colonne satisfait ces critères simultanément.

#### Solution

L’exigence « Permettre un débit » du DT1 fixe le débit à **1 500 personnes par heure et par sens**, avec possibilité de passer à **2 000 personnes par heure et par sens** par simple ajout de cabines. Elle indique aussi une vitesse maximale de **7,5 m·s⁻¹** sur la liaison de **3 km**.

Le bloc « Cabine tricâble (3S) » du DT1 indique **15 à 20 cabines**, chacune prévue pour **34 personnes au maximum**, avec 20 places assises et une place accessible aux PMR.

Le DT3 donne à la télécabine tricâble **3S** une capacité maximale de **4 500 voyageurs par heure et par sens**, compatible avec les deux débits. Elle accepte des cabines de 35 places au maximum, ce qui permet les cabines de 34 personnes de Téléo. Elle atteint 7,5 m·s⁻¹ et c’est la seule typologie du tableau qui atteint une longueur de 3 km. **Le 3S répond à l’ensemble de ces critères.**

> [!METHODE]
> Dans un choix de technologie, traiter séparément chaque exigence. Le débit se rapporte au nombre de personnes qui peuvent passer en une heure dans un sens. La capacité d’une cabine indique combien de personnes peuvent y prendre place à la fois. Une technologie admissible doit satisfaire les deux grandeurs.

### Q1.3

> [!INDICATION]
> Convertir la distance en mètres, puis traiter séparément le temps de déplacement et l’arrêt.

> [!INDICATION]
> Mettre les trois durées dans la même unité avant de calculer les gains.

#### Solution

Le temps de trajet est la somme du temps de déplacement et de l’arrêt au CHU.

$$
t_{\text{Téléo}}=\frac{d}{v}+t_{\text{arrêt}}
$$

Le parcours de 3 000 m à 7,5 m·s⁻¹ prend 400 s. Avec l’arrêt de 20 s, le trajet dure 420 s, soit **7 min**.

Le gain est la durée en voiture diminuée de celle en téléphérique.

$$
\Delta t=t_{\mathrm{voiture}}-t_{\text{Téléo}}
$$

On gagne donc **7 min en temps normal** (14 − 7) et **21 min en heure de pointe** (28 − 7).

> [!METHODE]
> Le modèle de cette question suppose une allure constante pendant le déplacement. Le temps d’arrêt s’ajoute en secondes et la conversion en minutes intervient ensuite. Si le sujet fournit un graphe de vitesse, lire le temps de bout en bout directement sur l’axe horizontal.

### Q1.4

> [!INDICATION]
> Lire les émissions des deux moyens de transport dans le DT4. Respecter l’ordre demandé pour le quotient, puis relever le facteur communiqué dans le DT5.

#### Solution

Le DT4 donne 300 g de CO₂ par kilomètre et par passager pour la voiture et 10 g pour le téléphérique sur la même base.

$$
r=\frac{e_{\mathrm{voiture}}}{e_{\text{téléphérique}}}
$$

Le quotient 300 divisé par 10 donne **30**. La valeur correspond au facteur **30** annoncé par Tisséo dans le DT5.

> [!PIEGE]
> Le facteur 30 porte sur les émissions par passager et par kilomètre. Pour comparer deux trajets complets, il faudrait multiplier chaque valeur du DT4 par la distance du trajet auquel elle s’applique.

### Q1.5

> [!INDICATION]
> Reprendre un résultat sur la durée de parcours et un résultat sur les émissions. Préciser en quoi ces résultats répondent à la situation de l’agglomération.

#### Solution

**Téléo dessert trois pôles en suivant un tracé de 3 km**, contre 7,4 km par la route entre les terminus. Selon le calcul de la Q1.3, il réduit le temps de parcours de 7 à 21 min selon la circulation. **Le mode de transport par câble émet 30 fois moins de CO₂ par kilomètre et par passager** selon le DT4. Le report de trajets en voiture vers Téléo réduit ainsi les émissions calculées pour ces déplacements.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

Suivre la chaîne d’énergie du réseau électrique jusqu’à la poulie. En rotation, une vitesse tangentielle est le produit d’un rayon par une vitesse angulaire, et une puissance mécanique est le produit d’un couple par une vitesse angulaire. L’énergie consommée se calcule ensuite sur la durée de fonctionnement.

### Q2.1

> [!INDICATION]
> Sur le DT6, compter les arbres entraînés par un moteur, puis suivre le câble tracteur sur les poulies du système d’entraînement principal.

#### Solution

L’entraînement principal comprend **deux moteurs** et **trois poulies en contact avec le câble tracteur**. **Deux poulies peuvent être motrices**, chacune étant associée à l’un des moteurs M1 et M2. La troisième poulie sert à la déviation et à la tension du câble.

### Q2.2

> [!INDICATION]
> Suivre le flux de gauche à droite. Repérer le composant qui module l’alimentation, celui qui convertit l’énergie en rotation et celui qui adapte la rotation.

> [!INDICATION]
> Les flèches pointillées du DR1 relient les flux qui doivent porter le même libellé dans les deux chaînes.

#### Solution

De gauche à droite, inscrire les libellés suivants dans les quatre cadres du DR1.

1. **Énergie électrique** à l’entrée du variateur dans les deux systèmes.
2. **Énergie électrique modulée** du variateur vers le moteur dans les deux systèmes.
3. **Énergie mécanique de rotation** du moteur asynchrone vers le réducteur dans le système 1.
4. **Énergie mécanique de rotation adaptée** en sortie du réducteur dans le système 1 et en sortie du moteur brushless en prise directe dans le système 2.

> [!METHODE]
> Le variateur traite l’alimentation électrique. Le moteur assure la conversion électromécanique. Le réducteur du système 1 adapte la vitesse et le couple à la sortie. Dans le système 2, la vitesse de sortie du moteur convient à la poulie en prise directe.

### Q2.3

> [!INDICATION]
> Partir du rapport de puissance de chaque composant. La sortie d’un composant étant l’entrée du suivant, recomposer le rendement de la chaîne entière.

> [!INDICATION]
> Pour comparer la consommation, raisonner pour une même puissance utile à la poulie.

#### Solution

Les rendements des composants en série se multiplient.

$$
r_1=\eta_{\mathrm{variateur}}\eta_{\mathrm{asynchrone}}\eta_{\text{réducteur}}
$$

$$
r_1=0{,}97\times0{,}96\times0{,}92
$$

$$
\boxed{r_1\approx85{,}67\,\%}
$$

$$
r_2=\eta_{\mathrm{variateur}}\eta_{\mathrm{brushless}}
$$

$$
r_2=0{,}97\times0{,}95
$$

$$
\boxed{r_2=92{,}15\,\%}
$$

**Le système 2 à entraînement direct est le plus avantageux.** Son rendement supérieur réduit la puissance électrique nécessaire pour fournir une même puissance mécanique à la poulie.

> [!METHODE]
> Pour un composant, le rendement est un quotient de puissances. En multipliant successivement ces quotients, chaque puissance intermédiaire apparaît une fois au numérateur et une fois au dénominateur. Il reste la puissance utile finale divisée par la puissance absorbée au début de la chaîne.

### Q2.4

> [!INDICATION]
> Repérer l’ordonnée du plateau sur le graphe Vitesse 2. Pour la durée, relever l’abscisse de l’arrivée à ONC, après le passage au CHU.

> [!INDICATION]
> Comparer le temps lu en secondes à la durée routière exprimée dans la même unité.

#### Solution

Sur le graphe « Vitesse 2 » du DT7, la vitesse maximale se lit sur le plateau et la durée du trajet à l’abscisse du retour final à vitesse nulle à Oncopole. Pour la colonne Vitesse 2 du DR3, inscrire les valeurs suivantes.

1. **6,8 m·s⁻¹** pour la vitesse maximale.
2. **500 s environ** pour la durée du trajet, soit 8 min 20 s.
3. **<** pour la comparaison avec le trajet routier en temps normal, qui dure 14 min, soit 840 s.

> [!PIEGE]
> La première vitesse nulle après le départ correspond au CHU. Suivre la courbe jusqu’au dernier arrêt pour inclure le second tronçon et l’arrêt en gare intermédiaire.

### Q2.5

> [!INDICATION]
> Relier la vitesse du câble à celle d’un point de la jante. Le DT6 donne le diamètre de la poulie.

#### Solution

En l’absence de glissement sur la poulie motrice, la vitesse du câble vaut le produit du rayon de la poulie par sa vitesse angulaire.

$$
\omega_2=\frac{v_2}{D/2}
$$

Avec une vitesse de 6,8 m·s⁻¹ et un rayon de 2,275 m, on reporte sur le DR3 la valeur suivante.

$$
\boxed{\omega_2\approx2{,}99\ \mathrm{rad\,s^{-1}}}
$$

> [!METHODE]
> Un point à la périphérie de la poulie parcourt une circonférence à chaque tour. En radians, la longueur d’arc parcourue est le produit du rayon par l’angle balayé. Cela donne la relation entre vitesse de câble et vitesse angulaire.

### Q2.6

> [!INDICATION]
> Écrire la puissance de rotation à partir du couple et de la vitesse angulaire. Utiliser la vitesse angulaire calculée à la Q2.5 avant arrondi.

#### Solution

Le moteur étant en prise directe, la puissance mécanique fournie est celle transmise à la poulie.

$$
P_2=C\,\omega_2
$$

Avec un couple de 307 kN·m et la vitesse angulaire calculée avant arrondi, le produit $307\times(6{,}8/2{,}275)$ donne bien le résultat annoncé.

$$
\boxed{P_2\approx917{,}6\ \mathrm{kW}}
$$

> [!PIEGE]
> Le kilonewton-mètre multiplié par le radian par seconde donne directement une puissance en kilowatts. Garder la valeur de la vitesse en mémoire permet de retrouver l’arrondi du DR3.

### Q2.7

> [!INDICATION]
> Écrire la définition du rendement avec la puissance mécanique en sortie et la puissance électrique en entrée. Isoler la puissance d’entrée.

#### Solution

Le rendement global de 95 % donné pour ce calcul est le rapport de la puissance mécanique utile sur la puissance électrique absorbée.

$$
P_{\mathrm{a2}}=\frac{P_2}{\eta}
$$

Le quotient de 917,6 kW par 0,95 donne la valeur à reporter sur le DR3.

$$
\boxed{P_{\mathrm{a2}}\approx965{,}89\ \mathrm{kW}}
$$

> [!PIEGE]
> Appliquer le rendement global spécifié pour les calculs à V1 et V2. Les rendements élémentaires du DR1 servent au choix comparatif traité en Q2.3.

### Q2.8

> [!INDICATION]
> Reprendre la puissance absorbée en régime V2 et la durée quotidienne passée dans ce régime. Choisir les unités qui donnent directement une énergie en kWh.

#### Solution

Pour les deux heures quotidiennes à la vitesse 2, l’énergie électrique consommée vaut le produit de la puissance absorbée par la durée.

$$
E_2=P_{\mathrm{a2}}\,t_2
$$

En reprenant la puissance calculée à la Q2.7 avant arrondi et en la multipliant par 2 h, on obtient la valeur à reporter sur le DR3.

$$
\boxed{E_2\approx1\,931{,}79\ \mathrm{kWh}}
$$

> [!METHODE]
> Avec une puissance exprimée en kW et un temps exprimé en heures, le résultat est en kWh. Les 2 h sont une durée d’exploitation quotidienne, à distinguer du temps de parcours d’une cabine.

### Q2.9

> [!INDICATION]
> Calculer la différence entre les deux consommations journalières données. Utiliser ensuite le tarif pour passer d’une énergie à un coût.

#### Solution

L’économie d’énergie quotidienne est la différence entre la consommation à vitesse maximale constante et celle à deux vitesses.

$$
\Delta E=E_{\mathrm{max}}-E_{\mathrm{V1/V2}}
$$

$$
\Delta E=3\,631\ \mathrm{kWh}
$$

L’économie financière est le produit de cette énergie par le prix unitaire.

$$
\Delta c=p_{\mathrm{kWh}}\,\Delta E
$$

À 0,075 € par kWh, l’économie à reporter au DR3 est de **272,33 € par jour** après arrondi au centime.

### Q2.10

> [!INDICATION]
> S’appuyer sur deux leviers étudiés dans la partie. Relier le premier au rendement, le second à la puissance mécanique ou à l’énergie journalière.

> [!INDICATION]
> Comparer les temps des deux scénarios aux durées du DT1 et au temps de parcours en voiture.

#### Solution

L’entraînement direct améliore le rendement et la réduction de vitesse en heures normales diminue la puissance nécessaire à couple constant. La gestion à deux vitesses économise **3 631 kWh par jour**, soit **environ 19 %** de la consommation journalière à vitesse maximale constante.

Le trajet dure **9 min 20 s à V1** et **8 min 20 s à V2**. Il reste plus rapide que les 14 min en voiture en temps normal. Il satisfait aussi les objectifs de durée de parcours du DT1, inférieurs à 12 min en période de faible affluence et à 10 min en heure de pointe. **Les deux choix économisent de l’énergie tout en préservant le temps de trajet demandé.**

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

Pour contrôler une exigence, relever sa valeur limite et la valeur du projet, puis expliciter la comparaison. Le DT8 donne le dévers du parking, mesuré transversalement. Le DT9 permet de calculer la pente longitudinale de la rampe.

### Q3.1

> [!INDICATION]
> Suivre les lignes du DR4 et retrouver sur le plan une justification pour chacune. Repérer les places adaptées et leur cheminement vers la gare.

> [!INDICATION]
> Pour le pourcentage, compter les places du parking principal et utiliser l’effectif annoncé pour ce parking. Lire aussi la légende des bornes d’accès.

#### Solution

Le plan DT8 et les seuils du DR4 donnent les vérifications suivantes.

- **Situation — Oui.** Les places adaptées sont regroupées du côté de la gare, près de l’accès aux quais.
- **Nombre — Oui.** Deux rangées de cinq places adaptées sont repérables sur le plan. Les 10 places représentent 2 % des 500 places du parking.
- **Caractéristiques dimensionnelles — Oui.** Le dévers maximal de 1,75 % est inférieur au seuil de 2 %. La largeur de 3,30 m et la longueur de 5 m atteignent les deux minima demandés.
- **Atteinte et usage — Oui.** Les bornes basses des accès sont équipées d’un interphone vidéo qui permet de voir le conducteur.

> [!METHODE]
> Dans un tableau de conformité, traduire chaque ligne en vérification observable. Ici, la proximité de la gare se lit sur le plan, le nombre vient du comptage et les dimensions se lisent dans les annotations. L’arrêt-minute est présenté séparément sur le DT8.

### Q3.2

> [!INDICATION]
> Relever les deux altitudes demandées et additionner les cotes horizontales intermédiaires entre ces deux profils.

> [!INDICATION]
> Lire les unités du DT9 pour chaque famille de cotes, puis ramener les deux longueurs à la même unité.

#### Solution

D’après le DT9, l’altitude passe de 144,414 m au profil 1N à 145,649 m au profil 6N. La dénivellation est donc de **1,235 m**. La somme des cinq distances horizontales est la suivante, en convertissant les cotes de millimètres en mètres.

$$
L=\frac{7\,310+4\,700+7\,680+4\,700+7\,680}{1\,000}\ \mathrm{m}
$$

$$
L=32{,}070\ \mathrm{m}
$$

La pente moyenne est le rapport de la dénivellation à la distance horizontale, exprimé en pourcentage.

$$
p=100\,\frac{H}{L}
$$

Le calcul avec 1,235 m et 32,070 m donne **une pente moyenne d’environ 3,85 %**.

> [!PIEGE]
> Prendre la différence d’altitudes de la rampe aux profils demandés. Les altitudes répétées des appuis en bas du dessin correspondent à un autre niveau. Les cotes du dessus mesurent les distances horizontales.

### Q3.3

> [!INDICATION]
> Réunir la vérification des exigences du parking et celle de la pente de sa rampe nord en appliquant à chacune le seuil correspondant.

#### Solution

Les critères du DR4 sont vérifiés sur le parking et la pente de la rampe nord sur le tronçon étudié, **3,85 %**, est inférieure à la limite de **6 %**. **La zone est conforme pour les critères d’accessibilité vérifiés par le sujet.**

## Partie 4 — Comment identifier une personne à distance ?

L’adressage IPv4 permet de connecter les caméras et le calcul optique vérifie si leurs images sont assez détaillées. Une adresse IPv4 comporte 32 bits et le nombre après la barre oblique indique combien de bits fixent le préfixe réseau. Pour l’image, on passe d’une largeur de champ en mètres à la largeur représentée par un pixel.

### Q4.1

> [!INDICATION]
> Repérer le préfixe commun à toutes les adresses du DR2. Choisir quatre valeurs de la partie hôte disponibles et appliquer le même masque.

#### Solution

Les quatre caméras du CHU doivent posséder des adresses distinctes et libres dans le réseau **172.20.0.0/16**. Voici un remplissage possible du DR2.

- V_CHU01 → **172.20.0.31/16**
- V_CHU02 → **172.20.0.32/16**
- V_CHU03 → **172.20.0.33/16**
- V_CHU04 → **172.20.0.34/16**

> [!METHODE]
> Avec /16, les deux premiers octets fixent le préfixe, ici 172.20. Dans le DR2, les valeurs proposées suivent les groupes de numéros existants. Toute autre série de quatre adresses d’hôtes distinctes et libres de ce réseau convient aussi.

### Q4.2

> [!INDICATION]
> Identifier les bits libres pour la partie hôte. Compter leurs combinaisons et retirer les deux adresses réservées.

#### Solution

IPv4 comporte 32 bits. Un masque /16 en laisse 16 pour les hôtes. On réserve une adresse de réseau et une adresse de diffusion.

$$
N_{\text{hôtes}}=2^{32-16}-2
$$

$$
\boxed{N_{\text{hôtes}}=65\,534}
$$

**Le masque /16 permet d’adresser les 280 caméras** et laisse des adresses disponibles pour les autres équipements du réseau.

> [!METHODE]
> Les bits de la partie hôte peuvent prendre indépendamment deux valeurs. Le cas tout à zéro désigne le réseau et le cas tout à un désigne la diffusion à tous les hôtes de ce sous-réseau.

### Q4.3

> [!INDICATION]
> Couper la figure en deux suivant l’axe de visée. Dans l’un des triangles rectangles, quelle fonction fait intervenir le côté opposé à l’angle et le côté adjacent ?

#### Solution

En vue de dessus, la ligne de visée perpendiculaire aux portes partage le champ horizontal de 70° en deux angles de 35°. Dans chacun des triangles rectangles, la demi-largeur vaut la distance aux portes multipliée par la tangente du demi-angle.

$$
\ell=2d\tan\left(\frac{\theta}{2}\right)
$$

Avec 6 m et un angle total de 70°, on trouve **une largeur d’environ 8,4 m**.

> [!PIEGE]
> La tangente suppose ici un angle de demi-champ, puis il faut doubler la largeur obtenue. Pour la Q4.4, utiliser la largeur de 8,5 m donnée par l’énoncé de la question.

### Q4.4

> [!INDICATION]
> Convertir la largeur du champ en centimètres. La diviser par le nombre de pixels couvrant cette même largeur.

#### Solution

La largeur surveillée de 8,5 m donnée pour cette question représente 850 cm. Il faut la répartir sur les 2 688 pixels horizontaux.

$$
\ell_{\mathrm{pixel}}=\frac{\ell_{\mathrm{zone}}}{N_{\mathrm{pixels}}}
$$

Le quotient de 850 cm par 2 688 donne **environ 0,32 cm par pixel**.

### Q4.5

> [!INDICATION]
> Identifier dans le diagramme du DT1 le libellé du besoin opérationnel. Chercher la colonne correspondante dans le tableau du DT10.

#### Solution

Le DT1 impose **l’identification des personnes dans de bonnes conditions**. D’après le DT10, il faut donc **au moins 40 pixels horizontaux** sur la largeur du visage.

### Q4.6

> [!INDICATION]
> Exprimer la largeur d’un visage en nombre de pixels à l’échelle de l’image. Utiliser le seuil de la catégorie trouvée à la Q4.5.

#### Solution

Le nombre de pixels correspondant à la largeur du visage est le quotient suivant.

$$
N_{\mathrm{visage}}=\frac{\ell_{\mathrm{visage}}}{\ell_{\mathrm{pixel}}}
$$

Un visage de 16 cm occupe 50 pixels à raison de 0,32 cm par pixel. **Les 50 pixels obtenus dépassent le seuil de 40 pixels**. L’exigence d’identification dans de bonnes conditions est donc vérifiée pour cette configuration.

> [!METHODE]
> Le quotient d’une largeur en centimètres par une échelle en centimètres par pixel produit un nombre de pixels. L’identification exige davantage de pixels que la reconnaissance. Le seuil retenu dépend de la catégorie du cahier des charges.

## Partie 5 — Comment assurer le confort thermique des passagers d’une cabine ?

L’étude relie trois éléments du dossier. Le sens des flux d’air explique le rôle des ventilateurs, la logique de commande précise quand ils fonctionnent et les essais permettent de vérifier le confort dans chacun des deux modes étudiés.

### Q5.1

> [!INDICATION]
> Repérer dans le DT1 le bloc consacré au confort thermique. Identifier la grandeur limitée et relever les seuils pour les deux états de la cabine.

#### Solution

Par temps chaud, l’exigence du DT1 limite l’écart $T_{\mathrm{int}}-T_{\mathrm{ext}}$ à **+2 °C en fonctionnement normal** et à **+5 °C en arrêt prolongé**.

### Q5.2

> [!INDICATION]
> Repérer l’avant et l’arrière dans le croquis du DR5. Identifier les grilles hautes, les ventilateurs bas et l’extracteur dans le DT11.

> [!INDICATION]
> Pour chaque mode, suivre les entrées d’air et repérer le chemin de sortie décrit par l’énoncé.

#### Solution

Sur le DR5, l’avant est à gauche en fonctionnement normal. Compléter les zones pointillées selon les indications suivantes.

- **Normal avec passagers.** Tracer une flèche entrante à la grille haute avant et une flèche sortante à la grille haute arrière. Ajouter une flèche entrante à chacun des deux VB. Marquer le VEX à l’arrêt.
- **Arrêt prolongé avec passagers.** Tracer des flèches entrantes aux deux grilles hautes et aux deux VB. Au niveau du VEX, tracer une flèche sortante vers le haut.

Les grilles basses déjà fléchées sur le DR5 assurent l’entrée d’air à l’avant et la sortie à l’arrière en mode normal. En arrêt prolongé, l’air entre par les deux grilles basses.

> [!METHODE]
> Au bas de chaque face, le schéma distingue une grille et un ventilateur. Le mode normal peut donc avoir simultanément une sortie par la grille basse arrière et une entrée par le ventilateur situé du même côté.

### Q5.3

> [!INDICATION]
> Identifier le mode à partir de B1 et B0. Lire pour ce mode la règle d’activation de VB, puis traiter les deux valeurs de DP.

#### Solution

Les ventilateurs bas suivent la détection de passagers en modes NORMAL et ARRÊT PROLONGÉ. Ils sont **toujours activés en EXTRACTION** et **toujours arrêtés en PARKING**.

```text
B1  B0  DP  |  VB  VEX
------------+---------
 0   0   0  |   0    0
 0   0   1  |   1    0
 0   1   0  |   0    0
 0   1   1  |   1    1
 1   0   0  |   1    1
 1   0   1  |   1    1
 1   1   0  |   0    0
 1   1   1  |   0    0
```

> [!METHODE]
> Pour chaque code de mode, se demander si la présence change l’état de VB. Une commande liée à la présence reproduit les deux états de DP. Une commande imposée par le mode remplit les deux lignes à l’identique.

### Q5.4

> [!INDICATION]
> Suivre les branches du DR6 jusqu’aux cases d’action. Pour chacune, déterminer le mode et, si le test existe, l’état du détecteur de présence.

> [!INDICATION]
> Repérer les branches qui rejoignent une même case pour vérifier que l’action prescrite leur est commune.

#### Solution

Les actions à écrire dans les cases du DR6 sont déterminées par la branche suivie.

- **NORMAL avec passagers** → Activer VB et arrêter VEX.
- **NORMAL sans passager** → Arrêter VB et arrêter VEX.
- **ARRÊT PROLONGÉ avec passagers** → Activer VB et activer VEX.
- **ARRÊT PROLONGÉ sans passager** → Arrêter VB et arrêter VEX.
- **EXTRACTION** → Activer VB et activer VEX.
- **PARKING**, branche « non » du test EXTRACTION → Arrêter VB et arrêter VEX.

Les deux branches du mode NORMAL se rejoignent sur la même case **« Arrêter VEX »**.

> [!METHODE]
> Une table de vérité et un algorigramme décrivent la même règle sous deux formes. Relire une branche jusqu’au bout et vérifier que les deux actions écrites donnent bien les deux valeurs de sortie de la table.

### Q5.5

> [!INDICATION]
> Pour chaque essai et chaque mode, calculer la différence entre température intérieure et extérieure.

> [!INDICATION]
> Vérifier séparément les deux limites du DT1. Chercher la configuration qui les respecte simultanément.

#### Solution

L’écart se calcule en retranchant aux températures du DT11 la température extérieure de 37,5 °C.

$$
\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}
$$

Les écarts en mode normal puis en arrêt prolongé se lisent comme suit.

- **Essai 1, sans spoiler** — +1,0 °C et +6,5 °C.
- **Essai 2, spoiler arrière seul** — +0,5 °C et +5,2 °C.
- **Essai 3, spoiler avant seul** — +1,0 °C et +5,2 °C.
- **Essai 4, deux spoilers** — +0,2 °C et +4,5 °C.

Les quatre essais satisfont la limite de +2 °C en fonctionnement normal. **Seul le montage des deux spoilers** respecte également la limite de +5 °C à l’arrêt prolongé.

> [!METHODE]
> On peut aussi ajouter les écarts maximaux à la température extérieure de l’essai. Cela donne 39,5 °C en mode normal et 42,5 °C en arrêt prolongé. La comparaison directe aux températures mesurées conduit à la même sélection.

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — Comment diminuer les efforts sur le groupe moteur ?

L’isolement du véhicule sur une portée ramène le problème à trois forces. Dans le modèle à vitesse constante, leur somme est nulle. Un repère suivant la pente et sa normale permet de calculer séparément la réaction des câbles porteurs et l’action du câble tracteur.

### QA.1

> [!INDICATION]
> Relever le nombre, la fonction et le mouvement de chaque type de câble. Retrouver le rôle des pinces dans le DTS3.

#### Solution

Téléo est un **téléphérique débrayable tricâble 3S à mouvement unidirectionnel continu**. Deux câbles porteurs fixes soutiennent et guident le véhicule par ses galets. Un câble tracteur mobile entraîne le chariot par sa pince débrayable.

### QA.2

> [!INDICATION]
> Définir la frontière du système isolé. Relever les contacts avec l’extérieur et l’action à distance qui subsiste avec les hypothèses de l’étude.

#### Solution

Sur le véhicule isolé, constitué du chariot, de la suspente et de la cabine chargée, s’exercent trois actions extérieures retenues par le modèle.

- **Le poids** $\vec P$ de l’ensemble, appliqué en $G$.
- **L’action des deux câbles porteurs sur les galets**, de résultante $\vec F_A$ ramenée en $A$.
- **L’action du câble tracteur sur la pince**, de résultante $\vec F_B$ ramenée en $B$.

> [!METHODE]
> Une fois le système isolé, les efforts transmis entre cabine, suspente et chariot sont internes. La liste des forces extérieures se construit à la frontière avec les câbles, puis en ajoutant le poids du véhicule chargé.

### QA.3

> [!INDICATION]
> Utiliser la capacité maximale en passagers et la masse à vide du DTS3. Faire le bilan des masses avant de passer au poids.

#### Solution

Le poids total est celui du véhicule à vide augmenté de celui des passagers.

$$
P=(m_{\mathrm{vide}}+n\,m_{\mathrm{passager}})g
$$

Avec un véhicule de 4 000 kg et 34 passagers de 80 kg, la masse totale vaut 6 720 kg. À 9,81 m·s⁻², elle donne le poids suivant.

$$
\boxed{P\approx65\,923\ \mathrm{N}}
$$

### QA.4

> [!INDICATION]
> Utiliser G comme point d’application et la pesanteur pour orienter la flèche. Déterminer la longueur à partir de l’étalon imprimé sur le DRS1.

#### Solution

Sur le DRS1, tracer **depuis $G$ un vecteur vertical vers le bas**, dans le sens opposé à l’axe $y$ du repère. La valeur de 67 000 N imposée pour cette construction donne **la même longueur que la flèche étalon de 67 000 N**, soit environ 25 mm sur le PDF imprimé au format d’origine.

> [!PIEGE]
> La construction utilise la valeur de 67 000 N imposée en QA.4 et l’échelle qui l’accompagne. Si la feuille est agrandie ou réduite, reporter la longueur de l’étalon sur cette même feuille.

### QA.5

> [!INDICATION]
> Observer la géométrie au point de rencontre du galet et du câble dans la vue de côté. Traduire l’hypothèse de contact sans frottement en direction de réaction.

#### Solution

Dans le plan du dessin, le galet roule sur le câble porteur avec un **contact ponctuel, modélisé sans frottement**. La réaction est donc **normale à la tangente commune au contact**. Ramenée au point $A$, sa résultante $\vec F_A$ est perpendiculaire à la pente et dirigée **du câble vers les galets**, vers le haut selon $y_1$.

### QA.6

> [!INDICATION]
> Dans le triangle des forces, repérer l’hypoténuse et le côté adjacent à l’angle de 23°. On peut aussi projeter le poids sur la normale à la pente.

#### Solution

En projetant l’équilibre suivant la normale à la pente, la réaction des câbles porteurs équilibre la composante normale du poids. La force du câble tracteur est tangentielle à la pente.

$$
F_A=P\cos\alpha
$$

Pour le poids de 67 000 N imposé à la construction et l’angle de 23°, on obtient la valeur suivante.

$$
\boxed{F_A\approx61\,674\ \mathrm{N}}
$$

> [!METHODE]
> Quand la pente est horizontale, la réaction normale doit équilibrer l’intégralité du poids et l’effort tangentiel s’annule. Ce cas simple permet de retrouver quelle projection est en cosinus et laquelle est en sinus.

### QA.7

> [!INDICATION]
> Comparer la longueur de la flèche tracée sur le DRS1 à celle de l’étalon. Garder le même agrandissement pour les deux mesures.

#### Solution

Sur le DRS1, mesurer la flèche $\vec F_B$ et la flèche étalon avec la même échelle. Si leurs longueurs sont $\ell_B$ et $\ell_{\text{étalon}}$, la force s’obtient par proportionnalité.

$$
F_B=67\,000\ \mathrm{N}\,\frac{\ell_B}{\ell_{\text{étalon}}}
$$

La flèche $\vec F_B$ représente environ 0,39 fois la flèche étalon, soit **environ 26 000 N par lecture graphique**. La projection du poids suivant la pente, $67\,000\sin(23^\circ)$ en newtons, donne environ 26 200 N et confirme l’ordre de grandeur.

> [!METHODE]
> Une mesure graphique fournit une valeur approchée. Le rapport des deux longueurs élimine l’effet d’un changement d’échelle de l’impression. La trigonométrie offre un contrôle indépendant avec l’angle du modèle.

### QA.8

> [!INDICATION]
> Identifier le bras de levier de la force tangentielle exercée sur la poulie. Utiliser ensuite la liaison entre arbre moteur et poulie décrite dans l’énoncé.

#### Solution

La force du câble est tangentielle à la poulie motrice et son bras de levier est le rayon. L’arbre moteur étant en prise directe, le couple moteur a la même valeur que le couple de la poulie.

$$
C=F_B\,\frac{D}{2}
$$

La force de 26 000 N, appliquée à un rayon de 2,275 m, donne le couple suivant.

$$
\boxed{C=59\,150\ \mathrm{N\,m}}
$$

### QA.9

> [!INDICATION]
> Projeter la pesanteur sur la direction du déplacement. Étudier séparément le signe de cette projection quand la cabine monte ou descend.

> [!INDICATION]
> Une fois le sens du couple déterminé, relier sa valeur absolue à l’angle de la portée.

#### Solution

Le couple associé à une cabine dépend de la **pente de la portée qu’elle emprunte**. À vitesse constante, sa valeur absolue est proportionnelle à la composante tangentielle du poids.

$$
|C|=R\,P\,|\sin\alpha|
$$

En montée, la pesanteur s’oppose au déplacement et le couple à fournir est **moteur**. En descente, la pesanteur favorise le déplacement et le couple d’équilibrage est **de retenue**. Dans les deux cas, plus la pente est forte, plus le couple est élevé en valeur absolue. La contribution est nulle sur une portée horizontale dans le modèle sans frottement.

> [!METHODE]
> Pour fixer les signes, orienter la tangente dans le sens de déplacement de la cabine. L’équilibre impose que l’action du câble s’oppose à la projection du poids. La puissance associée au couple moteur devient négative lorsque le moteur doit retenir la cabine.

### QA.10

> [!INDICATION]
> Considérer deux cabines placées dans des situations où leurs poids agissent en sens opposés par rapport à l’entraînement de la boucle. En déduire comment répartir les cabines.

#### Solution

Les cabines qui descendent contribuent à entraîner le câble en mouvement alors que les cabines qui montent le freinent. **Répartir les cabines sur les deux brins et sur les différentes portées permet de compenser une partie des couples dus au poids et de réduire l’effort demandé au moteur.**

## Partie B — Comment dimensionner le câble tracteur d’un téléphérique urbain ?

Le dimensionnement en traction combine une condition de résistance et une vérification de déformation. Le coefficient de sécurité fixe une contrainte admissible à partir de la résistance du matériau. En élasticité linéaire, le module de Young relie la contrainte à l’allongement relatif.

### QB.1

> [!INDICATION]
> Identifier dans le DTS2 la matière des éléments supposés reprendre l’effort. Chercher sa résistance dans le DTS1 puis lui appliquer le coefficient de sécurité.

#### Solution

Dans le modèle initial de l’énoncé, seuls les torons, en acier hautes caractéristiques d’après le DTS2, reprennent l’effort de traction. Le DTS1 donne pour cet acier une résistance de référence de 1 770 MPa. On la divise par le coefficient de sécurité imposé.

$$
\sigma_{\mathrm{adm}}=\frac{R_e}{C_s}
$$

$$
\boxed{\sigma_{\mathrm{adm}}=354\ \mathrm{MPa}}
$$

### QB.2

> [!INDICATION]
> Écrire la contrainte de traction en fonction de l’effort normal et de la section. La section limite correspond au cas où la contrainte atteint la valeur admissible.

#### Solution

La contrainte normale est l’effort normal divisé par la section totale résistante des six torons.

$$
S_{\min}=\frac{F_{\max}}{\sigma_{\mathrm{adm}}}
$$

Avec la force de 320 000 N et la contrainte admissible de 354 N·mm⁻², on trouve la section minimale suivante.

$$
\boxed{S_{\min}\approx904\ \mathrm{mm^2}}
$$

> [!METHODE]
> Un mégapascal vaut un newton par millimètre carré. Avec un effort en newtons et une contrainte en mégapascals, la division donne directement une section en millimètres carrés.

### QB.3

> [!INDICATION]
> Filtrer le tableau d’abord sur la section résistante, puis classer les références encore possibles par masse linéique.

#### Solution

Les quatre références de 654 à 837 mm² ont une section insuffisante. Les trois autres satisfont le seuil. Le modèle de 922 mm² est le plus léger des trois, avec une masse linéique de 8,29 kg·m⁻¹. Le câble retenu est donc **6x31WSRx48**, de diamètre 48 mm.

> [!METHODE]
> Avec une longueur de câble identique pour toutes les références, minimiser la masse linéique revient à minimiser la masse totale. Appliquer ce classement une fois la conformité de la section vérifiée.

### QB.4

> [!INDICATION]
> Isoler la déformation élastique relative dans la relation fournie. Exprimer la contrainte et le module de Young dans la même unité.

#### Solution

La relation de comportement élastique donne l’allongement relatif.

$$
\varepsilon=\frac{\sigma}{E}
$$

On prend 170 MPa pour la contrainte et 115 000 MPa pour le module de Young équivalent.

$$
\boxed{\varepsilon\approx1{,}48\times10^{-3}}
$$

L’allongement relatif est sans dimension et représente **environ 0,148 %**.

> [!PIEGE]
> Le module de 115 GPa représente ici le comportement équivalent du câble assemblé. Pour effectuer le calcul avec une contrainte en MPa, multiplier la valeur du module par 1 000.

### QB.5

> [!INDICATION]
> Reconstituer l’allongement en utilisant la longueur totale de la boucle et la déformation relative.

#### Solution

La longueur initiale de la boucle est de 6 000 m. L’allongement total vaut le produit de cette longueur par la déformation relative calculée à la question précédente.

$$
\Delta L=\varepsilon L_0
$$

$$
\boxed{\Delta L\approx8{,}87\ \mathrm{m}}
$$

### QB.6

> [!INDICATION]
> Repérer les deux brins dont la longueur varie quand la poulie se déplace. Comparer l’allongement à la compensation maximale du dispositif.

#### Solution

La poulie déplaçable agit sur deux brins, ce qui permet de reprendre 16 m d’allongement avec une course de 8 m. L’allongement trouvé est inférieur à cette capacité. Il correspond à la course suivante.

$$
x=\frac{\Delta L}{2}
$$

L’allongement calculé avant arrondi donne une course nécessaire **d’environ 4,43 m**, inférieure aux 8 m disponibles. **La course de la poulie est suffisante.**

> [!METHODE]
> Lorsque la poulie se déplace d’une distance donnée, cette distance est reprise sur chacun des deux brins. L’allongement compensé vaut donc le double de la course de la poulie dans le montage du sujet.

### QB.7

> [!INDICATION]
> Suivre les deux traits de rappel sur l’image du DTS5 pour associer chaque valeur à son matériau. Interpréter les exposants de la notation scientifique.

#### Solution

Les repères du DTS5 pour la simulation à 320 000 N donnent les valeurs suivantes de la contrainte équivalente (von Mises).

- **Torons en acier** (repère dans un toron) — $3{,}50\times10^2\ \mathrm{MPa}$, soit **350 MPa**.
- **Âme en polycarbonate** (repère au centre) — $1{,}302\times10^0\ \mathrm{MPa}$, soit **1,302 MPa**.

### QB.8

> [!INDICATION]
> Relever la résistance de référence du matériau de l’âme et la rapporter à la contrainte relevée dans la simulation.

#### Solution

Le DTS1 donne 72 MPa pour la résistance de référence du polycarbonate. Le coefficient de sécurité de l’âme s’obtient en la divisant par la contrainte relevée sur le DTS5.

$$
C_{s,\text{âme}}=\frac{R_{e,\mathrm{PC}}}{\sigma_{\text{âme}}}
$$

Le quotient de 72 MPa par 1,302 MPa donne **un coefficient d’environ 55,3**, supérieur à 5.

> [!METHODE]
> Une autre vérification consiste à diviser la résistance de référence du polycarbonate par 5. On obtient une contrainte admissible de 14,4 MPa, à comparer à la contrainte calculée par la simulation dans l’âme.

### QB.9

> [!INDICATION]
> Rassembler les résultats sur la section, la masse, la sécurité des deux matériaux et la course de compensation. Donner une justification pour chaque critère.

#### Solution

Le **6x31WSRx48** est le plus léger des câbles proposés répondant au dimensionnement des torons. Sous la charge simulée, la contrainte relevée dans les torons, 350 MPa, reste inférieure aux 354 MPa admissibles. Le coefficient de sécurité de l’âme dépasse également 5. L’allongement étudié de 8,87 m est compensable par le chariot tendeur. **Le choix du câble satisfait donc les critères de résistance, de masse et de compensation de l’allongement étudiés.** L’âme et le remplissage inter-torons en polycarbonate limitent aussi les vibrations et le bruit selon le DTS2.

> [!METHODE]
> Le calcul de section de départ attribue l’effort aux six torons. La simulation permet ensuite de contrôler les contraintes relevées séparément dans le métal et dans le polymère. Le calcul d’allongement répond à un troisième critère, la capacité de retension.

## Partie C — Comment accélérer progressivement un véhicule à l’arrêt en gare pour atteindre la vitesse du câble tracteur ?

Sur un étage poulies-courroie, la courroie impose la même vitesse périphérique aux deux poulies dans le modèle sans glissement. Les rapports de vitesse des étages successifs se multiplient. La vitesse tangentielle du dernier pneu fixe celle que peut atteindre le véhicule.

### QC.1

> [!INDICATION]
> Suivre le mouvement depuis le moteur du premier pneu. Le DTS4 décrit le mécanisme qui transmet la rotation aux pneus suivants.

#### Solution

Un moteur entraîne le premier pneu du lanceur. De pneu en pneu, le mouvement de rotation est transmis par **des ensembles de poulies et courroies**. La différence de rayons entre poulie menante et poulie menée augmente la vitesse de rotation à chaque étage.

### QC.2

> [!INDICATION]
> Écrire la vitesse tangentielle de la courroie sur chacune des deux poulies. Identifier le quotient qui représente la vitesse de sortie divisée par la vitesse d’entrée.

#### Solution

Sans glissement, les vitesses tangentielles au contact de la courroie sont égales.

$$
\omega_{\mathrm{menante}}R_{\mathrm{menante}}=\omega_{\text{menée}}R_{\text{menée}}
$$

Le rapport de la vitesse de sortie à la vitesse d’entrée est donc le rapport des rayons menant et mené.

$$
r=\frac{R_{\mathrm{menante}}}{R_{\text{menée}}}
$$

En divisant 0,18 m par 0,15 m, on obtient **un rapport d’amplification de 1,2**.

> [!METHODE]
> À vitesse périphérique identique, la plus petite poulie a la plus grande vitesse angulaire. Ce raisonnement donne un contrôle immédiat du sens du rapport de transmission.

### QC.3

> [!INDICATION]
> Exprimer la vitesse tangentielle du pneu en fonction de sa vitesse angulaire et de la distance du point de contact à son axe.

#### Solution

La vitesse du véhicule est celle de la périphérie du pneu au contact avec la traverse.

$$
\boxed{V_{\text{véhicule}}=R_{\mathrm{pneu}}\,\omega_{\mathrm{pneu}}}
$$

Le rayon du pneu vaut 0,20 m d’après le DTS4.

### QC.4

> [!INDICATION]
> Isoler la vitesse angulaire dans la relation de la QC.3, puis utiliser le rayon du pneu indiqué dans le DTS4.

#### Solution

La relation précédente donne la vitesse angulaire à atteindre au dernier pneu.

$$
\omega_{\mathrm{pneu}}=\frac{V_{\text{véhicule}}}{R_{\mathrm{pneu}}}
$$

En divisant 7,5 m·s⁻¹ par 0,20 m, on obtient la valeur suivante.

$$
\boxed{\omega_{\mathrm{pneu}}=37{,}5\ \mathrm{rad\,s^{-1}}}
$$

### QC.5

> [!INDICATION]
> Compter les transmissions entre le premier et le dernier pneu de chaque lanceur. Reconnaître pourquoi une puissance intervient dans la formule.

> [!INDICATION]
> Partir de la vitesse angulaire de sortie calculée à la QC.4. Remonter à la vitesse d’entrée avec le rapport total.

#### Solution

Pour $n$ pneus, les $n-1$ rapports successifs se multiplient.

$$
r_n=1{,}2^{n-1}
$$

La vitesse angulaire minimale du premier pneu s’obtient en divisant la vitesse angulaire à atteindre au dernier par le rapport total.

$$
\omega_{1,\min}=\frac{\omega_{\mathrm{dernier}}}{r_n}
$$

- **15 pneus.** Le rapport $1{,}2^{14}$ vaut **environ 12,84**. Le premier pneu doit tourner à **au moins 2,92 rad·s⁻¹** à l’arrondi près.
- **20 pneus.** Le rapport $1{,}2^{19}$ vaut **environ 31,95**. Le premier pneu doit tourner à **au moins 1,17 rad·s⁻¹** à l’arrondi près.

> [!PIEGE]
> L’argument de l’exposant compte les intervalles de transmission entre les pneus. Par exemple, trois pneus reliés successivement comportent deux étages entre le premier et le dernier.

### QC.6

> [!INDICATION]
> Convertir la vitesse maximale du moteur et les vitesses minimales demandées dans une unité commune. Vérifier quelle composition laisse une plage de réglage possible.

#### Solution

Le moteur du premier pneu peut tourner à 20 tr·min⁻¹ au maximum. Avec $N_{\max}$ en tours par minute, sa vitesse angulaire maximale s’écrit comme suit.

$$
\omega_{\max}=\frac{2\pi N_{\max}}{60}
$$

À 20 tr·min⁻¹, on obtient **2,09 rad·s⁻¹**. Le lanceur à 15 pneus demande au moins 2,92 rad·s⁻¹ et dépasse cette limite. Le lanceur à 20 pneus demande au moins 1,17 rad·s⁻¹ et reste dans la plage du moteur. **Il faut retenir le lanceur à 20 pneus** pour atteindre 7,5 m·s⁻¹.

> [!METHODE]
> On peut effectuer la comparaison en tours par minute. Les deux vitesses minimales d’entrée valent alors environ 27,9 tr·min⁻¹ et 11,2 tr·min⁻¹. Utiliser le facteur de conversion de façon cohérente pour les deux valeurs.

## Bilan

- **Comparer un service à ses exigences.** Identifier la grandeur et son unité avant de chercher la valeur. Pour le débit, la résolution d’une image et l’accessibilité, il faut mettre en regard la valeur du projet et le critère indiqué dans le document technique.
- **Remonter une chaîne d’énergie.** Calculer la vitesse angulaire à partir de la vitesse du câble, appliquer le couple pour obtenir la puissance mécanique, diviser par le rendement pour retrouver la puissance absorbée, puis multiplier par la durée. Les calculs de Q2.5 à Q2.9 se transposent à tout entraînement tournant.
- **Passer d’une règle de fonctionnement à un tableau.** En Q5.3 et Q5.4, regrouper les cas par mode, puis traiter la présence ou l’absence de passagers. Vérifier que les branches de l’algorigramme reproduisent les sorties de la table.
- **Isoler puis projeter.** Dans la partie A, le repère tangent-normal à la pente rend explicite la part du poids reprise par les câbles porteurs et la part qui sollicite le câble tracteur. Identifier ensuite le sens du couple selon la direction de déplacement.
- **Dimensionner sous plusieurs contraintes.** Pour le câble, vérifier la section résistante avant de comparer les masses. Contrôler ensuite l’allongement, la course et la sécurité de chaque matériau. Pour le lanceur, partir de la vitesse à atteindre en sortie et retrouver la demande au moteur en traversant la chaîne de rapports à rebours.

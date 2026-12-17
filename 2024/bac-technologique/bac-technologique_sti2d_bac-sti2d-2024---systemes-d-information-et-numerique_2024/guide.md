# Bac technologique STI2D — Bac STI2D 2024 - Systèmes d'Information et Numérique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c934b49f69f574076a404cc893bdef371b298258#diff-5a3a3d191bb4567ac1e830854f53964a39238b75f1763f47fa90d72832c0daf0) |

## Présentation du sujet

Le 20 juin 2024, l’épreuve d’ingénierie, innovation et développement durable de STI2D étudie **Téléo, le téléphérique urbain de Toulouse**, et son fonctionnement entre l’Université Paul Sabatier (UPS), le CHU de Rangueil et l’Oncopole (ONC). Les deux parties sont indépendantes et se traitent sur des copies séparées. Tous les documents réponses sont à rendre.

- **Partie commune, Q1.1 à Q5.5** (12 points, 2 h 30 indicatives). On compare les modes de transport puis on étudie la chaîne d’énergie, l’accès au parking, l’identification par caméra et la ventilation. Les outils principaux sont la lecture de diagrammes, les calculs d’énergie, la trigonométrie et la logique combinatoire.
- **Partie spécifique SIN, QA.1 à QD.1** (8 points, 1 h 30 indicative). On suit les informations du réseau fixe à la cabine, puis vers un éclairage commandé par KNX. On termine par une chaîne d’acquisition et une commande du ventilateur du coffret par Arduino.

Les calculs sont le plus souvent courts. La difficulté tient au choix du bon document et de la bonne valeur de référence. Sur les quatre heures, suivre les durées indicatives aide à garder du temps pour le chronogramme, le câblage et la relecture des documents réponses. Les applications directes de Q1.3 et Q2.5 à Q2.9, ainsi que les lectures de trame en QA.1 et QA.2, sont abordables une fois leurs données repérées.

## Partie commune

Sur Téléo, deux câbles porteurs supportent les cabines et un câble tracteur les met en mouvement.

## Partie 1 — Le téléphérique de Toulouse Téléo est-il une solution de mobilité urbaine durable et environnementale ?

Le DT1 décrit les performances visées. Les DT2 à DT5 donnent les éléments de comparaison entre modes de transport et entre types de télécabines.

**Rappel de cours.** Un écart entre deux parts se mesure en points de pourcentage. Un rapport d’émissions se calcule avec des facteurs exprimés dans la même unité, par exemple en grammes de CO₂ par passager et par kilomètre.

### Q1.1

> [!INDICATION]
> Repérer le plus grand secteur en 2019, puis suivre les deux catégories demandées d’un disque à l’autre.

#### Solution

D’après le DT2, **la voiture reste le mode de transport majoritaire** en France métropolitaine en 2019, avec 63 % des déplacements. Entre 2008 et 2019, sa part passe de 65 % à 63 %, soit **−2 points de pourcentage**, et celle des transports en commun passe de 8 % à 9 %, soit **+1 point**.

### Q1.2

> [!INDICATION]
> Chercher dans le DT1 le bloc de performance lié au débit. Relever aussi les conditions de vitesse et de distance qui figurent dans ce bloc.

> [!INDICATION]
> Dans le DT3, comparer la longueur atteignable par chaque technologie, puis vérifier les autres critères pour celle qui convient.

#### Solution

Le besoin de performance « Permettre un débit » du DT1 fixe **1 500 personnes par heure et par sens**, avec la possibilité de passer à **2 000 personnes par heure et par sens** par ajout de cabines. Il prévoit une vitesse maximale de **7,5 m·s⁻¹** sur les **3 km** entre UPS et Oncopole.

La typologie **tricâble 3S** du DT3 permet jusqu’à 4 500 voyageurs par heure et par sens, des cabines de 35 places au plus, une vitesse maximale de 7,5 m·s⁻¹ et une longueur allant jusqu’à 3 000 m. Elle accepte donc aussi la capacité de 34 personnes par cabine indiquée au DT1. Parmi les typologies comparées, seule la 3S atteint la longueur recherchée.

> [!METHODE]
> Pour justifier un choix technique, repérer le critère qui élimine les autres possibilités, puis montrer que la solution retenue satisfait les contraintes restantes.

### Q1.3

> [!INDICATION]
> Convertir la distance en mètres, puis calculer le temps de déplacement avec la vitesse donnée.

> [!INDICATION]
> Ajouter la durée d’arrêt au CHU avant de convertir en minutes. Calculer ensuite les deux écarts de durée.

#### Solution

Avec un seul arrêt de 20 s au CHU, la durée du trajet s’écrit

$$t=\frac{d}{v}+t_{\text{arrêt}}$$

$$t=\left(\frac{3\,000}{7{,}5}+20\right)\ \mathrm{s}$$

**Le trajet dure 420 s, soit 7 min.** Le gain est de **7 min en temps normal** par rapport aux 14 min en voiture, et de **21 min en heure de pointe** par rapport aux 28 min en voiture.

### Q1.4

> [!INDICATION]
> Lire les facteurs d’émission de la voiture et du téléphérique sur le DT4 dans l’ordre du rapport demandé. Retrouver le facteur annoncé au DT5.

#### Solution

Le DT4 donne 300 g de CO₂ par kilomètre et par passager pour la voiture et 10 g pour le téléphérique. En divisant les deux émissions rapportées à la même unité, on obtient

$$R=\frac{e_{\text{voiture}}}{e_{\text{téléphérique}}}$$

$$R=\frac{300}{10}$$

$$\boxed{R=30}$$

Dans ce comparatif, les émissions du téléphérique représentent **un trentième de celles de la voiture par kilomètre et par passager**. Le facteur 30 concorde avec celui annoncé par Tisséo au DT5.

> [!PIEGE]
> Le DT4 compare des émissions par kilomètre et par passager. Pour comparer les émissions sur deux parcours entiers de longueurs différentes, il faudrait aussi multiplier chaque facteur par la distance de son propre parcours.

### Q1.5

> [!INDICATION]
> Associer un résultat sur le service aux voyageurs et un résultat sur les émissions. Rattacher ces résultats à l’axe desservi.

#### Solution

Téléo assure une liaison directe de 3 km entre UPS et l’Oncopole, dessert le CHU et offre une alternative à la voiture sur un axe encombré. Le trajet étudié économise **7 à 21 min**. D’après le comparatif du DT4, son facteur d’émission de CO₂ par passager-kilomètre est **30 fois plus faible** que celui de la voiture. Le report de trajets de la voiture vers le téléphérique présente donc un intérêt pour la mobilité et les émissions.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

L’étude compare d’abord deux architectures d’entraînement avec le DR1. Elle s’appuie ensuite sur le graphe de vitesse et le bilan journalier du système retenu.

**Rappel de cours.** Dans une chaîne en série, la puissance de sortie d’un composant devient la puissance d’entrée du suivant. Le rendement est le quotient de la puissance utile par la puissance absorbée. En rotation, la puissance mécanique est le produit du couple par la vitesse angulaire. Une puissance en kW multipliée par une durée en heures donne une énergie en kWh.

### Q2.1

> [!INDICATION]
> Sur le DT6, suivre le câble tracteur dans le système principal et distinguer les poulies entraînées par un moteur de celle qui guide le câble.

#### Solution

Le DT6 indique **deux moteurs** M1 et M2. Le câble tracteur touche **trois poulies** dans le système d’entraînement principal. Les poulies 1 et 2 peuvent être motrices. La troisième est une poulie de déviation.

### Q2.2

> [!INDICATION]
> Identifier la grandeur que chaque bloc reçoit et celle qu’il transmet. Le variateur agit sur une alimentation et le réducteur sur une rotation.

#### Solution

Les quatre cartouches du DR1, de gauche à droite, sont à compléter ainsi.

| Nature du flux | Système 1 | Système 2 |
|---|---|---|
| Énergie électrique | Entrée du variateur | Entrée du variateur |
| Énergie électrique modulée | Du variateur au moteur asynchrone | Du variateur au moteur brushless |
| Énergie mécanique de rotation | Du moteur asynchrone au réducteur | |
| Énergie mécanique de rotation adaptée | Du réducteur vers la poulie motrice | Du moteur brushless vers la poulie motrice |

### Q2.3

> [!INDICATION]
> Suivre chaque trajet de l’énergie dans le DR1 et relever les rendements rencontrés.

> [!INDICATION]
> Combiner les rendements en série, puis comparer les deux puissances absorbées à puissance utile égale.

#### Solution

Les rendements des éléments en série se multiplient. D’après les valeurs du DR1,

$$r_1=\eta_{\mathrm{variateur}}\eta_{\mathrm{asynchrone}}\eta_{\text{réducteur}}$$

$$r_1=0{,}97\times0{,}96\times0{,}92$$

$$\boxed{r_1\simeq85{,}67\,\%}$$

$$r_2=\eta_{\mathrm{variateur}}\eta_{\mathrm{brushless}}$$

$$r_2=0{,}97\times0{,}95$$

$$\boxed{r_2=92{,}15\,\%}$$

À puissance mécanique utile égale, **le système 2 en prise directe consomme moins d’électricité** car son rendement est supérieur.

> [!PIEGE]
> Pour la comparaison des deux architectures, utiliser les valeurs de chaque bloc du DR1. La valeur de rendement indiquée après Q2.6 est une donnée de l’étude qui suit.

### Q2.4

> [!INDICATION]
> Sur le graphe de la vitesse 2, lire une ordonnée sur le palier et une abscisse à l’arrivée à l’Oncopole.

> [!INDICATION]
> Convertir le temps en voiture dans l’unité du DR3, puis renseigner le signe de comparaison.

#### Solution

Sur le graphe « Vitesse 2 » du DT7, le palier se lit à **6,8 m·s⁻¹** et le retour à vitesse nulle à l’Oncopole vers **500 s**. En voiture, 14 min correspondent à 840 s. Le DR3 se complète ainsi.

| Grandeur | Vitesse 1 | Vitesse 2 |
|---|---:|---:|
| Vitesse maximale | 6 m·s⁻¹ | 6,8 m·s⁻¹ |
| Durée UPS–Oncopole | 560 s | ≈ 500 s |
| Comparaison avec 840 s en voiture | < | < |

> [!METHODE]
> Un temps de parcours lu sur un graphe vitesse–temps se mesure entre les deux repères de gare. La durée d’arrêt et les phases de variation de vitesse sont déjà incluses dans cette lecture.

### Q2.5

> [!INDICATION]
> Relier la vitesse du câble à celle du bord de la poulie. La distance à l’axe à utiliser est son rayon.

#### Solution

Sans glissement du câble sur la poulie, la vitesse du câble est celle d’un point de sa périphérie. Avec le diamètre $D$ et la vitesse $v_2$,

$$\omega_2=\frac{2v_2}{D}$$

$$\omega_2=\frac{2\times6{,}8}{4{,}55}\ \mathrm{rad\cdot s^{-1}}$$

$$\boxed{\omega_2\simeq2{,}99\ \mathrm{rad\cdot s^{-1}}}$$

### Q2.6

> [!INDICATION]
> Multiplier le couple par la vitesse angulaire calculée à la question précédente. Garder les chiffres de calcul de la vitesse jusqu’à l’arrondi final.

#### Solution

En prise directe, la puissance mécanique fournie à la poulie est le produit du couple $C$ par la vitesse angulaire.

$$P_2=C\,\omega_2$$

$$P_2=307\,\frac{2\times6{,}8}{4{,}55}\ \mathrm{kW}$$

On retrouve **917,6 kW** en arrondissant au dixième.

> [!METHODE]
> Un couple en kN·m multiplié par une vitesse en rad·s⁻¹ donne directement une puissance en kW. Le kilo est déjà porté par l’unité du couple.

### Q2.7

> [!INDICATION]
> Écrire le rendement sous la forme puissance délivrée divisée par puissance absorbée. Isoler la grandeur demandée.

#### Solution

Le rendement global variateur–moteur de 95 % donné pour cette étude relie la puissance utile à la puissance électrique absorbée.

$$P_{a2}=\frac{P_2}{\eta}$$

$$P_{a2}=\frac{917{,}6}{0{,}95}\ \mathrm{kW}$$

$$\boxed{P_{a2}\simeq965{,}9\ \mathrm{kW}}$$

> [!PIEGE]
> Avec des pertes, la puissance électrique à l’entrée est supérieure à la puissance mécanique fournie. Vérifier dans ce sens le résultat de l’application numérique.

### Q2.8

> [!INDICATION]
> Pour cette plage horaire, multiplier la puissance absorbée par le temps de fonctionnement quotidien exprimé dans l’unité qui conduit au kWh.

#### Solution

Pour la vitesse 2, la puissance électrique est consommée pendant deux heures par jour.

$$E_2=P_{a2}\,t_2$$

$$E_2\simeq965{,}9\times2\ \mathrm{kWh}$$

$$\boxed{E_2\simeq1\,931{,}8\ \mathrm{kWh}}$$

### Q2.9

> [!INDICATION]
> Calculer la différence entre les deux bilans journaliers donnés juste avant la question. Appliquer le tarif TTC à cette quantité d’énergie.

#### Solution

On multiplie l’écart entre les deux consommations journalières données par le prix unitaire $p$.

$$G=(E_{\text{vitesse maximale}}-E_{\text{deux vitesses}})\,p$$

$$G=(19\,200-15\,569)\times0{,}075\ \text{euros}$$

**L’économie est de 272,33 € par jour**, arrondie au centime, pour 3 631 kWh économisés.

> [!METHODE]
> Garder le tarif complet dans le calcul et arrondir le montant final au centime.

### Q2.10

> [!INDICATION]
> Associer les deux choix techniques à leur effet sur la puissance absorbée. Appuyer la conclusion sur les durées et sur la consommation journalière.

#### Solution

La prise directe améliore le rendement en supprimant les pertes du réducteur. À couple constant, ralentir les cabines diminue la vitesse de la poulie et la puissance nécessaire. L’exploitation retient **6 m·s⁻¹ en heures normales** et **6,8 m·s⁻¹ en heures de pointe**. Les durées correspondantes, environ 9 min 20 s et 8 min 20 s, restent inférieures aux 14 min en voiture et satisfont les objectifs respectifs du DT1, inférieurs à 12 min et à 10 min. **La modulation réduit la consommation quotidienne de 3 631 kWh dans le bilan fourni.**

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

Le plan du parking et le profil longitudinal répondent à deux questions distinctes. Vérifier les conditions de stationnement, puis calculer la pente de la rampe d’accès.

**Rappel de cours.** Le dévers est la pente transversale. La pente longitudinale d’une rampe s’obtient en divisant la dénivellation par la distance horizontale, exprimées dans la même unité.

### Q3.1

> [!INDICATION]
> Pour chaque ligne du DR4, chercher une preuve au DT8. Les places adaptées se comptent à partir des pictogrammes, puis se repèrent par rapport à l’accès piéton.

> [!INDICATION]
> Calculer le nombre de places exigé et comparer séparément le dévers, la largeur et la longueur à leurs seuils.

#### Solution

Les rubriques à compléter dans le DR4 se vérifient sur le plan du DT8.

| Exigence | Conforme | Justification |
|---|:---:|---|
| Situation | Oui | Les places adaptées sont implantées du côté de l’accès piéton à la gare, près de l’entrée. |
| Nombre | Oui | Le plan montre deux rangées de cinq places adaptées. Les 10 places représentent 2 % des 500 places du parking. |
| Dévers | Oui | Le dévers maximal de 1,75 % est inférieur à 2 %. |
| Largeur | Oui | La largeur de 3,30 m atteint le minimum de 3,30 m. |
| Longueur | Oui | La longueur de 5 m atteint le minimum de 5 m. |
| Atteinte et usage | Oui | Les bornes basses d’accès sont équipées d’interphones vidéo permettant de visualiser le conducteur. |

> [!METHODE]
> Le plan distingue le parking de 500 places de l’arrêt minute de 27 places. Pour vérifier le quota du parking, prendre son effectif et les pictogrammes situés à l’intérieur du parc.

### Q3.2

> [!INDICATION]
> Repérer les altitudes du tablier aux profils extrêmes, puis relever les cotes horizontales comprises entre ces deux profils.

> [!INDICATION]
> L’axe vertical et les cotes de longueur utilisent deux unités. Convertir avant de faire le quotient.

#### Solution

Le DT9 donne les altitudes des profils 1N et 6N, en mètres.

$$H=(145{,}649-144{,}414)\ \mathrm{m}$$

$$H=1{,}235\ \mathrm{m}$$

La distance horizontale est la somme des cotes entre ces profils, données en millimètres.

$$L=(7\,310+4\,700+7\,680+4\,700+7\,680)\ \mathrm{mm}$$

$$L=32{,}070\ \mathrm{m}$$

Pour la pente moyenne exprimée en pourcentage,

$$p=\frac{H}{L}\times100\,\%$$

$$p=\frac{1{,}235}{32{,}070}\times100\,\%$$

$$\boxed{p\simeq3{,}85\,\%}$$

> [!PIEGE]
> Sur le DT9, les cotes à 142,000 m décrivent les appuis. Lire les altitudes portées au niveau du tablier pour déterminer la dénivellation suivie par les usagers.

### Q3.3

> [!INDICATION]
> Combiner le résultat du contrôle du parking et la comparaison de la pente calculée avec le seuil donné dans l’énoncé.

#### Solution

Les exigences du DR4 sont satisfaites et la pente de la rampe nord sur la section étudiée vaut environ 3,85 %, en dessous des 6 % autorisés par l’énoncé. **Le parking Oncopole, avec sa rampe nord, est conforme aux exigences d’accessibilité vérifiées.**

## Partie 4 — Comment identifier une personne à distance ?

Il faut d’abord adresser les caméras, puis vérifier qu’une caméra transmet assez de détails pour l’identification d’un visage.

**Rappel de cours.** En IPv4, le préfixe /p donne le nombre de bits de réseau parmi 32 bits. En géométrie, la tangente d’un angle aigu est le quotient du côté opposé par le côté adjacent. Lorsque le champ est symétrique autour de l’axe de la caméra, le demi-angle définit un triangle rectangle.

### Q4.1

> [!INDICATION]
> Appliquer le préfixe indiqué sur le DR2 à une adresse existante pour repérer la partie commune. Choisir ensuite quatre adresses libres.

#### Solution

Les quatre caméras du CHU doivent avoir des adresses d’hôte distinctes dans le sous-réseau 172.20.0.0/16. Une affectation possible, compatible avec les adresses déjà attribuées dans le DR2, est la suivante.

| Caméra | Adresse et préfixe |
|---|---|
| V_CHU01 | 172.20.0.31/16 |
| V_CHU02 | 172.20.0.32/16 |
| V_CHU03 | 172.20.0.33/16 |
| V_CHU04 | 172.20.0.34/16 |

### Q4.2

> [!INDICATION]
> Compter les bits disponibles pour les hôtes et le nombre de combinaisons qu’ils permettent.

> [!INDICATION]
> Réserver les adresses extrêmes avant de comparer aux besoins du site.

#### Solution

Le préfixe /16 laisse 16 bits pour les hôtes. Les adresses 172.20.0.0 et 172.20.255.255 sont réservées au réseau et à la diffusion.

$$N_{\text{hôtes}}=2^{16}-2$$

$$\boxed{N_{\text{hôtes}}=65\,534}$$

**Le masque /16 permet d’adresser les 280 caméras**, avec une marge pour les autres équipements indiqués.

> [!METHODE]
> La capacité d’un réseau IPv4 se calcule sur les bits d’hôte pris ensemble. Les deux derniers octets d’un /16 couvrent une seule plage d’hôtes, avec une seule adresse de réseau et une seule adresse de diffusion.

### Q4.3

> [!INDICATION]
> Partager l’angle de vision en deux à partir de l’axe de la caméra. Identifier le segment opposé à chaque demi-angle.

#### Solution

Dans la vue de dessus, la moitié du champ est un triangle rectangle de hauteur 6 m et d’angle au sommet de 35°. La tangente de cet angle est le rapport entre la demi-largeur et la distance aux portes.

$$L=2d\tan\!\left(\frac{\theta}{2}\right)$$

$$L=2\times6\tan(35^\circ)\ \mathrm{m}$$

$$\boxed{L\simeq8{,}4\ \mathrm{m}}$$

> [!PIEGE]
> Le trajet central de la caméra aux portes vaut 6 m. La demi-largeur se lit perpendiculairement à cet axe, au niveau des portes.

### Q4.4

> [!INDICATION]
> Employer la largeur indiquée dans cette question et la convertir en centimètres. Répartir cette longueur sur le nombre de colonnes de pixels.

#### Solution

Pour les 8,5 m de largeur donnés dans cette question, la largeur représentée par un pixel vaut

$$\ell_{\mathrm{pixel}}=\frac{L}{n_{\mathrm{pixels}}}$$

$$\ell_{\mathrm{pixel}}=\frac{850}{2\,688}\ \mathrm{cm}$$

$$\boxed{\ell_{\mathrm{pixel}}\simeq0{,}32\ \mathrm{cm}}$$

### Q4.5

> [!INDICATION]
> Repérer le libellé exact du besoin opérationnel dans le DT1 et chercher la colonne de même intitulé au DT10.

#### Solution

Le DT1 impose l’**identification des personnes dans de bonnes conditions**. La colonne correspondante du DT10 prescrit **au moins 40 pixels horizontaux sur la largeur du visage**.

### Q4.6

> [!INDICATION]
> Diviser la largeur du visage par la largeur de scène représentée par un pixel. Comparer au seuil trouvé à la question précédente.

#### Solution

On divise la largeur du visage par la largeur de scène représentée par un pixel.

$$n_{\mathrm{visage}}=\frac{\ell_{\mathrm{visage}}}{\ell_{\mathrm{pixel}}}$$

$$n_{\mathrm{visage}}=\frac{16}{0{,}32}$$

Le visage occupe **50 pixels horizontalement**, ce qui dépasse le seuil de 40 pixels. **L’exigence d’identification dans de bonnes conditions est satisfaite dans cette configuration.**

> [!METHODE]
> La largeur par pixel dépend de la distance à la scène. La validation obtenue s’applique à la position étudiée, à 6 m devant les portes de la cabine.

## Partie 5 — Comment assurer le confort thermique des passagers d’une cabine ?

La ventilation de la cabine se lit sur une vue de profil et par mode de fonctionnement. On traduit ensuite les consignes en commandes logiques, avant de comparer les résultats thermiques au DT1.

**Rappel de cours.** Une table de vérité fixe les sorties pour chaque combinaison d’entrées. Un algorigramme exprime la même décision sous forme de tests et d’actions. Ici, les bits B1 et B0 sélectionnent le mode et DP code la détection de passagers.

### Q5.1

> [!INDICATION]
> Lire le besoin relatif au confort thermique dans le DT1. Repérer la grandeur limitée et distinguer les deux modes.

#### Solution

Par temps chaud, le DT1 limite l’excès de température de l’intérieur sur l’extérieur à **2 °C en fonctionnement normal** et à **5 °C en arrêt prolongé**.

### Q5.2

> [!INDICATION]
> Distinguer sur le DT11 les grilles passives, les ventilateurs de pied et l’extracteur de toiture.

> [!INDICATION]
> Sur le DR5, utiliser les flèches déjà tracées pour repérer l’avant et l’arrière lorsque la cabine se déplace. Reprendre le sens de soufflage des ventilateurs indiqués au DT11.

#### Solution

En présence de passagers, les flèches du DR5 sont à orienter comme suit. Dans la vue du fonctionnement normal, la gauche correspond à l’avant de la cabine.

| Passage de l’air | Fonctionnement normal | Arrêt prolongé |
|---|---|---|
| Grilles hautes | Entrée à l’avant, sortie à l’arrière | Entrée à l’avant et à l’arrière |
| Grilles basses | Entrée à l’avant, sortie à l’arrière (flèches fournies) | Entrée à l’avant et à l’arrière (flèches fournies) |
| Ventilateurs bas VB | Entrée par les deux VB | Entrée par les deux VB |
| Extracteur en toiture VEX | À l’arrêt (croix sur VEX) | Sortie vers le haut |

> [!METHODE]
> Sur un même côté, une grille passive et un ventilateur peuvent avoir des sens différents. À l’arrière en marche, la grille basse évacue de l’air par effet du déplacement tandis que le VB souffle vers l’intérieur.

### Q5.3

> [!INDICATION]
> Pour chaque code de mode, examiner les deux valeurs de DP. Déduire les sorties à partir des descriptions de fonctionnement.

#### Solution

Les VB fonctionnent en mode extraction, ainsi qu’en mode normal ou arrêt prolongé si des passagers sont détectés. Le DR5 se complète ainsi.

| Mode | B1 | B0 | DP | VB | VEX |
|---|:---:|:---:|:---:|:---:|:---:|
| Normal | 0 | 0 | 0 | 0 | 0 |
| Normal | 0 | 0 | 1 | 1 | 0 |
| Arrêt prolongé | 0 | 1 | 0 | 0 | 0 |
| Arrêt prolongé | 0 | 1 | 1 | 1 | 1 |
| Extraction | 1 | 0 | 0 | 1 | 1 |
| Extraction | 1 | 0 | 1 | 1 | 1 |
| Parking | 1 | 1 | 0 | 0 | 0 |
| Parking | 1 | 1 | 1 | 0 | 0 |

### Q5.4

> [!INDICATION]
> Parcourir chaque branche de décision jusqu’aux cases d’action. Utiliser la même convention que dans la table de vérité pour traduire chaque sortie.

#### Solution

Les cases de l’algorigramme DR6 reçoivent les actions ci-dessous. En fonctionnement normal, les deux branches de présence rejoignent la case commune **arrêter VEX**.

| Branche | Action sur VB | Action sur VEX |
|---|---|---|
| Normal, passagers présents | Activer VB | Arrêter VEX |
| Normal, cabine vide | Arrêter VB | Arrêter VEX |
| Arrêt prolongé, passagers présents | Activer VB | Activer VEX |
| Arrêt prolongé, cabine vide | Arrêter VB | Arrêter VEX |
| Extraction | Activer VB | Activer VEX |
| Parking | Arrêter VB | Arrêter VEX |

### Q5.5

> [!INDICATION]
> Pour chaque essai, calculer l’excès de température par rapport à l’extérieur dans les deux modes.

> [!INDICATION]
> Comparer chaque écart à la limite de son mode, puis vérifier les deux critères ensemble.

#### Solution

Pour les quatre essais du DT11, la température extérieure est de 37,5 °C. On calcule l’écart en faisant

$$\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$$

| Test | Spoilers en place | Écart en fonctionnement normal (limite 2 °C) | Écart en arrêt prolongé (limite 5 °C) |
|---|---|---:|---:|
| 1 | Aucun | 1,0 °C | 6,5 °C |
| 2 | Arrière | 0,5 °C | 5,2 °C |
| 3 | Avant | 1,0 °C | 5,2 °C |
| 4 | Avant et arrière | 0,2 °C | 4,5 °C |

Tous les tests satisfont l’exigence en fonctionnement normal. **Seul le test 4, avec les deux spoilers en place, respecte également la limite en arrêt prolongé.**

> [!METHODE]
> Pour évaluer une solution soumise à plusieurs exigences, regarder d’abord celle qui est la plus discriminante dans les mesures, puis confirmer que la configuration restante satisfait chacune des autres.

## Partie enseignement spécifique — Systèmes d’information et numérique

La supervision doit communiquer avec les cabines en mouvement, piloter les équipements répartis sur le site et suivre le fonctionnement de l’alimentation embarquée.

## Partie A — Comment communiquer et maintenir la communication entre la cabine et le réseau informatique local tout le long du trajet ?

La capture du DRS1 sert à repérer les équipements qui échangent et le texte envoyé à l’écran. Le DTS3 et le graphe de débit permettent ensuite d’étudier la liaison radio pendant le trajet.

**Rappel de cours.** Une adresse MAC Ethernet s’écrit avec six octets en hexadécimal. Une adresse IPv4 utilise quatre octets, souvent affichés en notation décimale pointée. Un chiffre hexadécimal correspond à quatre bits. UPLINK et DOWNLINK sont définis du point de vue de la cabine, respectivement en émission et en réception.

### QA.1

> [!INDICATION]
> Utiliser les plages d’octets de l’exemple DTS1 pour délimiter les champs dans le DRS1.

> [!INDICATION]
> Pour l’IP, convertir chaque octet en décimal, puis rechercher l’équipement associé dans le schéma réseau.

#### Solution

Les positions des adresses sont déterminées par le format Ethernet et IPv4 du DTS1. Dans la capture du DRS1, entourer les groupes d’octets ci-dessous. Chaque octet de l’adresse IPv4 est converti séparément en décimal.

| Champ | Source | Destination |
|---|---|---|
| Octets de l’adresse MAC | 0x0006 à 0x000B | 0x0000 à 0x0005 |
| Adresse MAC | `c8:58:c0:9e:9d:eb` | `14:13:33:ee:b0:e1` |
| Octets de l’adresse IP | 0x001A à 0x001D | 0x001E à 0x0021 |
| Adresse IP en hexadécimal | `AC 14 0A 01` | `AC 14 65 05` |
| Adresse IPv4 en décimal | **172.20.10.1** | **172.20.101.5** |
| Équipement | Poste de supervision | Écran voyageurs de la cabine n° 1 |

> [!METHODE]
> Une position combine le début de ligne et le décalage de colonne, tous deux en hexadécimal. L’adresse IP de destination commence ainsi en colonne 0E de la ligne 0010, puis se poursuit sur la ligne suivante. Pour convertir un octet, multiplier le chiffre de gauche par 16 et ajouter celui de droite, comme dans le calcul $6\times16+5$ pour 0x65.

### QA.2

> [!INDICATION]
> Trouver la ligne et la colonne de l’octet de départ, puis lire les cases de gauche à droite jusqu’au terminateur.

> [!INDICATION]
> Utiliser le DTS2 octet par octet. La table comprend aussi les caractères de ponctuation.

#### Solution

Aux positions 0x0042 à 0x004B du DRS1, on lit la suite suivante, terminateur inclus.

```text
0x43 0x48 0x55 0x3E 0x31 0x33 0x3A 0x32 0x30 0x00
```

La conversion suivant le DTS2 donne **« CHU>13:20 »**. Le dernier octet marque la fin de la chaîne.

### QA.3

> [!INDICATION]
> Situer l’intervalle marqué sur le graphe entre les repères de la ligne. Regarder si le changement de débit est progressif ou brutal.

> [!INDICATION]
> Relier la puissance du signal à la distance jusqu’au point WiFi et à la règle de sélection donnée dans le DTS3.

#### Solution

Entre 442 et 463 s, sur le tronçon entre P3 et P2, le débit montant remonte brusquement d’un creux proche de 22 Mbit·s⁻¹ à environ 67 Mbit·s⁻¹. En s’éloignant du client WiFi de P3, la cabine en reçoit un signal de plus en plus faible. D’après le DTS3, **le saut de débit s’explique par la connexion au client WiFi de P2**, dont le signal devient plus puissant, lors du passage de la zone 8 à la zone 9.

### QA.4

> [!INDICATION]
> Parcourir les deux courbes dans leur totalité. Pour chaque courbe, projeter le point le plus bas et le plus haut sur l’axe vertical.

#### Solution

En lisant les ordonnées extrêmes des deux courbes sur l’ensemble du trajet, on obtient les débits ci-dessous.

| Sens | Minimum (Mbit·s⁻¹) | Maximum (Mbit·s⁻¹) |
|---|---:|---:|
| Montant (UPLINK) | ≈ 22 | ≈ 68 |
| Descendant (DOWNLINK) | ≈ 2 | ≈ 16 |

### QA.5

> [!INDICATION]
> Mettre les quatre valeurs utiles dans la même unité. Pour garantir la communication sur l’ensemble du trajet, choisir dans chaque sens le débit disponible le plus défavorable.

#### Solution

Le débit demandé au maximum par la cabine vaut 7 Mbit·s⁻¹ en émission et 0,200 Mbit·s⁻¹ en réception. Le débit disponible reste d’environ 22 Mbit·s⁻¹ ou plus en montée et 2 Mbit·s⁻¹ ou plus en descente. **Les minima mesurés dépassent les besoins maximaux dans les deux sens.** La capacité mesurée suffit donc à une cabine sur tout le trajet.

### QA.6

> [!INDICATION]
> Supposer que plusieurs cabines utilisent simultanément le même client WiFi. Additionner leurs besoins dans chaque sens.

> [!INDICATION]
> Calculer le nombre entier admissible en émission et en réception, puis retenir celui qui satisfait les deux contraintes.

#### Solution

À la sortie du CHU, on retient environ 22 Mbit·s⁻¹ en montée et 2 Mbit·s⁻¹ en descente. Si les cabines partagent la capacité et demandent chacune leur débit maximal, le nombre admissible est borné par les parties entières des deux quotients.

$$\frac{D_{\uparrow}}{d_{\uparrow}}\simeq\frac{22}{7}$$

$$\frac{D_{\downarrow}}{d_{\downarrow}}\simeq\frac{2}{0{,}200}$$

Le sens montant admet trois cabines, tandis que le sens descendant en admet environ dix. **Trois cabines peuvent donc se connecter simultanément** dans le modèle de débit du sujet. Le cas de deux cabines est couvert.

> [!METHODE]
> Le débit qui fixe la capacité du point d’accès dépend à la fois du débit disponible et du besoin de chaque cabine. Comparer les quotients par sens avant de conclure.

## Partie B — Comment piloter l’éclairage de la gare ONC depuis le poste de supervision situé à plusieurs kilomètres ?

Suivre le chemin de la commande depuis le poste de supervision jusqu’à l’éclairage du quai. À l’arrivée, le routeur IP/KNX assure la jonction entre le réseau Ethernet et le bus de terrain.

**Rappel de cours.** L’ordre de transmission indique quel bit arrive en premier. Pour écrire ensuite le nombre binaire, placer le bit de poids fort à gauche. Sur un schéma de commande, suivre le fil d’une sortie permet d’identifier la bobine du relais qu’elle alimente.

### QB.1

> [!INDICATION]
> Comparer la distance entre gares à la portée d’une liaison sur cuivre et à celle d’une liaison sur fibre dans le tableau du DTS4.

#### Solution

La liaison UPS–Oncopole mesure 3 km. Le DTS4 donne une portée inférieure à 100 m pour l’Ethernet sur cuivre et une portée inférieure à 5 km pour les solutions Gigabit Ethernet sur fibre indiquées. **Une liaison sur fibre de type 1000BASE-LX couvre les 3 km en un seul tronçon.** La fibre est intégrée à un câble porteur.

### QB.2

> [!INDICATION]
> Sur le DRS2, délimiter les huit cases de données qui suivent chaque START et utiliser le codage des états logiques du DTS5.

> [!INDICATION]
> Réécrire d’abord chaque octet avec le bit de poids fort à gauche. Suivre ensuite la séparation zone, ligne et participant donnée par le DRS2.

#### Solution

Sur le DRS2, une impulsion du bus code un 0 et le niveau de repos maintenu pendant un bit de données code un 1. Après chaque START, on lit huit bits de données, du bit de poids faible au bit de poids fort.

| Octet | Bits dans l’ordre de transmission (D0 à D7) | Écriture usuelle (D7 à D0) | Hexadécimal |
|---|---|---|---|
| 2 | `10101000` | `00010101` | **0x15** |
| 3 | `00011100` | `00111000` | **0x38** |

Dans l’octet 2, le quartet de poids fort donne la zone 1 et celui de poids faible la ligne 5. L’octet 3 donne le participant 56, car

$$(38)_{16}=3\times16+8$$

L’adresse physique de l’émetteur est **1.5.56**.

Chaque octet de l’adresse contient trois bits à 1. La parité paire du DTS5 exige donc `P = 1` pour chacun. Sur le DRS2, on lit bien `P = 1` pour l’octet 2, mais l’impulsion à la position de `P` pour l’octet 3 indique `0`. Le schéma de la page 26 confirme l’adresse lue pour le module à huit sorties.

> [!METHODE]
> Sous l’oscillogramme, inscrire `ST`, les huit bits de D0 à D7, puis `P` et `SP`. Pour la conversion en hexadécimal, relire uniquement les huit bits de données, de D7 à D0.

### QB.3

> [!INDICATION]
> Partir du libellé « quai public 2 » et remonter la connexion sur le DTS6 jusqu’à la sortie du module.

#### Solution

Sur le DTS6, la commande « éclairage quai public 2 » aboutit au relais **KM7**, dont la bobine est pilotée par la sortie **G** du module à huit sorties.

### QB.4

> [!INDICATION]
> Compter d’abord les participants qu’une zone peut contenir, puis étendre ce comptage à toutes les zones autorisées.

#### Solution

Le nombre maximal de participants est le produit du nombre de zones, du nombre de lignes par zone et du nombre de participants par ligne.

$$N_{\max}=n_{\mathrm{zones}}\,n_{\mathrm{lignes/zone}}\,n_{\mathrm{participants/ligne}}$$

$$N_{\max}=15\times15\times63$$

La capacité atteint **14 175 participants** et couvre donc les quelque 300 participants du site.

## Partie C — Comment optimiser la durée de vie des supercapacités embarquées dans la cabine ?

Les supercapacités alimentent les équipements de la cabine entre deux gares. Le ventilateur étudié ici est celui du coffret en toiture.

**Rappel de cours.** Un pont diviseur transforme une variation de résistance en variation de tension. Le convertisseur analogique-numérique (CAN) associe un code entier à la tension mesurée. Une commande à deux seuils demande de garder en mémoire l’état du ventilateur entre les seuils. Cet écart, appelé hystérésis, limite les commutations répétées autour d’une même température.

### QC.1

> [!INDICATION]
> Dans le DTS7, repérer la grandeur qui accompagne les deux valeurs de durée de vie. Lire ensuite la borne haute de sa plage d’utilisation.

#### Solution

La grandeur déterminante est **la température**, dont la valeur maximale d’utilisation est **+65 °C** d’après le DTS7. La durée de vie annoncée est de 10 ans à 25 °C et de 1 500 h à 65 °C.

### QC.2

> [!INDICATION]
> Reprendre la chaîne depuis la thermistance jusqu’au ventilateur. Repérer chaque bloc du DTS8 au changement de grandeur entre son entrée et sa sortie.

> [!INDICATION]
> Pour la nature de chaque signal, distinguer la grandeur physique continue, le nombre entier formé par le CAN et l’ordre binaire marche ou arrêt.

#### Solution

Les quatre blocs à renseigner sur le DRS3, après le capteur, sont **Adaptation**, **CAN**, **Traitement** et **Interface relais**, dans cet ordre. Le relais reçoit la commande et la tension d’alimentation $U_{\mathrm{BAT}}$, qu’il commute vers le ventilateur.

| Repère | Grandeur ou signal | Nature à indiquer |
|---|---|---|
| $T$ | Température du coffret | Analogique |
| $R_T$ | Résistance de la thermistance | Analogique |
| $U_T$ | Tension issue du pont diviseur | Analogique |
| $N$ | Entier fourni par le convertisseur | Numérique |
| CMD_VENT | Ordre marche ou arrêt, 1 ou 0 | Logique |
| $U_{\mathrm{VENT}}$ | Tension d’alimentation du ventilateur | Logique (tout ou rien) pour l’information marche/arrêt. Selon l’état du relais, la tension vaut 0 V ou $U_{\mathrm{BAT}}$. |

> [!METHODE]
> Dans la chaîne d’information, le traitement fournit une commande qui sélectionne l’état du relais. Le relais établit ou coupe le flux d’énergie électrique vers l’actionneur.

### QC.3

> [!INDICATION]
> Commencer au niveau indiqué par la flèche initiale du diagramme. À chaque trait pointillé du DRS4, regarder à la fois le seuil franchi et le sens du franchissement.

> [!INDICATION]
> Chercher la transition qui part de l’état où se trouve actuellement le ventilateur. Maintenir cet état tant que sa condition de sortie ne se réalise pas.

#### Solution

Le ventilateur part à l’**arrêt**. Il démarre au dépassement de 35 °C et s’arrête lorsque la température descend sous 25 °C. Entre les seuils, ainsi qu’à leur valeur exacte, l’état acquis se maintient.

Sur le DRS4, en comptant les six traits verticaux pointillés de gauche à droite, le tracé reste à **ARRÊT** jusqu’au **2ᵉ** trait, passe à **MARCHE** jusqu’au **4ᵉ**, revient à **ARRÊT** jusqu’au **6ᵉ**, puis reste à **MARCHE** jusqu’à la fin du tracé.

> [!PIEGE]
> À température intermédiaire, l’état dépend du dernier franchissement utile. Sur la courbe donnée, le niveau entre les deux seuils peut donc correspondre à la marche ou à l’arrêt.

### QC.4

> [!INDICATION]
> À partir de l’abscisse demandée, remonter jusqu’à la courbe et revenir vers l’axe des résistances.

> [!INDICATION]
> Identifier la dizaine de milliers d’ohms et la subdivision lue sur l’échelle logarithmique. Convertir ensuite les ohms en kilohms.

#### Solution

On part de 35 °C en abscisse sur le DTS9, on rejoint la courbe puis on lit sa résistance sur l’axe logarithmique des ordonnées.

$$\boxed{R_T(35\,^\circ\mathrm{C})\simeq60\ \mathrm{k\Omega}}$$

### QC.5

> [!INDICATION]
> Sur le schéma, vérifier aux bornes de quelle résistance est mesurée la tension A1 par rapport à GND. Utiliser cette résistance au numérateur.

#### Solution

$U_T$ est la tension aux bornes de $R_1$, entre l’entrée A1 et la masse du pont diviseur.

$$U_T=V_{\mathrm{CC}}\frac{R_1}{R_T+R_1}$$

$$U_T\simeq5\,\frac{100}{60+100}\ \mathrm{V}$$

$$\boxed{U_T\simeq3{,}125\ \mathrm{V}}$$

> [!METHODE]
> Dans ce câblage, $R_1$ est fixe et forme la branche basse. Quand $R_T$ diminue, le dénominateur du rapport de division diminue et $U_T$ augmente. Ce sens de variation dicte les comparaisons du programme.

### QC.6

> [!INDICATION]
> Déterminer le nombre de codes permis par le CAN et le pas de tension associé. Diviser ensuite la tension mesurée par ce pas.

> [!INDICATION]
> Conserver la valeur non arrondie de la tension obtenue par le pont diviseur pour calculer le code seuil.

#### Solution

Le CAN à 10 bits dispose de 1 024 niveaux. Le quantum vaut

$$q=\frac{V_{\mathrm{REF}}}{2^{10}}$$

$$q=\frac{5}{1\,024}\ \mathrm{V}$$

$$\boxed{q\simeq4{,}883\ \mathrm{mV}}$$

Le code est l’entier associé au rapport $U_T/q$. Avec la lecture retenue pour $R_T$, ce rapport tombe sur un entier.

$$\frac{U_T}{q}\simeq\frac{3{,}125}{5/1\,024}$$

On retient **$N=640$ à 35 °C**. À 25 °C, la tension de 2,5 V correspond à $N=512$, comme indiqué sur le DRS4.

> [!METHODE]
> Sur 10 bits, les codes vont de 0 à 1 023. Il y a 1 024 codes au total. Comparer aussi la conversion calculée au cas de 25 °C fourni sur le DRS4 pour vérifier l’échelle.

### QC.7

> [!INDICATION]
> Associer l’alimentation, la masse, le point milieu du pont et la commande du relais aux broches correspondantes.

> [!INDICATION]
> Remplacer les deux températures par leurs codes du DRS4. Reprendre les inégalités strictes du diagramme d’états.

#### Solution

Relier **VCC au 5 V**, **$U_T$ à A1** et **GND à GND** sur la carte Arduino. Relier la sortie **D2 à CMD_VENT**, qui commande l’interface relais.

```cpp
int N;

void setup()
{
    pinMode(A1, INPUT);
    pinMode(2, OUTPUT);
    digitalWrite(2, LOW);
}

void loop()
{
    N = analogRead(A1);
    if (N > 640) {
        digitalWrite(2, HIGH);
    }
    if (N < 512) {
        digitalWrite(2, LOW);
    }
}
```

La résistance de la thermistance diminue lorsque la température monte. Dans ce montage, la tension $U_T$ et le code $N$ augmentent donc avec la température. Entre 512 et 640 inclus, la sortie conserve son état.

> [!PIEGE]
> Les deux tests sont distincts. Si aucun seuil de changement n’est franchi, la boucle ne réécrit pas la sortie et conserve ainsi la commande précédente.

## Partie D — Synthèse

Reprendre les trois difficultés posées par la mise en situation. Pour chacune, expliquer le rôle de la solution technique et mobiliser un résultat qui montre son adéquation au besoin.

### QD.1

> [!INDICATION]
> Pour chaque difficulté de la mise en situation, associer les équipements concernés et rappeler le résultat qui valide leur rôle.

#### Solution

- **Communiquer avec les cabines en mouvement.** Le client WiFi embarqué se connecte automatiquement au client fixe dont le signal est le plus puissant. La couverture et les débits mesurés permettent à la cabine d’échanger avec le réseau fixe, par exemple pour afficher un message envoyé par le poste de supervision.
- **Superviser des équipements répartis sur le site.** La fibre optique assure la liaison Ethernet sur les 3 km entre les gares. À l’Oncopole, le routeur IP/KNX relie le poste de supervision au bus KNX, qui peut adresser les appareils du site. Les sorties KNX pilotent les relais d’éclairage.
- **Protéger les supercapacités embarquées.** Elles se rechargent rapidement par contact entre le rail collecteur et le frotteur en gare. Des batteries prennent le relais en cas d’arrêt prolongé. Un capteur et une commande à deux seuils pilotent la ventilation du coffret pour limiter l’échauffement et préserver leur durée de vie.

## Bilan

Sur un autre système, les mêmes vérifications se conduisent en repérant la grandeur calculée, le document de référence et la condition à satisfaire.

- **Chaîne d’énergie.** Suivre les convertisseurs, multiplier les rendements et choisir les unités compatibles avec la durée. Revoir la relation entre la vitesse tangentielle et la vitesse angulaire d’une poulie.
- **Mesure et dimensionnement.** Mettre les unités en accord et écrire le seuil à côté de la valeur obtenue. Refaire une lecture en pente sur un profil, une lecture d’extremum sur le graphe WiFi et une lecture de résistance sur une échelle logarithmique.
- **Communications.** Distinguer le préfixe réseau, l’adresse de l’équipement et le codage des caractères. Pour une trame série, repérer le START, les huit bits de données et leur ordre d’arrivée avant la conversion.
- **Commande.** Relier la table de vérité aux actions de l’algorigramme. Pour une commande à hystérésis, suivre un cycle complet de chauffe puis de refroidissement et vérifier que le programme conserve l’état lorsque la température reste entre les seuils.
